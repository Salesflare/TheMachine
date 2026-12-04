"""Todoist as a connection: the owner's own tasks come in, and the ones that matter now become their to-dos.

What comes in, from Todoist's Sync API (POST /api/v1/sync, incremental with its sync_token):
- todoist.task: one event per task, a new version each time its title, description, due date, project or done state
  changes, and deleted when Todoist deletes it. Each is kept as context and never reviewed as a message: which ones
  become to-dos is task_sync.surfaces (due today, lately overdue or newly added), made by the task step
  (machine/app/task_sync.py) as the owner's own to-do, with their title and due date. Done in Todoist closes that to-do,
  with Undo, and the rest of what they do there follows (Store.follow_tasks).
- Left out: tasks in shared projects (other people write there), tasks someone else added, and every task The Machine
  made itself (its `machine` label, or its own project): never brought in as the owner's work.

Two ways in:
- Sign in with Todoist (the usual one): The Machine's OAuth app, through the hosting control plane, which exchanges the
  code (PKCE and the app's client secret) and hands the result here sealed, as the credential, JSON:
  {access_token, refresh_token?, expires_at, scope}. Todoist's access tokens last an hour; a refresh needs the client
  secret, which only the control plane has, so it goes through it (POST /api/todoist/token hosted, <Network>/todoist-token
  paired). Todoist rotates the refresh token on every refresh, and a used one sent again after a minute revokes every
  token of the sign-in, so a refresh runs once at a time (a lock beside the credential), re-reads the file first, and
  writes the new pair before it is used. An answer without a new refresh token (Todoist's retry within the minute) is
  used until it runs out, then it asks for a new sign-in: the spent one is never sent again.
- A pasted API token (the fallback), from Todoist's Settings, Integrations, Developer.

Scope: data:read_write (Todoist's narrowest for reading tasks and adding The Machine's own); never the delete scopes.

Abilities (abilities.py): Brings in signals is the sync. Nothing is written to Todoist yet."""
import contextlib
import datetime as dt
import http.client
import json
import os
from pathlib import Path
import re
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

from machine import kinds as kind_rows

KINDS = {kind: row['name'] for kind, row in kind_rows.KINDS.items() if row['service'] == 'todoist'}  # machine/kinds.py says
VIEWS = {kind: 'card' for kind in KINDS}
APP = 'Todoist'
TOKEN_URL = 'https://app.todoist.com/app/settings/integrations/developer'
SETUP = {
    'label': 'Todoist',
    'what': 'Your tasks become to-dos. Done in Todoist is done here too.',
    'account': {'id': 'todoist', 'service': 'todoist', 'transport': 'api', 'boundary': 'personal', 'credential': 'todoist',
                'poll_seconds': 300},
    # Sign in with Todoist answers this same prompt with its sign-in (JSON); pasting an API token is the fallback.
    'secret': 'Todoist API token',
    'token_url': TOKEN_URL,
    'account_page': 'source-todoist',
    'note': 'Sign in with Todoist from Connections, + Add. Or copy your API token from Todoist under Settings, '
            'Integrations, Developer, and paste it here.',
    'hints': {'todoist_signin_expired': 'Todoist asks you to sign in again'},
    'errors': {'todoist_signin_expired': ('Todoist didn’t accept that sign-in', 'sign in with Todoist again'),
               'todoist_unauthorized': ('Todoist didn’t accept that token', 'copy it again from Todoist and paste it here'),
               'todoist_credential_unavailable': ('That doesn’t look like a Todoist API token', 'copy it again from Todoist and paste it here'),
               'todoist_network': ('Todoist didn’t answer', 'try again in a minute'),
               'account_identity_mismatch': ('That token is for another Todoist account', 'add it as another Todoist account')},
}
API = 'https://api.todoist.com/api/v1/sync'
LABEL = 'machine'           # on every task The Machine makes in Todoist
PROJECT = 'The Machine'     # the project it keeps them in
REFRESH_EARLY = 300         # seconds before the access token runs out that it is refreshed
TOKEN = re.compile(r'[\x21-\x7e]{8,4000}')  # Todoist's tokens are opaque: any printable text without spaces
TASK_ID = re.compile(r'[A-Za-z0-9_-]{1,64}')
MAX_TEXT = 4000             # of a task's description, in an event
MAX_TASKS = 5000            # tasks read in one answer; more waits for the next one
RESOURCES = ['user', 'projects', 'items']


def expires_at(answer):
    """When the access token runs out, epoch seconds: expires_in, else an expires_at the answer gives. 0: not said."""
    seconds = answer.get('expires_in')
    if isinstance(seconds, (int, float)) and not isinstance(seconds, bool) and seconds > 0:
        return int(time.time() + seconds)
    stamp_ = answer.get('expires_at')
    if isinstance(stamp_, (int, float)) and not isinstance(stamp_, bool) and stamp_ > 0:
        return int(stamp_)
    return 0


