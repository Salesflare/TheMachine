"""Owner-approved changes to Google calendars: add, change or delete one event.

Which calendars: the owner's own (a Google Calendar connection without calendar_id, or "primary"), and a calendar
someone shared with them that they marked writable in the config ("writable": true; the share itself must allow
"Make changes to events"). A next action may also name a calendar on the owner's own Google sign-in that isn't connected
here (machine/sources/other_calendars.py finds it): `at` makes an account of it. A calendar from a Fleet grant, an Outlook calendar and every other shared calendar stay
read-only here.

How: every write is one the owner saw and tapped. A card offers it as a next action {kind: calendar} and its Add,
Save or Delete runs only after their confirm; the Calendar tab's own form writes when they tap Add or Save. People are
invited on the owner's own calendar only, to an event the owner organizes: the form or the card lists every guest above a
button that says how many ("Add and invite Kim" for one, "Add and invite 2"), and Google sends the invitations (sendUpdates all) only for that approval.
A card's guests are people calendar_guests.py is certain of. Every other write tells nobody (sendUpdates none).
Nothing here asks for a new permission: a sign-in without calendar write access gets a plain refusal."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import subprocess
import tempfile
import threading
import time

import i18n
from machine import locale_prefs
from machine import kept_answer
from machine.owner_error import OwnerError
from machine.sources import mail_grants
from timeutil import local_tz

WRITE_SCOPES = {'https://www.googleapis.com/auth/calendar', 'https://www.googleapis.com/auth/calendar.events'}
SCOPE = 'https://www.googleapis.com/auth/calendar.events'
READ_SCOPE = 'https://www.googleapis.com/auth/calendar.readonly'
OPS = ('create', 'update', 'delete')
TEXT = {'title': 200, 'location': 300, 'notes': 2000}
KEYS = {'kind', 'op', 'calendar', 'event', 'title', 'start', 'end', 'all_day', 'busy', 'location', 'notes', 'label'}
CHANGED = 'That event changed since you were shown this. Nothing was changed; ask for it again.'
MAX_DAYS = 60  # one event, not a season
MAX_GUESTS = 50
USUAL = dt.timedelta(hours=1)  # an event nobody gave an end
EDITS = {'calendar', 'title', 'start', 'end', 'all_day', 'location', 'notes', 'guests'}  # what the owner can change in one on a to-do
MAX_STEPS = 12  # calendar changes of one to-do, approved together
MAX_LINES = 8  # steps of a to-do with a line for each thing a change touches, one per line (machine/store/matters.py)
SHOWN = re.compile(r'(?P<day>[A-Z][a-z]{2}) (?P<at>\d{4}-\d\d-\d\d \d\d:\d\d)(?: (?P<offset>[+-]\d\d:\d\d))?')
EMAIL = re.compile(r'[^@\s<>(),;:"\[\]]{1,64}@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+')


def own(account):
    return str(account.get('calendar_id') or 'primary') == 'primary'


def writable(account):
    """A Google calendar the owner may change from The Machine: their own, or a shared one marked writable."""
    if not isinstance(account, dict) or account.get('service') != 'calendar' or account.get('transport') not in ('gog', 'broker'):
        return False
    if account.get('shared'):  # a connector from a Fleet grant: someone else's sign-in
        return False
    return own(account) or account.get('writable') is True


def name(account):
    """How the owner knows this calendar: its display name ("Robin’s calendar"), else the address."""
    return str(account.get('display_name') or account.get('email') or account.get('id'))[:80]


def calendars(config, allowed=None):
    """The calendars the owner can add to, for the Calendar form's picker and the preparation prompt. allowed(account)
    says whether its sign-in may write (see may_write), so a read-only sign-in never offers a change it can't make."""
    return [{'id': a['id'], 'name': name(a), 'own': own(a), 'invite': own(a)} for a in config.get('accounts', [])
            if writable(a) and (allowed is None or allowed(a))]


GRANTS = {}
TOLD = 24 * 3600  # seconds a yes still does for what a run is told
_CHECKING = {}  # sign-ins whose check runs now: set once its answer is in
_LOCK = threading.Lock()


def _later(work):
    threading.Thread(target=work, name='calendar-grant-check', daemon=True).start()


