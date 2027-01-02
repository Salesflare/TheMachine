"""What follows from a change (flag `consequences`, off): a flight that moved, an appointment that changed, a date somebody was promised.

The change itself is a finding of maker `consequences` and what it affects are that finding's parts, both kept by machine/store/findings.py
(keep_parts, part_state): this module has no table of its own.

`assistant changes` counts, in plain code, what it would have had to say. Bookings, appointments and plans from a chat (SPEAK) become a to-do so
far: look gives them to machine/app/consequences.py.

What changed (changes) is read from what is kept already, each with what it was before, so nothing has to be noted as it happens and the
past can be looked at too:
- a booking that moved or was canceled: the mails about it, one after the other (trip_bookings);
- an event that moved, was canceled or was declined: its earlier readings, under today's rules (events.readings): one that is excluded,
  kept private or from someone deleted permanently is not looked at, and of a canceled one only the earlier times are;
- a plan offered for the calendar that the same chat then settled for another time (the offer's `later`, machine/app/plan_later.py);
- a promise with another date: the value the new one replaced (change_log);
- a to-do whose plan a newer message overturned: the decision that closed it (Store.plan_changed).
- what only a message says: a release, a supplier, an address or a decision that changed (machine/routines/said_changes.py), and a contract with
  another price or that ended, as Admin keeps it.

Left out, each counted: small (under 30 minutes, with nothing that starts within that time after it), over (both moments had passed), ours (a step the owner approved here made it), twin (the same
change told twice: the airline's mail and the flight in the calendar, or one meeting on two calendars).

What it touches is machine/routines/affected.py. A change that touches nothing ends there: no model is asked and nobody hears of it. Each
change stays in the one area its message or calendar is in. When a ride now runs into something on the other side, that is a matter of its own there (look)."""
from __future__ import annotations

import collections
import datetime as dt
import hashlib
import json
import re
import zoneinfo

import next_actions
import timeutil
from machine import mail_senders, todo_states
from machine.knowledge import trip_notes
from machine.meetings import calendar_busy
from machine.routines import opportunities, said_changes
from machine.sources.calendar import all_day_span, calendar_owned, event_guests
from machine.store import event_versions, events

FLAG = 'consequences'
KINDS = ('booking_moved', 'booking_canceled', 'event_moved', 'event_canceled', 'event_declined', 'plan_moved', 'promise_moved', 'plan_dropped', *(f'said_{k}' for k in said_changes.KINDS))
EVENTS = ('event_moved', 'event_canceled', 'event_declined')
SPEAK = ('booking_moved', 'booking_canceled', *EVENTS, 'plan_moved', 'promise_moved', *said_changes.SPEAK)  # what a to-do is made of so far; the others are only counted
LEFT = ('small', 'over', 'ours', 'twin')
SMALL = dt.timedelta(minutes=30)  # a shift under this counts only when something starts within this long after it
LEAST = dt.timedelta(minutes=5)
TOGETHER = dt.timedelta(days=1)  # what changes more than once within a day is one change, from what it was first to what it is last
UNREAD = dt.timedelta(hours=6)  # so long a promise somebody else's message moved waits until that message was read itself
INSTEAD = dt.timedelta(days=3)   # a ride on the same route this close to a canceled one takes its place
OURS = dt.timedelta(hours=1)     # the calendar says so within this long after the step that did it
TWO_A_DAY = 2                    # new matters a day the owner hears of, at most


def utc(value):
    """An aware moment in UTC, or None."""
    try:
        at = dt.datetime.fromisoformat(str(value or '').replace('Z', '+00:00'))
    except ValueError:
        return None
    return (at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc)).astimezone(dt.timezone.utc)