def scopes(value):
    """Todoist's scope, as a set: comma-separated (an App Console app), or space-separated."""
    if isinstance(value, list):
        return {str(s).strip() for s in value if str(s).strip()}
    return {s for s in re.split(r'[\s,]+', str(value or '')) if s}


def signin(secret):
    """The sign-in from Sign in with Todoist, or None for a pasted token."""
    if not secret.startswith('{'):
        return None
    try:
        value = json.loads(secret)
    except ValueError:
        return None
    if not isinstance(value, dict) or not isinstance(value.get('access_token'), str) or not TOKEN.fullmatch(value['access_token']) \
            or not isinstance(value.get('refresh_token', ''), str) or (value.get('refresh_token') and not TOKEN.fullmatch(value['refresh_token'])) \
            or not isinstance(value.get('expires_at', 0), (int, float)) or isinstance(value.get('expires_at', 0), bool):
        return None
    return value


def stamp(value):
    try:
        parsed = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)


def oneline(text, size=1000):
    return ' '.join(str(text or '').split())[:size]


def clip(text, size=MAX_TEXT):
    text = str(text or '').strip()
    return text if len(text) <= size else text[:size].rstrip() + '…'


def refresh_place(config, helpers):
    """(url, credential name) where this Machine refreshes a Todoist sign-in: its own control plane. Hosted: its broker's
    host, with its broker credential. Self-hosted and paired: the Network, with its own device token."""
    if config.get('manage_url'):
        base = (config.get('google_broker') or {}).get('url') or config['manage_url']
        parts = urllib.parse.urlsplit(str(base))
        if parts.scheme != 'https' or not parts.netloc:
            raise helpers.SourceError('todoist_signin_expired')
        return f'https://{parts.netloc}/api/todoist/token', 'google-broker'
    import fleet  # noqa: PLC0415
    home = fleet.settings(config)
    if not home or not str(home.get('url') or '').startswith('https://') or not (config.get('credentials') or {}).get('fleet'):
        raise helpers.SourceError('todoist_signin_expired')
    return home['url'].rstrip('/') + '/todoist-token', 'fleet'


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # Never forward the credential to a redirect target.


