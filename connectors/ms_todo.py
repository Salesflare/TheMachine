"""Microsoft To Do through its own broker consent.

What comes in (delta cursor per owned, unshared list):
- All open tasks on first sync (migrate_until), then tasks that surface (task_sync.surfaces); completed tasks from the
  last 30 days as context only. Shared and unowned lists stay out. A task the owner puts in The Machine's own Work or
  Personal list is theirs, on that side; its copies there are never brought in as owner tasks.

What goes out (write, after each finished read round, while Can do things is on; machine/todos/task_sync.py chooses):
- One copy of each to-do in For you (task_sync.to_copy: every task app that writes gets its own), in an owned, unshared "Personal - The Machine" or "Work -
  The Machine" list (unsure ones too) made when first needed (recreated if deleted; skipped if shared). The lists are
  The Machine's by their ids in the checkpoint (task_sync.adopt), so the owner may rename them; a "The Machine" list
  from before is renamed to the Work one, once. Copies carry only title, due date and a Machine linkedResource back to
  the to-do (never message text), so moving a copy between owned lists keeps its tie and a lost create response
  settles on the next read without duplicating. A copy whose to-do turns out to be on the other side moves to that list:
  To Do has no move, so it is made there again and The Machine's old copy deleted (not one the owner added notes, a
  reminder or a file to; a lost answer is settled next pass through stale_copies).
- A copy's title follows its to-do's new one (task_sync.to_retitle), unless the owner changed it in To Do since:
  then theirs wins.
- Done or Not needed here, also from another task app, completes the task there (owner-made tasks only on the owner's own decision; repeating tasks
  wait for Undo); Undo reopens it. A copy whose to-do leaves For you stays open (moved_body): snoozed, its due date
  moves to the day it is back; waiting on others, to when it is time to chase them, with the category Waiting. The
  to-do's own due date stays as a "Due ..." line in its notes, and all goes back once it is in For you again. Nothing
  of the owner's is deleted there. Only decisions since writes were enabled go out.
- The order (arrange, task_sync.layout): To Do's API has no order, so a copy in Needs you is important and a waiting or
  snoozed one normal, set only when that changes.

Abilities (machine/abilities.py): Brings in signals is the sync; Can do things is write (its switch on the card)."""
import contextlib
import datetime as dt
import json
import logging
import re
from urllib.parse import unquote, urlsplit

from machine import abilities
from machine.sources import ical
from machine.sources import ms_graph
from machine.todos import task_sync
from machine import kinds
from machine.dashboard_link import dashboard_link
from machine.text import plain_html
from machine.sources.reading import MICROSOFT_SERVICES

