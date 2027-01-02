"""Outlook mail and calendar (Microsoft 365 and Outlook.com) through Microsoft Graph.

Two ways to get a token, per account ("transport"):
- "broker": a service you run holds the Microsoft app and its secret (a hosted control plane, for example). The refresh
  token stays on this machine (machine/sources/mail_grants.py); it asks the broker for a short-lived access token for one account and
  one scope, sending the refresh token along and keeping the rotated one the broker passes back, like machine/sources/google_api.py:

    "microsoft_broker": {"url": "https://app.example.com/api/microsoft/token"},
    "credentials": {"microsoft-broker": "~/.local/share/personal-assistant/google-broker"}

  The service that connects a broker account sets its "connected_at" (an ISO time) on each connect.

- "graph": your own Entra app registration (public client flows on) and a device-code sign-in
  (`assistant connect outlook`). The refresh token stays in a mode-600 file named by the account's "credential":

    "microsoft_graph": {"client_id": "<your app's client ID>", "tenant": "common"}

Scopes are delegated only: User.Read, Mail.Read (or Mail.ReadWrite), Mail.Send, Calendars.Read. Mail.ReadWrite and
Mail.Send come together, for sending what the owner approves and snoozing that thread; reading needs neither.

Only the Graph calls below can be made; anything else is refused here, before a token is asked for. Errors carry a
category and an HTTP status, never content. Message IDs are immutable (Prefer: IdType="ImmutableId"), so a message
keeps its ID when it moves between folders.

The rest of the app speaks Gmail's shapes. `gmail_call` answers the handful of Gmail reads it makes (profile, message
list and history, a message in "full" format, the send-as signature) from Graph, so an Outlook mailbox flows through
the same sync, cards, drafts and attachments as a Gmail one."""
from __future__ import annotations

import base64
import contextlib
import datetime as dt
import email.errors
import email.header
import email.headerregistry
import email.parser
import email.policy
import email.utils
import hashlib
import logging
import http.client
import itertools
import portable
import json
from machine.sources import mail_grants
import os
import random
import re
import threading
import time
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

LOG = logging.getLogger('personal-assistant')
GRAPH = 'https://graph.microsoft.com/v1.0'
LOGIN = 'https://login.microsoftonline.com'
SCOPES_READ = ('User.Read', 'Mail.Read', 'Calendars.Read')
SCOPES_SEND = ('Mail.ReadWrite', 'Mail.Send')
# An ask for the scope on the left is answered by any one on the right.
ANSWERS = {'User.Read': {'User.Read'}, 'Tasks.ReadWrite': {'Tasks.ReadWrite'}, 'Mail.Read': {'Mail.Read', 'Mail.ReadWrite'}, 'Mail.ReadWrite': {'Mail.ReadWrite'},
           'Mail.Send': {'Mail.Send'}, 'Calendars.Read': {'Calendars.Read', 'Calendars.ReadWrite'},
           'Files.Read.All': {'Files.Read.All', 'Files.ReadWrite.All'}, 'Files.ReadWrite.All': {'Files.ReadWrite.All'},
           # Teams (connectors/teams.py): reads, and a chat reply the owner approved (ChatMessage.Send)
           'Chat.Read': {'Chat.Read', 'Chat.ReadWrite'}, 'Team.ReadBasic.All': {'Team.ReadBasic.All'},
           'ChatMessage.Send': {'ChatMessage.Send'},
           'Channel.ReadBasic.All': {'Channel.ReadBasic.All'}, 'ChannelMessage.Read.All': {'ChannelMessage.Read.All'},
           'OnlineMeetings.Read': {'OnlineMeetings.Read', 'OnlineMeetings.ReadWrite'},
           'OnlineMeetingTranscript.Read.All': {'OnlineMeetingTranscript.Read.All'},
           'OnlineMeetingAiInsight.Read.All': {'OnlineMeetingAiInsight.Read.All'},
           # People's photos (machine/people/ms_photos.py), asked with Outlook's consent and optional there
           'User.ReadBasic.All': {'User.ReadBasic.All', 'User.Read.All'}, 'Contacts.Read': {'Contacts.Read', 'Contacts.ReadWrite'}}

