"""Microsoft To Do through its own broker consent. Read only, with a delta cursor per owned list."""
import datetime as dt
import json
import re
from urllib.parse import unquote, urlsplit

import ical
import ms_graph
import task_sync
from machine import kinds
from machine.text import plain_html
from sources import MICROSOFT_SERVICES

APP = 'Microsoft To Do'
SERVICE = 'ms_todo'
KIND = task_sync.kind_of(SERVICE)
KINDS = {KIND: kinds.KINDS[KIND]['name']}
VIEWS = {KIND: 'card'}
WHAT = 'Bring in your open Microsoft To Do tasks. Done there is done here too.'
SETUP = {
    'label': APP, 'what': WHAT, 'broker': True,
    'account': {'id': 'ms-todo', 'service': SERVICE, 'transport': 'broker', 'boundary': 'personal', 'poll_seconds': 300},
    'account_page': 'ms-todo',
    'note': 'Sign in with Microsoft from Connections, + Add.',
    'hints': {'ms_todo_not_connected': 'Connect Microsoft To Do again',
              'ms_todo_not_granted': 'Connect Microsoft To Do again',
              'ms_todo_signin_expired': 'Connect Microsoft To Do again'},
}
MAX_LISTS = 200
MAX_LIST_PAGES = 10
MAX_PAGES = 20
PAGE_SIZE = 50
MAX_PAGE_ITEMS = 500
MAX_TEXT = 4000
COMPLETED_DAYS = 30
ID = re.compile(r'[A-Za-z0-9_+=/.-]{1,512}')


def identifier(value):
    return isinstance(value, str) and value not in ('.', '..') and ID.fullmatch(value)


def timestamp(value):
    try:
        return dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except ValueError:
        return None


def moment(value):
    if not isinstance(value, dict) or not (when := timestamp(value.get('dateTime'))):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=ical.zone_named(value.get('timeZone')))
    return when


def due_of(item):
    when = moment(item.get('dueDateTime'))
    if when is None:
        return None, None
    # To Do's date picker normally represents an all-day due date as midnight in the task's zone.
    return when.date().isoformat(), when.isoformat() if when.time() != dt.time.min else None


class Source:
    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers
        if account.get('transport') != 'broker' or not account.get('email') or account.get('shared'):
            raise helpers.SourceError('ms_todo_not_connected')

    def call(self, method, params, account=None):
        try:
            return ms_graph.call(self.config, self.helpers.credential, account or self.account, method, params, timeout=30)
        except ms_graph.GraphError as error:
            category = error.category
            if category in ('outlook:microsoft_signin_pending', 'microsoft_broker_busy'):
                code = category
            elif 'signin_expired' in category or error.status == 401:
                code = 'ms_todo_signin_expired'
            elif category == 'microsoft_scope_not_granted' or error.status == 403:
                code = 'ms_todo_not_granted'
            elif category in ('microsoft_broker_not_configured', 'microsoft_signin_unreadable'):
                code = 'ms_todo_not_connected'
            else:
                code = 'ms_todo_http'
            raise self.helpers.SourceError(code, error.status, retry_after=error.retry_after) from None

    def verify(self):
        me = self.call('me', {'$select': 'id,mail,userPrincipalName'})
        if not isinstance(me, dict) or not me.get('id') or ms_graph.identity(me) != self.account['email'].strip().lower():
            raise self.helpers.SourceError('account_identity_mismatch')
        return str(me['id'])

    def page(self, method, params):
        page = self.call(method, params)
        if not isinstance(page, dict) or not isinstance(page.get('value'), list) or len(page['value']) > MAX_PAGE_ITEMS:
            raise self.helpers.SourceError('ms_todo_invalid_page')
        return page

    def lists(self, machine_list):
        found, seen, link, count = {}, set(), None, 0
        for _ in range(MAX_LIST_PAGES):
            page = self.page('todo.lists', {'$link': link} if link else {'$top': PAGE_SIZE})
            for row in page['value']:
                if not isinstance(row, dict) or not identifier(row.get('id')):
                    raise self.helpers.SourceError('ms_todo_invalid_page')
                count += 1
                if count > MAX_LISTS:
                    raise self.helpers.SourceError('ms_todo_too_many_lists')
                if row.get('isOwner') is True and row.get('isShared') is False and row['id'] != machine_list \
                        and row.get('displayName') != 'The Machine':
                    found[row['id']] = str(row.get('wellknownListName') or 'none')
            link = page.get('@odata.nextLink')
            if not link:
                return found
            if not isinstance(link, str) or link in seen:
                break
            seen.add(link)
        raise self.helpers.SourceError('ms_todo_invalid_page')

    def flagged_mail(self, resources, before):
        """A flagged task's Outlook link, and (only on the same connected mailbox) its conversation."""
        for resource in resources:
            if not isinstance(resource, dict):
                continue
            try:
                url = ms_graph.web_link(resource.get('webUrl'))
            except ValueError:
                continue
            if not url:
                continue
            if before.get('source_url') == url and before.get('mail_thread'):
                return url, before['mail_thread']
            mail = next((a for a in self.config.get('accounts', []) if a.get('service') in MICROSOFT_SERVICES
                         and a.get('service') != 'outlook_calendar' and not a.get('shared')
                         and a.get('transport') in ('broker', 'graph')
                         and str(a.get('email') or '').lower() == self.account['email'].lower()), None)
            if not mail:
                return url, None
            # The linked resource may carry the Outlook ID in its deeplink rather than in externalId.
            path = urlsplit(url).path
            mark = '/deeplink/read/'
            ids = [resource.get('externalId'), unquote(path.split(mark, 1)[1].rstrip('/')) if mark in path else None]
            for mid in dict.fromkeys(v for v in ids if identifier(v)):
                try:
                    message = self.call('messages.get', {'id': mid, '$select': 'id,conversationId'}, account=mail)
                except self.helpers.SourceError as error:
                    if error.status in (400, 401, 403, 404):
                        continue  # no readable mailbox/message: still keep the Outlook link
                    raise
                if isinstance(message, dict) and message.get('id') and message.get('conversationId'):
                    return url, {'account': mail['id'], 'thread': message['conversationId'], 'message': message['id']}
            return url, None
        return None, None


