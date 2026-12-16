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
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import abilities
from ai_reach import retry_after
from connectors.todoist import NoRedirect, forget as forget_key, oneline, stamp
from machine.config import LOG
from machine.dashboard_link import dashboard_link
import message_seal
import task_sync
from timeutil import local_tz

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
    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers
        self.at = stamp(helpers.now())
        self.auth = credential(config, account, helpers)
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
            if error.status in (403, 404):
                return None, None  # cannot inspect this project, which doesn't prove it became shared
            raise
        if not isinstance(rows, list) or not all(isinstance(r, dict) and type(r.get('self')) is bool for r in rows):
            raise self.helpers.SourceError('ticktick_invalid_page')
        if any(not row['self'] for row in rows):
            return False, None
        return True, next((r.get('username') for r in rows if isinstance(r.get('username'), str)), None)

    def project_data(self, pid):
        try:
            data = self.call(f'project/{pid}/data')
        except self.helpers.SourceError as error:
            if error.status in (403, 404):
                return None, []
            raise
        project = data.get('project') if isinstance(data, dict) else None
        if not isinstance(project, dict) or not identifier(project.get('id')) or pid not in (INBOX, project['id']):
            raise self.helpers.SourceError('ticktick_invalid_page')
        return project['id'], self.rows(data.get('tasks'))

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

    def completed(self, projects):
        """Split only capped time windows, with a fixed ceiling on calls and no claim of coverage from a cap."""
        if not projects:
            return [], True
        top = self.at.replace(microsecond=0)
        windows, found = [(top - dt.timedelta(days=COMPLETED_DAYS), top)], {}
        for _ in range(COMPLETED_READS):
            if not windows:
                return list(found.values()), True
            start, end = windows.pop()
            rows = self.rows(self.call('task/completed', {'projectIds': projects, 'startDate': api_time(start), 'endDate': api_time(end)}), LIMIT)
            found.update(((row['id'], row.get('completedTime')), row) for row in rows)
            if len(rows) == LIMIT:
                middle = start + (end - start) // 2
                middle = middle.replace(microsecond=0)
                if middle <= start:
                    return list(found.values()), False
                windows.extend(((start, middle), (middle, end)))
        return list(found.values()), not windows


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
    if before.get('completion_at'):
        meta['completion_at'] = before['completion_at']
    if completed and meta['recurring']:
        meta['completion_at'] = max(meta.get('completion_at', ''), completed.isoformat())
    title = oneline(item.get('title'), 500) or 'TickTick task'
    body = '\n\n'.join(str(item[k]).strip() for k in ('content', 'desc') if item.get(k))[:4000]
    if copy:
        body = MARKER.sub('', body).strip()
    return {'account_id': aid, 'source_id': task_sync.SOURCE + key, 'kind': KIND, 'title': title, 'body': body,
            'occurred_at': completed.isoformat() if done and completed else at, 'metadata': meta, 'deleted': False, 'reviewed': True}


def gone_event(aid, key, at):
    return {'account_id': aid, 'source_id': task_sync.SOURCE + key, 'kind': KIND, 'occurred_at': at,
            'title': '', 'body': '', 'metadata': {}, 'deleted': True, 'reviewed': True, 'gone': 'deleted'}