APP = 'Microsoft To Do'
SERVICE = 'ms_todo'
MACHINE_LIST = 'The Machine'  # the application name on each copy's link back (its marker); list names: task_sync.PLACES
LIST_KEYS = {'work': 'machine_list_id', 'personal': 'personal_list_id'}  # in its checkpoint: its lists' ids
KIND = task_sync.kind_of(SERVICE)
KINDS = {KIND: kinds.KINDS[KIND]['name']}
VIEWS = {KIND: 'card'}
WHAT = 'Bring in your open tasks, and sync to-dos both ways, Done included.'
SETUP = {
    'label': APP, 'what': WHAT, 'broker': True,
    'account': {'id': 'ms-todo', 'service': SERVICE, 'transport': 'broker', 'boundary': 'personal', 'poll_seconds': 300},
    'account_page': 'ms-todo',
    'note': 'Sign in with Microsoft from Connections, + Add.',
    'hints': {'ms_todo_not_connected': 'Connect Microsoft To Do again',
              'ms_todo_not_granted': 'Connect Microsoft To Do again',
              'ms_todo_signin_expired': 'Connect Microsoft To Do again'},
}
LOG = logging.getLogger('personal-assistant')
MAX_LISTS = 200
MAX_LIST_PAGES = 10
MAX_PAGES = 20
PAGE_SIZE = 50
MAX_PAGE_ITEMS = 500
MAX_TEXT = 4000
COMPLETED_DAYS = 30
PUSH_MAX = 50
STATUSES = {'close': 'completed', 'reopen': 'notStarted'}  # task_sync.to_push's asks, as Graph task statuses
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

    def call(self, method, params=None, account=None, body=None, write=False, headers=None):
        try:
            return ms_graph.call(self.config, self.helpers.credential, account or self.account, method, params,
                                 body=body, write=write, headers=headers, timeout=30)
        except ms_graph.GraphError as error:
            category = error.category
            if category in ('outlook:microsoft_signin_pending', 'microsoft_broker_busy', 'microsoft_signin_blocked'):
                code = category
            elif 'signin_expired' in category or error.status == 401:
                code = 'ms_todo_signin_expired'
            elif category == 'microsoft_scope_not_granted' or error.status == 403:
                code = 'ms_todo_not_granted'
            elif category in ('microsoft_broker_not_configured', 'microsoft_signin_unreadable'):
                code = 'ms_todo_not_connected'
            else:
                code = 'ms_todo_http'
            if error.said:  # Graph's own words, so the next refusal says why (never a token or content)
                LOG.warning('ms_todo graph refused route=%s status=%s code=%s message=%s', error.route, error.status, *error.said)
            raise self.helpers.SourceError(code, error.status, retry_after=error.retry_after) from None

    def verify(self):
        me = self.call('me', {'$select': 'id,mail,userPrincipalName'})
        if not isinstance(me, dict) or not me.get('id') or ms_graph.identity(me) != self.account['email'].strip().lower():
            raise self.helpers.SourceError('account_identity_mismatch')
        return str(me['id'])

    def page(self, method, params, headers=None):
        page = self.call(method, params, headers=headers)
        if not isinstance(page, dict) or not isinstance(page.get('value'), list) or len(page['value']) > MAX_PAGE_ITEMS:
            raise self.helpers.SourceError('ms_todo_invalid_page')
        return page

    def lists(self, state):
        """Every list of this account: {list_id: {'kind', 'owner', 'shared', 'machine'}}. List names are not kept:
        'machine' is the side of The Machine's own ones, by their ids in the checkpoint (state; task_sync.adopt goes by
        their names only once)."""
        found, seen, link, count = {}, set(), None, 0
        for _ in range(MAX_LIST_PAGES):
            page = self.page('todo.lists', {'$link': link} if link else {'$top': PAGE_SIZE})
            for row in page['value']:
                if not isinstance(row, dict) or not identifier(row.get('id')):
                    raise self.helpers.SourceError('ms_todo_invalid_page')
                count += 1
                if count > MAX_LISTS:
                    raise self.helpers.SourceError('ms_todo_too_many_lists')
                found[row['id']] = {
                    'kind': str(row.get('wellknownListName') or 'none'),
                    'owner': row.get('isOwner') is True,
                    'shared': row.get('isShared') is not False,
                    'named': task_sync.place_of(row.get('displayName')),
                }
            link = page.get('@odata.nextLink')
            if not link:
                own = task_sync.adopt(state, LIST_KEYS, {lid: info['named'] for lid, info in found.items() if private(info)})
                for lid, info in found.items():
                    del info['named']
                    info['machine'] = own.get(lid)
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


def private(info):
    """Whether a list is owned by the account's owner and unshared (safe to read and write)."""
    return bool(info) and info.get('owner') is True and info.get('shared') is False


