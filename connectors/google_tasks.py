"""Google Tasks through its own Google sign-in, asked for only when Google Tasks is added.

The tasks scope (https://www.googleapis.com/auth/tasks) is never part of the first Google sign-in. It is asked for
only when the owner adds Google Tasks under + Add, as incremental consent on The Machine's own Google app (the
control plane's, never the mail sign-in's). Its refresh token is kept here (machine/sources/mail_grants.py, provider google_tasks)
and access tokens come from its own broker (google_tasks_broker, machine/sources/google_api.py), as for Google Meet. Declining it,
or removing Google Tasks, leaves Gmail and Calendar as they are.

What comes in (an updatedMin cursor per list; Google Tasks lists are always the owner's own):
- All open tasks on first sync (migrate_until), then tasks that surface (task_sync.surfaces); completed tasks from the
  last 30 days as context only. A task the owner puts in The Machine's own Work or Personal list is theirs, on that
  side; its copies there are never brought in as owner tasks. A task made from a Gmail message ties to its mail thread, joining only an open to-do.

What goes out (write, after each finished read round, while Can do things is on; machine/todos/task_sync.py chooses):
- One copy of each to-do in For you (task_sync.to_copy: every task app that writes gets its own), in a "Personal - The Machine" or "Work -
  The Machine" list (unsure ones too) made when first needed (recreated if deleted). The lists are The Machine's by
  their ids in the checkpoint (task_sync.adopt), so the owner may rename them; nothing is renamed back. Copies carry
  only the title, due date and, in notes, a link back to the to-do and its key (tm:<key>), never message text, so a
  copy moved to another list keeps its tie and a lost create answer settles on the next read without a duplicate. A
  copy whose to-do turns out to be on the other side moves to that list (task_sync.to_move; Google's own move).
- A copy's title follows its to-do's new one (task_sync.to_retitle), unless the owner changed it in Google Tasks
  since: then theirs wins.
- Done or Not needed here, also from another task app, completes the task there (owner-made tasks only on the owner's own decision); Undo reopens
  it. A copy whose to-do leaves For you stays open (moved_body): snoozed, its due date moves to the day it is back;
  waiting on others, to when it is time to chase them, with a "Waiting on others" line in its notes. The to-do's own
  due date stays as a "Due ..." line there, and all goes back once it is in For you again. Nothing is deleted there.
  Only decisions since writes were turned on go out.
- The order (arrange, task_sync.layout): Needs you on top in the dashboard's order, then waiting and snoozed ones,
  with Google's own move, only for tasks whose place changed.

Abilities (machine/abilities.py): Brings in signals is the sync; Can do things is write (its switch on the card).

Config (a hosted Machine gets it from its control plane; a paired self-hosted one from pairing):
    "google_tasks_broker": {"url": "https://app.example.com/api/google-tasks/token"},
    "credentials": {"google_tasks-broker": "~/.local/share/personal-assistant/google-broker"}
"""
import datetime as dt
import json
import re
from urllib.parse import urlsplit

from machine import abilities
from machine.sources import google_api
from machine.todos import task_sync
from machine import kinds
from machine.dashboard_link import dashboard_link

