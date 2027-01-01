"""What became of work that was taken over (flag `takeover`, off), looked at once a day in plain code: whether what it prepares is used, and
whether the work really went away. App's part is machine/app/takeover.py.

- Each to-do it prepared is one of USES. Not needed for NOES of the last LAST: it pauses itself and asks once, on a to-do, to change it or stop it.
  Nothing used for UNUSED_DAYS: the same, in other words. It only ever pauses; stopping it, going on and changing it are the owner's.
- What ends the work for good (takeover_fix.py) is offered first. Said no to, the work may be offered to be prepared. Done, and the work still comes
  back GONE_DAYS later: the same.
- `assistant drains` says all of it (lines): used or not, and how often the owner still did it by hand, before and since. Never a claim of time saved.

Changes the owner makes to a draft go where they always go (the voice, machine/store/voices.py; a note that holds for the next ones too,
machine/routines/changes.py)."""
from __future__ import annotations

import collections
import datetime as dt
import json
import sqlite3

import i18n
import timeutil
from machine import todo_states
from machine.owner_error import OwnerError
from machine.people import follow_ups
from machine.routines import asked, core as routines, drains, takeover, takeover_offer as offer
from machine.store import findings, machine_cards

LAST, NOES = 5, 3      # so many of the last ones not needed
UNUSED_DAYS = 60
GONE_DAYS = 56         # after this long the count says whether the work went away
USES = ('sent', 'changed', 'by_hand', 'not_needed', 'waiting')
SENT = {'sent_as_written': 'sent', 'sent_after_edit': 'changed', 'sent': 'sent'}  # action_outcomes.py
SIGNAL = 'takeover.offer'


def _ago(db, kind):
    """(the to-dos it prepared, newest first, since when they count): since the yes, or the owner's last change to it or turning it on again. None when it
    doesn't run now. A board's follow-ups are its own; only those made since the yes are this."""
    board = (kind['kept'] or {}).get('board')
    if board:
        if not (follow_ups.rule(db, 'board', board) or {}).get('on'):
            return None
        since = kind['kept'].get('since') or ''
        return [r[0] for r in db.execute('SELECT suggestion_id FROM follow_up_cards WHERE board_id=? AND grouped=1 AND created_at>=? ORDER BY created_at DESC', (board, since))], since
    row = routine(db, kind['id'])
    return (asked.todos_of(db, row['id']), row['updated_at']) if row and row['state'] == 'on' else None


def routine(db, kind_id):
    """The routine a yes made. It says itself which kind it is of, so it is found when what was learned is gone."""
    return db.execute("SELECT * FROM routines WHERE json_extract(why,'$.kind')='takeover' AND json_extract(why,'$.id')=? AND state IN ('on','paused','stopped') "
                      'ORDER BY created_at DESC LIMIT 1', (kind_id,)).fetchone()


