"""LeadDelta: the email addresses, phones, titles and companies of the owner's LinkedIn connections, put on the people
already in the Graph (machine/people/leaddelta.py). It brings in no messages and makes no to-dos.

Read only: GET requests to one endpoint of LeadDelta's REST API, the owner's connections list
(https://api.leaddelta.com/profiles/v1/public, paged with skip and limit), with the key in an `apikey` header.
Nothing is ever written to LeadDelta, and no other path, method or host is ever asked (Source.get).

LeadDelta has no OAuth: the owner makes an API key in LeadDelta (Integrations, API Key) and pastes it here. The key can
read and change their whole LeadDelta workspace, so this reader holds it to that one GET. LeadDelta gives API keys on
its paid plans; a key it turns down (401 or 403) asks the owner for a new one.

    {"id": "leaddelta", "service": "leaddelta", "transport": "api", "boundary": "work", "credential": "leaddelta",
     "poll_seconds": 3600}

The whole list is read about once a day (REST_HOURS after the last full pass), PAGES_PER_RUN pages a run, and kept
as it is (leaddelta_people.keep). When a pass is through, the connections LeadDelta no longer lists are marked gone,
and the list is matched to the Graph's people (leaddelta_people.match): by email first, by name only when it is
unique on both sides. A list longer than MAX_PAGES pages is read to there.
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

from machine.people import leaddelta as leaddelta_people

KINDS = {}  # no messages: what it reads goes on the Graph's people
VIEWS = {}
APP = 'LeadDelta'
KEY_URL = 'https://app.leaddelta.com/integrations/apiKey'
SETUP = {
    'label': 'LeadDelta',
    'what': 'Emails, phones and jobs of people you know, from LinkedIn.',
    'account': {'id': 'leaddelta', 'service': 'leaddelta', 'transport': 'api', 'boundary': 'work', 'credential': 'leaddelta',
                'poll_seconds': 3600},
    'secret': 'LeadDelta API key',
    'token_url': KEY_URL,
    'no_oauth': 'LeadDelta offers no OAuth: its API takes only an API key the owner makes in LeadDelta.',
    'note': 'In LeadDelta: Integrations, API Key, Generate API Key. Needs a paid LeadDelta plan. Only reads.',
    'hints': {'leaddelta_key_rejected': 'LeadDelta asks for a new API key'},
    # What the owner reads when the check turns the key down (onboarding.connect): plain words and what to do.
    'errors': {'leaddelta_key_rejected': ('LeadDelta didn’t accept that key', 'make a new one in LeadDelta and paste it here'),
               'leaddelta_credential_unavailable': ('That doesn’t look like a LeadDelta API key', 'copy it again from LeadDelta and paste it here'),
               'leaddelta_network': ('LeadDelta didn’t answer', 'try again in a minute')},
}
BASE = 'https://api.leaddelta.com'
PATH = '/profiles/v1/public'  # the only endpoint it reads
PAGE = 200           # connections a page
PAGES_PER_RUN = 25   # 5,000 connections a run; the rest in the next runs, minutes apart
MAX_PAGES = 250      # 50,000 connections: a pass never reads past this
REST_HOURS = 20      # a new pass starts this long after the last one was through
GAP = 0.2            # seconds between pages
MAX_BYTES = 20_000_000
TOKEN = re.compile(r'[\x21-\x7e]{8,4000}')  # opaque: any printable text without spaces
_last = [0.0]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # never forward the key to a redirect target


class Source:
    def __init__(self, config, account, helpers):
        self.helpers = helpers
        try:
            secret = helpers.credential(config, account.get('credential') or 'leaddelta')
        except Exception:
            raise helpers.SourceError('leaddelta_credential_unavailable') from None
        secret = str(secret or '').strip()
        if not TOKEN.fullmatch(secret):
            raise helpers.SourceError('leaddelta_credential_unavailable')
        self.headers = {'apikey': secret, 'Accept': 'application/json', 'User-Agent': 'TheMachine/1'}
        self.opener = urllib.request.build_opener(NoRedirect())

    def get(self, skip, limit=PAGE):
        """One page of the connections list. Only ever a GET of BASE + PATH: nothing else is asked, ever."""
        if not (isinstance(skip, int) and isinstance(limit, int) and 0 <= skip and 0 < limit <= PAGE):
            raise self.helpers.SourceError('leaddelta_bad_page')
        url = BASE + PATH + '?' + urllib.parse.urlencode({'limit': limit, 'skip': skip})
        wait = _last[0] + GAP - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.monotonic()
        request = urllib.request.Request(url, headers=self.headers, method='GET')
        if request.get_method() != 'GET' or not request.full_url.startswith(BASE + PATH + '?'):
            raise self.helpers.SourceError('leaddelta_not_allowed')
        try:
            with self.opener.open(request, timeout=45) as response:
                body = response.read(MAX_BYTES + 1)
            if len(body) > MAX_BYTES:
                raise self.helpers.SourceError('leaddelta_response_too_large')
            return records(json.loads(body or b'{}'), self.helpers)
        except urllib.error.HTTPError as error:
            retry = error.headers.get('Retry-After', '') if error.headers else ''
            error.close()
            if error.code in (401, 403):
                raise self.helpers.SourceError('leaddelta_key_rejected', error.code) from None
            delay = min(3600, max(1, int(retry))) if retry.isdigit() else (300 if error.code == 429 else None)
            raise self.helpers.SourceError('leaddelta_http', error.code, retry_after=delay) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise self.helpers.SourceError('leaddelta_network', retry_after=600) from None
        except (ValueError, UnicodeError):
            raise self.helpers.SourceError('leaddelta_invalid_json') from None


def records(payload, helpers):
    """The connections of one page: a list, or the list under data, items, results, connections or contacts (also one
    level down, under data)."""
    if isinstance(payload, list):
        found = payload
    elif isinstance(payload, dict):
        if payload.get('success') is False or payload.get('error'):
            raise helpers.SourceError('leaddelta_error_answer')
        found = next((layer[k] for layer in (payload, payload.get('data')) if isinstance(layer, dict)
                      for k in ('data', 'items', 'results', 'connections', 'contacts') if isinstance(layer.get(k), list)), None)
    else:
        found = None
    if found is None or not all(isinstance(r, dict) for r in found):
        raise helpers.SourceError('leaddelta_invalid_page')
    return found


def pick(record, keys):
    return next((record[k] for k in keys if record.get(k) not in (None, '', [])), None)


def values(record, single, plural, inner):
    """Every value of a field that may be one string (single) or a list of strings or objects (plural, each object's
    first `inner` key that has one)."""
    out = [pick(record, single)] if pick(record, single) else []
    for item in pick(record, plural) or ():
        out.append(item if isinstance(item, str) else pick(item, inner) if isinstance(item, dict) else None)
    return [str(v) for v in out if isinstance(v, (str, int)) and str(v).strip()]


def connection(record):
    """One connection as kept ({'id', 'name', 'emails', 'phones', 'title', 'company', 'location'}), or None without
    an id or a name."""
    raw_id = pick(record, ('id', '_id', 'connectionId', 'connection_id', 'uuid'))
    name = pick(record, ('fullName', 'full_name', 'name')) or ' '.join(
        str(record.get(k) or '').strip() for k in ('firstName', 'lastName') if record.get(k)).strip()
    if raw_id is None or not isinstance(raw_id, (str, int)) or not isinstance(name, str) or not name.strip():
        return None
    text = lambda v: v.strip() if isinstance(v, str) else ''
    return {'id': str(raw_id)[:100], 'name': name.strip(),
            'emails': values(record, ('email', 'primaryEmail', 'primary_email', 'workEmail', 'personalEmail'), ('emails',), ('email', 'value', 'address')),
            'phones': values(record, ('phone', 'phoneNumber', 'phone_number'), ('phones', 'phoneNumbers'), ('phone', 'number', 'value')),
            'title': text(pick(record, ('position', 'jobTitle', 'job_title', 'role', 'title'))),
            'company': text(pick(record, ('company', 'companyName', 'company_name', 'organization'))),
            'location': text(pick(record, ('location', 'city', 'country')))}


def stamp(value):
    try:
        parsed = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)


def sync(store, config, account, helpers, source=None):
    state = dict(store.checkpoint(account['id']) or {})
    now = stamp(helpers.now())
    done = stamp(state.get('done_at'))
    if not state.get('skip') and done and now - done < dt.timedelta(hours=REST_HOURS):
        return {'mode': 'incremental', 'events': 0}
    source = source or Source(config, account, helpers)
    skip = int(state.get('skip') or 0)
    pass_at = state.get('pass_at') if skip else now.isoformat()
    skipped = helpers.Skips('leaddelta_invalid_connection')
    through, read, last = False, 0, state.get('last_page')
    for _ in range(PAGES_PER_RUN):
        page = source.get(skip)
        digest = hashlib.sha256(json.dumps(page, sort_keys=True).encode()).hexdigest()
        if page and digest == last:
            raise helpers.SourceError('leaddelta_repeated_page')  # LeadDelta ignored skip: never page on through the same rows
        last = digest
        rows = [r for r in (skipped.take(_connection, r, helpers) for r in page) if r and r is not skipped.SKIPPED]
        with store.connect() as db:
            leaddelta_people.keep(db, account['id'], rows, pass_at)
        read += len(page)
        skip += len(page)
        if len(page) < PAGE or skip >= PAGE * MAX_PAGES:
            through = True
            break
    skipped.check().note(state)
    state.update(mode='incremental', skip=0 if through else skip, pass_at=None if through else pass_at, last_page=None if through else last,
                 coverage_complete=through,
                 coverage='LeadDelta connections read and matched.' if through else 'LeadDelta connections are still being read.')
    if through:
        with store.connect() as db:
            leaddelta_people.finish(db, account['id'], pass_at, now.isoformat())
        state['matched'] = leaddelta_people.match(store.connect, now.isoformat())
        state['done_at'] = now.isoformat()
    store.commit_page(account['id'], state, [])
    return {'mode': 'incremental', 'events': 0, 'read': read, 'more': not through, 'skipped': sum(skipped.values())}


def _connection(record, helpers):
    found = connection(record)
    if found is None:
        raise helpers.SourceError('leaddelta_invalid_connection')
    return found


def check(config, account, helpers):
    """A real read without keeping anything: the key reads the first connection."""
    Source(config, account, helpers).get(0, 1)
    return None
