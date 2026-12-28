"""The Telegram chats store: what the mirror (telegram_mirror.py, the only process that holds the Telegram session)
writes and the app reads. Standard library only, so the app never imports Telethon.

One folder per account (`store`), mode 700:
- `session.sealed`: the Telegram session (Telethon's StringSession), sealed. Never logged, never in config.json.
- `telegram.sqlite`: `state` (who is signed in, the last good contact, why it stopped), `chats` (the private chats and
  small groups it reads, and why others are skipped), `messages` (their text sealed), `outbox` (sends the owner
  approved, and a log-out), `photo_asks` (people's small profile photos the app asked for, sealed until the app
  takes them) and `group_asks` (a small group's photo and members, the same way). WAL, so the app reads while the
  mirror writes.

Sealing: with the Machine's message key when its database has one (machine/message_seal.py, which a host can keep off the
disk), else with a key of the store's own (`store.key`, mode 600). Either way a derived key, never the message key
itself, and the session is unreadable from a copy of the folder without that key."""
import contextlib
import datetime as dt
import hashlib
import json
import os
import sqlite3
from pathlib import Path

from machine.chat_stores import chat_forgotten
from machine import forgotten_people
from machine import message_seal
import timeutil

DB_NAME = 'telegram.sqlite'
SESSION_NAME = 'session.sealed'
SERVICE = 'telegram'  # the accounts in config.json this store is for
# A Telegram mirror's own tables: a database holding all of them is one, whatever its name (chat_mirrors.store_of).
MIRROR_TABLES = frozenset({'state', 'chats', 'messages', 'outbox'})
SEALED_FILES = (SESSION_NAME,)  # files of the store sealed with its key, besides its database
# Every value sealed with the store's key, as fixed queries (chat_mirrors.rekey_db): (read them, write one back).
# tests/test_chat_mirrors.py checks they cover every BLOB column of SCHEMA.
SEALED_SQL = (
    ("SELECT rowid,name FROM chats WHERE typeof(name)='blob'", 'UPDATE chats SET name=? WHERE rowid=?'),
    ("SELECT rowid,sender_name FROM messages WHERE typeof(sender_name)='blob'", 'UPDATE messages SET sender_name=? WHERE rowid=?'),
    ("SELECT rowid,text FROM messages WHERE typeof(text)='blob'", 'UPDATE messages SET text=? WHERE rowid=?'),
    ("SELECT rowid,reactions FROM messages WHERE typeof(reactions)='blob'", 'UPDATE messages SET reactions=? WHERE rowid=?'),
    ("SELECT rowid,text FROM outbox WHERE typeof(text)='blob'", 'UPDATE outbox SET text=? WHERE rowid=?'),
    ("SELECT rowid,data FROM photo_asks WHERE typeof(data)='blob'", 'UPDATE photo_asks SET data=? WHERE rowid=?'),
    ("SELECT rowid,photo FROM group_asks WHERE typeof(photo)='blob'", 'UPDATE group_asks SET photo=? WHERE rowid=?'),
    ("SELECT rowid,members FROM group_asks WHERE typeof(members)='blob'", 'UPDATE group_asks SET members=? WHERE rowid=?'),
    ("SELECT rowid,keep_out FROM group_asks WHERE typeof(keep_out)='blob'", 'UPDATE group_asks SET keep_out=? WHERE rowid=?'),
)
OWN_KEY = 'store.key'
LOCK_NAME = 'LOCK'
# Chats read by default: private chats with people and groups up to this many members. Channels, bots, Telegram's
# own service notifications (777000: login codes) and Saved Messages are never read; muted and archived chats only
# when the owner opts them in (account `telegram_include`).
GROUP_LIMIT = 50
SERVICE_IDS = {'777000', '42777'}
SEARCH_COVERAGE = ('Private chats and small groups. No bots, channels, Telegram service messages or Saved Messages. '
                   'Muted, archived and larger group chats are read only if opted in.')
