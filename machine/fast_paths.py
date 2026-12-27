"""How often each quick way to a to-do's draft is tried, works, or passes on to the full run, per UTC day, so one that
never works is noticed within days. Counts, seconds and fixed words only, in the day's speed numbers (speed_days.py).

- reply, ahead, opened, other: a plain reply in one model turn (app/one_turn.py), by who asked: the owner's press, a draft
  ahead, a to-do they opened, anything else. change: their Change of a draft in one turn (app/one_turn_change.py).
- full: runs that went the full way, to hold the others against.

Each path is `worked`, or passed on by a turn that was asked (its reason), or `skip_` and why the turn wasn't asked at all.
Once a day the service log has one line a path (told), and the health report has the same numbers (report).

worth_a_press() reads the same counts: a press waits for a turn that then passes on, a draft ahead keeps nobody waiting.
So once there are enough tries, a press only gets one where they work out often enough."""
from __future__ import annotations

import collections
import datetime as dt
import json
import re

from machine import load_speed, speed_days
from machine.config import LOG
from timeutil import clock

LAYER = 1
PATHS = ('reply', 'change', 'ahead', 'opened', 'other', 'full')
REPLIES = ('reply', 'ahead', 'opened')  # the same turn, whoever asked
WORKED, NOT_ASKED = 'worked', 'skip_'
OUTCOME = re.compile(r'[a-z][a-z_]{0,39}')
TRIES, WORKS = 8, 5  # so many tries before their share counts, and one in so many has to work for a press to wait for one
TOLD = 'path_told'   # the row that says a day's lines are in the log


def note(path, outcome, seconds=0.0):
    """One draft that came, or didn't, by `path`. seconds: its turn's, for `full` the start to its saved result."""
    if path in PATHS:
        speed_days.note(f"{speed_days.PATH}{path}:{outcome if OUTCOME.fullmatch(str(outcome)) else 'failed'}", seconds)


def _rows(db, since):
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='speed_days'").fetchone():
        return []
    return db.execute('SELECT day,what,n,longest,bins FROM speed_days WHERE day>=? AND what LIKE ? ORDER BY day,what', (since, speed_days.PATH + '%')).fetchall()


def days(db, since):
    """[{'day', 'path', 'tries', 'worked', 'handed_over': {why: n}, 'not_tried': {why: n}, 'middle': of the tries, in seconds}]"""
    found, bins, longest = {}, collections.defaultdict(collections.Counter), collections.Counter()
    for day, what, n, most, kept in _rows(db, since):
        _, path, outcome = what.split(':', 2)
        key = day, path
        entry = found.setdefault(key, {'day': day, 'path': path, 'tries': 0, 'worked': 0, 'handed_over': {}, 'not_tried': {}})
        if outcome.startswith(NOT_ASKED):
            entry['not_tried'][outcome[len(NOT_ASKED):]] = n
            continue
        entry['tries'] += n
        bins[key].update(json.loads(kept))
        longest[key] = max(longest[key], most)
        if outcome == WORKED:
            entry['worked'] = n
        else:
            entry['handed_over'][outcome] = n
    return [{**entry, 'middle': round(min(load_speed.percentile(bins[key], 0.5) / 1000, longest[key]), 1) if entry['tries'] else None}
            for key, entry in found.items()]


def worth_a_press(db):
    """Whether a press may wait for the one turn: while there are few tries yet, or enough of them worked."""
    tries = worked = 0
    for _, what, n, *_ in _rows(db, ''):
        _, path, outcome = what.split(':', 2)
        if path in REPLIES and not outcome.startswith(NOT_ASKED):
            tries, worked = tries + n, worked + (n if outcome == WORKED else 0)
    return tries < TRIES or worked * WORKS >= tries


def told(connect):
    """The lines of the days that are over, once each, also after a restart."""
    today = clock().astimezone(dt.timezone.utc).date().isoformat()
    with connect() as db:
        waiting = [d for d in days(db, '') if d['day'] < today and not db.execute('SELECT 1 FROM speed_days WHERE day=? AND what=?', (d['day'], TOLD)).fetchone()]
        if not waiting:
            return
        db.executemany("INSERT OR IGNORE INTO speed_days(day,what,n,seconds,longest,bins) VALUES(?,?,1,0,0,'{}')", sorted({(d['day'], TOLD) for d in waiting}))
    counted = lambda whys: ','.join(f'{why}:{n}' for why, n in sorted(whys.items(), key=lambda x: (-x[1], x[0]))) or '-'
    for d in waiting:
        LOG.info('fast path day=%s path=%s tries=%s worked=%s handed_over=%s not_tried=%s middle=%s', d['day'], d['path'], d['tries'], d['worked'],
                 counted(d['handed_over']), counted(d['not_tried']), '-' if d['middle'] is None else f"{d['middle']}s")
