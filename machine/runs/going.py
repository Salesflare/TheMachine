"""Background runs that go on right now: reviews of new messages, what The Machine learns about its owner, routines, and
whatever else our own engine works on. For `assistant busy` and for a switch of OpenClaw (machine/openclaw_switch.py).

The app may have been killed in the middle of one. It ends such a run itself once it is up again; until then, and with the
app down, a row that nothing moved for LEFT minutes is no run any more, so it never holds back an update or a switch."""
import datetime as dt
import sqlite3

from machine import timeutil

LEFT = 45     # longer than any of these may take, its stop included (a review 35 minutes, the others 20 to 30)
SILENT = 15   # a run of our engine keeps each step it takes; one model call or tool never takes this long
# What waits for its turn (never sent, or a routine the runner hasn't taken) is not running: a restart cuts nothing off.
TABLES = (
    ('review_runs', "SELECT run_id,status,updated_at FROM review_runs WHERE status IN ('starting','running','recovering')"),
    ('profile_runs', "SELECT run_id,status,updated_at FROM profile_runs WHERE status='running' OR status='starting' AND attempts>0"),
    ('routine_runs', "SELECT id,state,admitted_at FROM routine_runs WHERE state='running' AND admitted_at IS NOT NULL"))
ENGINE = ("SELECT id,'running',max(at,coalesce((SELECT max(at) FROM runtime_items i WHERE i.run_id=r.id),'')) "
          'FROM runtime_runs r WHERE status IS NULL AND NOT gone')


def background(db, now=None):
    """{table: [{'id', 'status', 'suggestion_id': None}]} of the app's own background runs."""
    return {name: _live(db, sql, LEFT, now) for name, sql in TABLES}


def engine(db, told=(), now=None):
    """The same for our engine's runs that are not among `told`, the ids listed already."""
    return [row for row in _live(db, ENGINE, SILENT, now) if row['id'] not in set(told)]


def _live(db, sql, minutes, now):
    try:
        rows = db.execute(sql).fetchall()
    except sqlite3.OperationalError as error:
        if 'no such table' in str(error):  # one this install doesn't have yet
            return []
        raise
    since = (now or timeutil.clock()) - dt.timedelta(minutes=minutes)
    return [{'id': ident, 'suggestion_id': None, 'status': status} for ident, status, at in rows if dt.datetime.fromisoformat(at) > since]