class Source:
    """Todoist's Sync API with the owner's sign-in or token: reads only."""

    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers
        self.name = account.get('credential', 'todoist')
        self.opener = urllib.request.build_opener(NoRedirect())
        self.load()
        if self.signin and self.signin.get('expires_at') and self.signin['expires_at'] - REFRESH_EARLY < time.time():
            self.refresh()

    def load(self):
        try:
            secret = self.helpers.credential(self.config, self.name)
        except Exception:  # noqa: BLE001 - no file yet: the prompt asks for it
            raise self.helpers.SourceError('todoist_credential_unavailable') from None
        secret = str(secret or '').strip()
        self.signin = signin(secret)
        if self.signin is None and not TOKEN.fullmatch(secret):
            raise self.helpers.SourceError('todoist_credential_unavailable')
        self.key = None if self.signin else secret

    def path(self):
        """The credential file this Machine may rewrite, or None (one handed in read-only by the service manager)."""
        directory = os.environ.get('CREDENTIALS_DIRECTORY')
        if directory and (Path(directory) / self.name).exists():
            return None
        place = (self.config.get('credentials') or {}).get(self.name)
        return Path(place).expanduser() if place else None

    @contextlib.contextmanager
    def locked(self):
        """One refresh at a time on this Machine (the sync and a write may both find the token running out)."""
        path = self.path()
        if path is None:
            yield
            return
        import fcntl  # noqa: PLC0415 - POSIX only, like the Machine
        with open(path.with_name('.' + path.name + '.lock'), 'a') as handle:
            fcntl.flock(handle, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(handle, fcntl.LOCK_UN)

    def refresh(self):
        """A new access token from the control plane (it holds the app's secret), kept in the credential file before it
        is used. Another refresh that ran first wins: its tokens are read from the file instead. A sign-in that can't be
        refreshed any more: todoist_signin_expired."""
        with self.locked():
            spent = (self.signin or {}).get('refresh_token')
            self.load()
            if self.signin and self.signin.get('refresh_token') != spent and self.signin.get('expires_at', 0) - REFRESH_EARLY > time.time():
                return  # refreshed meanwhile
            if not self.signin or not self.signin.get('refresh_token'):
                raise self.helpers.SourceError('todoist_signin_expired')
            url, name = refresh_place(self.config, self.helpers)
            try:
                bearer = str(self.helpers.credential(self.config, name)).strip()
            except Exception:  # noqa: BLE001
                raise self.helpers.SourceError('todoist_signin_expired') from None
            request = urllib.request.Request(url, method='POST', data=json.dumps({'refresh_token': self.signin['refresh_token']}).encode(),
                                             headers={'Authorization': 'Bearer ' + bearer, 'Content-Type': 'application/json',
                                                      'Accept': 'application/json'})
            try:
                with self.opener.open(request, timeout=30) as response:
                    answer = json.loads(response.read(200_001))
            except urllib.error.HTTPError as error:
                error.close()
                if error.code in (400, 401, 404, 409):
                    raise self.helpers.SourceError('todoist_signin_expired', error.code) from None
                raise self.helpers.SourceError('todoist_http', error.code, retry_after=60 if error.code == 429 else None) from None
            except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
                raise self.helpers.SourceError('todoist_network') from None
            except (ValueError, UnicodeError):
                raise self.helpers.SourceError('todoist_invalid_json') from None
            access = answer.get('access_token') if isinstance(answer, dict) else None
            if not isinstance(access, str) or not TOKEN.fullmatch(access):
                raise self.helpers.SourceError('todoist_signin_expired')
            rotated = answer.get('refresh_token')
            granted = answer.get('scope')
            # The used refresh token is never kept: without a new one this access token is the last of the sign-in
            self.signin = {**{k: v for k, v in self.signin.items() if k != 'refresh_token'}, 'access_token': access,
                           **({'refresh_token': rotated} if isinstance(rotated, str) and TOKEN.fullmatch(rotated) else {}),
                           **({'scope': ','.join(sorted(scopes(granted)))} if granted else {}),
                           'expires_at': expires_at(answer)}
            self.keep()

    def keep(self):
        """The refreshed sign-in, written over the credential file (mode 600, replaced whole)."""
        path = self.path()
        if path is None:
            return
        fd, temp = tempfile.mkstemp(dir=path.parent, prefix='.' + path.name + '.')
        try:
            with os.fdopen(fd, 'w') as handle:
                handle.write(json.dumps(self.signin, separators=(',', ':')) + '\n')
            os.chmod(temp, 0o600)
            os.replace(temp, path)
        except OSError:
            if os.path.exists(temp):
                os.unlink(temp)
            raise self.helpers.SourceError('todoist_credential_unwritable') from None

    def authorization(self):
        return 'Bearer ' + (self.signin['access_token'] if self.signin else self.key)

    def call(self, fields, again=True):
        """One Sync API request (form fields) and its answer."""
        data = urllib.parse.urlencode(fields).encode()
        request = urllib.request.Request(API, method='POST', data=data, headers={
            'Authorization': self.authorization(), 'Content-Type': 'application/x-www-form-urlencoded', 'Accept': 'application/json',
            'User-Agent': 'TheMachine/1'})
        try:
            with self.opener.open(request, timeout=30) as response:
                raw = response.read(50_000_001)
            if len(raw) > 50_000_000:
                raise self.helpers.SourceError('todoist_response_too_large')
            answer = json.loads(raw)
        except urllib.error.HTTPError as error:
            retry = error.headers.get('Retry-After', '') if error.headers else ''
            error.close()
            if error.code == 401:
                if self.signin and again:  # ran out early: one refresh, then it says so
                    self.refresh()
                    return self.call(fields, again=False)
                raise self.helpers.SourceError('todoist_signin_expired' if self.signin else 'todoist_unauthorized', 401) from None
            if error.code == 429:
                delay = min(3600, max(1, int(retry))) if retry.isdigit() else 60
                raise self.helpers.SourceError('todoist_http', 429, retry_after=delay) from None
            if error.code == 403:
                raise self.helpers.SourceError('todoist_forbidden', 403) from None
            raise self.helpers.SourceError('todoist_http', error.code) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise self.helpers.SourceError('todoist_network') from None
        except (ValueError, UnicodeError):
            raise self.helpers.SourceError('todoist_invalid_json') from None
        if not isinstance(answer, dict):
            raise self.helpers.SourceError('todoist_invalid_json')
        return answer

    def read(self, token):
        """What changed since `token` ('*': everything open now)."""
        return self.call({'sync_token': token or '*', 'resource_types': json.dumps(RESOURCES)})

    def verify(self, user=None):
        """Whose sign-in or token this is. A saved account refuses another Todoist user's. Keeps the address, for the
        connection's name (never the token)."""
        user = user if isinstance(user, dict) else (self.call({'sync_token': '*', 'resource_types': json.dumps(['user'])}) or {}).get('user')
        if not isinstance(user, dict) or not user.get('id'):
            raise self.helpers.SourceError('todoist_invalid_user')
        uid = str(user['id'])
        if self.account.get('member_id') and self.account['member_id'] != uid:
            raise self.helpers.SourceError('account_identity_mismatch')
        email = str(user.get('email') or '').strip().lower()
        self.account.update(member_id=uid, **({'email': email} if re.fullmatch(r'[^@\s<>]{1,64}@[^@\s<>]{1,253}', email) else {}))
        return uid


# ------------------------------------------------------------------------------------------- events

def due_of(item):
    """(day 'YYYY-MM-DD' or None, its time when it has one, whether it repeats)."""
    due = item.get('due') if isinstance(item.get('due'), dict) else {}
    when = str(due.get('date') or '')
    day = when[:10] if re.fullmatch(r'\d{4}-\d{2}-\d{2}', when[:10]) else None
    return day, (when if day and len(when) > 10 else None), bool(due.get('is_recurring'))


def projects_of(found, known):
    """{project id: {'shared', 'inbox', 'gone', 'machine'}}: what was known, with the answer's projects over it. The
    names are left out, except The Machine's own project, found by its name."""
    out = dict(known)
    for p in found or ():
        if isinstance(p, dict) and p.get('id'):
            out[str(p['id'])] = {'shared': bool(p.get('shared')), 'inbox': bool(p.get('inbox_project')),
                                 'gone': bool(p.get('is_deleted') or p.get('is_archived')), 'machine': oneline(p.get('name'), 100) == PROJECT}
    return out


def theirs(item, owner, projects):
    """Whether a task is the owner's own: not in a shared project, not added by someone else, not The Machine's."""
    project = projects.get(str(item.get('project_id') or ''), {})
    if project.get('shared') or project.get('machine'):
        return False
    if item.get('added_by_uid') not in (None, '', owner) or (item.get('responsible_uid') not in (None, '', owner)):
        return False
    return LABEL not in [str(x).casefold() for x in item.get('labels') or ()]


def task_event(account, item, project, now):
    """The todoist.task event of one task (deleted: gone at Todoist, its words not kept). now: when it was read."""
    day, when, recurring = due_of(item)
    gone = bool(item.get('is_deleted'))
    at = stamp(item.get('completed_at') if item.get('checked') else None) or stamp(item.get('updated_at')) or stamp(item.get('added_at'))
    meta = {'provider': 'todoist', 'task_id': str(item['id']), 'project_id': str(item.get('project_id') or ''), 'inbox': bool(project.get('inbox')),
            'due': day, **({'due_at': when} if when else {}), 'recurring': recurring, 'done': bool(item.get('checked')), 'from_me': True,
            'added_at': str(item.get('added_at') or ''), 'priority': item.get('priority') if isinstance(item.get('priority'), int) else 1,
            'source_url': 'https://app.todoist.com/app/task/' + str(item['id'])}
    if item.get('parent_id'):
        meta['parent_id'] = str(item['parent_id'])
    return {'account_id': account['id'], 'source_id': 'task:' + str(item['id']), 'kind': 'todoist.task',
            'occurred_at': (at or now).isoformat(), 'title': oneline(item.get('content'), 500) or 'Todoist task',
            'body': clip(item.get('description')), 'metadata': meta, 'deleted': gone, 'reviewed': True, **({'gone': 'deleted'} if gone else {})}


def sync(store, config, account, helpers):
    source = Source(config, account, helpers)
    state = dict(store.checkpoint(account['id']) or {})
    answer = source.read(state.get('sync_token'))
    full = bool(answer.get('full_sync'))
    owner = source.verify(answer.get('user') if isinstance(answer.get('user'), dict) else None) if full or not account.get('member_id') \
        else account['member_id']
    projects = projects_of(answer.get('projects'), {} if full else state.get('projects') or {})
    items = [i for i in answer.get('items') or () if isinstance(i, dict) and TASK_ID.fullmatch(str(i.get('id') or ''))][:MAX_TASKS]
    known = set(state.get('tasks') or ())  # ids of the owner's tasks brought in here: a later delete or move out reaches them
    events, now = [], stamp(helpers.now())
    for item in items:
        tid = str(item['id'])
        if theirs(item, owner, projects):
            events.append(task_event(account, item, projects.get(str(item.get('project_id') or ''), {}), now))
            known.add(tid)
        elif tid in known and item.get('is_deleted'):
            events.append(task_event(account, item, {}, now))
    state.update(sync_token=str(answer.get('sync_token') or state.get('sync_token') or ''), projects=projects, tasks=sorted(known)[-20000:],
                 provider='todoist', writes=[], coverage_complete=True, coverage='Todoist caught up.')
    store.commit_page(account['id'], state, events)
    return {'mode': 'full' if full else 'incremental', 'events': len(events), 'more': False}


def check(config, account, helpers):
    """A real read without storing anything: the sign-in or token works and says whose it is."""
    Source(config, account, helpers).verify()


def writes_on(config, account, helpers, source=None):
    """Nothing is written to Todoist yet."""
    return set()
