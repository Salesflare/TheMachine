"""The Signal store: what the mirror (signal_mirror.py, the only process that runs signal-cli for the account) writes
and the app reads. Standard library only. Every write goes through a function here, so sealing stays in one place.

One folder per account (`store`), mode 700:
- `signal-keys/`: signal-cli's own data for this linked device (its keys and the account's identity). It stays on this
  Machine; nothing here copies or logs it, and an export takes it only with the keys (moving.SECRET_DIRS).
- `signal.sqlite`: `signal_state` (who is linked, the last good contact, why it stopped), `signal_chats` (people and
  groups, their names sealed), `signal_messages` (their text and the sender's name sealed) and `signal_outbox` (sends the
  owner approved, and an unlink). WAL, so the app reads while the mirror writes.

Sealing: with the Machine's message key when its database has one (machine/message_seal.py), else with a key of the store's own
(`store.key`, mode 600). Either way a key derived for this store, never the message key itself.

Signal gives a newly linked device no older messages: the store starts at the moment of linking."""
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sqlite3
from pathlib import Path

from machine.chat_stores import chat_forgotten
from machine import message_seal
import timeutil

DB_NAME = 'signal.sqlite'
CLI_DIR = 'signal-keys'
OWN_KEY = 'store.key'
SERVICE = 'signal'  # the accounts in config.json this store is for
# A Signal mirror's own tables: a database holding all of them is one, whatever its name (chat_mirrors.store_of).
MIRROR_TABLES = frozenset({'signal_state', 'signal_chats', 'signal_messages', 'signal_outbox'})
SEALED_FILES = ()  # files of the store sealed with its key, besides its database (signal-keys/ is signal-cli's own)
# Every value sealed with the store's key, as fixed queries (chat_mirrors.rekey_db): (read them, write one back).
# tests/test_chat_mirrors.py checks they cover every BLOB column of SCHEMA.
SEALED_SQL = (
    ("SELECT rowid,name FROM signal_chats WHERE typeof(name)='blob'", 'UPDATE signal_chats SET name=? WHERE rowid=?'),
    ("SELECT rowid,sender_name FROM signal_messages WHERE typeof(sender_name)='blob'", 'UPDATE signal_messages SET sender_name=? WHERE rowid=?'),
    ("SELECT rowid,text FROM signal_messages WHERE typeof(text)='blob'", 'UPDATE signal_messages SET text=? WHERE rowid=?'),
    ("SELECT rowid,text FROM signal_outbox WHERE typeof(text)='blob'", 'UPDATE signal_outbox SET text=? WHERE rowid=?'),
)
LOCK_NAME = 'LOCK'
DEVICE = 'The Machine'  # the name the phone shows under Signal, Settings, Linked devices
SCHEMA = '''
CREATE TABLE IF NOT EXISTS signal_state(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS signal_chats(id TEXT PRIMARY KEY, kind TEXT NOT NULL, name BLOB, updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS signal_messages(chat_id TEXT NOT NULL, author TEXT NOT NULL, sent_at INTEGER NOT NULL, from_me INTEGER NOT NULL,
  sender_name BLOB, text BLOB, media_type TEXT NOT NULL DEFAULT '', occurred_at TEXT NOT NULL, edited INTEGER NOT NULL DEFAULT 0,
  deleted INTEGER NOT NULL DEFAULT 0, expires_at TEXT, quote_author TEXT, quote_sent_at INTEGER, edited_as INTEGER,
  PRIMARY KEY(chat_id, author, sent_at));
CREATE INDEX IF NOT EXISTS signal_messages_at ON signal_messages(occurred_at);
CREATE INDEX IF NOT EXISTS signal_own_sent ON signal_messages(sent_at) WHERE from_me=1;
CREATE TABLE IF NOT EXISTS signal_receipts(sent_at INTEGER NOT NULL, sender_id TEXT NOT NULL,
  delivered_at INTEGER, read_at INTEGER, PRIMARY KEY(sent_at, sender_id));
CREATE TABLE IF NOT EXISTS signal_outbox(id TEXT PRIMARY KEY, op TEXT NOT NULL, chat_id TEXT, text BLOB, approval TEXT, created_at TEXT NOT NULL,
  quote_author TEXT, quote_sent_at INTEGER, status TEXT NOT NULL DEFAULT 'queued', sent_at INTEGER, error TEXT, done_at TEXT);
'''
# Why the mirror stopped, as the app shows it (state `error`)
ERRORS = {
    'unlinked': 'Signal unlinked this Machine. Link it again to keep reading.',
    'outdated': 'Signal no longer accepts this Machine’s Signal client. Update The Machine.',
    'store_unreadable': 'The Signal store can’t be opened with this Machine’s key. Link it again.',
}
# A Signal chat: a person's account ID (a UUID), or a group as g: and its base64 group ID
PERSON = r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
GROUP = r'g:[A-Za-z0-9+/=_-]{8,100}'
CHAT = rf'(?:{PERSON}|{GROUP})'


