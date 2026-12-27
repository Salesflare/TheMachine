"""Salesflare as a source: its CRM client (Salesflare, read-only routes and joining the owner's own user to an account),
its emails and meetings as events, the feed and pipeline reads, and its sync (sync_salesflare). Moved out of
assistant.py as is."""
import datetime as dt
import hashlib
import http.client
import json
import logging
import re
import time
import urllib.error
import urllib.parse
import urllib.request

from machine.sources import enrichment
from machine import google_links
from machine.config import LOG
from machine.sources.exclusions import email_subject_excluded
from machine.mail_quotes import mail_html
from machine.text import QUOTED_HISTORY_KEPT, email_body, encoded, plain_html, trim_quoted_history
from machine.sources.reading import SourceError, credential
from timeutil import now
import timeutil


class Salesflare:
    """Salesflare CRM reads (GET on the exact routes below). The only write is adding the
    owner's own user to an account, and only when the account config allows it."""
    ROUTES = (r'/me', r'/accounts', r'/accounts/[0-9]+', r'/accounts/[0-9]+/feed', r'/opportunities', r'/meetings')

    def __init__(self, config, account):
        self.config, self.account = config, account

    def get(self, path, params=None):
        if not any(re.fullmatch(route, path) for route in self.ROUTES):
            raise SourceError('unsupported_salesflare_method')
        return self.send(path, params)

    def join_account(self, crm_id):
        """Owner-authorized (Oct 10): add the owner's own user to one CRM account. Never
        another user, never PUT (which would replace the account's whole user list)."""
        if not self.account.get('join_pipelines'):
            raise SourceError('salesflare_join_disabled')
        return self.send(f'/accounts/{int(crm_id)}/users', None, [{'id': self.account['user_id']}])

    def token(self):
        values = {}
        for line in credential(self.config, self.account.get('credential', 'salesflare')).splitlines():
            if '=' in line and not line.lstrip().startswith('#'):
                key, value = line.split('=', 1)
                values[key.strip()] = value.strip().strip('"').strip("'")
        token = values.get(self.account.get('credential_variable', 'SALESFLARE_STAGING_API_KEY'))
        if not token:
            raise SourceError('missing_salesflare_credential')
        return token

    def key_fingerprint(self):
        """Which key this is, held in memory only (salesflare_confirm): a changed key is never taken as confirmed. Its
        first few characters mark the saved state, so another key starts afresh (salesflare_key_changed)."""
        return hashlib.sha256(self.token().encode()).hexdigest()

    def send(self, path, params, payload=None):
        token = self.token()
        url = self.account['api_base'] + path + ('?' + urllib.parse.urlencode(params, doseq=True) if params else '')
        request = urllib.request.Request(url, data=encoded(payload).encode() if payload is not None else None,
                                         method='POST' if payload is not None else 'GET',
                                         headers={'Authorization': 'Bearer ' + token, 'Accept': 'application/json',
                                                  'Content-Type': 'application/json'})
        started, route = time.monotonic(), route_of(path)
        # Account list queries ordered by activity are slow on a large team. A feed answers in a second, but now and
        # then hangs until Salesflare's gateway gives up (504 after 120 s): a shorter wait frees the round sooner. The
        # profile (/me) is as small and hangs the same way.
        timeout = self.account.get('timeout_seconds', 180)
        if route in ('/accounts/{id}/feed', '/me'):
            timeout = min(timeout, self.account.get('feed_timeout_seconds', SALESFLARE_FEED_TIMEOUT))
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                raw = response.read()
            return json.loads(raw) if raw.strip() else None  # a write may answer with an empty body
        except urllib.error.HTTPError as error:
            if error.code >= 500:
                # Which route failed and how long it took (ids masked), so support can tell Salesflare exactly what
                # failed: a 504 after two minutes is its gateway giving up on a slow query.
                LOG.warning('salesflare answered route=%s status=%s after=%ds', route, error.code,
                            round(time.monotonic() - started))
            retry = error.headers.get('Retry-After', '')
            failed = SourceError('salesflare', error.code, min(max(int(retry), 1), 86400) if retry.isdigit() else None, route=route)
            if error.code == 403:
                failed.reason = refusal_message(error)
            raise failed from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException) as error:
            raise SourceError('network:' + type(error).__name__ + ':salesflare_read', route=route) from None
        except ValueError:
            raise SourceError('salesflare_invalid_json', route=route) from None

    def profile(self):
        me = self.get('/me')
        if (not isinstance(me, dict) or str(me.get('email', '')).lower() != self.account['email'].lower()
                or me.get('id') != self.account['user_id'] or (me.get('team') or {}).get('id') != self.account['team_id']):
            raise SourceError('account_identity_mismatch')
        return me


SALESFLARE_FEED_TIMEOUT = 60  # seconds: a feed read that has not answered by then is one of Salesflare's hangs


def refusal_message(error):
    """The `message` of Salesflare's 403 body ("Forbidden"), safe to log: plain words only (no digits, @ or quotes), so no
    id or address gets through; anything else reads 'other'."""
    try:
        message = json.loads(error.read(2000) or b'{}').get('message')
    except (ValueError, AttributeError, OSError, http.client.HTTPException):
        return 'unreadable'
    message = message.strip() if isinstance(message, str) else ''
    return message if re.fullmatch(r"[A-Za-z][A-Za-z ,.()-]{0,79}", message) else 'other' if message else 'none'


def route_of(path):
    """A Salesflare path with its ids masked, safe to log: /accounts/123/feed reads /accounts/{id}/feed."""
    return re.sub(r'/[0-9]+(?=/|$)', '/{id}', path)


def salesflare_time(value):
    """A Salesflare date as UTC. Mostly ISO 8601 with Z, but some email dates come as epoch milliseconds
    (a number, sometimes as text); epoch seconds are accepted too."""
    if isinstance(value, str) and re.fullmatch(r'\s*\d{9,14}(\.\d+)?\s*', value):
        value = float(value)
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        try:
            return dt.datetime.fromtimestamp(value / 1000 if abs(value) >= 1e11 else value, dt.timezone.utc)
        except (OverflowError, OSError, ValueError):
            raise SourceError('salesflare_invalid_timestamp') from None
    try:
        stamp = dt.datetime.fromisoformat(str(value).strip().replace('Z', '+00:00'))
    except ValueError:
        raise SourceError('salesflare_invalid_timestamp') from None
    if stamp.tzinfo is None:
        raise SourceError('salesflare_missing_timezone')
    return stamp.astimezone(dt.timezone.utc)