def event_of(source, item, lid, list_kind, key, before, now, copy=False, side=None, ours=()):
    """Keep only the task's title as its owner's words. Pasted descriptions stay in sealed evidence. copy: one The
    Machine made (never brought in as the owner's). side: the owner's own task in The Machine's Work or Personal list.
    ours: the lines The Machine put on top of a copy's notes (task_sync.written), which aren't the owner's."""
    day, due_at = due_of(item)
    completed = moment(item.get('completedDateTime'))
    if completed and completed.tzinfo is None:
        completed = completed.replace(tzinfo=dt.timezone.utc)
    status = item.get('status')
    if status not in ('notStarted', 'inProgress', 'completed', 'waitingOnOthers', 'deferred'):
        raise source.helpers.SourceError('ms_todo_invalid_page')
    done = status == 'completed'
    if not copy and done and not before and (not completed or completed < now - dt.timedelta(days=COMPLETED_DAYS)):
        return None
    resources = item.get('linkedResources') or ()
    url, thread = source.flagged_mail(resources, before) if list_kind == 'flaggedEmails' and not copy else (None, None)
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
            **({'due_at': due_at} if due_at else {}), **({'mail_thread': thread} if thread else {}),
            **({'machine': True} if copy else {'side': side} if side else {}),
            # notes, a reminder or a file the owner put on a copy: it is never made again elsewhere (write's moves)
            **({'owner_added': True} if copy and (task_sync.noted(text, [], ours).strip() or item.get('isReminderOn') or item.get('hasAttachments')) else {})}
    return {'account_id': source.account['id'], 'source_id': task_sync.SOURCE + key, 'kind': KIND,
            'occurred_at': changed.isoformat(), 'title': ' '.join(str(item.get('title') or '').split())[:500] or 'Microsoft To Do task',
            'body': text[:MAX_TEXT], 'metadata': meta, 'deleted': False, 'reviewed': True}


def machine_marker(item):
    """The key inside a Machine linkedResource ('tm:<key>'), or None."""
    for resource in item.get('linkedResources') or ():
        if isinstance(resource, dict) and resource.get('applicationName') == MACHINE_LIST:
            value = str(resource.get('externalId') or '')
            if value.startswith('tm:') and len(value) > 3:
                return value[3:]
    return None


def read_page(source, lid, list_info, cursor, known, links, refs, round_, now, settled):
    # Task delta refuses $top with a 400 ("Delta query is not supported by this resource"); the page size is asked as a
    # preference instead, and MAX_PAGE_ITEMS still bounds whatever Graph sends.
    start = {'id': lid, '$expand': 'linkedResources'}
    prefer = {'Prefer': [f'odata.maxpagesize={PAGE_SIZE}']}
    if not cursor:
        round_['removed'][lid] = sorted(remote for (where, remote) in refs if where == lid)
    try:
        page = source.page('todo.delta', {'id': lid, '$link': cursor} if cursor else start, prefer)
    except source.helpers.SourceError as error:
        if not cursor or error.status not in (400, 410):
            raise
        # Go back to a full snapshot of this list; only resolve absent tasks after reading the other lists too.
        round_['removed'][lid] = sorted(remote for (where, remote) in refs if where == lid)
        page = source.page('todo.delta', start, prefer)
        cursor = None
    next_link, delta = page.get('@odata.nextLink'), page.get('@odata.deltaLink')
    if bool(next_link) == bool(delta) or not isinstance(next_link or delta, str) or (next_link and next_link == cursor):
        raise source.helpers.SourceError('ms_todo_invalid_page')
    removed = set(round_['removed'].get(lid) or ())
    events = {}
    list_kind = str(list_info.get('kind') or 'none')
    for item in page['value']:
        if not isinstance(item, dict) or not identifier(item.get('id')):
            raise source.helpers.SourceError('ms_todo_invalid_page')
        remote = item['id']
        if '@removed' in item:
            if (lid, remote) in refs:
                removed.add(remote)
            continue
        removed.discard(remote)
        marker = machine_marker(item)
        if marker and task_sync.NEW + marker in links:
            # Lost create response: settle the outbox row to its key so it is never created a second time.
            key, copy = marker, True
            settled.append(key)
            links[key] = {**links.pop(task_sync.NEW + key), 'external_id': key}
        elif marker and marker in links:
            key, copy = marker, links[marker].get('origin') == 'machine'
        elif marker:
            continue  # unrecognized or unlinked Machine marker: never adopt as an owner task
        else:  # one the owner put in The Machine's own list is theirs, on that list's side (adopt_task)
            key = refs.get((lid, remote), remote)
            copy = (links.get(key) or {}).get('origin') == 'machine'
        before = known.get(key) or {}
        event = event_of(source, item, lid, list_kind, key, before, now, copy=copy, side=list_info.get('machine'),
                         ours=task_sync.written(links[key])[2] if copy and key in links else ())
        if event:
            refs.pop((before.get('project_id'), before.get('remote_id')), None)
            refs[lid, remote], known[key] = key, event['metadata']
            events[key] = event
    if removed:
        round_['removed'][lid] = sorted(removed)
    else:
        round_['removed'].pop(lid, None)
    return list(events.values()), next_link, delta


