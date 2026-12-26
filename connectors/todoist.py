"""Todoist as a connection: the owner's own tasks come in, and the ones that matter now become their to-dos.

What comes in, from Todoist's Sync API (POST /api/v1/sync, incremental with its sync_token):
- todoist.task: one event per task, a new version each time its title, description, due date, project or done state
  changes, and deleted when Todoist deletes it. Each is kept as context and never reviewed as a message: which ones
  become to-dos is task_sync.surfaces (due today, lately overdue or newly added), made by the task step
  (machine/app/task_sync.py) as the owner's own to-do, with their title and due date. Done in Todoist closes that to-do,
  with Undo, and the rest of what they do there follows (Store.follow_tasks).
- Left out: tasks in shared projects (other people write there), tasks someone else added, and every task The Machine
  made itself (its `machine` label): never brought in as the owner's work. Its own copies are read back only to
  follow them (done, renamed, deleted there). A task the owner puts in The Machine's own Work or Personal project is
  theirs, on that side.

What goes out (write, after each read, while the connection's Can do things is on; machine/todos/task_sync.py chooses):
- A copy of each to-do in For you (task_sync.to_copy: every task app that writes gets its own), in "Personal - The
  Machine" or "Work - The Machine" (unsure ones too), projects it makes when first needed and again once deleted (the Inbox on a plan with no room for another
  project, or once that project is shared). They are its own by their ids in the checkpoint (task_sync.adopt), so the
  owner may rename them; a "The Machine" project from before is renamed to the Work one, once. Its due date and one
  link back to the to-do as the description (the `machine` label instead when there is no dashboard address): nothing
  the to-do's messages say. Each goes out once:
  task_links holds its uuid first (the outbox), and Todoist runs a command uuid once, so a lost answer is sent again
  safely. A copy whose to-do turns out to be on the other side moves to that project (item_move, task_sync.to_move).
- A copy's title follows its to-do's new one (item_update content, task_sync.to_retitle), unless the owner changed it
  in Todoist since: then theirs wins.
- A to-do closed here since writing was on, done or Not needed, also from another task app, closes its task there
  (item_close), the owner's own too; Undo here opens it again (item_uncomplete). A copy whose to-do leaves For you
  stays open: snoozed, its date moves to the snooze's day (and time, unless it lands at the "Snoozes land at" time);
  waiting on others, to when it is time to chase them. The to-do's own due date stays as its
  deadline (Pro and Business: the user's is_premium; never over the owner's own) or a "Due ..." line in its
  description, read fresh and whole first (GET /api/v1/tasks/{id}); once it is in For you again only what The
  Machine added goes (moving; its deadline with POST /api/v1/tasks/{id}, deadline_date null). Nothing is deleted there. A task moved to a shared project or given
  to someone else ends its tie: nothing is written to it again.
- The order (arrange, task_sync.layout): in The Machine's projects, sections Needs you, Waiting and Later (made once,
  kept by id, never deleted), each in the dashboard's order (item_move, item_reorder), in one request a pass and only
  when something changed.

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

Abilities (machine/abilities.py): Brings in signals is the sync; Can do things is write (its switch on the card)."""
import contextlib
import datetime as dt
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

from machine import abilities
from machine import kinds as kind_rows
from machine.dashboard_link import dashboard_link
from machine.credentials import vault
from machine import portable
from machine.todos import task_sync
from machine.timeutil import local_tz

