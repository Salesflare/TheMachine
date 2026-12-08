"""The Inbox (docs/help/inbox.md): every conversation the owner has, across email and chat, one row per thread, newest
first, each with what came of it: its to-do, Answered, Waiting on them for N days, or no action and the check's reason.
The ledger behind To-dos: To-dos hold what became work, the Inbox shows the rest too. A mixin of assistant.App.

Plain code, no model call: it reads what is stored. A thread is check_now's (the Last check's rows: an email thread, a
chat, a channel), its outcome comes from the stored to-dos (suggestions.event_ids, through list_refs) and the review's
own reason for no to-do (analyses.whys, review_whys), kept with each review for as long as the review is.

Paged by the newest message's time: each account's messages are walked newest first by its (account_id, occurred_at)
index, a few at a time, and merged, until a page has PAGE threads or SCAN messages were read. The cursor is the last
message read; a later page leaves out a thread with a message after it, which an earlier page showed (or left out
by a filter, which goes by its newest message too). Nothing is kept in memory between pages.

The owner's only: the dashboard's own GET (owner sign-in), never in the team's Graph, a Fleet, a push or an email. A
teammate's shared messages (fleet.*) are not the owner's conversations and stay on Graph pages. Mail no person wrote
(newsletters, notifications, a bot, the Machine's own notices) is left out: those are not conversations."""
from __future__ import annotations

import datetime as dt
import heapq
import json

import check_now
import follow_ups
import graph
import mail_senders
import shared_graph_private
import timeutil
from machine import kinds as kinds_registry, todo_states
from machine.sources.gmail import machine_notice
from machine import reply_target
from machine.sources.slack import slack_named
from machine.store import list_refs, message_view, review_whys
from machine.store.facts import suggestion_scope
from machine.store.review import owner_wrote

PAGE = 30          # threads per page
SCAN = 600         # messages read for one page at most: a page of rarer threads (a filter) may come back short, with more
CHUNK = 100        # messages per account per read while walking
THREAD_IDS = 200   # a thread's newest messages that its to-do is looked up by
SHOWS = ('all', 'me', 'them')  # every thread; Waiting on me (the newest is to the owner, no open to-do); Waiting on them
EMAIL = 'email'
# The conversations: every mail and chat kind, but a teammate's shared messages (fleet.*)
KINDS = tuple(k for k in (*kinds_registry.of(family=kinds_registry.MAIL), *kinds_registry.of(family=kinds_registry.CHAT))
              if not k.startswith('fleet.'))
LATE_DAYS = follow_ups.DEFAULT_DAYS  # the owner wrote last this long ago, with no answer: Waiting on them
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


def _automated(kind, meta):
    """No person wrote it to the owner: the gates Graph sharing and follow-ups use, the Machine's own notices, spam
    and trash."""
    return (shared_graph_private.automated_message(meta) or follow_ups.automated(meta) or machine_notice(kind, meta)
            or bool({'SPAM', 'TRASH'} & set(meta.get('labels') or ())))


# A thread's key as SQL, one fixed expression per key of check_now.THREAD_FIELDS: written out, so the indexes on these
# expressions (events_thread and the like) serve the lookup, and no other text ever reaches the query
THREAD_SQL = {key: f"json_extract(metadata,'$.{key}')" for key in ('thread_id', 'conversation_id', 'chat_id', 'channel_id')}


def _thread_query(db, row, field, extra, args, columns='id'):
    group = check_now.source_group(row['kind'])
    same = [k for k in KINDS if check_now.source_group(k) == group]
    return db.execute(f"SELECT {columns} FROM events WHERE account_id=? AND deleted=0 AND {THREAD_SQL[field[0]]}=? "
                      f"AND kind IN ({','.join('?' * len(same))}){extra}", (row['account_id'], field[1], *same, *args))


def _shown_before(db, row, meta, cursor):
    """Whether this message's thread has a message a row could be at or after the cursor (the last one read): an
    earlier page had the thread. An automated one there never counts, as it never makes a row (page)."""
    field = check_now.thread_field(row['kind'], meta)
    if not field:
        return False
    later = _thread_query(db, row, field, ' AND (occurred_at,id)>=(?,?) ORDER BY occurred_at,id LIMIT ?', (*cursor, THREAD_IDS), 'id,kind,metadata')
    return any(not _automated(r['kind'], _meta(r)) for r in later)


