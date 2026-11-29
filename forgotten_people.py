"""People deleted permanently (the owner's right to have someone forgotten, GDPR art. 17): what stays is a keyed hash
of each of their identifiers, so they are never added, looked up or learned again. graph.delete_person decides who
and what goes; this module owns the two tables that remember it (forgotten_people, forgotten_salt) and every write
to them: a deletion, a person the owner adds back, and a restore applying a backup's journal (backup.py)."""
from __future__ import annotations

import functools
import hashlib
import hmac
import secrets
import sqlite3

SCHEMA = '''
CREATE TABLE IF NOT EXISTS forgotten_people(digest TEXT PRIMARY KEY,created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS forgotten_salt(id INTEGER PRIMARY KEY CHECK(id=1),salt TEXT NOT NULL);
'''


def ensure(db):
    db.executescript(SCHEMA)


def salt(db, create=False):
    """This Machine's key for the hashes: made on the first deletion, never changed."""
    row = db.execute('SELECT salt FROM forgotten_salt WHERE id=1').fetchone()
    if row or not create:
        return row[0] if row else None
    made = secrets.token_hex(32)
    db.execute('INSERT INTO forgotten_salt(id,salt) VALUES(1,?)', (made,))
    return made


def digest(key, identifier):
    return hmac.new(bytes.fromhex(key), ' '.join(str(identifier).split()).casefold().encode(), hashlib.sha256).hexdigest()


def anyone(db):
    try:
        return bool(db.execute('SELECT 1 FROM forgotten_people LIMIT 1').fetchone())
    except sqlite3.OperationalError:
        return False


def check(db):
    """A check, identifier -> True when that person was deleted permanently. Cheap when nobody was."""
    try:
        digests = set(all_digests(db))
        key = salt(db) if digests else None
    except sqlite3.OperationalError:
        digests, key = set(), None
    if not digests or not key:
        return lambda identifier: False
    return functools.lru_cache(maxsize=None)(lambda identifier: digest(key, identifier) in digests)  # once per identifier and build


def all_digests(db):
    return sorted(r[0] for r in db.execute('SELECT digest FROM forgotten_people'))


def remember(db, keys, now):
    """A person deleted permanently: each of their identifier and name keys, hashed."""
    key = salt(db, create=True)
    db.executemany('INSERT OR IGNORE INTO forgotten_people(digest,created_at) VALUES(?,?)', [(digest(key, k), now) for k in set(keys)])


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
