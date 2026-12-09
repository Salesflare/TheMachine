"""The Inbox (docs/help/inbox.md): every conversation the owner has, across email and chat, one row per thread, newest
first, each with what came of it: its to-do, Answered, Waiting on them, or no action and the check's reason.
The ledger behind To-dos: To-dos hold what became work, the Inbox shows the rest too. A mixin of assistant.App.

Plain code, no model call: it reads what is stored. A thread is check_now's (the Last check's rows: an email thread, a
chat, a channel), its outcome comes from the stored to-dos (suggestions.event_ids, through list_refs) and the review's
own reason for no to-do (analyses.whys, review_whys), kept with each review for as long as the review is.

Waiting on me and Waiting on them go by what the review judged, never by who wrote last (waits): a thread waits on them
when an open to-do on it waits on someone else (Waiting on others, machine.cards.waits_on_others) or someone there
promised the owner something still open; it waits on the owner when an open to-do on it is theirs to do (For you, or
Later) or they promised something there still open. A message no check has read yet waits on nobody.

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
import hashlib
import heapq
import json

import bounces
import check_now
import follow_ups
import graph
import mail_senders
import shared_graph_private
import timeutil
from machine import cards as machine_cards, kinds as kinds_registry, todo_states
from machine.sources.gmail import machine_notice
from machine import reply_target
from machine.app import handled_check
from machine.sources.slack import slack_name_table, slack_named
from machine.store import list_refs, message_view, review_whys
from machine.store.facts import suggestion_scope
from machine.store.review import intercom_admin_ids, owner_wrote
from machine.store.review_wait import NO_REPLY

PAGE = 30          # threads per page
CHUNK = 100        # messages per account per read while walking
THREAD_IDS = 200   # a thread's newest messages that its to-do is looked up by
SHOWS = ('all', 'me', 'them')  # every thread; Waiting on me; Waiting on them (waits)
EMAIL = 'email'
# The conversations: every mail and chat kind, but a teammate's shared messages (fleet.*)
KINDS = tuple(k for k in (*kinds_registry.of(family=kinds_registry.MAIL), *kinds_registry.of(family=kinds_registry.CHAT))
              if not k.startswith('fleet.'))
FLAG = 'inbox'  # behind a flag for now: config.json "inbox": true shows the tab and answers api/inbox


def on(config):
    return (config or {}).get(FLAG) is True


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
        rows = db.execute(f'SELECT id,account_id,kind,occurred_at,title,metadata,history,analyzed_version,version FROM events '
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


# A thread's key as SQL, one fixed expression per key of check_now.THREAD_FIELDS: written out, so the indexes on these
# expressions (events_thread and the like) serve the lookup, and no other text ever reaches the query
THREAD_SQL = {key: f"json_extract(metadata,'$.{key}')" for key in ('thread_id', 'conversation_id', 'chat_id', 'channel_id')}
# A thread's messages from a point on, oldest or newest first: one whole query per key and order, made once here.
# +account_id: the thread key's index finds the thread's few messages; by account_id alone SQLite walked the whole
# account's messages in time order for each row (about a quarter second per thread on tens of thousands)
THREAD_QUERIES = {(key, order): "SELECT id,kind,title,metadata FROM events WHERE +account_id=? AND deleted=0 AND " + sql + "=? "
                  "AND kind IN (SELECT value FROM json_each(?)) AND (occurred_at,id)>=(?,?) "
                  "ORDER BY occurred_at " + order + ",id " + order + " LIMIT ?"
                  for key, sql in THREAD_SQL.items() for order in ('ASC', 'DESC')}


def _thread_query(db, row, field, since=('', 0), order='DESC'):
    """Up to THREAD_IDS messages of row's thread (field: check_now.thread_field) at or after since, in this order."""
    group = check_now.source_group(row['kind'])
    same = [k for k in KINDS if check_now.source_group(k) == group]
    return db.execute(THREAD_QUERIES[field[0], order], (row['account_id'], field[1], json.dumps(same), *since, THREAD_IDS))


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


