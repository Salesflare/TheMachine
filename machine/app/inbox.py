"""The Inbox (docs/help/inbox.md): every conversation the owner has, across email and chat, one row per thread, newest
first, each with its current to-do or promise, or the outcome of the newest Salesflare email's to-do.
The ledger behind To-dos: To-dos hold what became work, the Inbox shows the rest too. A mixin of assistant.App.

Plain code, no model call: it reads what is stored. A thread is check_now's (the Last check's rows: an email thread, a
chat, a channel), its outcome comes from the stored to-dos (suggestions.event_ids, through list_refs) and the review's
own reason for no to-do (analyses.whys, review_whys), kept with each review for as long as the review is.

Waiting on me and Waiting on them go by what the review judged, never by who wrote last (waits): a thread waits on them
when an open to-do on it waits on someone else (Waiting on others, machine.cards.waits_on_others) or someone there
promised the owner something still open; it waits on the owner when an open to-do on it is theirs to do (For you)
or they promised something there still open. A to-do under Later waits on nobody until it comes back, and never moves its
conversation: that sits where its own messages put it, as if the to-do weren't open, with "To-do snoozed until" on
its row (_owed). Only the Inbox's own Snooze puts a conversation under Snoozed (inbox_state), and someone else
writing in it after that brings it back. A message no check has read yet waits on nobody. The two only
filter: a row there is All's row, its newest message and the To-do line under it when a to-do came of it. They read
only the threads an open to-do or promise is on (_candidates), never every message.

Paged by the newest message's time: each account's messages are walked newest first by its (account_id, occurred_at)
index, a few at a time, and merged, until a page has PAGE matching threads and one more shows there is a next page
(or the messages run out: a page that finds none ends the list, never an empty page with more to load). A filter
rules out what a row alone tells first (_may: its thread is one an open to-do or promise has a message of), so only
likely rows cost a lookup. The cursor is the page's last row; a
later page leaves out a thread with a message at or after it, which an earlier page showed (or left out by a filter,
which goes by its newest message too). Nothing is kept in memory between pages: a page reads each of the owner's
conversation messages at most once, and its thread lookups go by the thread key's own index.

The owner's only: the dashboard's own GET (owner sign-in), never in the team's Graph, a Fleet, a push or an email. A
teammate's shared messages (fleet.*) are not the owner's conversations and stay on Graph pages. Mail no person wrote
(newsletters, notifications, a bot, the Machine's own notices) is left out, and so is mail only to a program (a
no-reply address, a mail system, an unsubscribe the owner's mail app sent): those are not conversations."""
from __future__ import annotations

import datetime as dt
import heapq
import itertools
import json
import uuid

from machine.search import newest
from machine.sources import chat_groups, slack_emoji
from machine.todos import check_now
from machine.graph import core as graph
import i18n
from machine import mail_senders
from machine import own_addresses
from machine.todos import still_needed
import timeutil
from machine import cards as machine_cards, kinds as kinds_registry, todo_states
from machine import reply_target
from machine.app import handled_check
from machine.owner_error import OwnerError
from machine.sources.slack import slack_name_table, slack_named
from machine.store import conversation, inbox_areas, inbox_state, list_refs, message_delivery, message_view, review_whys
from machine.store.facts import suggestion_scope
from machine.store.promises import who_named
from machine.store.inbox_threads import (COLUMNS, EMAIL, KINDS, THREAD_IDS, THREAD_SQL,
    _key, _latest, _meta, _thread_id_query, _thread_query, last_word, latest_of, linked, thread_id)
from machine.store.review import intercom_admin_ids, intercom_admin_names, owner_wrote

PAGE = 30          # threads per page
CHUNK = 100        # messages per account per read while walking
SHOWS = ('inbox', 'me', 'them', 'snoozed', 'done', 'all')
FLAG = 'inbox'  # on by default; config.json "inbox": false hides the tab and disables api/inbox


def on(config):
    """The Inbox is on unless config.json explicitly turns it off."""
    return (config or {}).get(FLAG) is not False


def channel_of(kind):
    """'email' for every mail kind, else the chat's app as its send kind names it (slack, whatsapp, linkedin, ...)."""
    row = kinds_registry.KINDS.get(kind) or {}
    return EMAIL if row.get('family') == kinds_registry.MAIL else row.get('send')


def channel_name(channel):
    return 'Email' if channel == EMAIL else kinds_registry.SENDS.get(channel, {}).get('name') or channel


def cursor_of(text):
    """(occurred_at, id) of a page's cursor, None for the first page ('', '0')."""
    if not text or text == '0':
        return None
    at, _, event_id = str(text).rpartition('|')
    if not at or not event_id.isdigit():
        raise ValueError('not an inbox cursor')
    return at, int(event_id)


def _walk(db, account_id, kinds, before):
    """One account's conversation messages, newest first, from before (occurred_at, id) on, CHUNK at a time."""
    marks = ','.join('?' * len(kinds))
    while True:
        where, args = ('', []) if before is None else (' AND (occurred_at,id)<(?,?)', list(before))
        rows = db.execute(f'SELECT {COLUMNS} FROM events '
                          f'WHERE account_id=? AND deleted=0 AND kind IN ({marks}){where} ORDER BY occurred_at DESC,id DESC LIMIT ?',
                          (account_id, *kinds, *args, CHUNK)).fetchall()
        yield from rows
        if len(rows) < CHUNK:
            return
        before = (rows[-1]['occurred_at'], rows[-1]['id'])


# Every Slack direct message's channel (D...), from one to the next in its index: as many steps as there are channels
SLACK_DMS = ("WITH RECURSIVE c(id) AS (SELECT min(json_extract(metadata,'$.channel_id')) FROM events "
             "WHERE json_extract(metadata,'$.channel_id') IS NOT NULL AND json_extract(metadata,'$.channel_id')>='D' "
             "UNION ALL SELECT (SELECT min(json_extract(metadata,'$.channel_id')) FROM events "
             "WHERE json_extract(metadata,'$.channel_id') IS NOT NULL AND json_extract(metadata,'$.channel_id')>c.id) FROM c WHERE c.id<'E') "
             "SELECT id FROM c WHERE id<'E'")
SLACK_DM = (f"SELECT {COLUMNS} FROM events WHERE {THREAD_SQL['channel_id']}=? AND +account_id=? AND +kind='slack.message' AND deleted=0 "
            'ORDER BY occurred_at DESC,id DESC')