def read_open(source, state, catalog):
    """One bounded slice of projects. A capped filter falls back to each private project's complete data."""
    candidates = sorted(pid for pid, p in catalog.items() if p.get('kind') != 'NOTE' and not p.get('closed') and pid != INBOX)
    offset = state.get('project_offset', 0)
    offset = offset if offset < len(candidates) else 0
    group = candidates[offset:offset + PROJECTS_PER_PASS]
    following = offset + len(group)
    state['project_offset'] = following if following < len(candidates) else 0
    private, shared, complete = {}, set(), True
    for pid in group:
        own, username = source.members(pid)
        if own:
            private[pid] = username
        elif own is False:
            shared.add(pid)
        else:
            complete = False
    rows = source.rows(source.call('task/filter', {'projectIds': sorted(private), 'status': [0]}), LIMIT) if private else []
    if len(rows) == LIMIT:
        for pid in private:
            found, more = source.project_data(pid)
            complete &= found is not None
            rows.extend(more)
    inbox = source.rows(source.call('task/filter', {'projectIds': [INBOX], 'status': [0]}), LIMIT)
    inbox_ids = {row.get('projectId') for row in inbox if identifier(row.get('projectId'))}
    if len(inbox_ids) > 1 or inbox_ids.intersection(catalog.keys() - {INBOX}):
        raise source.helpers.SourceError('ticktick_invalid_page')
    inbox_id = next(iter(inbox_ids), None)
    if len(inbox) == LIMIT or inbox_id is None:
        found, more = source.project_data(inbox_id or state.get('inbox_id') or INBOX)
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
    inbox_id = inbox_id or state.get('inbox_id') or INBOX
    if state.get('inbox_id', INBOX) not in (INBOX, inbox_id) and inbox_id != INBOX:
        raise source.helpers.SourceError('account_identity_mismatch')
    if source.account.get('member_id', inbox_id) not in (INBOX, inbox_id) and inbox_id != INBOX:
        raise source.helpers.SourceError('account_identity_mismatch')
    state['inbox_id'] = inbox_id
    private[inbox_id] = None
    named = {pid: task_sync.place_of(catalog[pid].get('name')) for pid in private if pid in catalog}
    # All candidates need a look before adopting by name. On a larger account, record only confirmed exact names.
    for pid, side in named.items():
        if side in PROJECT_KEYS and not state.get(PROJECT_KEYS[side]) and not state.get('adopted'):
            state[PROJECT_KEYS[side]] = pid
    if not state['project_offset']:
        state['adopted'] = True
    sides = {state[key]: side for side, key in PROJECT_KEYS.items() if state.get(key) in private}
    state['partial_open_cycle'] = bool(state.get('partial_open_cycle')) or not complete
    all_open = complete and len(candidates) == len(group)
    return rows + inbox, private, sides, shared, all_open, all_open and len(private) == len(catalog.keys() - {INBOX}) + 1