def _todos(db, ids):
    """The to-dos with one of these messages as evidence: [(id, title, status, its event ids, who it waits on (_side),
    the step it waits on (_waiting_on))], newest first."""
    keys = list_refs.keys(db, 'suggestions', 'event_ids', ids)
    if keys is None:  # a database without the side tables: the lists themselves
        found = db.execute('SELECT DISTINCT s.id FROM suggestions s, json_each(s.event_ids) j WHERE j.value IN (SELECT value FROM json_each(?))',
                           (json.dumps(ids),)).fetchall()
        keys = [r[0] for r in found]
    if not keys:
        return []
    out = []
    for r in db.execute(f'SELECT {TODO_COLUMNS} FROM suggestions WHERE id IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC',
                        (json.dumps(sorted(keys)),)):
        try:
            events = {int(i) for i in json.loads(r['event_ids'] or '[]') if str(i).isdigit()}
        except (TypeError, ValueError):
            events = set()
        out.append((r['id'], r['title'], r['status'], events, _side(r), _waiting_on(r)))
    return out


def _waiting_on(todo):
    """A waiting to-do's step and who it waits on, as its status line says it ("Sam to send the signed form"), or ''."""
    try:
        outcome = json.loads(todo['outcome'] or '{}')
    except (TypeError, ValueError):
        return ''
    return ' '.join(str(outcome.get('waiting_on') or '').split()) if isinstance(outcome, dict) else ''


TODO_COLUMNS = 'id,title,status,event_ids,outcome,handled_hint,resume_status'


def _side(todo):
    """Who an open to-do waits on, as To-dos places it: 'them' in Waiting on others (machine.cards.waits_on_others),
    'me' when it is the owner's to do (For you, Later), None when it looks done or is closed. Under Later it counts
    as what it comes back as."""
    row = dict(todo)
    if row['status'] not in todo_states.OPEN:
        return None
    if row['status'] == todo_states.SNOOZED:
        row['status'] = row.get('resume_status') or todo_states.PENDING
    return None if machine_cards.looks_done(row) else 'them' if machine_cards.waits_on_others(row) else 'me'


def _promised(db, ids):
    """What is owed in these messages, by side: {'them': (who, what) of an open promise someone made the owner, 'me':
    one of the owner's own}, the newest of each (the review's promises; one made into a to-do goes by that to-do)."""
    found = {}
    for r in db.execute("SELECT direction,who,what FROM promises WHERE status='open' AND event_id IN (SELECT value FROM json_each(?)) "
                        "ORDER BY created_at DESC", (json.dumps(ids),)):
        found.setdefault('them' if r['direction'] == 'theirs' else 'me', (r['who'], r['what']))
    return found


def _owed(todos, promised):
    """The line a filter's row shows in place of the newest message: what is owed, by side. A to-do leads (the newest
    open one on that side): waiting on them, the step and who it waits on ("Sam to send the signed form"), else its
    title; the owner's, its title. Else the promise: {'by': its maker's first name, 'what'}; the owner's, by ''.
    'mine' says the dashboard puts "You:" in front; 'ask', "answer" (_step); 'todo' names the to-do it came from (its row then skips the To-do line)."""
    out = {}
    for t in todos:
        if t[4] and t[4] not in out:
            out[t[4]] = {'what': t[1], 'mine': True, 'todo': t[0]} if t[4] == 'me' else {'what': t[5] or t[1], 'todo': t[0]}
    for side, (who, what) in promised.items():
        if side not in out:
            first = ' '.join(str(who or '').split()[:1])
            out[side] = {'what': what, 'mine': True} if side == 'me' else {'what': what, **({'by': first} if first else {})}
    return {side: _step(o) for side, o in out.items()}


def _step(owed):
    """A step, never a bare question: a title asking something ("Who picks up the kids?") is owed as its answer, so
    'ask' tells the dashboard to put "answer" in front, and the question mark goes. Behind "You:" or a name, a title's
    capital reads lowercase ("You: send the deck"); an acronym ("API") stays."""
    what = ' '.join(str(owed['what'] or '').split())
    ask = what.endswith('?')
    what = what.rstrip('?').rstrip() if ask else what
    if (owed.get('mine') or owed.get('by')) and what[:1].isupper() and what[1:2].islower():
        what = what[0].lower() + what[1:]
    return {**owed, 'what': what, **({'ask': True} if ask else {})}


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


def _days(row, current):
    """Whole days since the message."""
    try:
        return max(0, (current - dt.datetime.fromisoformat(row['occurred_at'])).days)
    except (TypeError, ValueError):
        return 0


def _unread(row):
    """No check has read the message: older history, or it waits for the next check."""
    return bool(row['history'] or row['analyzed_version'] < row['version'])


