"""How fast this Machine's own work went, per UTC day, for the hosted health report (activity_report's `speed`): counts and
seconds only, never a path, a title, a name or content. A self-hosted Machine keeps it to itself.

    {'size': 'large', 'days': [{'day': '2026-12-23', 'what': 'graph', 'n': 12, 'seconds': 380, 'longest': 56, 'middle': 31}, ...]}

- size: a rough class by the messages kept (SIZES), never how many: a large Machine is compared with other large ones.
- slow_list, slow_other: requests over SLOW_REQUEST_SECONDS, the to-do list and every other.
- first_list: the first to-do list after each start, however quick.
- graph: Graph builds. context, first_call: how long a to-do's run gathered what it starts with, and how long it then
  took until its first tool call. Of the day's longest start also `part` and `part_seconds`: what took longest in it, by a
  name of PARTS (start_message.py marks them; what isn't in the list is 'other').
- review_20, review_60, review_120: reviews that finished their batch, by how many messages it held (up to 20, up to 60,
  more), and how long each took.
- long_<reason>: finished reviews that ran as a whole agent turn, with several calls, instead of one short call, by the first
  reason why (LONG, machine/app/review_loop.py WHY): each costs many times a short one. They count in review_20 and so on too.
- graph_check: the lists Graph builds read held against the messages (machine/graph/held.py); the latest day with one is
  when they were last checked.
- fast paths to a draft are in the same table and not in `days` (machine/fast_paths.py).
- cpu: the CPU seconds of the workers that log them (timing.StepCpu); n is how many ten-minute spans.

note() only counts in memory, so nothing it times waits for the database; keep() writes it every few minutes."""
from __future__ import annotations

import collections
import datetime as dt
import json
import threading

from machine import load_speed
from timeutil import clock

LAYER = 0
DAYS, KEEP_DAYS = 7, 8
# As cloud/work_speed.py knows them (the cloud repository), LONG and PARTS too: a new name goes in both
LONG = ('sorting', 'fitting', 'backfill', 'boards', 'orgs', 'roles', 'unnamed', 'slipped', 'next_steps', 'failed', 'learning', 'body_unread', 'no_room')
WHAT = ('slow_list', 'slow_other', 'first_list', 'graph', 'context', 'first_call', 'cpu', 'review_20', 'review_60', 'review_120', 'graph_check',
        *('long_' + reason for reason in LONG))
PARTS = frozenset(('before', 'rules', 'facts', 'style', 'gaps', 'base', 'related', 'notes', 'files', 'results', 'team', 'records', 'status', 'history',
                   'newer', 'skills', 'hint', 'inline', 'turn', 'other'))
PATH = 'path:'  # a row a quick way to a draft and how it ended (machine/fast_paths.py), never in `days`
PART = 'context_part:'  # a row a part, in the same table: its seconds in the longest start (longest) it took the most of
SIZES = ((100_000, 'small'), (300_000, 'medium'))  # under this many messages; above: large
_lock, _waiting, _parts = threading.Lock(), collections.defaultdict(list), {}  # _parts: {day: (a start's seconds, its slowest part, that part's seconds)}


def note(what, seconds, day=None):
    if (what in WHAT or what.startswith(PATH)) and isinstance(seconds, (int, float)) and seconds >= 0:
        with _lock:
            _waiting[day or clock().astimezone(dt.timezone.utc).date().isoformat(), what].append(float(seconds))


def start(seconds, spans, day=None):
    """One start of a to-do's run. spans: {part: seconds}, empty for one that was put together before."""
    note('context', seconds, day)
    name, took = max(((k, v) for k, v in spans.items() if v > 0), key=lambda x: x[1], default=(None, 0))
    if name and seconds >= 0:
        with _lock:
            key, found = day or clock().astimezone(dt.timezone.utc).date().isoformat(), (float(seconds), name if name in PARTS else 'other', float(took))
            _parts[key] = max(_parts.get(key, found), found)


def review(messages, seconds, reason=None):
    """One finished review, in its size class, and by its reason when it was a long one."""
    if messages > 0:
        note('review_20' if messages <= 20 else 'review_60' if messages <= 60 else 'review_120', seconds)
        note(f'long_{reason}', seconds)  # none, or one that isn't in the list: not counted


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS speed_days(day TEXT NOT NULL,what TEXT NOT NULL,n INTEGER NOT NULL,seconds REAL NOT NULL,'
               'longest REAL NOT NULL,bins TEXT NOT NULL,PRIMARY KEY(day,what))')


