"""The Fleet log (fleet_log): a line for each question, answer and request to and from teammates and friends, both
ways, with what the owner's rules or the owner answered (fleet.Fleet.log). The dashboard's Fleet tab and Activity
read it (machine/runs/activity_log.py).

It keeps LOG_LINES lines, besides the owner's decisions on requests, which stay. A request (a seat in the owner's Fleet,
a friend request) is a notice (machine/fleet/core.py, fleet_notices) that goes after fleet.NOTICE_DAYS; the owner's Confirm,
Decline or Block on it is experience, so it is a line of its own (keep) with:
- notice_id: the notice it answered, so a later reader joins the tap, its retries and what came of it;
- choice: what the owner chose (confirm, decline, block), NULL where an older line did not say;
- outcome: what came of it in the relay's words, with the reason when nothing was done (NOTHING_DONE);
- scope: work for a seat in a Work Fleet, personal for a friend or a Family Fleet's seat.
decide_notice writes it at the tap, take_notice when it was decided elsewhere (the account page, a tap whose answer
came too late), and keep_all before notices go and once at start, for requests decided before lines named them.

The line's fleet is the Fleet's id (fl_...), or its kind from a relay before ids.

Deletion: leaving a Work Fleet takes the kept decisions on that Fleet's requests, and those whose line names no Fleet id
(forget_work, work_removal.purge), as it takes what that Fleet was allowed (grant_history.forget_work). Deleting the account deletes the database."""
from __future__ import annotations

import json

from machine import timeutil

SCHEMA = '''
CREATE TABLE IF NOT EXISTS fleet_log(id INTEGER PRIMARY KEY,at TEXT NOT NULL,direction TEXT NOT NULL,fleet TEXT NOT NULL,
  member_id TEXT,name TEXT,kind TEXT NOT NULL,what TEXT NOT NULL,outcome TEXT NOT NULL,notice_id TEXT,choice TEXT,scope TEXT);
'''
LOG_LINES = 2000
REQUEST_KINDS = ('seat_request', 'friend_request')
# A request's status once its owner chose (here, on the account page or in Telegram): the choice it stands for.
# withdrawn, gone, replaced and expired are someone else's doing, not a decision of the owner's.
SETTLED = {'confirmed': 'confirm', 'waiting': 'confirm', 'accepted': 'confirm', 'declined': 'decline', 'blocked': 'block'}
NOTHING_DONE = 'nothing done: '
TAPPED = ('confirmed (', 'declined (', NOTHING_DONE)  # how decide_notice wrote a tap's outcome


def ensure(db):
    db.executescript(SCHEMA)
    have = {r[1] for r in db.execute('PRAGMA table_info(fleet_log)')}
    for column in ('notice_id', 'choice', 'scope'):  # older lines have NULL here
        if column not in have:
            db.execute(f'ALTER TABLE fleet_log ADD COLUMN {column} TEXT')
    db.execute('CREATE INDEX IF NOT EXISTS fleet_log_notice ON fleet_log(notice_id) WHERE notice_id IS NOT NULL')


def clean(text, chars):
    """Text on one line, cut to `chars` (fleet.clean is this)."""
    return ' '.join(str(text or '').split())[:chars]


def write(db, direction, fleet, member_id, name, kind, what, outcome, notice_id=None, choice=None, scope=None, at=None):
    """A line; then the oldest lines past LOG_LINES go, never a kept decision (one with a notice_id)."""
    db.execute('INSERT INTO fleet_log(at,direction,fleet,member_id,name,kind,what,outcome,notice_id,choice,scope) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
               (at or timeutil.stamp(), direction, fleet, member_id, clean(name, 80), kind, clean(what, 300), clean(outcome, 300),
                notice_id, choice, scope))
    db.execute('DELETE FROM fleet_log WHERE notice_id IS NULL AND id NOT IN '
               '(SELECT id FROM fleet_log WHERE notice_id IS NULL ORDER BY id DESC LIMIT ?)', (LOG_LINES,))


def scope(kind, view):
    """work for a seat in a Work Fleet; a friend request (the Network) and a Family Fleet's seat are personal."""
    return 'personal' if kind == 'friend_request' or view.get('fleet') == 'family' else 'work'


