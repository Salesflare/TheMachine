"""Gmail and Google Calendar through a token broker instead of gog (and a self-hosted Gmail account's reads with gog's
own access token, read_with).

A broker is a service you run that holds the Google OAuth client and its secret (a hosted control plane, for
example). The account's refresh token stays on this machine (machine/sources/mail_grants.py): it asks the broker for a short-lived
access token for one account and one scope, sending the refresh token along, then calls Google's REST API directly. An account uses it with
"transport": "broker"; the broker's address and this machine's token are in the config:

    "google_broker": {"url": "https://app.example.com/api/google/token"},
    "credentials": {"google-broker": "~/.local/share/personal-assistant/google-broker"}

The broker answers POST {"email", "scope", "refresh_token"} with {"access_token", "expires_in", "scopes"} (the
scopes the owner granted) and keeps nothing; POST {"email"} with {"scopes"}, and 403 for a scope that wasn't granted.
An account connected before its sign-in was kept here asks without "refresh_token" until it is moved here. Only the methods
below can be called; anything else is refused here, before a token is asked for."""
from __future__ import annotations

import http.client
import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

from machine.sources import mail_grants
from machine.names import account_service

READ = {
    'gmail.users.getProfile': ('GET', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/profile'),
    'gmail.users.messages.list': ('GET', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/messages'),
    'gmail.users.messages.get': ('GET', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/messages/{id}'),
    'gmail.users.messages.attachments.get': ('GET', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/messages/{messageId}/attachments/{id}'),
    'gmail.users.history.list': ('GET', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/history'),
    'gmail.users.threads.get': ('GET', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/threads/{id}'),
    'gmail.users.labels.list': ('GET', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/labels'),
    'gmail.users.settings.sendAs.get': ('GET', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}'),
    'gmail.users.settings.sendAs.list': ('GET', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/settings/sendAs'),
    'calendar.calendars.get': ('GET', 'https://www.googleapis.com/calendar/v3/calendars/{calendarId}'),
    'calendar.events.list': ('GET', 'https://www.googleapis.com/calendar/v3/calendars/{calendarId}/events'),
    'calendar.events.get': ('GET', 'https://www.googleapis.com/calendar/v3/calendars/{calendarId}/events/{eventId}'),
    # the sign-in's own OpenID user info (its Workspace domain, hd): with the email scope it has (onboarding.organization_of)
    'oauth2.userinfo.get': ('GET', 'https://www.googleapis.com/oauth2/v2/userinfo'),
    'calendar.calendarList.get': ('GET', 'https://www.googleapis.com/calendar/v3/users/me/calendarList/{calendarId}'),
    'calendar.calendarList.list': ('GET', 'https://www.googleapis.com/calendar/v3/users/me/calendarList'),
    # Google Docs and Drive (connectors/docs.py), with drive.readonly from its own Connect Google Docs consent
    'drive.about.get': ('GET', 'https://www.googleapis.com/drive/v3/about'),
    'drive.files.list': ('GET', 'https://www.googleapis.com/drive/v3/files'),
    'drive.files.get': ('GET', 'https://www.googleapis.com/drive/v3/files/{fileId}'),
    'drive.files.export': ('GET', 'https://www.googleapis.com/drive/v3/files/{fileId}/export'),
    'drive.comments.list': ('GET', 'https://www.googleapis.com/drive/v3/files/{fileId}/comments'),
    'drive.comments.get': ('GET', 'https://www.googleapis.com/drive/v3/files/{fileId}/comments/{commentId}'),
    # what changed in the owner's Drive since a page token, removals (deleted, or no longer shared) too (machine/sources/doc_pages.py)
    'drive.changes.getStartPageToken': ('GET', 'https://www.googleapis.com/drive/v3/changes/startPageToken'),
    'drive.changes.list': ('GET', 'https://www.googleapis.com/drive/v3/changes'),
    'docs.documents.get': ('GET', 'https://docs.googleapis.com/v1/documents/{documentId}'),
    'drive.files.generateIds': ('GET', 'https://www.googleapis.com/drive/v3/files/generateIds'),
    # A linked Google Sheet or Slides file (machine/sources/google_files.py), with spreadsheets.readonly or presentations.readonly
    'sheets.spreadsheets.get': ('GET', 'https://sheets.googleapis.com/v4/spreadsheets/{spreadsheetId}'),
    'sheets.spreadsheets.values.get': ('GET', 'https://sheets.googleapis.com/v4/spreadsheets/{spreadsheetId}/values/{range}'),
    # the cells an owner-approved edit changes, before and after it (machine/sending/file_writes.py)
    'sheets.spreadsheets.values.batchGet': ('GET', 'https://sheets.googleapis.com/v4/spreadsheets/{spreadsheetId}/values:batchGet'),
    'slides.presentations.get': ('GET', 'https://slides.googleapis.com/v1/presentations/{presentationId}'),
    # Google Meet (connectors/google_meet.py), with meetings.space.readonly from Meet's own Google sign-in; the Gemini
    # notes doc is read with docs.documents.get and documents.readonly, never a Drive scope
    'meet.conferenceRecords.list': ('GET', 'https://meet.googleapis.com/v2/conferenceRecords'),
    'meet.conferenceRecords.participants.list': ('GET', 'https://meet.googleapis.com/v2/conferenceRecords/{conference}/participants'),
    'meet.conferenceRecords.transcripts.list': ('GET', 'https://meet.googleapis.com/v2/conferenceRecords/{conference}/transcripts'),
    'meet.conferenceRecords.transcripts.entries.list': (
        'GET', 'https://meet.googleapis.com/v2/conferenceRecords/{conference}/transcripts/{transcript}/entries'),
    'meet.conferenceRecords.smartNotes.list': ('GET', 'https://meet.googleapis.com/v2/conferenceRecords/{conference}/smartNotes'),
    # Google Tasks (connectors/google_tasks.py), with tasks from its own sign-in, asked for only when Google Tasks is added
    'tasks.tasklists.list': ('GET', 'https://tasks.googleapis.com/tasks/v1/users/@me/lists'),
    'tasks.tasks.list': ('GET', 'https://tasks.googleapis.com/tasks/v1/lists/{tasklist}/tasks'),
    'tasks.tasks.get': ('GET', 'https://tasks.googleapis.com/tasks/v1/lists/{tasklist}/tasks/{task}'),  # a copy's notes, whole, before a move
    # Google Search Console (connectors/search_console.py), with webmasters.readonly from its own sign-in. Asking for numbers is
    # a POST, since the question is its body; the scope can't change anything
    'search_console.sites.list': ('GET', 'https://www.googleapis.com/webmasters/v3/sites'),
    'search_console.searchanalytics.query': ('POST', 'https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query'),
}
WRITE = {
    'gmail.users.messages.send': ('POST', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/messages/send'),
    'gmail.users.labels.create': ('POST', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/labels'),
    'gmail.users.threads.modify': ('POST', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/threads/{id}/modify'),
    # Spam cleanup's Spam: one mail to spam, never the rest of its thread (machine.app.mail_cleanup.cleanup_mark)
    'gmail.users.messages.modify': ('POST', 'https://gmail.googleapis.com/gmail/v1/users/{userId}/messages/{id}/modify'),
    # Owner-approved calendar changes (machine/sending/calendar_writes.py); a sign-in without calendar write access is refused by Google.
    'calendar.events.insert': ('POST', 'https://www.googleapis.com/calendar/v3/calendars/{calendarId}/events'),
    'calendar.events.patch': ('PATCH', 'https://www.googleapis.com/calendar/v3/calendars/{calendarId}/events/{eventId}'),
    'calendar.events.delete': ('DELETE', 'https://www.googleapis.com/calendar/v3/calendars/{calendarId}/events/{eventId}'),
    # An owner-approved reply to a comment on a Google Doc (connectors/docs.py Replier), only with the separate reply consent
    'drive.replies.create': ('POST', 'https://www.googleapis.com/drive/v3/files/{fileId}/comments/{commentId}/replies'),
    # An owner-approved doc write (machine/sending/doc_writes.py through connectors/docs.py Writer): an edit pinned to the approved
    # revision, or a new doc uploaded as HTML that Drive converts
    'docs.documents.batchUpdate': ('POST', 'https://docs.googleapis.com/v1/documents/{documentId}:batchUpdate'),
    'drive.files.upload': ('POST', 'https://www.googleapis.com/upload/drive/v3/files'),
    # An owner-approved change in Drive (machine/sending/drive_writes.py): a new folder; a move, a new name
    'drive.files.create': ('POST', 'https://www.googleapis.com/drive/v3/files'),
    'drive.files.update': ('PATCH', 'https://www.googleapis.com/drive/v3/files/{fileId}'),
    # An owner-approved edit to a linked Google Sheet or Slides file (machine/sending/file_writes.py), with drive.file (a picked file):
    # a sheet's new tabs or rows, then its cells' values; a deck's text and new slides, pinned to the approved revision
    'sheets.spreadsheets.batchUpdate': ('POST', 'https://sheets.googleapis.com/v4/spreadsheets/{spreadsheetId}:batchUpdate'),
    'sheets.spreadsheets.values.batchUpdate': ('POST', 'https://sheets.googleapis.com/v4/spreadsheets/{spreadsheetId}/values:batchUpdate'),
    'slides.presentations.batchUpdate': ('POST', 'https://slides.googleapis.com/v1/presentations/{presentationId}:batchUpdate'),
    # Google Tasks' two-way sync (connectors/google_tasks.py): its own lists, copies of to-dos, moves between its lists,
    # closes and reopens
    'tasks.tasklists.insert': ('POST', 'https://tasks.googleapis.com/tasks/v1/users/@me/lists'),
    'tasks.tasks.insert': ('POST', 'https://tasks.googleapis.com/tasks/v1/lists/{tasklist}/tasks'),
    'tasks.tasks.move': ('POST', 'https://tasks.googleapis.com/tasks/v1/lists/{tasklist}/tasks/{task}/move'),
    'tasks.tasks.patch': ('PATCH', 'https://tasks.googleapis.com/tasks/v1/lists/{tasklist}/tasks/{task}'),
}
# Where requests may go: Google's API hosts, over HTTPS. A URL built from a method template and its parameters is
# checked once more before it's opened, and the broker's address must be HTTPS too (it gets this machine's token).
GOOGLE_HOSTS = frozenset({'gmail.googleapis.com', 'www.googleapis.com', 'docs.googleapis.com', 'meet.googleapis.com',
                          'sheets.googleapis.com', 'slides.googleapis.com', 'tasks.googleapis.com'})
_tokens: dict = {}
_lock = threading.Lock()


class BrokerError(Exception):
    """A content-free failure: `status` is Google's or the broker's HTTP status, None when unreachable; `reason` Google's
    label for it (error_reason), never its message text."""

    def __init__(self, category, status=None, retry_after=None, reason=None):
        super().__init__(category)
        self.category, self.status, self.retry_after, self.reason = category, status, retry_after, reason


ERROR_REASON = re.compile(r'"reason":\s*"([A-Za-z_]{2,64})"')
ERROR_STATUS = re.compile(r'"status":\s*"([A-Z_]{2,64})"')


def error_reason(text):
    """Google's label for a refusal, from its error body: the most specific one (a details reason such as
    SERVICE_DISABLED or ACCESS_TOKEN_SCOPE_INSUFFICIENT, then an errors[] reason such as storageQuotaExceeded, then the
    status such as PERMISSION_DENIED). Only such a label, never the message text; None when there is none."""
    text = str(text or '')[:65536]
    reasons = ERROR_REASON.findall(text)
    return (next((r for r in reasons if r.isupper()), None) or (reasons[0] if reasons else None)
            or next(iter(ERROR_STATUS.findall(text)), None))


def retry_after(error):
    """Seconds from an HTTP error's Retry-After (whole seconds only, 1 s to a day), or None."""
    value = str((error.headers.get('Retry-After') if getattr(error, 'headers', None) else '') or '').strip()
    return min(max(int(value), 1), 86400) if value.isdigit() else None


def broker_url(config, provider='google'):
    """The broker's address from config: only an HTTPS URL with a host, never a file, plain HTTP or other scheme.
    provider: 'google' (Gmail, Calendar, Docs), or 'google_meet', Meet's own sign-in and broker (google_meet_broker)."""
    url = str((config.get(provider + '_broker') or {}).get('url') or '').strip()
    if not url:
        raise BrokerError('google_broker_not_configured')
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != 'https' or not parts.hostname or parts.username or parts.password:
        raise BrokerError('google_broker_not_https')
    return parts.geturl()


def google_url(url):
    """A Google API URL, checked: HTTPS to one of Google's API hosts, nothing else."""
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != 'https' or parts.hostname not in GOOGLE_HOSTS or parts.port or parts.username or parts.password:
        raise BrokerError('unsupported_google_url')
    return parts.geturl()


def _broker(config, credential, payload, timeout=20, provider='google'):
    url = broker_url(config, provider)
    request = urllib.request.Request(url, data=json.dumps(payload).encode(), method='POST',
                                     headers={'Authorization': 'Bearer ' + credential(config, provider + '-broker'),
                                              'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read(200_000))
    except urllib.error.HTTPError as error:
        with error:
            if error.code in (401, 404):
                try:
                    reply = json.loads(error.read(4096))
                except (ValueError, OSError, http.client.HTTPException):
                    reply = None
                if mail_grants.ended(error.code, reply):
                    raise BrokerError('google_signin_expired', 401, mail_grants.ENDED_RETRY) from None
                if error.code == 401:  # the broker didn't know this Machine just now: not the owner's sign-in, tried again
                    raise BrokerError('google_broker_unreachable') from None
                # The broker's answer for an absent grant. A route or proxy's 404 is still a sync failure.
                if isinstance(reply, dict) and reply.get('error') == 'not connected':
                    raise BrokerError('google_broker_not_connected', 404) from None
        raise BrokerError('google_scope_not_granted' if error.code == 403 else 'google_broker', error.code) from None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, http.client.HTTPException):
        raise BrokerError('google_broker_unreachable') from None


def signin(account):
    """The address the broker and mail_grants know this account's sign-in by: `signin` when its connect adopted
    Gmail's own address as `email` (adopt), else its address."""
    return str(account.get('signin') or account['email'])


def signed_in(accounts, service, login):
    """The `service` account of this sign-in among `accounts`, matched by its sign-in address (signin, else email), the
    one rule for finding a broker account again (reconnect, Disconnect, Work or Personal, restore); else None."""
    login = str(login or '').strip().lower()
    return next((a for a in accounts or [] if isinstance(a, dict) and a.get('service') == service and login
                 and str(a.get('signin') or a.get('email') or '').lower() == login), None)


def upgrade(config):
    """Every account in today's form, the one pass each load of config.json takes (onboarding.load, the service's start,
    a change it follows): an account from before connections named their service gets the one it has always meant
    (names.account_service: its transport's, else Gmail), so a reader of `service` never skips it; a Gmail or Calendar
    account a connect gave `mailbox` (the address Gmail answered with, before it became the account's own): email ->
    signin, mailbox -> email, its id and settings kept; Read my Google Docs stays on its Gmail account's side. The config."""
    for account in (config.get('accounts') or [] if isinstance(config, dict) else []):
        if isinstance(account, dict) and not account.get('service'):
            account['service'] = account_service(account)
        if isinstance(account, dict) and account.get('mailbox') and account.get('email'):
            if not account.get('signin') and not same_mailbox(account['mailbox'], account['email']):
                account['signin'], account['email'] = account['email'], str(account['mailbox']).strip().lower()
            account.pop('mailbox')
    if isinstance(config, dict) and any(isinstance(a, dict) and a.get('service') == 'docs' and a.get('transport') == 'gog' for a in config.get('accounts') or []):
        from machine.sources import gog_docs  # noqa: PLC0415 - only where Read my Google Docs is on
        gog_docs.follow(config)
    return config


def scopes(config, credential, account, provider='google'):
    """The scopes the owner granted this account at the broker."""
    return set(_broker(config, credential, {'email': signin(account)}, provider=provider).get('scopes') or [])


def token(config, credential, account, scope, fresh=False, provider='google'):
    key, sign = (provider, signin(account).lower(), scope), mail_grants.mark(config, provider, signin(account))
    with _lock:
        hit = _tokens.get(key)
        if hit and not fresh and hit[1] > time.monotonic() and sign in (None, hit[2]):  # not one from before the owner signed in again
            return hit[0]
    try:
        kept = mail_grants.get(config, provider, signin(account))
    except mail_grants.GrantError:
        raise BrokerError('google_signin_unreadable') from None
    answer = _broker(config, credential, {'email': signin(account), 'scope': scope, **({'refresh_token': kept} if kept else {})},
                     provider=provider)
    if not answer.get('access_token'):
        raise BrokerError('google_broker')
    if kept and answer.get('refresh_token') and answer['refresh_token'] != kept:
        mail_grants.rotate(config, provider, signin(account), kept, answer['refresh_token'])
    with _lock:
        _tokens[key] = (answer['access_token'], time.monotonic() + max(0, int(answer.get('expires_in') or 0) - 120), sign)
    return answer['access_token']


def forget_tokens(provider, email):
    """Drop the access tokens kept for this sign-in (provider and address), every scope (a Disconnect,
    App.forget_device_grant). The same address's other Google sign-ins (Gmail's next to Meet's) keep theirs."""
    email = str(email or '').strip().lower()
    with _lock:
        for key in [k for k in _tokens if k[0] == provider and k[1] == email]:
            _tokens.pop(key, None)


def url_for(method, params, write=False):
    known = (WRITE if write else READ).get(method)
    if not known:
        raise BrokerError('unsupported_google_method')
    verb, template = known
    rest = dict(params or {})
    for name in [part.split('}')[0] for part in template.split('{')[1:]]:
        if name not in rest:
            raise BrokerError('missing_google_parameter')
        template = template.replace('{' + name + '}', urllib.parse.quote(str(rest.pop(name)), safe=''))
    query = urllib.parse.urlencode({k: (str(v).lower() if isinstance(v, bool) else v) for k, v in rest.items()}, doseq=True)
    return verb, google_url(template + ('?' + query if query else ''))


def same_mailbox(one, other):
    """Whether two addresses are one Gmail mailbox: case aside, and for Gmail dots in the name and googlemail.com aside
    (Google delivers a.lex@googlemail.com to alex@gmail.com). Google's sign-in can name an account in one spelling
    and Gmail's profile in another; any other difference is another mailbox."""
    def mailbox(address):
        local, _, domain = str(address or '').strip().lower().rpartition('@')
        if domain in ('gmail.com', 'googlemail.com'):
            local, domain = local.replace('.', ''), 'gmail.com'
        return local, domain
    return mailbox(one) == mailbox(other)


TOKENINFO = 'https://oauth2.googleapis.com/tokeninfo'


def token_subject(access, timeout=20):
    """The stable Google account id (`sub`) an access token belongs to, from Google's tokeninfo (the token in a POST
    body, never in a URL); '' when Google answered without one, None when it didn't answer."""
    request = urllib.request.Request(TOKENINFO, data=urllib.parse.urlencode({'access_token': access}).encode(), method='POST',
                                     headers={'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            subject = json.loads(response.read(200_000)).get('sub')
    except urllib.error.HTTPError as error:
        error.close()
        return None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, AttributeError, http.client.HTTPException):
        return None
    return str(subject) if subject else ''


def mismatch(found, profile=None):
    """account_identity_mismatch, carrying the address Gmail (or the primary calendar) answered with and Gmail's
    profile, so a connect can adopt that address without reading it again (recheck)."""
    from machine.sources import reading as sources
    error = sources.SourceError('account_identity_mismatch')
    error.found, error.profile = str(found or '').strip().lower(), profile or {}
    return error


def adopt(config, account, error):
    """At a connect through the broker that Gmail (or the primary calendar) refused with account_identity_mismatch
    (onboarding.check): the token our broker hands out for this sign-in identifies the mailbox, so the address it
    answered with becomes the account's `email`, the sign-in's address kept as `signin` (the broker and mail_grants
    key). Google accounts made with another login address that added Gmail later, and renamed Gmail addresses, both
    connect so. Refused only on a real mix-up: the broker recorded the sign-in's Google account id (`sub`) and Google's
    tokeninfo names another one for the same token; when either doesn't say, it is accepted. Every read after this
    checks against the adopted address, so a later token for another mailbox is still refused. True when it adopted
    one; else why not, content-free (MISMATCH_WHY), or '' where it doesn't apply."""
    if account.get('transport') != 'broker' or account.get('service') not in ('gmail', 'calendar') or account.get('signin') \
            or not hasattr(error, 'found'):
        return ''
    from machine.sources import reading as sources
    found = error.found
    if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[a-z]{2,}', found) or same_mailbox(found, account.get('email')):
        return 'invalid'
    read = 'https://www.googleapis.com/auth/' + ('gmail.readonly' if account['service'] == 'gmail' else 'calendar.readonly')
    try:
        recorded = _broker(config, sources.credential, {'email': signin(account)}).get('sub')
        subject = token_subject(token(config, sources.credential, account, read)) if recorded else None  # the profile's token
    except BrokerError:
        return 'read'
    if subject and subject != str(recorded):
        return 'account'
    account['signin'], account['email'] = account['email'], found
    return True


# Why adopt took no address, appended to account_identity_mismatch: tokeninfo named another Google account than the
# sign-in's (account); Gmail's profile or the primary calendar named no address (invalid); a read failed (read).
MISMATCH_WHY = ('account', 'invalid', 'read')


def recheck(config, account, error):
    """onboarding.check's answer for a refusal `error`: on account_identity_mismatch at a broker connect, None once
    adopt took the address it read (Gmail's profile still needs its historyId), else the code with why not
    (account_identity_mismatch_account)."""
    if str(error) != 'account_identity_mismatch':
        return str(error)
    adopted = adopt(config, account, error)
    if adopted is not True:
        return str(error) + ('_' + adopted if adopted else '')
    return None if account['service'] != 'gmail' or error.profile.get('historyId') else 'missing_history_id'


def call(config, credential, account, method, params, scope, body=None, write=False, timeout=60, raw=False, limit=None,
         provider='google', content_type=None, match=None):
    """One Google API call as the account's owner; the parsed JSON answer, or with raw=True the bytes (at most `limit`).
    provider: whose sign-in (broker_url). `body` is JSON, or bytes sent as `content_type` (an upload).
    match: an etag sent as If-Match, so a write to something that changed since is refused (412)."""
    verb, url = url_for(method, params, write)
    if isinstance(body, (bytes, bytearray)):
        data, kind = bytes(body), content_type or 'application/octet-stream'
    else:
        data, kind = (json.dumps(body).encode(), 'application/json') if body is not None else (None, None)
    for attempt in (0, 1):
        access = token(config, credential, account, scope, fresh=bool(attempt), provider=provider)
        try:
            return send(method, verb, url, access, data, kind, timeout, raw, limit, match)
        except BrokerError as error:
            if error.status == 401 and not attempt and not write:
                continue  # the access token expired early: one fresh one, for reads only
            raise


def read_with(access, method, params, timeout=60, raw=False, limit=None):
    """One allowlisted read (READ) with an access token the caller already holds: gog's own for a self-hosted Gmail
    account (sources.gog_token). The parsed JSON answer (raw: the bytes), or a BrokerError as call() raises it."""
    verb, url = url_for(method, params)
    return send(method, verb, url, access, timeout=timeout, raw=raw, limit=limit)


def send(method, verb, url, access, data=None, kind=None, timeout=60, raw=False, limit=None, match=None):
    """One request to a checked Google URL (url_for) with a bearer token; a content-free BrokerError when it fails."""
    request = urllib.request.Request(url, method=verb, data=data,
                                     headers={'Authorization': 'Bearer ' + access, 'Accept': 'application/json',
                                              **({'Content-Type': kind} if kind else {}), **({'If-Match': match} if match else {})})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            if raw:
                body = response.read(limit + 1 if limit else -1)
                if limit and len(body) > limit:
                    raise BrokerError('response_too_large')
                return body
            return json.loads(response.read() or b'{}')
    except urllib.error.HTTPError as error:
        try:
            said = error.read(65536).decode('utf-8', 'replace') if error.code in (400, 403, 429) else ''
        except Exception:  # noqa: BLE001 - only a label is wanted; without one the status still says it
            said = ''
        error.close()
        if error.code in (404, 410):
            google_url(error.geturl())  # a redirect target's refusal is not Google's answer for the file
        raise BrokerError(method.split('.')[0], error.code, retry_after(error), error_reason(said)) from None
    except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
        raise BrokerError('timeout') from None
    except ValueError:
        raise BrokerError('invalid_json') from None