APP = 'Google Tasks'
SERVICE = PROVIDER = 'google_tasks'  # its own sign-in and broker, never Gmail's
SCOPE = 'https://www.googleapis.com/auth/tasks'
LIST_KEYS = {'work': 'machine_list_id', 'personal': 'personal_list_id'}  # in its checkpoint: its lists' ids (task_sync.PLACES)
KIND = task_sync.kind_of(SERVICE)
KINDS = {KIND: kinds.KINDS[KIND]['name']}
VIEWS = {KIND: 'card'}
WHAT = 'Bring in your open tasks, and sync to-dos both ways, Done included.'
SETUP = {
    'label': APP, 'what': WHAT, 'broker': True,
    'account': {'id': 'google-tasks', 'service': SERVICE, 'transport': 'broker', 'boundary': 'personal', 'poll_seconds': 300},
    # Connect Google Tasks: on a hosted Machine under + Add (its control plane's own sign-in); on a paired self-hosted
    # one the same through the control plane (fleet.SIGNIN_OF, onboarding.connect_grant)
    'account_page': 'source-google_tasks',
    'note': 'Sign in with Google from Connections, + Add.',
    'hints': {'google_tasks_not_connected': 'Connect Google Tasks again',
              'google_tasks_signin_expired': 'Connect Google Tasks again'},
}
MAX_LISTS = 200
PAGE_SIZE = 100   # Google's most per page
MAX_PAGES = 20
MAX_TEXT = 4000
COMPLETED_DAYS = 30
PUSH_MAX = 50
STATUSES = {'close': {'status': 'completed'}, 'reopen': {'status': 'needsAction', 'completed': None}}
ID = re.compile(r'[A-Za-z0-9_-]{1,256}')
GMAIL_THREAD = re.compile(r'[0-9a-f]{8,32}')
NOT_CONNECTED = ('google_scope_not_granted', 'google_broker_not_connected', 'google_broker_not_configured', 'google_broker_not_https', 'google_signin_unreadable')


def identifier(value):
    return isinstance(value, str) and bool(ID.fullmatch(value))


def timestamp(value):
    try:
        when = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except ValueError:
        return None
    return when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)


