"""The conversation around a message, for reading it on the dashboard (events-email-frame.js emailOpen): a to-do's source
message, or one opened from a list (the check on To-dos, search, the Graph, Ask, the Fleet). The messages before it in
the same chat, channel, Slack thread or email thread and the replies after it, from what the Machine already stored. A
mixin of Store, through ViewsStore.

A reply in a Slack thread often answers what was said in the channel before the thread started ("1. yes 2. no" to a
list of questions): its thread then comes with the channel's run before the thread's first message, so the reply
reads with what it answers. A Teams channel thread is its own conversation (its chat_id), read the same way as a chat.

Only messages of the same connection (account) and kind as the message are read (and a WhatsApp chat's calls,
COMPANION), so a Work one never shows with a Personal one and the other way around; a teammate's shared message (fleet.*) and an Intercom conversation (one
stored event that already holds all its turns) get nothing added. Read-only."""
import datetime as dt
import json

from timeutil import local_tz
from machine.owner_error import OwnerError
from machine.store import message_delivery, phone_previews, thread_rows

# kind -> the plain (unsealed, message_seal.PLAIN_METADATA) metadata key its conversation is matched on in SQL
CONTEXT_KEYS = {'slack.message': 'channel_id', 'whatsapp.message': 'chat_id', 'telegram.message': 'chat_id',
                'signal.message': 'chat_id', 'imessage.message': 'chat_id', 'messenger.message': 'chat_id', 'instagram.message': 'chat_id', 'teams.message': 'chat_id',
                'linkedin.message': 'conversation_id', 'x.dm': 'conversation_id', 'gmail.message': 'thread_id'}
# kind -> another kind shown in its conversation, never one opened by itself: a WhatsApp chat's calls
COMPANION = {'whatsapp.message': 'whatsapp.call'}
BEFORE_MAX, BEFORE_MIN, AFTER_MAX, EARLIER_PAGE = 10, 3, 20, 20
THREAD_MAX = 20  # a Slack thread reply: its thread's earlier messages shown at once (more come with Show earlier)
SCAN = 400  # candidate rows read on each side; a busy channel's threads are filtered out in Python
# One fixed query per side, key and way to find them (thread_rows: by the key's index, or a walk of the account in time order)
_SIDES = {'before': ('<', 'DESC'), 'after': ('>', 'ASC')}
_SIDE_SQL = {(side, key, by_key): 'SELECT id,occurred_at,metadata FROM events WHERE ' + ('+account_id=? AND +kind' if by_key else 'account_id=? AND kind') + ' IN (?,?) '
             "AND deleted=0 AND " + ('' if by_key else '+') + f"json_extract(metadata,'$.{key}')=? "
             f'AND (occurred_at {than} ? OR (occurred_at=? AND id {than} ?)) ORDER BY occurred_at {order},id {order} LIMIT ?'
             for side, (than, order) in _SIDES.items() for key in thread_rows.KEYS for by_key in (True, False)}


def _meta(row):
    m = row['metadata']
    return m if isinstance(m, dict) else json.loads(m or '{}')


def _at(row):
    return dt.datetime.fromisoformat(str(row['occurred_at']).replace('Z', '+00:00'))


def one_to_one(kind, m):
    """Whether a chat message (Slack, or a chat app's) is with one other person, not in a channel or a group."""
    if kind == 'slack.message':
        return str(m.get('channel_id') or '').startswith('D')
    return not str(m.get('chat_id') or '').endswith('@g.us') and m.get('chat_kind') != 'group' and not m.get('group')


def slack_member(anchor, m):
    """Whether a Slack message belongs with the anchor: a reply sees its thread (the parent and the other replies); a
    top-level message sees the channel's other top-level messages and its own replies, not other threads' replies."""
    ts = str(anchor.get('message_ts') or '')
    thread = str(anchor.get('thread_ts') or ts)
    own_ts = str(m.get('message_ts') or '')
    own_thread = str(m.get('thread_ts') or own_ts)
    if ts and thread != ts:
        return own_thread == thread
    return own_thread == own_ts or bool(ts) and own_thread == ts


