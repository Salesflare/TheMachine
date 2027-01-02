"""What a change touches (machine/routines/consequences.py), gathered by plain code: no model, nothing written, nothing said.

Affected.rows(change) gives at most MOST rows, each with what ties it to the change:
- booking: another booking of the same journey that no longer fits (a pick-up before the new arrival, a check-in late at night, a connection
  that is missed, a night too many or too few), or one made for the event that changed;
- event: something in the calendar at the new time that was not in the way at the old one, or that belongs to what was canceled;
- told: a conversation that names the old day with the people of the event, the project of the promise, or the place of the booking, or a
  time that evening when the owner is still on the way, where nobody said anything newer about it;
- promise, todo: one still open on the same project or with the same people, around the old date, or that rests on the same message.

{'what', 'why' (a code), 'sure', 'clash' (two times that are stored overlap), 'id' (the message or event that says it), 'ref' ('promise:12', 'todo:…', 'booking:…'), 'at'}. sure: the times collide, or a message
names it; anything else is a maybe, a question at most. No rows: nobody hears of the change. Whoever the owner wrote since the change heard it already
and is no row.

Only the change's own area is read. crossing gives what a ride now runs into on the other side, Work or Personal, for a matter of its own there. A booking has the clock of the place it is in, so an event is compared on the clock of its own zone when it has one."""
from __future__ import annotations

import datetime as dt
import json
import re
from zoneinfo import ZoneInfo

from machine import kinds, mail_senders, message_seal, todo_areas, todo_states
from machine.knowledge import event_notes, trip_notes
from machine.meetings import calendar_busy
from machine.meetings.calendar_clashes import firm
from machine.routines import opportunities, said_changes
from machine.routines.consequences import SMALL, matter, meta, utc
from machine.sources.calendar import calendar_owned, event_guests
from machine.store import graph_identifiers, said_days

MOST = 40
TOLD_MOST = 8        # conversations
TOLD_DAYS = 120      # a message older than this names another year's day, or was said long before
STAY_DAYS = 14  # of a canceled stay, the days somebody can have named
BESIDE = dt.timedelta(days=1)  # a stay this close to a canceled event can be for it
DAY_MOST = 200       # messages that name one day, the newest
LATE = 21            # a hotel's desk may be closed from here on
CONNECT = dt.timedelta(minutes=45)
OUT = dt.timedelta(minutes=30)       # from the plane to the desk
TIGHT = dt.timedelta(minutes=20)     # from a ride to what comes right after it: less than this can't be made
WAIT = dt.timedelta(hours=3)
NEAR = dt.timedelta(hours=12)        # a pick-up this close to an arrival is for it
HOME = {'flight': dt.timedelta(hours=2)}  # to be there before it leaves; any other ride half an hour
TIMES = re.compile(r'(?<![\d:.])([01]?\d|2[0-3])[:.hH]([0-5]\d)(?![\d:.]\d)')
LOOSE = 6                            # private messages that only name the day of an appointment, at most: somebody who would babysit says nothing of why
AROUND = dt.timedelta(days=3)        # of a promise or a to-do to the old date
MESSAGES = kinds.of(family=kinds.MAIL) + kinds.of(family=kinds.CHAT)
STARTS = {'booking': 0, 'event': 1, 'promise': 2, 'todo': 3, 'told': 4, 'doc': 5}
DOCS = kinds.of(flag='notes')
AHEAD = dt.timedelta(days=120)       # an announcement in the calendar this far ahead may still be about a release that moved


def areas_of(config):
    """{account id: its area}, for the accounts that have one."""
    return {a['id']: area for a in config.get('accounts') or () if a.get('enabled', True) and (area := todo_areas.area_of_account(a))}


def owners(config):
    return sorted({str(a['email']).lower() for a in config.get('accounts') or () if a.get('email')})


def _at(value):
    return trip_notes._at(value or '')


def _ends(b):
    return trip_notes._at(b.get('end') or '') or trip_notes._at(b['start'])


def as_row(b, why, sure, clash=False):
    """One mail can hold several bookings, so each has a ref of its own; it stays when the booking's times are read again."""
    return {'what': 'booking', 'why': why, 'sure': sure, 'clash': clash, 'id': b['event_id'], 'ref': 'booking:' + matter(trip_notes._ident(b)), 'at': b['start'], 'type': b['type'],
            'name': b.get('name') or ' '.join(x for x in (b.get('number') or b.get('by'), b.get('to') and f"({b['to']})") if x)}