def keep(db, row, view=None, at=None):
    """The owner's decision on this request (a fleet_notices row), kept as its own line unless it is already. A line
    of the tap from before lines named their notice (same request text) is linked; else one is written, at `at`, else
    the time the notice has (when it was decided here, else when it came). Returns the lines added: a second run adds
    nothing."""
    if row['kind'] not in REQUEST_KINDS:
        return 0
    view = view or json.loads(row['view'])
    status, reason = view.get('status'), row['reason'] or ''
    if status not in SETTLED and not row['decided_at'] and not reason:
        return 0
    kind, where, what = 'friend' if row['kind'] == 'friend_request' else 'seat', scope(row['kind'], view), clean(view.get('text'), 300)
    lines = db.execute('SELECT outcome FROM fleet_log WHERE notice_id=?', (row['id'],)).fetchall()
    if not lines:
        for line in db.execute("SELECT id,what,outcome FROM fleet_log WHERE notice_id IS NULL AND direction='in' AND kind=?", (kind,)).fetchall():
            if line['what'] == what and (line['outcome'] or '').startswith(TAPPED):
                choice = {'confirmed': 'confirm', 'declined': 'decline'}.get(line['outcome'].split(' ', 1)[0])
                db.execute('UPDATE fleet_log SET notice_id=?,choice=?,scope=? WHERE id=?', (row['id'], choice, where, line['id']))
        lines = db.execute('SELECT outcome FROM fleet_log WHERE notice_id=?', (row['id'],)).fetchall()
    outcomes = [line['outcome'] or '' for line in lines]
    name, added = what.split(' wants ')[0], 0
    if (status in SETTLED or row['decided_at']) and all(o.startswith(NOTHING_DONE) for o in outcomes):
        write(db, 'in', row['fleet'], None, name, kind, what, view.get('outcome') or status or 'decided', row['id'],
              SETTLED.get(status), where, at or row['decided_at'] or row['received_at'])
        added += 1
    said = clean(NOTHING_DONE + reason, 300)
    if reason and not row['decided_at'] and said not in outcomes:
        write(db, 'in', row['fleet'], None, name, kind, what, said, row['id'], None, where, row['received_at'])
        added += 1
    return added


def heard(db, view, before):
    """take_notice: a request this Machine hears was decided elsewhere (open before, or new here) is kept now, at the
    time it was heard. One this Machine decided is settled here already and has its line."""
    if view['status'] in SETTLED and not (before and before['status'] in SETTLED):
        keep(db, db.execute('SELECT * FROM fleet_notices WHERE id=?', (view['id'],)).fetchone(), view, timeutil.stamp())


def keep_all(db, before=None):
    """keep() for every request with a decision (once at start), or for those received before `before` (just before
    they go). Returns the lines added."""
    sql = ("SELECT * FROM fleet_notices WHERE kind IN ('seat_request','friend_request') AND "
           f"(decided_at IS NOT NULL OR reason IS NOT NULL OR status IN ({','.join('?' * len(SETTLED))}))")
    args = list(SETTLED)
    if before:
        sql, args = sql + ' AND received_at<?', [*args, before]
    return sum(keep(db, row) for row in db.execute(sql, args).fetchall())


def forget_work(db, fleets=None):
    """Work Fleet removal: the owner's kept decisions on Work requests go, those of the Fleets left (their ids) when
    given, and every Work one whose line names no Fleet id (from a relay before ids); None: every Work one. Returns how many."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='fleet_log'").fetchone():
        return 0
    if 'scope' not in {r[1] for r in db.execute('PRAGMA table_info(fleet_log)')}:
        return 0
    if fleets is None:
        return db.execute("DELETE FROM fleet_log WHERE notice_id IS NOT NULL AND scope='work'").rowcount
    return db.execute("DELETE FROM fleet_log WHERE notice_id IS NOT NULL AND scope='work' AND (fleet NOT GLOB 'fl_*' OR fleet IN (SELECT value FROM json_each(?)))",
                      (json.dumps(list(fleets)),)).rowcount