# An account's mail that can be with one person only, newest first, from the index of From and To: they are in one of the
# two, or those have nobody but the owner (they can be in Cc or Bcc, which a sealed database's SQL can't see)
MAIL_WITH = ("SELECT id FROM events INDEXED BY events_from_to WHERE account_id=:account AND deleted=0 AND kind IN (SELECT value FROM json_each(:kinds)) "
             "AND (lower(json_extract(metadata,'$.from')) IS NOT NULL OR lower(json_extract(metadata,'$.to')) IS NOT NULL) "
             "AND (instr(lower(json_extract(metadata,'$.from')),:key) OR instr(lower(json_extract(metadata,'$.to')),:key) "
             "OR ((instr(coalesce(lower(json_extract(metadata,'$.from')),''),'@')=0 "
             "OR EXISTS(SELECT 1 FROM json_each(:own) WHERE instr(lower(json_extract(metadata,'$.from')),value))) "
             "AND (instr(coalesce(lower(json_extract(metadata,'$.to')),''),'@')=0 "
             "OR EXISTS(SELECT 1 FROM json_each(:own) WHERE instr(lower(json_extract(metadata,'$.to')),value))))) "
             "ORDER BY occurred_at DESC,id DESC")
BY_ID = f'SELECT {COLUMNS} FROM events WHERE id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id DESC'


def _mail_with(db, account, kinds, key, own):
    """The account's mail that can be with just this person: the newest CHUNK, then only what MAIL_WITH finds."""
    walk = _walk(db, account, kinds, None)
    if not newest.by_name(db) or not all(a.isascii() for a in (key, *own)):  # not made yet; SQLite's small letters are ASCII only
        yield from walk
        return
    first = list(itertools.islice(walk, CHUNK))
    yield from first
    if len(first) < CHUNK:
        return
    seen = {r['id'] for r in first}
    ids = [r[0] for r in db.execute(MAIL_WITH, {'account': account, 'kinds': json.dumps(kinds), 'key': key, 'own': json.dumps(sorted(own))})
           if r[0] not in seen]
    for i in range(0, len(ids), CHUNK):
        yield from db.execute(BY_ID, (json.dumps(ids[i:i + CHUNK]),)).fetchall()


def _slack_dm(db, account, channel, user):
    """The newest Inbox message of this direct message channel when it is with this member. A channel has one other
    person: the first message that names someone else settles it."""
    for row in db.execute(SLACK_DM, (channel, account)):
        meta = _meta(row)
        other = graph.slack_dm_user(meta)
        if other and other != user:
            return None
        if other and last_word(row['kind'], meta, row['title']):
            return row
    return None


def direct_person(db, source, key, own):
    """Newest Inbox message with just this identity, in the same account. Match identities on opened rows:
    a sealed database's SQL can't see all the recipients or a Slack DM's partner."""
    kind, account = source['kind'], source['account_id']
    channel = channel_of(kind)
    if channel == EMAIL and key.lower() not in own and '@' in key:
        def matches(m):
            return {a for f in ('from', 'to', 'cc', 'bcc') for _, a in mail_senders.addresses(m.get(f))} - own == {key.lower()}
        rows = _mail_with(db, account, tuple(k for k in KINDS if channel_of(k) == EMAIL), key.lower(), own)
    elif kind == 'slack.message':
        found = [r for (channel,) in db.execute(SLACK_DMS).fetchall() if (r := _slack_dm(db, account, channel, key))]
        return {'event': max(found, key=lambda r: (r['occurred_at'], r['id']))['id']} if found else {}
    elif channel in ('whatsapp', 'telegram'):
        def matches(m):
            return not message_view.in_group(kind, m)
        rows = db.execute(f"SELECT {COLUMNS} FROM events WHERE {THREAD_SQL['chat_id']}=? AND +account_id=? "
                          "AND kind=? AND deleted=0 ORDER BY occurred_at DESC,id DESC", (key, account, kind))
    else:
        return {}
    for row in rows:
        meta = _meta(row)
        if matches(meta) and last_word(row['kind'], meta, row['title']):
            return {'event': row['id']}
    return {}


# A filter's messages: only those of a thread an open to-do or promise on that side has a message of (_owes), each found by
# its thread key's index (or by the open message's own id), newest first, never a pass over every conversation message.
# Without it Waiting on me / on them walked the owner's whole history to fill a page (or to show there is no next one)
CANDIDATES = ' UNION '.join(
    [f'SELECT {COLUMNS} FROM events WHERE {sql} IN (SELECT value FROM json_each(:values)) AND {{where}}' for sql in THREAD_SQL.values()]
    + [f'SELECT {COLUMNS} FROM events WHERE id IN (SELECT value FROM json_each(:ids)) AND {{where}}']).format(
    where='deleted=0 AND account_id IN (SELECT value FROM json_each(:accounts)) AND kind IN (SELECT value FROM json_each(:kinds))'
          ' AND (:at IS NULL OR (occurred_at,id)<(:at,:id))') + ' ORDER BY occurred_at DESC,id DESC'


def _candidates(db, account_ids, kinds, before, ids, raw):
    """The messages of the threads a filter can show (raw: those threads' key values; ids: the open to-dos' and
    promises' own messages), newest first from before (occurred_at, id) on: the walk's rows that _may lets through."""
    at, event_id = before or (None, 0)
    return db.execute(CANDIDATES, {'values': json.dumps(raw), 'ids': json.dumps(sorted(ids)), 'accounts': json.dumps(account_ids),
                                   'kinds': json.dumps(kinds), 'at': at, 'id': event_id})


def _shown_before(db, row, meta, cursor):
    """Whether this message's thread has a message a row could be at or after the cursor (the last one read): an
    earlier page had the thread. An automated one there never counts, as it never makes a row (page)."""
    field = check_now.thread_field(row['kind'], meta)
    if not field:
        return False
    later = _thread_query(db, row, field, cursor, 'ASC')
    return any(last_word(r['kind'], _meta(r), r['title']) for r in later)


def slack_thread(meta):
    """A Slack message's thread in its channel: the thread's first message's stamp, or its own when it starts none."""
    return str(meta.get('thread_ts') or meta.get('message_ts') or '')