def thread_reply(anchor):
    """Whether the anchor is a reply in a Slack thread (not the thread's first message)."""
    if anchor['kind'] != 'slack.message':
        return False
    m = _meta(anchor)
    ts = str(m.get('message_ts') or '')
    return bool(ts) and str(m.get('thread_ts') or ts) != ts


def thread_start(anchor, older):
    """For a Slack thread reply, its thread's first message among `older` (its thread before it, oldest first), else None."""
    if not thread_reply(anchor) or not older:
        return None
    first = older[0]
    if str(_meta(first).get('message_ts') or '') != str(_meta(anchor).get('thread_ts') or ''):
        return None  # its first message isn't stored (older than the first import)
    return {**dict(first), 'account_id': anchor['account_id'], 'kind': anchor['kind']}


def in_thread(views, ids):
    """The views of a Slack thread's messages marked thread: true, so the viewer shows where the thread begins after
    the channel's messages before it."""
    return [{**v, 'thread': True} if v.get('event_id') in ids else v for v in views]


def reaching(rows, ids, size, lead=0):
    """How many of `rows` (nearest the anchor first) to show: `size`, or as many as it takes to reach the furthest of
    `ids` among them and `lead` more."""
    return max([size] + [n + lead for n, r in enumerate(rows, 1) if r['id'] in ids])


def same_day_run(before, anchor_at):
    """At most BEFORE_MAX messages (newest last), cut at the anchor's own day but never below BEFORE_MIN."""
    before = before[-BEFORE_MAX:]
    day = anchor_at.astimezone(local_tz()).date()
    today = [r for r in before if _at(r).astimezone(local_tz()).date() == day]
    return before[-max(len(today), BEFORE_MIN):]


def context_anchor(db, suggestion_id, accounts=()):
    """The to-do's main message that has a conversation to show (its first such source), or None."""
    row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        raise ValueError('Unknown suggestion')
    ids = [i for i in json.loads(row['event_ids'] or '[]') if isinstance(i, int)][:20]
    if not ids:
        return None
    native = event_anchor(db, ids)
    if native:
        return native
    for note in db.execute("SELECT * FROM events WHERE kind='android.notification' AND deleted=0 "
                           "AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC", (json.dumps(ids),)):
        name, parts = phone_previews.unpack(note)
        if parts and (match := phone_previews.resolve(db, accounts, note, name)):
            return match[0]
    return None


