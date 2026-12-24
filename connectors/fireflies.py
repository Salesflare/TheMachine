"""Fireflies.ai meeting notes: the summary Fireflies wrote for each meeting the owner was in (its overview, action
items and keywords) and the transcript, sentence by sentence with its speakers. Read only: three fixed GraphQL queries
to Fireflies' API (https://docs.fireflies.ai), never a mutation, nothing is ever written to Fireflies. The matching
calendar meeting shows them in its Notes and Transcript, marked From Fireflies, next to anything the owner added there,
never over it (machine/meetings/meeting_notes.py): by the calendar event Fireflies names, else its meeting link, else by time and host.

The key is the owner's Fireflies API key (Integrations, Fireflies API), pasted. Fireflies' OAuth covers only its MCP
server (scopes for profile, uploads and its assistant, none to read transcripts through the API), so the documented
API and its key are what reads them. The key is treated as opaque: any printable text without spaces. Fireflies
answers a key it turns down with auth_failed: that asks the owner for a new one.

    {"id": "fireflies", "service": "fireflies", "transport": "api", "boundary": "work", "credential": "fireflies",
     "poll_seconds": 900}

The card's name is the key's own address (Fireflies' user query), learned when it connects and kept on each run.

Each run lists the meetings of a window (from the last run's start, six hours back, since Fireflies lists a meeting only
once it has processed it; the first run reads bootstrap_days back), at most PAGES pages of 50, and reads each new one
with its summary and sentences. Only meetings the owner was in come in: their own, or one that lists one of their
addresses as organizer, participant or attendee. A meeting a teammate shared that they were not in is skipped.
Fireflies allows 30 requests a minute on its free plan and 500 a day: this reader paces itself under that and reads
at most MAX_READS meetings a run.
"""
import datetime as dt
import hashlib
import http.client
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request

from machine import kinds as kind_rows

KINDS = {kind: row['name'] for kind, row in kind_rows.KINDS.items() if row['service'] == 'fireflies'}  # machine/kinds.py says
# How each kind reads in the message viewer and the app its link opens in (machine/store/message_view.py)
VIEWS = {kind: 'card' for kind in KINDS}
APP = 'Fireflies'
# Fireflies' own page with the owner's API key (signed in)
KEY_URL = 'https://app.fireflies.ai/integrations/custom/fireflies'
SETUP = {
    'label': 'Fireflies',
    'what': 'Meeting notes and transcripts from Fireflies.',
    'account': {'id': 'fireflies', 'service': 'fireflies', 'transport': 'api', 'boundary': 'work', 'credential': 'fireflies',
                'poll_seconds': 900},
    'secret': 'Fireflies API key',
    'token_url': KEY_URL,
    'note': 'In Fireflies: Integrations, Fireflies API. Only reads.',
    'no_oauth': 'Fireflies offers OAuth only for its MCP server, with no scope to read transcripts through its API.',
    'hints': {'fireflies_key_rejected': 'Fireflies asks for a new API key',
              'fireflies_http:HTTP_403': 'Fireflies refused: check the plan or that the API is on for this account'},
    # What the owner reads when the check turns the key down (onboarding.connect): plain words and what to do.
    'errors': {'fireflies_key_rejected': ('Fireflies didn’t accept that key', 'copy your API key from Fireflies again and paste it here'),
               'fireflies_http:HTTP_403': ('Fireflies didn’t allow that key', 'check the plan or that the API is on for this account'),
               'fireflies_credential_unavailable': ('That doesn’t look like a Fireflies API key', 'copy it again from Fireflies and paste it here'),
               'fireflies_network': ('Fireflies didn’t answer', 'try again in a minute')},
}
URL = 'https://api.fireflies.ai/graphql'
# The only queries ever sent: who the key is, the meetings of a window, and one meeting. No mutation.
QUERIES = {
    'me': 'query Me { user { email name } }',
    'list': 'query Listed($fromDate: DateTime, $toDate: DateTime, $limit: Int, $skip: Int) '
            '{ transcripts(fromDate: $fromDate, toDate: $toDate, limit: $limit, skip: $skip) { id date } }',
    'one': 'query One($id: String!) { transcript(id: $id) { id title date duration organizer_email participants '
           'meeting_attendees { displayName email name } meeting_link calendar_id cal_id transcript_url '
           'summary { overview action_items keywords } sentences { speaker_name text } meeting_info { summary_status } } }',
}
ID = r'[A-Za-z0-9_-]{6,64}'
PAGE = 50            # Fireflies' most meetings per page
PAGES = 10           # at most 500 meetings listed per run
MAX_READS = 20       # per run, at most this many meetings are read (the rest next run)
OVERLAP_HOURS = 6    # a meeting is listed once Fireflies has processed it, a while after it: list a little back each time
SETTLE_HOURS = 48    # a meeting still without a summary or sentences after this long is passed, not asked for again
GAP = 2.1            # seconds between requests: under Fireflies' 30 a minute on its free plan
NOTES_CHARS = 40_000
TRANSCRIPT_CHARS = 400_000  # a long meeting's whole transcript, as from Zoom
SEEN_KEEP = 1000
TOKEN = re.compile(r'[\x21-\x7e]{8,4000}')  # opaque: any printable text without spaces
EMAIL = re.compile(r'[^@\s,;<>]+@[^@\s,;<>]+\.[^@\s,;<>]+')
KEY_REFUSED = {'auth_failed', 'invalid_api_key', 'unauthenticated'}
NOT_ALLOWED = {'forbidden', 'paid_required', 'account_cancelled', 'feature_disabled', 'require_elevated_privilege'}
NOT_THIS_ONE = {'forbidden', 'require_elevated_privilege'}  # of those, what it says of one meeting; the others are the plan's
_last = [0.0]