def slack_thread(meta):
    """A Slack message's thread in its channel: the thread's first message's stamp, or its own when it starts none."""
    return str(meta.get('thread_ts') or meta.get('message_ts') or '')


def _thread_ids(db, row, meta):
    """The newest messages of row's conversation, the ones its to-do is looked up by. A Slack channel's row goes by
    its newest message's Slack thread only: a to-do on another thread in the same channel is not this one's."""
    field = check_now.thread_field(row['kind'], meta)
    if not field:
        return [row['id']]
    found = _thread_query(db, row, field, ' ORDER BY occurred_at DESC,id DESC LIMIT ?', (THREAD_IDS,), 'id,metadata').fetchall()
    if row['kind'] == 'slack.message':
        found = [r for r in found if slack_thread(_meta(r)) == slack_thread(meta)]
    return [r['id'] for r in found] or [row['id']]


def _todos(db, ids):
    """The to-dos with one of these messages as evidence: [(id, title, status, its event ids)], newest first."""
    keys = list_refs.keys(db, 'suggestions', 'event_ids', ids)
    if keys is None:  # a database without the side tables: the lists themselves
        found = db.execute('SELECT DISTINCT s.id FROM suggestions s, json_each(s.event_ids) j WHERE j.value IN (SELECT value FROM json_each(?))',
                           (json.dumps(ids),)).fetchall()
        keys = [r[0] for r in found]
    if not keys:
        return []
    out = []
    for r in db.execute('SELECT id,title,status,event_ids FROM suggestions WHERE id IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC',
                        (json.dumps(sorted(keys)),)):
        try:
            events = {int(i) for i in json.loads(r['event_ids'] or '[]') if str(i).isdigit()}
        except (TypeError, ValueError):
            events = set()
        out.append((r['id'], r['title'], r['status'], events))
    return out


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


def outcome(db, row, meta, mine, ids, current):
    """What came of a thread, by its newest message (row): {'state': ...} with
    - todo: an open to-do on the thread (its id and title, to open it);
    - done / dismissed: the newest message's to-do was done, or set aside as not needed;
    - them: the owner wrote last, LATE_DAYS or more ago (days); answered: the owner wrote last, more recently;
    - unchecked: not read by a check (older history, or still waiting for one);
    - none: a check read it and made no to-do, with its reason when it gave one worth showing."""
    todos = _todos(db, ids)
    live = next((t for t in todos if t[2] in todo_states.OPEN), None)
    if live:
        return {'state': 'todo', 'todo': live[0], 'title': live[1]}
    if mine:
        try:
            days = max(0, (current - dt.datetime.fromisoformat(row['occurred_at'])).days)
        except (TypeError, ValueError):
            days = 0
        return {'state': 'them', 'days': days} if days >= LATE_DAYS else {'state': 'answered'}
    closed = next((t for t in todos if row['id'] in t[3]), None)
    if closed:
        return {'state': 'done' if closed[2] == todo_states.COMPLETED else 'dismissed', 'todo': closed[0], 'title': closed[1]}
    if row['history'] or row['analyzed_version'] < row['version']:
        return {'state': 'unchecked'}
    why = _why(db, row['id'])
    return {'state': 'none', **({'why': why} if why else {})}


def waiting_on_me(kind, meta, mine, found, own):
    """Waiting on me: a reply from the owner is expected. Its open to-do says so; else someone else wrote last, no
    check has read it yet, and an email has the owner among its To (only cc'd expects nothing). A check that read it
    and made no to-do (its reason), a done or not-needed to-do, or the owner's own last word: nothing waits on them."""
    if found['state'] == 'todo':
        return True
    if mine or found['state'] != 'unchecked':
        return False
    if check_now.source_group(kind) != EMAIL:
        return True
    to = {address.casefold() for _, address in mail_senders.addresses(meta.get('to'))}
    return bool(to & {str(a).casefold() for a in own})


def _who(row, meta, mine, names):
    """Who the conversation is with, by name: the sender of a message to the owner, the people the owner's own went to
    (message_view's rules: never an id, a relay or a bare address when a name is known)."""
    if mine and row['kind'] == 'slack.message':  # a DM's other person as slack_named names the DM, else its channel
        place = ' '.join(str(meta.get('channel_name') or '').split())
        return '' if graph.slack_dm_user(meta) else place[3:] if place.startswith('DM ') else '#' + place if place else ''
    if mine:
        return message_view.went_to(row['kind'], meta, names)
    if check_now.source_group(row['kind']) == EMAIL:
        return message_view.sender_name(row['kind'], meta)
    return check_now._who_and_what({**dict(row), 'body': ''}, meta)[0]