def _thread_ids(db, row, meta, among=None):
    """The newest messages of row's conversation, the ones its to-do is looked up by. A Slack channel's row goes by
    its newest message's Slack thread only: a to-do on another thread in the same channel is not this one's.
    among: only the ids in it count (_counts, _tied). Told apart by id first, so no other Slack message is opened for its thread."""
    field = check_now.thread_field(row['kind'], meta)
    if not field:
        return [row['id']]
    if row['kind'] == 'slack.message' and among is not None:
        ids = [r['id'] for r in _thread_id_query(db, row, field) if r['id'] in among]
        found = [r for r in db.execute('SELECT id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))
                 if slack_thread(_meta(r)) == slack_thread(meta)] if ids else []
    elif row['kind'] == 'slack.message':
        found = [r for r in _thread_id_query(db, row, field, 'id,metadata') if slack_thread(_meta(r)) == slack_thread(meta)]
    else:
        found = _thread_id_query(db, row, field)
    return [r['id'] for r in found] or [row['id']]


def _todo_keys(db, ids):
    keys = list_refs.keys(db, 'suggestions', 'event_ids', ids)
    if keys is None:  # a database without the side tables: the lists themselves
        keys = [r[0] for r in db.execute('SELECT DISTINCT s.id FROM suggestions s, json_each(s.event_ids) j '
                                        'WHERE j.value IN (SELECT value FROM json_each(?))', (json.dumps(ids),))]
    return keys


def _todos(db, ids, current):
    """Open to-dos with one of these messages as evidence, newest first, with who they wait on."""
    keys = _todo_keys(db, ids)
    if not keys:
        return []
    return _open_todos(db, current, sorted(keys))


def _open_todos(db, current, keys=None):
    """The open to-dos (keys: only these), newest first, with who they wait on."""
    rows = [dict(r) for r in db.execute(
        'SELECT id,title,status,event_ids,outcome,handled_hint,resume_status,snoozed_until,created_at FROM suggestions '
        f'WHERE status IN {todo_states.sql(todo_states.OPEN)} ' + ('' if keys is None else 'AND id IN (SELECT value FROM json_each(?)) ')
        + 'ORDER BY created_at DESC', () if keys is None else (json.dumps(keys),))]
    sides = [(r, _side(r)) for r in rows]
    still_needed.annotate(db, [r for r, side in sides if side == 'me'], current.isoformat(), timeutil.local_tz())
    return [(r, side) for r, side in sides if side and not (r.get('still_needed') or {}).get('folded')]


def _side(todo):
    """Who an open to-do waits on, as To-dos places it: 'them' in Waiting on others (machine.cards.waits_on_others),
    'me' when it is the owner's to do (For you, Later), None when it looks done or is closed. Under Later it counts
    as what it comes back as."""
    if todo['status'] == todo_states.SNOOZED:
        todo = {**todo, 'status': todo['resume_status'] or todo_states.PENDING}
    return None if machine_cards.looks_done(todo) else 'them' if machine_cards.waits_on_others(todo) else 'me'


FOREVER = '9999-12-31T23:59:59+00:00'  # a Later with no wake time


def _asleep(todo, stamp):
    """A to-do under Later that has not come back yet."""
    return todo['status'] == todo_states.SNOOZED and not (todo.get('snoozed_until') and todo['snoozed_until'] <= stamp)


def _owed(db, ids, current):
    """What these messages' conversation owes: (open to-dos, promise sides, waits, asleep). waits: the sides an awake
    to-do or an open promise is on, the one rule To do, Waiting and their counts go by. A to-do under Later waits on
    nobody until it comes back, and leaves the conversation where it is. asleep: (wake time, title) of the
    first of such to-dos back (FOREVER for a Later with none), None when there are none."""
    stamp = current.isoformat()
    todos = _todos(db, ids, current)
    promises = _promised(db, ids)
    waits = {side for todo, side in todos if not _asleep(todo, stamp)} | promises
    asleep = [(todo['snoozed_until'] or FOREVER, todo['title'] or '') for todo, _ in todos if _asleep(todo, stamp)]
    return todos, promises, waits, (min(asleep) if asleep else None)


def _owes(db, current):
    """{message id: the sides an awake open to-do or an open promise with that message is on}: _owed's waits for every
    conversation at once, each being its messages' sides together."""
    stamp, owes = current.isoformat(), {}
    for todo, side in _open_todos(db, current):
        if not _asleep(todo, stamp):
            for i in _event_ids(todo['event_ids']):
                owes.setdefault(i, set()).add(side)
    for r in db.execute("SELECT event_id,direction FROM promises WHERE status='open'"):
        owes.setdefault(r[0], set()).add(_promise_side(r[1]))
    return owes


def _tied(db):
    """The messages an open to-do (also under Later) or an open promise is about: all of a conversation's that outcome
    looks for."""
    return {i for r in db.execute(f'SELECT event_ids FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN)}') for i in _event_ids(r[0])} | {
        r[0] for r in db.execute("SELECT event_id FROM promises WHERE status='open'")}


def _promise_side(direction):
    """'them' for a promise someone made the owner, 'me' for one of the owner's own."""
    return 'them' if direction == 'theirs' else 'me'


def _event_ids(text):
    try:
        return {int(i) for i in json.loads(text or '[]') if str(i).isdigit()}
    except (TypeError, ValueError):
        return set()


def _promised(db, ids):
    """Who is owed something in these messages, by the review's open promises (_promise_side)."""
    return {_promise_side(r[0]) for r in db.execute(
        "SELECT DISTINCT direction FROM promises WHERE status='open' AND event_id IN (SELECT value FROM json_each(?))", (json.dumps(ids),))}


def _why(db, event_id):
    """The newest finished review's reason this message got no to-do (or needs no answer), as a row shows it, or None."""
    keys = list_refs.keys(db, 'analyses', 'items', [event_id])
    if not keys:
        return None
    for r in db.execute("SELECT whys FROM analyses WHERE status='complete' AND id IN (SELECT value FROM json_each(?)) ORDER BY finished_at DESC",
                        (json.dumps(sorted(keys)),)):
        said = review_whys.said(review_whys.read(r['whys']), event_id)
        if said:
            return check_now.reason_shown(' '.join(said.split()))
    return None


def _unread(row):
    """No check has read the message: older history, or it waits for the next check."""
    return bool(row['history'] or row['analyzed_version'] < row['version'])


def _closed_salesflare_todo(db, event_id):
    """Keep the newest email's own closed to-do, except when it closed itself on completion evidence."""
    keys = _todo_keys(db, [event_id, str(event_id)])
    if not keys:
        return None
    return db.execute(
        'SELECT id,title,status FROM suggestions s WHERE id IN (SELECT value FROM json_each(?)) '
        f'AND status IN {todo_states.sql(todo_states.CLOSED)} '
        "AND NOT EXISTS (SELECT 1 FROM decisions WHERE id=s.closed_decision_id AND source='handled') "
        'ORDER BY created_at DESC LIMIT 1', (json.dumps(sorted(keys)),)).fetchone()


def outcome(db, row, mine, ids, current):
    """What came of a thread, by its newest message (row): {'state': ...} with
    - todo / waiting: a to-do in For you or Waiting on others (its id and title, to open it);
    - promise: an open promise;
    - answered: the owner wrote last;
    - done / dismissed: the newest Salesflare email's to-do was completed or marked not needed;
    - unchecked: not read by a check (older history, or still waiting for one);
    - none: a check read it and made no to-do, with its reason when it gave one worth showing.
    waits: who the thread waits on, 'me' and/or 'them' (the module's rule: an awake open to-do on that side, or an open
    promise), left out when nobody. Only Waiting on me / on them go by it: their rows are All's rows, the same words.
    todo_snoozed_until: a to-do on it is under Later and the row shows no other to-do: the earliest wake time ('' for
    a Later with none), for the row's "To-do snoozed until" line. The row stays where its messages put it."""
    todos, promises, waits, asleep = _owed(db, ids, current)
    found = _state(db, row, mine, ids, todos, promises)
    if asleep and found['state'] not in ('todo', 'waiting'):
        found['todo_snoozed_until'] = '' if asleep[0] == FOREVER else asleep[0]
        found['todo_snoozed_title'] = asleep[1]  # which one: the row may show a promise of its own above it
    return {**found, 'waits': sorted(waits)} if waits else found


def _promise(db, ids):
    """The open promise a row shows: the owner's own first (what waits on them), then the soonest due, then the newest.
    Who made it ('me', or 'them' with the promiser's name), what and by when, and its id to open its page."""
    p = db.execute("SELECT id,direction,who,what,due FROM promises WHERE status='open' AND event_id IN (SELECT value FROM json_each(?)) "
                   "ORDER BY direction='mine' DESC, due IS NULL, due, id DESC LIMIT 1", (json.dumps(ids),)).fetchone()
    if not p:
        return {}
    mine = p['direction'] == 'mine'
    return {'promise': p['id'], 'by': 'me' if mine else 'them', **({} if mine else {'promiser': who_named(db, p['who'])}),
            'title': p['what'], **({'due': p['due']} if p['due'] else {})}


def _state(db, row, mine, ids, todos, promises):
    for todo, side in todos:
        if todo['status'] != todo_states.SNOOZED:
            return {'state': 'waiting' if side == 'them' else 'todo', 'todo': todo['id'], 'title': todo['title']}
    if promises:
        return {'state': 'promise', **_promise(db, ids)}
    if mine:
        return {'state': 'answered'}
    if row['kind'] == 'salesflare.email' and (closed := _closed_salesflare_todo(db, row['id'])):
        return {'state': 'done' if closed['status'] == todo_states.COMPLETED else 'dismissed',
                'todo': closed['id'], 'title': closed['title']}
    if _unread(row):
        return {'state': 'unchecked'}
    why = _why(db, row['id'])
    return {'state': 'none', **({'why': why} if why else {})}


def _who(row, meta, mine, names):
    """Who the conversation is with, by name: the sender of a message to the owner, the people the owner's own went to
    (message_view's rules: never an id, a relay or a bare address when a name is known)."""
    if row['kind'] in message_view.INTERCOM_KINDS:  # whoever wrote last, a support conversation is with its customer
        return message_view.intercom_customer(meta)
    if mine and row['kind'] == 'slack.message':  # a DM's other person as slack_named names the DM, else its channel
        place = ' '.join(str(meta.get('channel_name') or '').split())
        return '' if graph.slack_dm_user(meta) else place[3:] if place.startswith('DM ') else '#' + place if place else ''
    if mine:
        return message_view.went_to(row['kind'], meta, names)
    if check_now.source_group(row['kind']) == EMAIL:
        return message_view.sender_name(row['kind'], meta)
    return check_now._who_and_what({**dict(row), 'body': ''}, meta)[0]


def _address_names(db, metadata):
    return message_view.address_names(db, message_view.bare_addresses(
        *(m.get(k) for m in metadata for k in ('from', 'to', 'from_email', 'contact_email'))))


def who_with(db, row, meta, mine, names=None):
    """Who a conversation with one person is with, as its Inbox row and its reply window's head both name them (one
    answer, so the two never disagree): _who, an address by the name the Graph knows for it. '' when nothing names them
    (the row says Unknown sender). names: address_names for the page's rows, read here when not given."""
    if names is None:
        names = _address_names(db, [meta])
    return message_view.name_only(_who(row, meta, mine, names), names) or ''


def _item(db, row, meta, key, current, own, slack_ids, intercom_ids, primary, saved=None, back=False, tied=None):
    """back: the row sits where its snooze ran out (inbox_state.returned), so its time is that one, and until opened
    it reads as new (unread) with when it was snoozed (snoozed_at), as Gmail's. A conversation snoozed in the Inbox
    that someone wrote in since (inbox_state.came_back) sits by that message and reads as new (unread) until opened.
    tied: _tied, for a page of rows."""
    mine = owner_wrote(row['kind'], meta, slack_ids, own, intercom_ids, primary=primary)
    state = inbox_state.status(saved, current.isoformat())
    found = outcome(db, row, mine, _thread_ids(db, row, meta, tied), current)
    until = saved['until'] if state == 'snoozed' else None
    back = back and state == 'open'
    if state != 'open':
        found.pop('todo_snoozed_title', None)
        found.pop('todo_snoozed_until', None)  # the conversation's own Snoozed or Done line says it
    unread = back and not saved['seen_at'] or saved is None and not mine and inbox_state.came_back(db, thread_id(key))
    found = {**found, 'thread': thread_id(key), 'conversation_state': state,
             **({'snoozed_until': until} if until else {}), **({'unread': True} if unread else {}),
             **({'at': saved['until'], **({} if saved['seen_at'] else {'snoozed_at': saved['at']})} if back else {})}
    return row, meta, mine, found


def anchor_for(db, event, accounts):
    row = db.execute(f'SELECT {COLUMNS} FROM events WHERE id=? AND deleted=0', (event,)).fetchone()
    if row and row['kind'] in KINDS and any(a['id'] == row['account_id'] for a in accounts):
        return _latest(db, row)
    return None


def row_for_event(db, event, accounts, own, slack_ids=(), owner_names=(), judged=None):
    """The Inbox row for a stored message, even if its thread is past the first page."""
    if found := anchor_for(db, event, accounts):
        row, meta, key = found
        saved, current = inbox_state.get(db, thread_id(key)), timeutil.clock()
        item = _item(db, row, meta, key, current, own, slack_ids, intercom_admin_ids(accounts),
                     own_addresses.mail_primaries(accounts), saved, inbox_state.returned(saved, current.isoformat()))
        return _rows(db, [item], accounts, own, slack_ids, owner_names, judged and judged.fresh(db))[0]
    return None


def page(db, accounts, own, slack_ids=(), cursor='', show='inbox', channel='', area='', current=None, owner_names=(), judged=None):
    """One page of the Inbox: {'items': [...], 'next': cursor or None, 'channels': [[id, name]] the owner has}.
    accounts: the readable connected accounts; own: the owner's addresses; slack_ids: their Slack user ids;
    show: Inbox, To do (me), Waiting (them), Snoozed, Done, or All; channel: email or a chat app; area: work or personal;
    owner_names: the owner's own names (left out of a Slack group DM's title); judged: what was judged Work or Personal
    (inbox_areas.Seen), kept between loads. A page holds up to PAGE matching rows; `next` is
    there only when one more matches after them, so a page is never empty with more to load."""
    if show not in SHOWS:
        raise ValueError('Not an inbox filter')
    current = current or timeutil.clock()
    stamp = current.isoformat()
    before = cursor_of(cursor)
    picked_ids, kinds = inbox_filters(accounts, channel, area)
    judged = (judged or inbox_areas.Seen()).fresh(db)
    keeps = in_area(db, accounts, area, judged)
    primary = own_addresses.mail_primaries(accounts)
    intercom_ids = intercom_admin_ids(accounts)  # the owner's own Intercom admin: a conversation they wrote last in is theirs
    may = None
    counts = {}
    waits_filter = show in ('me', 'them')
    active_filter = show in ('snoozed', 'done')
    sort_at = lambda r: r['sort_at'] if 'sort_at' in r.keys() else r['occurred_at']
    if not before or waits_filter:
        owes = _owes(db, current)
    if active_filter:
        rows = inbox_state.latest(db, show, picked_ids, kinds, before, stamp)
    elif waits_filter:
        ids = {i for i, sides in owes.items() if show in sides}
        values, raw = _thread_values(db, ids)
        may = _may(ids, values)
        rows = _candidates(db, picked_ids, kinds, before, ids, raw) if kinds and picked_ids else ()
    else:
        rows = heapq.merge(*[_walk(db, a, kinds, before) for a in picked_ids if kinds],
                           key=lambda r: (r['occurred_at'], r['id']), reverse=True)
    if show not in ('all', 'snoozed', 'done'):
        woken = inbox_state.woke(db, before, stamp)
        rows = heapq.merge(rows, (r for r in woken if sort_at(r) > r['occurred_at']),
                           key=lambda r: (sort_at(r), r['id']), reverse=True)
    if not before:
        counts = _counts(db, picked_ids, kinds, current, owes, keeps)
    items, seen, tied = [], set(), _tied(db)
    for row in rows:
        if row['account_id'] not in picked_ids or row['kind'] not in kinds:
            continue
        meta = _meta(row)
        key = _key(row, meta)
        # a thread's row is its newest message a person wrote: an automated one after it (a notification on the
        # thread, a bounce) is passed over, not taken as the thread's
        if key in seen or not last_word(row['kind'], meta, row['title']):
            continue
        saved = inbox_state.get(db, thread_id(key))
        state = inbox_state.status(saved, stamp)
        if show != 'all' and not active_filter and state != 'open':
            continue
        back = 'sort_at' in row.keys()
        if show not in ('all', 'snoozed', 'done') and not back and inbox_state.returned(saved, stamp):
            continue  # it shows where it came back (woke)
        seen.add(key)
        # what the row alone rules out costs no lookup; an earlier page's thread is checked next, then what came of it
        if may and not may(row, meta):
            continue
        if not keeps(row, meta, key):
            continue
        if before and not active_filter and not back and _shown_before(db, row, meta, before):
            continue
        item = _item(db, row, meta, key, current, own, slack_ids, intercom_ids, primary, saved, back, tied)
        if not waits_filter or show in item[-1].get('waits', ()):
            items.append(item)
            if len(items) > PAGE:  # one more than a page: there is a next page, and it starts after this page's last row
                break
    more = len(items) > PAGE
    items = items[:PAGE]
    position = (lambda r: r['until']) if show == 'snoozed' else sort_at
    return {'items': _rows(db, items, accounts, own, slack_ids, owner_names, judged), 'next': f"{position(items[-1][0])}|{items[-1][0]['id']}" if more else None,
            **({} if before else {'channels': channels(accounts), 'counts': counts})}


def inbox_filters(accounts, channel, area):
    """(account ids, kinds) a page walks. Work or Personal is per conversation (in_area), so it leaves out no account. A
    connection that can't hold one of these kinds (a calendar, Gmail under LinkedIn) is: finding none there took a walk
    through all it has."""
    if area not in ('', 'work', 'personal'):
        raise ValueError('area is work or personal')
    kinds = [k for k in KINDS if not channel or channel_of(k) == channel]
    others = {row.get('service') for row in kinds_registry.KINDS.values()} - {kinds_registry.KINDS[k].get('service') for k in kinds} - {None}
    return [a['id'] for a in accounts if a.get('service') not in others], kinds


def conversation_area(db, row, meta, thread, accounts, seen=None):
    """Work or Personal for a conversation by what it is about (machine/store/inbox_areas.py); row: its newest message."""
    return inbox_areas.area(db, thread, row, accounts, lambda: _thread_ids(db, row, meta), seen)


def in_area(db, accounts, area, seen=None):
    """Whether a conversation (its newest message row, meta and thread key) is in the sidebar's Work or Personal."""
    return lambda row, meta, key: not area or conversation_area(db, row, meta, thread_id(key), accounts, seen) == area


def _counts(db, accounts, kinds, current, owes, keeps=lambda row, meta, key: True):
    """How many conversations each view holds. owes: _owes. Its reads don't grow with the conversations (latest_of),
    but for Slack's, whose to-dos go by the thread in the channel."""
    counts = dict.fromkeys(('me', 'them', 'snoozed'), 0)
    if not accounts or not kinds:
        return counts
    stamp = current.isoformat()
    counts['snoozed'] = sum(last_word(r['kind'], meta := _meta(r), r['title']) and keeps(r, meta, _key(r, meta))
                            for r in inbox_state.latest(db, 'snoozed', accounts, kinds, after=stamp))
    found = latest_of(db, (r for r in db.execute(
        f'SELECT {COLUMNS} FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(owes)),))
        if r['kind'] in kinds and r['account_id'] in accounts))
    saved = inbox_state.active(db, found)
    for thread, (row, meta, key, ids) in found.items():
        if inbox_state.status(saved.get(thread), stamp) == 'open' and keeps(row, meta, key):
            evidence = _thread_ids(db, row, meta, owes) if row['kind'] == 'slack.message' else ids
            for side in set().union(*(owes.get(i, ()) for i in evidence)):  # the rows' own rule (outcome's waits)
                counts[side] += 1
    return counts


def _may(ids, values):
    """What a row alone tells about Waiting on me or on them, before any lookup: its thread is one an open to-do or
    promise on that side has a message of. Never narrower than the filter itself: outcome's waits still decides."""
    def may(row, meta):
        field = check_now.thread_field(row['kind'], meta)
        return str(field[1]) in values if field else row['id'] in ids
    return may


def _thread_values(db, ids):
    """(every thread key value these messages have as text, the same values as stored, for the index lookup). A row whose
    thread value is none of these has none of them on its thread (_thread_ids only finds messages with the row's own value)."""
    raw = []
    for r in db.execute('SELECT metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),)):
        meta = _meta(r)
        raw += [meta[k] for k in THREAD_SQL if meta.get(k) and isinstance(meta[k], (str, int))]
    raw = list(dict.fromkeys(raw))
    return {str(v) for v in raw}, raw


def unnamed(what, who):
    """A row's first words without its sender's name in front ("Dana Fox: Can I..." under Dana Fox): the row names them."""
    name = ' '.join(str(who or '').split())
    rest = what[len(name) + 1:].strip() if name and what[:len(name) + 1].casefold() == (name + ':').casefold() else ''
    return rest or what


UNKNOWN_SENDER = 'Unknown sender'  # what a WhatsApp group message without a sender's name stores as its sender (sources/whatsapp.py)
GROUP_CHATS = message_view.GROUP_CHATS
MEMBERS = 3  # a Slack group DM's members named in its title, then "+2"


def conversation_title(db, row, meta, slack_ids, owner_names=()):
    """A group conversation's own title, its Inbox row's and its reply window's head (message_reply): "#channel", a
    Slack group DM's other members by first name ("Ana, Yuri, Ivo, +2", as Slack lists them), a group chat's name. ''
    for a one-to-one chat or mail (its other person titles it) and for a group nobody named. meta: as slack_named shows
    it."""
    if row['kind'] == 'slack.message':
        if check_now._slack_dm(row, meta):
            return ''
        place = ' '.join(str(meta.get('channel_name') or '').split())
        return _slack_group(db, row, meta, place, slack_ids, owner_names) if place.startswith('mpdm-') else '#' + place if place else ''
    if check_now.source_group(row['kind']) == EMAIL or row['kind'] in message_view.INTERCOM_KINDS:
        return ''
    group = meta.get('chat_kind') in GROUP_CHATS or str(meta.get('chat_id') or '').endswith('@g.us')
    return mail_senders.chat_shown(meta) if group else ''


def _slack_group(db, row, meta, place, slack_ids, owner_names=()):
    """A Slack group DM's other members by first name, never its "mpdm-ana--yuri-1" slug: the members who wrote in it
    by their Slack names, then the handles its slug lists that none of those (nor the owner) is. +kind: by the channel's own
    index, or SQLite reads every Slack message, a tenth of a second for each group on the page."""
    wrote = [r[0] for r in db.execute(
        "SELECT json_extract(metadata,'$.user_id') FROM events WHERE +account_id=? AND json_extract(metadata,'$.channel_id')=? "
        "AND +kind='slack.message' AND deleted=0 ORDER BY occurred_at DESC LIMIT ?", (row['account_id'], meta.get('channel_id'), THREAD_IDS))]
    ids = [i for i in dict.fromkeys(wrote) if i and i not in slack_ids]
    named = slack_name_table(db, [*ids, *slack_ids])
    firsts = [named[i].split()[0] for i in ids if named.get(i, '').split()]
    taken = {n.split()[0].casefold() for n in (*firsts, *(named.get(i, '') for i in slack_ids), *(str(n or '') for n in owner_names)) if n.split()}
    firsts += [h.capitalize() for h in handled_check.group_handles(place) if h and h not in taken]
    return ', '.join(firsts[:MEMBERS] + ([f'+{len(firsts) - MEMBERS}'] if len(firsts) > MEMBERS else []))


def _rows(db, items, accounts, own, slack_ids=(), owner_names=(), judged=None):
    """The page's rows as the dashboard draws them: the newest message's kind, account and time, who, the subject or
    first words in plain text, the person or WhatsApp group picture (pic), what came of it, and whether Reply fits
    (machine/reply_target.py, as the message viewer's), else why not.
    A group or channel is titled by its own name (conversation_title), its newest message's words led by who wrote them; an
    Intercom conversation shows its newest turn, a teammate's led by their name. owner_names: the names the owner goes
    by, so a Slack group DM's slug never lists them. area: Work or Personal, by what the conversation is about
    (conversation_area; judged: inbox_areas.Seen), for its Move to Work or Move to Personal."""
    if not items:
        return []
    bodies = {r['id']: r['body'] for r in db.execute('SELECT id,body FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                     (json.dumps([i[0]['id'] for i in items]),))}
    named = slack_named(db, [{**dict(row), 'body': bodies.get(row['id'], ''), 'metadata': meta} for row, meta, _, _ in items])
    delivery = message_delivery.for_messages(db, accounts, named)
    names = _address_names(db, (m for _, m, _, _ in items))
    crm_people = message_view.salesflare_people(db, (
        {**shown, 'mine': mine} for (_, _, mine, _), shown in zip(items, named)
    ), accounts, own)
    photos = message_view.event_photos(db, [row['id'] for row, _, _, _ in items if row['id'] not in crm_people])
    admin_names = intercom_admin_names(accounts, owner_names)
    out = []
    for (row, meta, mine, found), shown in zip(items, named):
        meta = shown['metadata'] if isinstance(shown.get('metadata'), dict) else meta
        group = check_now.source_group(row['kind'])
        by = ''  # who said the preview's words, when the row's title is not them: a group's member, an Intercom teammate
        said_mine = mine  # the preview's words are the owner's: "You:"
        if group == EMAIL:
            what = check_now._snippet(row['title'], 160) or check_now._snippet(shown.get('body'))
        elif row['kind'] in message_view.INTERCOM_KINDS:  # one row holds the whole conversation: its newest turn, not its first
            turns = message_view.intercom_turns(meta, shown.get('body'), row['occurred_at'])
            last = turns[-1] if turns else {'body': '', 'role': 'customer', 'from': ''}
            what = check_now._snippet(last['body'])
            if last['role'] != 'customer':
                # the owner's own: their reply (owner_wrote, by their admin id), or a note of theirs, by their admin's name
                said_mine = bool(mine) and not last.get('note') or ' '.join(str(last['from']).split()).casefold() in admin_names
                by = '' if said_mine else last['from']
        else:
            caption = message_view.chat_caption(row['kind'], shown.get('body') or '', meta)
            what = check_now._who_and_what({**shown, 'title': shown.get('title') or '', 'body': caption}, meta)[1]
            if row['kind'] == 'linkedin.message' and not caption.strip():
                files = meta.get('attachments') or []
                media = [i18n.t(message_view.LINKEDIN_MEDIA_NOTES[a['kind']]) for a in files if a['kind'] in message_view.LINKEDIN_MEDIA_NOTES]
                what = ' · '.join(media) if media else files[0]['name'] if files else ''
        person = crm_people.get(row['id'])
        who, place = row_names(db, row, meta, mine, names, person, slack_ids, owner_names)
        if place:  # a group or channel is titled by its own name; who wrote the newest message leads its words
            what, by, who = unnamed(what, who), ('' if mine else who), place
        what = unnamed(what, who)
        what = unnamed(what, by) if by and by != UNKNOWN_SENDER else what
        if row['kind'] == 'slack.message' and conversation.slack_reply_to(meta) and meta.get('subtype') != 'thread_broadcast':
            what = f"{i18n.t('In thread')} · {what}"  # the newest was said in a thread, not in the channel's flow
        if by and by != UNKNOWN_SENDER:
            what = f'{by.split()[0]}: {what}'
        # why: what keeps a reply here from it, the line under it opened read-only (in the owner's language)
        target, why = reply_target.answer(row['kind'], row['account_id'], meta, row['title'], mine, accounts)
        channel = reply_target.slack_channel(row['kind'], row['account_id'], meta, accounts)
        pic = (person.get('pic') if person
               else chat_groups.pic(db, row['account_id'], meta.get('chat_id'))
               if row['kind'] == 'whatsapp.message' and message_view.in_group(row['kind'], meta)
               else photos.get(row['id']) if not place else None)
        out.append({'id': row['id'], 'kind': row['kind'], 'account': row['account_id'], 'at': row['occurred_at'],
                    'who': who or '', 'what': what[:160], 'mine': bool(said_mine), 'channel': channel_of(row['kind']),
                    **({'pic': pic} if pic else {}),
                    **({'delivery': delivery[row['id']]} if row['id'] in delivery else {}),
                    **({'delivery_pic': pic} if pic and row['kind'] == 'linkedin.message' and delivery.get(row['id']) == 'read'
                       and not meta.get('group') else {}),
                    'reply': ('channel' if channel else 'follow_up' if mine else 'reply') if channel or target else '',
                    **({'why': i18n.t(reply_target.WHY[why])} if why and not channel else {}),
                    'area': conversation_area(db, row, meta, found['thread'], accounts, judged), **found})
    return out


def row_names(db, row, meta, mine, names, person, slack_ids, owner_names):
    return ((person and person['name']) or who_with(db, row, meta, mine, names),
            conversation_title(db, row, meta, slack_ids, owner_names))


def channels(accounts):
    """[[channel, name]] of the conversation channels the owner's accounts bring in, Email first."""
    services = {a.get('service') for a in accounts}
    have = {channel_of(k) for k in KINDS if kinds_registry.KINDS[k].get('service') in services} - {None}
    return [[c, channel_name(c)] for c in sorted(have, key=lambda c: (c != EMAIL, channel_name(c)))]


class InboxApp:
    ACTIONS = {'inbox_change': 'inbox_change'}

    def inbox_accounts(self):
        from machine.sources import browser_history
        readable = set(browser_history.readable(self.config['accounts']))
        return [a for a in self.config['accounts'] if a['id'] in readable]

    def _written_since(self, db, event, accounts):
        """Whether someone else wrote in this message's conversation after it: Done must not close over words the owner
        hasn't seen. Their own reply since is no reason to refuse: they just wrote it."""
        anchor = db.execute(f'SELECT {COLUMNS} FROM events WHERE id=?', (event,)).fetchone()
        field = check_now.thread_field(anchor['kind'], _meta(anchor))
        own, slack = self.owner_emails(), getattr(self.store, 'owner_user_ids', ()) or ()
        intercom, primary = intercom_admin_ids(accounts), own_addresses.mail_primaries(accounts)
        return any(r['id'] != event and last_word(r['kind'], meta := _meta(r), r['title'])
                   and not owner_wrote(r['kind'], meta, slack, own, intercom, primary=primary)
                   for r in (_thread_query(db, anchor, field, (anchor['occurred_at'], event)) if field else ()))

    def inbox_change(self, name, args, owner_dashboard=False):
        """Owner dashboard only. One transaction for a conversation and every linked To-do."""
        if not owner_dashboard or not on(self.config):
            raise OwnerError('Inbox actions are available only on the owner dashboard')
        choice = args.get('choice')
        accounts = self.inbox_accounts()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            event = int(args['event'])
            found = anchor_for(db, event, accounts)
            if not found:
                raise OwnerError(i18n.t('Conversation not found.'))
            row, _, key = found
            thread, stamp = thread_id(key), timeutil.now()
            saved = inbox_state.get(db, thread)
            status = inbox_state.status(saved, stamp)
            work = suggestion_scope([row['account_id']], accounts) == 'work'
            if choice == 'area':  # Move to Work or Personal: the owner's word on this conversation, kept (inbox_areas)
                inbox_areas.move(db, thread, row, args.get('area'), stamp)
                return {'area': args['area'], 'line': i18n.t('Moved to Work' if args['area'] == 'work' else 'Moved to Personal')}
            if choice in ('times', 'done', 'snooze') and event != row['id'] and self._written_since(db, event, accounts):
                raise OwnerError(i18n.t('This conversation has changed.'))
            if choice == 'times':
                todos = linked(db, row, todo_states.OPEN)
                due = machine_cards.snooze_due(todos[0]['due'], todos[0]['due_at'], work) if todos else None
                return {'choices': machine_cards.snooze_choices(work) + ([due] if due else []),
                        'until': saved['until'] if status == 'snoozed' else None}
            if choice in ('undo', 'reopen'):
                if not saved or (choice == 'undo' and (args.get('undo') != saved['id'] or
                        dt.datetime.fromisoformat(stamp) - dt.datetime.fromisoformat(saved['at']) > dt.timedelta(minutes=5))):
                    raise OwnerError(i18n.t('This conversation has changed.'))
                previous = db.execute('SELECT * FROM inbox_state WHERE id=?', (saved['previous_id'],)).fetchone()
                restoring = choice == 'undo' and inbox_state.status(previous, stamp) == 'snoozed'
                for entry in json.loads(saved['decisions']):
                    decision_id, old_until = (entry, None) if isinstance(entry, str) else entry
                    todo = db.execute('SELECT s.id,s.status,s.closed_decision_id,d.choice FROM suggestions s '
                                      'JOIN decisions d ON d.suggestion_id=s.id WHERE d.id=? AND d.rowid='
                                      '(SELECT max(rowid) FROM decisions WHERE suggestion_id=s.id)', (decision_id,)).fetchone()
                    if not todo:
                        continue
                    if todo['status'] == todo_states.COMPLETED and todo['closed_decision_id'] == decision_id:
                        action = 'undo' if choice == 'undo' else 'reopen'
                    elif todo['status'] == todo_states.SNOOZED and todo['choice'] == 'snooze':
                        action = 'snooze' if choice == 'undo' and old_until and old_until > stamp else 'accept'
                    else:
                        continue
                    self.store._decide(db, todo['id'], action, '', 'inbox-' + uuid.uuid4().hex, 'dashboard',
                                       snoozed_until=old_until)
                inbox_state.end(db, saved, stamp, 'undo' if choice == 'undo' or status == 'done' else 'reopen')
                if restoring:
                    inbox_state.put(db, thread, row, 'snoozed', previous['until'], stamp, 'undo', json.loads(previous['decisions']))
                elif choice == 'reopen' and status == 'snoozed':
                    for todo in linked(db, row, (todo_states.SNOOZED,)):
                        self.store.wake_snoozed_todo(db, todo['id'], stamp, incoming=True)
                return {'status': 'snoozed' if restoring else 'open'}
            if choice == 'seen':  # opened: a thread back from snooze no longer reads as new
                inbox_state.seen(db, saved or inbox_state.came_back(db, thread), stamp)
                return {'status': status}
            if choice not in ('done', 'snooze'):
                raise OwnerError('Not an inbox action')
            new_state = 'done' if choice == 'done' else 'snoozed'
            if status == 'done':
                raise OwnerError(i18n.t('This conversation has changed.'))
            until = (machine_cards.snooze_time(args.get('snooze_option'), machine_cards.owner_snooze_until(args.get('snoozed_until')),
                                             work=work) if choice == 'snooze' else None)
            decisions = []
            touched = []
            for todo in linked(db, row, todo_states.OPEN):
                decision_id = 'inbox-' + uuid.uuid4().hex
                todo_choice = 'complete' if choice == 'done' else 'snooze'
                result = self.store._decide(db, todo['id'], todo_choice, '', decision_id,
                                            'dashboard', snoozed_until=until, completed_from='inbox')
                touched.append((todo['id'], todo_choice, result))
                decisions.append([decision_id, todo['snoozed_until']])
            undo = inbox_state.put(db, thread, row, new_state, until, stamp, 'inbox', decisions, saved)
        for sid, todo_choice, result in touched:
            self.after_decision({'suggestion_id': sid, 'choice': todo_choice, 'source': 'dashboard'}, result)
        return {'status': new_state, 'until': until, 'undo': undo, 'linked': len(decisions)}

    def inbox_page(self, args):
        """GET api/inbox: a page of the owner's Inbox (page above), None if explicitly disabled."""
        if not on(self.config):
            return None
        accounts = self.inbox_accounts()
        with self.store.connect() as db:
            own, slack = self.owner_emails(), getattr(self.store, 'owner_user_ids', ()) or ()
            names = [self.config.get('owner_name')]
            judged = self.__dict__.setdefault('_inbox_areas', inbox_areas.Seen())  # kept between loads (inbox_areas)
            if event := args.get('event'):
                return {'row': self.inbox_emoji([row_for_event(db, int(event), accounts, own, slack, names, judged)])[0]}
            if 'q' in args:
                from machine.app.inbox_search import search  # noqa: PLC0415 - uses the Inbox's row builders
                if not hasattr(self, '_inbox_search_names'):
                    self._inbox_search_names = {}
                found = search(db, accounts, own, slack, names, args['q'], args.get('channel', ''), args.get('area', ''),
                               self._inbox_search_names, judged)
                return {**found, 'names': self.inbox_emoji(found['names'])}
            found = page(db, accounts, own, slack, args.get('cursor', ''), args.get('show') or 'inbox',
                         args.get('channel', ''), args.get('area', ''), owner_names=names, judged=judged)
        return {**found, 'items': self.inbox_emoji(found['items'])}

    def inbox_emoji(self, rows):
        """These rows, a Slack one with the pictures of its workspace's own emojis in its words (machine/sources/slack_emoji.py)."""
        accounts = {a['id']: a for a in self.config['accounts']}
        return [{**r, 'emoji': own} if r and r['kind'] == 'slack.message' and (own := slack_emoji.of_event(self.config, accounts.get(r['account']), r['what']))
                else r for r in rows]
