"""TickTick Open API. task_sync owns which tasks become to-dos and what gets written back."""
import base64
import datetime as dt
import hashlib
import http.client
import json
import math
import re
import secrets
import urllib.error
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from machine import abilities
from machine.ai.reach import retry_after
from connectors.todoist import NoRedirect, forget as forget_key, oneline, stamp
from machine.config import LOG
from machine.dashboard_link import dashboard_link
from machine import message_seal
from machine.todos import task_sync
from machine.timeutil import local_tz

APP = 'TickTick'
SERVICE = 'ticktick'
KIND = task_sync.kind_of(SERVICE)
KINDS = {KIND: 'TickTick task'}
VIEWS = {KIND: 'card'}
SETUP = {
    'label': APP, 'what': 'Tasks and to-dos sync both ways, Done included.',
    'account': {'id': SERVICE, 'service': SERVICE, 'transport': 'api', 'boundary': 'personal',
                'credential': SERVICE, 'poll_seconds': 300},
    'secret': 'TickTick API token',
    'note': 'In TickTick, open Settings, then Account, then API Token. Copy the token and paste it here.',
    'hints': {'ticktick_signin_expired': 'TickTick asks you to sign in again',
              'ticktick_unauthorized': 'TickTick didn’t accept that token',
              'ticktick_credential_unavailable': 'Connect TickTick again'},
    'errors': {'ticktick_signin_expired': ('TickTick didn’t accept that sign-in', 'sign in with TickTick again'),
               'ticktick_unauthorized': ('TickTick didn’t accept that token', 'copy it again from TickTick and paste it here'),
               'ticktick_credential_unavailable': ('That doesn’t look like a TickTick API token', 'copy it again from TickTick and paste it here'),
               'ticktick_network': ('TickTick didn’t answer', 'try again in a minute'),
               'ticktick_already_connected': ('That TickTick account is already connected', 'sign in with another TickTick account to add it'),
               'ticktick_identity_unverified': ('Couldn’t verify this is the same TickTick account', 'add it as another TickTick account'),
               'account_identity_mismatch': ('That sign-in is for another TickTick account', 'add it as another TickTick account')},
}
API = 'https://api.ticktick.com/open/v1/'
REVOKE = 'https://api.ticktick.com/oauth/revoke'
INBOX = 'inbox'
LIMIT = 200
PROJECT_PAGES = 5
PROJECTS_PER_PASS = 10
PROBES_PER_PASS = 12
COMPLETED_READS = 8
COMPLETED_DAYS = 30
COMPLETION_POLL = 60
MAX_RESPONSE = 10_000_000
PROJECT_KEYS = {'work': 'project_id', 'personal': 'personal_project_id'}
ID = re.compile(r'[A-Za-z0-9_-]{1,128}')
TOKEN = re.compile(r'[\x21-\x7e]{8,4000}')
MARKER = re.compile(r'^tm:([a-f0-9-]{36})\r?$', re.M)


def identifier(value):
    return isinstance(value, str) and bool(ID.fullmatch(value))


def key_of(task_id):
    # The self-built ticktic already uses this source key. Keep evidence ids and ties through the update.
    return hashlib.sha256(task_id.encode()).hexdigest()


def create_id(key):
    return key.replace('-', '')[:24]  # the batch add takes a Task, including its id


def sign_in(value, at):
    """The website's sealed delivery, or its normalized disk form. No refresh grant."""
    if not isinstance(value, dict) or not isinstance(value.get('access_token'), str) or not TOKEN.fullmatch(value['access_token']):
        return None
    scope = value.get('scope') or 'tasks:read tasks:write'
    if not isinstance(scope, str) or not {'tasks:read'} <= set(scope.split()) <= {'tasks:read', 'tasks:write'}:
        return None
    expiry = value.get('expires_at')
    if expiry is None and isinstance(value.get('expires_in'), (int, float)) and not isinstance(value['expires_in'], bool):
        expiry = at + value['expires_in']
    if expiry is not None and (type(expiry) not in (int, float) or not 0 < expiry <= 2**53):
        return None
    if value.get('token_type') and str(value['token_type']).casefold() != 'bearer':
        return None
    return {'access_token': value['access_token'], 'scope': scope, **({'expires_at': int(expiry)} if expiry else {})}


def seal_signin(config, value):
    """The access token on disk uses the Machine's existing message key."""
    sealed = message_seal.Sealer(message_seal.load_key(config['database'], create=True)).seal(json.dumps(value))
    return 'sealed:' + base64.b64encode(sealed).decode()


def credential(config, account, helpers):
    try:
        raw = helpers.credential(config, account.get('credential') or SERVICE)
        if variable := account.get('credential_variable'):
            raw = next((line.partition('=')[2].strip().strip('"\'') for line in raw.splitlines()
                        if line.partition('=')[0].strip() == variable), '')
        if raw.startswith('sealed:'):
            sealed = base64.b64decode(raw.removeprefix('sealed:'), validate=True)
            if not message_seal.is_sealed(sealed):
                raise ValueError
            raw = message_seal.Sealer(message_seal.load_key(config['database'], create=False)).open(sealed)
        if raw.startswith('{'):
            value = sign_in(json.loads(raw), stamp(helpers.now()).timestamp())
            if value:
                return value
        elif TOKEN.fullmatch(raw):
            return {'access_token': raw}
    except (KeyError, OSError, ValueError, message_seal.SealError):
        pass
    raise helpers.SourceError('ticktick_credential_unavailable', 401)


def forget(config, account, helpers):
    """On disconnect (onboarding.disconnect): the kept sign-in goes, unless another account uses it, and TickTick is asked
    to withdraw it. A pasted API token stays valid there: the owner may use it elsewhere. No answer never blocks the disconnect."""
    name = account.get('credential') or SERVICE
    if any((a.get('credential') or SERVICE) == name and a.get('id') != account.get('id') for a in config.get('accounts', [])
           if a.get('service') == SERVICE or a.get('credential')):
        return
    try:
        auth = credential(config, account, helpers)
    except helpers.SourceError:
        auth = {}
    forget_key(config, account)
    if 'scope' not in auth:
        return
    line = 'tm' + secrets.token_hex(16)
    body = f'--{line}\r\nContent-Disposition: form-data; name="token"\r\n\r\n{auth["access_token"]}\r\n--{line}--\r\n'
    try:
        urllib.request.build_opener(NoRedirect()).open(urllib.request.Request(REVOKE, data=body.encode(), method='POST', headers={
            'Content-Type': 'multipart/form-data; boundary=' + line}), timeout=5).close()
    except (OSError, http.client.HTTPException) as error:
        LOG.info('ticktick sign-in not withdrawn error=%s', type(error).__name__)