BACKFILL_DAYS = 7
SCHEMA = '''
CREATE TABLE IF NOT EXISTS state(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS chats(id TEXT PRIMARY KEY, kind TEXT NOT NULL, name BLOB, members INTEGER, muted INTEGER NOT NULL DEFAULT 0,
  archived INTEGER NOT NULL DEFAULT 0, skipped TEXT NOT NULL DEFAULT '', updated_at TEXT NOT NULL, read_outbox_max_id INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS messages(chat_id TEXT NOT NULL, msg_id INTEGER NOT NULL, from_me INTEGER NOT NULL, sender_id TEXT,
  sender_name BLOB, text BLOB, media_type TEXT NOT NULL DEFAULT '', occurred_at TEXT NOT NULL, edited INTEGER NOT NULL DEFAULT 0,
  deleted INTEGER NOT NULL DEFAULT 0, reply_to INTEGER, reactions BLOB, forwarded INTEGER, PRIMARY KEY(chat_id, msg_id));
CREATE INDEX IF NOT EXISTS messages_at ON messages(occurred_at);
CREATE TABLE IF NOT EXISTS outbox(id TEXT PRIMARY KEY, op TEXT NOT NULL, chat_id TEXT, text BLOB, approval TEXT, created_at TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'queued', msg_id INTEGER, error TEXT, done_at TEXT);
CREATE TABLE IF NOT EXISTS photo_asks(user_id TEXT PRIMARY KEY, asked_at TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued',
  photo_id TEXT, type TEXT, data BLOB, done_at TEXT);
CREATE TABLE IF NOT EXISTS group_asks(chat_id TEXT PRIMARY KEY, asked_at TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued',
  photo BLOB, members BLOB, done_at TEXT, keep_out BLOB);
'''
# Profile photos: the small one (160 px) only, at most this big, like every other photo the Machine keeps
# (enrichment.PHOTO_BYTES). The mirror answers at most PHOTOS_PER_DAY asks a day.
PHOTO_BYTES = 200_000
PHOTOS_PER_DAY = 50
GROUPS_PER_DAY = 50  # group asks (a group's photo and members) the mirror answers a day
# Why the mirror stopped, as the app shows it (state `error`)
ERRORS = {
    'signed_out': 'Telegram signed this Machine out. Log in again to keep reading.',
    'app_blocked': 'Telegram stopped accepting this Machine’s app ID. Nothing is read or sent. Add your own app ID, or wait for an update.',
    'session_unreadable': 'The saved Telegram login can’t be opened with this Machine’s key. Log in again.',
}


def now():
    return timeutil.stamp()


def private_dir(path):
    path = Path(path).expanduser()
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    try:
        path.chmod(0o700)
    except OSError:
        pass
    return path


def store_key(store, database=None, create=True):
    """The 32-byte key this store seals with, derived from the Machine's message key or the store's own."""
    key = None
    if database:
        try:
            key = message_seal.load_key(database)
        except (message_seal.SealError, OSError):
            key = None
    if key is None:
        own = Path(store) / OWN_KEY
        if own.exists():
            key = bytes.fromhex(own.read_text().strip())
        elif create:
            private_dir(store)
            key = os.urandom(32)
            fd = os.open(own, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, 'w') as out:
                out.write(key.hex() + '\n')
        else:
            return None
    return derive(key)


def derive(key):
    """This store's 32-byte key from the Machine's message key (or the store's own key)."""
    return hashlib.blake2b(key=key, person=b'tm-telegram', digest_size=32).digest()


def sealer(store, database=None, create=True):
    key = store_key(store, database, create)
    return message_seal.Sealer(key) if key else None


def connect(store, readonly=False):
    path = Path(store) / DB_NAME
    if readonly:
        db = sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=10)
    else:
        private_dir(store)
        db = sqlite3.connect(path, timeout=30)
        db.execute('PRAGMA journal_mode=WAL')
        db.executescript(SCHEMA)
        if 'read_outbox_max_id' not in {r[1] for r in db.execute('PRAGMA table_info(chats)')}:
            db.execute('ALTER TABLE chats ADD COLUMN read_outbox_max_id INTEGER NOT NULL DEFAULT 0')
        columns = {r[1] for r in db.execute('PRAGMA table_info(messages)')}
        if 'reactions' not in columns:
            db.execute('ALTER TABLE messages ADD COLUMN reactions BLOB')
        if 'forwarded' not in columns:  # whether Telegram marked it forwarded; NULL for one kept before it was asked (2026-12)
            db.execute('ALTER TABLE messages ADD COLUMN forwarded INTEGER')
        try:
            path.chmod(0o600)
        except OSError:
            pass
    db.row_factory = sqlite3.Row
    return db