def read_tasks(source, state, catalog, known, links):
    opened, private, sides, nonprivate, full_open, missing_safe = read_open(source, state, catalog)
    done, full_done = source.completed(sorted(private))
    evidence = {}
    for item in done:
        if allowed(item, private) and item.get('status') == 2:
            key = key_of(item['id'])
            if key not in evidence or str(item.get('completedTime') or '') > str(evidence[key].get('completedTime') or ''):
                evidence[key] = item
    current = {key_of(row['id']): row for row in opened if allowed(row, private) and row.get('status') == 0}
    missing, restricted = [], set()
    # A targeted read can prove a completion outside the history window. A 404 proves deletion only after full
    # coverage, and only when the task couldn't have moved somewhere we can't safely read.
    probes = sorted(k for k in known if k not in current and k not in evidence and not known[k].get('done'))
    offset = state.get('probe_offset', 0)
    offset = offset if offset < len(probes) else 0
    subset = probes[offset:offset + PROBES_PER_PASS]
    state['probe_offset'] = offset + len(subset) if offset + len(subset) < len(probes) else 0
    for key in subset:
        before = known[key]
        tid, pid = before.get('remote_id'), before.get('project_id')
        if not identifier(tid) or not identifier(pid) or (pid not in private and (pid in catalog or not missing_safe)):
            continue
        item, status = source.task(pid, tid)
        if item and allowed(item, private):
            current[key] = item
        elif item:
            restricted.add(key)
        elif status == 404 and missing_safe and full_done:
            missing.append(key)
    # A copy has a stable id and marker. Both survive a lost answer; the marker also handles a returned server id.
    pending = {k.removeprefix(task_sync.NEW) for k in links if k.startswith(task_sync.NEW)}
    for old in state.get('create_attempts', {}).keys() - pending:
        state['create_attempts'].pop(old)
    by_id = {create_id(k): k for k in pending}
    aid, at = source.account['id'], source.at.isoformat()
    events, settled = [], []
    visible = {}
    for key, item in {**evidence, **current}.items():
        before = known.get(key) or {}
        text = str(item.get('content') or '')
        marker = MARKER.search(text)
        own = (links.get(key) or {}).get('origin') == 'machine' or before.get('machine')
        arriving = by_id.get(item['id']) or (marker[1] if marker and marker[1] in pending else None)
        if arriving:
            settled.append((arriving, key))
            state.get('create_attempts', {}).pop(arriving, None)
        if marker and not arriving and not own:
            continue  # a historical or disconnected Machine copy
        completion = stamp(evidence.get(key, {}).get('completedTime'))
        comps = int(before.get('completions') or 0)
        if before and completion and completion.isoformat() > before.get('completion_at', before.get('added_at') or at) and item.get('repeatFlag'):
            comps += 1
        first = before if before else {'added_at': at if state.get('caught_up') else ''}
        event = event_of(aid, key, item, first, at, sides, bool(own or arriving), comps)
        if completion and event['metadata']['recurring']:
            event['metadata']['completion_at'] = max(event['metadata'].get('completion_at', ''), completion.isoformat())
        if key in state.get('close_attempts', {}):
            old_date, mark, sent_at = state['close_attempts'][key]
            if event['metadata']['done'] or old_date is not None and (
                    comps > int(before.get('completions') or 0) or list(day_time(item)) != old_date):
                settled.append((None, key, mark, sent_at))
                del state['close_attempts'][key]
            elif old_date is None:
                del state['close_attempts'][key]  # confirmed still open; an ordinary close can go again
        if key in state.get('update_attempts', {}):
            expected, mark, sent_at = state['update_attempts'].pop(key)
            if expected == update_fingerprint(item):
                settled.append((None, key, mark, sent_at))
        visible[key] = item
        event['metadata']['text_fingerprint'] = task_sync.title_print(event['title'] + '\n' + event['body'])
        if before != event['metadata']:  # a steady snapshot isn't a new reading
            events.append(event)
    # No write goes to unconfirmed tasks. Restrictions end a tie without declaring a deleted copy Not needed.
    excluded = {key_of(item['id']) for item in opened + done if not allowed(item, private)}
    excluded |= restricted | {k for k, meta in known.items() if meta.get('project_id') in nonprivate or
                             (p := catalog.get(meta.get('project_id'), {})).get('closed') or p.get('kind') == 'NOTE'}
    for key in excluded - visible.keys():
        if key in known:
            events.append(gone_event(aid, key, at))
    events.extend(gone_event(aid, key, at) for key in missing if key not in excluded)
    for missed in (state.get('close_attempts', {}), state.get('update_attempts', {})):
        for key in set(missed) & (set(missing) | excluded):
            missed.pop(key)
    return events, visible, private, sides, settled, excluded, full_open and full_done


def sync(store, config, account, helpers):
    source = Source(config, account, helpers)
    aid, at = account['id'], source.at.isoformat()
    state = store.checkpoint(aid) or {}
    catalog = source.projects()
    known, links = task_sync.previous(store, SERVICE, aid)
    events, visible, private, sides, settled, excluded, complete = read_tasks(source, state, catalog, known, links)
    expiry = source.auth.get('expires_at')
    state.update(provider=SERVICE, writes=[], coverage_complete=complete, ticktick_expires_at=expiry)
    if not state['project_offset'] and not state.pop('partial_open_cycle', False):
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
                task_sync.mark(db, SERVICE, aid, key, pushed[0], at=pushed[1])

    store.commit_page(aid, state, events, after=ties)
    if writing:
        write(source, store, state, catalog, private, sides, visible, complete)
    return {'mode': 'incremental' if known else 'full', 'events': len(events), 'more': False}