def keep(connect):
    """What was noted since the last time, into the database. Kept for the next time when it can't be written now."""
    with _lock:
        found, parts = dict(_waiting), dict(_parts)
        _waiting.clear()
        _parts.clear()
    if not found:
        return
    try:
        with connect() as db:
            ensure(db)
            db.execute('BEGIN IMMEDIATE')
            for (day, what), took in found.items():
                row = db.execute('SELECT bins FROM speed_days WHERE day=? AND what=?', (day, what)).fetchone()
                bins = collections.Counter(json.loads(row[0]) if row else {})
                bins.update(str(load_speed.step_of(s * 1000)) for s in took)
                db.execute('INSERT INTO speed_days(day,what,n,seconds,longest,bins) VALUES(?,?,?,?,?,?) ON CONFLICT(day,what) DO UPDATE SET '
                           'n=n+excluded.n,seconds=seconds+excluded.seconds,longest=max(longest,excluded.longest),bins=excluded.bins',
                           (day, what, len(took), sum(took), max(took), json.dumps(bins, sort_keys=True)))
            for day, (longest, name, took) in parts.items():
                db.execute('INSERT INTO speed_days(day,what,n,seconds,longest,bins) VALUES(?,?,1,?,?,?) ON CONFLICT(day,what) DO UPDATE SET '
                           'seconds=excluded.seconds,longest=excluded.longest WHERE excluded.longest>longest', (day, PART + name, took, longest, '{}'))
            oldest = dt.date.fromisoformat(max(day for day, _ in found)) - dt.timedelta(days=KEEP_DAYS)
            db.execute('DELETE FROM speed_days WHERE day<?', (oldest.isoformat(),))
    except Exception:
        with _lock:
            for key, took in found.items():
                _waiting[key][:0] = took
            for day, one in parts.items():
                _parts[day] = max(_parts.get(day, one), one)
        raise


def mark(db, days, what):
    """The days that don't have this mark yet; they have it now."""
    fresh = {day for day in days if not db.execute('SELECT 1 FROM speed_days WHERE day=? AND what=?', (day, what)).fetchone()}
    if fresh:
        db.executemany("INSERT OR IGNORE INTO speed_days(day,what,n,seconds,longest,bins) VALUES(?,?,1,0,0,'{}')", [(day, what) for day in sorted(fresh)])
    return fresh


def size(db):
    """The class of this Machine by its messages. The newest id says enough for a small one; else they are counted, no
    further than the largest class begins."""
    if (db.execute('SELECT max(id) FROM events').fetchone()[0] or 0) < SIZES[0][0]:
        return SIZES[0][1]
    n = db.execute('SELECT count(*) FROM (SELECT 1 FROM events LIMIT ?)', (SIZES[-1][0],)).fetchone()[0]
    return next((name for under, name in SIZES if n < under), 'large')


def report(db, current):
    """`db`: a plain sqlite3 connection to the events database. current: ISO time. {} before anything was kept."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='speed_days'").fetchone():
        return {}
    today = dt.datetime.fromisoformat(current).astimezone(dt.timezone.utc).date()
    rows = db.execute('SELECT day,what,n,seconds,longest,bins FROM speed_days WHERE day>=? ORDER BY day,what',
                      ((today - dt.timedelta(days=DAYS - 1)).isoformat(),)).fetchall()
    days = [{'day': day, 'what': what, 'n': n, 'seconds': round(seconds), 'longest': round(longest, 1),
             'middle': round(min(load_speed.percentile(json.loads(bins), 0.5) / 1000, longest), 1)}
            for day, what, n, seconds, longest, bins in rows if what in WHAT]
    parts = {}
    for day, what, _, seconds, longest, _ in rows:
        if what.startswith(PART):
            parts[day] = max(parts.get(day, (0, '', 0)), (longest, what[len(PART):], seconds))
    for entry in days:
        if entry['what'] == 'context' and entry['day'] in parts:
            entry['part'], entry['part_seconds'] = parts[entry['day']][1], round(parts[entry['day']][2], 1)
    return {'size': size(db), 'days': days} if days else {}