def meta(row):
    try:
        found = json.loads(row['metadata'] or '{}')
    except (TypeError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def matter(*parts):
    """A change's own key: the same booking, event or promise that changes again is the same matter."""
    return hashlib.sha256('|'.join(map(str, parts)).encode()).hexdigest()[:24]


def _differs(a, b):
    """Whether a booking's times changed at all, a few minutes aside; whether a small shift counts is for what starts right after it (changes)."""
    for k in ('start', 'end'):
        was, now = a.get(k) or '', b.get(k) or ''
        if 'T' in was and 'T' in now and abs(trip_notes._at(now) - trip_notes._at(was)) >= LEAST or _days(was, now):
            return True
    return False


def _days(was, now):
    """Whether two booking times differ enough to count: another day, or SMALL on the same one when both give a time of day."""
    a, b = trip_notes._at(was or ''), trip_notes._at(now or '')
    if not a or not b:
        return False
    return abs(b - a) >= SMALL if 'T' in was and 'T' in now else a.date() != b.date()


# --- bookings ---------------------------------------------------------------------------------------------------------------

def _booking_key(b):
    """A booking over its mails; a ride also by its route, as one code and number can be a way out and back."""
    route = tuple(sorted(trip_notes._spot(b.get(k))) for k in ('from', 'to')) if b['type'] in (*trip_notes.RIDES, 'taxi') else ''
    return f'{trip_notes._same(b)}|{route}'


def _plain(value):
    return re.sub(r'(?<=[A-Z])0+(?=\d)', '', re.sub(r'\W', '', str(value or '')).upper())


def _same_one(known, b):
    """Whether a mail that leaves things out ("TP 617 to Lisbon now leaves at 21:30") is about this booking: what both say agrees, and it names it by
    its code, its number, its name, or where a ride goes that day."""
    if known['type'] != b['type']:
        return False
    code, number = ((_plain(known.get(k)), _plain(b.get(k))) for k in ('code', 'number'))
    places = [(known.get(k), b.get(k)) for k in ('from', 'to', 'where')]
    if code[0] and code[1] and code[0] != code[1] or any(x and y and not trip_notes.same_place(x, y) for x, y in places):
        return False
    gap, by_code = abs(trip_notes._at(b['start']) - trip_notes._at(known['start'])), bool(code[0] and code[0] == code[1])
    if b['type'] in trip_notes.RIDES:
        if number[0] and number[1] and number[0] != number[1]:  # another number in its place, under the same code and on the same route
            return by_code and gap <= INSTEAD and all(x and y for x, y in places[:2])
        return gap <= INSTEAD if number[0] and number[0] == number[1] or by_code else known['start'][:10] == b['start'][:10] and bool(known.get('to') and b.get('to'))
    name = trip_notes.same_place(known.get('name'), b.get('name'))
    return gap <= INSTEAD * 10 and (by_code or name) and not (known.get('name') and b.get('name') and not name)


def _joined(found, here, b):
    """(the key of the one booking before this mail it is about, the booking as both mails have it), or None: no such one, or more than one."""
    able = [(key, steps[-1][3]) for key, steps in found.items() if steps[-1][4] and key not in here and trip_notes._at(steps[-1][3].get('start')) and _same_one(steps[-1][3], b)]
    if len(able) != 1:
        return None
    key, known = able[0]
    out = {**{k: v for k, v in known.items() if k not in ('status', 'read', 'moved')}, **{k: v for k, v in b.items() if v}}
    if 'T' not in b['start'] and known['start'][:10] == b['start']:
        out['start'] = known['start']
    elif not b.get('end') and b['start'] != known['start']:
        out.pop('end', None)  # the old one says nothing of it any more
    return key, out


def booking_steps(db):
    """Each booking with its readings in the order their mails came: {key: [(mail's time, event id, account, booking, on)]}. on: False for a
    cancellation. Left out: what is for someone else, and a booking one mail gives two times for (a ticket for several rides)."""
    found, several = collections.defaultdict(list), set()
    for r in db.execute('SELECT event_id,account_id,occurred_at,rows FROM trip_bookings ORDER BY occurred_at,event_id'):
        try:
            rows = json.loads(r['rows'])
        except (TypeError, ValueError):
            continue
        here = {}
        for b in rows if isinstance(rows, list) else ():
            if not isinstance(b, dict) or b.get('type') not in (*trip_notes.TRAVEL, 'event') or b.get('others'):
                continue
            off = b.get('status') == 'canceled'
            if off and b.get('code') and not trip_notes._at(b.get('start')):  # names only the code: every booking of that type under it
                for key, steps in found.items():
                    last = steps[-1]
                    if last[4] and last[3]['type'] == b['type'] and last[3].get('code', '').upper() == b['code'].upper():
                        here[key] = [(r['occurred_at'], r['event_id'], r['account_id'], last[3], False)]
                continue
            if trip_notes._at(b.get('start')):
                key = _booking_key(b)
                if key not in found and (joined := _joined(found, here, b)):
                    key, b = joined
                here.setdefault(key, []).append((r['occurred_at'], r['event_id'], r['account_id'], b, not off))
        for key, steps in here.items():
            if len({s[3]['start'] for s in steps if s[4]}) > 1:
                several.add(key)
            found[key] += sorted(steps, key=lambda s: s[4])  # one mail that cancels a ride and gives its new time: canceled first
    return {key: steps for key, steps in found.items() if key not in several}


def _span(b):
    return {'start': b['start'], 'end': b.get('end') or ''}


def _booking(key, kind, step, was, now):
    at, event_id, account, b, _ = step
    return {'kind': kind, 'key': matter('booking', key), 'at': utc(at).isoformat(), 'account_id': account, 'event_id': event_id, 'was': _span(was), 'now': now and _span(now),
            'booking': {k: v for k, v in (now or was).items() if k in ('type', 'code', 'number', 'from', 'to', 'where', 'name', 'by')}, 'guests': []}


def booking_changes(db, since, told=()):
    """What mail said since then that moved or canceled a booking, with what it was. told: the matters there was a to-do of, so what it
    was is what that to-do says; for any other, moves within a day are one, from the first time to the last."""
    steps, out, off, first = booking_steps(db), [], [], {}
    for key, seen in steps.items():
        known = None  # as it stood after the last mail that had it
        for step in seen:
            at, b, on = utc(step[0]), step[3], step[4]
            if at and at >= since and known:
                if not on and known[1]:
                    off.append((key, step, known[0]))
                elif on and b['type'] != 'event' and _differs(known[0], b):  # of a ticket or a table only that it is off
                    off = [x for x in off if x[0] != key]
                    mine = matter('booking', key)
                    was = first[key][1] if key in first and mine not in told and at - first[key][0] <= TOGETHER else known[0]
                    first[key] = (at, was) if was is known[0] else first[key]
                    out = [x for x in out if x['key'] != mine or at - utc(x['at']) > TOGETHER]
                    out.append(_booking(key, 'booking_moved', step, was, b))
                elif on:
                    off = [x for x in off if x[0] != key]  # it goes on after all
            known = ({**(known[0] if known and known[0]['start'][:10] == b['start'][:10] else {}), **b}, on)
    last = {key: seen[-1] for key, seen in steps.items()}
    for key, step, was in off:
        new = next((x for k, x in last.items() if k != key and x[4] and x[3]['type'] == was['type'] and was['type'] in trip_notes.RIDES
                    and all(trip_notes.same_place(x[3].get(p), was.get(p)) for p in ('from', 'to')) and utc(x[0]) >= utc(step[0]) - TOGETHER
                    and abs(trip_notes._at(x[3]['start']) - trip_notes._at(was['start'])) <= INSTEAD), None)
        if was['type'] != 'event' or was.get('name'):
            out.append(_booking(key, 'booking_moved' if new else 'booking_canceled', step, was, new and new[3]))
    return out


# --- calendar ---------------------------------------------------------------------------------------------------------------

def _reading(r):
    """What one reading of an event says that can change something: its times, whether it is on, and who said no."""
    m = meta(r)
    span = all_day_span(m)
    start, end = utc(r['occurred_at']), utc(m.get('end_at'))
    others = [a for a in m.get('attendees') or () if isinstance(a, dict) and not a.get('self') and not a.get('resource')]
    return {'start': start, 'end': end, 'day': span and span[0], 'on': not r['deleted'] and m.get('status') != 'cancelled', 'meta': m, 'title': r['title'] or '',
            'no': not calendar_busy.mine({**m, 'status': ''}) or bool(others) and all(a.get('responseStatus') == 'declined' for a in others)}


def _event_kind(a, b):
    if not a['on'] or a['no'] and b['no']:
        return None
    if not b['on']:
        return 'event_canceled'
    if b['no']:
        return 'event_declined'
    if a['day'] or b['day']:
        return 'event_moved' if (a['day'], a['end']) != (b['day'], b['end']) else None
    return 'event_moved' if a['start'] != b['start'] or a['end'] != b['end'] else None


def _moments(reading):
    """An event's times as a change keeps them: an all-day one's first day and last."""
    if reading['day']:
        last = dt.date.fromisoformat(all_day_span(reading['meta'])[1]) - dt.timedelta(days=1)
        return {'start': reading['day'], 'end': last.isoformat()}
    return {'start': reading['start'].isoformat(), 'end': reading['end'].isoformat() if reading['end'] else ''}


def _ours(db, source_id, at):
    return bool(db.execute("SELECT 1 FROM action_effects WHERE kind='calendar' AND provider_id=? AND at>=? AND at<=?",
                           ('calendar:' + source_id, (at - OURS).isoformat(), (at + OURS).isoformat())).fetchone())


def _times_only(r, now):
    """A reading of an event that is off by now, of which only the times are left: as long as the last one was."""
    start = utc(r['occurred_at'])
    return {**now, 'start': start, 'end': start + (now['end'] - now['start']) if now['end'] else None, 'on': not r['deleted'], 'no': False}


def event_changes(db, since, owned, config):
    """What the calendars say differently since then, with what they said before: one per event, and one for a series that changed as one."""
    out, series = [], {}
    from_then = since.isoformat(timespec='seconds')
    changed = event_versions.events_changed(db, from_then)
    said = events.readings(db, [row['id'] for row in changed], config)
    for row in changed:
        *before, last = said.get(row['id']) or [None]
        now = last and not last['withheld'] and last['occurred_at'] and _reading(last)
        if not now or not now['start'] or not owned(now['meta']) or now['meta'].get('event_type'):
            continue
        read = [(r['replaced_at'], _times_only(r, now) if r['withheld'] else _reading(r)) for r in before
                if r['replaced_at'] >= from_then and r['state'] != 'gap' and r['occurred_at'] and (not r['withheld'] or not now['on'])] + [(None, now)]
        n = 0
        while n < len(read) - 1:
            began, first = utc(read[n][0]), read[n][1]
            last = n + 1
            while last < len(read) - 1 and utc(read[last][0]) - began <= TOGETHER:
                last += 1
            n, now = last, read[last][1]
            kind = first['start'] and now['start'] and _event_kind(first, now)
            if not kind or began < since:
                continue
            m = now['meta']
            uid = m.get('ical_uid') or f"{row['account_id']}:{m.get('recurring_event_id') or row['source_id']}"
            change = {'kind': kind, 'key': matter('event', uid, json.dumps(m.get('original_start'), sort_keys=True) if m.get('recurring_event_id') else ''), 'at': began.isoformat(),
                      'account_id': row['account_id'], 'event_id': row['id'], 'was': _moments(first), 'now': _moments(now) if kind == 'event_moved' else None,
                      'title': now['title'] or first['title'], 'guests': event_guests(m),
                      'mine': bool((m.get('organizer') or {}).get('self')) if isinstance(m.get('organizer'), dict) else False, 'no': not calendar_busy.mine({**m, 'status': ''}), 'ours': _ours(db, row['source_id'], began)}
            held = series.get((uid, kind))
            if m.get('recurring_event_id') and held and abs(utc(held['at']) - began) <= TOGETHER:  # a whole series: the first of it that is still to come
                if (change['was']['start'] >= began.isoformat()) and change['was']['start'] < held['was']['start']:
                    held.update(change, key=matter('event', uid))
                else:
                    held['key'] = matter('event', uid)
                continue
            series[uid, kind] = change
            out.append(change)
    return out


def plan_moves(db, since):
    """A plan from a chat that is still offered for the calendar, or there already, and that the same chat settled for another time of its day. Only what
    was agreed: a time somebody suggested changes nothing yet. Once it is in the calendar at the new time it is the owner's own step."""
    out = []
    # What a step holds besides its kind is sealed: SQL can't look for `later` in it, so each open one is read here
    for r in db.execute("SELECT id,account_ids,next_action FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) AND next_action IS NOT NULL", (json.dumps(todo_states.OPEN),)).fetchall():
        for a in next_actions.actions(r['next_action']):
            later = a.get('later') or {}
            start, end = utc(a.get('start')), utc(a.get('end'))
            clock = re.fullmatch(r'(\d\d):(\d\d)', str(later.get('time') or ''))
            said = db.execute('SELECT id,account_id,occurred_at FROM events WHERE id=? AND deleted=0', (later.get('event_id') or 0,)).fetchone()
            if a['kind'] != 'calendar' or later.get('suggested') or later.get('edit') or a.get('all_day') or not start or not said or utc(said['occurred_at']) < since:
                continue
            if clock:
                was = calendar_busy.moment(a['start']).replace(hour=int(clock[1]), minute=int(clock[2]))
            else:
                was = calendar_busy.moment((a.get('was') or {}).get('start')) if a.get('op') == 'update' else None
            if not was or utc(was.isoformat()) == start:
                continue
            until = utc(was.isoformat()) + (end - start if end else dt.timedelta(0))
            out.append({'kind': 'plan_moved', 'key': matter('plan', r['id']), 'at': utc(said['occurred_at']).isoformat(), 'account_id': said['account_id'], 'event_id': said['id'], 'plan': r['id'],
                        'was': {'start': utc(was.isoformat()).isoformat(), 'end': until.isoformat()}, 'now': {'start': start.isoformat(), 'end': end.isoformat() if end else ''},
                        'title': a.get('title') or (a.get('was') or {}).get('title') or '', 'guests': []})
    return out


# --- promises and to-dos ----------------------------------------------------------------------------------------------------

def promise_changes(db, since):
    out = []
    for r in db.execute("SELECT c.at,c.old,c.new,c.event_id AS said,p.id,p.event_id,p.account_id,p.what FROM changes c JOIN promises p ON 'promise:'||p.id=c.node_id "
                        "WHERE c.tbl='promises' AND c.field='due' AND c.at>=? ORDER BY c.id", (since.isoformat(timespec='seconds'),)).fetchall():
        if not r['old'] or not r['new']:
            continue  # a first date is no change
        said = r['said'] and db.execute('SELECT occurred_at FROM events WHERE id=?', (r['said'],)).fetchone()
        if said and utc(said[0]) < since:
            continue  # an older message that was only read now: no news
        key = matter('promise', r['id'])
        held = next((x for x in out if x['key'] == key and utc(r['at']) - utc(x['at']) <= TOGETHER), None)
        if held:
            held.update(now={'start': r['new'], 'end': ''}, event_id=r['said'] or held['event_id'])
            continue
        out.append({'kind': 'promise_moved', 'key': key, 'at': utc(r['at']).isoformat(), 'account_id': r['account_id'], 'event_id': r['said'] or r['event_id'], 'about': [r['event_id']],
                    'promise': r['id'], 'topic': r['what'][:said_changes.SHORT], 'old': '', 'new': '', 'was': {'start': r['old'], 'end': ''}, 'now': {'start': r['new'], 'end': ''}, 'guests': []})
    return out


def plan_changes(db, since):
    """To-dos a newer message closed because their plan was overturned."""
    out = []
    for r in db.execute("SELECT d.created_at,s.id,s.due,s.event_ids,s.account_ids FROM decisions d JOIN suggestions s ON s.id=d.suggestion_id "
                        "WHERE d.id>='plan-changed:' AND d.id<'plan-changed;' AND d.created_at>=?", (since.isoformat(timespec='seconds'),)).fetchall():
        events, accounts = json.loads(r['event_ids'] or '[]'), json.loads(r['account_ids'] or '[]')
        if events and accounts:
            out.append({'kind': 'plan_dropped', 'key': matter('todo', r['id']), 'at': utc(r['created_at']).isoformat(), 'account_id': accounts[0], 'event_id': max(events), 'about': events,
                        'todo': r['id'], 'was': {'start': r['due'] or '', 'end': ''}, 'now': None, 'guests': []})
    return out


# --- all of them ------------------------------------------------------------------------------------------------------------

def heard(db):
    """What was read in the messages so far (machine/app/consequences.py, consequences_read)."""
    from machine.store import findings
    return json.loads(findings.state(db, FLAG, 'said') or '{}')


def _small(c):
    if not c['now'] or c['kind'].startswith('said_'):
        return False
    return not any(_days(c['was'][k], c['now'][k]) for k in ('start', 'end') if c['was'][k] and c['now'][k])


def _over(c, zone):
    """Whether what it was and what it is had both passed when it changed. Bookings have the clock of the place they are in."""
    at, last = utc(c['at']).astimezone(zone).replace(tzinfo=None), ''
    for span in filter(None, (c['was'], c['now'])):
        value = span['end'] or span['start']
        if value and len(value) > 10 and utc(value) and ('+' in value[10:] or value.endswith('Z')):
            value = utc(value).astimezone(zone).replace(tzinfo=None).isoformat()
        last = max(last, value if len(value) > 10 else value and value + 'T23:59')
    return bool(last) and last < at.isoformat()


def _twin(c, kept):
    """The one that is kept and is this same change told another way, if any."""
    if c['kind'] in said_changes.UNSURE and (same := next((other for other in kept if other['event_id'] == c['event_id'] and (other['now'] or {}).get('start', '')[:10] == c['now']['start'][:10]), None)):
        return same
    if c['kind'].startswith('said_'):
        return next((other for other in kept if other['key'] == c['key'] and other['now'] == c['now'] or _same_news(c, other)), None)
    if not c['kind'].startswith('event_'):
        return None
    for other in kept:
        if abs(utc(other['at']) - utc(c['at'])) > INSTEAD:
            continue
        if other['key'] == c['key']:  # the same meeting on two calendars; on one it moved again
            return other if other['event_id'] != c['event_id'] else None
        ride = other.get('booking')
        if ride and other['was']['start'][:10] == c['was']['start'][:10] and (
                trip_notes.same_place(c['title'], ride.get('to')) or trip_notes.same_place(c['title'], ride.get('name'))
                or ride.get('number') and ride['number'].replace(' ', '').casefold() in c['title'].replace(' ', '').casefold()):
            return other
    return None


def _same_news(c, other):
    """Whether a message only says what a booking, the calendar or somebody else already did: the same new day or the same value, about the same."""
    words = lambda x: opportunities._words(' '.join(str(v) for v in (x.get('topic') or x.get('title') or '', x.get('quote') or '', *(x.get('booking') or {}).values())))  # noqa: E731
    there = lambda x: (x['now'] or {}).get('start', '')[:10]  # noqa: E731
    if there(c) and there(c) == there(other) and c.get('event_id') is not None and c['event_id'] == other.get('event_id'):
        return True
    if there(c) != there(other) or not there(c) and c.get('new', '').casefold() != other.get('new', '').casefold():
        return False
    shared = {w for w in words(c) & words(other) if len(w) > 3 and w not in opportunities.MONTHS and not w.isdigit()}
    return len(shared) >= (2 if other.get('topic') else 1)


def _passed_on(db, found, read):
    """Without the promises that "moved" because somebody else only mentioned another day for them ("the caterer comes on the 19th", while the caterer
    said the 20th): that is a question, so the message's own change gets what it goes against. What nobody read yet (read: heard) waits for that, at most UNREAD."""
    fixed = {(c['event_id'], c['now']['start'][:10]): c for c in found if c['kind'] == 'said_fixed'}
    def sender(event):
        m = json.loads((db.execute('SELECT metadata FROM events WHERE id=?', (event,)).fetchone() or ['{}'])[0] or '{}')
        if said_changes.mine(db, m):
            return 'owner'
        return mail_senders.header_address(m.get('from')) or m.get('sender_id') or m.get('user_id') or m.get('from')
    out = []
    for c in found:
        if c['kind'] == 'promise_moved' and c['event_id'] != c['about'][0] and sender(c['event_id']) not in ('owner', sender(c['about'][0])):
            day, said = c['now']['start'][:10], read.get(str(c['event_id']))
            if other := fixed.get((c['event_id'], day)):
                other['against'] = c['about'][0]
            if said and any(x['kind'] == 'fixed' and x['day'] == day for x in said['changes']) or not said and timeutil.clock() - utc(c['at']) < UNREAD:
                continue
        out.append(c)
    return out


def changes(db, since, config, zone, told=()):
    """(the changes since then that matter, oldest first, and how many were left out by kind and why: {(kind, reason): n}).
    What came in on an account without an area, Work or Personal, is not looked at."""
    from machine.routines import affected
    areas, owner = affected.areas_of(config), affected.owners(config)
    found = [*booking_changes(db, since, told), *event_changes(db, since, lambda m: calendar_owned(m, owner), config), *plan_moves(db, since), *promise_changes(db, since), *plan_changes(db, since),
             *said_changes.changes(db, since, heard(db), matter), *said_changes.contract_changes(db, since, matter)]
    kept, left, it = [], collections.Counter(), None
    for c in sorted((c for c in _passed_on(db, found, heard(db)) if c['account_id'] in areas), key=lambda c: (not c['kind'].startswith('booking'), areas[c['account_id']] == 'personal', c['kind'].startswith('said_'), c['kind'] in said_changes.UNSURE, c['at'])):
        c['area'], small = areas[c['account_id']], _small(c)
        twin = _twin(c, kept)
        again = bool(twin) and c['kind'].startswith('said_') and c['event_id'] != twin['event_id'] and c['at'] > twin['at'] and twin['key'] in told
        why = 'ours' if c.pop('ours', False) else 'over' if _over(c, zone) else 'twin' if twin and not again else None
        if again and not why and c['key'] != twin['key']:  # told once more: what it adds goes into the to-do that is there (same_change.py)
            c['twin'] = twin.get('twin') or twin['key']
        if not why and small:
            c['small'], it = True, it or affected.Affected(db, config, zone)
        if why != 'ours' and small and (why or not (it.rows(c) or any(it.crossing(c, area) for area in it.others(c['area'])))):
            why = 'small'
        if why:
            left[c['kind'], why] += 1
        else:
            kept.append(c)
    return sorted(kept, key=lambda c: (c['at'], c['kind'] in said_changes.UNSURE)), left  # what surely changed first: a row is in one to-do of a message


def look(db, config=None, since=None, zone=None, told=None):
    """What changed since then and touches something, with what it touches and the words that rests on, oldest first: {'changes': [...]}. Plain code,
    in a process that only reads (machine/steps_apart.py finder). Only the kinds that speak (SPEAK).
    With `unread`: the messages the small model is to read for a change that is only said (said_changes.unread).
    told: {a matter there was a to-do of: what it was before all of it}; what is told again about one of these is given with `twin`, its key. What it touches is seen from there, and it is given too when it touches
    nothing any more, as it may have moved back."""
    if config is None:
        return {}
    from machine.routines import affected, consequence_look, counts_on
    zone, out = zoneinfo.ZoneInfo(zone), []
    found, _ = changes(db, utc(since), config, zone, told)
    it = affected.Affected(db, config, zone)
    for c in {c['key']: c for c in found}.values():  # what moved more than once is as it is now
        rows, said, newer = it.rows({**c, 'was': told.get(c['key']) or c['was']}) if c['kind'] in SPEAK else (), '', ()
        # A promise that moved by what somebody wrote is such a change too
        told_so = c['kind'].startswith('said_') or c['kind'] == 'promise_moved' and c['event_id'] not in c['about']
        loose = told_so and not consequence_look.only_asks(c) and (said := said_changes.said(db, config, c))
        if loose:  # whoever said it, and whoever was told: the small model says which of these count on it
            rows = rows if c['kind'] not in said_changes.UNSURE else []
            here = {(r['what'], r.get('ref') or r['id']) for r in rows}
            rows = counts_on.against(db, c) or [*rows, *(r for r in counts_on.candidates(it, c, said, c['area']) if (r['what'], r.get('ref') or r['id']) not in here)]
            newer = counts_on.newer(it, c, events.message_check(db, config, said_changes.side(c['area'])))
            c = {**c, 'newer': newer, **said_changes.context(db, config, c)}
        given = (rows or c['key'] in told) and consequence_look.told(db, config, c, rows)
        if given and (given['rows'] or c['key'] in told):
            out.append(given)
        # What must change on the other side, Work or Personal, is a matter of its own there, which never names this one
        for area in it.others(c['area']) if c.get('booking') or loose and c['kind'] not in said_changes.UNSURE else ():
            key = matter('apart', area, c['key'])
            over = counts_on.candidates(it, c, said, area, apart=True) if loose else it.crossing({**c, 'was': told.get(key) or c['was']}, area)
            if not over and key not in told or not consequence_look.told(db, config, c, ()):
                continue
            there = {**{k: c[k] for k in ('kind', 'at', 'was', 'now')}, 'key': key, 'area': area, 'event_id': over[0]['id'] if over else None, 'apart': True, 'booking': {'type': ''},
                     'other': c['event_id'], 'of': c['key'], 'guests': [], **({'said': said, 'newer': newer, 'before': c['before']} if loose else {})}
            given = consequence_look.told(db, config, there, over) if over else None
            if given and given['rows'] or key in told:
                out.append(given or {**there, 'event_id': None, 'words': '', 'rows': []})  # it runs into nothing any more
    from machine import kinds
    unread = said_changes.unread(db, config, utc(since), {int(i) for i in heard(db)}, it.areas, [*kinds.of(family=kinds.MAIL), *kinds.of(family=kinds.CHAT)])
    return {'changes': out, **({'unread': unread} if unread else {})}


# --- assistant changes ------------------------------------------------------------------------------------------------------

def report(db, config, now, zone, days=30):
    """Counts only, of the last days: {'days', 'kinds': {kind: {'changed', 'touching', 'sure', LEFT...}}, 'touched': {what: n}, 'said': how many
    matters the owner would have heard of, 'held': how many the limit of TWO_A_DAY kept back, 'weeks': {its Monday: said}, 'most': on one day,
    'messages': {'read', 'left', 'waiting'} (said_changes.counted), None while it is off, 'became': what came of it since it is on (became), or None}."""
    from machine.routines import affected
    found, left = changes(db, now.astimezone(dt.timezone.utc) - dt.timedelta(days=days), config, zone)
    kinds = {kind: collections.Counter() for kind in KINDS}
    for (kind, why), n in left.items():
        kinds[kind].update({'changed': n, why: n})
    touched, by_day, weeks, held, it = collections.Counter(), collections.Counter(), collections.Counter(), 0, affected.Affected(db, config, zone)
    for c in found:
        rows = it.rows(c)
        sure = any(r['sure'] for r in rows)
        kinds[c['kind']].update({'changed': 1, 'touching': int(bool(rows)), 'sure': int(sure)})
        touched.update(r['what'] for r in rows)
        if not rows:
            continue
        day = utc(c['at']).astimezone(zone).date()
        if by_day[day] >= TWO_A_DAY:
            held += 1
            continue
        by_day[day] += 1
        weeks[(day - dt.timedelta(days=day.weekday())).isoformat()] += 1
    from machine import kinds as sources
    from machine.store import findings
    on, since = findings.state(db, FLAG, 'on'), now.astimezone(dt.timezone.utc) - dt.timedelta(days=days)
    messages = said_changes.counted(db, config, utc(on), since, now.astimezone(dt.timezone.utc), {**{i: {'at': day} for day, ids in json.loads(findings.state(db, FLAG, 'read') or '{}').items() for i in ids}, **heard(db)}, it.areas, [*sources.of(family=sources.MAIL), *sources.of(family=sources.CHAT)]) if on else None
    return {'messages': messages, 'became': became(db, on, since) if on else None, 'days': days, 'kinds': {k: dict(+c) for k, c in kinds.items() if c}, 'touched': dict(touched.most_common()), 'said': sum(by_day.values()), 'held': held,
            'weeks': dict(sorted(weeks.items())), 'most': max(by_day.values(), default=0)}


def became(db, on, since):
    """What came of it, counts only: {'on': the day it was switched on, 'looked': changes looked into, 'again': told again or changed again, which went to the
    to-do that was there, 'todos': to-dos made, 'refused': {why the check said no: n}, 'waiting': for room, 'lines': {state: n} of those to-dos}."""
    from machine.store import findings
    since = max(utc(on), since).isoformat()
    seen = [v for v in json.loads(findings.state(db, FLAG, 'seen') or '{}').values() if v.get('days') and v['at'] >= since]
    count = lambda sql: dict(db.execute(sql, (FLAG, since)).fetchall())  # noqa: E731
    made = count('SELECT state,count(*) FROM findings WHERE maker=? AND shown_at>=? GROUP BY state')
    return {'on': on[:10], 'looked': len(seen), 'again': sum(bool(v.get('as')) for v in seen), 'todos': sum(made.values()),
            'refused': count("SELECT reason,count(*) FROM findings WHERE maker=? AND state='dropped' AND shown_at IS NULL AND looked_at>=? GROUP BY reason"),
            'waiting': sum(count("SELECT id,1 FROM findings WHERE maker=? AND state IN ('found','waiting') AND found_at>=?").values()),
            'lines': count('SELECT p.state,count(*) FROM finding_parts p JOIN findings f ON f.id=p.finding_id WHERE f.maker=? AND f.shown_at>=? GROUP BY p.state')}


SAID = {'booking_moved': 'Bookings that moved', 'booking_canceled': 'Bookings canceled', 'event_moved': 'Events that moved', 'event_canceled': 'Events canceled',
        'event_declined': 'Events declined', 'plan_moved': 'Plans from a chat with another time', 'promise_moved': 'Promises with another date', 'plan_dropped': 'To-dos whose plan was dropped',
        'said_date': 'Dates somebody said moved', 'said_deadline': 'Deadlines that moved', 'said_decision': 'Decisions taken back', 'said_supplier': 'Other suppliers', 'said_address': 'New addresses',
        'said_payment': 'Other ways to pay', 'said_off': 'Things and people not available after all', 'said_service': 'Services that end', 'said_asked': 'Proposals for another day', 'said_fixed': 'Days somebody gave', 'said_price': 'Prices that changed'}
TOUCHED = {'booking': 'bookings', 'event': 'calendar events', 'told': 'conversations that name the old date', 'doc': 'documents', 'promise': 'open promises', 'todo': 'open to-dos'}
WHY = {'small': 'under 30 minutes', 'over': 'over already', 'ours': 'done from here', 'twin': 'told twice'}


def lines(found):
    m = found['messages']
    read = [f"Messages read for it: {m['read']}. Never read, as the days' share of the budget was used up: {m['left']}. Still to read: {m['waiting']}"] if m else []
    if b := found['became']:
        few = lambda d, name=str: ', '.join(f'{n} {name(k)}' for k, n in sorted(d.items()))  # noqa: E731
        read += [f"Since it is on ({b['on']}): {b['looked']} looked into, {b['todos']} to-dos made, {b['again']} told again and put on the to-do that was there, {b['waiting']} waiting for room"
                 + (f", {sum(b['refused'].values())} refused by the check ({few(b['refused'])})" if b['refused'] else '') + '.', *([f"Lines of those to-dos: {few(b['lines'], lambda k: {'skipped': 'not needed'}.get(k, k))}"] if b['lines'] else [])]
    if not found['kinds']:
        return [f"No changes found in the last {found['days']} days.", *read]
    out = [f"The last {found['days']} days, counts only. Nothing of this is shown or sent anywhere.", '']
    for kind, c in found['kinds'].items():
        aside = ', '.join(f'{c[w]} {WHY[w]}' for w in LEFT if c.get(w))
        out.append(f"{SAID[kind]}: {c['changed']}" + (f' (left out: {aside})' if aside else '') + f". Touching something else: {c.get('touching', 0)}, {c.get('sure', 0)} of them for sure")
    out += ['', 'What they touched: ' + (', '.join(f'{n} {TOUCHED[w]}' for w, n in found['touched'].items()) or 'nothing'),
            f"It would have looked into {found['said']}, at most {found['most']} on one day" + (f", and left {found['held']} because of the limit of {TWO_A_DAY} a day" if found['held'] else '')]
    return [*out, *(f'  week of {week}: {n}' for week, n in found['weeks'].items()), *read]