def read_outbox(db, chat_id, max_id):
    """Telegram's outgoing read position, independent of when its messages arrive."""
    if type(max_id) is int and max_id > 0:
        db.execute("UPDATE chats SET read_outbox_max_id=? WHERE id=? AND skipped='' AND read_outbox_max_id<?",
                   (max_id, str(chat_id), max_id))


def get_state(db):
    return {r['key']: json.loads(r['value']) for r in db.execute('SELECT key, value FROM state')}


def set_state(db, **values):
    for key, value in values.items():
        if value is None:
            db.execute('DELETE FROM state WHERE key=?', (key,))
        else:
            db.execute('INSERT INTO state(key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value', (key, json.dumps(value)))
    db.commit()


def save_session(store, seal, text):
    """The session string, sealed, written atomically with mode 600."""
    path = private_dir(store) / SESSION_NAME
    temporary = path.with_name(path.name + '.new')
    fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'wb') as out:
        out.write(seal.seal(text))
        out.flush()
        os.fsync(out.fileno())
    os.replace(temporary, path)


def load_session(store, seal):
    """The session string, or None when there is none. Raises message_seal.SealError when it does not open."""
    path = Path(store) / SESSION_NAME
    if not path.exists():
        return None
    return seal.open(path.read_bytes())


def forget_session(store):
    for name in (SESSION_NAME, SESSION_NAME + '.new'):
        try:
            (Path(store) / name).unlink()
        except FileNotFoundError:
            pass


def identity(user_id):
    """What config.json keeps of the signed-in account: a hash of its user ID, never the ID itself."""
    return hashlib.sha256(('telegram:' + str(user_id)).encode()).hexdigest()


def readable(chat, include=()):
    """Whether a chat is read: '' when it is, else why not. `chat` has kind, members, muted, archived, id."""
    cid = str(chat.get('id'))
    if cid in SERVICE_IDS or chat.get('kind') in ('channel', 'bot', 'self'):
        return chat.get('kind') if chat.get('kind') in ('channel', 'bot', 'self') else 'service'
    if cid in {str(i) for i in include}:
        return ''
    if chat.get('kind') == 'group' and (chat.get('members') or 0) > GROUP_LIMIT:
        return 'big_group'
    if chat.get('muted'):
        return 'muted'
    if chat.get('archived'):
        return 'archived'
    return ''


def ask_photo(db, seal, user_id):
    """The app's ask for a person's profile photo (enrichment.telegram_photos_step), on a writable connection: the
    mirror's answer once it has one, taken out of the store, else the ask is left (or kept) for the mirror.
    {'id', 'data': bytes} for a photo, {} when they have none the owner can see (or it is not someone in a chat the
    mirror reads), {'id'} when it couldn't be fetched (asked again the next day), {'pending': True} while it waits."""
    row = db.execute('SELECT * FROM photo_asks WHERE user_id=?', (str(user_id),)).fetchone()
    if row is None:
        db.execute('INSERT INTO photo_asks(user_id, asked_at) VALUES (?, ?)', (str(user_id), now()))
        db.commit()
        return {'pending': True}
    if row['status'] == 'queued':
        return {'pending': True}
    db.execute('DELETE FROM photo_asks WHERE user_id=?', (str(user_id),))
    db.commit()
    if row['status'] == 'done' and row['data'] is not None:
        return {'id': row['photo_id'] or 'photo', 'data': seal.open_bytes(bytes(row['data']))}
    return {'id': 'failed'} if row['status'] == 'failed' else {}


def answer_photo(db, seal, user_id, status, photo_id=None, data=None):
    """The mirror's answer to one ask: 'done' with the photo's bytes (sealed here), 'none' or 'failed'. A photo bigger
    than PHOTO_BYTES counts as failed. Returns the answer kept."""
    keep = data if status == 'done' and data and len(data) <= PHOTO_BYTES else None
    status = 'done' if keep else ('failed' if status == 'done' else status)
    db.execute('UPDATE photo_asks SET status=?, photo_id=?, type=?, data=?, done_at=? WHERE user_id=?',
               (status, photo_id, 'image/jpeg' if keep else None, seal.seal_bytes(keep) if keep else None, now(), str(user_id)))
    db.commit()
    return status