class Source:
    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers
        if account.get('transport') != 'broker' or not account.get('email') or account.get('shared'):
            raise helpers.SourceError('google_tasks_not_connected')
        self.signin = {'id': account['id'], 'email': account['email'].strip().lower(), 'transport': 'broker'}

    def call(self, method, params=None, body=None, write=False):
        try:
            return google_api.call(self.config, self.helpers.credential, self.signin, method, params, SCOPE, body=body,
                                   write=write, timeout=30, provider=PROVIDER)
        except google_api.BrokerError as error:
            status = error.status
            if error.category == 'tasks' and status != 401:
                code = 'google_tasks_http'  # Google's own answer (refused() reads it)
            elif error.category in NOT_CONNECTED:
                code = 'google_tasks_not_connected'
            elif status == 401:
                code = 'google_tasks_signin_expired'
            else:
                code = 'google_tasks_unreachable'
            raise self.helpers.SourceError(code, status, retry_after=error.retry_after or (60 if status == 429 else None)) from None

    def page(self, method, params, token):
        page = self.call(method, {**params, **({'pageToken': token} if token else {})})
        items, following = (page.get('items', []), page.get('nextPageToken') or '') if isinstance(page, dict) else (None, '')
        if (not isinstance(items, list) or len(items) > PAGE_SIZE or not isinstance(following, str) or (token and following == token)
                or not all(isinstance(item, dict) and identifier(item.get('id')) for item in items)):
            raise self.helpers.SourceError('google_tasks_invalid_page')
        return items, following

    def lists(self, state):
        """Every list: {list_id: {'machine': the side of The Machine's own ones, else None}} (list names are not kept).
        Its own are known by their ids in the checkpoint (state; task_sync.adopt goes by names only on the first pass),
        so the owner may rename them."""
        found, token = {}, ''
        for _ in range(MAX_LISTS // PAGE_SIZE + 1):
            items, token = self.page('tasks.tasklists.list', {'maxResults': PAGE_SIZE}, token)
            for row in items:
                found[row['id']] = task_sync.place_of(row.get('title'))
            if not token:
                # Google Tasks had no list of The Machine's before: one the owner calls "The Machine" stays theirs
                own = task_sync.adopt(state, LIST_KEYS, {lid: named for lid, named in found.items() if named != 'former'})
                return {lid: {'machine': own.get(lid)} for lid in found}
        raise self.helpers.SourceError('google_tasks_too_many_lists')

    def mail_thread(self, item, before):
        """A task made from a Gmail message: its Gmail link, and (only on the same connected Gmail address) its thread."""
        for link in item.get('links') or ():
            url = str(link.get('link') or '') if isinstance(link, dict) and link.get('type') == 'email' else ''
            parts = urlsplit(url)
            if parts.scheme != 'https' or parts.hostname != 'mail.google.com':
                continue
            if before.get('source_url') == url and before.get('mail_thread'):
                return url, before['mail_thread']
            thread = parts.fragment.rpartition('/')[2]
            mail = next((a for a in self.config.get('accounts', []) if a.get('service') == 'gmail' and not a.get('shared')
                         and self.signin['email'] in (str(a.get('email') or '').lower(), str(a.get('signin') or '').lower())), None)
            if not mail or not GMAIL_THREAD.fullmatch(thread):
                return url, None
            # A Gmail thread's id is its first message's id: the mail the task was made from, or the thread it started
            return url, {'account': mail['id'], 'thread': thread, 'message': thread}
        return None, None


def event_of(source, item, lid, key, before, now, copy=False, side=None):
    """Keep only the task's title as its owner's words; its notes stay sealed evidence. copy: one The Machine made
    (never brought in as the owner's). side: the owner's own task in The Machine's Work or Personal list."""
    status = item.get('status')
    if status not in ('needsAction', 'completed'):
        raise source.helpers.SourceError('google_tasks_invalid_page')
    done = status == 'completed'
    completed = timestamp(item.get('completed')) if item.get('completed') else None
    if not copy and done and not before and (not completed or completed < now - dt.timedelta(days=COMPLETED_DAYS)):
        return None
    url, thread = (None, None) if copy else source.mail_thread(item, before)
    due = str(item.get('due') or '')[:10]
    view = str(item.get('webViewLink') or '')
    changed = timestamp(item.get('updated')) or now
    notes = (task_sync.LEGACY_NOTE.sub('', str(item.get('notes') or '')) if copy else str(item.get('notes') or '')).strip()
    # Google Tasks keeps the empty rows people leave in a list: no title, so they never become a to-do (adopt_tasks)
    title = ' '.join(str(item.get('title') or '').split())[:500] or ('Google Tasks task' if notes else '')
    meta = {'provider': SERVICE, 'task_id': key, 'remote_id': item['id'], 'project_id': lid, 'from_me': True,
            # Google Tasks keeps no creation time: when the task was first seen changed
            'added_at': before.get('added_at') or changed.isoformat(), 'status': status, 'done': done, 'recurring': False,
            'completions': 0, 'due': due if re.fullmatch(r'\d{4}-\d{2}-\d{2}', due) else None,
            'source_url': url or (view if view.startswith('https://tasks.google.com/') else 'https://tasks.google.com/'),
            **({'mail_thread': thread} if thread else {}), **({'machine': True} if copy else {'side': side} if side else {})}
    return {'account_id': source.account['id'], 'source_id': task_sync.SOURCE + key, 'kind': KIND,
            'occurred_at': (completed if done and completed else changed).isoformat(),
            'title': title, 'body': notes[:MAX_TEXT],
            'metadata': meta, 'deleted': False, 'reviewed': True}


def gone_event(aid, key, now):
    return {'account_id': aid, 'source_id': task_sync.SOURCE + key, 'kind': KIND, 'occurred_at': now.isoformat(),
            'title': '', 'body': '', 'metadata': {}, 'deleted': True, 'reviewed': True, 'gone': 'deleted'}


def machine_marker(item):
    """The key in a copy's notes ('tm:<key>' on a line of its own), or None."""
    found = task_sync.LEGACY_NOTE.search(str(item.get('notes') or ''))
    return found.group(1) if found else None


def read_page(source, lid, info, since, round_, known, links, refs, now, settled):
    """One page of a list's tasks: all of them on its first read, then those changed since its cursor (deletions too).
    A deletion is resolved only at the round's end, after a move into another list could claim the task."""
    params = {'tasklist': lid, 'maxResults': PAGE_SIZE, 'showCompleted': True, 'showHidden': True}
    if since:
        params.update(updatedMin=since, showDeleted=True)
    items, token = source.page('tasks.tasks.list', params, round_['next'])
    events = {}
    root = dashboard_link(source.config)
    by_card = {link['suggestion_id']: key for key, link in links.items() if link['origin'] == 'machine'} if root else {}
    card_line = re.compile(r'^Open in The Machine: ' + re.escape(root) + r'#card=([a-zA-Z0-9_-]{1,64})\r?$', re.M) if root else None
    for item in items:
        remote, when = item['id'], timestamp(item.get('updated'))
        if when and (not round_.get('top') or when > timestamp(round_['top'])):
            round_['top'] = when.isoformat()
        if item.get('deleted'):
            if (lid, remote) in refs:
                round_['gone'].append([lid, remote])
            continue
        ref = refs.get((lid, remote))
        marker = machine_marker(item) if not ref else None
        card = card_line.search(str(item.get('notes') or '')) if card_line and not ref and not marker else None
        if ref or remote in links:
            key = ref or remote
            copy = (links.get(key) or {}).get('origin') == 'machine' or bool(known.get(key, {}).get('machine'))
        elif marker and task_sync.NEW + marker in links:
            # Lost create answer: settle the outbox row to its key so it is never made a second time.
            key, copy = marker, True
            settled.append((key, key))
            links[key] = {**links.pop(task_sync.NEW + key), 'external_id': key}
        elif marker and marker in links:
            key, copy = marker, links[marker].get('origin') == 'machine'
        elif marker:
            continue  # an unknown or unlinked Machine marker: never adopted as an owner task
        elif card:
            key = by_card.get(card[1])
            if not key:
                continue  # a copy whose tie ended
            copy = True
            if key.startswith(task_sync.NEW):
                settled.append((key[len(task_sync.NEW):], remote))
                links[remote] = {**links.pop(key), 'external_id': remote}
                by_card[card[1]] = key = remote
        else:  # one the owner put in The Machine's own list is theirs (adopt_task)
            key, copy = remote, False
        before = known.get(key) or {}
        event = event_of(source, item, lid, key, before, now, copy=copy, side=info.get('machine'))
        if event:
            refs.pop((before.get('project_id'), before.get('remote_id')), None)
            refs[lid, remote], known[key] = key, event['metadata']
            events[key] = event
    return list(events.values()), token


def cursor_after(top):
    """updatedMin for a list's next read: just after the latest change seen (Google's times have milliseconds)."""
    when = timestamp(top) + dt.timedelta(milliseconds=1)
    return when.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.') + f'{when.microsecond // 1000:03d}Z'


def sync(store, config, account, helpers):
    return sync_round(store, Source(config, account, helpers))


def sync_round(store, source):
    aid = source.account['id']
    state, email = store.checkpoint(aid) or {}, source.signin['email']
    now = timestamp(source.helpers.now())
    if state.get('email', email) != email:
        # Another Google account under this connection's id (removed, then added again): the old one's ties end here,
        # so nothing it read or queued reaches this account, and its tasks missing from this one close nothing.
        state = {}
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for key in task_sync.linked(db, SERVICE, aid):
                task_sync.unlink(db, SERVICE, aid, key, at=now.isoformat())
    if not state:
        state.update(migrate_until=now.isoformat(), email=email)
    elif state.get('migrate_until') and state.get('caught_up') and not state.get('round'):
        # The first round was read and every open task since has its to-do: the import is done.
        count = task_sync.imported(store, SERVICE, aid)
        if count is not None:
            state.pop('migrate_until')
            state['google_tasks_import'] = {'at': now.isoformat(), 'count': count}
    known, links = task_sync.previous(store, SERVICE, aid)
    refs = {(meta.get('project_id'), meta.get('remote_id')): key for key, meta in known.items()}
    cursors = state.setdefault('cursors', {})
    round_ = state.get('round')
    if not round_:
        all_lists = state['lists'] = source.lists(state)
        round_ = state['round'] = {'lists': list(all_lists), 'next': None, 'top': None,
                                   'gone': [[lid, remote] for lid, remote in refs if lid not in all_lists]}
        for lid in cursors.keys() - all_lists.keys():
            del cursors[lid]
    writing = abilities.actions_on(source.account)
    count, mode = 0, 'incremental' if state.get('caught_up') else 'full'
    for _ in range(MAX_PAGES):
        settled = []
        if round_['lists']:
            lid = round_['lists'][0]
            try:
                events, token = read_page(source, lid, state['lists'].get(lid) or {}, cursors.get(lid), round_, known,
                                          links, refs, now, settled)
            except source.helpers.SourceError as error:
                if error.category != 'google_tasks_http' or error.status != 404:
                    raise
                # The list was deleted since the round began: its tasks are gone, unless a move took them elsewhere.
                events, token, round_['top'] = [], None, None
                round_['gone'] += [[lid, remote] for (where, remote) in refs if where == lid]
                state['lists'].pop(lid, None)
                cursors.pop(lid, None)
            round_['next'] = token or None
            if not token:
                if round_['top']:
                    cursors[lid] = cursor_after(round_['top'])
                round_['lists'].pop(0)
                round_['top'] = None
        else:
            # Deleted there (or its list is): only those still where they were deleted; a move kept its tie.
            gone, round_['gone'] = round_['gone'][:PAGE_SIZE], round_['gone'][PAGE_SIZE:]
            events = [gone_event(aid, key, now) for lid, remote in gone if (key := refs.pop((lid, remote), None))]
        more = bool(round_['lists'] or round_['gone'])
        count += len(events)
        if settled:
            with store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for key, remote in settled:
                    task_sync.made(db, SERVICE, aid, key, remote, at=now.isoformat())
        state.update(provider=SERVICE, writes=[], mode='incremental' if not more or state.get('caught_up') else 'full',
                     coverage_complete=not more)
        if not more:
            state.pop('round', None)
            state['caught_up'] = True
            if writing:  # only what is decided from then on goes out (turned on again: abilities.check keeps when)
                state.setdefault('writes_since', now.isoformat())
        store.commit_page(aid, state, events, empty_receipt=False)
        if not more:
            if writing:
                write(source, store, state, state['lists'])
                if dashboard_link(source.config) and state.get('notes_v2') is not True:
                    tidy(source, store, state, state['lists'])
                    store.commit_page(aid, state, [], record_sync=False, empty_receipt=False)
                if arrange(source, store, state, state['lists']):
                    store.commit_page(aid, state, [], record_sync=False, empty_receipt=False)  # the order written, kept
            return {'mode': mode, 'events': count, 'more': False}
    return {'mode': mode, 'events': count, 'more': True}


def check(config, account, helpers):
    Source(config, account, helpers).call('tasks.tasklists.list', {'maxResults': 1})


def writes_on(config, account, helpers, source=None):
    """No drafts for a run to write to Google Tasks: what goes there is write's, by itself."""
    return set()


# ------------------------------------------------------------------------------------------- The Machine's side

def refused(error):
    """Google refused this write itself (not auth, a rate limit or the broker): don't send it again."""
    return error.category == 'google_tasks_http' and isinstance(error.status, int) and 400 <= error.status < 500 \
        and error.status not in (403, 429)


def places(state, lists):
    """{list id: 'work' or 'personal'}: The Machine's own lists (their ids: task_sync.adopt) that are still there."""
    return {state[key]: side for side, key in LIST_KEYS.items() if state.get(key) in lists}


def destination(source, state, lists, side):
    """Where copies of one side go (task_sync.PLACES): The Machine's own list by its id (renaming it changes nothing),
    made when first needed and again only if it was deleted; None when Google refused it."""
    key = LIST_KEYS[side]
    if state.get(key) in lists:
        return state[key]
    try:
        created = source.call('tasks.tasklists.insert', body={'title': task_sync.PLACES[side]}, write=True)
    except source.helpers.SourceError as error:
        if refused(error):
            return None
        raise
    if not isinstance(created, dict) or not identifier(created.get('id')):
        raise source.helpers.SourceError('google_tasks_invalid_page')
    state[key] = created['id']
    lists[created['id']] = {'machine': side}
    return created['id']


def adding(config, link):
    """One copy for Google Tasks: its title, due date and a link back to the to-do. No message text."""
    key, sid = link['external_id'][len(task_sync.NEW):], link['suggestion_id']
    body = {'title': ' '.join(str(link['title'] or '').split())[:500] or 'To-do',
            'notes': task_sync.copy_note(dashboard_link(config, f'#card={sid}'), key)}
    due = str(link['due'] or link['due_at'] or '')[:10]
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', due):
        body['due'] = f'{due}T00:00:00.000Z'  # Google Tasks keeps the date only
    return body


def moved_body(link, ask, fresh=None, tidy=False):
    """What moves a copy for its to-do (task_sync.to_push), and its mark with what it wrote (task_sync.wrote): 'park'
    moves its due date to the day the to-do is back, puts the to-do's own due date and, while it waits on others, a
    "Waiting on others" line on top of its notes; 'back' puts its date back and takes away only the lines The Machine
    added, as it added them. fresh: the task read just now, its notes whole (never the clipped event); without it
    only the date moves. Its link back and key stay where they are. One an older version completed for this is opened
    again."""
    real, real_time = task_sync.local_due(link['due'], link['due_at'])
    day = task_sync.landing(link['away']['until'])[0] if ask == 'park' else real
    body, added = {'due': f'{day}T00:00:00.000Z' if day else None}, []
    if isinstance(fresh, dict):
        added = [task_sync.due_line(real, real_time)] if ask == 'park' and real and real != day else []
        added += [task_sync.WAITING_LINE] if ask == 'park' and link['away']['waiting'] else []
        text = str(fresh.get('notes') or '')
        if tidy:
            added = []
        notes = task_sync.noted(text, added, task_sync.written(link)[2])
        if notes != text:
            body['notes'] = notes
    if link['reopen']:
        body.update(STATUSES['reopen'])
    return body, day or '', added


def arrange(source, store, state, lists):
    """The Machine's lists in the dashboard's order (task_sync.layout): Needs you on top, then the ones waiting on
    others, then the snoozed ones, each dated for when it is back. Google Tasks has no sections, so it is the order
    alone, with Google's own move (previous: the task it goes after). Only tasks whose place differs from the order
    last written move (task_sync.moves_for), at most task_sync.ARRANGE_MAX a pass; one the owner dragged stays until
    the order here changes. Returns how many moved, or True when only the order it keeps changed."""
    config, mine = source.config, source.account['id']
    own = places(state, lists)
    with store.connect() as db:
        moving = {link['external_id'] for link, _ in task_sync.to_move(db, SERVICE, mine, config.get('accounts', []), own)}
        wanted = task_sync.layout(db, SERVICE, mine, own, config.get('digest_at', '08:30'))
    written = state.setdefault('order', {})
    before = json.dumps(written, sort_keys=True)
    for lid in list(written):
        if lid not in wanted:
            del written[lid]
    moved = 0
    for lid, groups in wanted.items():
        items = [i for i in task_sync.in_order(groups) if i['external_id'] not in moving and identifier(i['meta'].get('remote_id'))]
        remote = {i['external_id']: i['meta']['remote_id'] for i in items}
        keys = list(remote)
        sim = [k for k in written.get(lid, []) if k in remote]
        for key, before in task_sync.moves_for(sim, keys):
            if moved >= task_sync.ARRANGE_MAX:
                break
            params = {'tasklist': lid, 'task': remote[key], **({'previous': remote[before]} if before else {})}
            try:
                source.call('tasks.tasks.move', params, write=True)
            except source.helpers.SourceError as error:
                if not refused(error):
                    raise
                continue  # moved or deleted since the read: the next read says where it is
            moved += 1
            if key in sim:
                sim.remove(key)
            sim.insert(sim.index(before) + 1 if before in sim else 0 if not before else len(sim), key)
        written[lid] = sim
    return moved or json.dumps(written, sort_keys=True) != before


def write(source, store, state, lists):
    """One pass of what The Machine says in Google Tasks (task_sync.to_copy, to_move and to_push), through the client
    that just read it: copies of new to-dos, moves between its two lists, then closes and reopens. Returns how many
    writes went."""
    config, account = source.config, source.account
    when, mine, accounts = timestamp(source.helpers.now()), account['id'], config.get('accounts', [])
    at, since = when.isoformat(), max(state['writes_since'], str(account.get('writes_since') or ''))
    with store.connect() as db:
        # its reads run outside the write lock (they can take long on a busy disk, and a press would wait behind
        # them): each reserve or unlink below is one statement and commits on its own; this account's syncs run one at a time
        db.isolation_level = None
        for sid in task_sync.to_copy(db, mine, accounts):
            task_sync.reserve(db, SERVICE, mine, sid, at=at)
        news = task_sync.pending(db, SERVICE, mine, accounts)[:task_sync.COPY_MAX]
        moves = task_sync.to_move(db, SERVICE, mine, accounts, places(state, lists))
        moving = {link['external_id'] for link, _ in moves}
        pushes = []
        for link, ask, mark in task_sync.to_push(db, SERVICE, mine, at, since, config.get('digest_at', '08:30')):
            meta = json.loads(link['task_meta'] or '{}')
            if link['external_id'] in moving:
                continue  # what it asks goes next pass, in its new list
            if meta.get('project_id') in lists and identifier(meta.get('remote_id')):
                pushes.append((link, meta, ask, mark))
            else:
                task_sync.unlink(db, SERVICE, mine, link['external_id'], at=at)  # its list is gone: never written to
        titles = [(link, json.loads(link['task_meta'] or '{}'), title) for link, title in task_sync.to_retitle(db, SERVICE, mine, accounts)
                  if link['external_id'] not in moving]
        titles = [(link, meta, title) for link, meta, title in titles if meta.get('project_id') in lists and identifier(meta.get('remote_id'))]
    pushes = pushes[:PUSH_MAX]
    titles = titles[:max(0, PUSH_MAX - len(pushes))]
    sides = {link['side'] for link in news} | {side for _, side in moves}
    if not sides and not pushes and not titles:
        return 0
    written, created_events, before_lists = 0, [], [state.get(key) for key in LIST_KEYS.values()]
    try:
        targets = {side: destination(source, state, lists, side) for side in sorted(sides)}
        for link in news:
            target, key = targets[link['side']], link['external_id'][len(task_sync.NEW):]
            if not target:
                continue
            payload = adding(config, link)
            try:
                created = source.call('tasks.tasks.insert', {'tasklist': target}, body=payload, write=True)
            except source.helpers.SourceError as error:
                if error.status == 404:  # The Machine's list was deleted after the read: made again next pass
                    state.pop(LIST_KEYS[link['side']], None)
                    lists.pop(target, None)
                    targets[link['side']] = None
                    continue
                if refused(error):
                    with store.connect() as db:
                        task_sync.unlink(db, SERVICE, mine, link['external_id'], at=at)
                    continue
                raise
            if not isinstance(created, dict) or not identifier(created.get('id')):
                raise source.helpers.SourceError('google_tasks_invalid_page')
            remote = created['id'] if dashboard_link(config) else key
            with store.connect() as db:
                task_sync.made(db, SERVICE, mine, key, remote, at=at)
            created_events.append(event_of(source, {**payload, 'status': 'needsAction', **created}, target, remote, {}, when, copy=True))
            written += 1
        for link, side in moves:  # Google moves a task between lists itself: its tie and the owner's edits stay
            meta, target = json.loads(link['task_meta'] or '{}'), targets[side]
            if not target:
                continue
            try:
                moved = source.call('tasks.tasks.move', {'tasklist': meta['project_id'], 'task': meta['remote_id'],
                                                         'destinationTasklist': target}, write=True)
            except source.helpers.SourceError as error:
                if not refused(error):
                    raise
                continue  # moved or deleted since the read, or refused: the next read finds where it is
            if not isinstance(moved, dict) or not identifier(moved.get('id')):
                raise source.helpers.SourceError('google_tasks_invalid_page')
            created_events.append(event_of(source, moved, target, link['external_id'], meta, when, copy=True))
            written += 1
        fresh_reads = 0
        for link, meta, ask, mark in pushes:
            if ask in STATUSES:
                body = STATUSES[ask]
            else:
                fresh = None
                if task_sync.notes_wanted(link, ask, waiting_line=True):  # its notes as they are now, whole
                    if fresh_reads >= task_sync.FRESH_MAX:
                        continue  # the next pass
                    fresh_reads += 1
                    try:
                        fresh = source.call('tasks.tasks.get', {'tasklist': meta['project_id'], 'task': meta['remote_id']})
                    except source.helpers.SourceError as error:
                        if error.status != 404:
                            raise
                body, shown, added = moved_body(link, ask, fresh, tidy=bool(dashboard_link(config)))
                mark = task_sync.wrote(mark, shown, added)  # what it shows now: read back, not the owner's move
            try:
                source.call('tasks.tasks.patch', {'tasklist': meta['project_id'], 'task': meta['remote_id']},
                            body=body, write=True)
            except source.helpers.SourceError as error:
                if not refused(error):
                    raise
                if error.status == 404:
                    continue  # moved or deleted since the read: the next read finds where it went, or that it's gone
                written -= 1  # Google refused it: marked, never sent again
            with store.connect() as db:
                task_sync.mark(db, SERVICE, mine, link['external_id'], mark, at=at)
            written += 1
        for link, meta, title in titles:  # read back, the new title is the to-do's own: nothing is marked
            try:
                source.call('tasks.tasks.patch', {'tasklist': meta['project_id'], 'task': meta['remote_id']},
                            body={'title': title}, write=True)
            except source.helpers.SourceError as error:
                if not refused(error):
                    raise
                continue  # moved, deleted or refused since the read: the next read says what it is
            written += 1
    finally:
        if created_events or [state.get(key) for key in LIST_KEYS.values()] != before_lists:
            store.commit_page(mine, state, created_events, record_sync=False, empty_receipt=False)
    return written


def tidy(source, store, state, lists):
    def update(link, meta):
        lid, remote = meta.get('project_id'), meta.get('remote_id')
        if lid not in lists or not identifier(remote):
            return False
        params = {'tasklist': lid, 'task': remote}
        try:
            item = source.call('tasks.tasks.get', params)
            old = str(item.get('notes') or '')
            url = dashboard_link(source.config, '#card=' + link['suggestion_id'])
            clean = task_sync.tidy_note(old, task_sync.written(link)[2], link['external_id'], url)
            if clean == old:
                return False
            source.call('tasks.tasks.patch', params, body={'notes': clean}, write=True)
            return True
        except source.helpers.SourceError as error:
            if not refused(error):
                raise
            return False
    return task_sync.tidy_copies(store, SERVICE, source.account['id'], state, update)