def outcome(db, row, meta, mine, ids, current):
    """What came of a thread, by its newest message (row): {'state': ...} with
    - todo: an open to-do on the thread (its id and title, to open it);
    - done / dismissed: the newest message's to-do was done, or set aside as not needed;
    - them: someone there promised the owner something, still open (days since the newest message);
    - answered: the owner wrote last;
    - unchecked: not read by a check (older history, or still waiting for one);
    - none: a check read it and made no to-do, with its reason when it gave one worth showing.
    waits: who the thread waits on, 'me' and/or 'them' (the module's rule), left out when nobody; owed: what is owed
    on each of those sides (_owed)."""
    todos = _todos(db, ids)
    owed = _owed(todos, _promised(db, ids))
    found = _state(db, row, mine, todos, set(owed), current)
    return {**found, 'waits': sorted(owed), 'owed': owed} if owed else found


def _state(db, row, mine, todos, waits, current):
    live = next((t for t in todos if t[2] in todo_states.OPEN), None)
    if live:
        return {'state': 'todo', 'todo': live[0], 'title': live[1]}
    if 'them' in waits:
        return {'state': 'them', 'days': _days(row, current)}
    if mine:
        return {'state': 'answered'}
    closed = next((t for t in todos if row['id'] in t[3]), None)
    if closed:
        return {'state': 'done' if closed[2] == todo_states.COMPLETED else 'dismissed', 'todo': closed[0], 'title': closed[1]}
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
    may = _may(show, db)
    intercom_ids = intercom_admin_ids(accounts)  # the owner's own Intercom admin: a conversation they wrote last in is theirs
    walks = [_walk(db, a['id'], kinds, before) for a in picked] if kinds else []
    items, seen = [], set()
    for row in heapq.merge(*walks, key=lambda r: (r['occurred_at'], r['id']), reverse=True):
        meta = _meta(row)
        key = check_now._thread_key(row['account_id'], row['kind'], meta, row['id'])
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
        mine = owner_wrote(row['kind'], meta, slack_ids, own, intercom_ids)
        # the thread's own short name: the wide Inbox keeps it marked as its newest message changes
        found = {**outcome(db, row, meta, mine, _thread_ids(db, row, meta), current),
                 'thread': hashlib.sha256(repr(key).encode()).hexdigest()[:12]}
        if show == 'all' or show in found.get('waits', ()):
            # a filter's row says what is owed on its side, in place of the newest message; All keeps the message
            owed = found.pop('owed', {})
            items.append((row, meta, mine, {**found, **({'owed': owed[show]} if show in owed else {})}))
            if len(items) > PAGE:  # one more than a page: there is a next page, and it starts after this page's last row
                break
    more = len(items) > PAGE
    items = items[:PAGE]
    return {'items': _rows(db, items, accounts, slack_ids, owner_names), 'next': f"{items[-1][0]['occurred_at']}|{items[-1][0]['id']}" if more else None,
            **({} if before else {'channels': channels(accounts)})}


def _may(show, db):
    """What a row alone tells about a filter, before any lookup: None for all; for Waiting on me or on them, its
    thread is one an open to-do or promise has a message of. Never narrower than the filter itself: outcome's waits
    still decides."""
    if show == 'all':
        return None
    ids, values = _open_threads(db)

    def may(row, meta):
        field = check_now.thread_field(row['kind'], meta)
        return str(field[1]) in values if field else row['id'] in ids
    return may