def may_write(config, credential, account, scopes, ttl=600, clock=time.monotonic, wait=True, told=False):
    """Whether this account's sign-in has calendar write access, asked at most every ttl seconds (a failed check:
    no, for a minute). The write itself checks again.
    wait=False (the Calendar page): never asks inside the request. It answers from the last check (no before the
    first) and starts one in the background when that is missing or old, one per sign-in at a time, so a page that
    asks for several weeks at once never runs gog auth list or the Graph check once per ask (2026-11-10 speed audit:
    43 asks in 3 s, each waiting 5 to 8 s).
    told: for what a run is told as it starts: a yes of the last day (TOLD) is given at once and asked again beside
    it, as github_route.access does. An old no is asked first: it may be one failed check, or access given since.
    A check that runs already answers this ask too: a to-do opened just before its press."""
    sign = mail_grants.mark(config, 'microsoft' if 'outlook' in str(account.get('service')) else 'google', account.get('signin') or account.get('email')) \
        if account.get('transport') == 'broker' else ''  # signed in again: asked again, its permissions may be others
    key = (account.get('id'), account.get('email'), account.get('client'), account.get('transport'), sign)
    hit, now = GRANTS.get(key), clock()
    if hit and now - hit[0] < hit[2]:
        return hit[1]

    def check():
        try:
            ok, life = bool(set(scopes(config, credential, account)) & WRITE_SCOPES), ttl
        except Exception:  # noqa: BLE001 - any failure to check means no change offered
            ok, life = False, 60
        GRANTS[key] = (clock(), ok, life)
        return ok

    def run():
        try:
            return check()
        finally:
            with _LOCK:
                _CHECKING.pop(key).set()

    waits = wait and not (told and hit and hit[1] and now - hit[0] < TOLD)
    with _LOCK:
        under_way = _CHECKING.get(key)
        if not under_way:
            _CHECKING[key] = threading.Event()
    if waits and under_way:
        return bool(GRANTS.get(key, (0, False))[1]) if under_way.wait(kept_answer.JOINED) else check()
    if waits:
        return run()
    if not under_way:
        _later(run)
    return bool(hit and hit[1])


def checking():
    """Whether a background check of calendar write access still runs: the Calendar asks again once it is done."""
    return bool(_CHECKING)


def event_number(value):
    """An event's id as a model gives it: 4, or "4" (Luna often writes it as text)."""
    return int(value) if isinstance(value, str) and re.fullmatch(r'[0-9]{1,18}', value.strip()) else value


def by_name(config, words):
    """The id of the connected calendar these words name: its id, or its address or exact name when that is one calendar only.
    A run is told both ("cal-1 (robin@…)") and a small model often gives the second. Anything else comes back as it was."""
    there = [a for a in (config or {}).get('accounts') or () if isinstance(a, dict) and a.get('service') == 'calendar']
    if not isinstance(words, str) or any(a.get('id') == words for a in there):
        return words
    wanted = words.strip().casefold()
    hits = [a['id'] for a in there if wanted and wanted in (str((a.get('email') if own(a) else a.get('calendar_id')) or '').casefold(), name(a).casefold())]
    return hits[0] if len(hits) == 1 else words


def account_for(config, account_id):
    account = next((a for a in config.get('accounts', []) if a.get('id') == account_id), None)
    if not writable(account):
        raise OwnerError('That calendar can’t be changed from The Machine. Pick one of your own, or a shared one marked writable.')
    return account


def connected(config, calendar_id):
    """Whether this Google calendar is a connection here, whatever that one may do."""
    wanted = str(calendar_id).lower()
    return any(isinstance(a, dict) and a.get('service') == 'calendar' and wanted == str((a.get('email') if own(a) else a['calendar_id']) or '').lower()
               for a in config.get('accounts', []))


def at(config, where):
    """The account a change goes through: a connected calendar's own, or for one that isn't (google_calendar) the owner's sign-in it is on."""
    account = account_for(config, where['account_id'])
    if not where.get('google_calendar'):
        return account
    if not own(account) or account.get('enabled') is False or account.get('actions') is False or connected(config, where['google_calendar']):
        raise OwnerError('That calendar can’t be changed this way anymore. Ask for it again.')
    return {**account, 'calendar_id': where['google_calendar'], 'display_name': where['calendar_name'], 'writable': True}


def _day(value):
    try:
        return dt.date.fromisoformat(str(value))
    except ValueError:
        raise OwnerError('An all-day event takes dates like 2026-10-27') from None


def _moment(value):
    """A moment with its offset, as ISO or as an AI reads an event's times ("Thu 2026-12-10 14:00 +01:00",
    calendar.shown_times). Without one it is never guessed: the refusal gives the same time in the owner's own zone."""
    text = str(value).strip()
    if shown := SHOWN.fullmatch(text):
        text = shown['at'] + (shown['offset'] or '')
    try:
        stamp = dt.datetime.fromisoformat(text.replace('Z', '+00:00'))
    except ValueError:
        raise OwnerError('Give start and end as a date and time with its offset, like 2026-10-27T16:00:00+01:00') from None
    if shown and f'{stamp:%a}' != shown['day']:
        raise ValueError(f'start or end says {shown["day"]}, but {stamp.date()} is a {stamp:%A}')
    if stamp.tzinfo is None:
        raise OwnerError(f'Give start and end with a time zone offset, like {stamp.replace(tzinfo=local_tz()).isoformat()}')
    return stamp


def when(start, end, all_day):
    """"Mon, Oct 27, 2026, 16:00 to 16:30", "Mon, Oct 27, 2026, all day", on the owner's own clock whatever zone it
    was written in (9:00 in New York is another moment than 9:00 here), in their date and time format (locale_prefs: "Mon 27 Oct 2026, 4:00 PM to 4:30 PM")."""
    day = lambda d: locale_prefs.day_text(d, year=True)
    if all_day:
        a, b = _day(start), _day(end)
        return day(a) + ', ' + (i18n.t('All day') if locale_prefs.language() != 'en' else 'all day') if a == b else locale_prefs.between_text(day(a), day(b))
    a, b = (_moment(x).astimezone(local_tz()) for x in (start, end))
    if a.date() == b.date():
        return day(a) + ', ' + locale_prefs.between_text(locale_prefs.clock_text(a), locale_prefs.clock_text(b))
    return locale_prefs.between_text(day(a) + ', ' + locale_prefs.clock_text(a), locale_prefs.day_text(b) + ', ' + locale_prefs.clock_text(b))


