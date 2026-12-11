"""The Inbox (docs/help/inbox.md): every conversation the owner has, across email and chat, one row per thread, newest
first, each with its current to-do or promise, or the outcome of the newest Salesflare email's to-do.
The ledger behind To-dos: To-dos hold what became work, the Inbox shows the rest too. A mixin of assistant.App.

Plain code, no model call: it reads what is stored. A thread is check_now's (the Last check's rows: an email thread, a
chat, a channel), its outcome comes from the stored to-dos (suggestions.event_ids, through list_refs) and the review's
own reason for no to-do (analyses.whys, review_whys), kept with each review for as long as the review is.

Waiting on me and Waiting on them go by what the review judged, never by who wrote last (waits): a thread waits on them
when an open to-do on it waits on someone else (Waiting on others, machine.cards.waits_on_others) or someone there
promised the owner something still open; it waits on the owner when an open to-do on it is theirs to do (For you, or
Later) or they promised something there still open. A message no check has read yet waits on nobody. The two only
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

import hashlib
import heapq
import json

import bounces
import chat_groups
import check_now
import follow_ups
import graph
import i18n
import mail_senders
import own_addresses
import shared_graph_private
import still_needed
import timeutil
from machine import cards as machine_cards, kinds as kinds_registry, todo_states
from machine.sources.gmail import machine_notice
from machine import reply_target
from machine.app import handled_check
from machine.sources.slack import slack_name_table, slack_named
from machine.store import list_refs, message_delivery, message_view, review_whys
from machine.store.facts import suggestion_scope
from machine.store.review import intercom_admin_ids, intercom_admin_names, owner_wrote
from machine.store.review_wait import NO_REPLY

PAGE = 30          # threads per page
CHUNK = 100        # messages per account per read while walking
THREAD_IDS = 200   # a thread's newest messages that its to-do is looked up by
SHOWS = ('all', 'me', 'them')  # every thread; Waiting on me; Waiting on them (waits)
EMAIL = 'email'
# The conversations: every mail and chat kind, but a teammate's shared messages (fleet.*)
KINDS = tuple(k for k in (*kinds_registry.of(family=kinds_registry.MAIL), *kinds_registry.of(family=kinds_registry.CHAT))
              if not k.startswith('fleet.'))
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


COLUMNS = 'id,account_id,kind,occurred_at,title,metadata,history,analyzed_version,version'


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


def _meta(row):
    try:
        found = json.loads(row['metadata'] or '{}')
    except (TypeError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def _automated(kind, meta, title=''):
    """No person wrote it to the owner: the gates Graph sharing and follow-ups use, the Machine's own notices, spam
    and trash. A reaction is passed over too (follow_ups.automated): it never says who wrote last, nor is a row's text.
    Nor is mail only to a program (_to_programs)."""
    return (shared_graph_private.automated_message(meta) or follow_ups.automated(meta) or machine_notice(kind, meta)
            or bool({'SPAM', 'TRASH'} & set(meta.get('labels') or ())) or _to_programs(kind, meta, title))


def _to_programs(kind, meta, title):
    """Mail that went to programs only, nobody who could answer: every address in To and Cc is a no-reply or a mail
    system's (review_wait.NO_REPLY, bounces.system_sender: never a person), or it is an unsubscribe the owner's mail
    app sent from their mailbox (mail_senders.list_unsubscribes' rule). A shared address (billing@, marketing@) or a
    relay to a person (an Intercom reply address) is someone who reads it, so it stays."""
    if check_now.source_group(kind) != EMAIL:
        return False
    to = [a for field in ('to', 'cc') for _, a in mail_senders.addresses(meta.get(field))]
    return bool(to) and all(NO_REPLY.match(a) or bounces.system_sender(a) for a in to) or (
        mail_senders.unsubscribe_like(kind, meta) and mail_senders.unsubscribe_subject(title))


def last_word(kind, meta, title=''):
    """Whether this message can be its thread's last word: the one its row shows. The one place that decides it:
    the walk and an earlier page's check use it."""
    return not _automated(kind, meta, title)


def direct_person(db, source, key, own):
    """Newest Inbox message with just this identity, in the same account. Match identities on opened rows:
    a sealed database's SQL can't see all the recipients or a Slack DM's partner."""
    kind, account = source['kind'], source['account_id']
    channel = channel_of(kind)
    if channel == EMAIL and key.lower() not in own and '@' in key:
        def matches(m):
            return {a for f in ('from', 'to', 'cc', 'bcc') for _, a in mail_senders.addresses(m.get(f))} - own == {key.lower()}
        kinds = tuple(k for k in KINDS if channel_of(k) == EMAIL)
        rows = _walk(db, account, kinds, None)
    elif kind == 'slack.message':
        def matches(m):
            return not message_view.in_group(kind, m) and graph.slack_dm_user(m) == key
        rows = _walk(db, account, (kind,), None)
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


# A thread's key as SQL, one fixed expression per key of check_now.THREAD_FIELDS: written out, so the indexes on these
# expressions (events_thread and the like) serve the lookup, and no other text ever reaches the query
THREAD_SQL = {key: f"json_extract(metadata,'$.{key}')" for key in ('thread_id', 'conversation_id', 'chat_id', 'channel_id')}
# A thread's messages from a point on, oldest or newest first: one whole query per key and order, made once here.
# +account_id: the thread key's index finds the thread's few messages; by account_id alone SQLite walked the whole
# account's messages in time order for each row (about a quarter second per thread on tens of thousands)
THREAD_QUERIES = {(key, order): f"SELECT {COLUMNS} FROM events WHERE +account_id=? AND deleted=0 AND " + sql + "=? "
                  "AND kind IN (SELECT value FROM json_each(?)) AND (occurred_at,id)>=(?,?) "
                  "ORDER BY occurred_at " + order + ",id " + order + " LIMIT ?"
                  for key, sql in THREAD_SQL.items() for order in ('ASC', 'DESC')}
# A filter's messages: only those of a thread an open to-do or promise has a message of (_open_threads), each found by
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


def _thread_query(db, row, field, since=('', 0), order='DESC', limit=THREAD_IDS):
    """Up to limit messages of row's thread (field: check_now.thread_field) at or after since, in this order."""
    group = check_now.source_group(row['kind'])
    same = [k for k in KINDS if check_now.source_group(k) == group]
    return db.execute(THREAD_QUERIES[field[0], order], (row['account_id'], field[1], json.dumps(same), *since, limit))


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


def _thread_ids(db, row, meta):
    """The newest messages of row's conversation, the ones its to-do is looked up by. A Slack channel's row goes by
    its newest message's Slack thread only: a to-do on another thread in the same channel is not this one's."""
    field = check_now.thread_field(row['kind'], meta)
    if not field:
        return [row['id']]
    found = _thread_query(db, row, field).fetchall()
    if row['kind'] == 'slack.message':
        found = [r for r in found if slack_thread(_meta(r)) == slack_thread(meta)]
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
    rows = [dict(r) for r in db.execute(
        'SELECT id,title,status,event_ids,outcome,handled_hint,resume_status,created_at FROM suggestions '
        f'WHERE status IN {todo_states.sql(todo_states.OPEN)} AND id IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC',
        (json.dumps(sorted(keys)),))]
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


def _promised(db, ids):
    """Who is owed something in these messages: 'them' for an open promise someone made the owner, 'me' for one of
    the owner's own (the review's promises)."""
    return {'them' if r[0] == 'theirs' else 'me' for r in db.execute(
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
    waits: who the thread waits on, 'me' and/or 'them' (the module's rule: an open to-do on that side, or an open
    promise), left out when nobody. Only Waiting on me / on them go by it: their rows are All's rows, the same words."""
    todos = _todos(db, ids, current)
    promises = _promised(db, ids)
    waits = {side for _, side in todos} | promises
    found = _state(db, row, mine, todos, promises)
    return {**found, 'waits': sorted(waits)} if waits else found


def _state(db, row, mine, todos, promises):
    for todo, side in todos:
        if todo['status'] != todo_states.SNOOZED:
            return {'state': 'waiting' if side == 'them' else 'todo', 'todo': todo['id'], 'title': todo['title']}
    if promises:
        return {'state': 'promise'}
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


def _key(row, meta):
    return check_now._thread_key(row['account_id'], row['kind'], meta, row['id'])


def _item(db, row, meta, key, current, own, slack_ids, intercom_ids, primary):
    mine = owner_wrote(row['kind'], meta, slack_ids, own, intercom_ids, primary=primary)
    found = {**outcome(db, row, mine, _thread_ids(db, row, meta), current),
             'thread': hashlib.sha256(repr(key).encode()).hexdigest()[:12]}
    return row, meta, mine, found


def row_for_event(db, event, accounts, own, slack_ids=(), owner_names=()):
    """The Inbox row for a stored message, even if its thread is past the first page. Same account and last-word
    gates as the list. Seek by event id and then the thread's index, stopping at its newest eligible message."""
    anchor = db.execute(f'SELECT {COLUMNS} FROM events WHERE id=? AND deleted=0', (event,)).fetchone()
    if not anchor or anchor['kind'] not in KINDS or not any(a['id'] == anchor['account_id'] for a in accounts):
        return None
    meta = _meta(anchor)
    key = _key(anchor, meta)
    field = check_now.thread_field(anchor['kind'], meta)
    rows = _thread_query(db, anchor, field, limit=-1) if field else [anchor]
    for row in rows:
        meta = _meta(row)
        if _key(row, meta) == key and last_word(row['kind'], meta, row['title']):
            item = _item(db, row, meta, key, timeutil.clock(), own, slack_ids,
                         intercom_admin_ids(accounts), own_addresses.mail_primaries(accounts))
            return _rows(db, [item], accounts, own, slack_ids, owner_names)[0]
    return None


def page(db, accounts, own, slack_ids=(), cursor='', show='all', channel='', area='', current=None, owner_names=()):
    """One page of the Inbox: {'items': [...], 'next': cursor or None, 'channels': [[id, name]] the owner has}.
    accounts: the readable connected accounts; own: the owner's addresses; slack_ids: their Slack user ids;
    show: all, me (Waiting on me) or them (Waiting on them); channel: email or a chat app; area: work or personal;
    owner_names: the owner's own names (left out of a Slack group DM's title). A page holds up to PAGE matching rows; `next` is
    there only when one more matches after them, so a page is never empty with more to load."""
    if show not in SHOWS:
        raise ValueError('show is all, me or them')
    if area not in ('', 'work', 'personal'):
        raise ValueError('area is work or personal')
    current = current or timeutil.clock()
    before = cursor_of(cursor)
    picked = [a for a in accounts if not area or suggestion_scope([a['id']], accounts) == area]
    kinds = [k for k in KINDS if not channel or channel_of(k) == channel]
    primary = own_addresses.mail_primaries(accounts)
    intercom_ids = intercom_admin_ids(accounts)  # the owner's own Intercom admin: a conversation they wrote last in is theirs
    if show == 'all':
        may = None
        walks = [_walk(db, a['id'], kinds, before) for a in picked] if kinds else []
        rows = heapq.merge(*walks, key=lambda r: (r['occurred_at'], r['id']), reverse=True)
    else:  # a filter reads only the threads it can show (_candidates), _may still checks each
        ids, values, raw = _open_threads(db)
        may = _may(ids, values)
        rows = _candidates(db, [a['id'] for a in picked], kinds, before, ids, raw) if kinds and picked else ()
    items, seen = [], set()
    for row in rows:
        meta = _meta(row)
        key = _key(row, meta)
        # a thread's row is its newest message a person wrote: an automated one after it (a notification on the
        # thread, a bounce) is passed over, not taken as the thread's
        if key in seen or not last_word(row['kind'], meta, row['title']):
            continue
        seen.add(key)
        # what the row alone rules out costs no lookup; an earlier page's thread is checked next, then what came of it
        if may and not may(row, meta):
            continue
        if before and _shown_before(db, row, meta, before):
            continue
        item = _item(db, row, meta, key, current, own, slack_ids, intercom_ids, primary)
        if show == 'all' or show in item[-1].get('waits', ()):  # a filter only leaves rows out: each row reads as in All
            items.append(item)
            if len(items) > PAGE:  # one more than a page: there is a next page, and it starts after this page's last row
                break
    more = len(items) > PAGE
    items = items[:PAGE]
    return {'items': _rows(db, items, accounts, own, slack_ids, owner_names), 'next': f"{items[-1][0]['occurred_at']}|{items[-1][0]['id']}" if more else None,
            **({} if before else {'channels': channels(accounts)})}


def _may(ids, values):
    """What a row alone tells about Waiting on me or on them, before any lookup: its thread is one an open to-do or
    promise has a message of. Never narrower than the filter itself: outcome's waits still decides."""
    def may(row, meta):
        field = check_now.thread_field(row['kind'], meta)
        return str(field[1]) in values if field else row['id'] in ids
    return may


def _open_threads(db):
    """The open to-dos' and promises' messages: (their ids, every thread key value they have as text, the same values
    as stored, for the index lookup). A row whose thread value is none of these has no open to-do or promise on its
    thread (_thread_ids only finds messages with the row's own value)."""
    ids = {r[0] for r in db.execute("SELECT event_id FROM promises WHERE status='open'")}
    for (text,) in db.execute('SELECT event_ids FROM suggestions WHERE status IN (SELECT value FROM json_each(?))', (json.dumps(todo_states.OPEN),)):
        try:
            ids |= {int(i) for i in json.loads(text or '[]') if str(i).isdigit()}
        except (TypeError, ValueError):
            continue
    raw = []
    for r in db.execute('SELECT metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),)):
        meta = _meta(r)
        raw += [meta[k] for k in THREAD_SQL if meta.get(k) and isinstance(meta[k], (str, int))]
    raw = list(dict.fromkeys(raw))
    return ids, {str(v) for v in raw}, raw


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
    return mail_senders.chat_named(meta) if group else ''


def _slack_group(db, row, meta, place, slack_ids, owner_names=()):
    """A Slack group DM's other members by first name, never its "mpdm-ana--yuri-1" slug: the members who wrote in it
    by their Slack names, then the handles its slug lists that none of those (nor the owner) is."""
    wrote = [r[0] for r in db.execute(
        "SELECT json_extract(metadata,'$.user_id') FROM events WHERE +account_id=? AND json_extract(metadata,'$.channel_id')=? "
        "AND kind='slack.message' AND deleted=0 ORDER BY occurred_at DESC LIMIT ?", (row['account_id'], meta.get('channel_id'), THREAD_IDS))]
    ids = [i for i in dict.fromkeys(wrote) if i and i not in slack_ids]
    named = slack_name_table(db, [*ids, *slack_ids])
    firsts = [named[i].split()[0] for i in ids if named.get(i, '').split()]
    taken = {n.split()[0].casefold() for n in (*firsts, *(named.get(i, '') for i in slack_ids), *(str(n or '') for n in owner_names)) if n.split()}
    firsts += [h.capitalize() for h in handled_check.group_handles(place) if h and h not in taken]
    return ', '.join(firsts[:MEMBERS] + ([f'+{len(firsts) - MEMBERS}'] if len(firsts) > MEMBERS else []))


def _rows(db, items, accounts, own, slack_ids=(), owner_names=()):
    """The page's rows as the dashboard draws them: the newest message's kind, account and time, who, the subject or
    first words in plain text, the person or WhatsApp group picture (pic), what came of it, and whether Reply fits
    (machine/reply_target.py, as the message viewer's), else why not.
    A group or channel is titled by its own name (conversation_title), its newest message's words led by who wrote them; an
    Intercom conversation shows its newest turn, a teammate's led by their name. owner_names: the names the owner goes
    by, so a Slack group DM's slug never lists them."""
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
            what = check_now._who_and_what({**shown, 'title': shown.get('title') or ''}, meta)[1]
        person = crm_people.get(row['id'])
        who = (person and person['name']) or who_with(db, row, meta, mine, names)
        place = conversation_title(db, row, meta, slack_ids, owner_names)
        if place:  # a group or channel is titled by its own name; who wrote the newest message leads its words
            what, by, who = unnamed(what, who), ('' if mine else who), place
        what = unnamed(what, who)
        if by and by != UNKNOWN_SENDER:
            what = f'{by.split()[0]}: {unnamed(what, by)}'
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
                    **found})
    return out


def channels(accounts):
    """[[channel, name]] of the conversation channels the owner's accounts bring in, Email first."""
    services = {a.get('service') for a in accounts}
    have = {channel_of(k) for k in KINDS if kinds_registry.KINDS[k].get('service') in services} - {None}
    return [[c, channel_name(c)] for c in sorted(have, key=lambda c: (c != EMAIL, channel_name(c)))]


class InboxApp:
    ACTIONS = {}

    def inbox_page(self, args):
        """GET api/inbox: a page of the owner's Inbox (page above), None if explicitly disabled."""
        if not on(self.config):
            return None
        from machine.sources import browser_history
        readable = set(browser_history.readable(self.config['accounts']))
        accounts = [a for a in self.config['accounts'] if a['id'] in readable]
        with self.store.connect() as db:
            own, slack = self.owner_emails(), getattr(self.store, 'owner_user_ids', ()) or ()
            names = [self.config.get('owner_name')]
            if event := args.get('event'):
                return {'row': row_for_event(db, int(event), accounts, own, slack, names)}
            return page(db, accounts, own, slack, args.get('cursor', ''), args.get('show') or 'all',
                        args.get('channel', ''), args.get('area', ''), owner_names=names)