def _open_threads(db):
    """The open to-dos' and promises' messages: (their ids, every thread key value they have). A row whose thread
    value is none of these has no open to-do or promise on its thread (_thread_ids only finds messages with the row's
    own value)."""
    ids = {r[0] for r in db.execute("SELECT event_id FROM promises WHERE status='open'")}
    for (text,) in db.execute('SELECT event_ids FROM suggestions WHERE status IN (SELECT value FROM json_each(?))', (json.dumps(todo_states.OPEN),)):
        try:
            ids |= {int(i) for i in json.loads(text or '[]') if str(i).isdigit()}
        except (TypeError, ValueError):
            continue
    values = set()
    for r in db.execute('SELECT metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),)):
        meta = _meta(r)
        values |= {str(meta[k]) for k in THREAD_SQL if meta.get(k)}
    return ids, values


def unnamed(what, who):
    """A row's first words without its sender's name in front ("Dana Fox: Can I..." under Dana Fox): the row names them."""
    name = ' '.join(str(who or '').split())
    rest = what[len(name) + 1:].strip() if name and what[:len(name) + 1].casefold() == (name + ':').casefold() else ''
    return rest or what


UNKNOWN_SENDER = 'Unknown sender'  # what a WhatsApp group message without a sender's name stores as its sender (sources/whatsapp.py)
GROUP_CHATS = ('group', 'meeting', 'channel')  # a chat_kind with more than one other person (Telegram, Signal, Teams)
MEMBERS = 3  # a Slack group DM's members named in its title, then "+2"


def _conversation(db, row, meta, slack_ids, owner_names=()):
    """A group conversation's own title: "#channel", a Slack group DM's other members by first name ("Ana, Yuri, Ivo,
    +2", as Slack lists them), a group chat's name. '' for a one-to-one chat or mail (its other person titles it) and
    for a group nobody named. meta: as slack_named shows it."""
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


def _rows(db, items, accounts, slack_ids=(), owner_names=()):
    """The page's rows as the dashboard draws them: the newest message's kind, account and time, who, the subject or
    first words in plain text, the one person's photo (pic, not a group's), what came of it, and whether Reply fits (machine/reply_target.py, as the message viewer's).
    A group or channel is titled by its own name (_conversation), its newest message's words led by who wrote them; an
    Intercom conversation shows its newest turn, a teammate's led by their name. owner_names: the names the owner goes
    by, so a Slack group DM's slug never lists them."""
    if not items:
        return []
    bodies = {r['id']: r['body'] for r in db.execute('SELECT id,body FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                     (json.dumps([i[0]['id'] for i in items]),))}
    named = slack_named(db, [{**dict(row), 'body': bodies.get(row['id'], ''), 'metadata': meta} for row, meta, _, _ in items])
    names = message_view.address_names(db, message_view.bare_addresses(*(m.get('from') for _, m, _, _ in items),
                                                                        *(m.get('to') for _, m, _, _ in items)))
    photos = message_view.event_photos(db, [row['id'] for row, _, _, _ in items])
    out = []
    for (row, meta, mine, found), shown in zip(items, named):
        meta = shown['metadata'] if isinstance(shown.get('metadata'), dict) else meta
        group = check_now.source_group(row['kind'])
        by = ''  # who said the preview's words, when the row's title is not them: a group's member, an Intercom teammate
        if group == EMAIL:
            what = check_now._snippet(row['title'], 160) or check_now._snippet(shown.get('body'))
        elif row['kind'] in message_view.INTERCOM_KINDS:  # one row holds the whole conversation: its newest turn, not its first
            turns = message_view.intercom_turns(meta, shown.get('body'), row['occurred_at'])
            last = turns[-1] if turns else {'body': '', 'role': 'customer', 'from': ''}
            what = check_now._snippet(last['body'])
            if last['role'] != 'customer':
                by = '' if mine else last['from']  # the owner's own (owner_wrote, by their admin id): "You:"
        else:
            what = check_now._who_and_what({**shown, 'title': shown.get('title') or ''}, meta)[1]
        who = message_view.name_only(_who(row, meta, mine, names), names)
        place = _conversation(db, row, meta, slack_ids, owner_names)
        if place:  # a group or channel is titled by its own name; who wrote the newest message leads its words
            what, by, who = unnamed(what, who), ('' if mine else who), place
        what = unnamed(what, who)
        if by and by != UNKNOWN_SENDER:
            what = f'{by.split()[0]}: {unnamed(what, by)}'
        out.append({'id': row['id'], 'kind': row['kind'], 'account': row['account_id'], 'at': row['occurred_at'],
                    'who': who or '', 'what': what[:160], 'mine': bool(mine), 'channel': channel_of(row['kind']),
                    **({'pic': photos[row['id']]} if row['id'] in photos and not place else {}),
                    'reply': ('follow_up' if mine else 'reply') if reply_target.target(row['kind'], row['account_id'], meta, row['title'], mine, accounts) else '',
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
        """GET api/inbox: a page of the owner's Inbox (page above), None while its flag is off."""
        if not on(self.config):
            return None
        from machine.sources import browser_history
        readable = set(browser_history.readable(self.config['accounts']))
        accounts = [a for a in self.config['accounts'] if a['id'] in readable]
        with self.store.connect() as db:
            return page(db, accounts, self.owner_emails(), getattr(self.store, 'owner_user_ids', ()) or (), args.get('cursor', ''),
                        args.get('show') or 'all', args.get('channel', ''), args.get('area', ''), owner_names=[self.config.get('owner_name')])
