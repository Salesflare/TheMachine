"""Owner-approved changes to Google calendars: add, change or delete one event.

Which calendars: the owner's own (a Google Calendar connection without calendar_id, or "primary"), and a calendar
someone shared with them that they marked writable in the config ("writable": true; the share itself must allow
"Make changes to events"). A next action may also name a calendar on the owner's own Google sign-in that isn't connected
here (machine/sources/other_calendars.py finds it): `at` makes an account of it. A calendar from a Fleet grant, an Outlook calendar and every other shared calendar stay
read-only here.

How: every write is one the owner saw and tapped. A card offers it as a next action {kind: calendar} and its Add,
Save or Delete runs only after their confirm; the Calendar tab's own form writes when they tap Add or Save. A card's
change never has guests. Only the Calendar form can invite people, on the owner's own calendar: the form lists who gets
an invite above a button that says how many ("Add and invite 2"), and Google sends the invitations (sendUpdates all)
only for that tap. Every other write tells nobody (sendUpdates none).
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

from machine import locale_prefs
from machine import kept_answer
from machine.owner_error import OwnerError
from timeutil import local_tz

WRITE_SCOPES = {'https://www.googleapis.com/auth/calendar', 'https://www.googleapis.com/auth/calendar.events'}
SCOPE = 'https://www.googleapis.com/auth/calendar.events'
READ_SCOPE = 'https://www.googleapis.com/auth/calendar.readonly'
OPS = ('create', 'update', 'delete')
TEXT = {'title': 200, 'location': 300, 'notes': 2000}
KEYS = {'kind', 'op', 'calendar', 'event', 'title', 'start', 'end', 'all_day', 'busy', 'location', 'notes', 'label'}
MAX_DAYS = 60  # one event, not a season
MAX_GUESTS = 50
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
    key = (account.get('id'), account.get('email'), account.get('client'), account.get('transport'))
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
    """"Mon, Oct 27, 2026, 16:00 to 16:30", "Mon, Oct 27, 2026, all day", in the event's own clock and the owner's
    date and time format (locale_prefs: "Mon 27 Oct 2026, 4:00 PM to 4:30 PM")."""
    day = lambda d: locale_prefs.day_text(d, year=True)
    if all_day:
        a, b = _day(start), _day(end)
        return day(a) + (', all day' if a == b else ' to ' + day(b))
    a, b = _moment(start), _moment(end)
    first = day(a) + ', ' + locale_prefs.clock_text(a)
    return first + ' to ' + (locale_prefs.clock_text(b) if a.date() == b.date() else locale_prefs.day_text(b) + ', ' + locale_prefs.clock_text(b))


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
    invite: the Calendar form, where the owner sees who gets an invite; a card's change never invites anyone."""
    value = dict(value)
    guests = value.pop('guests', None) if invite else None
    if set(value) - KEYS:
        raise ValueError('A calendar change has op, calendar, event, title, start, end, all_day, busy, location and notes; '
                         'no guests: it never invites anyone')
    op = value.get('op', 'create')
    if op not in OPS:
        raise ValueError('op is create, update or delete')
    result = {'kind': 'calendar', 'op': op}
    where = (events or {}).get(('calendar', value['calendar'])) if isinstance(value.get('calendar'), str) else None  # one that isn't connected
    if op == 'create':
        account = at(config, where) if where else account_for(config, value.get('calendar'))
        before = {}
    else:
        event = events.get(('event', value['calendar'], str(value.get('event')))) if where else (events or {}).get(value.get('event')) if isinstance(value.get('event'), int) and not isinstance(value.get('event'), bool) else None
        if not event:
            raise ValueError('event is the id of a meeting on a calendar you can change (from events or the Calendar)')
        if not where and value.get('calendar') not in (None, event['account_id']):
            raise OwnerError('That event is on another calendar')
        account = at(config, event)
        if event.get('guests'):
            raise OwnerError('That event has guests. Change it in the calendar itself, so they hear about it.')
        before = {'title': event['title'], 'when': when(event['start'], event['end'], event['all_day']),
                  'start': str(event['start']), 'end': str(event['end']), 'all_day': bool(event['all_day']), **({'away': True} if event.get('away') else {})}
        result.update(event_id=event['source_id'], event=value['event'], was=before, **({'seen': event['seen']} if where else {}))
    result.update(account_id=account['id'], calendar_name=name(account), **({'google_calendar': where['google_calendar'], 'google_account': account['email']} if where else {}))
    if guests:
        if op == 'delete':
            raise OwnerError('A delete only names the event')
        if not own(account):
            raise OwnerError('Invites go out from your own calendar only. Add guests there.')
        guests = guest_list(guests, account)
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


def label(action):
    if action.get('guests'):
        return {'create': 'Add and invite ', 'update': 'Save and invite '}[action['op']] + str(len(action['guests']))
    return {'create': 'Add to calendar', 'update': 'Save event', 'delete': 'Delete event'}[action['op']]


def done(action):
    """What happened, once it went through: "Added to Robin’s calendar: Swimming"."""
    text = {'create': 'Added to ', 'update': 'Changed on ', 'delete': 'Deleted from '}[action['op']] + action['calendar_name'] + ': ' + action['title']
    n = len(action.get('guests') or ())
    return text + (f", invited {n} {'person' if n == 1 else 'people'}" if n else '')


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
        lines.append('Invites: ' + ', '.join(action['guests']))
    return '\n'.join(lines)