def stamp(value):
    try:
        parsed = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)


def from_ms(value):
    """Fireflies' date (milliseconds since the epoch) as a moment, or None."""
    try:
        return dt.datetime.fromtimestamp(float(value) / 1000, dt.timezone.utc)
    except (TypeError, ValueError, OverflowError, OSError):
        return None


def zulu(moment):
    return moment.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')


def clean(value):
    return str(value or '').strip().lower()


def plain(value):
    """Text as given, without explicitly labeled passwords or one-time codes."""
    return re.sub(r'(?i)\b(password|passcode|one[- ]time code|verification code|otp)\s*[:=]\s*\S+', r'\1: [omitted]', str(value or ''))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # never forward the key to a redirect target


def _wait(headers, body):
    """Seconds Fireflies asks to wait after a 429: Retry-After, else the error's retryAfter (an epoch in ms)."""
    retry = str((headers or {}).get('Retry-After', '') or '')
    if retry.isdigit():
        return min(21600, max(1, int(retry)))
    try:
        at = float(body['errors'][0]['extensions']['metadata']['retryAfter']) / 1000
        return min(21600, max(1, int(at - time.time())))
    except (KeyError, IndexError, TypeError, ValueError):
        return 60


class Source:
    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers
        try:
            secret = helpers.credential(config, account.get('credential') or 'fireflies')
        except Exception:
            raise helpers.SourceError('fireflies_credential_unavailable') from None
        secret = str(secret or '').strip()
        if not TOKEN.fullmatch(secret):
            raise helpers.SourceError('fireflies_credential_unavailable')
        self.headers = {'Authorization': 'Bearer ' + secret, 'Content-Type': 'application/json', 'Accept': 'application/json',
                        'User-Agent': 'TheMachine/1'}
        self.opener = urllib.request.build_opener(NoRedirect())

    def ask(self, name, variables=None):
        """One of QUERIES, with its variables: its data. Never any other query, endpoint or host."""
        if name not in QUERIES:
            raise self.helpers.SourceError('fireflies_query_not_allowed')
        wait = _last[0] + GAP - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.monotonic()
        data = json.dumps({'query': QUERIES[name], 'variables': variables or {}}).encode()
        request = urllib.request.Request(URL, data=data, headers=self.headers, method='POST')
        status, headers = 200, {}
        try:
            with self.opener.open(request, timeout=30) as response:
                raw = response.read(30_000_001)
        except urllib.error.HTTPError as error:  # Fireflies' errors come with a JSON body that names them
            status, headers = error.code, error.headers
            try:
                raw = error.read(100_000)
            except (OSError, http.client.HTTPException):
                raw = b''
            error.close()
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise self.helpers.SourceError('fireflies_network') from None
        if len(raw) > 30_000_000:
            raise self.helpers.SourceError('fireflies_response_too_large')
        try:
            body = json.loads(raw or b'{}')
        except (ValueError, UnicodeError):
            body = None
        errors = body.get('errors') if isinstance(body, dict) and isinstance(body.get('errors'), list) else []
        first = errors[0] if errors and isinstance(errors[0], dict) else {}
        extensions = first.get('extensions') if isinstance(first.get('extensions'), dict) else {}
        code = str(first.get('code') or extensions.get('code') or '')
        if code in KEY_REFUSED or status == 401:
            raise self.helpers.SourceError('fireflies_key_rejected', 401)
        if code == 'too_many_requests' or status == 429:
            raise self.helpers.SourceError('fireflies_http', 429, retry_after=_wait(headers, body))
        if code == 'object_not_found':
            raise self.helpers.SourceError('fireflies_not_found', 404)
        if code in NOT_ALLOWED:
            raise self.helpers.SourceError('fireflies_http', 403, retry_after=None if code in NOT_THIS_ONE else 3600)
        if status != 200 or first:
            raise self.helpers.SourceError('fireflies_http', status if status != 200 else int(extensions.get('status') or 400))
        if not isinstance(body, dict) or not isinstance(body.get('data'), dict):
            raise self.helpers.SourceError('fireflies_invalid_json')
        return body['data']

    def me(self):
        """The key's own address and name ('' each when Fireflies doesn't say)."""
        user = self.ask('me').get('user')
        user = user if isinstance(user, dict) else {}
        return clean(user.get('email')), ' '.join(str(user.get('name') or '').split())[:80]

    def listed(self, since, until, skip=0):
        """[(meeting id, its date in ms)] of the meetings between since and until, from skip on, at most PAGES pages:
        (meetings, where the next run goes on from, or None at the end)."""
        found = []
        for _ in range(PAGES):
            page = self.ask('list', {'fromDate': zulu(since), 'toDate': zulu(until), 'limit': PAGE, 'skip': skip}).get('transcripts')
            if not isinstance(page, list):
                raise self.helpers.SourceError('fireflies_invalid_page')
            found += [(item['id'], item.get('date')) for item in page
                      if isinstance(item, dict) and isinstance(item.get('id'), str) and re.fullmatch(ID, item['id'])]
            if len(page) < PAGE:
                return found, None
            skip += PAGE
        return found, skip

    def meeting(self, meeting_id):
        """One meeting with its summary and sentences, or None when it is gone."""
        try:
            found = self.ask('one', {'id': meeting_id}).get('transcript')
        except self.helpers.SourceError as error:
            if error.status == 404:
                return None
            raise
        return found if isinstance(found, dict) else None


