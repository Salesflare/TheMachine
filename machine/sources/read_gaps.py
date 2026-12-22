"""Stretches of time a connection's live reads left out, read afterwards in the background (HistoryApp.history_gaps).

A live read starts a week back at most (config bootstrap_days). When the last good read is longer ago than that (the
computer was off, the Machine paused, a sign-in expired), what happened in between is noted here as the live read
begins (outage), GAP_DAYS back at most, and the history worker reads it with the source's own history reader: after the
live messages, newest first, a page at a time, at history's pace and under its holds. Unlike history, what it brings in
is new to the owner: `signals` 1, so it is reviewed, except what is over a month old by then (gmail.late).

`signals` 0 is a stretch of history itself, for one read once more (the day before the first import)."""
import datetime as dt
import json

GAP_DAYS = 90
MARGIN = dt.timedelta(minutes=10)  # read again on either side: what arrived as the last good read ran, and as this one starts
ARRIVING_DAYS = 7  # after an outage a phone or a linked service hands over its backlog late, this long at most (arrived)


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS read_gaps(id INTEGER PRIMARY KEY,account_id TEXT NOT NULL,after TEXT NOT NULL,'
               'before TEXT NOT NULL,signals INTEGER NOT NULL DEFAULT 1,state TEXT NOT NULL,noted_at TEXT NOT NULL,'
               'updated_at TEXT NOT NULL,done_at TEXT)')


def note(db, account_id, after, before, at, signals=True, state=None):
    """A stretch to read. One that meets an open gap of the same connection is joined with it, from its newest again
    (what is here already is never read twice into the database)."""
    for row in db.execute('SELECT id,after,before FROM read_gaps WHERE account_id=? AND signals=? AND done_at IS NULL', (account_id, int(signals))).fetchall():
        if row['after'] <= before and after <= row['before']:
            after, before = min(after, row['after']), max(before, row['before'])
            db.execute('DELETE FROM read_gaps WHERE id=?', (row['id'],))
    db.execute("INSERT INTO read_gaps(account_id,after,before,signals,state,noted_at,updated_at) VALUES(?,?,?,?,?,?,'')",
               (account_id, after, before, int(signals), json.dumps(state or {}, sort_keys=True), at))


def outage(store, config, account_id, stamp, *, margin_days=0, state=None):
    """Called as a live read begins, before it saves anything: when the last good read is longer ago than the live
    window, the time between the two is noted (to margin_days inside the window, for a source whose live reads take
    that long to get to all of it). stamp: an aware datetime. Whether there was one."""
    days = int(config.get('bootstrap_days', 7))
    with store.connect() as db:
        row = db.execute('SELECT last_success FROM checkpoints WHERE account_id=?', (account_id,)).fetchone()
        try:
            last = dt.datetime.fromisoformat(row['last_success'])
        except (TypeError, ValueError):  # never read: the first import is on its way
            return False
        start = stamp - dt.timedelta(days=days)
        if last >= start:
            return False
        after = max(last - MARGIN, stamp - dt.timedelta(days=GAP_DAYS))
        note(db, account_id, after.isoformat(), (start + MARGIN + dt.timedelta(days=margin_days)).isoformat(), stamp.isoformat(), state=state)
    return True


def arriving(db, account_id, stamp):
    """Where the last outage began, while its messages may still be arriving late; else None."""
    row = db.execute('SELECT min(after) FROM read_gaps WHERE account_id=? AND signals=1 AND noted_at>=?',
                     (account_id, (stamp - dt.timedelta(days=ARRIVING_DAYS)).isoformat())).fetchone()
    return dt.datetime.fromisoformat(row[0]) if row[0] else None


def arrived(db, account_id, oldest, before, stamp):
    """Messages of the outage came in only now, the oldest at `oldest`: that stretch is read (again), up to `before`."""
    since = arriving(db, account_id, stamp)
    if since and oldest < before:
        note(db, account_id, max(since, oldest).isoformat(), before.isoformat(), stamp.isoformat())


def open_gaps(db):
    """Every stretch still to read, the one whose last step is longest ago first."""
    return [{**dict(r), 'state': json.loads(r['state'])} for r in
            db.execute('SELECT id,account_id,after,before,signals,state FROM read_gaps WHERE done_at IS NULL ORDER BY updated_at,before DESC')]


def save(db, gap_id, state, at, done=False):
    db.execute('UPDATE read_gaps SET state=?,updated_at=?,done_at=? WHERE id=?', (json.dumps(state, sort_keys=True), at, at if done else None, gap_id))