def use(db, suggestion_id):
    """(one of USES, when it was made) of a to-do it prepared."""
    row = db.execute('SELECT status,created_at FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        return None
    if row['status'] == todo_states.REJECTED:
        return 'not_needed', row['created_at']
    try:
        out = db.execute("SELECT kind FROM outcomes WHERE suggestion_id=? AND kind IN ('sent_as_written','sent_after_edit','sent') ORDER BY at DESC LIMIT 1", (suggestion_id,)).fetchone()
    except sqlite3.OperationalError:  # outcomes are off
        out = None
    if out:
        return SENT[out[0]], row['created_at']
    if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sent','done')", (suggestion_id,)).fetchone():
        return 'sent', row['created_at']
    return 'by_hand' if row['status'] in todo_states.CLOSED else 'waiting', row['created_at']


def why_pause(db, kind, now):
    """('noes', how many, of how many), ('unused', days, 0), or None."""
    there = _ago(db, kind)
    if not there:
        return None
    since, used = drains._utc(there[1]) if there[1] else now, [u for u in (use(db, sid) for sid in there[0]) if u]
    lately = [what for what, at in used if drains._utc(at) >= since and what != 'waiting'][:LAST]
    if lately.count('not_needed') >= NOES:
        return 'noes', lately.count('not_needed'), len(lately)
    edge = now - dt.timedelta(days=UNUSED_DAYS)
    if since <= edge and not any(what in ('sent', 'changed') and drains._utc(at) >= edge for what, at in used):
        return 'unused', UNUSED_DAYS, 0
    return None


def step(db, suggest, accounts, now_local, now):
    """Looks at every work taken over, in the caller's write transaction: how many were paused. suggest: Store.suggest."""
    from machine.routines import takeover_fix  # noqa: PLC0415 - it reads this module's neighbours
    takeover_fix.settle(db, now)
    paused = 0
    for (kind_id,) in db.execute('SELECT id FROM work_kinds WHERE state=?', (offer.ON,)).fetchall():
        kind = offer._kind(db, kind_id)
        why = why_pause(db, kind, now)
        account = why and next((a['id'] for a in accounts if (a.get('scope') or 'personal') == kind['area']), None)
        if not account:
            continue
        pause(db, kind, why, suggest, account, now_local, now)
        paused += 1
    return paused


def pause(db, kind, why, suggest, account, now_local, now):
    """Pauses it and asks: the to-do's id."""
    stamp = now.astimezone(dt.timezone.utc).isoformat(timespec='seconds')
    key = f"{offer.ASK_KEY}{kind['id']}:{stamp}"
    machine_cards.machine_signal(db, account, SIGNAL, key, stamp, '', '', {})
    signal = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, key)).fetchone()[0]
    title, body = words(kind, why)
    todo = suggest(key, title, body, [signal], quiet=True, _db=db)['id']
    machine_cards.make_own(db, todo)
    _run(db, kind, False, now_local, stamp)
    return todo


def words(kind, why):
    label = kind['label'] or i18n.t('Work I prepare')
    said = i18n.t('You didn’t need {} of the last {}, so I paused it.', why[1], why[2]) if why[0] == 'noes' else i18n.t('You didn’t use it for {} days, so I paused it.', why[1])
    return i18n.t('{}: go on or stop?', label[:60]), said


def _run(db, kind, on, now_local, stamp):
    """Pauses it, or has it go on from now."""
    board = (kind['kept'] or {}).get('board')
    if board:
        follow_ups.save(db, 'board', board, {**(follow_ups.rule(db, 'board', board) or {}), 'on': on}, stamp)
        takeover.put(db, kind['id'], procedure={**kind['kept'], 'since': stamp})
        return
    row = routine(db, kind['id'])
    if row and row['state'] == 'stopped' and on:  # an Undo of the stop
        routines.put_back(db, row['id'], {**routines.kept(db, row['id']), 'state': 'paused'}, now_local, stamp)
    if row and (on or row['state'] != 'stopped'):
        routines.set_state(db, row['id'], 'on' if on else 'paused', now_local, stamp)


def view(db, suggestion_id):
    """What that to-do shows: the three answers; a change in words only for a routine, as a board has its own page."""
    kind = offer._kind(db, offer.of_ask(db, suggestion_id))
    if not kind:
        return {'id': None, 'gone': True}
    return {'id': kind['id'], 'state': kind['state'], 'ask': True, 'board': bool((kind['kept'] or {}).get('board'))}


def answer(db, suggestion_id, what, text, now_local, stamp):
    """The owner's: 'stop', 'on' (as it was) or 'change' (with their words first, from the next one on)."""
    kind = offer._kind(db, offer.of_ask(db, suggestion_id))
    if not kind or kind['state'] != offer.ON:
        raise OwnerError(i18n.t('This changed meanwhile. Look at it again.'))
    board, row = (kind['kept'] or {}).get('board'), routine(db, kind['id'])
    if what == 'stop':
        if row and not board and row['state'] != 'stopped':
            routines.set_state(db, row['id'], 'stopped', now_local, stamp)
        takeover.put(db, kind['id'], state=offer.DECLINED)
        return {'state': 'stopped'}
    if not board and not row:
        raise OwnerError(i18n.t('This changed meanwhile. Look at it again.'))
    if what == 'change':
        text = ' '.join(str(text or '').split())
        if board or not 3 <= len(text) <= offer.ASKED_MAX:
            raise OwnerError(i18n.t('Say in a sentence or two what I should do differently.'))
        said = i18n.t('What I asked: {}', text)
        routines.change_instructions(db, row['id'], _with(said, row['instructions']), stamp)
    _run(db, kind, True, now_local, stamp)
    return {'state': 'on'}


