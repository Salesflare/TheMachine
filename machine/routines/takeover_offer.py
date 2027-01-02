"""The to-do that offers to take work over (flag `takeover`, off): which kind of work is worth a test, the words, what Review examples shows, and
what it becomes after a yes. A mixin of App has the actions (machine/app/takeover.py), the test is machine/routines/takeover_replay.py.

Only work that passed its test is offered, one a week at most (machine/store/findings.py), and a no is for good. A yes makes a routine and
nothing more: one that runs when something comes in, or on the days the owner does it. It prepares; each message waits for the owner's OK.

The to-do is on a signal of its own, so no conversation reads onto it, and no agent works on it (todo_kinds.py, hands_off)."""
from __future__ import annotations

import collections
import datetime as dt
import hashlib
import json
import re
import secrets
import sqlite3
import statistics

import i18n
import timeutil
from machine import todo_states
from machine.owner_error import OwnerError
from machine.people import follow_ups
from machine.routines import core as routines, drains, patterns, takeover, takeover_replay as replay, triggers
from machine.store import cards, findings

TODO_KEY = 'takeover:'   # + the kind's id: the dedupe key of its to-do
VALID_DAYS = 14          # a test older than this says nothing any more
REST_DAYS = 90           # a kind whose test went badly
TESTS_A_WEEK = 2
ON_BOARD = 0.6           # this share of it on one board: then it is that board's follow-ups
TRYING_MINUTES = 15      # a test with the owner's change that takes longer was cut off
ASKED_MAX = 600
WHEN = '08:00'
ASK_KEY = TODO_KEY + 'ask:'  # + the kind's id and when: the to-do that asks to go on or stop (takeover_follow.py)
SKILL_NAME, SKILL_SAYS = 60, 300  # what a skill holds (machine/skills/core.py)
NEW, TESTED, RESTS, OFFERED, ON, DECLINED = 'new', 'tested', 'rests', 'offered', 'on', 'declined'
FIX, FIXED = 'fix', 'fixed'  # the one thing that ends it is offered, and done (takeover_fix.py)


# --- which kind, and its words -------------------------------------------------------------------------------------------------