def re_person(value):
    return bool(re.fullmatch(PERSON, str(value or '')))


def re_chat(value):
    return bool(re.fullmatch(CHAT, str(value or '')))


def touches(m, weights):
    """A Signal message's person for the Graph (graph.touches), as Telegram's: the chat's account ID in a one-to-one,
    the sender's in a group (seen), never the owner."""
    chat, mine, sender = str(m.get('chat_id') or ''), m.get('from_me') is True, str(m.get('sender_id') or '')
    if m.get('chat_kind') == 'group':
        return [] if mine or not re_person(sender) else [('sig:' + sender, m.get('from'), 0.1, 'seen')]
    return [('sig:' + chat, m.get('chat_name'), weights['owner' if mine else 'them'], 'owner' if mine else 'them')] if re_person(chat) else []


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
    return hashlib.blake2b(key=key, person=b'tm-signal', digest_size=32).digest()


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
        if 'edited_as' not in {r[1] for r in db.execute('PRAGMA table_info(signal_messages)')}:  # a store from before 2026-12-28
            db.execute('ALTER TABLE signal_messages ADD COLUMN edited_as INTEGER')
        db.execute('CREATE INDEX IF NOT EXISTS signal_edited_as ON signal_messages(edited_as) WHERE edited_as IS NOT NULL')
        try:
            path.chmod(0o600)
        except OSError:
            pass
    db.row_factory = sqlite3.Row
    return db


def get_state(db):
    return {r['key']: json.loads(r['value']) for r in db.execute('SELECT key, value FROM signal_state')}


def set_state(db, **values):
    for key, value in values.items():
        if value is None:
            db.execute('DELETE FROM signal_state WHERE key=?', (key,))
        else:
            db.execute('INSERT INTO signal_state(key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value', (key, json.dumps(value)))
    db.commit()


def cli_dir(store):
    return private_dir(Path(store) / CLI_DIR)


def forget_link(store):
    """The linked device's keys go from this Machine (an unlink, a new link)."""
    shutil.rmtree(Path(store) / CLI_DIR, ignore_errors=True)


def identity(number):
    """What config.json keeps of the linked account: a hash of its number (or account ID), never the number itself."""
    return hashlib.sha256(('signal:' + str(number)).encode()).hexdigest()


def save_chat(db, seal, chat_id, kind, name):
    """A person's or a group's chat, with its name sealed. A chat already known keeps its name when none is given. A
    chat with someone deleted permanently is not kept."""
    if not name and db.execute('SELECT 1 FROM signal_chats WHERE id=?', (chat_id,)).fetchone():
        return
    if forgotten(db)(chat_id):
        return
    db.execute('INSERT INTO signal_chats(id, kind, name, updated_at) VALUES (?,?,?,?) ON CONFLICT(id) DO UPDATE SET '
               'kind=excluded.kind, name=excluded.name, updated_at=excluded.updated_at', (chat_id, kind, seal.seal(name or ''), now()))