def event_of(source, item, lid, list_kind, key, before, now):
    """Keep only the task's title as its owner's words. Pasted descriptions stay in sealed evidence."""
    day, due_at = due_of(item)
    completed = moment(item.get('completedDateTime'))
    if completed and completed.tzinfo is None:
        completed = completed.replace(tzinfo=dt.timezone.utc)
    status = item.get('status')
    if status not in ('notStarted', 'inProgress', 'completed', 'waitingOnOthers', 'deferred'):
        raise source.helpers.SourceError('ms_todo_invalid_page')
    done = status == 'completed'
    if done and not before and (not completed or completed < now - dt.timedelta(days=COMPLETED_DAYS)):
        return None
    resources = item.get('linkedResources') or ()
    url, thread = source.flagged_mail(resources, before) if list_kind == 'flaggedEmails' else (None, None)
    recurring = bool(item.get('recurrence'))
    count = int(before.get('completions') or 0) + int(recurring and before.get('done', False) and not done)
    body = item.get('body') or {}
    raw = str(body.get('content') or '')
    text = plain_html(raw) if str(body.get('contentType')).lower() == 'html' else raw
    added = item.get('createdDateTime') or ''
    changed = (completed if done else None) or timestamp(item.get('lastModifiedDateTime')) or timestamp(added) or now
    meta = {'provider': SERVICE, 'task_id': key, 'remote_id': item['id'], 'project_id': lid, 'from_me': True,
            'added_at': added, 'status': status, 'done': done, 'recurring': recurring, 'completions': count, 'due': day,
            'importance': item.get('importance'), 'categories': item.get('categories') or [],
            'source_url': url or 'https://to-do.office.com/tasks',
            **({'due_at': due_at} if due_at else {}), **({'mail_thread': thread} if thread else {})}
    return {'account_id': source.account['id'], 'source_id': task_sync.SOURCE + key, 'kind': KIND,
            'occurred_at': changed.isoformat(), 'title': ' '.join(str(item.get('title') or '').split())[:500] or 'Microsoft To Do task',
            'body': text[:MAX_TEXT], 'metadata': meta, 'deleted': False, 'reviewed': True}


def previous(store, aid):
    """Stable keys and current remote references, without task text. Read through the store's message protection."""
    with store.connect() as db:
        events = {r['source_id'][len(task_sync.SOURCE):]: json.loads(r['metadata'] or '{}')
                  for r in db.execute('SELECT source_id,metadata FROM events WHERE account_id=? AND kind=? AND deleted=0', (aid, KIND))}
        links = task_sync.linked(db, SERVICE, aid)
    return events, links


def imported(store, aid):
    """How many tasks the import tied to to-dos, or None while an open task still waits for one (adopt_tasks)."""
    with store.connect() as db:
        if db.execute("SELECT 1 FROM events e WHERE e.account_id=? AND e.kind=? AND e.deleted=0 "
                      "AND json_extract(e.metadata,'$.status') IS NOT 'completed' AND NOT EXISTS (SELECT 1 FROM task_links l "
                      "WHERE l.service=? AND l.account_id=e.account_id AND e.source_id=?||l.external_id) LIMIT 1",
                      (aid, KIND, SERVICE, task_sync.SOURCE)).fetchone():
            return None
        return db.execute("SELECT count(*) FROM task_links WHERE service=? AND account_id=? AND origin='owner'",
                          (SERVICE, aid)).fetchone()[0]


def stable_key(item, lid, links, refs):
    for resource in item.get('linkedResources') or ():
        if isinstance(resource, dict) and resource.get('applicationName') == 'The Machine':
            value = str(resource.get('externalId') or '')
            if value.startswith('tm:') and value[3:] in links:
                return value[3:]
    return refs.get((lid, item['id']), item['id'])


