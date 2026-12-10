"""Chat mirrors' databases (telegram_store.py, signal_store.py) as an export, a backup and an import see them: which
file is one, wherever it sits and whatever it is called; its copy through SQLite; and its sealed values carried from
one Machine's key to the next.

A mirror seals with a key derived from the Machine's message key (or its store's own key), and neither an export nor
a backup's restore carries that key. So on the way out each mirror's sealed values are sealed again with a key made
for the move (rekey_db, rekey_file), which travels in the manifest inside the encrypted archive (`mirror_keys`:
{folder in the export: {store's database name: key}}), and the import seals them with the new Machine's own (settle).
Standard library only."""
import contextlib
import os
import sqlite3
from pathlib import Path

import message_seal
import signal_store
import telegram_store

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
    without its group asks (telegram_store.without_group_asks), a passing cache that may still name someone deleted."""
    with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=30)) as source, \
            contextlib.closing(sqlite3.connect(target)) as copy:
        source.backup(copy)  # sealed values stay sealed: no key needed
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


def rekey_db(path, old, new):
    """Every sealed value of a mirror's database (a copy, never the live one) sealed again with `new`. Vacuumed, so no
    freed page keeps a value sealed with the old key."""
    with contextlib.closing(sqlite3.connect(path)) as db:
        tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
        with db:
            for table in tables:
                for column in [r[1] for r in db.execute(f'PRAGMA table_info("{table}")')]:
                    rows = db.execute(f'SELECT rowid,"{column}" FROM "{table}" WHERE typeof("{column}")=\'blob\'').fetchall()
                    for rowid, value in rows:
                        fresh = _reseal(value, old, new)
                        if fresh is not value:
                            db.execute(f'UPDATE "{table}" SET "{column}"=? WHERE rowid=?', (fresh, rowid))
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


def _moved_with(keys, entry, path):
    """(store module, the move's sealer) for a file an import put in place, when the export sealed it with a move's
    key; else (None, None)."""
    found = keys.get(key_folder(entry)) if isinstance(keys, dict) else None
    if not isinstance(found, dict) or not Path(path).is_file():
        return None, None
    name = Path(path).name.removesuffix('.from-export')
    module = store_of(path)
    module = module or next((m for m in STORES if name in m.SEALED_FILES), None)
    key = module and found.get(module.DB_NAME)
    return (module, message_seal.Sealer(bytes.fromhex(key))) if key else (None, None)


def settle(went, keys, config):
    """After an import put its files in place (`went`: {entry in the export: where it went}): each mirror's database
    and sealed files, sealed with the move's key (`keys`, the manifest's mirror_keys), sealed with this Machine's own.
    With message protection on, the message key is made now if there is none yet, so the stores derive from the key
    the database will be sealed with. Returns where each was settled."""
    if not keys:
        return []
    database = config.get('database')
    if database and message_seal.wanted(config):
        with contextlib.suppress(message_seal.SealError, OSError):  # a key the host or the keyring keeps: as it is
            message_seal.load_key(Path(database).expanduser(), create=True)
    settled = []
    for entry, path in went.items():
        module, old = _moved_with(keys, entry, path)
        if not module:
            continue
        new = module.sealer(Path(path).parent, database and Path(database).expanduser())
        (rekey_db if store_of(path) is module else rekey_file)(path, old, new)
        settled.append(str(path))
    return settled


def rekey_tree(tree, message_key):
    """A backup's restored files, laid out as an export (`tree`): each mirror's database and sealed files sealed again
    with a key made for the move, from the key the store had (derived from the backup's message key, else the store's
    own key in the tree). Returns the manifest's mirror_keys for them."""
    keys = {}
    for path in sorted(Path(tree).rglob('*')):
        module = path.is_file() and store_of(path)
        if not module:
            continue
        folder = key_folder(path.relative_to(tree).as_posix())
        own = Path(tree) / 'secrets' / folder / module.OWN_KEY
        raw = message_key or (bytes.fromhex(own.read_text().strip()) if own.is_file() else None)
        if raw is None:
            continue  # a store with no key never sealed anything
        fresh = module.DB_NAME not in keys.get(folder, {})
        old, new = message_seal.Sealer(module.derive(raw)), move_key(keys, folder, module)
        rekey_db(path, old, new)
        for name in module.SEALED_FILES if fresh else ():
            for sealed in (Path(tree) / folder / name, Path(tree) / 'secrets' / folder / name):
                if sealed.is_file():
                    rekey_file(sealed, old, new)
    return keys
