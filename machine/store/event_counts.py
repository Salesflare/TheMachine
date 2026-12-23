"""How many messages each connection has, kept up to date instead of counted again: every message that comes in moves the
dashboard's numbers, and counting them all each time cost more the more there were.

New ids are counted on top of what was counted before. What changes the numbers in any other way (a message deleted, or
moved to another connection or into the history, or one put in under an earlier id) changes the number events_moved
(stamps.watch_events_moved), and all are counted again. So does another message where the last one counted was: a backup
put back in the same place, with new messages since."""
import collections
import threading

LAYER = 0
TOP_UP = 5000  # more new ones than this: counted again from the index, which is as fast

_KEPT, _LOCK = {}, threading.Lock()  # {database file: (events_moved, last id counted, that message, all, new signals)}


def by_account(db):
    """({connection: its messages, the history's too}, {connection: its new signals}), as this connection sees them."""
    path = next((r[2] for r in db.execute('PRAGMA database_list').fetchall() if r[1] == 'main'), '')
    watched = path and not db.in_transaction and db.execute("SELECT 1 FROM sqlite_master WHERE type='trigger' AND name='stamp_events_moved_delete'").fetchone()
    if not watched:  # a database without the counter, or changes of its own not in yet: counted, nothing kept
        return _counted(db)
    # in one read: whatever goes or moves after it changes events_moved, and the next ask counts again
    moved, last = db.execute("SELECT (SELECT n FROM data_stamps WHERE name='events_moved'),(SELECT coalesce(max(id),0) FROM events)").fetchone()
    with _LOCK:
        kept = _KEPT.get(path)
    if moved is None:
        return _counted(db)
    message = lambda id: tuple(db.execute('SELECT account_id,source_id,ingested_at FROM events WHERE id=?', (id,)).fetchone() or ())
    if kept and kept[0] == moved and kept[1] <= last <= kept[1] + TOP_UP and message(kept[1]) == kept[2]:
        everything, signals = (a + b for a, b in zip(kept[3:], _counted(db, kept[1], last))) if last > kept[1] else kept[3:]
    else:
        everything, signals = _counted(db, 0, last)
    with _LOCK:
        _KEPT[path] = (moved, last, message(last), everything, signals)
        while len(_KEPT) > 4:  # one service has one; tests many
            _KEPT.pop(next(iter(_KEPT)))
    return everything, signals


def _counted(db, after=0, last=None):
    """The same two, of the ids past `after` up to `last` (all without): a few by their id, all from the indexes alone."""
    few = after > 0
    span, ids = (' AND id>? AND id<=?', (after, last)) if few else (' AND id<=?', (last,)) if last is not None else ('', ())
    all_, new = ('NOT INDEXED',) * 2 if few else ('INDEXED BY events_account_time', 'INDEXED BY events_signal_counts')
    count = lambda index, where: collections.Counter({r[0]: r[1] for r in db.execute(
        f'SELECT account_id,count(*) FROM events {index} WHERE {where}{span} GROUP BY account_id', ids).fetchall()})
    return count(all_, '1'), count(new, 'history=0')
