"""Work of the owner's that should be going on and that nobody does: for whoever watches a Machine that works without OpenClaw
(openclaw_switch.follow), where our own engine is the only one. Times and kinds only, never what it is about.

What waits by design doesn't count: a usage limit, the night, a pause the review worker or the routines' worker names (the usage
budget, another routine that runs first), a time to try again."""
import contextlib
import datetime as dt
import sqlite3
from pathlib import Path

import timeutil

LAYER = 4  # knows the review worker's own pace
DAY = dt.timedelta(days=1)
# A start that got no answer is tried again each minute (openclaw_unavailable); one our engine refused stays with its to-do.
TODOS = """SELECT coalesce(started_at,created_at) FROM preparations WHERE status='starting' AND error='openclaw_unavailable'
    UNION ALL SELECT updated_at FROM preparations WHERE status='blocked' AND error='engine_cannot'
    UNION ALL SELECT max(p.created_at,p.updated_at) FROM preparations p JOIN decisions d ON d.id=p.decision_id AND d.choice IN ('accept','other','retry','continue')
      WHERE p.status='queued' AND p.error IS NULL AND p.retry_at IS NULL AND p.provider_wait IS NULL AND NOT EXISTS(SELECT 1 FROM preparations WHERE status='running')"""
REVIEWS = "SELECT started_at FROM review_runs WHERE status IN ('starting','recovering') AND error='openclaw_unavailable'"
ROUTINES = "SELECT started_at FROM routine_runs WHERE state='running' AND admitted_at IS NULL AND retry_at IS NULL"
ROUTINES_REFUSED = "SELECT finished_at FROM routine_runs WHERE state='failed' AND error='engine_cannot'"
ROUTINES_SAID = dt.timedelta(minutes=25)  # its worker looks every half minute and writes at least every ten: older, it stopped looking


def has(db, table):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone())


def oldest(config, now=None):
    """{'what': 'to-do', 'review' or 'routine', 'since', 'count'} of what waits longest; None: nothing does. {'what': 'unread'} when that can't be told."""
    now = now or timeutil.clock()
    try:
        with contextlib.closing(sqlite3.connect(f'file:{Path(config["database"]).expanduser()}?mode=ro', uri=True, timeout=5)) as db:
            found = [(at, what) for what, look in (('to-do', _rows(TODOS, 'preparations', 'decisions')), ('review', _reviews(config, now)), ('routine', _routines(now)))
                     for at in look(db) if now - DAY < at <= now]
    except (KeyError, sqlite3.Error):
        return {'what': 'unread', 'since': None, 'count': 0}
    if not found:
        return None
    at, what = min(found)
    return {'what': what, 'since': at.isoformat(timespec='seconds'), 'count': len(found)}


def _rows(sql, *tables):
    return lambda db: [dt.datetime.fromisoformat(row[0]) for row in db.execute(sql) if row[0]] if all(has(db, t) for t in tables) else []


def _routines(now):
    def look(db):
        from machine.store import review_pause
        refused, left = _rows(ROUTINES_REFUSED, 'routine_runs')(db), _rows(ROUTINES, 'routine_runs')(db)
        said = review_pause.report(db, review_pause.ROUTINES) if left and has(db, 'milestones') else None
        if said and said['window'] and now - dt.datetime.fromisoformat(said['checked_at']) <= ROUTINES_SAID:
            return refused
        free = said and review_pause.free_since(db, review_pause.ROUTINES)  # it waited by design until then
        return refused + [max(at, dt.datetime.fromisoformat(free)) if free else at for at in left]
    return look


def _reviews(config, now):
    def look(db):
        from machine import message_seal
        from machine.app.first_look import review_max_wait
        from machine.store import review_pause, review_wait
        if not has(db, 'review_runs'):
            return []
        left, settings = _rows(REVIEWS, 'review_runs')(db), config.get('review_worker') or {}
        if left or not settings.get('enabled') or not all(has(db, t) for t in ('events', 'milestones')) \
                or db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') LIMIT 1").fetchone():
            return left
        said = review_pause.report(db)
        if not said or said['window'] or now - dt.datetime.fromisoformat(said['checked_at']) > dt.timedelta(hours=1):
            return []  # they wait by design, or the worker hasn't looked: the watch on reviews tells that one
        wait = review_max_wait(settings)
        if message_seal.is_protected(db):  # no key here, so a newsletter can't be told from a person's message: all get the longer wait
            wait = max(wait, review_wait.batch_wait(settings))
        db.row_factory = sqlite3.Row
        try:
            due = review_wait.hold(db, settings, wait, review_wait.connected(config.get('accounts')))
        finally:
            db.row_factory = None
        return [due] if due else []
    return look