def known_chat(db, chat_id):
    return bool(db.execute('SELECT 1 FROM signal_chats WHERE id=?', (chat_id,)).fetchone()
                or db.execute('SELECT 1 FROM signal_messages WHERE chat_id=? LIMIT 1', (chat_id,)).fetchone())


def keep_message(db, seal, m):
    """One message (again after an edit), its text and sender's name sealed. `m`: chat_id, author ('me' for the owner),
    sent_at (Signal's own timestamp in ms, which names a message), from_me, sender, text, media, edited, expires_at,
    quote_author, quote_sent_at, edited_as (the latest edit's own timestamp). Nothing in a chat with, or from, someone deleted permanently is kept."""
    gone = forgotten(db)
    if gone(m['chat_id']) or gone(m['author']):
        return
    db.execute('INSERT INTO signal_messages(chat_id, author, sent_at, from_me, sender_name, text, media_type, occurred_at, edited, expires_at, '
               'quote_author, quote_sent_at, edited_as) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(chat_id, author, sent_at) DO UPDATE SET '
               'text=excluded.text, media_type=excluded.media_type, edited=max(edited, excluded.edited), sender_name=excluded.sender_name, '
               'edited_as=coalesce(excluded.edited_as, edited_as)',
               (m['chat_id'], m['author'], int(m['sent_at']), int(m['from_me']), seal.seal(m['sender'][:200]), seal.seal(m['text'][:40000]),
                m.get('media') or '', dt.datetime.fromtimestamp(int(m['sent_at']) / 1000, dt.timezone.utc).isoformat(), int(bool(m.get('edited'))),
                m.get('expires_at'), m.get('quote_author'), m.get('quote_sent_at'), m.get('edited_as')))
    db.commit()


def first_sent(db, author, sent_at):
    """The timestamp a message is kept under. Once it was edited, Signal names it by its latest edit: in the next edit, a
    reply, a reaction and a deletion."""
    row = db.execute('SELECT sent_at FROM signal_messages WHERE edited_as=? AND author=?', (sent_at, author)).fetchone()
    return row[0] if row else sent_at


def keep_receipt(db, sender, at, timestamps, read):
    """A provider receipt names the original send's timestamp, even if its sync copy arrives later."""
    if forgotten(db)(sender) or type(at) is not int or not 0 < at < 10**15:
        return
    db.executemany('INSERT INTO signal_receipts VALUES(?,?,?,?) ON CONFLICT(sent_at,sender_id) DO UPDATE SET '
                   'delivered_at=coalesce(delivered_at,excluded.delivered_at),read_at=coalesce(read_at,excluded.read_at)',
                   ((stamp, sender, None if read else at, at if read else None)
                    for stamp in timestamps if type(stamp) is int and 0 < stamp < 10**15))
    db.commit()


def people(db):
    """Every person's account ID the store holds, including a reader who has never written in a group."""
    found = {r[0] for r in db.execute('SELECT id FROM signal_chats UNION SELECT author FROM signal_messages '
                                     'UNION SELECT sender_id FROM signal_receipts')}
    return {str(i) for i in found if re_person(i)}


def forgotten(db):
    """account ID -> True for someone deleted permanently (machine/chat_stores/chat_forgotten.py): the mirror keeps nothing new from them."""
    return chat_forgotten.check(get_state(db))


def forget_people(db, ids):
    """Delete permanently: their one-to-one chat with its messages, what they sent in groups, a send waiting for them;
    and they stay out (machine/chat_stores/chat_forgotten.py). Returns how many messages went."""
    ids = sorted({str(i) for i in ids if re_person(i)})
    if not ids:
        return 0
    them = json.dumps(ids)
    gone = db.execute('DELETE FROM signal_messages WHERE chat_id IN (SELECT value FROM json_each(?)) OR author IN (SELECT value FROM json_each(?))',
                      (them, them)).rowcount
    db.execute('DELETE FROM signal_receipts WHERE sender_id IN (SELECT value FROM json_each(?))', (them,))
    db.execute('DELETE FROM signal_chats WHERE id IN (SELECT value FROM json_each(?))', (them,))
    db.execute('DELETE FROM signal_outbox WHERE chat_id IN (SELECT value FROM json_each(?))', (them,))
    set_state(db, **chat_forgotten.remember(get_state(db), ids))  # commits
    return gone