def day_time(item):
    value = item.get('dueDate') or item.get('startDate')
    when = stamp(value)
    if not when:
        return None, None
    if item.get('isAllDay'):
        try:
            when = when.astimezone(ZoneInfo(item['timeZone']))
        except (KeyError, ValueError, TypeError, ZoneInfoNotFoundError):
            pass  # keep the calendar day in the supplied offset
        return when.date().isoformat(), None
    return when.astimezone(local_tz()).date().isoformat(), when.astimezone(dt.timezone.utc).isoformat(timespec='minutes')


def api_time(when):
    return when.strftime('%Y-%m-%dT%H:%M:%S%z')


def date_fields(day, timed, zone):
    if not day:
        return {'startDate': None, 'dueDate': None, 'isAllDay': False}
    when = dt.datetime.fromisoformat(timed or day)
    if not when.tzinfo:
        when = when.replace(tzinfo=zone)
    return {'startDate': api_time(when), 'dueDate': api_time(when), 'isAllDay': not timed, 'timeZone': str(zone)}


class Source:
    def __init__(self, config, account, helpers, auth=None):
        self.config, self.account, self.helpers = config, account, helpers
        self.at = stamp(helpers.now())
        self.auth = auth if auth is not None else credential(config, account, helpers)
        if self.auth.get('expires_at', math.inf) <= self.at.timestamp():
            raise helpers.SourceError('ticktick_signin_expired', 401)
        self.opener = urllib.request.build_opener(NoRedirect())

    def call(self, endpoint, body=None, method=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(API + endpoint, data=data, method=method or ('POST' if data is not None else 'GET'),
                                     headers={'Authorization': 'Bearer ' + self.auth['access_token'],
                                              'Accept': 'application/json', 'Content-Type': 'application/json'})
        try:
            with self.opener.open(req, timeout=20) as response:
                raw = response.read(MAX_RESPONSE + 1)
            if len(raw) > MAX_RESPONSE:
                raise self.helpers.SourceError('ticktick_response_too_large')
            return json.loads(raw) if raw else None
        except urllib.error.HTTPError as error:
            delay = None
            if error.code == 429:
                try:
                    delay = retry_after(error.headers.get('Retry-After', '') if error.headers else '', now=self.at)
                except (TypeError, ValueError, OverflowError):
                    pass  # an invalid Retry-After still gets the default pause
            error.close()
            if error.code == 401:
                category = 'ticktick_signin_expired' if 'scope' in self.auth else 'ticktick_unauthorized'
                raise self.helpers.SourceError(category, 401) from None
            raise self.helpers.SourceError('ticktick_http', error.code, retry_after=max(1, min(delay if delay is not None else 60, 86400))
                                           if error.code == 429 else None) from None
        except (OSError, http.client.HTTPException):
            raise self.helpers.SourceError('ticktick_network') from None
        except (ValueError, UnicodeError, RecursionError):
            raise self.helpers.SourceError('ticktick_invalid_json') from None

    def rows(self, answer, limit=None):
        if not isinstance(answer, list) or (limit and len(answer) > limit) or not all(
                isinstance(row, dict) and identifier(row.get('id')) for row in answer):
            raise self.helpers.SourceError('ticktick_invalid_page')
        return answer

    def projects(self):
        out = {}
        for page in range(PROJECT_PAGES):
            rows = self.rows(self.call(f'project?offset={page * LIMIT}&limit={LIMIT}'), LIMIT)
            out.update((p['id'], p) for p in rows)
            if len(rows) < LIMIT:
                return out
        raise self.helpers.SourceError('ticktick_too_many_projects')

    def members(self, pid):
        """Only a confirmed private list can contribute tasks or receive a copy."""
        try:
            rows = self.call(f'project/{pid}/members')
        except self.helpers.SourceError as error:
            if error.status in (403, 404) or (pid == INBOX and error.status == 400):
                return None, None  # cannot inspect this project, which doesn't prove it became shared
            raise
        if not isinstance(rows, list) or not all(isinstance(r, dict) and type(r.get('self')) is bool for r in rows):
            raise self.helpers.SourceError('ticktick_invalid_page')
        return not any(not r['self'] for r in rows), next(
            (r['username'] for r in rows if r['self'] and isinstance(r.get('username'), str) and r['username']), None)

    def project_data(self, pid):
        try:
            data = self.call(f'project/{pid}/data')
        except self.helpers.SourceError as error:
            if error.status in (403, 404):
                return None, []
            raise
        if not isinstance(data, dict):
            raise self.helpers.SourceError('ticktick_invalid_page')
        rows, project = self.rows(data.get('tasks')), data.get('project')
        if project is None:
            # The Inbox comes without its project. Its own id is only on its tasks, so an empty one has none to give.
            named = {row.get('projectId') for row in rows} or {pid}
            project = {'id': named.pop()} if len(named) == 1 else None
        if not isinstance(project, dict) or not identifier(project.get('id')) or pid not in (INBOX, project['id']):
            raise self.helpers.SourceError('ticktick_invalid_page')
        return project['id'], rows

    def task(self, pid, tid):
        try:
            got = self.call(f'project/{pid}/task/{tid}')
        except self.helpers.SourceError as error:
            if error.status in (403, 404):
                return None, error.status
            raise
        if not isinstance(got, dict) or got.get('id') != tid or got.get('projectId') != pid:
            raise self.helpers.SourceError('ticktick_invalid_page')
        return got, 200

    def completed(self, projects, since=None):
        """Split only capped time windows, with a fixed ceiling on calls and no claim of coverage from a cap."""
        if not projects:
            return [], True
        top = self.at.replace(microsecond=0) + dt.timedelta(seconds=1)
        if since is not None:
            rows = self.completed_window(projects, since, top)
            return rows, len(rows) < LIMIT
        windows, found = [(top - dt.timedelta(days=COMPLETED_DAYS), top)], {}
        for _ in range(COMPLETED_READS):
            if not windows:
                return list(found.values()), True
            start, end = windows.pop()
            rows = self.completed_window(projects, start, end)
            found.update(((row['id'], row.get('completedTime')), row) for row in rows)
            if len(rows) == LIMIT:
                middle = start + (end - start) // 2
                middle = middle.replace(microsecond=0)
                if middle <= start:
                    return list(found.values()), False
                windows.extend(((start, middle), (middle, end)))
        return list(found.values()), not windows

    def completed_window(self, projects, start, end):
        return self.rows(self.call('task/completed', {'projectIds': projects, 'startDate': api_time(start), 'endDate': api_time(end)}), LIMIT)


def allowed(item, projects):
    pid = item.get('projectId')
    return isinstance(pid, str) and pid in projects and item.get('kind') != 'NOTE' and (
        not item.get('assigneeUsername') or item.get('assigneeUsername') == projects[pid])


def event_of(aid, key, item, before, at, sides, copy, completions):
    day, timed = day_time(item)
    pid, tid = item['projectId'], item['id']
    done = item.get('status') in (-1, 2)
    completed = stamp(item.get('completedTime'))
    meta = {'provider': SERVICE, 'task_id': key, 'remote_id': tid, 'project_id': pid, 'due': day,
            'due_at': timed, 'done': done, 'recurring': bool(item.get('repeatFlag') or before.get('recurring') and done),
            'completions': completions, 'from_me': True, 'added_at': before.get('added_at', at),
            'source_url': 'https://ticktick.com/webapp/', 'sort_order': item.get('sortOrder'),
            **({'machine': True} if copy else {'side': sides[pid]} if pid in sides else {})}
    if created := stamp(item.get('createdTime')):
        meta['created_at'] = created.isoformat()
    if scheduled := stamp(item.get('dueDate') or item.get('startDate')):
        meta['scheduled_at'] = scheduled.isoformat()
    for name in ('completion_at', 'occurrence_of', 'completion_by_machine', 'occurrence_ambiguous', 'completion_ids',
                 'repeat_seen_at', 'repeat_close_observed_at'):
        if name in before:
            meta[name] = before[name]
    if meta['recurring'] and not done:
        meta.setdefault('repeat_seen_at', at)
    if before.get('seen_open') or not done:
        meta['seen_open'] = True
    title = oneline(item.get('title'), 500) or 'TickTick task'
    body = '\n\n'.join(str(item[k]).strip() for k in ('content', 'desc') if item.get(k))[:4000]
    if copy:
        body = MARKER.sub('', body).strip()
    return {'account_id': aid, 'source_id': task_sync.SOURCE + key, 'kind': KIND, 'title': title, 'body': body,
            'occurred_at': completed.isoformat() if done and completed else at, 'metadata': meta, 'deleted': False, 'reviewed': True}


def gone_event(aid, key, at):
    return {'account_id': aid, 'source_id': task_sync.SOURCE + key, 'kind': KIND, 'occurred_at': at,
            'title': '', 'body': '', 'metadata': {}, 'deleted': True, 'reviewed': True, 'gone': 'deleted'}


def read_inbox(source, catalog, fallback=None):
    inbox = source.rows(source.call('task/filter', {'projectIds': [INBOX], 'status': [0]}), LIMIT)
    inbox_ids = {row.get('projectId') for row in inbox if identifier(row.get('projectId'))}
    if len(inbox_ids) > 1 or inbox_ids.intersection(catalog.keys() - {INBOX}):
        raise source.helpers.SourceError('ticktick_invalid_page')
    inbox_id = next(iter(inbox_ids), None)
    complete = True
    if len(inbox) == LIMIT or inbox_id is None:
        found, more = source.project_data(inbox_id or fallback or INBOX)
        if found and found not in (INBOX, inbox_id) and inbox_id is not None:
            raise source.helpers.SourceError('ticktick_invalid_page')
        if found in catalog and found != INBOX:
            raise source.helpers.SourceError('ticktick_invalid_page')
        inbox_id = inbox_id or found
        complete &= found is not None
        inbox.extend(more)
        if not found and len(inbox) == LIMIT:
            # Positive observations only: undone has a 14-day range and can't prove absence (especially undated).
            top = source.at + dt.timedelta(days=7)
            inbox.extend(source.rows(source.call('task/undone', {'projectIds': [INBOX],
                                                                'startDate': api_time(top - dt.timedelta(days=13)),
                                                                'endDate': api_time(top)})))
    return inbox, inbox_id if inbox_id != INBOX else None, complete


def identity(account, state=None):
    state = state or {}
    return {**account.get('ticktick_identity', {}), **state.get('ticktick_identity', {}),
            'inbox': next((pid for pid in (state.get('inbox_id'), account.get('member_id')) if pid and pid != INBOX), None),
            'projects': set(account.get('ticktick_identity', {}).get('projects', ())) |
            set(state.get('ticktick_identity', {}).get('projects', ())) |
            {state[k] for k in PROJECT_KEYS.values() if identifier(state.get(k)) and state[k] != INBOX}}


def observed_identity(source, inbox_id, members):
    users = {key_of(name) for _, name in members.values() if name}
    if len(users) > 1:
        raise source.helpers.SourceError('ticktick_invalid_page')
    return {'inbox': inbox_id, 'username': next(iter(users), None),
            'projects': {pid for pid, (own, _) in members.items() if own and pid not in (inbox_id, INBOX)}}


def identity_match(kept, found):
    for key in ('inbox', 'username'):
        if kept.get(key) and found.get(key):
            return kept[key] == found[key]
    return True if kept['projects'] & found['projects'] else None


def read_open(source, state, catalog):
    """One bounded slice of projects. A capped filter falls back to each private project's complete data."""
    candidates = sorted(pid for pid, p in catalog.items() if p.get('kind') != 'NOTE' and not p.get('closed') and pid != INBOX)
    offset = state.get('project_offset', 0)
    offset = offset if offset < len(candidates) else 0
    group = candidates[offset:offset + PROJECTS_PER_PASS]
    following = offset + len(group)
    state['project_offset'] = following if following < len(candidates) else 0
    kept = identity(source.account, state)
    inbox, seen_inbox, complete = read_inbox(source, catalog, kept['inbox'])
    inbox_id = seen_inbox or kept['inbox'] or INBOX
    members = {pid: source.members(pid) for pid in group}
    members[inbox_id] = source.members(seen_inbox or INBOX)
    found = observed_identity(source, seen_inbox, members)
    if identity_match(kept, found) is False:
        raise source.helpers.SourceError('account_identity_mismatch')
    state['ticktick_identity'] = {'username': found['username'] or kept.get('username'),
                                  'projects': sorted((kept['projects'] & catalog.keys()) | found['projects'])}
    state['inbox_id'] = inbox_id
    private = {pid: members[pid][1] for pid in group if members[pid][0]}
    shared = {pid for pid in group if members[pid][0] is False}
    complete &= len(private) + len(shared) == len(group)
    rows = source.rows(source.call('task/filter', {'projectIds': sorted(private), 'status': [0]}), LIMIT) if private else []
    if len(rows) == LIMIT:
        for pid in private:
            full, more = source.project_data(pid)
            complete &= full is not None
            rows.extend(more)
    # The Inbox is personal, including the documented Inbox alias on accounts that cannot inspect its members.
    private[inbox_id] = members[inbox_id][1]
    named = {pid: task_sync.place_of(catalog[pid].get('name')) for pid in private if pid in catalog}
    # All candidates need a look before adopting by name. On a larger account, record only confirmed exact names.
    for pid, side in named.items():
        if side in PROJECT_KEYS and not state.get(PROJECT_KEYS[side]) and not state.get('adopted'):
            state[PROJECT_KEYS[side]] = pid
    if not state['project_offset']:
        state['adopted'] = True
    sides = {state[key]: side for side, key in PROJECT_KEYS.items() if state.get(key) in private}
    confirmed = state.get('completion_projects', {})
    state['completion_projects'] = {**{pid: owner for pid, owner in confirmed.items() if pid in candidates and pid not in group},
                                    **{pid: key_of(owner) if owner else None for pid, owner in private.items() if members[pid][0]}}
    all_open = complete and len(candidates) == len(group)
    return rows + inbox, private, sides, shared, all_open, all_open and len(private) == len(catalog.keys() - {INBOX}) + 1


def probe_slice(state, name, keys):
    offset = state.get(name, 0)
    offset = offset if offset < len(keys) else 0
    group = keys[offset:offset + PROBES_PER_PASS]
    state[name] = offset + len(group) if offset + len(group) < len(keys) else 0
    return group


def copy_marker(item):
    match = MARKER.search(str(item.get('content') or ''))
    return match[1] if match else None


def completion_rows(rows, eligible):
    evidence = {}
    earliest = dt.datetime.min.replace(tzinfo=dt.timezone.utc)
    for item in rows:
        if item.get('status') == 2 and eligible(item):
            key = key_of(item['id'])
            if key not in evidence or (stamp(item.get('completedTime')) or earliest) > (
                    stamp(evidence[key].get('completedTime')) or earliest):
                evidence[key] = item
    return evidence


def repeat_completions(source, state, known, current, evidence):
    """Attach finished copies to a series. A same-id completion remains valid for older responses.

    current contains open task metadata, with fresh observations taking precedence over stored list and date.
    Positive evidence may be used with partial coverage, but never across lists or an ambiguous creation time.
    """
    groups = {}
    for key, meta in current.items():
        if created := stamp(meta.get('created_at')):
            groups.setdefault((meta['project_id'], created), []).append(key)
            previous = known.get(key, {}).get('project_id')
            if previous and previous != meta['project_id']:
                groups.setdefault((previous, created), []).append(key)
    series, copies, settled = {}, {}, []
    horizon = source.at - dt.timedelta(days=COMPLETED_DAYS)
    upgrade = stamp(state['repeat_tracking_since'])
    attempts = state.get('close_attempts', {})
    for copy, item in evidence.items():
        when = stamp(item.get('completedTime'))
        if not when or not horizon <= when <= source.at:
            continue
        old = known.get(copy, {})
        if old.get('occurrence_ambiguous'):
            continue
        due = stamp(item.get('dueDate') or item.get('startDate'))
        if copy in current:
            key = copy
        elif old.get('occurrence_of'):
            key = old['occurrence_of']
            copies[copy] = {k: old[k] for k in ('occurrence_of', 'completion_by_machine') if k in old}
        elif (copy in known and (not old.get('done') or old.get('seen_open'))) or item.get('repeatFlag'):
            continue
        else:
            matches = groups.get((item['projectId'], stamp(item.get('createdTime'))), [])
            if len(matches) > 1:
                # Use the last schedule before this read, if still in the same list.
                dates = {k: stamp((known[k] if k in known and known[k].get('project_id') == item['projectId']
                                   else current[k]).get('scheduled_at')) for k in matches}
                matches = [k for k, date in dates.items() if due and date == due] if all(dates.values()) else []
                if len(matches) != 1:
                    copies[copy] = {'occurrence_ambiguous': True}
            if len(matches) != 1:
                continue
            key = matches[0]
        meta = current.get(key, {})
        if meta and meta['project_id'] != item['projectId']:
            if not old.get('occurrence_of'):
                copies[copy] = {'occurrence_ambiguous': True}  # never reassign this row after forgetting the old list
            continue
        if not meta.get('recurring'):
            continue
        if copy != key:
            copies.setdefault(copy, {'occurrence_of': key})
        before = known.get(key, {})
        if before.get('legacy_unverified'):
            continue
        floor = (stamp(before.get('repeat_seen_at')) or upgrade) if before else source.at
        attempt = attempts.get(key)
        if attempt:
            old_date, mark, sent_at = attempt
            if old_date is not None and list(day_time(item)) == old_date and when >= stamp(sent_at):
                settled.append((None, key, mark, sent_at))
                del attempts[key]
                if copy != key:
                    copies[copy]['completion_by_machine'] = True
                continue
        if when <= max(upgrade, floor) or copy in before.get('completion_ids', {}) or copies.get(copy, {}).get('completion_by_machine'):
            continue
        # A previously seen same-id completion was counted under the old format, even without its occurrence ID.
        if copy == key and when <= (stamp(before.get('completion_at')) or horizon):
            continue
        series.setdefault(key, {})[copy] = when.isoformat()
    return series, copies, settled


def count_repeats(meta, added, at):
    seen = {key: when for key, when in meta.get('completion_ids', {}).items()
            if stamp(when) >= at - dt.timedelta(days=COMPLETED_DAYS)}
    seen.update(added)
    if seen or 'completion_ids' in meta:
        meta['completion_ids'] = seen
    if added:
        meta['completions'] = int(meta.get('completions') or 0) + len(added)
        meta['completion_at'] = max(filter(None, (meta.get('completion_at'), *added.values())), key=stamp)


def awaiting_repeat_date(meta, additions, evidence):
    """A completed occurrence can arrive before a snapshot of the next schedule."""
    scheduled = stamp(meta.get('scheduled_at'))
    for key in additions:
        item = evidence[key]
        due = stamp(item.get('dueDate') or item.get('startDate'))
        if not scheduled or not due or due >= scheduled:
            return True
    return False


def mark_settled(db, aid, links, key, mark, sent_at):
    if key in links and task_sync.pushed_of(links[key])[1] < sent_at:
        task_sync.mark(db, SERVICE, aid, key, mark, at=sent_at)


def read_tasks(source, state, catalog, known, links):
    opened, private, sides, nonprivate, full_open, missing_safe = read_open(source, state, catalog)
    done, full_done = source.completed(sorted(private))
    evidence = completion_rows(done, lambda item: allowed(item, private))
    current = {key: row for row in opened if allowed(row, private) and row.get('status') == 0
               and not known.get(key := key_of(row['id']), {}).get('occurrence_of')}
    missing = []
    restricted = {key_of(item['id']) for item in opened if not allowed(item, private)}
    uncertain_repeats = {key for key, item in evidence.items() if not full_open and key not in current and
                         (item.get('repeatFlag') or known.get(key, {}).get('recurring'))}
    # A targeted read can prove a completion outside the history window. A 404 proves deletion only after full
    # coverage, and only when the task couldn't have moved somewhere we can't safely read.
    probes = sorted(uncertain_repeats | {k for k in known if k not in current and k not in evidence and not known[k].get('done')})
    for key in probe_slice(state, 'probe_offset', probes):
        before = known.get(key, {})
        tid = before.get('remote_id') or evidence.get(key, {}).get('id')
        pid = before.get('project_id') or evidence.get(key, {}).get('projectId')
        if not identifier(tid) or not identifier(pid) or (pid not in private and (pid in catalog or not missing_safe)):
            continue
        item, status = source.task(pid, tid)
        if item and allowed(item, private):
            current[key] = item
        elif item:
            restricted.add(key)
        elif status == 404 and missing_safe and full_done:
            missing.append(key)
    pending = {k.removeprefix(task_sync.NEW) for k in links if k.startswith(task_sync.NEW)}
    attempts = state.get('create_attempts', {})
    for old in attempts.keys() - pending:
        attempts.pop(old)
    # Check a lost create by its id AND marker even when another list was unreadable. A 404 at the old
    # address cannot rule out a move, so it never authorizes a second create.
    found = {key: item for key, item in evidence.items() if key not in restricted and (key not in uncertain_repeats or key in current)}
    seen = {copy_marker(item) for item in (*current.values(), *found.values())}
    probes = sorted(key for key, pid in attempts.items() if pid in private and key not in seen)
    for key in probe_slice(state, 'create_probe_offset', probes):
        try:
            item, _ = source.task(attempts[key], create_id(key))
        except source.helpers.SourceError as error:
            if error.category == 'ticktick_network' or (error.status or 0) >= 500:
                continue
            raise
        if item and copy_marker(item) == key and allowed(item, private):
            current[key_of(item['id'])] = item
    aid, at = source.account['id'], source.at.isoformat()
    anchors = {key: meta for key, meta in known.items() if not meta.get('done') and meta.get('project_id') in private}
    anchors.update({key: {'project_id': item['projectId'], 'created_at': item.get('createdTime'),
                          'scheduled_at': item.get('dueDate') or item.get('startDate'), 'recurring': bool(item.get('repeatFlag'))}
                    for key, item in current.items() if item.get('status') == 0})
    anchors = {key: (meta if key in current and current[key].get('status') == 0 else {**meta, 'recurring': False})
               for key, meta in anchors.items()}
    closing = state.get('close_attempts', {}).copy()
    additions, occurrences, settled = repeat_completions(source, state, known, anchors, found)
    events = []
    visible = {}
    for key, item in {**found, **current}.items():
        before = known.get(key) or {}
        marker = copy_marker(item)
        own = (links.get(key) or {}).get('origin') == 'machine' or before.get('machine')
        arriving = marker if marker in pending and key not in occurrences else None
        if arriving:
            settled.append((arriving, key))
            state.get('create_attempts', {}).pop(arriving, None)
        if marker and not arriving and not own and key not in occurrences:
            continue  # a historical or disconnected Machine copy
        comps = int(before.get('completions') or 0)
        first = before or {'added_at': at if state.get('caught_up') else ''}
        if before.get('recurring') and 'repeat_seen_at' not in before:
            first = {**first, 'repeat_seen_at': state['repeat_tracking_since']}
        event = event_of(aid, key, item, first, at, sides, bool(own or arriving or marker), comps)
        meta = event['metadata']
        meta.update(occurrences.get(key, {}))
        count_repeats(meta, additions.get(key, {}), source.at)
        still_due = awaiting_repeat_date(meta, additions.get(key, {}), found)
        if not meta['done'] and (still_due or before.get('next_due_unconfirmed') and meta.get('scheduled_at') == before.get('scheduled_at')):
            meta['next_due_unconfirmed'] = True
        if key in closing:
            old_date, mark, sent_at = closing[key]
            moved_on = old_date is not None and list(day_time(item)) != old_date
            if moved_on:
                meta['repeat_close_observed_at'] = sent_at
            if key in state['close_attempts']:
                if meta['done'] or moved_on:
                    settled.append((None, key, mark, sent_at))
                if meta['done'] or old_date is None or (source.at - stamp(sent_at)).days >= COMPLETED_DAYS:
                    del state['close_attempts'][key]
        if key in state.get('update_attempts', {}):
            expected, mark, sent_at = state['update_attempts'].pop(key)
            if expected == update_fingerprint(item):
                settled.append((None, key, mark, sent_at))
                if mark.startswith('back:'):
                    state.get('parked_due', {}).pop(key, None)
        visible[key] = item
        meta['text_fingerprint'] = task_sync.title_print(event['title'] + '\n' + event['body'])
        if before != meta:  # a steady snapshot isn't a new reading
            events.append(event)
    # No write goes to unconfirmed tasks. Restrictions end a tie without declaring a deleted copy Not needed.
    excluded = restricted | {key_of(item['id']) for item in done if not allowed(item, private)}
    excluded |= {k for k, meta in known.items() if meta.get('project_id') in nonprivate or
                 catalog.get(meta.get('project_id'), {}).get('kind') == 'NOTE'}
    excluded -= visible.keys()  # a confirmed move supersedes the old list's status
    for key in excluded:
        if key in known:
            events.append(gone_event(aid, key, at))
    events.extend(gone_event(aid, key, at) for key in missing if key not in excluded)
    for missed in (state.get('close_attempts', {}), state.get('update_attempts', {}), state.get('parked_due', {})):
        for key in (missed.keys() - links.keys()) | (missed.keys() & (set(missing) | excluded)):
            missed.pop(key)
    return events, visible, private, sides, settled, excluded, full_open and full_done


def sync(store, config, account, helpers):
    source = Source(config, account, helpers)
    aid, at = account['id'], source.at.isoformat()
    state = store.checkpoint(aid) or {}
    state.setdefault('repeat_tracking_since', at)
    state.pop('partial_open_cycle', None)  # older checkpoints carried this across slices
    catalog = source.projects()
    known, links = task_sync.previous(store, SERVICE, aid)
    events, visible, private, sides, settled, excluded, complete = read_tasks(source, state, catalog, known, links)
    expiry = source.auth.get('expires_at')
    state.update(provider=SERVICE, writes=[], coverage_complete=complete, ticktick_expires_at=expiry)
    if not state['project_offset']:
        state['caught_up'] = True
    writing = abilities.actions_on(account) and 'tasks:write' in source.auth.get('scope', 'tasks:write').split()
    if writing:
        state.setdefault('writes_since', at)

    def ties(db, _rules, _left):
        for key in excluded & links.keys():
            task_sync.unlink(db, SERVICE, aid, key, at=at)
        for new, key, *pushed in settled:
            if new:
                task_sync.made(db, SERVICE, aid, new, key, at=at)
            else:
                mark_settled(db, aid, links, key, *pushed)

    store.commit_page(aid, state, events, after=ties)
    if writing:
        write(source, store, state, catalog, private, sides, visible)
    return {'mode': 'incremental' if known else 'full', 'events': len(events), 'more': bool(state['project_offset'])}


def sync_completions(store, config, account, helpers):
    """One narrow positive-only read between project cycles. Full reads still confirm moves, dates and membership."""
    aid = account['id']
    result = {'mode': 'completions', 'events': 0}
    state = store.checkpoint(aid) or {}
    private = state.get('completion_projects', {})
    if not private or not state.get('repeat_tracking_since'):
        return result
    with store.connect() as db:
        watching = task_sync.open_links(db, SERVICE, aid)
    projects = sorted(set(watching.values()) & private.keys())
    if not projects:
        return result
    source = Source(config, account, helpers)
    previous = stamp(state.get('completion_peek_at'))
    if previous and (source.at - previous).total_seconds() < COMPLETION_POLL:
        return result
    fallback = source.at - dt.timedelta(minutes=2)
    since = max(fallback, previous or fallback)
    rows, _ = source.completed(projects, since)
    evidence = completion_rows(rows, lambda item: isinstance(item.get('projectId'), str) and item['projectId'] in private
                               and item['projectId'] in projects and item.get('kind') != 'NOTE' and (
        not item.get('assigneeUsername') or isinstance(item['assigneeUsername'], str) and
        key_of(item['assigneeUsername']) == private[item['projectId']]))
    known, links = task_sync.previous(store, SERVICE, aid) if evidence else ({}, {})
    current = {key: meta for key, meta in known.items() if not meta.get('done') and meta.get('project_id') in projects}
    additions, occurrences, settled = repeat_completions(source, state, known, current, evidence)
    at, events = source.at.isoformat(), []
    for key, item in evidence.items():
        before = known.get(key, {})
        if key in occurrences:
            if occurrences[key].get('occurrence_of') not in watching and not occurrences[key].get('completion_by_machine'):
                continue
        elif (key not in watching or key not in current or before.get('legacy_unverified')
              or before.get('recurring') or before.get('project_id') != item['projectId']):
            continue
        event = event_of(aid, key, item, before, at, {}, bool(before.get('machine') or copy_marker(item)), 0)
        meta = event['metadata']
        meta.update(occurrences.get(key, {}))
        if before.get('side'):
            meta['side'] = before['side']
        meta['text_fingerprint'] = task_sync.title_print(event['title'] + '\n' + event['body'])
        if meta != before:
            events.append(event)
    with store.connect() as db:
        for key in additions.keys() & watching.keys():
            row = db.execute('SELECT source_id,kind,title,body,deleted FROM events WHERE account_id=? AND source_id=? AND kind=?',
                             (aid, task_sync.SOURCE + key, KIND)).fetchone()
            if not row or row['deleted']:
                continue
            meta = dict(known[key])
            if awaiting_repeat_date(meta, additions[key], evidence):
                meta['next_due_unconfirmed'] = True
            count_repeats(meta, additions[key], source.at)
            events.append({**dict(row), 'account_id': aid, 'occurred_at': at, 'metadata': meta, 'reviewed': True})
    state['completion_peek_at'] = at

    def ties(db, _rules, _left):
        for _, key, mark, sent_at in settled:
            mark_settled(db, aid, links, key, mark, sent_at)

    changed = store.commit_page(aid, state, events, record_sync=False, empty_receipt=False, after=ties)
    return {**result, 'events': changed}


def check(config, account, helpers, auth=None):
    """Prove a replacement before it can be read by the collector. Only private lists/tasks can prove ownership."""
    from machine.main import Store

    source = Source(config, account, helpers, auth)
    catalog = source.projects()
    inbox, pid, _ = read_inbox(source, catalog)
    peers = [a for a in config.get('accounts', ()) if a.get('service') == SERVICE]
    database = Path(config['database']).expanduser()
    store = Store(database) if database.is_file() else None
    existing = next((a for a in peers if a['id'] == account['id']), account)
    checks = []
    for other in [existing, *(a for a in peers if a['id'] != account['id'])]:
        state = store.checkpoint(other['id']) if store else None
        known, links = task_sync.previous(store, SERVICE, other['id']) if store else ({}, {})
        kept = identity(other, state)
        kept['projects'].update(meta['project_id'] for meta in known.values()
                                if identifier(meta.get('project_id')) and not meta.get('legacy_unverified')
                                and meta['project_id'] not in (INBOX, kept['inbox']))
        try:
            same_token = credential(config, other, helpers)['access_token'] == source.auth['access_token']
        except helpers.SourceError:
            same_token = False
        has_history = bool(state or known or links or any(kept.values()))
        if store and not has_history:
            with store.connect() as db:
                has_history = db.execute("SELECT 1 FROM events WHERE account_id=? AND kind IN (?, 'ticktic.task') LIMIT 1",
                                         (other['id'], KIND)).fetchone() is not None
        checks.append((other, kept, known, same_token, has_history))

    candidates = set(catalog) - {INBOX, pid}
    members = {pid or INBOX: source.members(pid or INBOX)}
    found = observed_identity(source, pid, members)
    known_lists = set().union(*(kept['projects'] for _, kept, _, same, _ in checks
                                if not same and identity_match(kept, found) is None))
    # Prefer the known lists so an empty Inbox and a different project order don't hide them.
    for project in sorted(candidates & known_lists) + sorted(candidates - known_lists)[:PROJECTS_PER_PASS]:
        members[project] = source.members(project)
    found = observed_identity(source, pid, members)
    task_keys = {key_of(row['id']) for row in inbox if allowed(row, {pid or INBOX: members[pid or INBOX][1]})}
    if any(known and identity_match(kept, found) is None and not same for _, kept, known, same, _ in checks):
        # Older events may only have a task id. Match it only in the Inbox or a freshly confirmed private list.
        for start in range(0, len(found['projects']), PROJECTS_PER_PASS):
            projects = sorted(found['projects'])[start:start + PROJECTS_PER_PASS]
            rows = source.rows(source.call('task/filter', {'projectIds': projects, 'status': [0]}), LIMIT)
            task_keys.update(key_of(row['id']) for row in rows if allowed(row, {p: members[p][1] for p in projects}))
    for other, kept, known, same_token, has_history in checks:
        match = identity_match(kept, found)
        matches = match is True or (match is None and (same_token or not task_keys.isdisjoint(known)))
        if other is existing:
            if not matches and has_history:
                reason = 'account_identity_mismatch' if match is False else 'ticktick_identity_unverified'
                raise helpers.SourceError(reason)
        elif matches or same_token:
            raise helpers.SourceError('ticktick_already_connected')
    kept = checks[0][1]
    if pid or kept['inbox']:
        account['member_id'] = pid or kept['inbox']
    account['ticktick_identity'] = {'username': found['username'] or kept.get('username'),
                                    'projects': sorted(found['projects'] | (kept['projects'] & candidates))}


def writes_on(config, account, helpers, source=None):
    return set()  # these writes are task_sync's, not drafts


def save_state(store, aid, state):
    store.commit_page(aid, state, [], record_sync=False, empty_receipt=False)


def destinations(source, state, catalog, private, sides, wanted):
    """Use confirmed private lists only. After a lost project create, the next project read checks the name first."""
    targets = {side: pid for pid, side in sides.items()}
    if not state.get('adopted'):
        return targets
    for side in sorted(wanted - targets.keys()):
        name, kept = task_sync.PLACES[side], state.get(PROJECT_KEYS[side])
        if kept in catalog:
            continue  # shared, archived or outside this pass
        hits = [pid for pid, project in catalog.items() if project.get('name') == name]
        if hits:
            pid = next((pid for pid in hits if pid in private), None)
            if not pid:
                continue
        else:
            try:
                project = source.call('project', {'name': name, 'kind': 'TASK'})
            except source.helpers.SourceError as error:
                if error.status in (400, 403):
                    continue
                raise
            if not isinstance(project, dict) or not identifier(project.get('id')):
                raise source.helpers.SourceError('ticktick_invalid_page')
            pid = project['id']
        state[PROJECT_KEYS[side]] = targets[side] = pid
    return targets


def batch(source, **payload):
    answer = source.call('task/batch', payload)
    if not isinstance(answer, dict) or not all(isinstance(answer.get(k, {}), dict) for k in ('id2etag', 'id2error')):
        raise source.helpers.SourceError('ticktick_invalid_page')
    return answer.get('id2etag', {}), answer.get('id2error', {})


def copy_rows(source, store, state, news, targets, zone):
    payload, keys = [], {}
    attempts = state.setdefault('create_attempts', {})
    aid = source.account['id']
    for link in news:
        if not (pid := targets.get(link['side'])):
            continue
        key = link['external_id'].removeprefix(task_sync.NEW)
        tid = create_id(key)
        root = dashboard_link(source.config)
        note = (f"Open in The Machine: {root}#card={link['suggestion_id']}\n" if root else '') + f'tm:{key}'
        day, timed = task_sync.local_due(link['due'], link['due_at'])
        payload.append({'id': tid, 'projectId': pid, 'title': oneline(link['title'], 500) or 'To-do', 'content': note,
                        **(date_fields(day, timed, zone) if day else {})})
        keys[tid] = key
    if not payload:
        return
    attempts.update((keys[row['id']], row['projectId']) for row in payload)
    save_state(store, aid, state)
    try:
        made, errors = batch(source, add=payload)
    except source.helpers.SourceError as error:
        if error.status in (400, 401, 403, 429):
            for key in keys.values():
                attempts.pop(key, None)
            save_state(store, aid, state)
        raise
    with store.connect() as db:
        for tid, key in keys.items():
            if tid in made:
                task_sync.made(db, SERVICE, aid, key, key_of(tid))
                attempts.pop(key, None)
            elif errors.get(tid) in ('EXCEED_QUOTA', 'NO_PROJECT_PERMISSION', 'NO_TEAM_PERMISSION', 'DELETED'):
                task_sync.unlink(db, SERVICE, aid, task_sync.NEW + key)
                attempts.pop(key, None)
    save_state(store, aid, state)


def update_fingerprint(item):
    return [*day_time(item), item.get('status'), task_sync.title_print(item.get('content'))]


def parked_date(item, day, until, zone):
    if item.get('isAllDay'):
        try:
            zone = ZoneInfo(item.get('timeZone') or '')
        except (TypeError, ValueError, ZoneInfoNotFoundError):
            original = stamp(item.get('dueDate') or item.get('startDate'))
            zone = original.tzinfo if original else zone
        return api_time(dt.datetime.fromisoformat(day).replace(tzinfo=zone))
    return api_time(dt.datetime.fromisoformat(until))


def write(source, store, state, catalog, private, sides, visible):
    aid, config, at = source.account['id'], source.config, source.at.isoformat()
    accounts, digest = config.get('accounts', []), config.get('digest_at', '08:30')
    since = max(state['writes_since'], source.account.get('writes_since') or '')
    with store.connect() as db:
        # its reads run outside the write lock (they can take long on a busy disk, and a press would wait behind
        # them): each reserve or unlink below is one statement and commits on its own; this account's syncs run one at a time
        db.isolation_level = None
        for sid in task_sync.to_copy(db, aid, accounts):
            task_sync.reserve(db, SERVICE, aid, sid, at=at)
        attempts = state.get('create_attempts', {})
        news = [link for link in task_sync.pending(db, SERVICE, aid, accounts)
                if link['external_id'].removeprefix(task_sync.NEW) not in attempts][:task_sync.COPY_MAX]
        moves = [(link, side) for link, side in task_sync.to_move(db, SERVICE, aid, accounts, sides)
                 if link['external_id'] in visible]
        pushes = [(link, ask, mark) for link, ask, mark in task_sync.to_push(db, SERVICE, aid, at, since, digest)
                  if link['external_id'] in visible][:task_sync.ARRANGE_MAX]
        titles = task_sync.to_retitle(db, SERVICE, aid, accounts)
        layout = task_sync.layout(db, SERVICE, aid, sides, digest)
    targets = destinations(source, state, catalog, private, sides, {link['side'] for link in news} | {side for _, side in moves})
    save_state(store, aid, state)  # named lists persist even if a task write fails
    zone = local_tz()
    copy_rows(source, store, state, news, targets, zone)
    moves = {link['external_id']: targets[side] for link, side in moves if side in targets}
    if moves:
        source.call('task/move', [{'taskId': visible[k]['id'], 'fromProjectId': visible[k]['projectId'], 'toProjectId': pid}
                                  for k, pid in moves.items()])
    update, marks, closes = {}, {}, {}
    closing = state.setdefault('close_attempts', {})
    parked = state.setdefault('parked_due', {})
    for link, ask, mark in pushes:
        key = link['external_id']
        if key in moves or (key in closing and closing[key][2] > task_sync.pushed_of(link)[1]):
            continue
        item = visible[key]
        if ask == 'close':
            if item.get('repeatFlag') and (mark.startswith('away:') or mark == task_sync.TAKEN_BACK):
                continue
            closes[key] = mark
        elif ask == 'reopen':
            update[key], marks[key] = {'status': 0}, mark
        else:
            real, real_time = task_sync.local_due(link['due'], link['due_at'])
            day, timed = task_sync.landing(link['away']['until']) if ask == 'park' else (real, real_time)
            lines = []
            if ask == 'park':
                if link['away']['waiting']:
                    lines.append(task_sync.WAITING_LINE)
                if real and real != day:
                    lines.append(task_sync.due_line(real, real_time))
            text = str(item.get('content') or '')
            note = task_sync.noted(text, lines, task_sync.written(link)[2])
            # Only the end of the schedule needs to move. The owner's start, time zone and all-day flag stay put.
            if ask == 'park':
                due = parked_date(item, day, link['away']['until'], zone)
                original, previous = parked.get(key, (item.get('dueDate'), None))
                if previous and stamp(item.get('dueDate')) != stamp(previous):
                    original = item.get('dueDate')
                parked[key] = [original, due]
                fields = {'dueDate': due}
            elif key in parked:
                original, previous = parked[key]
                fields = {'dueDate': original} if stamp(item.get('dueDate')) == stamp(previous) else {}
            else:
                fields = {'dueDate': date_fields(day, timed, zone)['dueDate']}
            reopen = link['reopen'] and not json.loads(link['task_meta'] or '{}').get('recurring')
            shown_day, shown_time = day_time({**item, **fields})
            update[key], marks[key] = {**fields, **({'content': note} if note != text else {}),
                                       **({'status': 0} if reopen else {})}, task_sync.wrote(mark, shown_time or shown_day, lines)
    for link, title in titles:
        key = link['external_id']
        if key in visible and key not in moves and key not in closes and (key in update or len(update) < task_sync.ARRANGE_MAX):
            update.setdefault(key, {})['title'] = title
    for groups in layout.values():
        for rank, item in enumerate(task_sync.in_order(groups), 1):
            key = item['external_id']
            order = rank * 1024
            if key in visible and key not in moves and key not in closes and visible[key].get('sortOrder') != order and (
                    key in update or len(update) < task_sync.ARRANGE_MAX):
                update.setdefault(key, {})['sortOrder'] = order
    if update:
        attempts = state.setdefault('update_attempts', {})
        attempts.update((key, [update_fingerprint({**visible[key], **update[key]}), mark, at]) for key, mark in marks.items())
        if marks:
            save_state(store, aid, state)
        sent, errors = batch(source, update=[{'id': visible[k]['id'], 'projectId': visible[k]['projectId'], **fields}
                                              for k, fields in update.items()])
        with store.connect() as db:
            for key, mark in marks.items():
                tid = visible[key]['id']
                if tid in sent or errors.get(tid) in ('NO_PROJECT_PERMISSION', 'NO_TEAM_PERMISSION'):
                    task_sync.mark(db, SERVICE, aid, key, mark, at=at)
                    attempts.pop(key, None)
                    if mark.startswith('back:'):
                        parked.pop(key, None)
        if marks:
            save_state(store, aid, state)
    ordinary = {}
    for key in list(closes):
        if not visible[key].get('repeatFlag'):
            item = visible[key]
            ordinary.setdefault(item['projectId'], {})[item['id']] = (key, closes.pop(key))
    for pid, tasks in ordinary.items():
        closing.update((key, [None, mark, at]) for key, mark in tasks.values())
        save_state(store, aid, state)
        try:
            done = source.call('task/completeTasks', {'projectId': pid, 'taskIds': list(tasks)})
        except source.helpers.SourceError as error:
            if error.status not in (403, 404):
                raise
            continue
        if not isinstance(done, list) or not all(identifier(tid) for tid in done):
            raise source.helpers.SourceError('ticktick_invalid_page')
        with store.connect() as db:
            for tid in tasks.keys() & set(done):
                task_sync.mark(db, SERVICE, aid, *tasks[tid], at=at)
        for key, _ in tasks.values():
            closing.pop(key)
        save_state(store, aid, state)
    for key, mark in list(closes.items())[:task_sync.FRESH_MAX]:
        item = visible[key]
        closing[key] = [list(day_time(item)), mark, at]
        save_state(store, aid, state)
        try:
            source.call(f"project/{item['projectId']}/task/{item['id']}/complete", method='POST')
        except source.helpers.SourceError as error:
            if error.status and error.status < 500:
                closing.pop(key)
                save_state(store, aid, state)
            if error.status not in (403, 404):
                raise
            continue
        with store.connect() as db:
            task_sync.mark(db, SERVICE, aid, key, mark, at=at)
        # Keep the old schedule with the successful mark until the completed copy has been read back.