def moments(action):
    """(start, end, all day) of a change, or of the event it leaves where it is, in the owner's own time; None for one prepared before
    that was kept."""
    at = action if action.get('start') else action.get('was') or {}
    if not at.get('start') or not at.get('end'):
        return None
    read = _day if at.get('all_day') else lambda x: _moment(x).astimezone(local_tz())
    return read(at['start']), read(at['end']), bool(at.get('all_day'))


def away(action):
    """Whether an event has a place and a zone of its own, whose time the owner may expect to hear: at 9:00 in New York."""
    if (action.get('was') or {}).get('away'):
        return True
    timed = action.get('location') and action.get('start') and not action.get('all_day')
    return bool(timed) and any(x.utcoffset() != x.astimezone(local_tz()).utcoffset() for x in (_moment(action['start']), _moment(action['end'])))


def _times(start, end, all_day):
    if all_day:
        a, b = _day(start), _day(end if end not in (None, '') else start)  # end: the last day, inclusive
        if not 0 <= (b - a).days < MAX_DAYS:
            raise OwnerError('An all-day event ends on or after its first day, within 60 days')
        return a.isoformat(), b.isoformat()
    a, b = _moment(start), _moment(end)
    if not dt.timedelta(0) < b - a <= dt.timedelta(days=MAX_DAYS):
        raise OwnerError('An event ends after it starts, within 60 days')
    return a.isoformat(), b.isoformat()


def _text(value, field):
    if value is None:
        return ''
    if not isinstance(value, str) or '\x00' in value or len(value) > TEXT[field]:
        raise OwnerError(f'{field} is text of at most {TEXT[field]} characters')
    return value.strip() if field == 'notes' else ' '.join(value.split())


def guest_list(value, account):
    """The addresses to invite: valid, each once, never the calendar's own address."""
    if not isinstance(value, list) or len(value) > MAX_GUESTS:
        raise ValueError(f'guests is a list of at most {MAX_GUESTS} email addresses')
    found, mine = [], {str(account.get('email') or '').lower(), str(account.get('calendar_id') or '').lower()}
    for item in value:
        address = str(item).strip().lower() if isinstance(item, str) else ''
        if len(address) > 254 or not EMAIL.fullmatch(address):
            raise OwnerError(f'{str(item)[:80]} is not an email address')
        if address not in mine and address not in found:
            found.append(address)
    return found