KINDS = {kind: row['name'] for kind, row in kind_rows.KINDS.items() if row['service'] == 'todoist'}  # machine/kinds.py says
VIEWS = {kind: 'card' for kind in KINDS}
APP = 'Todoist'
TOKEN_URL = 'https://app.todoist.com/app/settings/integrations/developer'
SETUP = {
    'label': 'Todoist',
    'what': 'Tasks and to-dos sync both ways, Done included.',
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
TASKS = 'https://api.todoist.com/api/v1/tasks/'  # one task: read fresh before a move, or its deadline cleared
LABEL = 'machine'           # on every task The Machine makes in Todoist
PROJECT_KEYS = {'work': 'project_id', 'personal': 'personal_project_id'}  # in its checkpoint: its projects' ids (task_sync.PLACES)
REFRESH_EARLY = 300         # seconds before the access token runs out that it is refreshed
TOKEN = re.compile(r'[\x21-\x7e]{8,4000}')  # Todoist's tokens are opaque: any printable text without spaces
TASK_ID = re.compile(r'[A-Za-z0-9_-]{1,64}')
MAX_TEXT = 4000             # of a task's description, in an event
RESOURCES = ['user', 'projects', 'items', 'sections']
# A copy's one link back, in its description (adding): also how a copy whose tie ended is told from the owner's own
LINK = re.compile(r'\[Open in The Machine\]\(https://[^)\s]+#card=[^)\s]+\)')
# The two links copies had before (links and chat): made one on the first pass (arrange)
OLD_LINKS = re.compile(r'^(\[Open in The Machine\]\(https://[^)\s]+#card=[^)\s]+\)) · \[Chat\]\(https://[^)\s]+#chat=[^)\s]+\)$', re.M)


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
    from machine.fleet import core as fleet  # noqa: PLC0415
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
        with open(path.with_name('.' + path.name + '.lock'), 'a+b') as handle:
            portable.lock(handle)
            try:
                yield
            finally:
                portable.unlock(handle)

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
        try:
            vault.write_private(path, (json.dumps(self.signin, separators=(',', ':')) + '\n').encode())
        except OSError:
            raise self.helpers.SourceError('todoist_credential_unwritable') from None

    def authorization(self):
        return 'Bearer ' + (self.signin['access_token'] if self.signin else self.key)

    def call(self, fields, again=True):
        """One Sync API request (form fields) and its answer."""
        return self.send('POST', API, urllib.parse.urlencode(fields).encode(), 'application/x-www-form-urlencoded', again)

    def task(self, task_id):
        """One open task read fresh, with its whole description and its deadline (GET /api/v1/tasks/{id}), or None when
        it isn't open there (done, or gone)."""
        try:
            return self.send('GET', TASKS + urllib.parse.quote(str(task_id), safe=''), None, None)
        except self.helpers.SourceError as error:
            if error.status == 404:
                return None
            raise

    def clear_deadline(self, task_id):
        """Take a task's deadline away (POST /api/v1/tasks/{id} with deadline_date null, as Todoist documents it)."""
        return self.send('POST', TASKS + urllib.parse.quote(str(task_id), safe=''), json.dumps({'deadline_date': None}).encode(), 'application/json')

    def send(self, method, url, data, content_type, again=True):
        """One request to Todoist and its answer (a JSON object). A sign-in that ran out is refreshed once."""
        headers = {'Authorization': self.authorization(), 'Accept': 'application/json', 'User-Agent': 'TheMachine/1'}
        if content_type:
            headers['Content-Type'] = content_type
        request = urllib.request.Request(url, method=method, data=data, headers=headers)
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
                    return self.send(method, url, data, content_type, again=False)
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


def projects_of(found, known, state):
    """{project id: {'shared', 'inbox', 'gone', 'named', 'machine'}}: what was known, with the answer's projects over
    it. The names are left out: 'named' is only what task_sync.adopt needs once (place_of; True from before: the one
    from before), and 'machine' is the side of The Machine's own ones, by their ids in the checkpoint (task_sync.adopt)."""
    out = {pid: {**p, 'named': 'former' if p.get('machine') is True else p.get('named')} for pid, p in known.items()}
    for p in found or ():
        if isinstance(p, dict) and p.get('id'):
            out[str(p['id'])] = {'shared': bool(p.get('shared')), 'inbox': bool(p.get('inbox_project')),
                                 'gone': bool(p.get('is_deleted') or p.get('is_archived')), 'named': task_sync.place_of(oneline(p.get('name'), 100))}
    own = task_sync.adopt(state, PROJECT_KEYS, {pid: p['named'] for pid, p in out.items() if not p['shared'] and not p['gone']})
    return {pid: {**p, 'machine': own.get(pid)} for pid, p in out.items()}


def theirs(item, owner, projects):
    """Whether a task is the owner's own: not in a shared project, not added by someone else, not The Machine's (its
    label). One they put in The Machine's own project is theirs, on that project's side (task_event)."""
    project = projects.get(str(item.get('project_id') or ''), {})
    if project.get('shared'):
        return False
    if item.get('added_by_uid') not in (None, '', owner) or (item.get('responsible_uid') not in (None, '', owner)):
        return False
    return LABEL not in [str(x).casefold() for x in item.get('labels') or ()] and not LINK.search(str(item.get('description') or ''))


def task_event(account, item, project, now, copy=False):
    """The todoist.task event of one task (deleted: gone at Todoist, its words not kept). now: when it was read. copy:
    one The Machine made (never brought in as the owner's)."""
    day, when, recurring = due_of(item)
    gone = bool(item.get('is_deleted'))
    at = stamp(item.get('completed_at') if item.get('checked') else None) or stamp(item.get('updated_at')) or stamp(item.get('added_at'))
    meta = {'provider': 'todoist', 'task_id': str(item['id']), 'project_id': str(item.get('project_id') or ''), 'inbox': bool(project.get('inbox')),
            'due': day, **({'due_at': when} if when else {}), 'recurring': recurring, 'done': bool(item.get('checked')), 'from_me': True,
            'completions': item.get('completed_count') if isinstance(item.get('completed_count'), int) else 0,
            'added_at': str(item.get('added_at') or ''), 'priority': item.get('priority') if isinstance(item.get('priority'), int) else 1,
            'source_url': 'https://app.todoist.com/app/task/' + str(item['id'])}
    if item.get('parent_id'):
        meta['parent_id'] = str(item['parent_id'])
    if copy:  # its labels and section too: moving sets the labels again with the owner's kept; arrange reads the section
        meta.update(machine=True, labels=[str(x) for x in item.get('labels') or ()][:50], section_id=str(item.get('section_id') or ''))
    elif project.get('machine'):
        meta['side'] = project['machine']  # the owner's own task in The Machine's Work or Personal project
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
    projects = projects_of(answer.get('projects'), {} if full else state.get('projects') or {}, state)
    sections_of(answer.get('sections'), state, places_of(projects))
    items =[i for i in answer.get('items') or () if isinstance(i, dict) and TASK_ID.fullmatch(str(i.get('id') or ''))]
    # the owner's tasks brought in before (their events): a later delete reaches them
    with store.connect() as db:
        known = task_sync.stored(db, 'todoist', account['id'], [i['id'] for i in items if not theirs(i, owner, projects)])
        links = task_sync.linked(db, 'todoist', account['id'])
        for item in items:  # moved to a shared project or given to someone else: the tie ends, nothing is written to it again
            if str(item['id']) in links and not item.get('is_deleted') and not writable(item, owner, projects):
                task_sync.unlink(db, 'todoist', account['id'], str(item['id']), at=stamp(helpers.now()).isoformat())
                links.pop(str(item['id']))
        copies = {k for k, link in links.items() if link['origin'] == 'machine'}
    events, now = [], stamp(helpers.now())
    for item in items:
        tid = str(item['id'])
        if tid in copies and not projects.get(str(item.get('project_id') or ''), {}).get('shared'):
            events.append(task_event(account, item, projects.get(str(item.get('project_id') or ''), {}), now, copy=True))
        elif theirs(item, owner, projects):
            events.append(task_event(account, item, projects.get(str(item.get('project_id') or ''), {}), now))
        elif tid in known:  # deleted, or no longer the owner's own (moved to a shared project, given away): it leaves
            events.append(task_event(account, {**item, 'is_deleted': True}, {}, now))
    if isinstance(answer.get('user'), dict):  # deadlines are Todoist Pro and Business only: Free gets a line in the description
        state['deadlines'] = bool(answer['user'].get('is_premium'))
    state.update(sync_token=str(answer.get('sync_token') or state.get('sync_token') or ''), projects=projects,
                 provider='todoist', writes=[], coverage_complete=True, coverage='Todoist caught up.')
    writing = abilities.actions_on(account)
    if writing:  # only what is decided from then on goes out (turned on again: abilities.check keeps when)
        state.setdefault('writes_since', now.isoformat())
    store.commit_page(account['id'], state, events)
    if writing:
        write(source, store, state, projects)
        store.commit_page(account['id'], state, [], record_sync=False, empty_receipt=False)  # where its copies go, kept
        if arrange(source, store, state, projects):
            store.commit_page(account['id'], state, [], record_sync=False, empty_receipt=False)  # its sections and order, kept
    return {'mode': 'full' if full else 'incremental', 'events': len(events), 'more': False}


def check(config, account, helpers):
    """A real read without storing anything: the sign-in or token works and says whose it is."""
    Source(config, account, helpers).verify()


def forget(config, account):
    """On disconnect (onboarding.disconnect): its sign-in or token goes, unless another account uses it. Its to-dos
    stay, and their tasks are no longer followed."""
    name = account.get('credential')
    if name and not any(a.get('credential') == name and a.get('id') != account.get('id') for a in config.get('accounts', [])):
        place = (config.get('credentials') or {}).pop(name, None)
        if place:
            Path(place).expanduser().unlink(missing_ok=True)


def writes_on(config, account, helpers, source=None):
    """No drafts for a run to write to Todoist: what goes there is write's, by itself."""
    return set()


# ------------------------------------------------------------------------------------------- The Machine's side

COMMANDS = {'close': 'item_close', 'reopen': 'item_uncomplete'}  # task_sync.to_push's asks, as Sync API commands ('park', 'back': moving)


def writable(item, owner, projects):
    """Whether The Machine may change a task: not in a shared project, not given to someone else."""
    return not projects.get(str(item.get('project_id') or ''), {}).get('shared') and item.get('responsible_uid') in (None, '', owner)


def write(source, store, state, projects):
    """One pass of what The Machine says in Todoist (task_sync.to_copy and to_push), through the client that just read
    it: copies of the to-dos it takes (task_sync.to_copy), moves between its two projects (to_move), then closes and
    reopens, each with its own uuid. Returns how many commands went."""
    config, account = source.config, source.account
    when, mine, accounts = stamp(source.helpers.now()), account['id'], config.get('accounts', [])
    at, since = when.isoformat(), max(state['writes_since'], str(account.get('writes_since') or ''))
    places = places_of(projects)
    with store.connect() as db:
        # its reads run outside the write lock (they can take long on a busy disk, and a press would wait behind
        # them): each reserve or unlink below is one statement and commits on its own; this account's syncs run one at a time
        db.isolation_level = None
        for sid in task_sync.to_copy(db, mine, accounts):
            task_sync.reserve(db, 'todoist', mine, sid, at=at)
        needs = {r[0] for r in db.execute(f'SELECT id FROM suggestions WHERE id IN {task_sync.for_you()}')}  # straight into Needs you
        news =task_sync.pending(db, 'todoist', mine, accounts)[:task_sync.COPY_MAX]
        moves = task_sync.to_move(db, 'todoist', mine, accounts, places)
        pushes = []
        for link, ask, mark in task_sync.to_push(db, 'todoist', mine, at, since, config.get('digest_at', '08:30')):
            if projects.get(str(json.loads(link['task_meta'] or '{}').get('project_id') or ''), {}).get('shared'):
                task_sync.unlink(db, 'todoist', mine, link['external_id'], at=at)  # its project is shared now: never written to
            else:
                pushes.append((link, ask, mark))
        titles = [(link, title) for link, title in task_sync.to_retitle(db, 'todoist', mine, accounts)
                  if not projects.get(str(json.loads(link['task_meta'] or '{}').get('project_id') or ''), {}).get('shared')]
    # the Work project from before is renamed also with nothing to send
    sides = {link['side'] for link in news} | {side for _, side in moves} | ({'work'} if state.get('rename') else set())
    targets = {side: destination(source, state, projects, side) for side in sorted(sides)}
    news = [link for link in news if targets[link['side']] is not False]
    commands = [adding(config, link, targets[link['side']], ((state.get('sections') or {}).get(targets[link['side']]) or {}).get('needs')
                       if link['suggestion_id'] in needs else None) for link in news]
    # a move again is harmless, so each pass's has its own uuid (one keyed by place alone would skip a later move back)
    commands += [{'type': 'item_move', 'uuid': command_id(link['external_id'], f'move:{targets[side]}:{at}'),
                  'args': {'id': link['external_id'], 'project_id': targets[side]}} for link, side in moves if targets[side]]
    updates, fresh_reads = {}, 0  # updates: (task id, mark): (its item_update's uuid, the mark with what it wrote, deadline to clear)
    for link, ask, mark in pushes:
        if ask in COMMANDS:
            commands.append({'type': COMMANDS[ask], 'uuid': command_id(link['external_id'], mark), 'args': {'id': link['external_id']}})
            continue
        fresh = None
        if task_sync.notes_wanted(link, ask):  # its description and deadline as they are now, whole: never from the clipped event
            if fresh_reads >= task_sync.FRESH_MAX:
                continue  # the next pass
            fresh_reads += 1
            fresh = source.task(link['external_id'])
        added, done, clear = moving(link, ask, mark, at, state.get('deadlines'), fresh, plain=bool(dashboard_link(config)))
        commands += added
        updates[(link['external_id'], mark)] = (added[-1]['uuid'], done, clear, 'deadline' in added[-1]['args'])
    # a to-do's new title (task_sync.to_retitle): read back, it is the to-do's own, so nothing is marked
    commands += [{'type': 'item_update', 'uuid': command_id(link['external_id'], f'title:{task_sync.title_print(title)}:{at}'),
                  'args': {'id': link['external_id'], 'content': title}} for link, title in titles]
    commands = commands[:100]  # Todoist's most per request: the rest goes next time
    if not commands:
        return 0
    answer = source.call({'commands': json.dumps(commands)})
    status, mapping, clears = answer.get('sync_status') or {}, answer.get('temp_id_mapping') or {}, []
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        for link in news:
            key = link['external_id'][len(task_sync.NEW):]
            real = str(mapping.get(key) or '')
            if status.get(key) == 'ok' and TASK_ID.fullmatch(real):
                task_sync.made(db, 'todoist', mine, key, real, at=at)
            elif refused(status.get(key)):
                task_sync.unlink(db, 'todoist', mine, link['external_id'], at=at)  # refused (a plan's task limit): never sent again
        for link, ask, mark in pushes:
            uuid_, done, clear, deadline = updates.get((link['external_id'], mark)) or (command_id(link['external_id'], mark), mark, False, False)
            result = status.get(uuid_)
            if deadline and isinstance(result, dict) and result.get('error_tag') == 'PREMIUM_ONLY':  # Todoist's own word for a paid feature
                state['deadlines'] = False  # no deadlines on this plan after all: next pass, a line in the description
            elif result == 'ok' or refused(result):  # a refused one (the task went meanwhile) is not tried again
                if clear and result == 'ok':
                    clears.append(link['external_id'])
                task_sync.mark(db, 'todoist', mine, link['external_id'], done, at=at)
    for tid in clears:  # only the deadline The Machine set, still as it set it (moving)
        with contextlib.suppress(source.helpers.SourceError):
            source.clear_deadline(tid)
    return len(commands)


def places_of(projects):
    """{project id: 'work' or 'personal'}: The Machine's own projects (their ids: task_sync.adopt), shared or gone
    ones left out."""
    return {pid: p['machine'] for pid, p in projects.items() if p.get('machine') and not p.get('shared') and not p.get('gone')}


def sections_of(found, state, places):
    """The Machine's sections (task_sync.GROUPS) in its own projects, as its checkpoint keeps them: {project id: {group:
    section id}}. One deleted or archived there is made again (its id kept as before_<group>, so that add is a new
    one); before The Machine made one, a section of the owner's own with its exact name is taken. Names are not kept,
    and no section is ever deleted there."""
    sections = state.setdefault('sections', {})
    for place in list(sections):
        if place not in places:
            del sections[place]
    for s in found or ():
        if not isinstance(s, dict) or not TASK_ID.fullmatch(str(s.get('id') or '')):
            continue
        sid, place = str(s['id']), str(s.get('project_id') or '')
        own = sections.get(place) or {}
        group = next((g for g in task_sync.GROUPS if own.get(g) == sid), None)
        if s.get('is_deleted') or s.get('is_archived'):
            if group:
                own[f'before_{group}'] = own.pop(group)
                state.get('order', {}).pop(place, None)  # its copies go in again
        elif not group and place in places:
            named = next((g for g, name in task_sync.GROUPS.items() if name == oneline(s.get('name'), 100)), None)
            if named and named not in own and f'before_{named}' not in own:
                sections.setdefault(place, own)[named] = sid
    return sections


TIDY_SQL = ("SELECT l.*,e.body,e.metadata FROM task_links l JOIN events e ON e.account_id=l.account_id AND e.source_id='task:'||l.external_id "
            "AND e.kind='todoist.task' AND e.deleted=0 WHERE l.service='todoist' AND l.account_id=? AND l.origin='machine' AND l.unlinked_at IS NULL "
            "AND l.external_id NOT LIKE 'new:%' ORDER BY l.created_at")


def arrange(source, store, state, projects):
    """The Machine's projects in the dashboard's order (task_sync.layout), in one request when something changed: each
    copy in its section, Needs you, Waiting, Later (made once in that order, then kept by id), and each section in
    order. A copy moves only when its group changed since The Machine last put it there, so one the owner moved stays
    until then; the order goes again only when it changed. Copies from before get their one link and lose the
    `machine` and `waiting` labels, once each, their description read fresh and whole first (task_sync.FRESH_MAX a
    pass). At most task_sync.ARRANGE_MAX moves a pass. Returns how many commands went."""
    config, account = source.config, source.account
    mine, at, places = account['id'], stamp(source.helpers.now()).isoformat(), places_of(projects)
    plain = bool(dashboard_link(config))
    with store.connect() as db:
        moving = {link['external_id'] for link, _ in task_sync.to_move(db, 'todoist', mine, config.get('accounts', []), places)}
        wanted = task_sync.layout(db, 'todoist', mine, places, config.get('digest_at', '08:30'))
        old = [dict(r) for r in db.execute(TIDY_SQL, (mine,))] if plain else []
    sections, written = state.setdefault('sections', {}), state.setdefault('order', {})
    commands, made, orders, room = [], {}, {}, task_sync.ARRANGE_MAX
    for place, groups in wanted.items():
        own, was = sections.setdefault(place, {}), written.get(place) or {}
        was_in = {tid: group for group, ids in was.items() for tid in ids}
        for n, group in enumerate(task_sync.GROUPS):
            items = [i for i in groups.get(group, ()) if i['external_id'] not in moving]  # its move to the other project first
            if not items:
                continue
            target = own.get(group)
            if group not in own:
                target = command_id(place, f"section:{group}:{own.get(f'before_{group}', '')}")  # the same until it is made
                commands.append({'type': 'section_add', 'uuid': target, 'temp_id': target,
                                 'args': {'name': task_sync.GROUPS[group], 'project_id': place, 'section_order': n + 1}})
                made[target] = (place, group)
            if not target:
                continue  # Todoist refused its section: they stay where they are
            ids, full = [i['external_id'] for i in items], False
            for item in items:
                if item['meta'].get('section_id') != target and was_in.get(item['external_id']) != group:
                    if not room:
                        full = True  # the rest, and this section's order, the next pass
                        break
                    commands.append({'type': 'item_move', 'uuid': command_id(item['external_id'], f'section:{target}:{at}'),
                                     'args': {'id': item['external_id'], 'section_id': target}})
                    room -= 1
            if ids != was.get(group) and not full:
                orders[(place, group)] = ids
    reorder = None
    if orders:
        rows = [{'id': tid, 'child_order': n + 1} for ids in orders.values() for n, tid in enumerate(ids)]
        reorder = command_id(mine, f"order:{at}:{hashlib.sha256(json.dumps(rows).encode()).hexdigest()[:16]}")
        commands.append({'type': 'item_reorder', 'uuid': reorder, 'args': {'items': rows}})
    reads = 0
    for row in old:
        tid, body, meta = row['external_id'], row['body'], json.loads(row['metadata'] or '{}')
        if projects.get(str(meta.get('project_id') or ''), {}).get('shared'):
            continue
        labels = meta.get('labels') or []
        before = task_sync.written(row)[2]
        if reads >= task_sync.FRESH_MAX or not (OLD_LINKS.search(body or '') or own_labels(labels, plain) != labels
                                               or task_sync.tidy_note(body, before) != (body or '')):
            continue
        reads += 1
        fresh = source.task(tid)
        if fresh is None:
            continue  # done or gone there
        text, labels = str(fresh.get('description') or ''), [str(x) for x in fresh.get('labels') or ()]
        args = {'id': tid, 'description': OLD_LINKS.sub(r'\1', task_sync.tidy_note(text, before)), 'labels': own_labels(labels, plain)}
        if (args['description'], args['labels']) != (text, labels):
            said = hashlib.sha256(json.dumps(args, sort_keys=True).encode()).hexdigest()[:16]
            commands.append({'type': 'item_update', 'uuid': command_id(tid, f'tidy:{said}'), 'args': args})
    if not commands:
        return 0
    answer = source.call({'commands': json.dumps(commands)})
    status, mapping = answer.get('sync_status') or {}, answer.get('temp_id_mapping') or {}
    for key, (place, group) in made.items():
        real = str(mapping.get(key) or '')
        if status.get(key) == 'ok' and TASK_ID.fullmatch(real):
            sections[place][group] = real
            sections[place].pop(f'before_{group}', None)
        elif refused(status.get(key)):
            sections[place][group] = None  # not asked again: its copies stay where they are
        else:
            orders = {k: v for k, v in orders.items() if k[0] != place}  # the next pass
    for (place, group), ids in orders.items():
        if status.get(reorder) == 'ok':
            written.setdefault(place, {})[group] = ids
    for place in list(written):  # what is gone from a project leaves its order
        if place not in wanted:
            del written[place]
        else:
            written[place] = {g: ids for g, ids in written[place].items() if wanted[place].get(g)}
    return len(commands)


def destination(source, state, projects, side):
    """Where copies of one side go (task_sync.PLACES): The Machine's own project for it, by its id whatever the owner
    calls it, made when first needed and again once deleted; the one from before renamed to the Work one, once. The
    Inbox on a plan with no room for it, or once the owner shared it (None: Todoist's default, the Inbox); False when
    Todoist can't say now."""
    name, kept = task_sync.PLACES[side], state.get(PROJECT_KEYS[side])
    known = projects.get(kept) if kept else None
    if known and not known.get('gone'):
        if known.get('shared'):
            return None  # shared: never there, other people read it
        if state.get('rename') == kept:  # renamed in place: its id and tasks stay
            key = command_id(kept, f'rename:{name}')
            answer = source.call({'commands': json.dumps([{'type': 'project_update', 'uuid': key, 'args': {'id': kept, 'name': name}}])})
            result = (answer.get('sync_status') or {}).get(key)
            if result == 'ok' or refused(result):  # refused: kept as it is, not asked again
                state.pop('rename')
        return kept
    if state.get('inbox_only'):
        return None
    # the same uuid until it is made (a lost answer makes it once); after the owner deleted it, one from the one before
    key = command_id(source.account.get('member_id') or source.account['id'], f'project:{kept or ""}' if side == 'work' else f'project:{side}:{kept or ""}')
    answer = source.call({'commands': json.dumps([{'type': 'project_add', 'uuid': key, 'temp_id': key, 'args': {'name': name}}])})
    result, real = (answer.get('sync_status') or {}).get(key), str((answer.get('temp_id_mapping') or {}).get(key) or '')
    if result == 'ok' and TASK_ID.fullmatch(real):
        state[PROJECT_KEYS[side]] = real
        projects[real] = {'shared': False, 'inbox': False, 'gone': False, 'machine': side}
        return real
    if refused(result):
        state['inbox_only'] = True  # the plan's project limit: copies go to the Inbox
        return None
    return False


def adding(config, link, project, section=None):
    """The item_add of one copy: its title, its due date (in the owner's time when it has a time) and one link back to
    the to-do as its description, in the project's Needs you section once it has one (arrange). Without a dashboard
    address to link to, the `machine` label instead: either keeps it from coming back as the owner's own (theirs)."""
    key, sid = link['external_id'][len(task_sync.NEW):], link['suggestion_id']
    root = dashboard_link(config)
    args = {'content': oneline(link['title'], 500) or 'To-do', 'labels': [] if root else [LABEL]}
    if project:
        args['project_id'] = project
        if section:
            args['section_id'] = section
    if link['due_at']:
        with contextlib.suppress(ValueError):
            args['due'] = {'date': dt.datetime.fromisoformat(link['due_at']).astimezone(local_tz()).strftime('%Y-%m-%dT%H:%M:%S')}
    if 'due' not in args and re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(link['due'] or '')):
        args['due'] = {'date': link['due']}
    if root:
        args['description'] = f'[Open in The Machine]({root}#card={sid})'
    return {'type': 'item_add', 'uuid': key, 'temp_id': key, 'args': args}