class Affected:
    """The bookings, tickets and calendars are read once for all the changes of one look."""

    def __init__(self, db, config, zone):
        self.db, self.zone, self.areas, self.own = db, zone, areas_of(config), owners(config)
        self._trips = self._said = None

    def trips(self):
        """(every booking there is, each with its journey, tickets among them, [the journeys])."""
        if self._trips is None:
            found = trip_notes.bookings_now(self.db)[0]
            self._trips = found, event_notes.tickets(self.db)[0]
        return self._trips

    def booked(self, b):
        """When the first mail of this booking came."""
        if self._said is None:
            self._said = {}
            for r in self.db.execute('SELECT occurred_at,rows FROM trip_bookings ORDER BY occurred_at'):
                for x in json.loads(r['rows'] or '[]'):
                    if x.get('type') in trip_notes.TRAVEL and _at(x.get('start')):
                        for key in trip_notes._alike(x):
                            self._said.setdefault(key, utc(r['occurred_at']))
        return min((self._said[key] for key in trip_notes._alike(b) if key in self._said), default=utc(b['seen']))

    def accounts(self, area):
        return [k for k, a in self.areas.items() if a == area]

    # --- times --------------------------------------------------------------------------------------------------------------

    def clock(self, value, m=None):
        """A moment as the clock where it happens shows it: the event's own zone, else the owner's. Naive, as bookings are."""
        at = utc(value)
        if not at:
            return None
        name = str(((m or {}).get('start') or {}).get('timeZone') or '') if isinstance((m or {}).get('start'), dict) else ''
        try:
            zone = ZoneInfo(name) if '/' in name and not name.startswith('Etc/') else self.zone
        except (ValueError, OSError):
            zone = self.zone
        return at.astimezone(zone).replace(tzinfo=None)

    def when(self, change, key):
        """(from, until) of what it was or is, on the clock there; None without."""
        span = change[key]
        if not span or not span['start']:
            return None
        if change.get('booking') or len(span['start']) == 10:
            start, end = _at(span['start']), _at(span['end'])
            end = end or start
            return (start, end + dt.timedelta(hours=23, minutes=59)) if len(span['end'] or span['start']) == 10 else (start, end)
        m = self.event(change['event_id'])
        start = self.clock(span['start'], m)
        return start, self.clock(span['end'], m) or start

    def event(self, event_id):
        row = self.db.execute('SELECT metadata FROM events WHERE id=?', (event_id,)).fetchone()
        return meta(row) if row else {}

    def busy(self, area, start, end):
        """The timed events that take the owner's time there, as [(id, title, from, until, metadata)]."""
        out = []
        for r in self.db.execute("SELECT id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 AND occurred_at>=? AND occurred_at<=? "
                                 'AND +account_id IN (SELECT value FROM json_each(?))',
                                 ((start - dt.timedelta(days=2)).isoformat(), (end + dt.timedelta(days=1)).isoformat(), json.dumps(self.accounts(area)))):
            m = meta(r)
            if m.get('all_day') or m.get('event_type') or not calendar_busy.mine(m) and not calendar_owned(m, self.own) or not calendar_busy.blocks(m):
                continue
            a, b = self.clock(r['occurred_at'], m), self.clock(m.get('end_at'), m)
            if a and b and a < b and a < end and b > start:
                out.append((r['id'], r['title'] or '', a, b, m))
        return out

    # --- the rows -----------------------------------------------------------------------------------------------------------

    def rows(self, change):
        found = [*self.by_topic(change), *({**r, 'sure': False} for r in self.open(change) if r['what'] == 'todo')] if change.get('topic') else [*(self.by_booking(change) if change.get('booking') else self.by_event(change) if 'title' in change else ()),
                 *self.told(change), *self.open(change)]
        if change.get('small'):
            found = self.right_after(change, found)
        seen, out, wrote = {('event', change['event_id'])}, [], self.wrote(change)
        for r in sorted(found, key=lambda r: (not r['sure'], STARTS[r['what']], r.get('at') or '')):
            key = r['what'], r.get('ref') or r['id']
            if key not in seen and not (wrote and r['what'] in ('booking', 'told') and self.heard(r, wrote)):
                seen.add(key)
                out.append(r)
        return out[:MOST]

    def others(self, area):
        return sorted(set(self.areas.values()) - {area})

    def right_after(self, change, found):
        """Of a shift under consequences.SMALL: what starts within that time after it, which the shift can break."""
        was, now = self.when(change, 'was'), change['now'] and self.when(change, 'now')
        if not now or now[1] <= was[1]:
            return []
        ride, out = bool(change.get('booking')), []
        for r in found:
            at = r.get('when') or _at(r.get('at')) if r['what'] in ('booking', 'event') or r.get('when') else None
            if at and 'T' in str(r.get('at')) and (was[1] < at if ride else was[1] <= at) and at <= now[1] + SMALL:
                sure = r['sure'] and (not ride or at < now[1] + TIGHT)
                out.append({**r, 'sure': sure, 'clash': bool(sure and r.get('clash'))})
        return out

    def crossing(self, change, area):
        """What a ride now runs into on another side, Personal or a company's: an event with somebody else there, or somebody who counts on the owner at that time."""
        was, now = self.when(change, 'was'), change['now'] and self.when(change, 'now')
        if not now or not was or not change.get('booking') or change['booking']['type'] not in trip_notes.RIDES:
            return []
        there = {**change, 'area': area}
        found = [r for r in self.told(there) if r['why'] == 'waits']
        # With the ride itself in the calendar, the events it clashes with have their own to-do (machine/meetings/calendar_clashes.py)
        if not any(self.about_ride(title, change['booking']) for _, title, *_ in self.busy(change['area'], now[0], now[1] + dt.timedelta(minutes=1))):
            found = [r for r in self.meanwhile(there, was, now, self.trips()[1]) if r['what'] == 'booking' or event_guests(self.event(r['id']))] + found
        if change.get('small'):
            found = self.right_after(there, found)
        wrote = self.wrote(there)
        return [r for r in found if r['what'] == 'event' or not (wrote and self.heard(r, wrote))][:MOST]

    def wrote(self, change):
        """Who the owner wrote in the days after the change, and in which conversations: {address or (account, conversation)}."""
        at, out = utc(change['at']), set()
        for r in self.db.execute('SELECT id,account_id,metadata FROM events WHERE deleted=0 AND occurred_at>:at AND occurred_at<:until AND account_id IN (SELECT value FROM json_each(:accounts)) '
                                 'AND +kind IN (SELECT value FROM json_each(:kinds)) ORDER BY occurred_at LIMIT 2000',
                                 {'at': at.isoformat(), 'until': (at + AROUND).isoformat(), 'accounts': json.dumps(self.accounts(change['area'])), 'kinds': json.dumps(MESSAGES)}):
            m = meta(r)
            if said_changes.mine(self.db, m):
                out |= {a for _, a in mail_senders.addresses(m.get('to'))} | {self.conversation(r, m)}
        return out

    def heard(self, row, wrote):
        found = self.db.execute('SELECT id,account_id,metadata FROM events WHERE id=?', (row['id'],)).fetchone()
        m = meta(found) if found else {}
        return bool(found) and (self.conversation(found, m) in wrote or mail_senders.header_address(m.get('from')) in wrote)

    def by_booking(self, change):
        what, was, now = change['booking']['type'], self.when(change, 'was'), change['now'] and self.when(change, 'now')
        at, others, tickets = self.clock(change['at']), *self.trips()
        mine = [b for b in others if self.areas.get(b['account_id']) == change['area'] and not b.get('others') and not self.itself(change, b)]
        group = next((g for g in trip_notes.journeys(sorted([*mine, self.as_booking(change, 'was')], key=lambda b: (b['start'], b['type'])))
                      if any(b.get('changed') for b in g)), [])
        out = []

        def row(b, why, sure=True):
            out.append(as_row(b, why, sure, bool(now) and what in trip_notes.RIDES and self.overlaps(b, why, was, now)))
        rest = [b for b in group if not b.get('changed') and _ends(b) >= at]
        if what == 'event':
            return []  # who counts on it is in told
        if what in trip_notes.RIDES:
            for b in rest:
                if why := self.no_longer_fits(b, was, now) if now else 'trip':
                    row(b, why, sure=bool(now))
            out += self.meanwhile(change, was, now, tickets)
        elif rest and what in trip_notes.STAYS and not now:  # the trip goes on without a place to stay, unless there is another one
            if any(b['type'] in trip_notes.STAYS and _at(b['start']).date() <= was[0].date() and _ends(b).date() >= was[1].date() for b in mine):
                return []
            row(next((b for b in rest if b['type'] in trip_notes.RIDES), rest[0]), 'no_stay')
        elif rest and what in ('car', 'taxi') and not now:
            row(next((b for b in rest if b['type'] in trip_notes.STAYS), rest[0]), 'no_car', sure=False)
        elif rest and what in trip_notes.STAYS:
            for b in rest:
                if b['type'] in trip_notes.RIDES and (_ends(b).date() == was[0].date() != now[0].date() or _at(b['start']).date() == was[1].date() != now[1].date()):
                    row(b, 'other_days')
        return out

    def overlaps(self, b, why, was, now):
        """Whether another booking and the ride's new times are in each other's way, by the two as they are stored: without the time a desk
        or a change of trains takes, and no matter what suits."""
        (_, came), (leaves, comes) = was, now
        if b['type'] in trip_notes.STAYS or b['type'] == 'parking':
            return why in ('night_unused', 'other_days')
        start = _at(b['start'])
        return start < comes if start >= came - dt.timedelta(hours=1) else _ends(b) > leaves

    def itself(self, change, b):
        """Whether a booking is the one that changed, as it is now (a ride that took its place has a number of its own)."""
        mine, now = change['booking'], change['now'] or change['was']
        return b['type'] == mine['type'] and b['start'] in (now['start'], change['was']['start']) and all(
            not mine.get(k) or not b.get(k) or trip_notes.same_place(mine.get(k), b.get(k)) or mine[k] == b.get(k) for k in ('from', 'to', 'name'))

    def as_booking(self, change, key):
        return {**change['booking'], **{k: v for k, v in change[key].items() if v}, 'event_id': change['event_id'], 'account_id': change['account_id'], 'seen': change['at'], 'changed': True}

    def no_longer_fits(self, b, was, now):
        """Why another booking of the journey doesn't fit a ride's new times, or None when it still does or never hung on it."""
        (left, came), (leaves, comes) = was, now
        start, end, timed = _at(b['start']), _ends(b), 'T' in b['start']
        if b['type'] in trip_notes.STAYS:
            if start.date() == came.date():  # where it took them
                if comes.date() < came.date():
                    return 'night_short'
                if comes.date() > came.date():
                    return 'late_check_in' if comes.date() - came.date() == dt.timedelta(days=1) and comes.hour < 6 else 'night_unused'
                return 'late_check_in' if comes.hour >= LATE > came.hour else None
            if b.get('end') and end.date() == left.date() != leaves.date():  # where it took them from
                return 'night_short' if leaves.date() > left.date() else 'night_unused'
            return None
        if b['type'] in ('car', 'taxi') and timed and came - dt.timedelta(hours=1) <= start <= came + NEAR:
            return 'before_arrival' if start < comes + OUT and comes > came else 'long_wait' if start - comes > WAIT and comes < came else None
        if b['type'] == 'taxi' and timed and left - NEAR <= start < left:
            return 'wrong_time' if abs(leaves - left) >= OUT else None
        if b['type'] == 'car' and b.get('end') and 'T' in b['end'] and left - NEAR <= end <= left:
            return 'returned_late' if leaves < end + OUT else None
        if b['type'] in trip_notes.RIDES and timed:
            if came <= start <= came + trip_notes.NEAR and start < comes + CONNECT:
                return 'missed_connection'
            if left - trip_notes.NEAR <= end <= left and end > leaves - CONNECT:
                return 'missed_connection'
            return None
        if b['type'] == 'parking':
            if start <= left and (leaves < start or leaves.date() < start.date()):
                return 'other_days'
            return 'other_days' if b.get('end') and came.date() <= end.date() and comes > end + (dt.timedelta(0) if 'T' in b['end'] else dt.timedelta(hours=23, minutes=59)) else None
        return None

    def meanwhile(self, change, was, now, tickets):
        """What is planned while a ride now runs, and did not run into it before. Without a new one: what is planned where it went."""
        ride, out = change['booking'], []
        if now:
            margin = HOME.get(ride['type'], OUT)
            busy = lambda a, b, span: a < span[1] + OUT and b > span[0] - margin  # noqa: E731
            hits = [(e, e[2] < now[1] and e[3] > now[0]) for e in self.busy(change['area'], now[0] - margin, now[1] + OUT) if busy(e[2], e[3], now) and not busy(e[2], e[3], was)]
            for t in tickets:
                start = _at(t['start'])
                if self.areas.get(t['account_id']) == change['area'] and 'T' in t['start'] and busy(start, start + dt.timedelta(hours=1), now) and not busy(start, start + dt.timedelta(hours=1), was):
                    out.append(as_row(t, 'meanwhile', True, now[0] < start < now[1]))
        else:
            until = was[1] + dt.timedelta(days=1)
            there = [e for e in self.busy(change['area'], was[1], was[1] + dt.timedelta(days=14)) if trip_notes.same_place(e[4].get('location'), ride.get('to'))]
            hits = [(e, True) for e in there] + [(e, False) for e in self.busy(change['area'], was[1], until) if event_guests(e[4])]
        for (event_id, title, start, _, _), sure in hits:
            if not self.about_ride(title, ride):
                out.append({'what': 'event', 'why': 'meanwhile' if now else 'there', 'sure': sure, 'clash': bool(now) and sure, 'id': event_id, 'at': start.isoformat(), 'name': title})
        return out

    def about_ride(self, title, ride):
        """Whether an event in the calendar is the ride itself."""
        number = str(ride.get('number') or '').replace(' ', '').casefold()
        return bool(number) and number in title.replace(' ', '').casefold() or trip_notes.same_place(title, ride.get('to')) and trip_notes.same_place(title, ride.get('from')) \
            or any(w in title.casefold().split() for w in ('flight', 'vlucht', 'vol', 'flug', 'vuelo', 'voo')) and trip_notes.same_place(title, ride.get('to'))

    def by_event(self, change):
        m, was, now = self.event(change['event_id']), self.when(change, 'was'), change['now'] and self.when(change, 'now')
        out = []
        # Who moved it themselves in their calendar saw what was there. With nobody else on the other one there is nobody to ask: a question at most
        if now and not m.get('all_day') and not change.get('mine'):
            for event_id, title, start, end, other in self.busy(change['area'], *now):
                sure = bool(event_guests(other)) and firm(other, lambda m: True)
                if event_id != change['event_id'] and not (m.get('ical_uid') and m['ical_uid'] == other.get('ical_uid')) and not (start < was[1] and end > was[0]) \
                        and (title.strip().casefold(), start) != (change['title'].strip().casefold(), now[0]):
                    out.append({'what': 'event', 'why': 'same_time', 'sure': sure, 'clash': sure, 'id': event_id, 'at': start.isoformat(), 'name': title})
        guests, known = {g['email'] for g in change['guests']}, utc(m.get('created'))
        planned = lambda b: bool(known and (self.booked(b) or known) > known)  # noqa: E731 - booked once it was known: then it can be for it
        if not now:  # what was only there for it: with the same people or about the same thing, that day or the one before
            for event_id, title, start, _, other in self.busy(change['area'], was[0] - dt.timedelta(days=1), was[1] + dt.timedelta(hours=12)):
                same = {g['email'] for g in event_guests(other)}
                if event_id != change['event_id'] and (guests & same or not same and len(opportunities._words(title) & opportunities._words(change['title'])) >= 2):
                    out.append({'what': 'event', 'why': 'for_it', 'sure': False, 'id': event_id, 'at': start.isoformat(), 'name': title})
        for b in [*self.trips()[0], *self.trips()[1]]:
            if b.get('others') or self.areas.get(b['account_id']) != change['area']:
                continue
            start, end = _at(b['start']), _ends(b)
            there = trip_notes.same_place(m.get('location'), b.get('to') or b.get('where'))
            if now and b['type'] in trip_notes.RIDES and 'T' in b['start'] and start < now[1] and end > now[0] and not (start < was[1] and end > was[0]):
                why, sure = 'same_time', True
            elif there and b['type'] in trip_notes.RIDES and was[0] - dt.timedelta(days=1) <= end <= was[0] and not (now and end <= now[0] <= end + dt.timedelta(days=1)):
                if not now and not planned(b):
                    continue
                if not now:
                    out.append({**as_row(b, 'for_it', False), 'for': True})  # it took them there, and may still be wanted
                    continue
                why, sure = 'for_it', True
            elif there and b['type'] in trip_notes.STAYS and now and start.date() <= was[0].date() <= end.date() and not start.date() <= now[0].date() <= end.date():
                why, sure = 'for_it', not self.busy_there(change, b, start, end)
            elif there and b['type'] in trip_notes.STAYS and not now and start.date() - BESIDE <= was[0].date() <= end.date() + BESIDE and planned(b):
                out.append({**as_row(b, 'for_it', False), 'for': True})  # booked once it was planned, in its town, a day around it at most: then ask
                continue
            elif b['type'] == 'event' and b['start'][:10] == was[0].date().isoformat() and len(opportunities._words(b.get('name')) & opportunities._words(change['title'])) >= 2:
                why, sure = 'for_it', bool(now)
            else:
                continue
            out.append(as_row(b, why, sure, why == 'same_time'))
        return out

    def busy_there(self, change, b, start, end):
        """Whether something else during a stay is in the same town, so the stay isn't only for what changed."""
        return any(event_id != change['event_id'] and trip_notes.same_place(other.get('location'), b.get('where') or b.get('to'))
                   for event_id, _, _, _, other in self.busy(change['area'], start, end + dt.timedelta(days=1)))

    # --- something with a name: a release, a supplier, an address ------------------------------------------------------------

    def by_topic(self, change):
        """Who was promised it or told the old value, what depends on it, and the documents and calendar entries about it. Sure: an open promise of
        the owner's, or words that name the old value. Only the topic: a question, for the look to settle."""
        topic = sorted((w.casefold() for w in {*opportunities.WORD.findall(change['topic'])} if w.casefold() in opportunities._words(change['topic']) and (len(w) > 3 or w.isupper() or any(c.isdigit() for c in w))), key=len, reverse=True)[:4]  # "CSV", never "the"
        if not topic:
            return []
        at, (was, now) = utc(change['at']), (_at(change[k]['start']) if change[k] and change[k]['start'] else None for k in ('was', 'now'))
        since, before, area = (at - dt.timedelta(days=TOLD_DAYS)).isoformat(), at.isoformat(), change['area']
        shared = lambda text: sum(bool(re.search(rf'\b{re.escape(t[:6] if len(t) > 6 else t)}', text)) for t in topic)  # noqa: E731
        about, same = lambda text: shared(text) > 0, lambda text: shared(text) >= min(2, len(topic))  # one word in common is another thing that was promised
        kind, spoken = said_changes.KINDS.get(change['kind'].removeprefix('said_')) or {}, [w for w in re.findall(r'\w+', change['old'].casefold()) if len(w) > 3 or any(c.isdigit() for c in w)]
        named = lambda text: self.names_day(text, was, now) if was else bool(spoken) and all(re.search(rf'\b{re.escape(w)}\b', text) for w in spoken)  # noqa: E731
        people, projects = self.around(change)
        near = self.about([*people, *projects], since, before)
        ids = near | self.with_words(topic[:2], area) | (self.with_words(spoken[:5], area) if spoken else set())
        own = self.db.execute('SELECT id,account_id,metadata FROM events WHERE id=?', (change['event_id'],)).fetchone()
        there, firms = own and self.conversation(own, meta(own)), {a.partition('@')[2] for a in self.own} if area != 'personal' else set()
        promised = {r['event_id']: r for r in self.db.execute("SELECT id,event_id,account_id,direction,who,what,due FROM promises WHERE status IN ('open','carded') AND created_at>=? AND created_at<?", (since, before))
                    if self.areas.get(r['account_id']) == area and r['direction'] == 'mine' and (r['id'] == change.get('promise') or same(str(r['what']).casefold()))}
        out, last = [], {}
        for r in self.db.execute('SELECT id,account_id,kind,occurred_at,title,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(:ids)) AND +account_id IN (SELECT value FROM json_each(:accounts)) '
                                 'AND +kind IN (SELECT value FROM json_each(:kinds)) AND +occurred_at>=:since AND +occurred_at<:before ORDER BY occurred_at',
                                 {'ids': json.dumps(sorted((ids | set(promised)) - {change['event_id']})), 'accounts': json.dumps(self.accounts(area)), 'kinds': json.dumps([*MESSAGES, *DOCS]), 'since': since, 'before': before}):
            m, text = meta(r), f"{r['title']}\n{r['body']}".casefold()
            old, promise = bool(named(text)), promised.get(r['id'])
            if r['kind'] in DOCS:
                if old and about(text):
                    out.append({'what': 'doc', 'why': 'old_value', 'sure': not kind.get('asks'), 'id': r['id'], 'at': r['occurred_at']})
                continue
            key = self.conversation(r, m)
            if key == there or not promise and (not about(text) and not (old and kind.get('names')) or kind.get('names') and not old):
                continue
            sender = mail_senders.header_address(m.get('from'))
            if not promise and not kind.get('names') and (m.get('list_unsubscribe') or m.get('list_id') or mail_senders.automated(m) or mail_senders.bulk(sender)):
                continue
            to = sender if sender not in self.own else next((a for _, a in mail_senders.addresses(m.get('to'))), '')
            if not promise and not old and to.partition('@')[2] in firms:
                continue  # a colleague who only talks about it
            before_it = last.get(key)
            sure = bool(promise or old) and not kind.get('asks')
            if not before_it or sure >= before_it['sure']:
                last[key] = {'what': 'told', 'why': 'promised' if promise else 'old_value' if old else 'depends', 'sure': sure, 'id': r['id'], 'at': r['occurred_at'], 'to': to, **({'whom': promise['who']} if promise else {})}
        seen = {}
        for key, r in sorted(last.items(), key=lambda x: (x[1]['why'] != 'promised', not x[1]['sure'], x[1]['at'])):
            to = r.pop('to')
            # One line for each person; what they wrote themselves about it goes along once, for the look to read with it
            if to and (to in seen and (r['why'] != 'depends' and r['why'] in seen[to] or len(seen[to]) > 1)) or self.heard_new(key, r, now, change['new']):
                continue
            if to in seen:
                r['sure'] = False
            seen.setdefault(to, []).append(r['why'])
            out.append(r)
        return [*self.entries(change, about, was, now, at), *out[:TOLD_MOST + 4]]

    def names_day(self, text, was, now):
        """Whether it names that day, or its month by name when the new one is in another."""
        days = opportunities.dates_in(text)
        if ('md', was.month, was.day) in days:
            return True
        months = {opportunities.MONTHS[w] for w in re.findall(r'[^\W\d_]{4,}', text) if w in opportunities.MONTHS}
        return was.month in months and not any(d[0] == 'md' and d[1] == was.month for d in days) and (not now or now.month != was.month)

    def heard_new(self, key, r, now, new):
        """Whether that conversation has the new value already."""
        account, name, value = key
        words = re.findall(r'\w{2,}', new.casefold())
        if name == 'id' or not now and not words:
            return False
        for later in self.db.execute(self.LATER[name], {'key': value, 'account': account, 'at': r['at']}):
            text = f"{later['title']}\n{later['body']}".casefold()
            if later['occurred_at'] > r['at'] and (('md', now.month, now.day) in opportunities.dates_in(text) if now else all(w in text for w in words)):
                return True
        return False

    def entries(self, change, about, was, now, at):
        """Calendar entries ahead about it, also those of a whole day: an announcement, a newsletter, a launch."""
        out = []
        for r in self.db.execute("SELECT id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 AND occurred_at>=? AND occurred_at<? AND +account_id IN (SELECT value FROM json_each(?)) "
                                 'ORDER BY occurred_at', (at.isoformat(), (at + AHEAD).isoformat(), json.dumps(self.accounts(change['area'])))):
            m = meta(r)
            if r['id'] == change['event_id'] or not about(str(r['title']).casefold()) or not calendar_busy.mine(m) and not calendar_owned(m, self.own):
                continue
            day = self.clock(r['occurred_at'], m)
            out.append({'what': 'event', 'why': 'announces', 'sure': bool(was and day and was.date() <= day.date() and (not now or day.date() < now.date())), 'id': r['id'], 'at': r['occurred_at'] if m.get('all_day') is not True else r['occurred_at'][:10]})
        return out[:TOLD_MOST]

    # --- who was told, and what is open -------------------------------------------------------------------------------------

    def around(self, change):
        """(the people, the projects) of a change as the Graph has them."""
        events, people = [change['event_id'], *change.get('about', ())], [n for n, _ in graph_identifiers.having(self.db, ['email:' + g['email'] for g in change['guests']])]
        rows = self.db.execute("SELECT DISTINCT n.id,n.kind FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id WHERE g.probable=0 AND n.kind IN ('person','project') "
                               'AND g.event_id IN (SELECT value FROM json_each(?))', (json.dumps(events),)).fetchall()
        if not change.get('booking') and not change['kind'].startswith('event_'):
            people += [r['id'] for r in rows if r['kind'] == 'person']
        return sorted(set(people)), sorted(r['id'] for r in rows if r['kind'] == 'project')

    def about(self, nodes, since, before, limit=DAY_MOST):
        """The messages on these people or projects in a stretch, the newest of each first."""
        out = set()
        for node in nodes:
            out |= {r[0] for r in self.db.execute('SELECT event_id FROM graph_events WHERE node_id=? AND at>=? AND at<? AND +probable=0 ORDER BY at DESC LIMIT ?', (node, since, before, limit))}
        return out

    def told(self, change):
        """The conversations that count on the old day."""
        was = self.when(change, 'was')
        if not was:
            return []
        at, day = utc(change['at']), was[0].date()
        place, event = change.get('booking'), 'title' in change
        row = self.db.execute('SELECT id,account_id,metadata FROM events WHERE id=?', (change['event_id'],)).fetchone() if change.get('plan') else None
        there = row and self.conversation(row, meta(row))  # where it was agreed, they know
        known, people_there = {g['email'] for g in change['guests']}, 0
        days = sorted({day, was[1].date()}) if place and place['type'] in trip_notes.RIDES else [day]  # a night train is there the next day
        if place and place['type'] in trip_notes.STAYS and not change['now']:  # somebody can count on any day of it
            days = [day + dt.timedelta(days=n) for n in range(min((was[1].date() - day).days, STAY_DAYS) + 1)]
        since, before = (at - dt.timedelta(days=TOLD_DAYS)).isoformat(), at.isoformat()
        people, projects = self.around(change)
        near = self.about([*people, *projects], since, before)
        named = {i for d in days for i in said_days.on(self.db, d.isoformat(), self.accounts(change['area']), DAY_MOST)}
        mine = {change['event_id'], *change.get('about', ())}
        if place:
            near |= self.name_it(place, change['area'])
        now = change['now'] and self.when(change, 'now')
        same_day, last = bool(now) and now[0].date() == day, {}
        late = (was[1] - OUT, now[1] + OUT) if now and place and place['type'] in trip_notes.RIDES and now[1] > was[1] and was[1].hour + was[1].minute else None
        if late or event or place and not now:
            named |= {i for d in days for i in self.name_day(d, change['area'])}
        booked = {r[0] for r in self.db.execute('SELECT event_id FROM trip_bookings WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(sorted((near | named) - mine)),))}
        for r in self.db.execute('SELECT id,account_id,kind,occurred_at,title,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(:ids)) '
                                 'AND +account_id IN (SELECT value FROM json_each(:accounts)) AND +kind IN (SELECT value FROM json_each(:kinds)) AND +occurred_at>=:since AND +occurred_at<:before '
                                 'ORDER BY occurred_at', {'ids': json.dumps(sorted((near | named) - mine - booked)), 'accounts': json.dumps(self.accounts(change['area'])), 'kinds': json.dumps(MESSAGES),
                                                          'since': since, 'before': before}):
            m = meta(r)
            if m.get('list_unsubscribe') or m.get('list_id') or mail_senders.automated(m) or mail_senders.bulk(mail_senders.header_address(m.get('from'))) or m.get('bookings'):
                continue
            text = f"{r['title']}\n{r['body']}"
            if r['id'] not in named and not {('md', d.month, d.day) for d in days} & opportunities.dates_in(text):
                continue
            waits = late and min((x for d in days if (x := self.says_time(text, d, *late))), default=None)  # somebody counts on the owner while they now travel
            if event:
                who = mail_senders.header_address(m.get('from'))
                if there == self.conversation(r, m) or who in known or not (r['id'] in near or self.about_it(text, change, was) or change['area'] == 'personal' and people_there < LOOSE):
                    continue
                people_there += r['id'] not in near
            elif not waits and (r['id'] not in near and (now or not place) or place and not self.says_place(text, place)):
                continue
            clock = any(c in text for x in (was if place else was[:1]) if x.hour or x.minute for c in (f'{x:%H:%M}', f'{x:%H.%M}', f'{x:%Hh%M}'))
            if same_day and not clock and not place:
                continue  # the day still holds
            off = place and not now  # they may still go, or meet somewhere else: nobody hears it is off on a guess
            last[self.conversation(r, m)] = r, (clock or not same_day) and not off and not event, waits  # an event's guests may know it from the invite
        rows = [{'what': 'told', 'why': 'waits' if waits else 'old_day', 'sure': sure, 'id': r['id'], 'at': r['occurred_at'], **({'when': waits} if waits else {})}
                for key, (r, sure, waits) in last.items() if not self.newer(key, r, change)]
        return sorted(rows, key=lambda r: r['at'], reverse=True)[:TOLD_MOST]

    def about_it(self, text, change, was):
        """Whether a message that names the day is about what was planned then: a word of its name, or a time around it."""
        return bool(opportunities._words(change['title']) & opportunities._words(text)) or bool(self.says_time(text, was[0].date(), was[0] - dt.timedelta(hours=1), was[1] + dt.timedelta(hours=1)))

    def says_time(self, text, day, start, end):
        """The first time of that day it gives in this stretch, or None."""
        return min((at for h, m in TIMES.findall(text) if start <= (at := dt.datetime.combine(day, dt.time(int(h), int(m)))) <= end), default=None)

    def name_it(self, booking, area):
        """The newest messages with the name of the place a booking is for in them."""
        words = re.findall(r'[^\W_]{3,}', trip_notes._town(booking.get('to') or booking.get('where') or booking.get('name')).casefold())
        return self.with_words(words, area) if words else set()

    def name_day(self, day, area):
        """The newest messages with a day in words, "March 8" or "8 maart": said_days has only the ones in digits."""
        return {i for month in {m for m, n in opportunities.MONTHS.items() if n == day.month and len(m) >= 3} for i in self.with_words([str(day.day), month], area)}

    def coming(self, first, last, area):
        """The newest messages that may name a day in this stretch: with the name of its months, or a date in digits."""
        from machine.store import said_days
        days = [first + dt.timedelta(days=n) for n in range((last - first).days + 1)]
        words = {m for m, n in opportunities.MONTHS.items() if n in {d.month for d in days} and len(m) >= 3}
        return {i for m in words for i in self.with_words([m], area)} | {i for d in days for i in said_days.on(self.db, d.isoformat(), self.accounts(area), 60)}

    def with_words(self, words, area):
        return {r[0] for r in self.db.execute('SELECT e.id FROM event_search CROSS JOIN events e ON e.id=event_search.rowid WHERE event_search MATCH :match AND e.deleted=0 '
                                              'AND e.account_id IN (SELECT value FROM json_each(:accounts)) ORDER BY event_search.rowid DESC LIMIT :most',
                                              {'match': message_seal.match(self.db, words, ' AND '), 'accounts': json.dumps(self.accounts(area)), 'most': DAY_MOST})}

    def says_place(self, text, booking):
        number = str(booking.get('number') or '').replace(' ', '').casefold()
        name = ' '.join(str(booking.get('name') or '').split()).casefold()
        return bool(number) and number in text.replace(' ', '').casefold() or len(name) > 3 and name in ' '.join(text.split()).casefold() or trip_notes.same_place(text, trip_notes._town(booking.get('to') or booking.get('where') or booking.get('name')))

    def conversation(self, r, m):
        return r['account_id'], next((k for k in ('thread_id', 'chat_id', 'channel_id', 'conversation_id') if m.get(k)), 'id'), str(
            m.get('thread_id') or m.get('chat_id') or m.get('channel_id') or m.get('conversation_id') or r['id'])

    LATER = {
        'thread_id': "SELECT title,body,occurred_at FROM events WHERE json_extract(metadata,'$.thread_id')=:key AND +account_id=:account AND deleted=0 AND +occurred_at>=:at ORDER BY occurred_at DESC LIMIT 20",
        'chat_id': "SELECT title,body,occurred_at FROM events WHERE json_extract(metadata,'$.chat_id')=:key AND +account_id=:account AND deleted=0 AND occurred_at>=:at ORDER BY occurred_at DESC LIMIT 20",
        'channel_id': "SELECT title,body,occurred_at FROM events WHERE json_extract(metadata,'$.channel_id')=:key AND +account_id=:account AND deleted=0 AND occurred_at>=:at ORDER BY occurred_at DESC LIMIT 20",
        'conversation_id': "SELECT title,body,occurred_at FROM events WHERE json_extract(metadata,'$.conversation_id')=:key AND +account_id=:account AND deleted=0 AND +occurred_at>=:at ORDER BY occurred_at DESC LIMIT 20"}

    def newer(self, key, r, change):
        """Whether the conversation heard of the new day already."""
        account, name, value = key
        now = change['now'] and self.when(change, 'now')
        if name == 'id' or not now or now[0].date() == self.when(change, 'was')[0].date():
            return False
        day = now[0].date()
        for later in self.db.execute(self.LATER[name], {'key': value, 'account': account, 'at': r['occurred_at']}):
            text = f"{later['title']}\n{later['body']}"
            if later['occurred_at'] > r['occurred_at'] and (day.isoformat() in said_days.named(text, utc(later['occurred_at']).date()) or ('md', day.month, day.day) in opportunities.dates_in(text)):
                return True
        return False

    def open(self, change):
        """Promises and to-dos still open then, on the change's message, or around the old date on its project or with its people."""
        was = self.when(change, 'was')
        people, projects = self.around(change)
        at = utc(change['at'])
        events = {change['event_id'], *change.get('about', ())}
        near = events | (self.about([*people, *projects], (at - dt.timedelta(days=TOLD_DAYS)).isoformat(), at.isoformat()) if was else set())
        low, high = ((was[0] - AROUND).date().isoformat(), (was[1] + AROUND).date().isoformat()) if was else ('9', '0')
        given = {'ids': json.dumps(sorted(near)), 'mine': json.dumps(sorted(events)), 'low': low, 'high': high, 'at': change['at']}
        out = []
        for r in self.db.execute("SELECT id,event_id,account_id,due,event_id IN (SELECT value FROM json_each(:mine)) AS same FROM promises WHERE event_id IN (SELECT value FROM json_each(:ids)) "
                                 "AND created_at<:at AND (status IN ('open','carded') OR updated_at>:at) AND (due BETWEEN :low AND :high OR event_id IN (SELECT value FROM json_each(:mine)))", given):
            if r['id'] != change.get('promise') and self.areas.get(r['account_id']) == change['area']:
                out.append({'what': 'promise', 'why': 'same_message' if r['same'] else 'around', 'sure': bool(r['same']) and 'title' not in change, 'ref': f"promise:{r['id']}", 'at': r['due'] or ''})
        for r in self.db.execute('SELECT s.id,s.due,s.account_ids,max(j.ref IN (SELECT value FROM json_each(:mine))) AS same FROM ref_suggestion_events j JOIN suggestions s ON s.id=j.suggestion_id '
                                 "WHERE j.ref IN (SELECT value FROM json_each(:ids)) AND NOT EXISTS(SELECT 1 FROM findings f WHERE f.suggestion_id=s.id AND f.maker='consequences') "  # what this made itself
                                 'AND s.created_at<:at AND (s.status IN (SELECT value FROM json_each(:open)) OR EXISTS('
                                 'SELECT 1 FROM todo_moves m WHERE m.suggestion_id=s.id AND m.at>:at AND m.to_status IN (SELECT value FROM json_each(:closed)))) '
                                 'GROUP BY s.id HAVING same OR s.due BETWEEN :low AND :high', {**given, 'open': json.dumps(todo_states.OPEN), 'closed': json.dumps(todo_states.CLOSED)}):
            if r['id'] not in (change.get('todo'), change.get('plan')) and any(self.areas.get(a) == change['area'] for a in json.loads(r['account_ids'] or '[]')):
                out.append({'what': 'todo', 'why': 'same_message' if r['same'] else 'around', 'sure': bool(r['same']) and 'title' not in change, 'ref': f"todo:{r['id']}", 'at': r['due'] or ''})
        return out