# name -> (verb, path, scope)
READ = {
    'me': ('GET', '/me', 'User.Read'),
    'todo.lists': ('GET', '/me/todo/lists', 'Tasks.ReadWrite'),
    'todo.delta': ('GET', '/me/todo/lists/{id}/tasks/delta', 'Tasks.ReadWrite'),
    'todo.tasks.get': ('GET', '/me/todo/lists/{id}/tasks/{task}', 'Tasks.ReadWrite'),  # a copy's notes, whole, before a move
    'messages.list': ('GET', '/me/messages', 'Mail.Read'),
    'messages.get': ('GET', '/me/messages/{id}', 'Mail.Read'),
    'messages.mime': ('GET', '/me/messages/{id}/$value', 'Mail.Read'),
    'attachments.list': ('GET', '/me/messages/{id}/attachments', 'Mail.Read'),
    'attachments.value': ('GET', '/me/messages/{id}/attachments/{attachment}/$value', 'Mail.Read'),
    'folders.get': ('GET', '/me/mailFolders/{id}', 'Mail.Read'),
    'folders.list': ('GET', '/me/mailFolders', 'Mail.Read'),
    'folders.messages': ('GET', '/me/mailFolders/{id}/messages', 'Mail.Read'),
    'calendar.get': ('GET', '/me/calendar', 'Calendars.Read'),
    'calendars.get': ('GET', '/me/calendars/{id}', 'Calendars.Read'),
    'calendars.list': ('GET', '/me/calendars', 'Calendars.Read'),  # to find Outlook's Birthdays calendar (machine/app/birthdays.py)
    'calendar.delta': ('GET', '/me/calendarView/delta', 'Calendars.Read'),
    'calendars.view': ('GET', '/me/calendars/{id}/calendarView', 'Calendars.Read'),
    'calendars.delta': ('GET', '/me/calendars/{id}/calendarView/delta', 'Calendars.Read'),
    'events.get': ('GET', '/me/events/{id}', 'Calendars.Read'),  # a recurring series' master (series_masters)
    'calendars.events.get': ('GET', '/me/calendars/{id}/events/{event}', 'Calendars.Read'),
    # Word, OneDrive and SharePoint documents (connectors/docs.py), with Files.Read.All from its own Connect consent
    'drive.get': ('GET', '/me/drive', 'Files.Read.All'),
    'drive.delta': ('GET', '/me/drive/root/delta', 'Files.Read.All'),
    'drive.shared': ('GET', '/me/drive/sharedWithMe', 'Files.Read.All'),
    'drives.item': ('GET', '/drives/{drive}/items/{id}', 'Files.Read.All'),
    'drive.root.item': ('GET', '/me/drive/root:/{name}', 'Files.Read.All'),
    'drive.search': ('GET', "/me/drive/root/search(q='{q}')", 'Files.Read.All'),  # Find a doc, for a to-do (Can do things)
    # Microsoft Teams (connectors/teams.py), each scope from its own Connect consent, never Outlook's: chats with Chat.Read;
    # channels, transcripts and Copilot's meeting notes with the admin's OK. Its one write is a chat reply (WRITE).
    'teams.chats': ('GET', '/chats', 'Chat.Read'),
    'teams.chat': ('GET', '/chats/{chat}', 'Chat.Read'),
    'teams.chat.members': ('GET', '/chats/{chat}/members', 'Chat.Read'),
    'teams.chat.messages': ('GET', '/chats/{chat}/messages', 'Chat.Read'),
    'teams.joined': ('GET', '/me/joinedTeams', 'Team.ReadBasic.All'),
    'teams.channels': ('GET', '/teams/{team}/channels', 'Channel.ReadBasic.All'),
    'teams.channel.messages': ('GET', '/teams/{team}/channels/{channel}/messages', 'ChannelMessage.Read.All'),
    'teams.meetings': ('GET', '/me/onlineMeetings', 'OnlineMeetings.Read'),
    'teams.transcripts': ('GET', '/me/onlineMeetings/{meeting}/transcripts', 'OnlineMeetingTranscript.Read.All'),
    'teams.transcript.content': ('GET', '/me/onlineMeetings/{meeting}/transcripts/{transcript}/content', 'OnlineMeetingTranscript.Read.All'),
    'teams.insights': ('GET', '/copilot/users/{user}/onlineMeetings/{meeting}/aiInsights', 'OnlineMeetingAiInsight.Read.All'),
    'teams.insight': ('GET', '/copilot/users/{user}/onlineMeetings/{meeting}/aiInsights/{insight}', 'OnlineMeetingAiInsight.Read.All'),
    # People's photos (machine/people/ms_photos.py): a colleague's small photo by address, the owner's Outlook contacts and theirs
    'organization': ('GET', '/organization', 'User.Read'),  # the tenant's verified domains: who counts as a colleague
    'users.photo': ('GET', '/users/{user}/photos/{size}/$value', 'User.ReadBasic.All'),
    'contacts.list': ('GET', '/me/contacts', 'Contacts.Read'),
    'contacts.photo': ('GET', '/me/contacts/{id}/photo/$value', 'Contacts.Read'),
}
WRITE = {
    'messages.create': ('POST', '/me/messages', 'Mail.ReadWrite'),        # a draft from MIME (never sent by itself)
    'messages.send': ('POST', '/me/messages/{id}/send', 'Mail.Send'),
    'messages.createReply': ('POST', '/me/messages/{id}/createReply', 'Mail.ReadWrite'),  # a reply draft in its conversation
    'messages.attachments.add': ('POST', '/me/messages/{id}/attachments', 'Mail.ReadWrite'),  # a file on that draft
    # A bigger file on that draft: Graph answers with an address for its bytes (upload)
    'messages.attachments.session': ('POST', '/me/messages/{id}/attachments/createUploadSession', 'Mail.ReadWrite'),
    'messages.delete': ('DELETE', '/me/messages/{id}', 'Mail.ReadWrite'),  # only that draft, when it can't be filled
    'sendMail': ('POST', '/me/sendMail', 'Mail.Send'),
    'folders.create': ('POST', '/me/mailFolders', 'Mail.ReadWrite'),
    'messages.move': ('POST', '/me/messages/{id}/move', 'Mail.ReadWrite'),
    'messages.update': ('PATCH', '/me/messages/{id}', 'Mail.ReadWrite'),
    # An owner-approved doc write (machine/sending/doc_writes.py through connectors/docs.py Writer), with Files.ReadWrite.All from Allow
    # edits: a Word file's new content with If-Match on the eTag read right before, or a new .docx in the OneDrive root
    'drives.item.content': ('PUT', '/drives/{drive}/items/{id}/content', 'Files.ReadWrite.All'),
    'drive.root.upload': ('PUT', '/me/drive/root:/{name}:/content', 'Files.ReadWrite.All'),
    # An owner-approved Teams reply (teams_send.TeamsTransport) in the 1:1, group or meeting chat its to-do came from,
    # with ChatMessage.Send from Teams' own consent. Never a channel post: that would need ChannelMessage.Send.
    'teams.chat.send': ('POST', '/chats/{chat}/messages', 'ChatMessage.Send'),
    'teams.chat.react': ('POST', '/chats/{chat}/messages/{id}/setReaction', 'ChatMessage.Send'),
    'teams.chat.unreact': ('POST', '/chats/{chat}/messages/{id}/unsetReaction', 'ChatMessage.Send'),
    # Microsoft To Do outbound (connectors/ms_todo.py), with Tasks.ReadWrite from To Do's own consent
    'todo.lists.create': ('POST', '/me/todo/lists', 'Tasks.ReadWrite'),
    'todo.tasks.create': ('POST', '/me/todo/lists/{id}/tasks', 'Tasks.ReadWrite'),
    'todo.tasks.update': ('PATCH', '/me/todo/lists/{id}/tasks/{task}', 'Tasks.ReadWrite'),
    'todo.lists.update': ('PATCH', '/me/todo/lists/{id}', 'Tasks.ReadWrite'),  # its list from before, renamed once
    # only a copy The Machine made, moving to its other list (To Do has no move); never an owner's task
    'todo.tasks.delete': ('DELETE', '/me/todo/lists/{id}/tasks/{task}', 'Tasks.ReadWrite'),
    # New-mail notices for the inbox at the control plane's address (machine/fleet/mail_wake.py): no content, only a wake. Mail.Read
    # is what Graph asks for them; a write here only because a subscription is made, renewed or deleted
    'subscriptions.create': ('POST', '/subscriptions', 'Mail.Read'),
    'subscriptions.update': ('PATCH', '/subscriptions/{id}', 'Mail.Read'),
    'subscriptions.delete': ('DELETE', '/subscriptions/{id}', 'Mail.Read'),
}
LINK_HOSTS = ('outlook.office.com', 'outlook.office365.com', 'outlook.live.com')
# Right after connecting, Microsoft can refuse a fresh sign-in for a few minutes while it takes the new permissions:
# within this window a broker account's refused sign-in is retried with backoff (each wait as long as the account's age) before it
# counts as expired.
SETTLE_SECONDS = 900
UPLOAD_PIECE = 3 * 1024 * 1024  # bytes per request of an upload session: Microsoft says to stay within 4 MB
MAX_RESPONSE = 40_000_000  # Never save an oversized response as a successful partial file.
_tokens: dict = {}
_folders: dict = {}
# A mailbox's own address, as /me answered it, per connection: the sync checks it before every round, and /me can fail for
# hours while the mailbox itself reads fine. Asked again after this long, and at once on a reconnect (a new connection key).
# The sync keeps it with the mailbox's checkpoint (checked_identity, restore_identity), so a restart keeps it too.
IDENTITY_SECONDS = 6 * 3600
_identities: dict = {}
_lock = threading.Lock()
# Graph can fail a share of one mailbox's reads (5xx, or no answer) for hours and serve each of them on another try.
# Inside a sync round's budget() a read is tried up to READ_TRIES times, with a short jittered wait (Graph's own
# Retry-After when that is short), never past the round's deadline. Outside one, and for every write, a call is tried
# once as before: a send is never repeated, and someone waiting on a screen gets the answer at once. Every background
# round of Graph reads opens one: mail and calendar sync, Teams, Outlook photos and contacts, Outlook birthdays.
ROUND_SECONDS = 240  # a round's time for Graph, its reads' retries included
READ_TRIES = 3
RETRY_STATUSES = (500, 502, 503, 504)
RETRY_WAIT_MAX = 10  # a longer Retry-After goes to the sync, which waits it out between rounds
_round = threading.local()


@contextlib.contextmanager
def budget(seconds):
    """A sync round's time for Graph on this thread: reads retry inside it (call), and left() says what remains."""
    previous = getattr(_round, 'deadline', None)
    _round.deadline = time.monotonic() + seconds
    try:
        yield
    finally:
        _round.deadline = previous


def left():
    """Seconds left in this thread's budget(), or None outside one."""
    deadline = getattr(_round, 'deadline', None)
    return None if deadline is None else deadline - time.monotonic()


def _pause(seconds):
    time.sleep(seconds)


def _again(status, headers, failed):
    """How long to wait before trying a read once more after its `failed`th failure (status None: no answer), or None."""
    remaining = left()
    if remaining is None or failed >= READ_TRIES or (status is not None and status not in RETRY_STATUSES and status != 429):
        return None
    try:
        asked = float((headers or {}).get('Retry-After')) if status else None
    except (TypeError, ValueError):
        asked = None
    if status == 429 and asked is None:
        return None
    wait = asked if asked is not None else random.uniform(0.5, 1.5) * 2 ** (failed - 1)
    return wait if wait <= RETRY_WAIT_MAX and wait < remaining else None


class GraphError(Exception):
    """A content-free failure: `status` is Graph's, the broker's or the sign-in's HTTP status, None when unreachable.
    `route` is the call that failed as its path template (/me/messages/{id}/$value), never an id: set by call()."""

    def __init__(self, category, status=None, retry_after=None, route=None, said=None):
        super().__init__(category)
        self.category, self.status, self.retry_after, self.route = category, status, retry_after, route
        self.said = said  # Graph's own (code, message) for a refused call, for the log (_graph_said): never content


def _graph_said(error):
    """Graph's error code and message from a refused call's body, for the log: quoted values and addresses masked, so a
    message that echoes something sent (a title, an address) doesn't carry it. None when the body says neither."""
    found = _error_code(error)
    if not isinstance(found, dict):
        return None
    code = str(found.get('code') or '')
    message = re.sub(r'\S+@\S+', '<address>', re.sub(r"'[^']*'|\"[^\"]*\"", '<value>', str(found.get('message') or '')))
    return (code if re.fullmatch(r'[\w.]{1,64}', code) else '?', ' '.join(message.split())[:200]) if code or message else None