def ask_group(db, seal, chat_id, keep_out=None):
    """The app's ask for a group's photo and members (chat_groups.refresh_telegram), on a writable connection, like
    ask_photo: the mirror's answer once it has one, taken out of the store, else the ask is left for the mirror.
    {'photo': bytes or None, 'members': [{'id', 'name', 'username'}]} for a group it reads, {} for one it doesn't,
    {'pending': True} while it waits. keep_out: the people deleted permanently as forgotten_people.keep_out gives
    them, sealed with the ask and renewed on each ask while it waits, so the answer never names them."""
    out = seal.seal(json.dumps(keep_out)) if keep_out else None
    row = db.execute('SELECT * FROM group_asks WHERE chat_id=?', (str(chat_id),)).fetchone()
    if row is None:
        db.execute('INSERT INTO group_asks(chat_id, asked_at, keep_out) VALUES (?, ?, ?)', (str(chat_id), now(), out))
        db.commit()
        return {'pending': True}
    if row['status'] == 'queued':
        db.execute("UPDATE group_asks SET keep_out=? WHERE chat_id=? AND status='queued'", (out, str(chat_id)))
        db.commit()
        return {'pending': True}
    db.execute('DELETE FROM group_asks WHERE chat_id=?', (str(chat_id),))
    db.commit()
    if row['status'] != 'done':
        return {}
    members = json.loads(seal.open(bytes(row['members']))) if row['members'] is not None else None
    return {'photo': seal.open_bytes(bytes(row['photo'])) if row['photo'] is not None else None,
            'members': [m for m in members if isinstance(m, dict)] if isinstance(members, list) else None}


def answer_group(db, seal, chat_id, status, photo=None, members=None):
    """The mirror's answer to one group ask: 'done' with its photo (at most PHOTO_BYTES, else none) and its members,
    both sealed here, or 'none' for a group it doesn't read. Anyone deleted permanently is left out as it is written,
    by the ask's keep_out hashes alone. Returns the answer kept."""
    keep = photo if status == 'done' and photo and len(photo) <= PHOTO_BYTES else None
    if members is not None:
        members = _without_forgotten(db, seal, chat_id, members)
    listed = seal.seal(json.dumps(members)) if status == 'done' and members is not None else None
    db.execute('UPDATE group_asks SET status=?, photo=?, members=?, done_at=? WHERE chat_id=?',
               (status, seal.seal_bytes(keep) if keep else None, listed, now(), str(chat_id)))
    db.commit()
    return status


def _without_forgotten(db, seal, chat_id, members):
    """members without anyone on the ask's keep_out list; None (no list kept) when that list can't be read."""
    row = db.execute('SELECT keep_out FROM group_asks WHERE chat_id=?', (str(chat_id),)).fetchone()
    if not row or row['keep_out'] is None:
        return members
    try:
        found = json.loads(seal.open(bytes(row['keep_out'])))
        key, digests = found['salt'], set(found['digests'])
    except Exception:  # noqa: BLE001 - a list it can't read keeps no members at all
        return None
    return [m for m in members if not (isinstance(m, dict) and forgotten_people.digest(key, 'tg:' + str(m.get('id'))) in digests)]


def group_asks_gone(db):
    """Every group ask, answered or waiting: after a deletion or a restore, the app asks again with the list as it is
    now. Commits."""
    db.execute('DELETE FROM group_asks')
    db.commit()


def without_group_asks(copy):
    """A copy of a database for an export or a backup (moving.export, backup.snapshot) keeps no group asks: they are a
    passing cache between the mirror and the app, and an answer written before a deletion reached this store may still
    name the person. Vacuumed, so no freed page keeps them. Anything but a Telegram store is left as it is."""
    with contextlib.closing(sqlite3.connect(copy)) as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='group_asks'").fetchone():
            return
        with db:
            db.execute('DELETE FROM group_asks')
        db.execute('VACUUM')


