"""Chat mirrors' databases (machine/chat_stores/telegram_store.py, machine/chat_stores/signal_store.py) as an export, a backup and an import see them: which
file is one, wherever it sits and whatever it is called; its copy through SQLite; and its sealed values carried from
one Machine's key to the next.

A mirror seals with a key derived from the Machine's message key (or its store's own key), and neither an export nor
a backup's restore carries that key. So on the way out each mirror's sealed values are sealed again with a key made
for the move (rekey_db, rekey_file), which travels in the manifest inside the encrypted archive (`mirror_keys`:
{folder in the export: {store's database name: key}}). A restore takes the backup's own keys (sealed_with), in memory.
The import seals them with the new Machine's own in its unpacked copy (settle_tree), before any of it is put in place,
so neither a move's key nor a backup's ever lands on the disk outside the archive.
Standard library only."""
import contextlib
import os
import sqlite3
from pathlib import Path

import message_seal
from machine.chat_stores import signal_store
from machine.chat_stores import telegram_store

STORES = (telegram_store, signal_store)
SQLITE_HEADER = b'SQLite format 3\x00'


def stores(config):
    """{database path, resolved: its store module} for every chat mirror account in config.json, wherever its `store`
    sits."""
    out = {}
    for account in (config or {}).get('accounts') or ():
        module = next((m for m in STORES if isinstance(account, dict) and account.get('service') == m.SERVICE), None)
        if module and account.get('store'):
            out[(Path(account['store']).expanduser() / module.DB_NAME).resolve()] = module
    return out


def store_of(path, config=None):
    """The store module of a chat mirror's database (telegram_store or signal_store), else None: a configured store's
    (config), one named like it, or any SQLite file with a mirror's tables (MIRROR_TABLES), so a copy made before a
    change (telegram-before-update.sqlite) counts too. The one test the export (moving.plan), the backups
    (backup.stage, backup.snapshot_before_change), the import's hold and its copy of the data folder share."""
    path = Path(path)
    named = next((m for m in STORES if path.name == m.DB_NAME), None) or stores(config).get(path.resolve())
    if named:
        return named
    try:
        with open(path, 'rb') as handle:
            if handle.read(len(SQLITE_HEADER)) != SQLITE_HEADER:
                return None
        uri = 'file:' + str(path).replace('?', '%3f').replace('#', '%23') + '?mode=ro&immutable=1'
        with contextlib.closing(sqlite3.connect(uri, uri=True, timeout=1)) as db:
            tables = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    except (OSError, sqlite3.Error):
        return None
    return next((m for m in STORES if m.MIRROR_TABLES <= tables), None)


def is_mirror_db(path, config=None):
    """Whether a file is a chat mirror's database (store_of)."""
    return store_of(path, config) is not None


def scrubbed_copy(path, target):
    """A database copied through SQLite for an export or a backup (its -wal included); a Telegram mirror's then
    without its group asks (telegram_store.without_group_asks), a passing cache that may still name someone deleted, and
    The Machine's own without who is on each message (machine/graph/lists.py), made again from the messages."""
    with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=30)) as source, \
            contextlib.closing(sqlite3.connect(target)) as copy:
        source.backup(copy)  # sealed values stay sealed: no key needed
        if copy.execute("SELECT 1 FROM sqlite_master WHERE name='graph_lists'").fetchone():
            from machine.graph import fill  # noqa: PLC0415 - the Graph's code, only for a database that has them
            copy.execute('PRAGMA journal_mode=OFF')  # a file nobody else has yet
            copy.execute('PRAGMA secure_delete=ON')  # the emptied pages are zeros, which take no room in a backup
            fill.empty(copy)
            copy.commit()
    if store_of(target) is telegram_store:
        telegram_store.without_group_asks(target)


def key_folder(entry):
    """The folder a file of an export is in, its secrets/ part left off: a store's database (data/tg/telegram.sqlite)
    and its sealed files (secrets/data/tg/session.sealed) share it, and with it their key in `mirror_keys`."""
    return Path(entry.removeprefix('secrets/')).parent.as_posix()


def _reseal(value, old, new):
    """One value sealed with `old` sealed again with `new`, the same way (a text, a packed text or a file's bytes);
    anything not sealed stays as it is."""
    head = bytes(value[:len(message_seal.MAGIC)])
    if head == message_seal.MAGIC:
        return new.seal(old.open(bytes(value)))
    if head == message_seal.PACKED_MAGIC:
        return new.seal_packed(old.open(bytes(value)))
    if head == message_seal.FILE_MAGIC:
        return new.seal_bytes(old.open_bytes(bytes(value)))
    return value