def _post_json(url, payload, headers, timeout=20):
    request = urllib.request.Request(url, data=json.dumps(payload).encode(), method='POST',
                                     headers={**headers, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read(200_000))


def _post_form(url, form, timeout=30):
    request = urllib.request.Request(url, data=urllib.parse.urlencode(form).encode(), method='POST',
                                     headers={'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'application/json'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read(200_000))


def _error_body(error):
    try:
        body = json.loads(error.read(20_000) or b'{}')
    except (ValueError, OSError, AttributeError):
        return {}
    finally:
        error.close()
    return body if isinstance(body, dict) else {}


def _error_code(error):
    return _error_body(error).get('error')


# Microsoft's error codes (AADSTS...) for an organization's own rules keeping the app out: Conditional Access, a device
# or place it wants, an app its admin turned off or lets only some people use. The same list as the token broker's.
COMPANY_RULES = frozenset({50005, 50105, 50131, 53000, 53001, 53002, 53003, 53011, 530032, 530034, 530035, 7000112})
BLOCKED_RETRY = 900  # seconds: connecting again can't help, so it only looks whether the admin allows it by now


def _by_company_rules(body):
    codes = body.get('error_codes')
    return isinstance(codes, list) and any(code in COMPANY_RULES for code in codes if isinstance(code, int))


# ------------------------------------------------------------------------------------------- tokens

def _broker(config, credential, payload, timeout=20):
    url = (config.get('microsoft_broker') or {}).get('url')
    if not url:
        raise GraphError('microsoft_broker_not_configured')
    try:
        return _post_json(url, payload, {'Authorization': 'Bearer ' + credential(config, 'microsoft-broker')}, timeout)
    except urllib.error.HTTPError as error:
        reply = _error_body(error)
        if reply.get('reason') == 'company_rules':
            raise GraphError('microsoft_signin_blocked', retry_after=BLOCKED_RETRY) from None
        if mail_grants.ended(error.code, reply):
            raise GraphError('outlook:microsoft_signin_expired', 401, retry_after=mail_grants.ENDED_RETRY) from None
        if error.code == 401:  # the broker didn't know this Machine just now: not the owner's sign-in, tried again
            raise GraphError('microsoft_broker_unreachable') from None
        if error.code in (429, 503):  # the broker says when to ask again (a grant Microsoft is still settling, say)
            raise GraphError('microsoft_broker_busy', error.code, retry_after=_retry_after(error.headers)) from None
        raise GraphError('microsoft_scope_not_granted' if error.code == 403 else 'microsoft_broker', error.code) from None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, http.client.HTTPException):
        raise GraphError('microsoft_broker_unreachable') from None


def _from_broker(config, credential, account, scope):
    """An access token through the broker, sending the sign-in kept here (machine/sources/mail_grants.py) and keeping the rotated one."""
    try:
        kept = mail_grants.get(config, 'microsoft', account['email'])
    except mail_grants.GrantError:
        raise GraphError('microsoft_signin_unreadable') from None
    answer = _broker(config, credential, {'email': account['email'], 'scope': scope, **({'refresh_token': kept} if kept else {})})
    if kept and answer.get('refresh_token') and answer['refresh_token'] != kept:  # Microsoft rotates them: keep the newest
        mail_grants.rotate(config, 'microsoft', account['email'], kept, answer['refresh_token'])
    return answer


def _retry_after(headers):
    try:
        return max(15, min(900, int((headers or {}).get('Retry-After') or 60)))
    except (TypeError, ValueError):
        return 60


def connected_age(config, account):
    """Seconds since a broker account was (re)connected (its "connected_at"); None when unknown."""
    import timeutil
    try:
        stamp = account.get('connected_at') if account.get('transport') == 'broker' else None
        return timeutil.clock().timestamp() - dt.datetime.fromisoformat(stamp).timestamp() if stamp else None
    except (TypeError, ValueError):
        return None


def connected_since(config, account, since):
    """True when the account was connected again after `since` (an ISO time): its own-app sign-in written again, or
    the broker account connected again."""
    import timeutil
    try:
        when = (credential_path(config, account).stat().st_mtime if account.get('transport') == 'graph'
                else timeutil.clock().timestamp() - connected_age(config, account))
        return when > dt.datetime.fromisoformat(since).timestamp()
    except (OSError, TypeError, ValueError, GraphError):
        return False


def credential_path(config, account):
    name = account.get('credential') or credential_name(account.get('email', ''))
    path = (config.get('credentials') or {}).get(name)
    if not path:
        raise GraphError('outlook:not_signed_in')
    return Path(path).expanduser()


def credential_name(email):
    return 'microsoft-' + ''.join(c if c.isalnum() else '-' for c in email.lower()).strip('-')


def _saved(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        raise GraphError('outlook:not_signed_in') from None


def save_signin(path, refresh_token, scopes):
    """Write the sign-in (mode 600, atomically): the refresh token and the scopes Microsoft granted."""
    path = Path(path).expanduser()
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with open(str(path) + '.lock', 'a') as lock:
        portable.lock(lock)
        _write_signin(path, refresh_token, scopes)


def _write_signin(path, refresh_token, scopes):
    """Atomic write while the caller holds the credential lock (including owner reconnects)."""
    fd, temp = tempfile.mkstemp(prefix=path.name + '.', suffix='.tmp', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as handle:
            json.dump({'refresh_token': refresh_token, 'scopes': sorted(scopes)}, handle)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def short_scopes(text):
    """Graph's short scope names from a token answer's space-separated, full-URL ones."""
    return {s.rsplit('/', 1)[-1] for s in str(text or '').split() if s.startswith('https://graph.microsoft.com/') or s in ANSWERS}


def _direct(config, account, scope):
    """An access token from the owner's own app registration, renewing the stored refresh token (Microsoft rotates
    it: the new one replaces the old, under a lock, so two readers never race)."""
    app = config.get('microsoft_graph') or {}
    if not app.get('client_id'):
        raise GraphError('microsoft_graph_not_configured')
    path = credential_path(config, account)
    with open(str(path) + '.lock', 'a') as lock:
        portable.lock(lock)
        saved = _saved(path)
        granted = set(saved.get('scopes') or [])
        if not ANSWERS.get(scope, {scope}) & granted:
            raise GraphError('microsoft_scope_not_granted', 403)
        try:
            answer = _post_form(f"{LOGIN}/{urllib.parse.quote(app.get('tenant') or 'common')}/oauth2/v2.0/token", {
                'client_id': app['client_id'], 'grant_type': 'refresh_token', 'refresh_token': saved.get('refresh_token', ''),
                'scope': ' '.join('https://graph.microsoft.com/' + s for s in sorted(granted)) + ' offline_access'})
        except urllib.error.HTTPError as error:
            body = _error_body(error)
            if _by_company_rules(body):
                raise GraphError('microsoft_signin_blocked', retry_after=BLOCKED_RETRY) from None
            if body.get('error') in ('invalid_grant', 'interaction_required'):
                raise GraphError('outlook:microsoft_signin_expired', error.code, retry_after=3600) from None
            raise GraphError('microsoft_signin', error.code) from None
        except (urllib.error.URLError, TimeoutError, OSError, ValueError, http.client.HTTPException):
            raise GraphError('microsoft_signin_unreachable') from None
        if answer.get('refresh_token') and answer['refresh_token'] != saved.get('refresh_token'):
            _write_signin(path, answer['refresh_token'], short_scopes(answer.get('scope')) or granted)
    return answer, granted


def scopes(config, credential, account):
    """The scopes the owner granted this account."""
    return grant(config, credential, account)[0]


def grant(config, credential, account):
    """(granted scopes, offered scopes): what the owner granted this account, and what connecting it again would add
    now (a broker's `offered`, like the photo scopes for an account connected before them; never for an own app)."""
    if account.get('transport') == 'broker':
        answer = _broker(config, credential, {'email': account['email']})
        return set(answer.get('scopes') or []), {s for s in answer.get('offered') or [] if isinstance(s, str)}
    return _own_scopes(config, account), set()


def _own_scopes(config, account):
    if account.get('transport') == 'graph':
        return set(_saved(credential_path(config, account)).get('scopes') or [])
    raise GraphError('unsupported_transport')


def _connection_key(config, account):
    """Cache only within one account connection, including reconnects and rotated credential files."""
    transport = account.get('transport')
    name = 'microsoft-broker' if transport == 'broker' else account.get('credential') or credential_name(account['email'])
    path = str((config.get('credentials') or {}).get(name) or '')
    try:
        stat = Path(path).expanduser().stat()
        version = (stat.st_dev, stat.st_ino, stat.st_mtime_ns, stat.st_size)
    except OSError:
        version = None
    app = config.get('microsoft_graph') or {}
    return (account.get('id'), account['email'].lower(), transport, account.get('connected_at'), path, version,
            (config.get('microsoft_broker') or {}).get('url'), app.get('client_id'), app.get('tenant'))


def token(config, credential, account, scope, fresh=False):
    key, sign = (_connection_key(config, account), scope), mail_grants.mark(config, 'microsoft', account['email'])
    with _lock:
        hit = _tokens.get(key)
        if hit and not fresh and hit[1] > time.monotonic() and sign in (None, hit[2]):  # not one from before the owner signed in again
            return hit[0]
    try:
        if account.get('transport') == 'broker':
            answer = _from_broker(config, credential, account, scope)
        elif account.get('transport') == 'graph':
            answer, _ = _direct(config, account, scope)
        else:
            raise GraphError('unsupported_transport')
    except GraphError as error:
        age = connected_age(config, account) if 'microsoft_signin_expired' in error.category else None
        if age is not None and age < SETTLE_SECONDS:
            raise GraphError('outlook:microsoft_signin_pending', error.status, retry_after=max(30, int(age))) from None
        raise
    if not answer.get('access_token'):
        raise GraphError('microsoft_broker')
    with _lock:
        key = (_connection_key(config, account), scope)  # refresh may have rotated the credential file
        _tokens[key] = (answer['access_token'], time.monotonic() + max(0, int(answer.get('expires_in') or 0) - 120), sign)
    return answer['access_token']


# ------------------------------------------------------------------------------------------- calls

def url_for(method, params, write=False):
    known = (WRITE if write else READ).get(method)
    if not known:
        raise GraphError('unsupported_graph_method')
    verb, template, scope = known
    rest = dict(params or {})
    path = template
    for name in [part.split('}')[0] for part in template.split('{')[1:]]:
        if name not in rest:
            raise GraphError('missing_graph_parameter')
        path = path.replace('{' + name + '}', urllib.parse.quote(str(rest.pop(name)), safe=''))
    link = rest.pop('$link', None)
    if link:
        # A next or delta link Graph gave for this same call: only its query is new.
        parts = urllib.parse.urlsplit(str(link))
        # compared decoded: Graph writes a Teams chat id (19:...@thread.v2) in its links as is, this module quotes it
        if parts.scheme != 'https' or parts.netloc != 'graph.microsoft.com' or \
                urllib.parse.unquote(parts.path) != urllib.parse.unquote('/v1.0' + path):
            raise GraphError('unexpected_graph_link')
        return verb, scope, str(link)
    query = urllib.parse.urlencode({k: (str(v).lower() if isinstance(v, bool) else v) for k, v in rest.items()}, doseq=True)
    return verb, scope, GRAPH + path + ('?' + query if query else '')


def call(config, credential, account, method, params=None, body=None, write=False, raw=False, content_type=None,
         headers=None, timeout=60):
    """One Graph call as the account's owner: the parsed JSON answer ({} when empty), or bytes with raw=True.
    `body` is JSON, or bytes sent as `content_type`."""
    verb, scope, url = url_for(method, params, write)
    # which call failed, for the sync log: an outage fails every call, one message Graph can't serve fails its own
    route = (WRITE if write else READ)[method][1]
    if isinstance(body, (bytes, bytearray)):
        data, kind = bytes(body), content_type or 'application/octet-stream'
    elif body is not None:
        data, kind = json.dumps(body).encode(), 'application/json'
    else:
        data, kind = None, None
    refreshed, failed = False, 0
    while True:
        access = token(config, credential, account, scope, fresh=refreshed)
        request = urllib.request.Request(url, method=verb, data=data, headers={
            'Authorization': 'Bearer ' + access, 'Accept': '*/*' if raw else 'application/json',
            'Prefer': 'IdType="ImmutableId"' + ''.join(', ' + h for h in (headers or {}).get('Prefer', [])),
            **({'If-Match': str(headers['If-Match'])} if (headers or {}).get('If-Match') else {}),
            **({'Content-Type': kind} if kind else {})})
        remaining = left()
        try:
            # inside a round's budget a read never waits much past it
            with urllib.request.urlopen(request, timeout=timeout if remaining is None else max(5, min(timeout, remaining))) as response:
                payload = response.read(MAX_RESPONSE + 1)
                if len(payload) > MAX_RESPONSE:
                    raise GraphError('response_too_large')
                return payload if raw else json.loads(payload or b'{}')
        except urllib.error.HTTPError as error:
            said = _graph_said(error)  # reads and closes it
            if error.code == 401 and not refreshed and not write:
                refreshed = True
                continue  # the access token expired early: one fresh one, for reads only
            failed += 1
            wait = None if write else _again(error.code, error.headers, failed)
            if wait is not None:
                _pause(wait)
                continue
            raise GraphError('outlook', error.code, retry_after=_retry_after(error.headers) if error.code in (429, 503) else None,
                             route=route, said=said) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            failed += 1
            wait = None if write else _again(None, None, failed)
            if wait is not None:
                _pause(wait)
                continue
            raise GraphError('timeout', route=route) from None
        except ValueError:
            raise GraphError('invalid_json') from None


def upload(address, data, timeout=120):
    """A file's bytes to its upload session (messages.attachments.session), in order. The address carries its own
    permission: no access token goes along."""
    if not str(address).startswith('https://'):
        raise GraphError('unexpected_graph_link')
    route = 'attachments.upload'
    for start in range(0, len(data), UPLOAD_PIECE):
        piece = data[start:start + UPLOAD_PIECE]
        request = urllib.request.Request(address, method='PUT', data=piece, headers={
            'Content-Type': 'application/octet-stream', 'Content-Range': f'bytes {start}-{start + len(piece) - 1}/{len(data)}'})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                response.read(MAX_RESPONSE)
        except urllib.error.HTTPError as error:
            raise GraphError('outlook', error.code, route=route, said=_graph_said(error)) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise GraphError('timeout', route=route) from None


def organization_id(access_token):
    """The organization (tenant) an account belongs to, or None: asked of Graph with the User.Read it already has, for a
    hint only (Work or Personal at sign-in, onboarding.organization_of). Never read from the access token, which
    Microsoft may change or encrypt. A personal account has none: Graph refuses the question."""
    request = urllib.request.Request(GRAPH + '/organization?$select=id',
                                     headers={'Authorization': 'Bearer ' + access_token, 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            tid = str(json.loads(response.read(200_000))['value'][0]['id']).lower()
    except urllib.error.HTTPError as error:
        error.close()
        return None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, LookupError, TypeError, http.client.HTTPException):
        return None
    return tid if re.fullmatch(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', tid) else None


def identity(me):
    """The mailbox address of a /me answer: `mail`, else the sign-in name (personal accounts often have no `mail`)."""
    return str(me.get('mail') or me.get('userPrincipalName') or '').lower()


def _fingerprint(key):
    """A connection key as a short hash: it names the connection (and its credential file's version), never a secret."""
    return hashlib.sha256(repr(key).encode()).hexdigest()[:24]


def checked_identity(config, account):
    """The address /me gave for this connection and until when it holds, for the sync to keep with its checkpoint
    ({key, address, until}), so a restart during a /me outage reads on. None when not checked or no longer valid."""
    import timeutil
    key = _connection_key(config, account)
    with _lock:
        known = _identities.get(key)
    if not known or known[1] <= timeutil.clock():
        return None
    return {'key': _fingerprint(key), 'address': known[0], 'until': known[1].isoformat()}


def restore_identity(config, account, saved):
    """A checkpoint's checked address (checked_identity) back in the cache after a restart: only for this same connection
    (a reconnect, a changed credential or another address is another key), only while it still holds, never longer."""
    import timeutil
    if not isinstance(saved, dict) or not saved.get('address') or not isinstance(saved.get('until'), str):
        return
    key = _connection_key(config, account)
    try:
        until = dt.datetime.fromisoformat(saved['until'])
    except ValueError:
        return
    now = timeutil.clock()
    if saved.get('key') != _fingerprint(key) or until.tzinfo is None or not now < until <= now + dt.timedelta(seconds=IDENTITY_SECONDS):
        return
    with _lock:
        _identities.setdefault(key, (str(saved['address']), until))


def folders(config, credential, account):
    """The well-known folders' IDs for this mailbox, looked up once per run."""
    key = _connection_key(config, account)
    with _lock:
        if key in _folders:
            return _folders[key]
    found = {}
    for name in ('inbox', 'sentitems', 'drafts', 'deleteditems', 'junkemail', 'outbox'):
        try:
            found[name] = call(config, credential, account, 'folders.get', {'id': name, '$select': 'id'}).get('id')
        except GraphError as error:
            if error.status != 404:
                raise
    with _lock:
        _folders[_connection_key(config, account)] = found
    return found


CONSUMER_TENANT = '9188040d-6c67-4c5b-b112-36a304b66dad'  # Microsoft's own tenant for Outlook.com accounts


def personal(account):
    """An Outlook.com account (not Microsoft 365): the consumer tenant when known, else a consumer domain such as
    outlook.com, hotmail.co.uk or live.be."""
    if account.get('tenant_id'):
        return account['tenant_id'] == CONSUMER_TENANT
    domain = str(account.get('email') or '').lower().rsplit('@', 1)[-1]
    return bool(re.fullmatch(r'(outlook|hotmail|live|msn|passport)\.[a-z]{2,3}(\.[a-z]{2})?', domain))


def open_link(account, message_id, link=None):
    """Where the owner opens one message: its own webLink, else Outlook on the web's read deeplink."""
    if web_link(link):
        return link
    base = 'https://outlook.live.com/mail/0/deeplink/read/' if personal(account) else 'https://outlook.office.com/mail/deeplink/read/'
    return base + urllib.parse.quote(str(message_id), safe='')


def web_link(url):
    parts = urllib.parse.urlsplit(str(url or ''))
    return url if parts.scheme == 'https' and parts.hostname in LINK_HOSTS else None


def attachments(config, credential, account, message_id):
    """A message's attachments: files can be saved; links to cloud files and attached emails or events can't."""
    params = {'id': message_id, '$select': 'id,name,contentType,size,isInline'}
    kinds = {'#microsoft.graph.fileAttachment': 'file', '#microsoft.graph.itemAttachment': 'item', '#microsoft.graph.referenceAttachment': 'link'}
    found = []
    seen = set()
    while True:
        page = call(config, credential, account, 'attachments.list', params)
        found.extend({'id': a.get('id'), 'name': str(a.get('name') or 'attachment')[:200], 'mime': str(a.get('contentType') or 'application/octet-stream')[:100],
                      'size': int(a.get('size') or 0), 'inline': bool(a.get('isInline')), 'kind': kinds.get(a.get('@odata.type'), 'file')}
                     for a in page.get('value', []))
        link = page.get('@odata.nextLink')
        if not link:
            return found
        if link in seen:
            raise GraphError('repeated_graph_page')
        seen.add(link)
        params = {'id': message_id, '$link': link}


def sent_bodies(config, credential, account, count=10):
    """The HTML of the last sent messages, without what they quote (uniqueBody) where Graph has it."""
    page = call(config, credential, account, 'folders.messages', {'id': 'sentitems', '$top': count, '$orderby': 'sentDateTime desc',
                                                                  '$select': 'uniqueBody,body'})
    out = []
    for message in page.get('value', []):
        part = message.get('uniqueBody') or message.get('body') or {}
        if part.get('contentType', 'html').lower() == 'html' and part.get('content'):
            out.append(part['content'])
    return out


def attachment(config, credential, account, message_id, attachment_id):
    """One file attachment's bytes (raw $value); over MAX_RESPONSE is an explicit failure, never a partial file."""
    return call(config, credential, account, 'attachments.value', {'id': message_id, 'attachment': attachment_id}, raw=True, timeout=120)


# ------------------------------------------------------------------------------------------- Gmail shapes

MESSAGE_FIELDS = 'id,conversationId,internetMessageId,parentFolderId,isRead,isDraft,receivedDateTime,lastModifiedDateTime,bodyPreview,webLink,inferenceClassification'
MAIL_LIST_FIELDS = MESSAGE_FIELDS.replace('bodyPreview,', '')
# a message too large to read whole (_large_payload)
LARGE_FIELDS = 'subject,from,sender,toRecipients,ccRecipients,bccRecipients,replyTo,sentDateTime,internetMessageId,internetMessageHeaders,body'


def _stamp(value, zone=None):
    """Graph's ISO time (up to seven fraction digits, maybe Z, maybe naive in `zone`) as an aware datetime."""
    text = str(value or '').strip()
    if text.endswith('Z'):
        text = text[:-1] + '+00:00'
    match = re.match(r'^(.*?T\d\d:\d\d(?::\d\d)?)(\.\d+)?(.*)$', text)
    if match:
        text = match[1] + (match[2][:7] if match[2] else '') + match[3]
    stamp = dt.datetime.fromisoformat(text)
    if stamp.tzinfo:
        return stamp
    try:
        return stamp.replace(tzinfo=ZoneInfo(zone) if zone and zone != 'UTC' else dt.timezone.utc)
    except (ZoneInfoNotFoundError, ValueError):
        return stamp.replace(tzinfo=dt.timezone.utc)  # a Windows zone name: Prefer asked for UTC, so this is rare


def _iso(stamp):
    return stamp.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _mail_stamp(value):
    """A sortable UTC cursor, retaining Graph's full timestamp precision for the inclusive boundary and equality filter."""
    fraction = re.search(r'\.([0-9]{1,7})', str(value))
    tail = fraction[1].rstrip('0') if fraction else ''
    return _iso(_stamp(value))[:-1] + ('.' + tail if tail else '') + 'Z'


def _mail_time_page(config, credential, account, field, start, limit, tie):
    """Seek by time. If a page can't advance the cursor, page only within that timestamp before stepping past it."""
    if tie and tie not in ('same', 'after'):
        page = call(config, credential, account, 'messages.list', {'$link': tie})
    else:
        op = 'eq' if tie == 'same' else 'gt' if tie == 'after' else 'ge'
        page = call(config, credential, account, 'messages.list', {
            '$filter': f'{field} {op} {start}', '$orderby': f'{field} asc', '$select': MAIL_LIST_FIELDS, '$top': limit})
    rows = [{'id': m['id'], 'stamp': _mail_stamp(m[field]) if m.get(field) else None, 'outlook': m}
            for m in page.get('value', [])[:limit]]
    latest = max((start, *(r['stamp'] for r in rows if r['stamp'])), key=lambda s: s.removesuffix('Z'))
    link = page.get('@odata.nextLink')
    if tie and tie != 'after':
        return rows, {'cursor': latest, 'tie': link or 'after', 'more': True}
    next_tie = ('same' if link else tie) if latest == start else None
    return rows, {'cursor': latest, 'tie': next_tie, 'more': bool(link)}


def _parsed(name, raw):
    """A header's value as the default policy reads it (decoded words, unfolded)."""
    return str(email.policy.default.header_fetch_parse(name, raw))


def _header(name, raw):
    """A header's text, also when Python's header parser fails on it: some Python versions raise IndexError on a header
    like `Message-ID: <>` or a lone quote in `From:` (seen on an Outlook.com mailbox's first read, which then stopped
    at that message every time). Such a header comes as its own unfolded text, its encoded words decoded when they can be."""
    try:
        return _parsed(name, raw)
    except Exception:
        text = re.sub(r'\r?\n[ \t]*', ' ', str(raw)).strip()
        try:
            return str(email.header.make_header(email.header.decode_header(text)))
        except Exception:
            return text


def _quietly(read, default):
    try:
        return read()
    except Exception:
        return default


def _content_type(node):
    """The part's type, or from its raw header when the parser fails on it (text/plain when that doesn't say one)."""
    try:
        return node.get_content_type()
    except Exception:
        raw = next((str(v) for k, v in node.raw_items() if k.lower() == 'content-type'), '')
        kind = raw.split(';')[0].strip().lower()
        return kind if re.fullmatch(r'[a-z0-9!#$&^_.+-]+/[a-z0-9!#$&^_.+-]+', kind) else 'text/plain'


HOLDER = re.compile(rb'(?im)^(content-type:\s{0,9})(?:multipart|message)/')
HOLDERS_READ = 100  # parts that hold other parts, read in a mail nested too deep to read whole
FORWARDS_WHOLE = 10  # attached mails inside each other that are kept as a file too


def payload(mime):
    """_payload, or for a mail nested deeper than Python can follow (a mail loop's bounces) its first HOLDERS_READ levels."""
    try:
        return _payload(mime)
    except RecursionError:
        seen = itertools.count(1)
        return _payload(HOLDER.sub(lambda m: m[0] if next(seen) <= HOLDERS_READ else m[1] + b'application/', mime))


def _payload(mime):
    """A MIME message as Gmail's "full" payload: headers, parts, and each part's decoded body (base64url). Text parts
    are UTF-8, whatever charset they came in. A header Python can't parse never costs the message (_header)."""
    def part(node, part_id, forwards=0):
        kind = _content_type(node)
        out = {'partId': part_id, 'mimeType': kind, 'filename': _quietly(node.get_filename, None) or '',
               'headers': [{'name': k, 'value': _header(k, v)} for k, v in node.raw_items()]}
        if node.is_multipart():
            children = node.get_payload()
            forwards += kind == 'message/rfc822'
            whole = (_quietly(lambda: children[0].as_bytes(), b'') or b'') if kind == 'message/rfc822' and forwards <= FORWARDS_WHOLE else b''  # an attached mail is a file too
            out['body'] = {'size': len(whole), **({'data': base64.urlsafe_b64encode(whole).decode().rstrip('=')} if whole else {})}
            out['parts'] = [part(child, f'{part_id}.{i}' if part_id else str(i), forwards) for i, child in enumerate(children)]
            return out
        try:
            if kind.startswith('text/'):
                data = node.get_content().encode('utf-8')
            else:
                data = node.get_payload(decode=True) or b''
        except Exception:  # an unknown charset, or a header the parser fails on: the bytes as they came
            data = _quietly(lambda: node.get_payload(decode=True), None) or str(node.get_payload()).encode('utf-8', 'surrogateescape')
        out['body'] = {'size': len(data), 'data': base64.urlsafe_b64encode(data).decode().rstrip('=')}
        return out
    return part(email.parser.BytesParser(policy=email.policy.default).parsebytes(mime), '')


def labels(message, known):
    """Gmail-style labels for a Graph message: its folder, unread, and Outlook's "Other" tab as an update."""
    folder = message.get('parentFolderId')
    names = {v: k for k, v in known.items() if v}
    found = {'inbox': ['INBOX'], 'sentitems': ['SENT'], 'drafts': ['DRAFT'], 'deleteditems': ['TRASH'],
             'junkemail': ['SPAM']}.get(names.get(folder), [])
    if message.get('isDraft') and 'DRAFT' not in found:
        found.append('DRAFT')
    if not message.get('isRead') and 'SENT' not in found:
        found.append('UNREAD')
    if message.get('inferenceClassification') == 'other':
        found.append('CATEGORY_UPDATES')
    return found


def gmail_message(config, credential, account, message_id, form='full', listed=None):
    """One message in Gmail's shape: id, threadId (the conversation), labelIds, internalDate, snippet, payload, and
    webLink (Outlook on the web) for the card's Open link."""
    meta = listed if listed is not None and form == 'minimal' else call(
        config, credential, account, 'messages.get', {'id': message_id, '$select': MESSAGE_FIELDS})
    out = {'id': meta['id'], 'threadId': meta.get('conversationId'), 'labelIds': labels(meta, folders(config, credential, account)),
           'internalDate': str(int(_stamp(meta.get('receivedDateTime') or meta.get('lastModifiedDateTime')).timestamp() * 1000)),
           'snippet': meta.get('bodyPreview') or '',
           'webLink': web_link(meta.get('webLink'))}
    if form != 'minimal':
        try:
            out['payload'] = payload(call(config, credential, account, 'messages.mime', {'id': message_id}, raw=True))
        except GraphError as error:
            if error.category != 'response_too_large':
                raise
            # Over MAX_RESPONSE whole (big files; Outlook takes up to 150 MB): failing it failed every round at this
            # message, so no mail after it came in. Its text, headers and file names come from Graph's fields instead.
            LOG.info('outlook message over %d bytes: read without its files', MAX_RESPONSE)
            out['payload'] = _large_payload(config, credential, account, message_id)
    return out


def _address(recipient):
    """A Graph recipient as header text: "Name <address>", or the address alone."""
    found = (recipient or {}).get('emailAddress') or {}
    address, name = str(found.get('address') or ''), str(found.get('name') or '').strip()
    if not name or name.lower() == address.lower():
        return address
    try:
        return str(email.headerregistry.Address(display_name=name, addr_spec=address))
    except (ValueError, IndexError, email.errors.HeaderParseError):
        return address


def _large_payload(config, credential, account, message_id):
    """A message too large to read whole, in payload()'s shape: its own headers (or those from its fields, for sent mail
    that has none), its body, and each attachment by name and type without its bytes."""
    meta = call(config, credential, account, 'messages.get', {'id': message_id, '$select': LARGE_FIELDS})
    headers = [{'name': str(h.get('name')), 'value': _header(str(h.get('name')), str(h.get('value') or ''))}
               for h in meta.get('internetMessageHeaders') or [] if h.get('name')]
    have = {h['name'].lower() for h in headers}
    fields = [('From', [meta.get('from')]), ('Sender', [meta.get('sender')]), ('To', meta.get('toRecipients')),
              ('Cc', meta.get('ccRecipients')), ('Bcc', meta.get('bccRecipients')), ('Reply-To', meta.get('replyTo')),
              ('Subject', meta.get('subject')), ('Message-ID', meta.get('internetMessageId'))]
    for name, value in fields:
        text = value if isinstance(value, str) else ', '.join(a for a in map(_address, value or []) if a)
        if text and name.lower() not in have:
            headers.append({'name': name, 'value': text})
    if meta.get('sentDateTime') and 'date' not in have:
        headers.append({'name': 'Date', 'value': email.utils.format_datetime(_stamp(meta['sentDateTime']))})
    body = meta.get('body') or {}
    text = str(body.get('content') or '').encode('utf-8')
    parts = [{'partId': '0', 'mimeType': 'text/html' if str(body.get('contentType')).lower() == 'html' else 'text/plain',
              'filename': '', 'headers': [], 'body': {'size': len(text), 'data': base64.urlsafe_b64encode(text).decode().rstrip('=')}}]
    for i, found in enumerate(attachments(config, credential, account, message_id), 1):
        parts.append({'partId': str(i), 'mimeType': found['mime'], 'filename': found['name'], 'body': {'size': found['size']},
                      'headers': [{'name': 'Content-Disposition', 'value': 'inline' if found['inline'] else 'attachment'}]})
    return {'partId': '', 'mimeType': 'multipart/mixed', 'filename': '', 'headers': headers, 'body': {'size': 0}, 'parts': parts}


def send_as(me):
    """A Microsoft mailbox's own addresses in Gmail's sendAs shape: its main address, and its other SMTP proxy addresses
    as aliases (Exchange delivers each one to this mailbox). A personal Outlook.com account has none to show."""
    primary = identity(me)
    out = [{'sendAsEmail': primary, 'isPrimary': True, 'treatAsAlias': True, 'verificationStatus': 'accepted'}] if primary else []
    for proxy in me.get('proxyAddresses') or ():
        kind, _, address = str(proxy).partition(':')
        if kind.lower() == 'smtp' and '@' in address and address.lower() != str(primary or '').lower():
            # An address that reaches this mailbox, not one Graph confirms it can send as: no verificationStatus
            out.append({'sendAsEmail': address.lower(), 'isPrimary': False, 'treatAsAlias': True})
    return {'sendAs': out}


# Not one of Gmail's: which kept messages were deleted for good, for a mailbox whose changes don't say (here and
# machine/sources/imap_mail.py; machine/sources/gmail.py asks). Gmail's history does say (messagesDeleted).
GONE_METHOD = 'machine.messages.gone'
GONE_PAGES = 5  # pages of 1,000 message ids listed per check
GONE_READS = 25  # messages missing from that list read one by one per check, to prove each is gone


def gone(config, credential, account, messages, after):
    """Kept messages ([{'id', 'at'}], received since `after`) that Outlook deleted for good: the ids. A message is
    deleted for good when it is missing from the list of the mailbox's messages received since then (every folder,
    Deleted Items too: moved is not deleted) and reading it answers 404, or finds it among the Recoverable Items
    deletions. Absence from a list alone proves nothing. A list longer than GONE_PAGES pages is judged only down to
    the oldest message it reached."""
    listed, oldest, link = set(), None, None
    for _ in range(GONE_PAGES):
        page = call(config, credential, account, 'messages.list', {'$link': link} if link else {
            '$filter': f'receivedDateTime ge {_iso(after)}', '$orderby': 'receivedDateTime desc',
            '$select': 'id,receivedDateTime', '$top': 1000})
        for m in page.get('value', []):
            listed.add(m.get('id'))
            if m.get('receivedDateTime'):
                oldest = _stamp(m['receivedDateTime'])
        link = page.get('@odata.nextLink')
        if not link:
            break
    missing = [m for m in messages if m.get('id') and m['id'] not in listed
               and (not link or (oldest is not None and m.get('at') and _stamp(m['at']) > oldest))]
    found, purged = [], ()
    for m in missing[:GONE_READS]:
        try:
            where = call(config, credential, account, 'messages.get', {'id': m['id'], '$select': 'id,parentFolderId'}).get('parentFolderId')
        except GraphError as error:
            if error.status != 404:
                raise
            found.append(m['id'])
            continue
        if purged == ():  # looked up once, only when a missing message still reads
            try:
                purged = call(config, credential, account, 'folders.get', {'id': 'recoverableitemsdeletions', '$select': 'id'}).get('id')
            except GraphError as error:
                if error.status != 404:
                    raise
                purged = None
        if where and where == purged:
            found.append(m['id'])
    return found


def conversation_filter(thread_id):
    quoted = str(thread_id).replace("'", "''")
    return f"conversationId eq '{quoted}'"


def conversation_messages(config, credential, account, thread_id, folder=None, fields=''):
    """Read all pages before acting on a conversation, or fail closed if the scan can't finish. fields: more to select."""
    method, route = ('folders.messages', {'id': folder}) if folder else ('messages.list', {})
    params = {**route, '$filter': conversation_filter(thread_id), '$top': 50,
              '$select': 'id,parentFolderId,receivedDateTime' + (',' + fields if fields else '')}
    messages, seen = {}, set()
    for _ in range(10):  # At most 500 messages.
        page = call(config, credential, account, method, params)
        messages.update((m['id'], m) for m in page.get('value') or [])
        link = page.get('@odata.nextLink')
        if not link:
            return list(messages.values())
        if link in seen:
            raise GraphError('repeated_graph_page')
        seen.add(link)
        params = {**route, '$link': link}
    raise GraphError('outlook_conversation_scan_incomplete')


def sent_reply_time(config, credential, account, message_id, known):
    """Use the exact immutable draft ID to read the approved reply, independent of its folder and conversation."""
    if not message_id:
        return None
    try:
        message = call(config, credential, account, 'messages.get',
                       {'id': message_id, '$select': 'id,isDraft,parentFolderId,sentDateTime,receivedDateTime'})
    except GraphError as error:
        if error.status == 404:  # The sent copy isn't visible yet.
            return None
        raise
    folder = message.get('parentFolderId')
    if message.get('id') != message_id or message.get('isDraft') is not False or not folder or \
            folder in (known.get('drafts'), known.get('outbox')):
        return None
    sent, received = message.get('sentDateTime'), message.get('receivedDateTime')
    if not sent and folder != known.get('sentitems'):
        return None
    # Preserve the earlier received-time cutoff if Graph gives the copy a later send time.
    return min((_stamp(value) for value in (sent, received) if value), default=None)


def gmail_call(config, credential, account, method, params):
    """The Gmail reads the app makes, answered from Graph. The history cursor is a time: messages changed since."""
    import timeutil
    params = dict(params or {})
    if method == GONE_METHOD:
        return {'gone': gone(config, credential, account, params.get('messages') or [], _stamp(params['after']))}
    if method == 'gmail.users.getProfile':
        key = _connection_key(config, account)
        with _lock:
            known = _identities.get(key)
        if known and known[1] > timeutil.clock():
            address = known[0]
        else:
            address = identity(call(config, credential, account, 'me', {'$select': 'mail,userPrincipalName'}))
            if address:
                with _lock:
                    _identities[key] = (address, timeutil.clock() + dt.timedelta(seconds=IDENTITY_SECONDS))
        return {'emailAddress': address, 'historyId':_iso(timeutil.clock() - dt.timedelta(minutes=2))}
    if method == 'gmail.users.settings.sendAs.get':
        return {'sendAsEmail': params.get('sendAsEmail'), 'signature': ''}  # Graph has no API for Outlook signatures
    if method == 'gmail.users.settings.sendAs.list':  # the mailbox's own addresses: its proxy addresses (User.Read)
        return send_as(call(config, credential, account, 'me', {'$select': 'mail,userPrincipalName,proxyAddresses'}))
    if method == 'gmail.users.messages.get':
        return gmail_message(config, credential, account, params['id'], params.get('format', 'full'), params.get('outlookListing'))
    if method == 'gmail.users.threads.get':  # a conversation's messages: who sent each and when (follow_ups.thread_sends)
        cid = str(params['id'])
        page = call(config, credential, account, 'messages.list', {
            '$filter': conversation_filter(cid),
            '$select': 'id,from,receivedDateTime,parentFolderId,isDraft,isRead', '$top': 50})
        known = folders(config, credential, account)
        return {'id': cid, 'messages': [{'id': m['id'], 'threadId': cid, 'labelIds': labels(m, known),
                                         'internalDate': str(int(_stamp(m.get('receivedDateTime')).timestamp() * 1000)),
                                         'payload': {'headers': [{'name': 'From', 'value': ((m.get('from') or {}).get('emailAddress') or {}).get('address') or ''}]}}
                                        for m in page.get('value', []) if m.get('receivedDateTime')]}
    if method == 'gmail.users.messages.attachments.get':
        raise GraphError('outlook', 404)  # every part's data is already in the message's payload
    if method == 'gmail.users.messages.list':
        query = str(params.get('q') or '')
        if query.startswith('in:sent rfc822msgid:'):
            wanted = query.split(':', 2)[2].strip()
            page = call(config, credential, account, 'folders.messages', {
                'id': 'sentitems', '$filter': f"internetMessageId eq '{wanted.replace(chr(39), chr(39) * 2)}'",
                '$select': 'id,conversationId', '$top': 2})
        elif params.get('pageToken'):
            page = call(config, credential, account, 'messages.list', {'$link': params['pageToken']})
        elif query.startswith('after:'):
            if params.get('outlookRecent'):
                rows, progress = _mail_time_page(config, credential, account, 'receivedDateTime', _mail_stamp(query[6:]),
                                                int(params['maxResults']), params.get('outlookTie'))
                return {'messages': rows, **progress}
            since = dt.datetime.fromtimestamp(int(query[6:].split()[0]), dt.timezone.utc)
            until = re.search(r'\bbefore:(\d+)\b', query)  # the history backfill's window (machine/app/history.py)
            until = f' and receivedDateTime lt {_iso(dt.datetime.fromtimestamp(int(until[1]), dt.timezone.utc))}' if until else ''
            page = call(config, credential, account, 'messages.list', {
                '$filter': f'receivedDateTime ge {_iso(since)}{until}', '$orderby': 'receivedDateTime desc',
                '$select': 'id,conversationId,from' if params.get('bounceSender') else 'id,conversationId',
                '$top': int(params.get('maxResults') or 40)})
        elif query.strip():  # a search a run asked for (App.mailbox_lookup): Graph's own search over the whole mailbox
            words = ' '.join(w for w in query.replace('"', ' ').split() if not re.match(r'(in|is|label|older_than|newer_than|after|before):', w, re.I))
            if not words:
                raise GraphError('unsupported_gmail_query')
            page = call(config, credential, account, 'messages.list', {
                '$search': '"' + words[:200] + '"', '$select': 'id,conversationId', '$top': min(int(params.get('maxResults') or 10), 25)})
        else:
            raise GraphError('unsupported_gmail_query')
        sender = params.get('bounceSender')
        out = {'messages': [{'id': m['id'], 'threadId': m.get('conversationId')} for m in page.get('value', [])
                            if not sender or sender in str((m.get('from') or {}).get('emailAddress', {}).get('address') or '').lower()]}
        if page.get('@odata.nextLink'):
            out['nextPageToken'] = page['@odata.nextLink']
        return out
    if method == 'gmail.users.history.list':
        try:
            start = _mail_stamp(params['startHistoryId'])
        except ValueError:
            raise GraphError('outlook', 404) from None  # not a cursor of ours: start again from the window
        rows, progress = _mail_time_page(config, credential, account, 'lastModifiedDateTime', start,
                                        int(params.get('maxResults') or 100), params.get('outlookTie'))
        return {'messages': rows, **progress}
    raise GraphError('unsupported_gmail_method')


# ------------------------------------------------------------------------------------------- calendar in Google's shape

RESPONSES = {'accepted': 'accepted', 'tentativelyAccepted': 'tentative', 'declined': 'declined', 'none': 'needsAction',
             'notResponded': 'needsAction', 'organizer': 'accepted'}


def all_day_date(value, zone=None):
    """An all-day event's date. Outlook keeps it at midnight on that day, but with Prefer outlook.timezone="UTC" it may
    give that midnight in UTC: 2026-12-04T23:00 for Dec 5 in Brussels, 05:00 the same day in New York. So: midnight is
    the date itself; otherwise the time is moved back into the event's own zone (zone, an IANA name) when known, and
    else to the nearest midnight (time zones are within -12 and +14 hours of UTC)."""
    text = str((value or {}).get('dateTime') or '')
    try:
        stamp = _stamp(text, (value or {}).get('timeZone') or 'UTC')
    except ValueError:
        return text[:10]
    if (stamp.hour, stamp.minute) == (0, 0):
        return stamp.date().isoformat()
    try:
        if zone and zone != 'UTC':
            local = stamp.astimezone(ZoneInfo(zone))
            if (local.hour, local.minute) == (0, 0):
                return local.date().isoformat()
    except (ZoneInfoNotFoundError, ValueError):
        pass
    return (stamp + dt.timedelta(hours=12)).date().isoformat()


def _when(value, all_day, zone=None):
    value = value or {}
    if all_day:
        return {'date': all_day_date(value, zone)}
    return {'dateTime': _stamp(value.get('dateTime'), value.get('timeZone')).isoformat()}


def _own_answer(raw, owner, organizer, attendees):
    """The owner's own answer, on their own calendar: the event's responseStatus and isOrganizer. Their line in the guest list
    often stays 'none' in their copy, and there is none when an alias or a group was invited. organizer always gets `self`
    here, true or not: a stored event without it is from before this was read (store/events.py own_answer_added)."""
    if raw.get('isOrganizer') is None:
        return
    organizer['self'] = bool(raw['isOrganizer'])
    said = (raw.get('responseStatus') or {}).get('response')
    if said in (None, 'none'):
        return
    me = next((a for a in attendees if a.get('self')), None)
    if me:
        me['responseStatus'] = RESPONSES.get(said, 'needsAction')
    elif not organizer['self']:
        attendees.append({'email': owner, 'displayName': '', 'responseStatus': RESPONSES.get(said, 'needsAction'), 'self': True})


def calendar_item(raw, owner, own=True):
    """A Graph event as a Google Calendar one (the fields calendar_event reads). own: it is on the owner's own calendar."""
    if '@removed' in raw:  # deleted, or out of the window's days: also one there that was only edited, says Graph's delta
        return {'id': raw['id'], 'status': 'cancelled', 'removed': True}
    all_day = bool(raw.get('isAllDay'))
    organizer = (raw.get('organizer') or {}).get('emailAddress') or {}
    attendees = []
    for a in raw.get('attendees') or []:
        address = (a.get('emailAddress') or {})
        attendees.append({'email': str(address.get('address') or '').lower(), 'displayName': address.get('name') or '',
                          'responseStatus': RESPONSES.get((a.get('status') or {}).get('response'), 'needsAction'),
                          **({'self': True} if str(address.get('address') or '').lower() == owner else {}),
                          **({'resource': True} if a.get('type') == 'resource' else {})})  # a room or equipment Outlook booked
    zones = (raw.get('originalStartTimeZone'), raw.get('originalEndTimeZone') or raw.get('originalStartTimeZone'))
    item = {'id': raw['id'], 'summary': raw.get('subject') or '(untitled event)', 'start': _when(raw.get('start'), all_day, zones[0]),
            'end': _when(raw.get('end'), all_day, zones[1]), 'status': 'cancelled' if raw.get('isCancelled') else 'confirmed',
            'updated': raw.get('lastModifiedDateTime'), 'location': ((raw.get('location') or {}).get('displayName') or None),
            'organizer': {'email': str(organizer.get('address') or '').lower(), 'displayName': organizer.get('name') or ''},
            'attendees': attendees, 'description': raw.get('bodyPreview') or '', 'webLink': web_link(raw.get('webLink'))}
    if own:
        _own_answer(raw, owner, item['organizer'], attendees)
    join = str((raw.get('onlineMeeting') or {}).get('joinUrl') or '')
    if join.startswith('https://') and len(join) <= 300:  # the Teams call's own link, kept as Google's (calendar_event); the preview rarely has it
        item['hangoutLink'] = join
    if raw.get('createdDateTime'):
        item['created'] = raw['createdDateTime']
    if raw.get('seriesMasterId'):
        item['recurringEventId'] = raw['seriesMasterId']
        if raw.get('originalStart'):
            item['originalStartTime'] = {'date': all_day_date({'dateTime': raw['originalStart']}, zones[0])} if all_day else {'dateTime': _stamp(raw['originalStart'], (raw.get('originalStartTimeZone') or 'UTC')).isoformat()}
    if raw.get('showAs') == 'free':
        item['transparency'] = 'transparent'
    item['busy'] = raw.get('showAs') in ('busy', 'oof')  # an all-day event that takes the day: not tentative or workingElsewhere
    return item


def calendar_items(values, owner, own=True):
    """Each Graph event as calendar_item has it. One it can't read (a time missing or unreadable) comes as
    {'id', 'unreadable'}, which sync_calendar counts and skips, instead of failing the page and every one after it."""
    out = []
    for raw in values:
        try:
            out.append(calendar_item(raw, owner, own))
        except (KeyError, TypeError, ValueError, AttributeError):
            out.append({'id': str(raw.get('id') or '') if isinstance(raw, dict) else '', 'unreadable': 'outlook_invalid_event'})
    return out


# What an occurrence of a recurring series takes from its series master when it has none of its own: Graph's calendar
# view delta gives an occurrence only its id, type, times and seriesMasterId, and the series master with the rest.
# An exception (one occurrence the organizer changed) carries all of its own and keeps them.
SERIES_FIELDS = ('subject', 'location', 'organizer', 'attendees', 'bodyPreview', 'webLink', 'isAllDay', 'showAs',
                 'sensitivity', 'lastModifiedDateTime', 'originalStartTimeZone', 'originalEndTimeZone', 'isOrganizer', 'responseStatus',
                 'onlineMeeting')
_series = {}  # (account, calendar) -> {series master id: its SERIES_FIELDS}, seen on earlier pages or read once
SERIES_KEPT = 2000
CALENDAR_READ = 3  # raise to read every Outlook calendar's window again after a change in how it is read (sync_calendar)


def _remember_series(known, master):
    known.pop(master['id'], None)
    known[master['id']] = {k: master[k] for k in SERIES_FIELDS if master.get(k) is not None}
    while len(known) > SERIES_KEPT:
        known.pop(next(iter(known)))


def series_masters(config, credential, account, calendar_id, values):
    """The page's occurrences filled from their series masters (from this page, an earlier one, or read once by id),
    without the masters themselves: Google's singleEvents gives only the occurrences, and a master at the series'
    first start would show up as an event of its own."""
    known = _series.setdefault((account['email'].lower(), calendar_id), {})
    for raw in values:
        if raw.get('type') == 'seriesMaster' and '@removed' not in raw:
            _remember_series(known, raw)
        elif '@removed' in raw:
            known.pop(raw.get('id'), None)
    out = []
    for raw in values:
        if raw.get('type') == 'seriesMaster':
            continue
        master_id = raw.get('seriesMasterId')
        if master_id and '@removed' not in raw and raw.get('type') != 'exception' and not raw.get('subject'):
            if master_id not in known:
                try:
                    found = _read_master(config, credential, account, calendar_id, master_id)
                except GraphError as error:
                    if error.status not in (403, 404):
                        raise
                    found = None
                if found:
                    _remember_series(known, {**found, 'id': master_id})
            raw = {**{k: v for k, v in known.get(master_id, {}).items() if raw.get(k) is None}, **{k: v for k, v in raw.items() if v is not None}}
        out.append(raw)
    return out


def _read_master(config, credential, account, calendar_id, master_id):
    method, where = (('events.get', {'id': master_id}) if calendar_id == 'primary' else
                     ('calendars.events.get', {'id': calendar_id, 'event': master_id}))
    return call(config, credential, account, method, {**where, '$select': ','.join(SERIES_FIELDS)},
                headers={'Prefer': ['outlook.timezone="UTC"']})


def calendar_call(config, credential, account, method, params):
    """Google Calendar's calendars.get and events.list (singleEvents, sync tokens) answered from Graph's calendar
    view and its delta: the next and delta links are the page and sync tokens."""
    owner = account['email'].lower()
    calendar_id = account.get('calendar_id', 'primary')
    if method == 'calendars.get':
        if calendar_id == 'primary':
            found = call(config, credential, account, 'calendar.get', {'$select': 'id,owner'})
            address = str(((found.get('owner') or {}).get('address')) or '').lower()
        else:
            found = call(config, credential, account, 'calendars.get', {'id': calendar_id, '$select': 'id,owner'})
            address = calendar_id
        return {'id': address, 'timeZone': 'UTC'}
    if method != 'events.list':
        raise GraphError('unsupported_calendar_method')
    # Each calendar has its own delta (its links are its sync tokens); the default one is /me/calendarView.
    method, where = ('calendar.delta', {}) if calendar_id == 'primary' else ('calendars.delta', {'id': calendar_id})
    if params.get('syncToken') == 'none':
        raise GraphError('outlook', 410)  # an earlier whole read without delta: start a delta now
    link = params.get('pageToken') or params.get('syncToken')
    if link and calendar_id != 'primary' and urllib.parse.urlsplit(link).path.endswith('/calendarView'):
        return _calendar_view(config, credential, account, owner, calendar_id, params)  # a whole-read page
    query = {**where, '$link': link} if link else {**where, 'startDateTime': params['timeMin'], 'endDateTime': params['timeMax']}
    try:
        page = call(config, credential, account, method, query,
                    headers={'Prefer': ['odata.maxpagesize=100', 'outlook.timezone="UTC"']})
    except GraphError as error:
        if params.get('syncToken') and error.status in (400, 404, 410):
            raise GraphError('outlook', 410) from None  # the delta expired: Google's word for that
        if not link and calendar_id != 'primary' and error.status in (400, 404, 501):
            return _calendar_view(config, credential, account, owner, calendar_id, params)  # no delta for this one
        raise
    values = series_masters(config, credential, account, calendar_id, page.get('value', []))
    out = {'items': calendar_items(values, owner, own=calendar_id == 'primary')}  # another calendar's answers are its owner's
    if page.get('@odata.nextLink'):
        out['nextPageToken'] = page['@odata.nextLink']
    if page.get('@odata.deltaLink'):
        out['nextSyncToken'] = page['@odata.deltaLink']
    return out


def _calendar_view(config, credential, account, owner, calendar_id, params):
    """A calendar without delta (some shared ones), read whole each round: no sync token, so the window is read again."""
    query = {'id': calendar_id, '$link': params['pageToken']} if params.get('pageToken') else {
        'id': calendar_id, 'startDateTime': params['timeMin'], 'endDateTime': params['timeMax'], '$top': 100}
    page = call(config, credential, account, 'calendars.view', query, headers={'Prefer': ['outlook.timezone="UTC"']})
    values = series_masters(config, credential, account, calendar_id, page.get('value', []))
    out = {'items': calendar_items(values, owner, own=False)}
    if page.get('@odata.nextLink'):
        out['nextPageToken'] = page['@odata.nextLink']
    else:
        out['nextSyncToken'] = 'none'
    return out


# ------------------------------------------------------------------------------------------- device-code sign-in

def device_signin(app, scopes_wanted, say, wait=900, poll=None, seen=None):
    """Sign in with a device code against the owner's own app: shows where to go and the code, waits for it, and
    returns (refresh token, granted short scopes, signed-in address). Nothing is stored here. seen: a dict that gets
    the account's organization ("tid", organization_id) when it has one."""
    tenant = urllib.parse.quote(app.get('tenant') or 'common')
    scope = ' '.join(['offline_access', *('https://graph.microsoft.com/' + s for s in scopes_wanted)])
    try:
        start = _post_form(f'{LOGIN}/{tenant}/oauth2/v2.0/devicecode', {'client_id': app['client_id'], 'scope': scope})
    except urllib.error.HTTPError as error:
        raise GraphError('microsoft_signin:' + str(_error_code(error) or error.code)) from None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, http.client.HTTPException):
        raise GraphError('microsoft_signin_unreachable') from None
    say(f"Open {start.get('verification_uri', 'https://microsoft.com/devicelogin')} and enter the code {start.get('user_code', '')}")
    interval = int(start.get('interval') or 5)
    deadline = time.monotonic() + min(wait, int(start.get('expires_in') or wait))
    sleep = poll or time.sleep
    while time.monotonic() < deadline:
        sleep(interval)
        try:
            answer = _post_form(f'{LOGIN}/{tenant}/oauth2/v2.0/token', {
                'grant_type': 'urn:ietf:params:oauth:grant-type:device_code', 'client_id': app['client_id'],
                'device_code': start.get('device_code', '')})
        except urllib.error.HTTPError as error:
            body = _error_body(error)
            code = body.get('error')
            if _by_company_rules(body):
                raise GraphError('microsoft_signin_blocked') from None
            if code == 'authorization_pending':
                continue
            if code == 'slow_down':
                interval += 5
                continue
            raise GraphError('microsoft_signin:' + str(code or error.code)) from None
        except (urllib.error.URLError, TimeoutError, OSError, ValueError, http.client.HTTPException):
            continue
        if not answer.get('refresh_token') or not answer.get('access_token'):
            raise GraphError('microsoft_signin:no_lasting_access')
        request = urllib.request.Request(GRAPH + '/me?$select=mail,userPrincipalName',
                                         headers={'Authorization': 'Bearer ' + answer['access_token'], 'Accept': 'application/json'})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                me = json.loads(response.read(200_000))
        except (urllib.error.URLError, TimeoutError, OSError, ValueError, http.client.HTTPException):
            raise GraphError('microsoft_signin:profile') from None
        if isinstance(seen, dict) and (tid := organization_id(answer['access_token'])):
            seen['tid'] = tid
        return answer['refresh_token'], short_scopes(answer.get('scope')), identity(me)
    raise GraphError('microsoft_signin:timed_out')