def old_answers_gone(db, before):
    """Answers the app never took (photo_asks, group_asks), gone after a while."""
    db.execute("DELETE FROM photo_asks WHERE status!='queued' AND done_at<?", (before,))
    db.execute("DELETE FROM group_asks WHERE status!='queued' AND done_at<?", (before,))


def queue_send(db, seal, job, chat_id, text, op='send', approval=None, again=False):
    """The app's side of a send the owner approved: one outbox row, keyed by its action job, so an approval is queued once.
    A new approval queues a refused or held one again with its current text; one that went or may have gone stays as it is,
    unless the owner sends an unclear one `again`."""
    db.execute('INSERT INTO outbox(id, op, chat_id, text, approval, created_at) VALUES (?, ?, ?, ?, ?, ?) '
               "ON CONFLICT(id) DO UPDATE SET status='queued', chat_id=excluded.chat_id, text=excluded.text, approval=excluded.approval, "
               'created_at=excluded.created_at, msg_id=NULL, error=NULL, done_at=NULL '
               "WHERE (status IN ('failed','held') OR ? AND status='sending') AND approval IS NOT excluded.approval",
               (job, op, chat_id, seal.seal(text), approval or job, now(), again))


def take_back(db, job):
    """Takes a send the mirror didn't start out of the outbox. False when it started, went or was refused."""
    with db:
        return bool(db.execute("DELETE FROM outbox WHERE id=? AND status='queued'", (job,)).rowcount)


def hold_outbox(db, reason, at):
    """After an import (machine/export/hold.py): what waited to go out stops with `reason`, never sent by itself."""
    return db.execute("UPDATE outbox SET status='held',error=?,done_at=? WHERE status='queued'", (reason, at)).rowcount


def people(db):
    """Every person's user ID the store holds: one-to-one chats (their ID is the other person's) and senders."""
    found = {r[0] for r in db.execute("SELECT id FROM chats WHERE kind='dm'")}
    found |= {r[0] for r in db.execute('SELECT DISTINCT sender_id FROM messages WHERE sender_id IS NOT NULL')}
    found |= {r[0] for r in db.execute('SELECT user_id FROM photo_asks')}
    return {str(i) for i in found if str(i).isdigit()}


def forgotten(db):
    """user ID -> True for someone deleted permanently (machine/chat_stores/chat_forgotten.py): the mirror keeps nothing new from them."""
    return chat_forgotten.check(get_state(db))


def forget_people(db, user_ids):
    """Delete permanently: their one-to-one chat with its messages, what they sent in groups, a send waiting for them,
    their photo; and they stay out (machine/chat_stores/chat_forgotten.py). A group's answered member lists go whoever is deleted: they
    are sealed here and may name someone who never wrote, and the app asks again the next day. Returns how many
    messages went."""
    group_asks_gone(db)
    ids = sorted({str(i) for i in user_ids if str(i).isdigit()})
    if not ids:
        return 0
    them = json.dumps(ids)
    gone = db.execute('DELETE FROM messages WHERE chat_id IN (SELECT value FROM json_each(?)) OR sender_id IN (SELECT value FROM json_each(?))',
                      (them, them)).rowcount
    db.execute("DELETE FROM chats WHERE kind='dm' AND id IN (SELECT value FROM json_each(?))", (them,))
    db.execute('DELETE FROM outbox WHERE chat_id IN (SELECT value FROM json_each(?))', (them,))
    db.execute('DELETE FROM photo_asks WHERE user_id IN (SELECT value FROM json_each(?))', (them,))
    set_state(db, **chat_forgotten.remember(get_state(db), ids))  # commits
    return gone


def read_app(path):
    """(api_id, api_hash) from an app credential file of KEY=value lines, or None."""
    try:
        lines = Path(path).expanduser().read_text().splitlines()
    except (OSError, TypeError):
        return None
    values = dict(line.split('=', 1) for line in lines if '=' in line and not line.lstrip().startswith('#'))
    api_id, api_hash = values.get('TELEGRAM_API_ID', '').strip(), values.get('TELEGRAM_API_HASH', '').strip()
    if api_id.isdigit() and len(api_hash) == 32 and all(c in '0123456789abcdef' for c in api_hash.lower()):
        return int(api_id), api_hash.lower()
    return None
