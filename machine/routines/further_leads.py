"""What the look back reads besides the conversations it picks itself (machine/routines/look_further.py): matters another part of The Machine
already keeps, with the messages they stand on. Plain code, no model, and nothing new is read or stored:

- refund: money back that Admin read of (machine/admin/rows.py), or an order that was canceled or sent back after it was paid;
- charged: a subscription the owner canceled that took money afterwards (machine/admin/subs.py);
- twice: the running subscriptions side by side, once, so that two for the same thing are seen;
- project: an open project that went quiet longer ago than the weekly check looks (machine/projects/stall.py);
- changed: a message of the stretch beside an older one about the same (machine/routines/what_changed.py).

Each goes to the small model like any other conversation, which has to quote words that show a reason, and then through the gate. So a quiet project
or an old refund is never a to-do by itself. That a subscription is unused is not told here: no message shows it."""
from __future__ import annotations

import datetime as dt
import json

import timeutil

WAIT_DAYS = 14                        # money back gets so long to come in
MOST = {'refund': 8, 'charged': 4, 'project': 8, 'changed': 12}  # of a stretch
LINES = 12                            # running subscriptions side by side
SHOWN = 6
POINTS = {'refund': 8, 'charged': 9, 'twice': 9, 'project': 5, 'changed': 6}  # beside the 0 to 9 of a conversation (look_further._judge)
WHOLE = 150                           # days: only the last stretch is that long
TOLD = {  # what the small model hears of each, beside the messages
    'refund': 'money back: "promised" when a message says it is still to come',
    'charged': 'a subscription the owner canceled earlier: "changed" when a message charges it all the same',
    'twice': 'running subscriptions, each by its last message: "changed" when two of them look like the same kind of service, such as two places to store files or two password managers, with "with" naming the other message',
    'project': 'a project that went quiet: also "asked" when a decision was left open that somebody waits for',
    'changed': 'an older message and a newer one: "changed" when the newer one changes what the older one says, so that the owner now has something to do'}
CHANGED = '- "changed": only for a conversation whose own note, after its number, names that reason. Quote the newest message of the two, and add "with": the other message, like "E11".'
SAME = ('charged', 'twice', 'changed')  # those where "changed" is a reason


def look(db, side, begin, end, accounts, owner, today):
    """[[connection, points, who or what, message ids, which of TOLD]]. accounts: the ids it may read; begin, end, owner, today: as look_further.look."""
    there = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    out = []
    if {'admin_buys', 'admin_contracts', 'admin_papers', 'subs_kept'} <= there:
        out += refunds(db, begin, min(end, _before(today, WAIT_DAYS))) + paid_for(db, begin, end, today)
    if {'projects', 'project_stall_items', 'project_success'} <= there:
        out += projects(db, begin, end)
    if 'event_search' in there:
        out += changed(db, side, begin, end, accounts, owner)
    mine = {r['id']: r['account_id'] for r in db.execute(
        'SELECT id,account_id FROM events WHERE deleted=0 AND (side IS NULL OR side=?) AND account_id IN (SELECT value FROM json_each(?)) AND id IN (SELECT value FROM json_each(?))',
        (side, json.dumps(list(accounts)), json.dumps(sorted({i for _, _, ids in out for i in ids}))))}
    given = []
    for which, who, ids in out:
        ids = [i for i in ids if i in mine]  # Work and Personal never in one turn
        if len(ids) >= (2 if which in ('twice', 'changed') else 1):
            given.append([mine[ids[-1]], POINTS[which], f'{which}:{who}', ids, which])
    return given


def _before(today, days):
    return (dt.datetime.combine(dt.date.fromisoformat(today), dt.time(), dt.timezone.utc) - dt.timedelta(days=days)).isoformat()


def refunds(db, begin, end):
    out = []
    for r in db.execute('SELECT said FROM admin_buys ORDER BY bought_on DESC LIMIT 2000'):
        row = json.loads(r[0])
        back = [p for p in row.get('papers', ()) if p['role'] in ('refund', 'return', 'canceled')]
        if not back or not begin[:10] <= back[-1]['at'] < end[:10] or not (row.get('refunds') or row.get('paid')):
            continue
        out.append(('refund', row.get('supplier') or '', [p['event'] for p in row['papers']][-SHOWN:]))
    return out[:MOST['refund']]


def paid_for(db, begin, end, today):
    from machine.admin import subs
    held = [subs._after_cancel(db, r) for r in subs.known(db)]
    after = [r['row'] for r in held if r['row'].get('after') and begin[:10] <= r['row']['after']['on'] < end[:10]]
    out = [('charged', r.get('supplier') or '', [*[p['event'] for p in r['papers'] if p['event'] != r['after']['event']][-SHOWN + 1:], r['after']['event']]) for r in after][:MOST['charged']]
    if (dt.datetime.fromisoformat(end) - dt.datetime.fromisoformat(begin)).days >= WHOLE:
        running = [r for r in held if r['kind'] != 'utility' and r['row'].get('price') and not (r['row'].get('canceled') or r['row'].get('canceled_on')) and subs.live(r['row'], today) and not subs.idle(r, today)]
        for area in ('work', 'personal'):
            last = [r['row']['papers'][-1]['event'] for r in running if r['row'].get('side') == area][:LINES]
            if len(last) > 1:
                out.append(('twice', area, last))
    return out


def projects(db, begin, end):
    from machine.graph import core as graph
    from machine.projects import stall
    until = min(end, (timeutil.clock() - dt.timedelta(days=stall.ACTIVE_DAYS)).isoformat())  # the weekly check has the rest
    quiet = stall.candidates(db, limit=MOST['project'], quiet=(begin, until)) if begin < until else []
    return [('project', r['name'], [e['id'] for e in reversed(graph.project_events(db, r['pid'], SHOWN))]) for r in quiet]


def changed(db, side, begin, end, accounts, owner):
    from machine.routines import what_changed
    found, ranked = what_changed.pairs(db, accounts, side, set(owner['addresses']), set(owner['slack']), dt.datetime.fromisoformat(end), since=begin)
    return [('changed', next(iter(found[new]['people'])), [found[old]['events'][0]['id'], found[new]['events'][0]['id']]) for old, new in ranked[:MOST['changed']]]