def unlink_shared(store, aid, all_lists, known, links, at):
    """End ties whose list became shared or unowned: nothing is read or written there again, and open to-dos stay."""
    drop = [key for key, link in links.items() if not key.startswith(task_sync.NEW)
            and (lid := (known.get(key) or {}).get('project_id') or link.get('list_id'))
            and lid in all_lists and not private(all_lists[lid])]
    if drop:
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for key in drop:
                task_sync.unlink(db, SERVICE, aid, key, at=at)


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
        count = task_sync.imported(store, SERVICE, aid)
        if count is not None:
            state.pop('migrate_until')
            state['ms_todo_import'] = {'at': now.isoformat(), 'count': count}
    known, links = task_sync.previous(store, SERVICE, aid)
    refs = {(meta.get('project_id'), meta.get('remote_id')): key for key, meta in known.items()}
    cursors = state.setdefault('delta_links', {})
    round_ = state.get('round')
    if not round_:
        all_lists = source.lists(state)
        state['lists'] = all_lists
        readable = {lid: info for lid, info in all_lists.items() if private(info)}
        removed = {}
        for lid, remote in refs:
            if lid not in all_lists:
                removed.setdefault(lid, []).append(remote)
        round_ = state['round'] = {'lists': [[lid, info] for lid, info in readable.items()], 'next': None, 'removed': removed}
        for lid in cursors.keys() - readable.keys():
            del cursors[lid]

    writing = abilities.actions_on(source.account)

    def save(events, more, settled):
        if settled:
            with store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for key in settled:
                    task_sync.made(db, SERVICE, aid, key, key, at=now.isoformat())
        state.update(provider=SERVICE, writes=[], mode='incremental' if not more or state.get('caught_up') else 'full',
                     coverage_complete=not more)
        if not more:
            state.pop('round', None)
            state['caught_up'] = True
            if writing:  # only what is decided from then on goes out (turned on again: abilities.check keeps when)
                state.setdefault('writes_since', now.isoformat())
        store.commit_page(aid, state, events, empty_receipt=False)

    count, mode = 0, 'incremental' if state.get('caught_up') else 'full'
    for n in range(MAX_PAGES):
        if n and ms_graph.left() < 5:
            break
        settled = []
        if round_['lists']:
            lid, raw_info = round_['lists'][0]
            list_info = (raw_info if isinstance(raw_info, dict)
                         else {'kind': raw_info, 'owner': True, 'shared': False, 'machine': own_lists(state).get(lid)})
            try:
                events, next_link, delta = read_page(source, lid, list_info, round_['next'] or cursors.get(lid),
                                                     known, links, refs, round_, now, settled)
            except source.helpers.SourceError as error:
                if error.category != 'ms_todo_http' or error.status != 404:
                    raise
                # The list was deleted since the round began: its tasks are gone, unless a move took them elsewhere.
                events, next_link, delta = [], None, None
                round_['removed'][lid] = sorted(remote for where, remote in refs if where == lid)
                state['lists'].pop(lid, None)
                cursors.pop(lid, None)
            round_['next'] = next_link
            if delta:
                cursors[lid] = delta
            if not next_link:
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
        save(events, more, settled)
        if not more:
            all_lists = state.get('lists')
            if not isinstance(all_lists, dict):
                all_lists = state['lists'] = source.lists(state)
            unlink_shared(store, aid, all_lists, known, links, now.isoformat())
            if writing:
                write(source, store, state, all_lists)
                if arrange(source, store, state, all_lists):
                    store.commit_page(aid, state, [], record_sync=False, empty_receipt=False)  # what it set, kept
            return {'mode': mode, 'events': count, 'more': False}
    return {'mode': mode, 'events': count, 'more': True}


def check(config, account, helpers):
    source = Source(config, account, helpers)
    source.verify()
    source.page('todo.lists', {'$top': 1})


def writes_on(config, account, helpers, source=None):
    """No drafts for a run to write to Microsoft To Do: what goes there is write's, by itself."""
    return set()