def owner_addresses(config, account):
    """The owner's own addresses: Fireflies', their mailboxes and calendars, and config owner_emails."""
    found = {clean(account.get('email'))}
    try:
        from machine import own_addresses
        found |= set(own_addresses.primaries(config)) | own_addresses.configured(config)[0]
    except Exception:  # noqa: BLE001 - Fireflies' own address is enough on its own
        pass
    return found - {''}


def people(found):
    """[{email, name}] of the meeting: its attendees, then participants not among them (at most 200). Fireflies may give
    several addresses in one participant entry."""
    out, seen = [], set()
    attendees = [a for a in found.get('meeting_attendees') or () if isinstance(a, dict)]
    listed = [{'email': e} for p in found.get('participants') or () if isinstance(p, str) for e in EMAIL.findall(p)]
    for person in attendees + listed:
        email = clean(person.get('email'))
        if '@' not in email or email in seen:
            continue
        seen.add(email)
        name = ' '.join(str(person.get('displayName') or person.get('name') or '').split())[:120]
        out.append({'email': email, **({'name': name} if name and '@' not in name else {})})
    return out[:200]


def _text(value):
    """A summary field as text: Fireflies gives a string, or a list of them."""
    if isinstance(value, list):
        return '\n'.join(str(v).strip() for v in value if isinstance(v, (str, int, float)) and str(v).strip())
    return str(value or '').strip() if isinstance(value, (str, int, float)) else ''