def validate(value, config, events=None, invite=False):
    """A calendar change as the owner will see it. `events` maps an event's id (from the events table) to what is
    known about it: account_id, source_id, title, start, end, all_day, guests. Returns the action without a revision.
    invite: the Calendar form, whose owner typed the guests. A card's guests have to be in events[('guests',)]: {address: name}
    of who is certain (calendar_guests.certain)."""
    value = dict(value)
    if 'calendar' in value and not (events or {}).get(('calendar', value['calendar']) if isinstance(value['calendar'], str) else None):
        value['calendar'] = by_name(config, value['calendar'])
    guests, gone = value.pop('guests', None), None if invite else value.pop('remove_guests', None)
    names = (events or {}).get(('guests',)) or {}
    if set(value) - KEYS:
        raise ValueError('A calendar change has op, calendar, event, title, start, end, all_day, busy, location and notes; '
                         'guests (addresses to invite) and remove_guests are for the owner’s own calendar')
    op = value.get('op', 'create')
    if op not in OPS:
        raise ValueError('op is create, update or delete')
    result = {'kind': 'calendar', 'op': op}
    where = (events or {}).get(('calendar', value['calendar'])) if isinstance(value.get('calendar'), str) else None  # one that isn't connected
    if op == 'create':
        account = at(config, where) if where else account_for(config, value.get('calendar'))
        before = {}
    else:
        number = event_number(value.get('event'))
        event = events.get(('event', value['calendar'], str(value.get('event')))) if where else (events or {}).get(number) if isinstance(number, int) and not isinstance(number, bool) else None
        if not event:
            raise ValueError('event is the id of a meeting on a calendar you can change (from events or the Calendar)')
        if not where and value.get('calendar') not in (None, event['account_id']):
            raise OwnerError('That event is on another calendar')
        account = at(config, event)
        if guests or gone:
            if op != 'update':
                raise OwnerError('A delete only names the event')
            if own(account) and not invite and not event.get('organized'):
                raise OwnerError('Only an event you organize can get other guests from here. Ask its organizer.')
            if event.get('guests') and set(value) - {'kind', 'op', 'event', 'calendar', 'label'}:
                raise ValueError('That event has guests already: here only who is invited can change. The rest is changed in the calendar itself')
        if event.get('guests') and (invite or not (guests or gone)):
            raise OwnerError('That event has guests. Change it in the calendar itself, so they hear about it.')
        before = {'title': event['title'], 'when': when(event['start'], event['end'], event['all_day']),
                  'start': str(event['start']), 'end': str(event['end']), 'all_day': bool(event['all_day']), **({'away': True} if event.get('away') else {})}
        result.update(event_id=event['source_id'], event=value['event'] if where else number, was=before, **({'seen': event['seen']} if where else {}))
    result.update(account_id=account['id'], calendar_name=name(account), **({'google_calendar': where['google_calendar'], 'google_account': account['email']} if where else {}))
    if guests or gone:
        if op == 'delete':
            raise OwnerError('A delete only names the event')
        if not own(account):
            raise OwnerError('Invites go out from your own calendar only. Add guests there.')
        guests = guest_list(guests or [], account)
    if (guests or gone) and not invite:
        there = {p['email']: p['name'] for p in event.get('people') or ()} if op == 'update' else {}
        guests, gone = [g for g in guests or () if g not in there], guest_list(gone or [], account)
        if not guests and not gone:
            raise ValueError('Those people are invited already')
        if missing := [g for g in gone if g not in there]:
            raise ValueError(f'{missing[0]} is not a guest of that event')
        if missing := [g for g in guests if g not in names]:
            raise ValueError(f'{missing[0]} was not checked. Offer the event without guests')
        if len(there) + len(guests) > MAX_GUESTS:
            raise OwnerError(f'An event from here has at most {MAX_GUESTS} guests')
        result['guest_names'] = {g: n for g in (*guests, *there) if (n := names.get(g) or there.get(g))}
        if op == 'update':
            before['guests'] = sorted(there)
    if op == 'delete':
        if set(value) - {'kind', 'op', 'event', 'calendar', 'label'}:
            raise OwnerError('A delete only names the event')
        result['title'] = before['title']
        result['when'] = before['when']
        return result
    all_day = value.get('all_day', event['all_day'] if op == 'update' else False)
    if not isinstance(all_day, bool):
        raise ValueError('all_day is true or false')
    busy = value.get('busy')  # an all-day event that takes the owner's days (machine/meetings/calendar_busy.py); a timed one does anyway
    if busy not in (None, True, False) or isinstance(busy, int) and not isinstance(busy, bool) or busy is False and not all_day:
        raise ValueError('busy is true or false with all_day')
    changes = {}
    for field in ('title', 'location', 'notes'):
        if op == 'create' or field in value:
            changes[field] = _text(value.get(field), field)
    if op == 'create' and not changes['title']:
        raise OwnerError('A new event needs a title')
    if op == 'update' and 'title' in changes and not changes['title']:
        raise OwnerError('An event keeps a title')
    if op == 'create' or any(k in value for k in ('start', 'end', 'all_day')):
        start = value.get('start', None if op == 'create' else event['start'])
        end = value.get('end', None if op == 'create' or 'start' in value else event['end'])
        if start in (None, '') or (end in (None, '') and not all_day):
            raise OwnerError('Give the event a start and an end')
        if op == 'update' and all_day != event['all_day'] and ('start' not in value or ('end' not in value and not all_day)):
            raise OwnerError('Switching between all day and a time needs a new start and end')
        changes['start'], changes['end'] = _times(start, end, all_day)
        changes['all_day'] = all_day
    if busy is not None and all_day:
        changes['busy'] = busy
    elif op == 'update' and all_day != event['all_day']:  # as a new one of its kind: a time is Busy, all day is Free
        changes['busy'] = not all_day
    if guests:
        changes['guests'] = guests
    if gone:
        changes['removed'] = gone
    if op == 'update' and not changes:
        raise ValueError('Say what changes: title, start, end, all_day, busy, location or notes')
    result.update(changes)
    if op == 'update':
        result['changed'] = sorted(changes)
    result['title'] = changes.get('title') or before.get('title', '')
    if 'start' in changes:
        result['when'] = when(changes['start'], changes['end'], changes['all_day'])
    else:
        result['when'] = before['when']
    if all_day and busy is not None and (op == 'update' or busy):
        result['when'] += ', busy' if busy else ', free'
    return result


def _typed(value):
    """A date and time as picked in the form ("2026-12-31T13:00"), on the owner's own clock; one with its offset stays as it is."""
    try:
        stamp = dt.datetime.fromisoformat(str(value or ''))
    except ValueError:
        raise OwnerError(i18n.t('Pick a date and times.')) from None
    return stamp if stamp.tzinfo else stamp.replace(tzinfo=local_tz())