def check(config, account, helpers):
    source = Source(config, account, helpers)
    source.projects()
    # The API has no profile id. When the inbox exposes its actual id, guard a reconnect against a different account.
    inbox = source.rows(source.call('task/filter', {'projectIds': [INBOX], 'status': [0]}), LIMIT)
    ids = {row.get('projectId') for row in inbox if identifier(row.get('projectId'))}
    if len(ids) > 1:
        raise helpers.SourceError('ticktick_invalid_page')
    pid = next(iter(ids), None)
    if not pid:
        pid, _ = source.project_data(INBOX)
    if account.get('member_id') and account['member_id'] != pid:
        raise helpers.SourceError('account_identity_mismatch')
    if pid and pid != INBOX:
        account['member_id'] = pid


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


def copy_rows(source, store, state, news, targets, zone, complete):
    payload, keys = [], {}
    attempts = state.setdefault('create_attempts', {})
    aid = source.account['id']
    for link in news:
        if not (pid := targets.get(link['side'])):
            continue
        key = link['external_id'].removeprefix(task_sync.NEW)
        tid = create_id(key)
        if key in attempts:
            # The poll looked for a surviving copy by id and marker. Absence in a partial poll is not proof.
            if not complete:
                continue
            old_pid = attempts[key]
            item, status = source.task(old_pid, tid)
            if item and MARKER.search(str(item.get('content') or '')):
                with store.connect() as db:
                    task_sync.made(db, SERVICE, aid, key, key_of(tid))
                attempts.pop(key)
                continue
            if status != 404:
                continue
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


def write(source, store, state, catalog, private, sides, visible, complete):
    aid, config, at = source.account['id'], source.config, source.at.isoformat()
    accounts, digest = config.get('accounts', []), config.get('digest_at', '08:30')
    since = max(state['writes_since'], source.account.get('writes_since') or '')
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        for sid in task_sync.to_copy(db, aid, accounts):
            task_sync.reserve(db, SERVICE, aid, sid, at=at)
        news = task_sync.pending(db, SERVICE, aid, accounts)[:task_sync.COPY_MAX]
        moves = [(link, side) for link, side in task_sync.to_move(db, SERVICE, aid, accounts, sides)
                 if link['external_id'] in visible]
        pushes = [(link, ask, mark) for link, ask, mark in task_sync.to_push(db, SERVICE, aid, at, since, digest)
                  if link['external_id'] in visible][:task_sync.ARRANGE_MAX]
        titles = task_sync.to_retitle(db, SERVICE, aid, accounts)
        layout = task_sync.layout(db, SERVICE, aid, sides, digest)
    targets = destinations(source, state, catalog, private, sides, {link['side'] for link in news} | {side for _, side in moves})
    save_state(store, aid, state)  # named lists persist even if a task write fails
    zone = local_tz()
    copy_rows(source, store, state, news, targets, zone, complete)
    moves = {link['external_id']: targets[side] for link, side in moves if side in targets}
    if moves:
        source.call('task/move', [{'taskId': visible[k]['id'], 'fromProjectId': visible[k]['projectId'], 'toProjectId': pid}
                                  for k, pid in moves.items()])
    update, marks, closes = {}, {}, {}
    closing = state.setdefault('close_attempts', {})
    for link, ask, mark in pushes:
        key = link['external_id']
        if key in moves or key in closing:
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
            fields = date_fields(day, timed, zone)
            reopen = link['reopen'] and not json.loads(link['task_meta'] or '{}').get('recurring')
            update[key], marks[key] = {**fields, **({'content': note} if note != text else {}),
                                       **({'status': 0} if reopen else {})}, task_sync.wrote(mark, timed or day, lines)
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
        closing.pop(key)
        save_state(store, aid, state)