def notes_text(found):
    """Fireflies' summary as Markdown: its overview, its action items and its keywords."""
    summary = found.get('summary') if isinstance(found.get('summary'), dict) else {}
    overview, actions = _text(summary.get('overview')), _text(summary.get('action_items'))
    keywords = summary.get('keywords')
    words = [str(w).strip() for w in (keywords if isinstance(keywords, list) else re.split(r'\s*,\s*', _text(keywords))) if str(w).strip()]
    parts = ([f'## Overview\n\n{overview}'] if overview else []) + ([f'## Action items\n\n{actions}'] if actions else []) + \
        ([f'Keywords: {", ".join(words[:30])}'] if words else [])
    return plain('\n\n'.join(parts))


def transcript_text(sentences):
    """Sentences as 'Speaker: words' lines, a speaker's run joined."""
    lines, last = [], None
    for item in sentences or ():
        if not isinstance(item, dict):
            continue
        text = ' '.join(str(item.get('text') or '').split())
        if not text:
            continue
        who = ' '.join(str(item.get('speaker_name') or '').split())[:80] or 'Speaker'
        if who == last and lines:
            lines[-1] += ' ' + text
        else:
            lines.append(f'{who}: {text}')
            last = who
    return plain('\n'.join(lines))


def zoom_id(link):
    """The Zoom meeting ID in a meeting link, as digits, or ''."""
    from machine.meetings import meeting_notes
    return next(iter(sorted(meeting_notes.zoom_ids(link))), '')


def source_id(kind, meeting_id):
    return kind + ':' + hashlib.sha256(meeting_id.encode()).hexdigest()[:32]


def ready(found):
    """Whether Fireflies is done with the meeting: a summary or sentences, or its summary settled (failed, skipped)."""
    info = found.get('meeting_info') if isinstance(found.get('meeting_info'), dict) else {}
    return bool(notes_text(found) or transcript_text(found.get('sentences'))) and info.get('summary_status') != 'processing' \
        or info.get('summary_status') in ('failed', 'skipped')


def events_for(account, found, mine, helpers):
    """The meeting's two signals: its notes and its transcript (each only when it has one). [] for a meeting the owner
    was not in."""
    meeting_id = str(found.get('id') or '')
    if not re.fullmatch(ID, meeting_id):
        raise helpers.SourceError('fireflies_invalid_transcript')
    begun = from_ms(found.get('date'))
    if not begun:
        raise helpers.SourceError('fireflies_invalid_transcript')
    organizer = clean(found.get('organizer_email'))
    attendees = people(found)
    if organizer not in mine and not any(p['email'] in mine for p in attendees):
        return []  # shared with them, from a meeting they were not in
    try:
        minutes = float(found.get('duration') or 0)
    except (TypeError, ValueError):
        minutes = 0
    ended = begun + dt.timedelta(minutes=minutes) if 0 < minutes < 24 * 60 else None
    title = ' '.join(str(found.get('title') or '').split()) or 'Meeting notes · ' + begun.date().isoformat()
    link = found.get('transcript_url')
    host = urllib.parse.urlsplit(link) if isinstance(link, str) else None
    joined = str(found.get('meeting_link') or '')[:300]
    joined_at = urllib.parse.urlsplit(joined) if joined.startswith('https://') else None
    meta = {'start_at': begun.isoformat(), 'end_at': ended.isoformat() if ended else None, 'host_email': organizer,
            **({'calendar_event_id': str(found['cal_id'])[:300]} if found.get('cal_id') else {}),
            **({'calendar_series_id': str(found['calendar_id'])[:300]} if found.get('calendar_id') and found.get('calendar_id') != found.get('cal_id') else {}),
            **({'meeting_id': zoom_id(joined)} if zoom_id(joined) else {}),
            **({'meeting_link': joined} if joined_at and joined_at.hostname else {}),
            'from_me': organizer in mine, 'attendees': attendees,
            'participants': [p.get('name') or p['email'] for p in attendees][:50],
            **({'source_url': link} if host and host.scheme == 'https' and (host.hostname == 'fireflies.ai' or str(host.hostname).endswith('.fireflies.ai')) else {})}
    out = []
    body = notes_text(found)
    if body:
        out.append({'account_id': account['id'], 'source_id': source_id('notes', meeting_id), 'kind': 'fireflies.notes',
                    'occurred_at': begun.isoformat(), 'title': title[:1000], 'body': body[:NOTES_CHARS],
                    'metadata': {**meta, 'truncated': len(body) > NOTES_CHARS}, 'deleted': False})
    spoken = transcript_text(found.get('sentences'))
    if spoken:
        out.append({'account_id': account['id'], 'source_id': source_id('transcript', meeting_id), 'kind': 'fireflies.transcript',
                    'occurred_at': begun.isoformat(), 'title': title[:1000], 'body': spoken[:TRANSCRIPT_CHARS],
                    'metadata': {**{k: v for k, v in meta.items() if k != 'participants'}, 'truncated': len(spoken) > TRANSCRIPT_CHARS},
                    'deleted': False})
    return out