def version(kept):
    """What the instructions are now: a test holds for these only."""
    return hashlib.sha256(json.dumps([kept['learned'], kept.get('asked') or ''], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def holds(db, kind_id, test):
    """Whether this kind's test (its id) passed, is not older than VALID_DAYS and was of the instructions as they are now (finding_gate.py)."""
    row = db.execute('SELECT procedure FROM work_kinds WHERE id=?', (str(kind_id),)).fetchone()
    kept = json.loads(row['procedure']) if row and row['procedure'] else None
    fix = (kept or {}).get('fix') or {}  # what ends it has its own check, whatever the test of preparing it said
    return bool(kept and test and (kept.get('test') == test and kept['result']['good'] or fix.get('test') == test) and kept.get('version') == version(kept)
                and timeutil.clock() - drains._utc(kept['tested_at']) <= dt.timedelta(days=VALID_DAYS))


def stamped(kept, now):
    """What a test keeps, with its own id, its moment and the version of the instructions it was of."""
    return {**kept, 'test': secrets.token_hex(8), 'tested_at': now.isoformat(), 'version': version(kept)}


def keep(db, kind_id, kept):
    takeover.put(db, kind_id, procedure=kept)


def candidate(db, now_iso):
    """The kind to test or offer next: {'id', 'area', 'label', 'state', 'procedure', 'times', 'weeks', 'every', 'events' (the owner's messages of it)}, or None.
    The most frequent first. Not one that was offered, or whose last test went badly less than REST_DAYS ago. Only reads."""
    now = dt.datetime.fromisoformat(now_iso)
    for k in takeover.counted(db, now, timeutil.local_tz()):
        row = db.execute('SELECT state,looked_at,procedure,finding_id FROM work_kinds WHERE id=?', (k['id'],)).fetchone()
        if not k['enough'] or not k['label'] or row['state'] in (OFFERED, ON, DECLINED, FIX, FIXED) or row['state'] == RESTS and row['looked_at'] and now - drains._utc(row['looked_at']) < dt.timedelta(days=REST_DAYS):
            continue
        since = (now - dt.timedelta(days=drains.SHOWN_DAYS if k['every'] == 'week' else takeover.MONTHS_DAYS)).astimezone(dt.timezone.utc).isoformat(timespec='seconds')
        events = [r[0] for r in db.execute('SELECT DISTINCT t.event_id FROM work_kind_items i CROSS JOIN time_drain_times t ON t.ref=i.ref JOIN events e ON e.id=t.event_id '
                                           'WHERE i.kind_id=? AND t.at>=? AND e.deleted=0 ORDER BY t.at DESC LIMIT 60', (k['id'], since))]
        if events and not (board(db, k['id']) or {}).get('on'):
            return {**{f: k[f] for f in ('id', 'area', 'label', 'state', 'times', 'weeks', 'every')}, 'times': k['over'] if k['every'] == 'weeks' else k['times'], 'lately': k['times'], 'procedure': row['procedure'], 'events': events}
    return None


def may_test(db, now):
    """Whether another test fits this week."""
    last = [d for d in (findings.state(db, 'takeover', 'tests') or '').split() if now - dt.datetime.fromisoformat(d) < dt.timedelta(days=7)]
    return len(last) < TESTS_A_WEEK


def tested(db, now):
    last = [d for d in (findings.state(db, 'takeover', 'tests') or '').split() if now - dt.datetime.fromisoformat(d) < dt.timedelta(days=7)]
    findings.set_state(db, 'takeover', 'tests', ' '.join([*last, now.isoformat(timespec='seconds')]))


def _off(verdicts):
    """What came out otherwise, in a few words."""
    said = {'would_write': ('once you waited', 'twice you waited'), 'would_wait': ('once I waited', 'twice I waited'), 'day': ('once on another day', 'twice on another day')}
    off = [v['what'] if v['what'] in said else 'other' for v in verdicts if not v['same']]
    if len(set(off)) == 1 and len(off) < 3:
        return i18n.t(said.get(off[0], ('once with other words', 'twice with other words'))[len(off) - 1])
    return i18n.t('{} were different', len(off))


def result_line(kept):
    """The result of the test, as it is. That there was no time left alone to test on is said with the examples (todo_view)."""
    r = kept['result']
    of, same, off, small = r['of'], r['same'], _off([e['verdict'] for e in kept['examples']]), r.get('small')
    if small:  # said as it is: what they would have had to put right
        good = i18n.t('I tried {} earlier ones. Right as they were: {}. After a small change from you: {}.', of, same - small, small)
        return good if same == of else f"{good} {i18n.t('The others: {}.', off)}"
    if kept.get('asked'):
        return i18n.t('With your change, all {} earlier ones were like yours.', of) if same == of else i18n.t('With your change, {} of {} earlier ones were like yours, {}.', same, of, off)
    if r['monthly']:
        return i18n.t('I tried it on the last {} months: all were like yours.', of)  # it takes all of them (takeover_replay.result)
    return i18n.t('I tried {} earlier ones: all were like yours.', of) if same == of else i18n.t('I tried {} earlier ones: {} were like yours, {}.', of, same, off)


def count_line(kind):
    return i18n.t('You did this {} times in 8 weeks.', kind['times']) if kind['every'] == 'week' else i18n.t('You did this {} times in 4 months.', kind['times'])


def words(kind, kept, on_board=None):
    """{'title', 'why', 'step', 'line'} of the to-do: five lines on a phone. On a board its own rules say how, so what a yes does takes that place."""
    says = kept['learned']['offer']
    after = i18n.t('This turns on follow-ups on your board {}.', on_board['name']) + ' ' if on_board else ''
    fills = i18n.t('You still fill in: {}.', says['fills'].rstrip('.')) + ' ' if says.get('fills') and not on_board else ''
    return {'title': says['title'], 'why': count_line(kind) if on_board else f"{count_line(kind)} {says['usually']}", 'step': f"{result_line(kept)} {after}{fills}{i18n.t('You approve each one before it goes.')}", 'line': says['title']}


def reword(db, kind, suggestion_id, kept):
    """The to-do's words after a change of the owner's: what they did stays, the result is the new one."""
    row = db.execute('SELECT body FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if row:
        after = words({'every': 'week', 'times': 0, **kind}, kept, board(db, kind['id']))['step']
        cards.put_right(db, suggestion_id, row['body'], row['body'].split('\n')[0] + '\n' + after)


# --- the to-do -----------------------------------------------------------------------------------------------------------------

def key_of(db, suggestion_id):
    """The to-do's own key, which says what it is; '' for none."""
    try:
        row = db.execute('SELECT dedupe_key FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    except sqlite3.OperationalError:  # a database before the to-dos
        return ''
    return str(row[0] or '') if row else ''


def of_todo(db, suggestion_id):
    key = key_of(db, suggestion_id)
    return key[len(TODO_KEY):] if key.startswith(TODO_KEY) and not key.startswith(ASK_KEY) else None


def of_ask(db, suggestion_id):
    """The kind a to-do asks about that paused itself (takeover_follow), or None."""
    key = key_of(db, suggestion_id)
    return key[len(ASK_KEY):].split(':')[0] if key.startswith(ASK_KEY) else None


def is_offer(db, suggestion_id):
    return of_todo(db, suggestion_id) is not None or of_ask(db, suggestion_id) is not None


def _kind(db, kind_id):
    if not kind_id:
        return None
    row = db.execute('SELECT * FROM work_kinds WHERE id=?', (str(kind_id),)).fetchone()
    return {**dict(row), 'kept': json.loads(row['procedure']) if row['procedure'] else None} if row else None


def todo_view(db, suggestion_id):
    """What the to-do shows (todo_kinds): its buttons, and whether a change of the owner's is being tried. The examples are read when asked for."""
    if of_ask(db, suggestion_id):
        from machine.routines import takeover_follow  # noqa: PLC0415 - it reads this module
        return takeover_follow.view(db, suggestion_id)
    kind = _kind(db, of_todo(db, suggestion_id))
    if not kind or not kind['kept']:
        return {'id': None, 'gone': True} if is_offer(db, suggestion_id) else None
    kept = kind['kept']
    return {'id': kind['id'], 'state': kind['state'], 'version': version(kept), 'examples': len(kept['examples']), 'asked': kept.get('asked') or '', 'board': bool(kept.get('board')),
            'always': not kept['result']['left_tested'], **trying(kept)}


def trying(kept):
    t = kept.get('trying')
    if not t:
        return {}
    cut = timeutil.clock() - drains._utc(t['at']) > dt.timedelta(minutes=TRYING_MINUTES)
    return {'failed': t['text']} if t.get('failed') or cut else {'trying': t['text']}


def moved(db, suggestion_id, to):
    """Its to-do is about to change its status, in the same transaction (todo_moves.transition). Closed without a yes is a no, and an Undo of a
    yes ends the routine it made."""
    if to in (todo_states.ACCEPTED, todo_states.PREPARED, todo_states.INSTRUCTIONS):
        raise OwnerError(i18n.t('Answer it on the to-do.'))
    local = timeutil.clock().astimezone(timeutil.local_tz()).replace(tzinfo=None)
    if asked := of_ask(db, suggestion_id):
        was = db.execute('SELECT status FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        if to in todo_states.OPEN and was and was['status'] in todo_states.CLOSED:
            from machine.routines import takeover_follow  # noqa: PLC0415 - it reads this module
            takeover_follow.reopened(db, asked, local, timeutil.stamp())
        return
    kind = _kind(db, of_todo(db, suggestion_id))
    if not kind:
        return
    if to in todo_states.CLOSED and kind['state'] == OFFERED:
        takeover.put(db, kind['id'], state=DECLINED)
    elif to in todo_states.OPEN and kind['state'] in (DECLINED, ON):
        rid, of_board = ((kind['kept'] or {}).get(k) for k in ('routine', 'board'))
        if kind['state'] == ON and of_board and (was := follow_ups.rule(db, 'board', of_board)):
            follow_ups.save(db, 'board', of_board, {**was, 'on': False}, timeutil.stamp())
        if kind['state'] == ON and rid and db.execute('SELECT 1 FROM routines WHERE id=? AND state IN (SELECT value FROM json_each(?))', (rid, json.dumps(routines.LIVE))).fetchone():
            routines.set_state(db, rid, 'stopped', local, timeutil.stamp())
        takeover.put(db, kind['id'], state=OFFERED)


def restored(db):
    """A backup or another computer's data: an offer made then was maybe answered since, so it waits for its owner as any to-do does."""


def _name(who):
    """"Ann Lee <ann@x.example>, Bo <bo@x.example>" -> "Ann Lee, Bo"."""
    return ', '.join(re.sub(r'\s*<[^>]*>', '', one).strip(' "\'') or one.strip(' <>') for one in str(who or '').split(','))[:80]


def have(db):
    """What does work by itself already, in words, for the learning question: their routines."""
    return [f"{r['name']}: {takeover._cut(r['instructions'], 240)}" for r in db.execute("SELECT name,instructions FROM routines WHERE state='on' ORDER BY created_at")]


def board(db, kind_id):
    """The board most of this is on, when it is writing again to who didn't answer: {'id', 'name', 'on' (its follow-ups)}, or None. Those are there already, so a
    yes turns them on and makes no routine."""
    try:
        rows = db.execute("SELECT i.ref,p.board_id FROM work_kind_items i CROSS JOIN time_drain_times t ON t.ref=i.ref JOIN event_projects x ON x.event_id=t.event_id "
                          "JOIN projects p ON p.id=x.project_id WHERE i.kind_id=:kind AND t.kind='chase' UNION SELECT i.ref,p.board_id FROM work_kind_items i CROSS JOIN "
                          "time_drain_times t ON t.ref=i.ref JOIN graph_events g ON g.event_id=t.event_id AND g.probable=0 JOIN projects p ON g.node_id='project:'||p.id "
                          "WHERE i.kind_id=:kind AND t.kind='chase'", {'kind': kind_id}).fetchall()
        of = db.execute("SELECT count(*) FROM work_kind_items i CROSS JOIN time_drain_times t ON t.ref=i.ref WHERE i.kind_id=?", (kind_id,)).fetchone()[0]
        most = collections.Counter(r['board_id'] for r in rows if r['board_id']).most_common(1)
        if not most or most[0][1] < ON_BOARD * of:
            return None
        name = db.execute('SELECT name FROM boards WHERE id=?', (most[0][0],)).fetchone()
        return {'id': most[0][0], 'name': name['name'], 'on': bool((follow_ups.rule(db, 'board', most[0][0]) or {}).get('on'))} if name else None
    except sqlite3.OperationalError:  # no boards yet
        return None


def examples(db, kind_id, own, owner_ids):
    """Review examples: [{'event_id', 'from', 'came': {'at', 'subject', 'text'} or None, 'yours', 'mine': {'at' or 'on', 'to', 'subject', 'text', 'files'} or None,
    'why', 'same', 'what', 'difference'}], the newest first. The messages are read now, as they were then."""
    kind, out = _kind(db, kind_id), []
    if not kind or not kind['kept']:
        raise OwnerError(i18n.t('The messages this came from were deleted.'))
    it = replay.Moments(db, kind_id, own, owner_ids, timeutil.clock())
    for e in kind['kept']['examples']:
        began = db.execute(replay.ONE, (e['id'],)).fetchone()
        did = db.execute(replay.ONE, (e['did'],)).fetchone() if e['did'] else None
        if not began or e['did'] and not did:
            continue
        said = None if e['id'] == e['did'] else replay._then(db, began, began['occurred_at'])
        wrote = replay._then(db, did, did['occurred_at']) if did else None
        if wrote and patterns._FWD.match(str(did['title'] or '')):
            wrote = {**wrote, 'text': replay.above(wrote['text']), 'passes_on': True}
        r = e['replay']
        out.append({'event_id': e['id'], 'who': _name(it._other(did or began)), 'at': began['occurred_at'],
                    'came': said and {'at': began['occurred_at'], 'mine': it.mine(began), **said},
                    'yours': wrote and {'at': did['occurred_at'], 'to': it._other(did), **wrote},
                    'mine': {k: r.get(k) for k in ('on', 'to', 'subject', 'text', 'files', 'passes_on')} if r['do'] else None,
                    'why': r.get('why') or '', 'same': e['verdict']['same'], 'small': bool(e['verdict'].get('small')), 'what': e['verdict']['what'], 'difference': e['difference']})
    return sorted(out, key=lambda x: x['at'], reverse=True)


# --- after a yes ---------------------------------------------------------------------------------------------------------------

def gaps(learned):
    """What a run does with the facts that come from elsewhere; '' when there are none."""
    fills = (learned.get('offer') or {}).get('fills')
    return i18n.t('What changes each time: {}. Look it up in what you have. When you can’t find it, leave a gap in the draft, like [price], and say what I still fill in. Never make it up.', fills.rstrip('.')) if fills else ''


def leave():
    """The last lines of every routine of a yes, whatever is changed in it later."""
    return i18n.t('Write a draft and leave it for my OK. Never send it yourself. Look up what may have changed since, like my calendar before you offer a time. When I already did it myself this time, or it is one I would leave alone, do nothing.')


def instructions(label, kept):
    """What the routine does, in the owner's language: what was learned, at most what a routine holds. What they asked themselves goes first."""
    learned = kept['learned']
    parts = [' '.join(filter(None, (i18n.t('Prepare this for me: {}.', label), i18n.t('Look each work day at my calendar for what it is about.') if kept.get('how') == 'calendar' else ''))), i18n.t('What I asked: {}', kept['asked']) if kept.get('asked') else '',
             ' '.join(filter(None, (gaps(learned), leave())))]
    room = routines.INSTRUCTIONS_MAX - sum(len(p) + 1 for p in parts) - 1
    lines, left = [], room
    if learned.get('counted'):  # first, as a wrong price is the worst a draft can hold
        learned = {**learned, 'counted': [{'says': k.rstrip('.') + '.'} for k in (*learned['counted'], i18n.t('When my last two of these say another price, that is the one'))]}
    for part in ('counted', 'what', 'at_times', 'not', 'when', 'words'):
        for line in learned.get(part) or ():
            if len(line['says']) + 1 <= left:
                lines.append(line['says'])
                left -= len(line['says']) + 1
    return ' '.join(p for p in (*parts[:2], *lines, parts[2]) if p)


def skills(db):
    """({kind id: what its skill has to be}, {kind id: [skill id or '', version]} of what was made). A skill holds how the owner does work that was taken over, so that a Do it and a
    chat do it that way too. Work only, as every run can read a skill; gone when the work is stopped or undone, or a message it was learned from goes."""
    want, prefix = {}, 'skill:'
    for row in db.execute("SELECT * FROM work_kinds WHERE state=? AND area='work' AND label IS NOT NULL AND procedure IS NOT NULL", (ON,)).fetchall():
        kept = json.loads(row['procedure'])
        if kept.get('learned'):
            todo = db.execute('SELECT id FROM suggestions WHERE dedupe_key=?', (TODO_KEY + row['id'],)).fetchone()
            events = [int(r[0].split(':')[1]) for r in db.execute("SELECT ref FROM work_kind_items WHERE kind_id=? AND substr(ref,1,2)='l:'", (row['id'],))]
            when = kept['learned']['offer']['when'] or kept['learned']['when'][0]['says']
            want[row['id']] = {'version': version(kept), 'name': row['label'][:SKILL_NAME].strip(), 'description': f"{row['label']}: {when}"[:SKILL_SAYS], 'task': todo and todo['id'], 'events': events,
                               'body': '\n\n'.join(x for x in (f"They asked: {kept['asked']}" if kept.get('asked') else '', replay.told(kept['learned']), gaps(kept['learned']), leave()) if x)}
    made = {r['name'][len(prefix):]: (r['value'].split() + [''])[:2] for r in db.execute("SELECT name,value FROM finding_state WHERE maker='takeover' AND value IS NOT NULL AND name>=? AND name<?",
                                                                                        (prefix, 'skill;')).fetchall()}
    return want, {kind: [skill if skill != '-' else '', at] for kind, (skill, at) in made.items()}


def plan(db, kind_id, kept, accounts, now_local, area):
    """What a yes makes of it: {'trigger'} for work that something coming in starts, else {'rule', 'anchor', 'at'}: each work day for writing again when nobody
    answers, and the rhythm of a report, an hour before they usually write it."""
    starts = kept['learned']['offer']
    if kept['how'] == 'answer' and starts['when']:  # also what starts in another conversation (takeover_sources.py)
        return {'trigger': triggers.made(starts['when'], starts['if'], accounts, area)}
    if kept['how'] != 'new':
        return {'rule': {'unit': 'weekday', 'n': 1}, 'anchor': now_local.date(), 'at': WHEN}
    at = sorted(drains._utc(r[0]).astimezone(timeutil.local_tz()) for r in db.execute(
        'SELECT t.at FROM work_kind_items i CROSS JOIN time_drain_times t ON t.ref=i.ref WHERE i.kind_id=? ORDER BY t.at DESC LIMIT 8', (kind_id,)))
    minutes = max(6 * 60, int(statistics.median(t.hour * 60 + t.minute for t in at)) - 60)
    if kept['result']['monthly']:
        rule, anchor = {'unit': 'month', 'n': 1}, at[-1].date()
    else:
        day = collections.Counter(t.weekday() for t in at).most_common(1)[0][0]
        days = sorted({t.date() for t in at})
        gaps = [(b - a).days for a, b in zip(days, days[1:])]
        weeks, last = max(1, round(statistics.median(gaps) / 7)) if gaps else 1, days[-1]
        usual = last + dt.timedelta(days=(day - last.weekday() + 3) % 7 - 3)  # the usual weekday nearest to the last one
        ahead = max(1, -(-(now_local.date() - usual).days // (7 * weeks)))
        rule, anchor = {'unit': 'week', 'n': weeks}, usual + dt.timedelta(weeks=weeks * ahead)
    return {'rule': rule, 'anchor': anchor, 'at': f'{minutes // 60:02}:{minutes % 60:02}'}


def start(db, kind, kept, suggestion_id, accounts, now_local, stamp):
    """What a yes makes, once: {'routine': its id} or {'board': the board whose follow-ups went on}."""
    if kind['state'] == ON:
        return {k: kept[k] for k in ('routine', 'board') if kept.get(k)}
    there = board(db, kind['id']) if kept['how'] == 'chase' else None
    if there:
        days = max(1, min(30, round(statistics.median(replay.days(e) for e in kept['examples'] if e['did']) if any(e['did'] for e in kept['examples']) else follow_ups.DEFAULT_DAYS)))
        was = follow_ups.rule(db, 'board', there['id']) or {}
        follow_ups.save(db, 'board', there['id'], {**was, 'on': True, 'auto': False, 'days': days, 'max_days': max(days, was.get('max_days') or follow_ups.DEFAULT_MAX_DAYS)}, stamp)
        return _begun(db, kind, kept, {'board': there['id']}, stamp)
    made = plan(db, kind['id'], kept, accounts, now_local, kind['area'])
    rid = routines.create(db, instructions(kind['label'], kept), made.get('rule'), made.get('anchor') or now_local.date(), made.get('at'), now_local, stamp,
                          name=kind['label'][:routines.NAME_MAX], work=kind['area'] == 'work', why={'kind': 'takeover', 'id': kind['id']}, trigger=made.get('trigger'), todo=suggestion_id)
    return _begun(db, kind, kept, {'routine': rid}, stamp)


def _begun(db, kind, kept, made, stamp):
    takeover.put(db, kind['id'], state=ON, procedure={**kept, **made, 'trying': None, 'since': stamp})
    return made