def _with(said, words):
    """Their words first. When it gets too long, what goes is the end of what was learned, never the last lines: that it leaves a draft and sends nothing."""
    end = offer.leave()
    head, tail = (words[:-len(end)], end) if words.endswith(end) else (words, '')
    return ' '.join(f'{said} {head}'[:routines.INSTRUCTIONS_MAX - len(tail) - 1].split()) + (' ' + tail if tail else '')


def reopened(db, kind_id, now_local, stamp):
    """An Undo of that to-do's answer: what it was about waits again, paused."""
    kind = offer._kind(db, kind_id)
    if kind and kind['state'] in (offer.ON, offer.DECLINED):
        if kind['state'] == offer.DECLINED:
            _run(db, kind, True, now_local, stamp)
            takeover.put(db, kind_id, state=offer.ON)
        _run(db, offer._kind(db, kind_id), False, now_local, stamp)


def report(db, now, tz):
    """For `assistant drains`, each work taken over or ended: [{'label', 'area', 'state', 'since', 'uses': {use: times}, 'before', 'by_hand'}]. by_hand: how often the owner
    still did it themselves in the last drains.SHOWN_DAYS, or since then; what went out through The Machine isn't in it. Only reads."""
    lately = {k['id']: k['times'] for k in takeover.counted(db, now, tz)}
    out = []
    for (kind_id,) in db.execute("SELECT id FROM work_kinds WHERE state IN (?,?) ORDER BY last_at DESC", (offer.ON, offer.FIXED)).fetchall():
        kind = offer._kind(db, kind_id)
        kept, row = kind['kept'] or {}, routine(db, kind_id)
        since = kept.get('since') or (row['created_at'] if row else None)
        start = max(x for x in (drains._utc(since) if since else None, now - dt.timedelta(days=drains.SHOWN_DAYS)) if x)
        todos = asked.todos_of(db, row['id']) if row else (_ago(db, kind) or ([],))[0]
        out.append({'label': kind['label'] or '', 'area': kind['area'], 'state': row['state'] if row else kind['state'], 'since': since and since[:10],
                    'uses': dict(collections.Counter(u[0] for u in (use(db, sid) for sid in todos) if u)), 'before': kept.get('before'),
                    'by_hand': db.execute('SELECT count(*) FROM work_kind_items i CROSS JOIN time_drain_times t ON t.ref=i.ref WHERE i.kind_id=? AND t.at>=?',
                                          (kind_id, start.astimezone(dt.timezone.utc).isoformat(timespec='seconds'))).fetchone()[0] if lately.get(kind_id) else 0})
    return out


def lines(found):
    names = {'sent': 'sent as prepared', 'changed': 'sent after changes', 'by_hand': 'done by hand first', 'not_needed': 'not needed', 'waiting': 'waiting'}
    out = ['Taken over'] if found else []
    for f in found:
        says = ', '.join(f"{f['uses'][u]} {names[u]}" for u in USES if f['uses'].get(u)) or ('ended at its cause' if f['state'] == offer.FIXED else 'nothing prepared yet')
        before = f"{f['before']} times in 8 weeks before, " if f['before'] else ''
        out.append(f"  {f['label']}{' (personal)' if f['area'] == 'personal' else ''}, since {f['since'] or '?'}{'' if f['state'] in ('on', offer.FIXED) else ', ' + f['state']}: {says}. "
                   f"By hand: {before}{f['by_hand']} since{' (at most 8 weeks)' if f['since'] else ''}")
    return [*out, ''] if out else []