def revise(action, edit, config, asked=None):
    """A prepared change as the owner edited it on its to-do, checked again as a new one: the change they saw (action) with only what they
    changed (edit) in it. Nothing is read: an event it changes stays the one they were shown (was), which the write checks. Guests only
    leave, unless asked says who the owner picked or typed in the form, and whether they organize that event (calendar_guests.picked)."""
    if action['op'] == 'delete' or not isinstance(edit, dict) or set(edit) - EDITS:
        raise OwnerError(i18n.t('That can’t be changed here.'))
    new, was, there = action['op'] == 'create', action.get('was') or {}, action.get('google_calendar')
    if not new and (not was.get('start') or 'calendar' in edit):
        raise OwnerError(i18n.t('That can’t be changed here.'))
    kept = {'title', 'location', 'notes', 'start', 'end', 'all_day', 'guests'} if new else set(action['changed'])
    kept |= {'end', 'all_day'} if 'start' in kept else set()
    value = {'kind': 'calendar', 'op': action['op'], **{k: action[k] for k in kept if k in action and k not in ('removed', 'busy')}, **edit}
    if {'start', 'end', 'all_day'} & set(edit):
        base = action if action.get('start') else was
        start, end, value['all_day'] = value.get('start', base['start']), value.get('end'), value.get('all_day', base['all_day'])
        if value['all_day']:
            value.update(start=str(start or '')[:10], end=str(end or start or '')[:10])
        else:
            start = _typed(start)
            value.update(start=start.isoformat(), end=(_typed(end) if end else start + USUAL).isoformat())
    all_day = value.get('all_day', was.get('all_day'))
    if all_day and (action.get('busy') or 'busy' in action and was.get('all_day')):
        value['busy'] = action['busy']
    names = action.get('guest_names') or {}
    known = {**(asked or {}).get('names', {}), **{g: names.get(g, '') for g in action.get('guests') or ()}}
    if not isinstance(value.get('guests', []), list) or {str(g).strip().lower() for g in value.get('guests') or ()} - set(known):
        raise OwnerError(i18n.t('Ask for changes to invite someone else.'))
    events = {('guests',): known}
    if new:
        value['calendar'] = edit.get('calendar') or there or action['account_id']
        if there and value['calendar'] == there:
            events['calendar', there] = {k: action[k] for k in ('account_id', 'google_calendar', 'calendar_name')}
    else:
        value.update(event=action['event'], **({'remove_guests': action['removed']} if action.get('removed') else {}))
        event = {**was, 'account_id': action['account_id'], 'source_id': action['event_id'], 'organized': not asked or asked['organized'],
                 'people': [{'email': g, 'name': names.get(g, '')} for g in was.get('guests') or ()]}
        events[action['event']] = event
        if there:
            value['calendar'] = there
            where = {k: action[k] for k in ('account_id', 'google_calendar', 'calendar_name')}
            events.update({('calendar', there): where, ('event', there, str(action['event'])): {**event, **where, 'seen': action['seen']}})
    if not value.get('guests'):
        value.pop('guests', None)
    result = validate(value, config, events)
    if len(result.get('guests') or ()) != len({g.strip().lower() for g in value.get('guests') or ()}):  # one is that calendar's own address
        raise OwnerError(i18n.t('Invites go out from your own calendar only. Add guests there.'))
    return result


def guest(action, address):
    """A guest as the owner is shown them: "Sam Lee <sam@example.org>"."""
    name = (action.get('guest_names') or {}).get(address)
    return f'{name} <{address}>' if name else address


def label(action):
    if action.get('removed') and not action.get('guests'):
        return 'Save guest list'
    if action.get('guests'):
        first = ((action.get('guest_names') or {}).get(action['guests'][0]) or '').split()[:1] if len(action['guests']) == 1 else []
        who = (first[0] if len(first[0]) <= 16 else first[0][:15] + '…') if first else str(len(action['guests']))  # as the page's inviteWho
        return {'create': 'Add and invite ', 'update': 'Save and invite '}[action['op']] + who
    return {'create': 'Add to calendar', 'update': 'Save event', 'delete': 'Delete event'}[action['op']]


def room(steps):
    """A to-do has at most three next steps. Several calendar changes come on top of those: one press approves them all. A step
    for a line of its own (part) is approved on that line, so those are counted apart."""
    lines = [step['part'] for step in steps if step.get('part')]
    if len(set(map(str, lines))) != len(lines) or len(lines) > MAX_LINES:
        raise OwnerError(f'At most one step for each line of the to-do, and {MAX_LINES} in all')
    steps = [step for step in steps if not step.get('part')]
    events = sum(step.get('kind') == 'calendar' for step in steps)
    if events > MAX_STEPS:
        raise OwnerError(f'At most {MAX_STEPS} calendar changes at once. Offer the first {MAX_STEPS} and say which are left')
    if len(steps) - events > 3 or len(steps) > 3 and events < 2:
        raise OwnerError('Offer one to three useful next actions, not a menu of everything')


def which(action):
    """The event a step is about: two steps of one to-do never add or change the same one."""
    return action['account_id'], action.get('google_calendar') or '', action.get('event_id') or (action['title'].lower(), action['start'])


def done_all(actions):
    """As done, for several calendar changes of one to-do ("Added to Robin's calendar: 9 events"); '' for anything else."""
    if len(actions) < 2 or any(a.get('kind') != 'calendar' for a in actions):
        return ''
    first, alike = actions[0], len({(a['op'], a['calendar_name']) for a in actions}) == 1
    people = len({g for a in actions for g in a.get('guests') or ()})
    text = {'create': 'Added to ', 'update': 'Changed on ', 'delete': 'Deleted from '}[first['op']] + first['calendar_name'] if alike else 'Changed in the calendar'
    return f'{text}: {len(actions)} events' + (f", invited {people} {'person' if people == 1 else 'people'}" if people else '')


