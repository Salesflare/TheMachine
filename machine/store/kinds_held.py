"""Which kinds of message each account ever held: a message list of some kinds (machine/search/newest.py) looks only in
the accounts that can have one, and a channel nobody has is answered at once, where it read every message to find none.

It may name a kind an account no longer has, never miss one it has: a trigger adds each new pair, whoever writes the
message, and nothing is taken out when messages go. The pairs of the messages there already are read once, after the first
list (fill, from serve.py). Until then every account counts, as before. Derived only."""
import json

TABLE = "CREATE TABLE IF NOT EXISTS kinds_held(account_id TEXT NOT NULL,kind TEXT NOT NULL,PRIMARY KEY(account_id,kind)) WITHOUT ROWID"
NEW = ('CREATE TRIGGER kinds_held_new AFTER INSERT ON events '
       'WHEN NOT EXISTS(SELECT 1 FROM kinds_held WHERE account_id=new.account_id AND kind=new.kind) BEGIN '
       'INSERT OR IGNORE INTO kinds_held(account_id,kind) VALUES(new.account_id,new.kind); END')
MOVED = ('CREATE TRIGGER kinds_held_moved AFTER UPDATE OF account_id,kind ON events '
         'WHEN NOT EXISTS(SELECT 1 FROM kinds_held WHERE account_id=new.account_id AND kind=new.kind) BEGIN '
         'INSERT OR IGNORE INTO kinds_held(account_id,kind) VALUES(new.account_id,new.kind); END')
TRIGGERS = {'kinds_held_new': NEW, 'kinds_held_moved': MOVED}
ALL = ('', '')  # the row that says every message there was has been counted


def ensure(db):
    """The table and its triggers, at a start. When one was missing, what is there counts for nothing until fill."""
    have = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'kinds_held%'")}
    db.execute(TABLE)
    for name, sql in TRIGGERS.items():
        if name not in have:
            db.execute(sql)
    if {'kinds_held', *TRIGGERS} - have:
        db.execute('DELETE FROM kinds_held')
        if not db.execute('SELECT 1 FROM events LIMIT 1').fetchone():
            db.execute('INSERT INTO kinds_held(account_id,kind) VALUES(?,?)', ALL)


def fill(connect):
    """The messages there already, once: one read, which holds up nobody, then one write of a few rows. Stopped halfway,
    the next start does it. A message that comes in meanwhile is the trigger's. Later starts only drop accounts that are gone."""
    with connect() as db:
        pairs = [] if filled(db) else [tuple(r) for r in db.execute('SELECT DISTINCT account_id,kind FROM events')] + [ALL]
    with connect() as db:
        if pairs:
            db.executemany('INSERT OR IGNORE INTO kinds_held(account_id,kind) VALUES(?,?)', pairs)
        gone = [r[0] for r in db.execute("SELECT DISTINCT account_id FROM kinds_held h WHERE account_id<>'' "
                                         'AND NOT EXISTS(SELECT 1 FROM events e WHERE e.account_id=h.account_id)')]
        if gone:
            db.executemany('DELETE FROM kinds_held WHERE account_id=? AND NOT EXISTS(SELECT 1 FROM events WHERE account_id=?)', [(a, a) for a in gone])


def filled(db):
    return db.execute('SELECT 1 FROM kinds_held WHERE account_id=? AND kind=?', ALL).fetchone() is not None


def accounts(db, among, kinds):
    """The accounts among these that can hold a message of one of these kinds, in the same order."""
    if not filled(db):
        return list(among)
    held = {r[0] for r in db.execute('SELECT DISTINCT account_id FROM kinds_held WHERE kind IN (SELECT value FROM json_each(?))', (json.dumps(list(kinds)),))}
    return [a for a in among if a in held]