def event_id(key):
    """A Google event id from the approval itself (base32hex), so a retried insert is the same event, never a second."""
    return 'tm' + hashlib.sha256(str(key).encode()).hexdigest()[:40]


def body(action, key=None):
    """The Google event fields this change sets: on an update only those it changes. Attendees only when the owner
    invited people from the Calendar form."""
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
    if action['op'] == 'create':
        out['id'] = event_id(key)
    # An all-day event is Free unless it takes the owner's days, as Google's own form adds one: the API alone would say Busy
    if action['all_day'] if action['op'] == 'create' else 'busy' in changed:
        out['transparency'] = 'opaque' if action.get('busy') else 'transparent'
    return out


def still(account, event, was):
    """Whether an event on Google is the one the owner was shown: the same title and start. One prepared before its start was kept
    has its time as text."""
    from machine.sources import calendar  # noqa: PLC0415 - it imports this module's callers
    now = calendar.calendar_event(account, event, str(local_tz()))
    start, end, all_day = calendar.calendar_edit_times(now['metadata'])
    if now['title'] != was.get('title'):
        return False
    if not was.get('start'):
        return when(start, end, all_day) == was.get('when')
    if all_day or was.get('all_day'):
        return start == was['start'] and all_day == was['all_day']
    return _moment(start) == _moment(was['start'])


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
            raise OwnerError('This Google sign-in can only read calendars. Nothing was changed.')
        try:
            entry = self.get(account, 'calendarList.get', {})
        except Exception:
            raise OwnerError('I couldn’t check that calendar. Nothing was changed.') from None
        if entry.get('accessRole') not in ('writer', 'owner'):
            raise OwnerError(f'{name(account)} is shared with you to view only. Its owner can share it with “Make changes to events”. Nothing was changed.')
        if action['op'] != 'create':
            event = self.event(account, action['event_id'])
            if not event or event.get('status') == 'cancelled':
                raise OwnerError('That event is no longer on the calendar. Nothing was changed.')
            if any(not a.get('self') for a in event.get('attendees') or []):
                raise OwnerError('That event has guests now. Change it in the calendar itself. Nothing was changed.')
            if action['op'] == 'delete' and not action.get('google_calendar') and not still(account, event, action['was']):
                raise OwnerError('That event changed since you were shown this. Nothing was changed; ask for it again.')
            if action.get('google_calendar'):  # nothing here follows that calendar: what the owner saw was read when this was offered
                from machine.sources import other_calendars  # noqa: PLC0415 - it imports this module
                now = other_calendars.as_shown(account, {'id': action['google_calendar']}, event)
                if action['seen'] != now['seen']:
                    raise OwnerError('That event changed since you were shown this. Nothing was changed; ask for it again.')

    def event(self, account, google_id):
        try:
            return self.get(account, 'events.get', {'eventId': google_id})
        except Exception as error:  # noqa: BLE001 - a read; 404 and 410 mean it is gone
            if getattr(error, 'status', None) in (404, 410):
                return None
            raise

    def write(self, account, method, params, payload=None, notify=False):
        """(status, answer): status None when it went through, else Google's HTTP status (0 when unknown). notify: the
        owner invited people on this tap, so Google sends them the invitation; otherwise nobody hears of it."""
        params = {'calendarId': self.calendar_id(account), **params, 'sendUpdates': 'all' if notify else 'none'}
        if account.get('transport') == 'broker':
            from machine.sources import google_api  # noqa: PLC0415
            try:
                return None, google_api.call(self.config, self.credential, account, 'calendar.' + method, params, SCOPE, body=payload, write=True)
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
            status, answer = self.write(account, 'events.insert', {}, payload, notify=bool(action.get('guests')))
            if status == 409:  # this approval's event is there already: the earlier try went through
                return self.reconcile(action, job)
            google_id = payload['id']
        elif action['op'] == 'update':
            status, answer = self.write(account, 'events.patch', {'eventId': action['event_id']}, body(action), notify=bool(action.get('guests')))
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
        # Existence (or just the title) does not prove a lost PATCH landed. Check exactly the fields this
        # approval wrote; unrelated edits need not match. Google may return the same instant in another offset.
        expected = body(action, job['id'])
        for field in ('summary', 'location', 'description'):
            if field in expected and (event.get(field) or '') != expected[field]:
                return {}
        for field in ('start', 'end'):
            if field not in expected:
                continue
            wanted, actual = expected[field], event.get(field) or {}
            if 'date' in wanted and wanted['date'] is not None:
                if actual.get('date') != wanted['date'] or actual.get('dateTime'):
                    return {}
            else:
                try:
                    if actual.get('date') or _moment(actual.get('dateTime')) != _moment(wanted['dateTime']):
                        return {}
                except (ValueError, TypeError):
                    return {}
        if 'transparency' in expected and (event.get('transparency') or 'opaque') != expected['transparency']:
            return {}
        if action.get('guests') and not {g.lower() for g in action['guests']} <= {str(a.get('email') or '').lower() for a in event.get('attendees') or []}:
            return {}
        return {'message_id': 'calendar:' + google_id}