def done(action):
    """What happened, once it went through: "Added to Robin’s calendar: Swimming"."""
    text = {'create': 'Added to ', 'update': 'Changed on ', 'delete': 'Deleted from '}[action['op']] + action['calendar_name'] + ': ' + action['title']
    n = len(action.get('guests') or ())
    gone = len(action.get('removed') or ())
    return text + (f", invited {n} {'person' if n == 1 else 'people'}" if n else '') + (f", took {gone} {'guest' if gone == 1 else 'guests'} off" if gone else '')


def preview(action):
    head = {'create': 'Add to ', 'update': 'Change on ', 'delete': 'Delete from '}[action['op']] + action['calendar_name']
    lines = [head, action['title'], action['when'], *(['Google account: ' + action['google_account']] if action.get('google_calendar') else [])]
    if action['op'] == 'update' and action.get('was') and (action['was']['title'], action['was']['when']) != (action['title'], action['when']):
        lines.append('Was: ' + action['was']['title'] + ', ' + action['was']['when'])
    if action.get('location'):
        lines.append('Where: ' + action['location'])
    if action.get('notes'):
        lines.append('Notes: ' + action['notes'])
    if action.get('guests'):
        lines.append('Invites: ' + ', '.join(guest(action, g) for g in action['guests']))
        lines.append('Each of them gets an invitation by email.')
    if action.get('removed'):
        lines.append('No longer invited: ' + ', '.join(guest(action, g) for g in action['removed']))
        lines.append('Each of them gets a cancellation by email.')
    if stay := [g for g in (action.get('was') or {}).get('guests') or () if g not in (action.get('removed') or ())]:
        lines.append('Invited already: ' + ', '.join(guest(action, g) for g in stay))
    if action.get('later'):  # what the chat said since (machine/app/plan_later.py)
        lines.append(action['later']['line'])
    return '\n'.join(lines)


def event_id(key):
    """A Google event id from the approval itself (base32hex), so a retried insert is the same event, never a second."""
    return 'tm' + hashlib.sha256(str(key).encode()).hexdigest()[:40]


def people_on(event):
    """The addresses of the guests on an event as Google has it: no rooms, and not the owner."""
    return sorted(str(a.get('email') or '').lower() for a in event.get('attendees') or [] if not a.get('self') and not a.get('resource'))


def guests_after(action):
    """Who is invited once this change went through."""
    return sorted({*(action['was'].get('guests') or ()), *(action.get('guests') or ())} - set(action.get('removed') or ()))


def body(action, key=None, event=None):
    """The Google event fields this change sets: on an update only those it changes. Attendees only when the owner
    approved inviting people; event: the one on Google now, whose other guests keep their answers."""
    changed = set(action.get('changed') or ()) if action['op'] == 'update' else {'title', 'location', 'notes', 'start', 'guests'}
    out = {}
    if 'title' in changed:
        out['summary'] = action['title']
    for field, google in (('location', 'location'), ('notes', 'description')):
        if field in changed and (action.get(field) or action['op'] == 'update'):
            out[google] = action.get(field, '')
    if 'start' in changed:
        kind = 'date' if action['all_day'] else 'dateTime'
        end = (dt.date.fromisoformat(action['end']) + dt.timedelta(days=1)).isoformat() if action['all_day'] else action['end']
        out['start'], out['end'] = {kind: action['start']}, {kind: end}
        if action['op'] == 'update':  # the other kind of time goes, or Google keeps both
            other = 'dateTime' if action['all_day'] else 'date'
            out['start'][other] = out['end'][other] = None
    if 'guests' in changed and action.get('guests'):
        out['attendees'] = [{'email': g} for g in action['guests']]
    if event is not None and changed & {'guests', 'removed'}:
        gone = set(action.get('removed') or ())
        out['attendees'] = [a for a in event.get('attendees') or [] if str(a.get('email') or '').lower() not in gone] + out.get('attendees', [])
    if action['op'] == 'create':
        out['id'] = event_id(key)
    # An all-day event is Free unless it takes the owner's days, as Google's own form adds one: the API alone would say Busy
    if action['all_day'] if action['op'] == 'create' else 'busy' in changed:
        out['transparency'] = 'opaque' if action.get('busy') else 'transparent'
    return out


def still(account, event, was, end_too=False):
    """Whether an event on Google is the one the owner was shown: the same title and start (and end). One prepared before its start was kept
    has its time as text."""
    from machine.sources import calendar  # noqa: PLC0415 - it imports this module's callers
    now = calendar.calendar_event(account, event, str(local_tz()))
    start, end, all_day = calendar.calendar_edit_times(now['metadata'])
    if now['title'] != was.get('title'):
        return False
    if not was.get('start'):
        return when(start, end, all_day) == was.get('when')
    if all_day or was.get('all_day'):
        return start == was['start'] and all_day == was['all_day'] and (not end_too or end == was['end'])
    return _moment(start) == _moment(was['start']) and (not end_too or _moment(end) == _moment(was['end']))