def own_labels(labels, plain):
    """A copy's labels without The Machine's own: the `waiting` one from before (its section says it now, arrange), and
    `machine` when its link marks it (plain: there is a dashboard address)."""
    drop = {task_sync.WAITING, LABEL} if plain else {task_sync.WAITING}
    return [str(x) for x in labels if str(x).casefold() not in drop]


def moving(link, ask, mark, at, deadlines, fresh, plain=False):
    """The commands that move a copy for its to-do (task_sync.to_push), the mark with what they write
    (task_sync.wrote) and whether a deadline The Machine set goes after them. 'park' moves its date to when the to-do
    is back and keeps the to-do's own due date as its deadline (Todoist Pro and Business, while the task has none of
    the owner's) or a line on top of its description; its Waiting or Later section says why (arrange). 'back' puts
    its date back and takes away only what The Machine added, as it added it. fresh: the task read just now
    (Source.task), else None: then its description and deadline stay as they are, only its date and labels move.
    One that an older version closed for this is opened first. Each pass's own uuid, and each wording's (a deadline
    refused, then a line): the same move again later is a new one. plain: own_labels'."""
    tid, meta = link['external_id'], json.loads(link['task_meta'] or '{}')
    real, real_time = task_sync.local_due(link['due'], link['due_at'])
    day, time = task_sync.landing(link['away']['until']) if ask == 'park' else (real, real_time)
    labels = own_labels(meta.get('labels', [LABEL]), plain)
    args = {'id': tid, 'due': {'date': time or day} if day else None, 'labels': labels}
    before = task_sync.written(link)[2]
    ours = next((x[len(task_sync.DEADLINE):] for x in before if x.startswith(task_sync.DEADLINE)), None)
    added, clear = [], False
    if fresh is not None:
        deadline = fresh.get('deadline') if isinstance(fresh.get('deadline'), dict) else {}
        current = str(deadline.get('date') or '') or None
        lines = []
        if ask == 'park' and real and real != day:
            if deadlines and current in (None, ours):  # never over a deadline of the owner's
                if current != real:
                    args['deadline'] = {'date': real}
                added.append(task_sync.DEADLINE + real)
            elif not plain:
                lines = [task_sync.due_line(real, real_time)]
        clear = bool(ours) and current == ours and not added  # The Machine's own deadline, unchanged since: it goes
        text = str(fresh.get('description') or '')
        described = task_sync.noted(text, lines, [x for x in before if not x.startswith(task_sync.DEADLINE)])
        if described != text:
            args['description'] = described
        added += lines
    out = [{'type': 'item_uncomplete', 'uuid': command_id(tid, f'{mark}:open:{at}'), 'args': {'id': tid}}] if link['reopen'] else []
    shown = due_of(args)
    said = hashlib.sha256(json.dumps(args, sort_keys=True).encode()).hexdigest()[:16]  # another try says something else: a new uuid
    return [*out, {'type': 'item_update', 'uuid': command_id(tid, f'{mark}:{at}:{said}'), 'args': args}], \
        task_sync.wrote(mark, shown[1] or shown[0], added), clear


def command_id(task_id, mark):
    """The uuid of one change to one task: the same change always has the same one, so Todoist runs it once."""
    return str(uuid.UUID(bytes=hashlib.sha256(f'{task_id}:{mark}'.encode()).digest()[:16], version=4))


def refused(result):
    """A command Todoist turned down for good (an error that isn't a rate limit or a server error): not sent again."""
    code = result.get('http_code') if isinstance(result, dict) else None
    return isinstance(result, dict) and not (isinstance(code, int) and (code == 429 or code >= 500))