def salesflare_time_or_none(value):
    try:
        return salesflare_time(value)
    except SourceError:
        return None


def salesflare_context(account, crm):
    """Essential account info plus its contacts, keyed for matching."""
    if not isinstance(crm, dict) or not isinstance(crm.get('id'), int):
        raise SourceError('salesflare_invalid_account')
    info = {'id': crm['id'], 'name': crm.get('name') or '', 'domain': crm.get('domain') or ''}
    contacts = {}
    for person in crm.get('customers') or []:
        if isinstance(person, dict) and isinstance(person.get('id'), int):
            contacts[person['id']] = {'id': person['id'], 'name': person.get('name') or '',
                                      'email': (person.get('email') or '').lower(), 'role': person.get('role') or None}
    return info, contacts


# A contact's picture as Salesflare keeps it on its own image hosts. A link to anyone else's host (another enrichment
# service, a CDN) is left alone: downloading it would tell that host who the owner deals with.
SALESFLARE_PICTURE = re.compile(r'https://(?:staging)?lib\.salesflare\.com/[^\s"\'<>\\]{1,500}')


def salesflare_picture(value):
    return value if isinstance(value, str) and SALESFLARE_PICTURE.fullmatch(value) else None


def salesflare_pictures(crm):
    """(identifiers, link, chosen, contact id) for each of an account's contacts with a picture on Salesflare's own host: a
    picture on their CRM record, so not one they chose themselves."""
    return [(['email:' + str(p['email']).strip().lower()], link, False, p.get('id')) for p in crm.get('customers') or []
            if isinstance(p, dict) and '@' in str(p.get('email') or '') and (link := salesflare_picture(p.get('picture')))]


def salesflare_link(account, crm_id):
    return f"{account['app_base']}/#/accounts/{crm_id}/feed"  # the account's feed: its /info/view page is broken on desktop


def salesflare_email_event(account, info, contacts, item, config=None):
    email = item.get('email') or {}
    if email_subject_excluded(config or {}, email.get('subject')):
        return None
    addresses = email.get('addresses') or {}
    people = []
    for field in ('from', 'to', 'cc', 'bcc'):
        value = addresses.get(field) or []
        for entry in (value if isinstance(value, list) else [value]):
            if isinstance(entry, dict) and entry.get('email'):
                people.append((field, entry.get('name') or '', str(entry['email']).lower()))
    owner = {e.lower() for e in account.get('owner_emails', [account['email']])}
    # Email that involves the owner already arrives through Gmail; keep only the rest.
    if email.get('user_id') == account['user_id'] or any(address in owner for _, _, address in people):
        return None
    subject, on_it = email.get('subject') or '', ' '.join(f'{name} {address}' for _, name, address in people).casefold()
    parts = [part for part in email.get('body') or [] if isinstance(part, dict)]
    whole = '\n'.join(str(part.get('content') or '') for part in parts)
    if all(p.get('type') == 'text/plain' for p in parts):
        text = email_body(whole, [], subject, on_it)
    else:
        text = mail_html(whole, subject, on_it)
    text, quoted = trim_quoted_history(text, subject, on_it)
    header = '\n'.join(f"{field.title()}: {name} <{address}>" if name else f"{field.title()}: {address}" for field, name, address in people)
    involved = [c for c in contacts.values() if c['email'] and c['email'] in {a for _, _, a in people}]
    return {'account_id': account['id'], 'source_id': 'email:' + str(item['id']), 'kind': 'salesflare.email',
            'occurred_at': (salesflare_time_or_none(email.get('date')) or salesflare_time(item.get('time'))).isoformat(),
            'title': (email.get('subject') or '(no subject)')[:1000],
            'body': (header + '\n\n' + text)[:40000],
            'metadata': {'crm_account': info, 'contacts': involved, 'mailbox_user_id': email.get('user_id'),
                         'thread_id': email.get('service_thread_id'), 'from': people[0][2] if people else '',
                         'truncated': len(header) + len(text) + 2 > 40000, 'quoted_history_chars': quoted,
                         'quoted_history_shortened': quoted > QUOTED_HISTORY_KEPT, 'source_url': salesflare_link(account, info['id'])},
            'deleted': False}


def salesflare_meeting_event(account, info, contacts, item):
    notes = plain_html(google_links.keep_links(item.get('notes')))
    if not notes:
        return None  # only meetings with written notes are signals
    involved = []
    for person in item.get('participants') or []:
        if not isinstance(person, dict) or person.get('type') == 'user':
            continue
        known = contacts.get(person.get('id'))
        involved.append(known or {'id': person.get('id'), 'name': person.get('name') or '',
                                  'email': (person.get('email') or '').lower(), 'role': None})
    attendees = ', '.join(p.get('name') or p.get('email') or '' for p in item.get('participants') or [] if isinstance(p, dict))
    description = plain_html(google_links.keep_links(item.get('description')))
    body = f"Attendees: {attendees}\n\nNotes:\n{notes}" + (f"\n\nDescription:\n{description}" if description else '')
    return {'account_id': account['id'], 'source_id': 'meeting:' + str(item['id']), 'kind': 'salesflare.meeting',
            'occurred_at': salesflare_time(item.get('time')).isoformat(),
            'title': (item.get('subject') or 'Meeting')[:1000], 'body': body[:40000],
            'metadata': {'crm_account': info, 'contacts': involved, 'meeting_type': item.get('type'),
                         'host': (item.get('person') or {}).get('email'), 'truncated': len(body) > 40000,
                         'source_url': salesflare_link(account, info['id'])},
            'deleted': False}


SALESFLARE_LIST_MARGIN = dt.timedelta(minutes=1)  # the date filter reaches this far below the window, for rounding