def remove_message(db, author, sent_at):
    """Deleted for everyone: the row stays, its text goes."""
    db.execute('UPDATE signal_messages SET deleted=1, text=NULL WHERE author=? AND sent_at=?', (author, first_sent(db, author, int(sent_at))))
    db.commit()


def purge_expired(db, at=None):
    """Disappearing messages: their text goes once their timer is up, as on the owner's phone."""
    count = db.execute('UPDATE signal_messages SET deleted=1, text=NULL WHERE expires_at IS NOT NULL AND expires_at<=? AND text IS NOT NULL',
                       (at or now(),)).rowcount
    db.commit()
    return count


def purge_receipts(db):
    """Give a receipt without its send seven days to match. Keep matched evidence while the message exists."""
    floor = int((timeutil.clock() - dt.timedelta(days=7)).timestamp() * 1000)
    db.execute('DELETE FROM signal_receipts AS r WHERE r.sent_at<? AND NOT EXISTS ('
               "SELECT 1 FROM signal_messages m WHERE m.sent_at=r.sent_at AND m.from_me=1 AND m.deleted=0 "
               "AND (m.chat_id=r.sender_id OR m.chat_id GLOB 'g:*'))", (floor,))
    db.commit()


def queue_send(db, seal, job, chat_id, text, quote=None, op='send', approval=None, again=False):
    """The app's side of a send the owner approved: one outbox row, keyed by its action job, so an approval is queued once.
    A new approval queues a refused or held one again with its current text; one that went or may have gone stays as it is,
    unless the owner sends an unclear one `again`."""
    db.execute('INSERT INTO signal_outbox(id, op, chat_id, text, approval, created_at, quote_author, quote_sent_at) '
               "VALUES (?, ?, ?, ?, ?, ?, ?, ?) ON CONFLICT(id) DO UPDATE SET status='queued', chat_id=excluded.chat_id, text=excluded.text, "
               'approval=excluded.approval, created_at=excluded.created_at, quote_author=excluded.quote_author, '
               'quote_sent_at=excluded.quote_sent_at, sent_at=NULL, error=NULL, done_at=NULL '
               "WHERE (status IN ('failed','held') OR ? AND status='sending') AND approval IS NOT excluded.approval",
               (job, op, chat_id, seal.seal(text), approval or job, now(), (quote or {}).get('author'), (quote or {}).get('sent_at'), again))
    db.commit()


def take_back(db, job):
    """Takes a send the mirror didn't start out of the outbox. False when it started, went or was refused."""
    with db:
        return bool(db.execute("DELETE FROM signal_outbox WHERE id=? AND status='queued'", (job,)).rowcount)


def next_outbox(db):
    return db.execute("SELECT * FROM signal_outbox WHERE status='queued' ORDER BY created_at, rowid LIMIT 1").fetchone()


def mark_outbox(db, row_id, status, sent_at=None, error=None):
    """'sending' only from 'queued' (a send that may have gone out is never sent again); 'sent', 'failed' or 'done' after."""
    if status == 'sending':
        changed = db.execute("UPDATE signal_outbox SET status='sending' WHERE id=? AND status='queued'", (row_id,)).rowcount
    else:
        changed = db.execute('UPDATE signal_outbox SET status=?, sent_at=?, error=?, done_at=? WHERE id=?',
                             (status, sent_at, error, now(), row_id)).rowcount
    db.commit()
    return changed


def hold_outbox(db, reason, at):
    """After an import (machine/export/hold.py): what waited to go out stops with `reason`, never sent by itself."""
    return db.execute("UPDATE signal_outbox SET status='held',error=?,done_at=? WHERE status='queued'", (reason, at)).rowcount