def page(db, accounts, own, slack_ids=(), cursor='', show='all', channel='', area='', current=None):
    """One page of the Inbox: {'items': [...], 'next': cursor or None, 'channels': [[id, name]] the owner has}.
    accounts: the readable connected accounts; own: the owner's addresses; slack_ids: their Slack user ids;
    show: all, me (Waiting on me) or them (Waiting on them); channel: email or a chat app; area: work or personal."""
    if show not in SHOWS:
        raise ValueError('show is all, me or them')
    if area not in ('', 'work', 'personal'):
        raise ValueError('area is work or personal')
    current = current or timeutil.clock()
    before = cursor_of(cursor)
    picked = [a for a in accounts if not area or suggestion_scope([a['id']], accounts) == area]
    kinds = [k for k in KINDS if not channel or channel_of(k) == channel]
    walks = [_walk(db, a['id'], kinds, before) for a in picked] if kinds else []
    items, seen, read, last = [], set(), 0, None
    for row in heapq.merge(*walks, key=lambda r: (r['occurred_at'], r['id']), reverse=True):
        read += 1
        last = row
        meta = _meta(row)
        key = check_now._thread_key(row['account_id'], row['kind'], meta, row['id'])
        # a thread's row is its newest message a person wrote: an automated one after it (a notification on the
        # thread, a bounce) is passed over, not taken as the thread's
        if key not in seen and not _automated(row['kind'], meta):
            seen.add(key)
            if not (before and _shown_before(db, row, meta, before)):
                mine = owner_wrote(row['kind'], meta, slack_ids, own)
                found = outcome(db, row, meta, mine, _thread_ids(db, row, meta), current)
                if show == 'all' or (show == 'me' and waiting_on_me(row['kind'], meta, mine, found, own)) or (show == 'them' and found['state'] == 'them'):
                    items.append((row, meta, mine, found))
        if len(items) >= PAGE or read >= SCAN:
            break
    more = last is not None and (len(items) >= PAGE or read >= SCAN)
    return {'items': _rows(db, items, accounts), 'next': f"{last['occurred_at']}|{last['id']}" if more else None,
            **({} if before else {'channels': channels(accounts)})}


def unnamed(what, who):
    """A row's first words without its sender's name in front ("Dana Fox: Can I..." under Dana Fox): the row names them."""
    name = ' '.join(str(who or '').split())
    rest = what[len(name) + 1:].strip() if name and what[:len(name) + 1].casefold() == (name + ':').casefold() else ''
    return rest or what


def _rows(db, items, accounts):
    """The page's rows as the dashboard draws them: the newest message's kind, account and time, who, the subject or
    first words in plain text, what came of it, and whether Reply fits (machine/reply_target.py, as the message viewer's)."""
    if not items:
        return []
    bodies = {r['id']: r['body'] for r in db.execute('SELECT id,body FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                     (json.dumps([i[0]['id'] for i in items]),))}
    named = slack_named(db, [{**dict(row), 'body': bodies.get(row['id'], ''), 'metadata': meta} for row, meta, _, _ in items])
    names = message_view.address_names(db, message_view.bare_addresses(*(m.get('from') for _, m, _, _ in items),
                                                                        *(m.get('to') for _, m, _, _ in items)))
    out = []
    for (row, meta, mine, found), shown in zip(items, named):
        meta = shown['metadata'] if isinstance(shown.get('metadata'), dict) else meta
        group = check_now.source_group(row['kind'])
        if group == EMAIL:
            what = check_now._snippet(row['title'], 160) or check_now._snippet(shown.get('body'))
        else:
            what = check_now._who_and_what({**shown, 'title': shown.get('title') or ''}, meta)[1]
        who = message_view.name_only(_who(row, meta, mine, names), names)
        out.append({'id': row['id'], 'kind': row['kind'], 'account': row['account_id'], 'at': row['occurred_at'],
                    'who': who or '', 'what': unnamed(what, who)[:160], 'mine': bool(mine), 'channel': channel_of(row['kind']),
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
                        args.get('show') or 'all', args.get('channel', ''), args.get('area', ''))