def sync(store, config, account, helpers):
    source = Source(config, account, helpers)
    state = dict(store.checkpoint(account['id']) or {})
    now = stamp(helpers.now())
    since = stamp(state.get('since'))
    # A backlog longer than one run goes on from where the listing stopped, in the same window (until the cycle's
    # start, so its pages stay put), run after run. Only when the listing has reached its end and nothing waits does the
    # window move on, to when the cycle began.
    cycle = dict(state.get('cycle') or {'at': now.isoformat()})
    start = since - dt.timedelta(hours=OVERLAP_HOURS) if since else stamp(cycle['at']) - dt.timedelta(days=int(config.get('bootstrap_days', 7)))
    pending = [tuple(x) for x in cycle.get('pending') or () if isinstance(x, list) and len(x) == 2]
    mine = owner_addresses(config, account)
    if not state.get('owner'):
        state['owner'] = source.me()[0]
    mine |= {state['owner']} - {''}
    if not cycle.get('listed') and len(pending) < MAX_READS:
        found, skip = source.listed(start, stamp(cycle['at']), int(cycle.get('skip') or 0))
        have = {x[0] for x in pending}
        pending += [x for x in found if x[0] not in have]
        cycle.update(skip=skip, listed=skip is None)
    seen = dict(state.get('seen') or {})
    skipped = helpers.Skips('fireflies_invalid_transcript')
    count = read = waiting = 0
    todo = [x for x in pending if x[0] not in seen]
    for meeting_id, date in todo[:MAX_READS]:
        found = skipped.read(source.meeting, meeting_id)
        read += 1
        if not isinstance(found, dict):
            events = []  # gone before it was read, or not this key's to read (counted)
        else:
            made = from_ms(found.get('date')) or from_ms(date)
            if not ready(found) and made and now - made < dt.timedelta(hours=SETTLE_HOURS):
                waiting += 1  # Fireflies is still writing it: read it again next cycle
                continue
            events = skipped.take(events_for, account, found, mine, helpers)
            events = [] if events is skipped.SKIPPED else events
        seen[meeting_id] = 'read'
        if len(seen) > SEEN_KEEP:
            seen = dict(list(seen.items())[-SEEN_KEEP:])
        store.commit_page(account['id'], {**state, 'seen': seen}, events)
        count += len(events)
    skipped.check().note(state)
    # a meeting Fireflies is still writing leaves the queue (it isn't asked for again every run) and holds the window
    # back, so the next cycle reads it again
    waited = bool(waiting or cycle.get('waited'))
    rest = todo[MAX_READS:]
    more = bool(rest) or not cycle.get('listed')
    state.update(seen=seen, mode='incremental', coverage_complete=not more,
                 cycle={**cycle, 'pending': [list(x) for x in rest], 'waited': waited} if more else None,
                 coverage='Older Fireflies meetings are still being read.' if more else 'Fireflies meetings caught up.')
    if not more and not waited:
        state['since'] = cycle['at']
    store.commit_page(account['id'], state, [])
    return {'mode': 'incremental', 'events': count, 'read': read, 'more': more, 'skipped': sum(skipped.values())}


def check(config, account, helpers):
    """A real read without storing anything: the key says whose it is and lists meetings. The address names the card
    (the account is saved after this, onboarding.connect)."""
    source = Source(config, account, helpers)
    email, _ = source.me()
    now = stamp(helpers.now())
    source.ask('list', {'fromDate': zulu(now - dt.timedelta(days=7)), 'toDate': zulu(now), 'limit': 1, 'skip': 0})
    if email and '@' not in clean(account.get('email')):
        account['email'] = email
    return None
