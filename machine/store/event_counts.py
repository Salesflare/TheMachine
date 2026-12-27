"""How many messages each connection has, kept up to date instead of counted again: every message that comes in moves the
dashboard's numbers, and counting them all each time cost more the more there were.

New ids are counted on top of what was counted before. What changes the numbers in any other way (a message deleted, or
moved to another connection or into the history, or one put in under an earlier id) changes the number events_moved
(stamps.watch_events_moved), and all are counted again. So does another message where the last one counted was: a backup
put back in the same place, with new messages since.

What was counted is also saved in the database now and then (save), so the first list after a start counts on from there:
with the database not in memory, counting them all was half of that list's wait. A saved count is held to the same two
checks as one in memory."""
import collections
import hashlib
import json
import threading

LAYER = 0
TOP_UP = 5000  # more new ones than this: counted again from the index, which is as fast

SAVE_EVERY = 1000  # new ones since the last save: the next start has at most a few times that to count on
TABLE = ('CREATE TABLE IF NOT EXISTS event_counts_saved(id INTEGER PRIMARY KEY CHECK(id=1),moved INTEGER NOT NULL,last INTEGER NOT NULL,'
         'message TEXT NOT NULL,counts TEXT NOT NULL)')

_KEPT, _LOCK = {}, threading.Lock()  # {database file: (events_moved, last id counted, that message's mark, all, new signals)}


def ensure(db):
    db.execute(TABLE)


def save(connect):
    """What is kept in memory for this database, written when it says enough more than what was saved. Counts nothing."""
    with connect() as db:
        with _LOCK:
            kept = _KEPT.get(_path(db))
        row = db.execute('SELECT moved,last FROM event_counts_saved').fetchone()
        if not kept or row and row[0] == kept[0] and kept[1] < row[1] + SAVE_EVERY:
            return
        moved, last, message, everything, signals = kept
        db.execute('INSERT OR REPLACE INTO event_counts_saved(id,moved,last,message,counts) VALUES(1,?,?,?,?)',
                   (moved, last, message, json.dumps([everything, signals], sort_keys=True)))


def _saved(db):
    """The same as saved, or None: whether it still holds is by_account's to check."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='event_counts_saved'").fetchone():
        return None
    row = db.execute('SELECT moved,last,message,counts FROM event_counts_saved').fetchone()
    try:
        return row and (row[0], row[1], row[2], *map(collections.Counter, json.loads(row[3])))
    except (ValueError, TypeError):
        return None


def _path(db):
    return next((r[2] for r in db.execute('PRAGMA database_list').fetchall() if r[1] == 'main'), '')


def _message(db, id):
    """What tells this message from another one under its id: a fingerprint, none of its words."""
    row = db.execute('SELECT account_id,source_id,ingested_at FROM events WHERE id=?', (id,)).fetchone()
    return hashlib.sha256(repr(tuple(row or ())).encode()).hexdigest()


def by_account(db):
    """({connection: its messages, the history's too}, {connection: its new signals}), as this connection sees them."""
    path = _path(db)
    watched = path and not db.in_transaction and db.execute("SELECT 1 FROM sqlite_master WHERE type='trigger' AND name='stamp_events_moved_delete'").fetchone()
    if not watched:  # a database without the counter, or changes of its own not in yet: counted, nothing kept
        return _counted(db)
    # in one read: whatever goes or moves after it changes events_moved, and the next ask counts again
    moved, last = db.execute("SELECT (SELECT n FROM data_stamps WHERE name='events_moved'),(SELECT coalesce(max(id),0) FROM events)").fetchone()
    with _LOCK:
        kept = _KEPT.get(path)
    if moved is None:
        return _counted(db)
    kept = kept or _saved(db)  # the first ask since the start
    if kept and kept[0] == moved and kept[1] <= last <= kept[1] + TOP_UP and _message(db, kept[1]) == kept[2]:
        everything, signals = (a + b for a, b in zip(kept[3:], _counted(db, kept[1], last))) if last > kept[1] else kept[3:]
    else:
        everything, signals = _counted(db, 0, last)
    with _LOCK:
        _KEPT[path] = (moved, last, _message(db, last), everything, signals)
        while len(_KEPT) > 4:  # one service has one; tests many
            _KEPT.pop(next(iter(_KEPT)))
    return everything, signals


def last_known(db):
    """{connection: its messages} as last counted, perhaps some time ago; {} when they never were. For choosing how to look, never to show: it counts nothing."""
    with _LOCK:
        kept = _KEPT.get(_path(db))
    kept = kept or _saved(db)
    return dict(kept[3]) if kept else {}


def _counted(db, after=0, last=None):
    """The same two, of the ids past `after` up to `last` (all without): a few by their id, all from the indexes alone."""
    few = after > 0
    span, ids = (' AND id>? AND id<=?', (after, last)) if few else (' AND id<=?', (last,)) if last is not None else ('', ())
    all_, new = ('NOT INDEXED',) * 2 if few else ('INDEXED BY events_account_time', 'INDEXED BY events_signal_counts')
    count = lambda index, where: collections.Counter({r[0]: r[1] for r in db.execute(
        f'SELECT account_id,count(*) FROM events {index} WHERE {where}{span} GROUP BY account_id', ids).fetchall()})
    return count(all_, '1'), count(new, 'history=0')