def read_page(source, lid, list_kind, cursor, known, links, refs, round_, now):
    start = {'id': lid, '$expand': 'linkedResources', '$top': PAGE_SIZE}
    if not cursor:
        round_['removed'][lid] = sorted(remote for (where, remote) in refs if where == lid)
    try:
        page = source.page('todo.delta', {'id': lid, '$link': cursor} if cursor else start)
    except source.helpers.SourceError as error:
        if not cursor or error.status not in (400, 410):
            raise
        # Go back to a full snapshot of this list; only resolve absent tasks after reading the other lists too.
        round_['removed'][lid] = sorted(remote for (where, remote) in refs if where == lid)
        page = source.page('todo.delta', start)
        cursor = None
    next_link, delta = page.get('@odata.nextLink'), page.get('@odata.deltaLink')
    if bool(next_link) == bool(delta) or not isinstance(next_link or delta, str) or (next_link and next_link == cursor):
        raise source.helpers.SourceError('ms_todo_invalid_page')
    removed = set(round_['removed'].get(lid) or ())
    events = {}
    for item in page['value']:
        if not isinstance(item, dict) or not identifier(item.get('id')):
            raise source.helpers.SourceError('ms_todo_invalid_page')
        remote = item['id']
        if '@removed' in item:
            if (lid, remote) in refs:
                removed.add(remote)
            continue
        removed.discard(remote)
        key = stable_key(item, lid, links, refs)
        if (links.get(key) or {}).get('origin') == 'machine':
            continue
        before = known.get(key) or {}
        event = event_of(source, item, lid, list_kind, key, before, now)
        if event:
            refs.pop((before.get('project_id'), before.get('remote_id')), None)
            refs[lid, remote], known[key] = key, event['metadata']
            events[key] = event
    if removed:
        round_['removed'][lid] = sorted(removed)
    else:
        round_['removed'].pop(lid, None)
    return list(events.values()), next_link, delta


def sync(store, config, account, helpers):
    with ms_graph.budget(ms_graph.ROUND_SECONDS):
        return sync_round(store, Source(config, account, helpers))


def sync_round(store, source):
    aid = source.account['id']
    state = store.checkpoint(aid) or {}
    now = timestamp(source.helpers.now())
    uid = source.verify()
    if state.get('member_id', uid) != uid:
        raise source.helpers.SourceError('account_identity_mismatch')
    if 'member_id' not in state:
        state.update(member_id=uid, migrate_until=now.isoformat())
    elif state.get('migrate_until') and state.get('caught_up') and not state.get('round'):
        # The first round was read and every open task since has its to-do: the import is done.
        count = imported(store, aid)
        if count is not None:
            state.pop('migrate_until')
            state['ms_todo_import'] = {'at': now.isoformat(), 'count': count}
    known, links = previous(store, aid)
    refs = {(meta.get('project_id'), meta.get('remote_id')): key for key, meta in known.items()}
    cursors = state.setdefault('delta_links', {})
    round_ = state.get('round')
    if not round_:
        found = source.lists(state.get('machine_list_id'))
        removed = {}
        for lid, remote in refs:
            if lid not in found:
                removed.setdefault(lid, []).append(remote)
        round_ = state['round'] = {'lists': list(found.items()), 'next': None, 'removed': removed}
        for lid in cursors.keys() - found.keys():
            del cursors[lid]

    def save(events, more):
        state.update(provider=SERVICE, writes=[], mode='incremental' if not more or state.get('caught_up') else 'full',
                     coverage_complete=not more)
        if not more:
            state.pop('round', None)
            state['caught_up'] = True
        store.commit_page(aid, state, events, empty_receipt=False)

    count, mode = 0, 'incremental' if state.get('caught_up') else 'full'
    for n in range(MAX_PAGES):
        if n and ms_graph.left() < 5:
            break
        if round_['lists']:
            lid, list_kind = round_['lists'][0]
            events, next_link, delta = read_page(source, lid, list_kind, round_['next'] or cursors.get(lid), known, links, refs, round_, now)
            round_['next'] = next_link
            if delta:
                cursors[lid] = delta
                round_['lists'].pop(0)
        else:
            # A move with our link in the destination has already replaced the old reference. Retire only IDs
            # still in their original list. Drain the deferred tombstones in bounded pages too.
            events = []
            for lid in list(round_['removed']):
                pending = round_['removed'][lid]
                room = PAGE_SIZE - len(events)
                for remote in pending[:room]:
                    key = refs.pop((lid, remote), None)
                    if key:
                        events.append({'account_id': aid, 'source_id': task_sync.SOURCE + key, 'kind': KIND,
                                       'occurred_at': now.isoformat(), 'title': '', 'body': '', 'metadata': {},
                                       'deleted': True, 'reviewed': True, 'gone': 'deleted'})
                if len(pending) > room:
                    round_['removed'][lid] = pending[room:]
                    break
                del round_['removed'][lid]
                if len(events) >= PAGE_SIZE:
                    break
        more = bool(round_['lists'] or round_['removed'])
        count += len(events)
        save(events, more)
        if not more:
            return {'mode': mode, 'events': count, 'more': False}
    return {'mode': mode, 'events': count, 'more': True}


def check(config, account, helpers):
    source = Source(config, account, helpers)
    source.verify()
    source.page('todo.lists', {'$top': 1})


def writes_on(config, account, helpers, source=None):
    return set()