# ------------------------------------------------------------------------------------------- The Machine's side

def own_lists(state):
    """{list id: 'work' or 'personal'} of The Machine's own lists, as its checkpoint keeps them."""
    return {state[key]: side for side, key in LIST_KEYS.items() if state.get(key)}


def places(state, lists):
    """{list id: 'work' or 'personal'}: The Machine's own lists (their ids: task_sync.adopt) that are still private."""
    return {lid: side for lid, side in own_lists(state).items() if private(lists.get(lid))}


def list_blocked(state, lists, side):
    """True when The Machine's list for this side exists and is shared or not owned: no copies go there."""
    own = state.get(LIST_KEYS[side])
    return bool(own) and own in lists and not private(lists[own])


def destination(source, state, lists, side):
    """Where copies of one side go (task_sync.PLACES): an owned, unshared list of The Machine's, by its id whatever the
    owner calls it, created when first needed and again once deleted; the one from before is renamed to the Work one,
    once, keeping its id and tasks. None when the list is shared or creation was refused."""
    key = LIST_KEYS[side]
    own = state.get(key)
    if own and own in lists:
        if not private(lists[own]):
            return None
        if state.get('rename') == own:
            try:
                source.call('todo.lists.update', {'id': own}, body={'displayName': task_sync.PLACES[side]}, write=True)
            except source.helpers.SourceError as error:
                if not refused(error):
                    raise
            state.pop('rename')  # refused: kept as it is, not asked again
        return own
    try:
        created = source.call('todo.lists.create', body={'displayName': task_sync.PLACES[side]}, write=True)
    except source.helpers.SourceError as error:
        if refused(error):
            return None
        raise
    if not isinstance(created, dict) or not identifier(created.get('id')):
        raise source.helpers.SourceError('ms_todo_invalid_page')
    if created.get('isOwner', True) is not True or created.get('isShared', False) is not False:
        return None
    lid = created['id']
    state[key] = lid
    lists[lid] = {'kind': str(created.get('wellknownListName') or 'none'), 'owner': True, 'shared': False, 'machine': side}
    return lid


def due_body(link):
    """Graph dateTimeTimeZone for a to-do's due date (or None): the owner's own day at midnight, as 'park' sends it. To Do
    keeps the date as it is sent and drops the time, whatever the time zone says: a time in UTC showed another day."""
    day = task_sync.local_due(link['due'], link['due_at'])[0]
    return {'dateTime': f'{day}T00:00:00', 'timeZone': 'UTC'} if re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(day or '')) else None


def moved_body(link, ask, fresh=None, tidy=False):
    """What moves a copy for its to-do (task_sync.to_push), and its mark with what it wrote (task_sync.wrote): 'park'
    moves its due date to the day the to-do is back (To Do keeps the day only), keeps the to-do's own due date as a
    line on top of its notes, and gives it the category Waiting while it waits on others; 'back' puts its date back
    and takes away only the lines The Machine added, as it added them. fresh: the task read just now; its notes change
    only when they are plain text there, never HTML (then only its date and category move). One an older version
    completed for this is opened again."""
    meta = json.loads(link['task_meta'] or '{}')
    real, real_time = task_sync.local_due(link['due'], link['due_at'])
    if ask == 'park':
        due = {'dateTime': f"{task_sync.landing(link['away']['until'])[0]}T00:00:00", 'timeZone': 'UTC'}
    else:
        due = due_body(link)
    day = due_of({'dueDateTime': due})[0] or ''  # what it shows: the to-do's own due date goes in its notes when it isn't this
    waiting = ask == 'park' and link['away']['waiting']
    body = {'dueDateTime': due, 'categories': [c for c in meta.get('categories') or [] if c != task_sync.WAITING_CATEGORY]
            + ([task_sync.WAITING_CATEGORY] if waiting else [])}
    added = []
    notes = (fresh or {}).get('body') if isinstance((fresh or {}).get('body'), dict) else None
    if notes is not None and str(notes.get('contentType') or 'text').lower() == 'text':
        text = str(notes.get('content') or '')
        added = [task_sync.due_line(real, real_time)] if not tidy and ask == 'park' and real and real != day else []
        changed = task_sync.noted(text, added, task_sync.written(link)[2])
        if changed != text:
            body['body'] = {'content': changed, 'contentType': 'text'}
    if link['reopen']:
        body['status'] = 'notStarted'
    shown = due_of({'dueDateTime': due})
    return body, shown[1] or shown[0] or '', added