def opens(path, module, sealer):
    """Whether `sealer` opens what a mirror's database (or, with module None, a sealed file) keeps sealed: its first
    sealed value of each kind of column. One with nothing sealed opens with any key."""
    if module is None:
        values = [Path(path).read_bytes()]
    else:
        values = []
        with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True)) as db:
            for read, _ in module.SEALED_SQL:
                try:
                    values += [row[1] for row in db.execute(read + ' LIMIT 1')]
                except sqlite3.OperationalError:  # no such table or column in this store
                    continue
    try:
        for value in values:
            _reseal(value, sealer, sealer)  # a value not sealed stays as it is
    except ValueError:  # message_seal.SealError: sealed with another key
        return False
    return True


def rekey_db(path, module, old, new):
    """Every sealed value of a mirror's database (a copy, never the live one) sealed again with `new`, by its store's
    own fixed queries (SEALED_SQL; a table an older store doesn't have yet is skipped). Vacuumed, so no freed page
    keeps a value sealed with the old key."""
    with contextlib.closing(sqlite3.connect(path)) as db:
        with db:
            for read, write in module.SEALED_SQL:
                try:
                    rows = db.execute(read).fetchall()
                except sqlite3.OperationalError:  # no such table or column in this store
                    continue
                for rowid, value in rows:
                    fresh = _reseal(value, old, new)
                    if fresh is not value:
                        db.execute(write, (fresh, rowid))
        db.execute('VACUUM')


def rekey_file(path, old, new):
    """A store's sealed file (telegram_store.SEALED_FILES: its session) sealed again with `new`, in place, mode 600."""
    data = _reseal(Path(path).read_bytes(), old, new)
    temporary = Path(path).with_name(Path(path).name + '.rekey')
    fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'wb') as out:
        out.write(data)
    os.replace(temporary, path)


def move_key(keys, folder, module):
    """The move's key for the stores of one kind in one folder of the export, made the first time (`keys`:
    mirror_keys, filled as it goes)."""
    kept = keys.setdefault(folder, {})
    if module.DB_NAME not in kept:
        kept[module.DB_NAME] = os.urandom(32).hex()
    return message_seal.Sealer(bytes.fromhex(kept[module.DB_NAME]))


def sealed_with(tree, message_key):
    """A backup's restored files, laid out as an export (`tree`): the key each mirror there is sealed with, derived
    from the backup's message key, else from the store's own key in the tree, as {folder: {store's database name:
    key}} (mirror_keys' shape). Kept in memory only: the import seals them with this Machine's own (settle_tree)."""
    keys = {}
    for path in sorted(Path(tree).rglob('*')):
        module = path.is_file() and store_of(path)
        if not module:
            continue
        folder = key_folder(path.relative_to(tree).as_posix())
        own = Path(tree) / 'secrets' / folder / module.OWN_KEY
        raw = message_key or (bytes.fromhex(own.read_text().strip()) if own.is_file() else None)
        if raw is not None:  # a store with no key never sealed anything
            keys.setdefault(folder, {})[module.DB_NAME] = module.derive(raw).hex()
    return keys


def settle_tree(tree, keys, destination):
    """An unpacked export or restore (`tree`), before any of it is put in place: each mirror's database and sealed
    files, sealed with the key `keys` gives for its folder (mirror_keys: the move's, or a backup's own), sealed again
    with this Machine's own (`destination(folder, module)`: its Sealer). Returns the files it changed, relative to
    the tree."""
    settled, tree = [], Path(tree)
    for path in sorted(tree.rglob('*')):
        if not path.is_file():
            continue
        entry = path.relative_to(tree).as_posix()
        module = store_of(path)
        sealed_file = not module and next((m for m in STORES if path.name in m.SEALED_FILES), None)
        found = keys.get(key_folder(entry)) if isinstance(keys, dict) else None
        key = isinstance(found, dict) and (module or sealed_file) and found.get((module or sealed_file).DB_NAME)
        if not key:
            continue
        old, new = message_seal.Sealer(bytes.fromhex(key)), destination(key_folder(entry), module or sealed_file)
        if module:
            rekey_db(path, module, old, new)
        else:
            rekey_file(path, old, new)
        settled.append(entry)
    return settled
