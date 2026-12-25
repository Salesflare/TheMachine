"""People deleted permanently (the owner's right to have someone forgotten, GDPR art. 17): what stays is a keyed hash
of each of their identifiers, so they are never added, looked up or learned again. graph.delete_person decides who
and what goes; this module owns the two tables that remember it (forgotten_people, forgotten_salt) and every write
to them: a deletion, a person the owner adds back, and a restore applying a backup's journal (machine/backup/core.py)."""
from __future__ import annotations

import functools
import hashlib
import hmac
import json
import secrets
import sqlite3

LAYER = 0  # who was deleted permanently: keyed hashes, two tables (a leaf)

SCHEMA = '''
CREATE TABLE IF NOT EXISTS forgotten_people(digest TEXT PRIMARY KEY,created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS forgotten_salt(id INTEGER PRIMARY KEY CHECK(id=1),salt TEXT NOT NULL);
'''


def ensure(db):
    db.executescript(SCHEMA)
    if 'chats_owed' not in {r[1] for r in db.execute('PRAGMA table_info(forgotten_salt)')}:
        # the chat stores (account ids, JSON) a deletion could not open yet: tried again on the service's next round
        db.execute('ALTER TABLE forgotten_salt ADD COLUMN chats_owed TEXT')


def chats_owed(db):
    """The accounts whose chat store still has to drop the people deleted permanently (graph_actions.forget_in_chats)."""
    try:
        row = db.execute('SELECT chats_owed FROM forgotten_salt WHERE id=1').fetchone()
    except sqlite3.OperationalError:  # before the first deletion, or before ensure added the column
        return []
    try:
        return sorted(set(json.loads(row[0]))) if row and row[0] else []
    except (TypeError, ValueError):
        return []


def people_now(db):
    """Who is deleted permanently, as one value: a retry compares it before and after (settle_chats)."""
    try:
        return hashlib.sha256('\n'.join(all_digests(db)).encode()).hexdigest()
    except sqlite3.OperationalError:
        return ''


def _owed_write(db, change):
    """change(owed now) -> the accounts owed after, read and written in one write transaction: a deletion and a retry
    running side by side each keep what the other added."""
    if not db.in_transaction:
        db.execute('BEGIN IMMEDIATE')
    ensure(db)
    after = sorted(set(change(set(chats_owed(db)))))
    db.execute('UPDATE forgotten_salt SET chats_owed=? WHERE id=1', (json.dumps(after) if after else None,))
    return after


def owe_chats(db, accounts):
    """A deletion could not open these accounts' chat stores: they are owed, with those owed already."""
    return _owed_write(db, lambda owed: owed | set(accounts or ()))


def settle_chats(db, tried, missed, people_before):
    """A retry tried these owed stores and could not open `missed`. A store owed since it started stays owed, and every
    store it tried stays owed when someone was deleted (or added back) meanwhile: it worked from the list before."""
    changed = people_now(db) != people_before
    return _owed_write(db, lambda owed: (owed - set(tried)) | set(missed) | (owed & set(tried) if changed else set()))


def salt(db, create=False):
    """This Machine's key for the hashes: made on the first deletion, never changed."""
    row = db.execute('SELECT salt FROM forgotten_salt WHERE id=1').fetchone()
    if row or not create:
        return row[0] if row else None
    made = secrets.token_hex(32)
    db.execute('INSERT INTO forgotten_salt(id,salt) VALUES(1,?)', (made,))
    return made


def _plain(identifier):
    return ' '.join(str(identifier).split()).casefold()


def digest(key, identifier):
    return hmac.new(bytes.fromhex(key), _plain(identifier).encode(), hashlib.sha256).hexdigest()


def anyone(db):
    try:
        return bool(db.execute('SELECT 1 FROM forgotten_people LIMIT 1').fetchone())
    except sqlite3.OperationalError:
        return False


def check(db, also=()):
    """A check, identifier -> True when that person was deleted permanently. Cheap when nobody was. also: keys of someone
    about to be, counted as deleted already (graph.delete_person looks for their messages before it writes)."""
    if also:
        keys, before = {_plain(k) for k in also}, check(db)
        return lambda identifier: _plain(identifier) in keys or before(identifier)
    try:
        digests = set(all_digests(db))
        key = salt(db) if digests else None
    except sqlite3.OperationalError:
        digests, key = set(), None
    if not digests or not key:
        return lambda identifier: False
    def gone(identifier):  # a chat known only by its name (machine/sources/phone_chats.py) is them by the name kept with them
        named = str(identifier).split(':', 2)[2].partition('~')[0].replace('-', ' ') if str(identifier).startswith('app:') else None
        return digest(key, identifier) in digests or bool(named) and digest(key, 'name:' + named) in digests
    return functools.lru_cache(maxsize=None)(gone)  # once per identifier and build


def keep_out(db):
    """{'salt', 'digests'} for a mirror that keeps a list of people for the app (telegram_store.answer_group): it drops
    anyone deleted permanently as it writes, by these hashes alone. None while nobody is."""
    try:
        digests = all_digests(db)
        key = salt(db) if digests else None
    except sqlite3.OperationalError:
        return None
    return {'salt': key, 'digests': digests} if digests and key else None


def all_digests(db):
    return sorted(r[0] for r in db.execute('SELECT digest FROM forgotten_people'))


def remember(db, keys, now):
    """A person deleted permanently: each of their identifier and name keys, hashed."""
    key = salt(db, create=True)
    db.executemany('INSERT OR IGNORE INTO forgotten_people(digest,created_at) VALUES(?,?)', [(digest(key, k), now) for k in set(keys)])


def remember_private(db, addresses, now):
    """Someone kept private from the team (machine/shared_graph/private.py) is deleted permanently: mail from others that
    they are on stays, and stays with the owner. As hashes of their own, told from the others by nobody who reads them,
    so a backup's journal carries them too; one of a fixed text says there are any (private)."""
    if addresses:
        remember(db, {'private:' + a for a in addresses} | {'private:'}, now)


def private(db):
    """address -> True when that was the address of someone kept private who was deleted permanently, or None while
    there is nobody like that (what almost every Machine has: no message is read for it then)."""
    try:
        key = salt(db)
        if not key or not db.execute('SELECT 1 FROM forgotten_people WHERE digest=?', (digest(key, 'private:'),)).fetchone():
            return None
        digests = set(all_digests(db))
    except sqlite3.OperationalError:
        return None
    found = functools.lru_cache(maxsize=50_000)(lambda address: digest(key, 'private:' + address) in digests)
    found.mark = hashlib.blake2b(repr((key, sorted(digests))).encode(), digest_size=16).hexdigest()  # whose answers these are (machine/shared_graph/messages.py)
    return found


def unforget(db, keys):
    """The owner added someone back by hand: those keys no longer keep them out."""
    if key := salt(db):
        db.executemany('DELETE FROM forgotten_people WHERE digest=?', [(digest(key, k),) for k in set(keys)])


def restore(db, key, digests, at):
    """A restored Machine takes the hashes of the people deleted after its snapshot (a backup's journal). False when
    this Machine already has another key: the journal is then another Machine's and nothing is added."""
    db.execute('INSERT OR IGNORE INTO forgotten_salt(id,salt) VALUES(1,?)', (key,))
    if salt(db) != key:
        return False
    db.executemany('INSERT OR IGNORE INTO forgotten_people(digest,created_at) VALUES(?,?)', [(d, at) for d in digests])
    return True
