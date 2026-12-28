"""The calendars on the owner's own Google sign-ins that are not connected here: which there are, and what a change to one of their events
needs to know (machine/sending/calendar_writes.py). Read live, nothing is stored. A calendar that is connected is changed as that connection
allows, never around it by its Google id."""
import hashlib
import json

from machine import abilities, todo_areas
from machine.owner_error import OwnerError
from machine.sending import calendar_writes, doc_writes
from machine.sources.calendar import calendar_edit_times, calendar_event, calendar_guests
from machine.sources.reading import SourceError, gog_read

PAGES = 5  # of 250 calendars
WRITES = ('writer', 'owner')


def signins(config, area=None):
    """The owner's own Google Calendar sign-ins in this area: the calendar list is theirs."""
    return [a for a in (config or {}).get('accounts') or () if isinstance(a, dict) and calendar_writes.writable(a) and calendar_writes.own(a)
            and a.get('enabled') is not False and abilities.actions_on(a) and area is not False and (area is None or doc_writes.fits(todo_areas.area_of_account(a), area))]


def listed(config, account, read=gog_read):
    """[{id, name, role}] of every calendar in this sign-in's list, their own first one left out."""
    out, token = [], None
    for _ in range(PAGES):
        page = read(config, account, 'calendar', 'v3', 'calendar.calendarList.list', {'maxResults': 250, **({'pageToken': token} if token else {})}, calendar_writes.READ_SCOPE)
        out += [{'id': str(c['id']), 'name': str(c.get('summaryOverride') or c.get('summary') or c['id'])[:200], 'role': str(c.get('accessRole') or '')}
                for c in page.get('items') or [] if isinstance(c, dict) and c.get('id') and not c.get('primary') and not c.get('deleted')]
        token = page.get('nextPageToken')
        if not token:
            break
    return out


def others(config, area=None, read=gog_read):
    """[(sign-in, calendar)] of those not connected here, each once: with a sign-in that may change it, if there is one. A sign-in that
    gives no answer is left out, unless none does."""
    out, wrong, there = {}, [], signins(config, area)
    for account in there:
        try:
            mine = listed(config, account, read)
        except (SourceError, KeyError, OSError) as error:
            wrong.append(error)
            continue
        for one in mine:
            key = one['id'].lower()
            if not calendar_writes.connected(config, one['id']) and (key not in out or one['role'] in WRITES and out[key][1]['role'] not in WRITES):
                out[key] = (account, one)
    if wrong and len(wrong) == len(there):
        raise wrong[0]
    return list(out.values())


def pick(there, wanted):
    """The one calendar these words name: its id, or its exact name."""
    text = ' '.join(str(wanted or '').split()).casefold()
    return next(([pair] for pair in there if pair[1]['id'].casefold() == text), None) or [pair for pair in there if ' '.join(pair[1]['name'].split()).casefold() == text]


def for_writes(config, value, area=None, owner=(), read=gog_read):
    """What calendar_writes.validate needs of the calendars and events a next action names that are not connected: {('calendar', named): …,
    ('event', named, id): …}. Nothing is asked of Google when every one is."""
    ids = {a.get('id') for a in (config or {}).get('accounts') or () if isinstance(a, dict)}
    asked = [a for a in (value if isinstance(value, list) else [value]) if isinstance(a, dict) and a.get('kind') == 'calendar'
             and isinstance(a.get('calendar'), str) and calendar_writes.by_name(config, a['calendar']) not in ids and a['calendar'].strip() not in ('', 'primary')]
    if not asked:
        return {}
    found = {}
    try:
        there = others(config, area, read)
        for one in asked:
            hits = pick(there, one['calendar'])
            if len(hits) != 1:
                named = ', '.join(f'{c["name"]} ({c["id"]})' for _, c in there if c['role'] in WRITES)
                also = f' There is: {named}.' if named else ''
                if not hits:
                    raise OwnerError(f'There is no calendar “{one["calendar"][:80]}” that isn’t connected here.{also}')
                raise OwnerError(f'There is more than one calendar “{one["calendar"][:80]}” that isn’t connected here.{also}')
            account, calendar = hits[0]
            if calendar['role'] not in WRITES:
                raise OwnerError(f'“{calendar["name"]}” is shared with the owner to view only.')
            where = {'account_id': account['id'], 'google_calendar': calendar['id'], 'calendar_name': calendar['name']}
            found[('calendar', one['calendar'])] = where
            if one.get('event') is not None:
                found[('event', one['calendar'], str(one['event']))] = {**where, **event(config, account, calendar, str(one['event']), owner, read)}
    except (SourceError, KeyError, OSError):
        raise OwnerError('I couldn’t read that calendar just now. Try again in a minute.') from None
    return found


def event(config, account, calendar, google_id, owner=(), read=gog_read):
    """An event as it is now, in the words the owner is shown."""
    try:
        raw = read(config, account, 'calendar', 'v3', 'calendar.events.get', {'calendarId': calendar['id'], 'eventId': google_id}, calendar_writes.READ_SCOPE)
    except SourceError as error:
        if error.status in (400, 404, 410):
            raise OwnerError('There is no event with that id on that calendar.') from None
        raise
    return as_shown(account, calendar, raw, owner)


def as_shown(account, calendar, raw, owner=()):
    if raw.get('status') == 'cancelled' or not raw.get('start') or not raw.get('end'):
        raise OwnerError('That event is no longer on the calendar.')
    if raw.get('recurrence'):
        raise OwnerError('That id is a whole repeating series. Give the id of the one event, from service_lookup calendar.')
    about = calendar_event({**account, 'calendar_id': calendar['id']}, raw, 'UTC')
    start, end, all_day = calendar_edit_times(about['metadata'])
    seen = hashlib.sha256(json.dumps([raw.get(k) for k in ('summary', 'start', 'end', 'location', 'description')], sort_keys=True).encode()).hexdigest()
    return {'seen': seen, 'source_id': str(raw['id']), 'title': about['title'], 'start': start, 'end': end, 'all_day': all_day,
            'guests': calendar_guests(about['metadata'], (*owner, calendar['id']))}