def adding(config, link, needs=False):
    """One copy for Microsoft To Do: its title, due date and a Machine linkedResource back to the to-do. No message text.
    needs: its to-do is in Needs you, so it is made important at once (arrange)."""
    key, sid = link['external_id'].removeprefix(task_sync.NEW), link['suggestion_id']
    body = {'title': ' '.join(str(link['title'] or '').split())[:500] or 'To-do', **({'importance': 'high'} if needs else {})}
    due = due_body(link)
    if due:
        body['dueDateTime'] = due
    root = dashboard_link(config)
    resource = {'applicationName': MACHINE_LIST, 'displayName': 'Open in The Machine', 'externalId': f'tm:{key}'}
    if root:
        resource['webUrl'] = f'{root}#card={sid}'
    body['linkedResources'] = [resource]
    return body


def refused(error):
    """A 4xx Graph refusal that isn't auth or a rate limit: don't retry the same write forever."""
    return isinstance(error.status, int) and 400 <= error.status < 500 and error.status not in (401, 403, 429)


def arrange(source, store, state, lists):
    """Microsoft To Do can't be ordered through its API, so what the dashboard's order says goes in importance
    (task_sync.layout): high for a copy in Needs you, normal for one waiting on others or snoozed (each dated for when
    it is back). Only when its group changed since The Machine last set it, and only when the task doesn't show it
    already: one the owner changed stays until its group changes. At most task_sync.ARRANGE_MAX a pass. Returns how
    many changed, or True when only what it keeps changed."""
    config, mine = source.config, source.account['id']
    own = places(state, lists)
    with store.connect() as db:
        wanted = task_sync.layout(db, SERVICE, mine, own, config.get('digest_at', '08:30'))
    written, now_in, changed = state.get('importance') or {}, {}, 0
    for lid, groups in wanted.items():
        for group, items in groups.items():
            for item in items:
                key, meta = item['external_id'], item['meta']
                if written.get(key) == group or not identifier(meta.get('remote_id')):
                    now_in[key] = written.get(key)
                    continue
                importance = 'high' if group == 'needs' else 'normal'
                if meta.get('importance') != importance:
                    if changed >= task_sync.ARRANGE_MAX or (ms_graph.left() is not None and ms_graph.left() < 5):
                        continue  # the next pass
                    try:
                        source.call('todo.tasks.update', {'id': lid, 'task': meta['remote_id']}, body={'importance': importance}, write=True)
                    except source.helpers.SourceError as error:
                        if error.status != 404 and not refused(error):
                            raise
                        continue  # deleted or refused since the read: the next read says what it is
                    changed += 1
                now_in[key] = group
    state['importance'] = {k: v for k, v in now_in.items() if v}
    return changed or state['importance'] != written