def event_anchor(db, ids):
    """The first of these messages that has a conversation to show (a chat or an email thread, still kept), or None."""
    found = {r['id']: r for r in db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE deleted=0 '
                                            'AND id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    return next((found[i] for i in ids if i in found and found[i]['kind'] in CONTEXT_KEYS and _meta(found[i]).get(CONTEXT_KEYS[found[i]['kind']])), None)


def conversation_ids(db, anchor, side, cursor=None):
    """Event ids of the anchor's conversation on one side ('before': newest first; 'after': oldest first), up to SCAN
    read. cursor: an event of that conversation to page from instead of the anchor."""
    kind, key = anchor['kind'], CONTEXT_KEYS[anchor['kind']]
    start, value = cursor or anchor, str(_meta(anchor)[key])
    rows = db.execute(
        _SIDE_SQL['before' if side == 'before' else 'after', key, thread_rows.short(db, key, value)],
        (anchor['account_id'], kind, COMPANION.get(kind, kind), value, start['occurred_at'], start['occurred_at'], start['id'], SCAN)).fetchall()
    if kind == 'slack.message':
        m = _meta(anchor)
        rows = [r for r in rows if slack_member(m, _meta(r))]
    return rows


def context_cursor(db, anchor, event_id, start=None):
    """Only a message in the same conversation can be used as a paging cursor."""
    cursor = db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id=? AND deleted=0', (int(event_id),)).fetchone()
    key = CONTEXT_KEYS[anchor['kind']]
    if not cursor or cursor['account_id'] != anchor['account_id'] or cursor['kind'] not in (anchor['kind'], COMPANION.get(anchor['kind'])) \
            or _meta(cursor).get(key) != _meta(anchor).get(key) \
            or anchor['kind'] == 'slack.message' and cursor['id'] != anchor['id'] and not slack_member(_meta(anchor), _meta(cursor)) \
            and not (start and slack_member(_meta(start), _meta(cursor))):
        raise OwnerError('Original not available')
    return cursor


class ConversationStore:
    """Store methods for a source message's conversation."""

    def context_anchor(self, db, suggestion_id):
        return context_anchor(db, suggestion_id, self.accounts)

    def phone_context(self, event):
        """On the owner dashboard only: temporary rows, separate from the native paging cursor."""
        with self.connect() as db:
            anchor = event_anchor(db, [int(event)])
            if not anchor or anchor['kind'] not in phone_previews.PHONE_READ_KINDS.values():
                return {}
            previews, matches = phone_previews.thread(db, self.accounts, anchor)
        return {'phone': previews, 'phone_matches': matches, 'account_id': anchor['account_id']}

    def conversation_ids(self, db, anchor, side, cursor=None):
        return conversation_ids(db, anchor, side, cursor)

    def messages_after(self, event, after):
        """A page of newly collected messages in a dashboard conversation, oldest first."""
        with self.connect() as db:
            anchor = event_anchor(db, [int(event)])
            if not anchor:
                return []
            cursor = context_cursor(db, anchor, after)
            rows = self.conversation_ids(db, anchor, 'after', cursor)[:AFTER_MAX]
        return self.event_views([r['id'] for r in rows]) if rows else []

    def message_delivery(self, event, ids):
        """Receipt updates only for messages in the same account and conversation."""
        with self.connect() as db:
            anchor = event_anchor(db, [event])
            if not anchor or anchor['kind'] not in message_delivery.KINDS_WITH_RECEIPTS:
                return {}
            key = CONTEXT_KEYS[anchor['kind']]
            conversation = _meta(anchor)[key]
            rows = db.execute(
                'SELECT id,kind,account_id,metadata FROM events WHERE +account_id=? AND +kind=? '
                'AND deleted=0 AND id IN (SELECT value FROM json_each(?))',
                (anchor['account_id'], anchor['kind'], json.dumps(ids[:message_delivery.REFRESH_LIMIT])),
            )
            return message_delivery.for_messages(db, self.accounts, (r for r in rows if _meta(r).get(key) == conversation))

    def message_context(self, suggestion_id, before=None, event=None, also=()):
        """{'event_id', 'before', 'after', 'earlier'} for a to-do's source message, or for `event`, a message opened by
        itself: the messages before it (at most BEFORE_MAX, the same day's run for a chat, never fewer than BEFORE_MIN
        when there are any; a whole email thread up to BEFORE_MAX) and the replies after it (AFTER_MAX), as event_views
        shows them; earlier: more before these. before: an event id of that conversation, for its next EARLIER_PAGE older messages (Show earlier). None when the
        message has no conversation stored around it.

        also: messages opened together with `event` (the new ones of one row of the check on To-dos). What is shown
        reaches all of them in its conversation, with what came before the first. Those in other threads of the same
        Slack channel come as `rest`: [{'event_id', 'ids' (theirs), 'before', 'after', 'thread'}], each with its thread.

        A Slack thread reply: its thread before it (up to THREAD_MAX) and, when that reaches the thread's first message,
        the channel's run before that message (the same rule as for a channel message), so the reply reads with what it
        answers. Show earlier pages the thread, then the channel before it."""
        with self.connect() as db:
            anchor = event_anchor(db, [int(event)]) if event is not None else self.context_anchor(db, suggestion_id)
            if not anchor:
                return None
            older = list(reversed(self.conversation_ids(db, anchor, 'before')))
            also = {int(i) for i in also} - {anchor['id']}
            start = thread_start(anchor, older)
            if before is not None:
                cursor = context_cursor(db, anchor, before, start)
                thread = set()
                if start and (cursor['id'] == start['id'] or not thread_reply(cursor)):  # past the thread: the channel before it
                    rows = self.conversation_ids(db, start, 'before', cursor)
                    page, earlier = list(reversed(rows[:EARLIER_PAGE])), len(rows) > EARLIER_PAGE
                else:
                    rows = self.conversation_ids(db, anchor, 'before', cursor)
                    page, earlier = list(reversed(rows[:EARLIER_PAGE])), len(rows) > EARLIER_PAGE
                    if start:
                        thread = {r['id'] for r in page}
                    if start and not earlier:
                        lead, earlier = self.channel_lead(db, start)
                        page = lead + page
                return {'event_id': anchor['id'], 'before': in_thread(self.event_views([r['id'] for r in page]), thread), 'after': [], 'earlier': earlier}
            later = self.conversation_ids(db, anchor, 'after')
            later = later[:reaching(later, also, AFTER_MAX)]
            near = older[::-1]
            thread = set()
            if start:
                size = reaching(near, also, THREAD_MAX)
                shown, earlier = older[-size:], len(older) > size
                thread = {r['id'] for r in shown}
                if not earlier:
                    lead, earlier = self.channel_lead(db, start)
                    shown = lead + shown
            else:
                size = BEFORE_MAX if anchor['kind'] == 'gmail.message' else len(same_day_run(older, _at(anchor)))
                shown = older[-reaching(near, also, size, BEFORE_MIN):] if older else []
                earlier = len(older) > len(shown)
            rest = self.other_threads(db, anchor, also, {r['id'] for r in shown + later})
        return {'event_id': anchor['id'], 'before': in_thread(self.event_views([r['id'] for r in shown]), thread),
                'after': self.event_views([r['id'] for r in later]), 'earlier': earlier,
                **({'rest': [{**found, **{side: self.event_views(found[side]) for side in ('before', 'after')}} for found in rest]} if rest else {})}

    def other_threads(self, db, anchor, ids, seen):
        """The messages of `ids` that `seen` (shown with the anchor) lacks, in other threads of its Slack channel: each
        thread's messages around them (event ids), or for one outside a thread the channel's that aren't shown yet.
        Never another channel, account or kind."""
        if anchor['kind'] != 'slack.message':
            return []
        found, want = [], sorted(ids - seen, reverse=True)[:60]
        while want:
            other = event_anchor(db, want[:1])
            if not other or other['account_id'] != anchor['account_id'] or other['kind'] != anchor['kind'] \
                    or _meta(other).get('channel_id') != _meta(anchor).get('channel_id'):
                want = want[1:]
                continue
            reply = thread_reply(other)
            hidden = set() if reply else seen
            near, later = ([r for r in self.conversation_ids(db, other, side) if r['id'] not in hidden] for side in ('before', 'after'))
            mine = [i for i in want if i in {other['id'], *(r['id'] for r in near), *(r['id'] for r in later)}]
            size = THREAD_MAX if reply else len(same_day_run(near[::-1], _at(other)))
            found.append({'event_id': other['id'], 'ids': mine, 'thread': reply,
                          'before': [r['id'] for r in near[:reaching(near, mine, size)]][::-1],
                          'after': [r['id'] for r in later[:reaching(later, mine, AFTER_MAX)]]})
            want = [i for i in want if i not in mine]
        return found

    def channel_lead(self, db, start):
        """The channel's messages before a thread's first message (oldest first), as a channel message shows them
        (same_day_run), and whether there are more before those."""
        channel = list(reversed(self.conversation_ids(db, start, 'before')))
        lead = same_day_run(channel, _at(start))
        return lead, len(channel) > len(lead)