def same_fields(expected, event):
    """Whether an event on Google has these fields of body(). Existence (or just the title) does not prove a lost PATCH landed; unrelated
    edits need not match. Google may return the same instant in another offset."""
    for field in ('summary', 'location', 'description'):
        if field in expected and (event.get(field) or '') != expected[field]:
            return False
    for field in ('start', 'end'):
        if field not in expected:
            continue
        wanted, actual = expected[field], event.get(field) or {}
        if 'date' in wanted and wanted['date'] is not None:
            if actual.get('date') != wanted['date'] or actual.get('dateTime'):
                return False
        else:
            try:
                if actual.get('date') or _moment(actual.get('dateTime')) != _moment(wanted['dateTime']):
                    return False
            except (ValueError, TypeError):
                return False
    return 'transparency' not in expected or (event.get('transparency') or 'opaque') == expected['transparency']


def as_approved(action, event, key=''):
    """Whether an event on Google has exactly the fields this approval writes."""
    return same_fields(body(action, key), event)


class ReadOnly(OwnerError):
    """The sign-in, or this calendar, may only be read: the same change is refused every time. Nothing was changed."""


class CalendarTransport:
    """Runs one approved calendar change: checks first (the calendar, the sign-in's permission, the event), then one
    write. An unknown outcome is checked by reading the event back, never by writing again."""

    def __init__(self, config, credential, read, run=subprocess.run):
        self.config, self.credential, self.read, self.run = config, credential, read, run

    def account(self, action):
        if action.get('kind') != 'calendar':
            raise OwnerError('Only an approved calendar change uses the calendar transport')
        return at(self.config, action)

    def calendar_id(self, account):
        return str(account.get('calendar_id') or 'primary')

    def get(self, account, method, params):
        return self.read(self.config, account, 'calendar', 'v3', 'calendar.' + method, {'calendarId': self.calendar_id(account), **params}, READ_SCOPE)

    def preflight(self, action):
        import next_actions  # noqa: PLC0415 - next_actions imports this module
        account = self.account(action)
        if action.get('guests') and not own(account):
            raise OwnerError('Invites go out from your own calendar only. Nothing was changed.')
        if not next_actions.granted_scopes(self.config, self.credential, account) & WRITE_SCOPES:
            raise ReadOnly('This Google sign-in can only read calendars. Nothing was changed.')
        try:
            entry = self.get(account, 'calendarList.get', {})
        except Exception:
            raise OwnerError('I couldn’t check that calendar. Nothing was changed.') from None
        if entry.get('accessRole') not in ('writer', 'owner'):
            raise ReadOnly(f'{name(account)} is shared with you to view only. Its owner can share it with “Make changes to events”. Nothing was changed.')
        if action['op'] == 'create' and action.get('guests'):
            self.twin(account, action)
        if action['op'] != 'create':
            event = self.event(account, action['event_id'])
            if not event or event.get('status') == 'cancelled':
                raise OwnerError('That event is no longer on the calendar. Nothing was changed.')
            if 'guests' in action['was']:   # a card's change of who is invited
                self.invitable(account, action, event)
            elif any(not a.get('self') for a in event.get('attendees') or []):
                raise OwnerError('That event has guests now. Change it in the calendar itself. Nothing was changed.')
            if action['op'] == 'delete' and not action.get('google_calendar') and not still(account, event, action['was']):
                raise OwnerError(CHANGED)
            if action.get('google_calendar'):  # nothing here follows that calendar: what the owner saw was read when this was offered
                from machine.sources import other_calendars  # noqa: PLC0415 - it imports this module
                now = other_calendars.as_shown(account, {'id': action['google_calendar']}, event)
                if action['seen'] != now['seen']:
                    raise OwnerError(CHANGED)

    @staticmethod
    def invitable(account, action, event):
        """Refuses an event that isn't the owner's, or not as they were shown it: another title or time, or other guests.
        One that has the approved guests already (an earlier try that broke off) is fine: send leaves it."""
        if not (event.get('organizer') or {}).get('self'):
            raise OwnerError('Only an event you organize can get other guests from here. Nothing was changed.')
        shown = still(account, event, action['was'], end_too=True) and people_on(event) == action['was']['guests']
        if event.get('attendeesOmitted') or not shown and not (people_on(event) == guests_after(action) and as_approved(action, event)):
            raise OwnerError(CHANGED)

    def twin(self, account, action):
        """The id of an event with this title, time and these guests that is there already, or None. One with only some of them is
        refused: a second event would invite those again."""
        day = lambda x, days=0: (dt.datetime.fromisoformat(x).astimezone(dt.UTC) + dt.timedelta(days=days)).isoformat()  # noqa: E731
        page = self.get(account, 'events.list', {'timeMin': day(action['start'], -1), 'timeMax': day(action['end'], 2), 'singleEvents': True, 'maxResults': 250})
        want = {k: v for k, v in body(action, '').items() if k in ('summary', 'start', 'end')}
        same = [(e['id'], set(action['guests']) & set(people_on(e))) for e in page.get('items') or [] if e.get('status') != 'cancelled' and same_fields(want, e)]
        whole = next((google_id for google_id, on in same if len(on) == len(action['guests'])), None)
        if not whole and any(on for _, on in same):
            raise OwnerError('That event is on your calendar already, with some of these guests. Nothing was sent; ask me to add the others to it.')
        return whole

    def event(self, account, google_id):
        try:
            return self.get(account, 'events.get', {'eventId': google_id})
        except Exception as error:  # noqa: BLE001 - a read; 404 and 410 mean it is gone
            if getattr(error, 'status', None) in (404, 410):
                return None
            raise

    def write(self, account, method, params, payload=None, notify=False, match=None):
        """(status, answer): status None when it went through, else Google's HTTP status (0 when unknown). notify: the
        owner invited people on this tap, so Google sends them the invitation; otherwise nobody hears of it.
        match: the etag of the event as it was read; Google then answers 412 when it changed since. gog can't send that header (0.43),
        so there the read right before is all there is."""
        params = {'calendarId': self.calendar_id(account), **params, 'sendUpdates': 'all' if notify else 'none'}
        if account.get('transport') == 'broker':
            from machine.sources import google_api  # noqa: PLC0415
            try:
                return None, google_api.call(self.config, self.credential, account, 'calendar.' + method, params, SCOPE, body=payload, write=True, match=match)
            except google_api.BrokerError as error:
                return error.status or 0, {}
        import next_actions  # noqa: PLC0415
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json') as file:
            file.write(json.dumps(payload or {}, ensure_ascii=False));file.flush()
            command = [self.config['gog'], 'api', 'call', 'calendar', 'v3', 'calendar.' + method, '--params', json.dumps(params),
                       *(['--body', '@' + file.name] if payload is not None else []), '--scope', SCOPE,
                       '--account', account['email'], '--client', account['client'], '--allow-write', '--force', '--no-input', '--json']
            env = next_actions.EmailTransport.env(self)
            try:
                result = self.run(command, env=env, capture_output=True, text=True, timeout=60)
            except subprocess.TimeoutExpired:
                return 0, {}
        if result.returncode:
            return next_actions.google_error_code(result.stdout) or 0, {}
        try:
            return None, json.loads(result.stdout or '{}')
        except ValueError:
            return None, {}

    def send(self, action, job):
        account = self.account(action)
        if action['op'] == 'create':
            payload = body(action, job['id'])
            if action.get('guests'):   # never a second invitation: this approval's event, or the same one from an earlier try
                try:
                    there = payload['id'] if self.event(account, payload['id']) else self.twin(account, action)
                except OwnerError as error:
                    return {'rejected': 409, 'reason': str(error)}
                except Exception as error:  # noqa: BLE001 - it couldn't look, so nothing goes out
                    return {'rejected': getattr(error, 'status', None) or 503}
                if there:
                    return self.reconcile(action, job) if there == payload['id'] else {'message_id': 'calendar:' + there}
            status, answer = self.write(account, 'events.insert', {}, payload, notify=bool(action.get('guests')))
            if status == 409:  # this approval's event is there already: the earlier try went through
                return self.reconcile(action, job)
            google_id = payload['id']
        elif action['op'] == 'update':
            event = None
            if 'guests' in action['was']:
                try:   # read again right before: the other guests as they are, and nothing when it is done already
                    event = self.event(account, action['event_id'])
                    if not event or event.get('status') == 'cancelled':
                        return {'rejected': 404}
                    self.invitable(account, action, event)
                except OwnerError as error:
                    return {'rejected': 409, 'reason': str(error)}
                except Exception as error:  # noqa: BLE001 - it couldn't look, so nothing goes out
                    return {'rejected': getattr(error, 'status', None) or 503}
                if people_on(event) == guests_after(action) and as_approved(action, event):
                    return {'message_id': 'calendar:' + action['event_id']}
            status, answer = self.write(account, 'events.patch', {'eventId': action['event_id']}, body(action, event=event), notify=bool(action.get('guests') or action.get('removed')),
                                        match=(event or {}).get('etag'))
            if status == 412:
                return {'rejected': 412, 'reason': CHANGED}
            google_id = action['event_id']
        else:
            status, answer = self.write(account, 'events.delete', {'eventId': action['event_id']})
            google_id = action['event_id']
            if status == 410:
                status = None  # gone already: what the owner asked for
        if status is None:
            return {'message_id': 'calendar:' + google_id}
        if 400 <= status < 500 and status not in (408, 429):
            return {'rejected': status}
        return {}

    def reconcile(self, action, job):
        account = self.account(action)
        google_id = event_id(job['id']) if action['op'] == 'create' else action['event_id']
        try:
            event = self.event(account, google_id)
        except Exception:  # noqa: BLE001 - can't read now: still unknown
            return {}
        if action['op'] == 'delete':
            return {'message_id': 'calendar:' + google_id} if not event or event.get('status') == 'cancelled' else {}
        if not event or event.get('status') == 'cancelled':
            return {}
        if not as_approved(action, event, job['id']):
            return {}
        if action.get('guests') and not {g.lower() for g in action['guests']} <= {str(a.get('email') or '').lower() for a in event.get('attendees') or []}:
            return {}
        if set(action.get('removed') or ()) & set(people_on(event)):
            return {}
        return {'message_id': 'calendar:' + google_id}