def write(source, store, state, lists):
    """One pass of what The Machine says in Microsoft To Do (task_sync.to_copy and to_push), through the client that
    just read it: copies of new to-dos (task_sync.to_copy: every task app that writes gets its own), then closes and
    reopens. Returns how many writes went."""
    config, account = source.config, source.account
    when, mine, accounts = timestamp(source.helpers.now()), account['id'], config.get('accounts', [])
    at, since = when.isoformat(), max(state['writes_since'], str(account.get('writes_since') or ''))
    blocked = {side for side in task_sync.PLACES if list_blocked(state, lists, side)}  # shared: they wait
    with store.connect() as db:
        # its reads run outside the write lock (they can take long on a busy disk, and a press would wait behind
        # them): each reserve or unlink below is one statement and commits on its own; this account's syncs run one at a time
        db.isolation_level = None
        for sid in task_sync.to_copy(db, mine, accounts):
            task_sync.reserve(db, SERVICE, mine, sid, at=at)
        news = [link for link in task_sync.pending(db, SERVICE, mine, accounts) if link['side'] not in blocked][:task_sync.COPY_MAX]
        needs = {r[0] for r in db.execute(f'SELECT id FROM suggestions WHERE id IN {task_sync.for_you()}')}  # made important at once (arrange)
        stale = state.setdefault('stale_copies', {})  # {key: [list, task]}: old copies of moves whose answer was lost
        for key in list(stale):
            row = db.execute('SELECT metadata FROM events WHERE account_id=? AND source_id=? AND kind=?', (mine, task_sync.SOURCE + key, KIND)).fetchone()
            meta = json.loads(row['metadata'] or '{}') if row else {}
            if [meta.get('project_id'), meta.get('remote_id')] == stale[key]:
                del stale[key]  # no new copy came: the move goes again
        moves = [(link, side) for link, side in task_sync.to_move(db, SERVICE, mine, accounts, places(state, lists))
                 if side not in blocked and link['external_id'] not in stale and not json.loads(link['task_meta'] or '{}').get('owner_added')]
        moving = {link['external_id'] for link, _ in moves}
        pushes = []
        for link, ask, mark in task_sync.to_push(db, SERVICE, mine, at, since, config.get('digest_at', '08:30')):
            meta = json.loads(link['task_meta'] or '{}')
            lid, remote = meta.get('project_id'), meta.get('remote_id')
            if link['external_id'] in moving:
                continue  # its new copy is open: what it asks goes next pass, to that one
            if not private(lists.get(lid)) or not identifier(remote):
                task_sync.unlink(db, SERVICE, mine, link['external_id'], at=at)  # list is shared or gone: never written to
            else:
                pushes.append((link, lid, remote, ask, mark))
        titles = []
        for link, title in task_sync.to_retitle(db, SERVICE, mine, accounts):
            meta = json.loads(link['task_meta'] or '{}')
            if link['external_id'] not in moving and link['external_id'] not in stale and private(lists.get(meta.get('project_id'))) \
                    and identifier(meta.get('remote_id')):
                titles.append((link, meta['project_id'], meta['remote_id'], title))
    pushes = pushes[:PUSH_MAX]
    titles = titles[:max(0, PUSH_MAX - len(pushes))]
    # the Work list from before is renamed also with nothing to send
    sides = {link['side'] for link in news} | {side for _, side in moves} | ({'work'} if state.get('rename') else set())
    clean_notes = bool(dashboard_link(config)) and state.get('notes_v2') is not True
    if not sides and not pushes and not stale and not titles and not clean_notes:
        return 0
    written, created_events = 0, []
    try:
        for key, (lid, remote) in list(stale.items()):  # the new copy is there: the old one goes
            try:
                source.call('todo.tasks.delete', {'id': lid, 'task': remote}, write=True)
            except source.helpers.SourceError as error:
                if error.status != 404 and not refused(error):
                    raise
            del stale[key]
        targets = {side: destination(source, state, lists, side) for side in sorted(sides)}

        def create(link, side):
            """A copy in its side's list: the created task, or None when it can't go there now."""
            target = targets[side]
            if not target or (ms_graph.left() is not None and ms_graph.left() < 5):
                return None
            payload = adding(config, link, link['suggestion_id'] in needs)
            try:
                created = source.call('todo.tasks.create', {'id': target}, body=payload, write=True)
            except source.helpers.SourceError as error:
                if error.status == 404:
                    # The Machine's list was deleted after the read: drop its id and recreate it on the next pass.
                    state.pop(LIST_KEYS[side], None)
                    lists.pop(target, None)
                    targets[side] = None
                    return None
                if refused(error):
                    return False
                raise
            if not isinstance(created, dict) or not identifier(created.get('id')):
                raise source.helpers.SourceError('ms_todo_invalid_page')
            key = link['external_id'].removeprefix(task_sync.NEW)
            created_events.append(event_of(source, {**payload, 'status': 'notStarted', **created}, target, 'machine', key, {}, when, copy=True))
            return created

        for link in news:
            created = create(link, link['side'])
            if created is False:
                with store.connect() as db:
                    task_sync.unlink(db, SERVICE, mine, link['external_id'], at=at)
            elif created:
                with store.connect() as db:
                    key = link['external_id'][len(task_sync.NEW):]
                    task_sync.made(db, SERVICE, mine, key, key, at=at)
                written += 1
        # To Do can't move a task between lists: the copy is made again in the other list, the same link back on it,
        # then The Machine's old copy is deleted (never an owner's task: to_move gives only its own copies, and none the
        # owner added to). The old one is kept in stale first: when an answer is lost, the next pass, after a read,
        # deletes it once the new copy is there, or moves again when it isn't.
        for link, side in moves:
            meta, key = json.loads(link['task_meta'] or '{}'), link['external_id']
            stale[key] = [meta.get('project_id'), meta.get('remote_id')]
            created = create(link, side)
            if not created:
                del stale[key]
                continue
            try:
                source.call('todo.tasks.delete', {'id': meta.get('project_id'), 'task': meta.get('remote_id')}, write=True)
            except source.helpers.SourceError as error:
                if error.status != 404:
                    if not refused(error):
                        raise
                    created_events.pop()  # the old one stays: the new one goes again, so there is never a second copy
                    with contextlib.suppress(source.helpers.SourceError):
                        source.call('todo.tasks.delete', {'id': targets[side], 'task': created['id']}, write=True)
                    del stale[key]
                    continue
            del stale[key]
            written += 1
        fresh_reads = 0
        for link, lid, remote, ask, mark in pushes:
            if ms_graph.left() is not None and ms_graph.left() < 5:
                break
            if ask in STATUSES:
                body, done = {'status': STATUSES[ask]}, mark
            else:
                fresh = None
                if task_sync.notes_wanted(link, ask):  # its notes as they are now, whole: never from the plain, clipped event
                    if fresh_reads >= task_sync.FRESH_MAX:
                        continue  # the next pass
                    fresh_reads += 1
                    try:
                        fresh = source.call('todo.tasks.get', {'id': lid, 'task': remote})
                    except source.helpers.SourceError as error:
                        if error.status != 404:
                            raise
                body, shown, added = moved_body(link, ask, fresh, tidy=bool(dashboard_link(config)))
                done = task_sync.wrote(mark, shown, added)  # what it shows now: read back, not the owner's move
            try:
                source.call('todo.tasks.update', {'id': lid, 'task': remote}, body=body, write=True)
            except source.helpers.SourceError as error:
                if refused(error):
                    with store.connect() as db:
                        task_sync.mark(db, SERVICE, mine, link['external_id'], done, at=at)
                    continue
                raise
            with store.connect() as db:
                task_sync.mark(db, SERVICE, mine, link['external_id'], done, at=at)
            written += 1
        for link, lid, remote, title in titles:  # read back, the new title is the to-do's own: nothing is marked
            if ms_graph.left() is not None and ms_graph.left() < 5:
                break
            try:
                source.call('todo.tasks.update', {'id': lid, 'task': remote}, body={'title': title}, write=True)
            except source.helpers.SourceError as error:
                if error.status != 404 and not refused(error):
                    raise
                continue  # deleted or refused since the read: the next read says what it is
            written += 1
        if clean_notes:
            written += tidy(source, store, state, lists)
    finally:
        store.commit_page(mine, state, created_events, record_sync=False, empty_receipt=False)  # where copies go, kept
    return written


def tidy(source, store, state, lists):
    def update(link, meta):
        before = task_sync.written(link)[2]
        lid, remote = meta.get('project_id'), meta.get('remote_id')
        if not before or not private(lists.get(lid)) or not identifier(remote):
            return False
        if ms_graph.left() is not None and ms_graph.left() < 5:
            return None
        params = {'id': lid, 'task': remote}
        try:
            item = source.call('todo.tasks.get', params)
            notes = item.get('body') or {}
            if str(notes.get('contentType') or 'text').lower() != 'text':
                return False  # never serialize the owner's HTML back to the provider
            old = str(notes.get('content') or '')
            clean = task_sync.tidy_note(old, before)
            if old == clean:
                return False
            source.call('todo.tasks.update', params, body={'body': {'content': clean, 'contentType': 'text'}}, write=True)
            return True
        except source.helpers.SourceError as error:
            if not refused(error):
                raise
            return False
    return task_sync.tidy_copies(store, SERVICE, source.account['id'], state, update)