def salesflare_recent_stamps(source, field, since, mark=None, page=100, max_pages=50, members=None):
    """{CRM account ID: its last email/meeting date as listed} for the accounts whose date is on or after `since` and
    newer than the last round's mark ({'at': date, 'id': account}: the newest account it read), newest first.
    `members`, when given, gets each listed account's part_of (is the key's user on it).
    Sorting the accounts by that date is the heavy part on Salesflare's side (a 10-row page now and then runs into its
    gateway's 2-minute limit), so the list is filtered by the date instead and ordered by ID: only what changed since
    comes back, and an account whose date moves while the pages are read shifts nothing it hasn't passed yet. A quiet
    round asks one short page."""
    mark_at = salesflare_time_or_none((mark or {}).get('at')) if (mark or {}).get('at') else None
    lowest = max(since, mark_at) if mark_at else since
    rule = {'id': 'account.' + field, 'operator': 'greater_or_equal',
            'value': [(lowest - SALESFLARE_LIST_MARGIN).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')]}
    query = json.dumps({'condition': 'AND', 'rules': [rule]}, separators=(',', ':'))
    found = {}
    for number in range(max_pages):
        rows = source.get('/accounts', {'q': query, 'order_by': 'id', 'limit': page, 'offset': number * page, 'details': 'false'})
        if not isinstance(rows, list):
            raise SourceError('salesflare_invalid_page')
        for row in rows:
            stamp = row.get(field) if isinstance(row, dict) else None
            parsed = salesflare_time_or_none(stamp) if stamp else None
            if not stamp or (parsed and parsed < since):
                continue  # the filter's margin, or an account without the date
            if mark_at and parsed and (parsed < mark_at or (parsed == mark_at and row.get('id') == mark.get('id'))):
                continue  # what the last round read
            # An unreadable date still lists the account: reading it once too often beats missing it.
            found.setdefault(row['id'], (parsed, str(stamp)))
            if members is not None:
                members[row['id']] = row.get('part_of')
        if len(rows) < page:
            newest = sorted(found.items(), key=lambda pair: pair[1][0] or dt.datetime.min.replace(tzinfo=dt.timezone.utc),
                            reverse=True)
            return {crm_id: stamp for crm_id, (_, stamp) in newest}
    raise SourceError('salesflare_window_limit')  # never claim a complete scan


def salesflare_recent_accounts(source, field, since, mark=None, page=100, max_pages=50):
    """CRM account IDs whose last email/meeting date is on or after `since` (and newer than `mark`)."""
    return list(salesflare_recent_stamps(source, field, since, mark, page, max_pages))


# An incremental round lists each field only down to the newest account the last round read (state['marks']) and reads
# only the accounts whose date changed since their last read (state['seen']: a date in the future, a meeting planned
# ahead, stays above the mark and would otherwise be read every round). Notes written days after a meeting leave its
# date alone, and so may an email Salesflare takes in late, so the weekly full round still rereads the whole week
# (emails and meetings) whatever the dates say. Seen dates older than the week are dropped.
SALESFLARE_SEEN_FIELDS = ('last_email_date', 'last_meeting_date')


# Salesflare has no list of meetings by when they changed, and adding notes leaves an account's dates alone. So a
# meeting read without notes, or with notes while less than a day old (they often grow), is watched: its account's
# meetings are read again about 2 hours, a day, 3 days and a week after the meeting, then no more. Nothing due, no call.
SALESFLARE_NOTES_CHECKS = (dt.timedelta(hours=2), dt.timedelta(days=1), dt.timedelta(days=3), dt.timedelta(days=7))
SALESFLARE_NOTES_FRESH = dt.timedelta(days=1)
SALESFLARE_FULL_EVERY = 7 * 86400  # seconds between full rounds (see sync_salesflare)
SALESFLARE_NOTES_WATCHED = 2000  # meetings at most; the ones furthest out go first
SALESFLARE_MEETING_TYPES = ['meeting-live', 'meeting-phone']  # sent as types=...&types=...


def salesflare_watch_notes(state, crm_id, meetings, stamp):
    """After an account's meetings were read: which of them to read again, and when (state['notes_watch'])."""
    watch = {key: entry for key, entry in (state.get('notes_watch') or {}).items() if entry.get('account') != crm_id}
    for item in meetings:
        at = salesflare_time_or_none(item.get('time')) if isinstance(item, dict) else None
        if at is None or item.get('id') is None:
            continue
        if plain_html(item.get('notes')) and stamp - at >= SALESFLARE_NOTES_FRESH:
            continue  # notes written, and a day has passed: settled
        upcoming = [at + after for after in SALESFLARE_NOTES_CHECKS if at + after > stamp]
        if upcoming:
            watch[str(item['id'])] = {'account': crm_id, 'at': at.isoformat(), 'next': upcoming[0].isoformat()}
    if len(watch) > SALESFLARE_NOTES_WATCHED:
        watch = dict(sorted(watch.items(), key=lambda pair: pair[1]['next'])[:SALESFLARE_NOTES_WATCHED])
    if watch:
        state['notes_watch'] = watch
    else:
        state.pop('notes_watch', None)


def salesflare_notes_due(state, stamp):
    """The watched meetings due for a check now. Each moves on to its next check (or out) at once, so an account that
    cannot be read is not asked again every round; reading it sets its meetings' checks anew."""
    due, watch = [], {}
    for key, entry in (state.get('notes_watch') or {}).items():
        at, upcoming = salesflare_time_or_none(entry.get('at')), salesflare_time_or_none(entry.get('next'))
        if at is None or upcoming is None:
            continue
        if upcoming > stamp:
            watch[key] = entry
            continue
        due.append(entry)
        later = [at + after for after in SALESFLARE_NOTES_CHECKS if at + after > stamp]
        if later:
            watch[key] = {**entry, 'next': later[0].isoformat()}
    if watch:
        state['notes_watch'] = watch
    else:
        state.pop('notes_watch', None)
    return due


# Salesflare's list of meetings (GET /meetings) answers for every account at once: one read a round lists the week's
# meetings with their notes and the accounts they belong to. Each feed read with meetings is a full meetings query on
# Salesflare's side, two per account, so where the list exists it replaces them, the meeting dates in the account list
# and the notes checks. It filters on when a meeting starts, not when it changed, so each round lists the whole week
# and a meeting comes in again only when its modification date moved (state['meetings_seen']): late notes and
# meetings logged late within the week come in the next round. A Salesflare without the list (404 or 405) keeps the
# feed reads, and is asked again a day later.
SALESFLARE_MEETINGS_RECHECK = 86400  # seconds


def salesflare_meetings(source, since, until, page=100, max_pages=10):
    """The meetings and calls starting between since and until that the key's user may see, as the list gives them."""
    query = json.dumps({'condition': 'AND', 'rules': [{'id': 'meeting.type', 'operator': 'in', 'value': SALESFLARE_MEETING_TYPES}]},
                       separators=(',', ':'))
    items = []
    for number in range(max_pages):
        rows = source.get('/meetings', {'q': query, 'after': since.isoformat(), 'before': until.isoformat(),
                                        'order_by': 'id', 'limit': page, 'offset': number * page})
        if not isinstance(rows, list):
            raise SourceError('salesflare_invalid_meetings')
        items.extend(rows)
        if len(rows) < page:
            return items
    raise SourceError('salesflare_meetings_limit')  # never claim a complete week


def salesflare_meeting_item(row):
    """A meeting from the list in the shape the account feed gives it (salesflare_meeting_event reads either)."""
    return {'id': row['id'], 'time': row.get('date'), 'type': row.get('type'), 'subject': row.get('subject'),
            'notes': row.get('notes'), 'description': row.get('description'),
            'person': {'email': (row.get('owner') or {}).get('email')},
            'participants': [{key: person.get(key) for key in ('id', 'name', 'email', 'type')}
                             for person in row.get('participants') or [] if isinstance(person, dict)]}


def salesflare_poll_meetings(source, state, since, until, unreadable=(), full=False):
    """({meeting ID: modification date} of the week, {CRM account ID: [meetings with notes that changed]}) from the list
    of meetings; None while Salesflare has no such list (asked again after SALESFLARE_MEETINGS_RECHECK, or by a full
    round). A full round takes every meeting with notes again, as the feed reads of a full round did."""
    off = (state.get('meetings_api') or {}).get('off_at')
    if off and not full and until.timestamp() - off < SALESFLARE_MEETINGS_RECHECK:
        return None
    try:
        rows = salesflare_meetings(source, since, until)
    except SourceError as error:
        if error.status in (404, 405):
            state['meetings_api'] = {'off_at': until.timestamp()}
            return None
        raise
    state.pop('meetings_api', None)
    seen, fresh, changed = {} if full else state.get('meetings_seen') or {}, {}, {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get('id'), int):
            continue
        key = str(row['id'])
        fresh[key] = str(row.get('modification_date') or row.get('creation_date') or '')
        if seen.get(key) == fresh[key] or not plain_html(row.get('notes')):
            continue  # unchanged, or no notes yet: only meetings with written notes are signals
        accounts = sorted(a['id'] for a in row.get('account') or [] if isinstance(a, dict) and isinstance(a.get('id'), int))
        accounts = [crm_id for crm_id in accounts if crm_id not in unreadable] or accounts
        if accounts:  # a meeting without an account (only colleagues) is in no account's feed either
            changed.setdefault(str(accounts[0]), []).append(salesflare_meeting_item(row))
    return fresh, changed


def salesflare_round_marks(window):
    """The marks a finished round leaves for the next. An account it listed but could not read (no access, set aside
    as slow) holds its field's mark at that account's date, so the next round lists it again, as before, until it
    drops below the window; the accounts above it it did read are skipped by their seen date. So does one left out as
    the key's user isn't on it (outside): the list keeps saying whether they are."""
    marks = {}
    unread = {str(crm_id) for crm_id in (window.get('no_access') or []) + (window.get('set_aside') or []) + (window.get('outside') or [])}
    for index, field in enumerate(SALESFLARE_SEEN_FIELDS):
        mark = (window.get('marks') or {}).get(field)
        if not mark:
            continue
        held = [(parsed, stamps[index]) for crm_id, stamps in (window.get('stamps') or {}).items()
                if crm_id in unread and stamps[index] and (parsed := salesflare_time_or_none(stamps[index]))]
        oldest = min(held, key=lambda pair: pair[0]) if held else None
        mark_at = salesflare_time_or_none(mark['at'])
        marks[field] = {'at': oldest[1], 'id': None} if oldest and mark_at and oldest[0] <= mark_at else mark
    return marks


def salesflare_mark(listed, until):
    """The newest listed account dated no later than `until`, as the next round's mark; None when there is none."""
    for crm_id, stamp in listed.items():
        parsed = salesflare_time_or_none(stamp)
        if parsed and parsed <= until:
            return {'at': stamp, 'id': crm_id}
    return None


def salesflare_changed(listed, seen):
    """The listed account IDs whose date differs from the one seen at their last full read."""
    return [crm_id for crm_id, stamp in listed.items() if (seen or {}).get(str(crm_id)) != stamp]


def salesflare_prune_seen(seen, oldest):
    """seen without dates older than `oldest`: such an account is no longer listed, so its entry is dead weight."""
    kept = {}
    for field, stamps in (seen or {}).items():
        kept[field] = {crm_id: stamp for crm_id, stamp in stamps.items()
                       if (parsed := salesflare_time_or_none(stamp)) is None or parsed >= oldest}
    return kept


def salesflare_feed_page(source, crm_id, kind, since, until, page):
    rows = source.get(f'/accounts/{crm_id}/feed', {'types': kind, 'after': since.isoformat(), 'before': until.isoformat(), 'limit': page})
    if not isinstance(rows, list):
        raise SourceError('salesflare_invalid_feed')
    return rows


def salesflare_feed(source, crm_id, kind, since, until, page=100, max_pages=10):
    items, before = [], until
    for _ in range(max_pages):
        rows = salesflare_feed_page(source, crm_id, kind, since, before, page)
        items.extend(rows)
        if len(rows) < page:
            return items
        stamps = [stamp for stamp in (salesflare_time_or_none(r.get('time')) for r in rows) if stamp]
        if not stamps:
            raise SourceError('salesflare_invalid_timestamp')
        oldest = min(stamps)
        if oldest >= before:
            raise SourceError('salesflare_feed_not_advancing')
        before = oldest
    raise SourceError('salesflare_feed_limit')


def salesflare_reread_email(source, account, row, config):
    """Find the exact email in its original account's feed near the stored message date."""
    metadata = json.loads(row['metadata'])
    info = metadata.get('crm_account') or {}
    crm_id = info.get('id')
    if type(crm_id) is not int:
        return None
    at = salesflare_time(row['occurred_at'])
    # The feed uses its item time; leave room either side of the email's recorded date.
    margin = dt.timedelta(minutes=5)
    for item in salesflare_feed_page(source, crm_id, 'email', at - margin, at + margin, 100):
        if isinstance(item, dict) and 'email:' + str(item.get('id')) == row['source_id']:
            return salesflare_email_event(account, info, {}, item, config)
    return None


def salesflare_in_pipelines(source, crm_id, pipelines):
    for pipeline in pipelines:
        for closed in (None, 'true'):  # open and won/lost opportunities
            params = {'account': crm_id, 'pipeline': pipeline, 'limit': 1, 'details': 'false'}
            if closed:
                params['closed'] = closed
            rows = source.get('/opportunities', params)
            if not isinstance(rows, list):
                raise SourceError('salesflare_invalid_opportunities')
            if rows:
                return pipeline
    return None


SALESFLARE_APP = 'https://app.salesflare.com'


SALESFLARE_STUCK = dt.timedelta(hours=2)  # a round of accounts still going after this long: the card offers Restart


SALESFLARE_HICCUP = {500, 502, 503, 504}  # its gateway giving up on a slow query: retried, then set aside like a timeout


SALESFLARE_FEED_ROUTE = '/accounts/{id}/feed'


def salesflare_hiccup(error):
    """Salesflare or the network giving up on one request (a 5xx, a timeout): the same read soon after answers."""
    return error.category.startswith('network:') or error.status in SALESFLARE_HICCUP


# Every sync first checks that the key still belongs to the owner (/me). On a large team that read hangs now and then
# until Salesflare's gateway answers 504, like any other, and the sync failed for it though the key was confirmed
# minutes before. A key confirmed within this long goes on through such a hiccup. Only a hiccup: a refusal or another
# user still stops the sync, and a changed key is never taken as confirmed (its fingerprint, kept in memory only).
SALESFLARE_PROFILE_TRUSTED = 3600  # seconds
SALESFLARE_CONFIRMED = {}  # account id: (key fingerprint, time.monotonic() of its last confirmed /me)


def salesflare_confirm(source, account):
    """Fails unless the key is the owner's; its fingerprint (None for a source without one)."""
    fingerprint = getattr(source, 'key_fingerprint', lambda: None)()
    try:
        source.profile()
    except SourceError as error:
        seen = SALESFLARE_CONFIRMED.get(account['id'])
        age = time.monotonic() - seen[1] if seen else None
        if not (salesflare_hiccup(error) and fingerprint and seen and seen[0] == fingerprint
                and age < SALESFLARE_PROFILE_TRUSTED):
            raise
        LOG.warning('salesflare profile check skipped account=%s error=%s route=%s confirmed=%ds ago', account['id'],
                    error, error.route or '-', round(age))
        return fingerprint
    if fingerprint:
        SALESFLARE_CONFIRMED[account['id']] = (fingerprint, time.monotonic())
    return fingerprint


# Does the key open accounts at all? A round holds only the accounts that changed, and a refused one is asked again each
# round, so a round that opens nothing is often that one account: it says nothing about the key. What does: an account
# it opened (state['opened'], or the dates seen, which an older state has too). That stands until a full round opens
# nothing, until this many accounts that opened before are refused with none opened in between (state['closed']), or
# until the key changes.
SALESFLARE_CLOSED = 10


def salesflare_opens(state):
    """True when the key opened an account lately: refusals are then about those accounts, not the key or the team."""
    if (state.get('window') or {}).get('read'):
        return True
    return state.get('closed', 0) < SALESFLARE_CLOSED and bool(state.get('opened') or any((state.get('seen') or {}).values()))


def salesflare_key_changed(state, fingerprint):
    """Another key than the state's: what the old one opened or was refused says nothing about it, so it reads the week
    afresh. A state without a mark takes the key's."""
    mark = fingerprint[:8] if fingerprint else None
    if not mark or state.get('key_mark') == mark:
        return
    if state.get('key_mark'):
        for field in ('window', 'last_round', 'opened', 'closed', 'seen', 'marks', 'feed_off', 'inaccessible_accounts', 'skipped_accounts',
                      'meetings_seen', 'meetings_api'):
            state.pop(field, None)
        state['next_full'] = 0
    state['key_mark'] = mark


# Salesflare refuses the feed for the whole team (a setting on its side, report s_f0d5d0200384ed92): every account of a
# round answers 403 on the feed while the key's user is part of it. Asking each account again every round changes
# nothing, so one account is asked until one read succeeds: every 10 minutes on the first day (the owner is likely
# getting it switched on), hourly after that. The warning about it is logged at most hourly either way.
SALESFLARE_FEED_RECHECK = dt.timedelta(hours=1)
SALESFLARE_FEED_RECHECK_EARLY = dt.timedelta(minutes=10)
SALESFLARE_FEED_EARLY = dt.timedelta(days=1)


def feed_recheck_every(off, stamp):
    """How long the feed, off since off['since'], waits between re-checks."""
    try:
        early = stamp - dt.datetime.fromisoformat(off['since']) < SALESFLARE_FEED_EARLY
    except (KeyError, TypeError, ValueError):
        early = False
    return SALESFLARE_FEED_RECHECK_EARLY if early else SALESFLARE_FEED_RECHECK


def feed_off_warns(off, stamp):
    """True when a re-check that found the feed still off may log its warning: at most one an hour (off['warned']), so
    the quicker re-checks of the first day are no louder than the hourly ones."""
    try:
        return stamp - dt.datetime.fromisoformat(off['warned']) >= SALESFLARE_FEED_RECHECK
    except (KeyError, TypeError, ValueError):
        return True


def feed_off_wait(state, stamp):
    """True while the feed is off for the team (state['feed_off']) and its next re-check isn't due. Restart sync on the
    card (next_full 0) re-checks right away."""
    off = state.get('feed_off')
    if not off or state.get('window') or ('next_full' in state and not state['next_full']):
        return False
    try:
        return stamp - dt.datetime.fromisoformat(off['checked']) < feed_recheck_every(off, stamp)
    except (KeyError, TypeError, ValueError):
        return False


def salesflare_progress(account, state):
    """The Salesflare card's sync details: the round of accounts being read (how far, since when), what it set aside,
    whether the owner stopped it (connector_sync), and where its API keys are."""
    window = state.get('window') or {}
    total, left = window.get('accounts', len(window.get('pending') or [])), len(window.get('pending') or [])
    started = window.get('until')
    try:
        stuck = bool(started) and dt.datetime.fromisoformat(now()) - dt.datetime.fromisoformat(started) > SALESFLARE_STUCK
    except (TypeError, ValueError):
        stuck = False
    last = state.get('last_round') or None
    done = max(0, total - left)
    # Without access: the week's refused accounts (inaccessible_accounts, replaced when a full round ends) with this
    # round's new ones, never more than a full round has. An older Machine's list (no last_round) only ever grew, so a
    # running round counts its own until it ends and replaces the list.
    current = window.get('no_access') or []
    without = set(current) | set((state.get('inaccessible_accounts') if last or not window else None) or [])
    no_access = min(total, len(without)) if window and window.get('full', True) else len(without)
    # Accounts read: the week's (seen), not one round's, which may hold a single account.
    accounts_read = (len({crm_id for stamps in (state.get('seen') or {}).values() for crm_id in stamps})
                     or window.get('read') or (last or {}).get('read') or 0)
    # It opens none of them: every account of the last round (or the first 10 of this one) refused, and none opened
    # lately (salesflare_opens). Nothing comes in until the key changes, so the card asks for help instead of saying
    # Connected. Unless Salesflare refuses the feed for the whole team (feed_off): another key changes nothing then, and
    # the card says what does.
    opens = salesflare_opens(state)
    feed_off = bool(state.get('feed_off')) and not opens
    if feed_off or opens:
        locked = False
    elif last:
        locked = bool(last.get('accounts')) and not last.get('read') and last.get('no_access') == last.get('accounts')
    else:
        locked = done >= min(total, 10) > 0 and not window.get('read') and len(current) == done
    return {'stopped': state.get('stopped') or None, 'synced_until': state.get('watermark'),
            'round': {'since': window.get('since'), 'started': started, 'accounts': total, 'done': done, 'stuck': stuck,
                      'read': window.get('read'), 'failing': len(window.get('failures') or {})} if window else None,
            'last_round': last, 'no_access_all': locked, 'feed_off': feed_off,
            'slow_accounts': len(window['set_aside']) if 'set_aside' in window else last['set_aside'] if last else len(state.get('skipped_accounts') or []),
            'no_access': no_access, 'accounts_read': accounts_read,
            'keys_url': (account.get('app_base') or SALESFLARE_APP) + '/#/settings/apikeys'}


def sync_salesflare(store, config, account, source=None):
    state = store.checkpoint(account['id']) or {}
    if state.get('stopped'):  # the owner pressed Stop on its card: nothing is read until Start or Restart
        return {'mode': state.get('mode') or 'incremental', 'events': 0, 'stopped': True}
    source = source or Salesflare(config, account)
    salesflare_key_changed(state, salesflare_confirm(source, account))
    stamp = timeutil.clock()
    if state.get('feed_off') and salesflare_opens(state):  # saved for one refused account: a full round settles it
        state.pop('feed_off')
        state['next_full'] = 0
    if feed_off_wait(state, stamp):
        # Nothing to ask until the next re-check. The sync itself worked (the key reads its profile), so it counts.
        store.commit_page(account['id'], state, [])
        return {'mode': state.get('mode') or 'incremental', 'events': 0, 'feed_off': True, 'more': False}
    if not state.get('window'):
        days = config.get('bootstrap_days', 7)
        retained = stamp - dt.timedelta(days=days)
        # A re-check while the feed is off reads the whole week: once it opens, what came in meanwhile is picked up.
        full = not state.get('watermark') or stamp.timestamp() >= state.get('next_full', 0) or bool(state.get('feed_off'))
        since = retained if full else max(retained, dt.datetime.fromisoformat(state['watermark']) - dt.timedelta(hours=6))
        # Notes are often written days after a meeting, without changing its date: an account read for either field has
        # its meetings reread over a full week, and the accounts with a meeting still waiting for notes are rechecked
        # when one is due (salesflare_watch_notes), reaching back far enough for its last check.
        week = stamp - dt.timedelta(days=account.get('meeting_window_days', 7))
        if full:
            state.pop('not_member', None)  # a full round asks every account again
        not_member = set(state.get('not_member') or [])
        polled = salesflare_poll_meetings(source, state, week, stamp, not_member, full)
        due = [] if polled else salesflare_notes_due(state, stamp)
        meeting_since = min([week] + [at - dt.timedelta(minutes=5) for entry in due if (at := salesflare_time_or_none(entry.get('at')))])
        # A full round lists everything in its window; an incremental one only down to the last round's marks and
        # reads only the accounts whose date changed (SALESFLARE_SEEN_FIELDS). Nothing changed: no account is read.
        # With the list of meetings, the accounts' meeting dates are not needed: the list says which changed.
        marks, seen, members = ({}, {}, {}) if full else (state.get('marks') or {}, state.get('seen') or {}, {})
        listed = {'last_email_date': salesflare_recent_stamps(source, 'last_email_date', since, marks.get('last_email_date'),
                                                              members=members),
                  'last_meeting_date': {} if polled else salesflare_recent_stamps(
                      source, 'last_meeting_date', meeting_since if full else since, marks.get('last_meeting_date'), members=members)}
        # An account refused because the key's user isn't on it (state['not_member']) stays refused until the list says
        # they are, or the next full round asks: not every round, as each of its new emails would have it asked again.
        outside = {crm_id for crm_id in not_member if members.get(crm_id) is not True}
        email_ids = [crm_id for crm_id in salesflare_changed(listed['last_email_date'], seen.get('last_email_date'))
                     if crm_id not in outside]
        meeting_ids = ([int(crm_id) for crm_id in polled[1]] if polled else
                       [crm_id for crm_id in salesflare_changed(listed['last_meeting_date'], seen.get('last_meeting_date'))
                        if crm_id not in outside])
        # Freeze the window and its account list, then work through it in committed batches.
        pending = list(dict.fromkeys(email_ids + meeting_ids + [entry['account'] for entry in due if isinstance(entry.get('account'), int)]))
        held = sorted(crm_id for crm_id in outside if any(crm_id in rows for rows in listed.values()))
        listed_meetings = {'meetings_seen': polled[0], 'meeting_items': polled[1]} if polled else {}
        if state.get('feed_off'):
            state['feed_off']['checked'] = stamp.isoformat()  # this round is the re-check, whatever it finds
        state.update(mode='bootstrap' if not state.get('watermark') else 'incremental',
                     window={'since': since.isoformat(), 'meeting_since': meeting_since.isoformat(), 'until': stamp.isoformat(),
                             'full': full, 'pending': pending, 'email_ids': sorted(set(email_ids)), 'accounts': len(pending),
                             'marks': {field: salesflare_mark(rows, stamp) for field, rows in listed.items()},
                             'stamps': {str(crm_id): [listed[field].get(crm_id) for field in SALESFLARE_SEEN_FIELDS]
                                        for crm_id in pending + held}, 'outside': held, **listed_meetings})
        store.commit_page(account['id'], state, [], record_sync=False)
    window = state['window']
    since, until = dt.datetime.fromisoformat(window['since']), dt.datetime.fromisoformat(window['until'])
    meeting_since = dt.datetime.fromisoformat(window.get('meeting_since', window['since']))
    email_ids = set(window['email_ids']) if 'email_ids' in window else None  # older frozen windows: read both
    events, skipped, excluded, titles = [], 0, set(), []  # titles: each contact's job title in the CRM, a record about them
    pictures = []  # each contact's picture on Salesflare's own host (salesflare_picture), saved later like a contact's photo
    batch = window['pending'][:account.get('accounts_per_batch', 5)]
    read_before, refused_before = window.get('read', 0), len(window.get('no_access') or [])
    for crm_id in batch:
        part_of = 'unread'  # what /accounts/{id} said of the key's user, counted when the feed is refused
        try:
            crm = source.get(f'/accounts/{crm_id}')
            crm = crm[0] if isinstance(crm, list) and crm else crm
            part_of = {True: 'true', False: 'false'}.get(crm.get('part_of'), 'missing') if isinstance(crm, dict) else 'missing'
            info, contacts = salesflare_context(account, crm)
            titles += [(['email:' + c['email']], {'title': c['role'], 'name': c['name']}, enrichment.RECORD, c['id']) for c in contacts.values() if c['email'] and c['role']]
            pictures += salesflare_pictures(crm)
            if crm.get('part_of') is False and account.get('join_pipelines'):
                pipeline = salesflare_in_pipelines(source, crm_id, account['join_pipelines'])
                if pipeline:
                    source.join_account(crm_id)
                    joined = state.setdefault('joined_accounts', [])
                    joined.append({'id': crm_id, 'pipeline': pipeline, 'at': now()})
                    state['joined_accounts'] = joined[-500:]
                    LOG.info('salesflare joined account=%s pipeline=%s', crm_id, pipeline)
            emails = salesflare_feed(source, crm_id, 'email', since, until) if email_ids is None or crm_id in email_ids else []
            if 'meeting_items' in window:  # listed for every account at once when the round began
                meetings = window['meeting_items'].get(str(crm_id), [])
            else:  # both kinds in one read: each feed read with meetings is one full meetings query on Salesflare's side
                meetings = salesflare_feed(source, crm_id, SALESFLARE_MEETING_TYPES, meeting_since, until)
        except SourceError as error:
            if salesflare_hiccup(error):
                # One slow account must not block the window: Salesflare's feed now and then hangs until its gateway
                # answers 504, and the same read a minute later answers at once (report s_f0d5d0200384ed92). So the
                # accounts read before it are kept, this one goes to the back of the round (never asked again right
                # away), and the batch goes on. After three failures it is set aside (visible). Two in a row without
                # an answer in between means Salesflare is down: the sync fails and waits its normal backoff.
                failures = window.setdefault('failures', {})
                failures[str(crm_id)] = failures.get(str(crm_id), 0) + 1
                window['pending'].remove(crm_id)
                if failures[str(crm_id)] < 3:
                    window['pending'].append(crm_id)
                else:
                    window['set_aside'] = window.get('set_aside', []) + [crm_id]
                    state['skipped_accounts'] = sorted(set(state.get('skipped_accounts', [])) | {crm_id})[-500:]
                window['hiccups'] = window.get('hiccups', 0) + 1
                LOG.warning('salesflare slow account error=%s route=%s try=%d in_a_row=%d', error, error.route or '-',
                            failures[str(crm_id)], window['hiccups'])
                if window['hiccups'] >= 2:
                    store.commit_page(account['id'], state, events, record_sync=False, excluded_source_ids=excluded)
                    raise
                continue
            window['pending'].remove(crm_id)
            window['hiccups'] = 0  # Salesflare answered
            if error.status not in (403, 404):
                window['pending'].insert(0, crm_id)  # not read: the next sync resumes at this one
                store.commit_page(account['id'], state, events, record_sync=False, excluded_source_ids=excluded)
                raise
            # No access to this account's timeline (or it was deleted). Visible, never
            # "fixed" by adding the owner to the account: ingestion stays read-only. Counted per round.
            refused = window.setdefault('no_access', [])
            if crm_id not in refused:
                refused.append(crm_id)
            if [dates.pop(str(crm_id)) for dates in (state.get('seen') or {}).values() if str(crm_id) in dates]:
                state['closed'] = state.get('closed', 0) + 1  # it opened before
            if error.status == 403:
                # Refused on the feed though the key's user is part of the account: not about this account.
                if error.route == SALESFLARE_FEED_ROUTE and part_of == 'true':
                    window['feed_refused'] = window.get('feed_refused', 0) + 1
                    if state.get('feed_off'):
                        # The re-check: still off, and this one account answered for the team. The round is dropped,
                        # nobody else is asked, and the next re-check waits (feed_off_wait). One line per re-check:
                        # a warning at most hourly, the ones in between at INFO.
                        state['feed_off']['checked'] = stamp.isoformat()
                        state['next_full'] = stamp.timestamp()  # a Restart's re-check is done
                        state.pop('window')
                        level = logging.INFO
                        if feed_off_warns(state['feed_off'], stamp):
                            level, state['feed_off']['warned'] = logging.WARNING, stamp.isoformat()
                        LOG.log(level, 'salesflare feed off for team account=%s since=%s recheck=1 route=%s message=%s', account['id'],
                                state['feed_off'].get('since'), error.route, getattr(error, 'reason', None) or '-')
                        store.commit_page(account['id'], state, events, excluded_source_ids=excluded)
                        return {'mode': state.get('mode') or 'incremental', 'events': len(events), 'feed_off': True, 'more': False}
                window['refused'] = window.get('refused', 0) + 1
                if part_of == 'false':  # the key's user isn't on it: not asked again until they are (sync_salesflare)
                    state['not_member'] = sorted(set(state.get('not_member') or []) | {crm_id})[-500:]
                # Counts only, for support (report s_f0d5d0200384ed92): did the account say the key's user is part of
                # it, which route refused, and what Salesflare's 403 said.
                detail = window.setdefault('refused_detail', {})
                key = f"part_of={part_of} route={error.route or '-'} message={getattr(error, 'reason', None) or '-'}"
                if key in detail or len(detail) < 10:
                    detail[key] = detail.get(key, 0) + 1
            continue
        window['pending'].remove(crm_id)
        window['read'], window['hiccups'] = window.get('read', 0) + 1, 0
        state['opened'] = stamp.isoformat()
        state.pop('closed', None)
        if crm_id in (state.get('inaccessible_accounts') or []):
            state['inaccessible_accounts'].remove(crm_id)
        if crm_id in (state.get('not_member') or []):
            state['not_member'].remove(crm_id)
        seen = state.setdefault('seen', {})
        for field, listed_stamp in zip(SALESFLARE_SEEN_FIELDS, (window.get('stamps') or {}).get(str(crm_id)) or ()):
            if listed_stamp:  # read in full at this date: not read again until it changes (or a full round)
                seen.setdefault(field, {})[str(crm_id)] = listed_stamp
        if 'meeting_items' not in window:  # the list of meetings sees late notes by itself
            salesflare_watch_notes(state, crm_id, meetings, until)
        if state.pop('feed_off', None):  # one read succeeded: the feed is on again, and the round goes on as usual
            LOG.info('salesflare feed on again account=%s', account['id'])
        for item in emails:
            try:
                event = salesflare_email_event(account, info, contacts, item, config)
            except SourceError as error:
                # One unreadable record is skipped and logged; it never holds up the round.
                LOG.warning('salesflare skipped record account=%s crm_account=%s item=email:%s error=%s',
                            account['id'], crm_id, item.get('id'), error.category)
                continue
            events.append(event) if event else None
            skipped += event is None
            if event is None and email_subject_excluded(config, (item.get('email') or {}).get('subject')):
                excluded.add('email:' + str(item['id']))
        for item in meetings:
            try:
                event = salesflare_meeting_event(account, info, contacts, item)
            except SourceError as error:
                LOG.warning('salesflare skipped record account=%s crm_account=%s item=meeting:%s error=%s',
                            account['id'], crm_id, item.get('id'), error.category)
                continue
            events.append(event) if event else None
    # Counts only (no names or ids): the journal shows whether the key opens the accounts.
    LOG.info('salesflare batch read=%d no_access=%d left=%d', window.get('read', 0) - read_before,
             len(window.get('no_access') or []) - refused_before, len(window['pending']))
    if not window['pending']:
        # What this round could open. The accounts without access stay counted until a full round asks them all again.
        # A round with nothing changed asks no account, so it says nothing new about access: the card keeps the last
        # round that read accounts.
        no_access = window.get('no_access') or []
        state.update(mode='incremental', watermark=window['until'])
        if 'meetings_seen' in window:
            # The week's meetings as listed, less those of an account set aside as slow: they are taken again next round.
            again = {str(item['id']) for crm_id in window.get('set_aside') or [] for item in window['meeting_items'].get(str(crm_id), [])}
            state['meetings_seen'] = {key: changed for key, changed in window['meetings_seen'].items() if key not in again}
            state.pop('notes_watch', None)
        if window.get('accounts') or not state.get('last_round'):
            known = set() if window['full'] else set(state.get('inaccessible_accounts') or [])
            state.update(inaccessible_accounts=sorted(known | set(no_access))[-500:], skipped_accounts=sorted(window.get('set_aside') or [])[-500:],
                         last_round={'at': window['until'], 'accounts': window.get('accounts', 0), 'read': window.get('read', 0),
                                     'no_access': len(no_access), 'refused': window.get('refused', 0),
                                     'set_aside': len(window.get('set_aside') or [])})
        for key, count in sorted((window.get('refused_detail') or {}).items()):
            LOG.warning('salesflare refused account=%s count=%d %s', account['id'], count, key)
        all_refused = window.get('accounts') and not window.get('read') and len(no_access) == window['accounts']
        if all_refused and window['full']:  # the whole week's accounts: whatever it opened before, it no longer does
            for field in ('opened', 'closed', 'seen'):
                state.pop(field, None)
        all_refused = all_refused and not salesflare_opens(state)
        if all_refused:
            # A warning, so it shows in the support report: the key reads its profile but no account's timeline.
            LOG.warning('salesflare round opened no account account=%s accounts=%d refused=%d missing=%d', account['id'],
                        window['accounts'], window.get('refused', 0), len(no_access) - window.get('refused', 0))
        if window['full']:
            # A full round rereads the week whatever the dates say: a safety net for what the marks cannot see (an
            # email Salesflare takes in late, older than the account's newest). Weekly: late notes have their checks.
            state['next_full'] = stamp.timestamp() + SALESFLARE_FULL_EVERY
        # The next round lists down to what this one read. A field with nothing listed keeps its mark.
        state['marks'] = {**(state.get('marks') or {}), **salesflare_round_marks(window)}
        state['seen'] = salesflare_prune_seen(state.get('seen'), stamp - dt.timedelta(days=config.get('bootstrap_days', 7) + 1))
        if all_refused and window.get('feed_refused', 0) == window['accounts']:
            # Every account asked was refused on the feed while the key's user is part of it, and none opened lately:
            # Salesflare has the feed off for the whole team. From here one account is asked, now and then (feed_off_wait).
            state['feed_off'] = {'since': stamp.isoformat(), 'checked': stamp.isoformat(), 'warned': stamp.isoformat()}
            LOG.warning('salesflare feed off for team account=%s accounts=%d: one account is re-checked every %d min for a day, '
                        'then every %d min', account['id'], window['accounts'],
                        SALESFLARE_FEED_RECHECK_EARLY.total_seconds() // 60, SALESFLARE_FEED_RECHECK.total_seconds() // 60)
        state.pop('window')
    store.commit_page(account['id'], state, events, excluded_source_ids=excluded)
    involved = {'email:' + str(c.get('email')).lower() for e in events for c in e['metadata'].get('contacts') or ()}
    titles = [t for t in titles if t[0][0] in involved]  # only people in what was kept, as for their messages
    pictures = [p for p in pictures if p[0][0] in involved]
    if titles or pictures:
        with store.connect() as db:
            enrichment.offer_facts(db, titles, 'salesflare', now(), account=account['id']) if titles else None
            # Their picture link only, kept on this Machine: the enrichment worker downloads it once, small, for people
            # without a photo (enrichment.contact_photos_step); a photo the person chose elsewhere wins.
            enrichment.offer_photos(db, pictures, 'salesflare', now(), known_only=False, account=account['id']) if pictures else None
    return {'mode': state['mode'], 'events': len(events), 'filtered': skipped, 'more': bool(state.get('window'))}
