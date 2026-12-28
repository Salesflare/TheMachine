"""The conversation around a message, for reading it on the dashboard (events-email-frame.js emailOpen): a to-do's source
message, or one opened from a list (the check on To-dos, search, the Graph, Ask, the Fleet). The messages before it in
the same chat, channel, Slack thread or email thread and the replies after it, from what the Machine already stored. A
mixin of Store, through ViewsStore.

A reply in a Slack thread often answers what was said in the channel before the thread started ("1. yes 2. no" to a
list of questions): its thread then comes with the channel's run before the thread's first message, so the reply
reads with what it answers. A Teams channel thread is its own conversation (its chat_id), read the same way as a chat.

A Slack channel says which threads it has (slack_threads): how many replies each message has and when the last one came,
with a line where an older message's thread was answered, since those replies are in no channel run. A thread says how
much the channel said after it. What isn't shown is always named, and opens in place (slack_thread, slack_later).

Only messages of the same connection (account) and kind as the message are read (and a WhatsApp chat's calls,
COMPANION), so a Work one never shows with a Personal one and the other way around; a teammate's shared message (fleet.*) and an Intercom conversation (one
stored event that already holds all its turns) get nothing added. Read-only."""
import datetime as dt
import itertools
import json

from timeutil import local_tz
from machine.owner_error import OwnerError
from machine.store import message_delivery, phone_previews, thread_rows

# kind -> the plain (unsealed, message_seal.PLAIN_METADATA) metadata key its conversation is matched on in SQL
CONTEXT_KEYS = {'slack.message': 'channel_id', 'whatsapp.message': 'chat_id', 'telegram.message': 'chat_id',
                'signal.message': 'chat_id', 'imessage.message': 'chat_id', 'teams.message': 'chat_id',
                'linkedin.message': 'conversation_id', 'x.dm': 'conversation_id', 'gmail.message': 'thread_id'}
# kind -> another kind shown in its conversation, never one opened by itself: a WhatsApp chat's calls
COMPANION = {'whatsapp.message': 'whatsapp.call'}
BEFORE_MAX, BEFORE_MIN, AFTER_MAX, EARLIER_PAGE = 10, 3, 20, 20
THREAD_MAX = 20  # a Slack thread reply: its thread's earlier messages shown at once (more come with Show earlier)
SCAN = 400  # candidate rows read on each side
SLACK_SCAN = 4000  # a Slack channel's rows looked through for those: a thread's few replies can be weeks apart in it
THREAD_OPEN = 100  # a thread opened in place: its newest replies
THREAD_LINES = 20  # older messages' threads answered in what is shown, a line each, the newest
NEWEST, OLDEST = {'occurred_at': '9999', 'id': 0}, {'occurred_at': ''}  # after and before everything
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
    top-level message sees the channel's other top-level messages and its own replies, not other threads' replies
    (slack_threads names those) unless they were also sent to the channel (thread_broadcast)."""
    ts = str(anchor.get('message_ts') or '')
    thread = str(anchor.get('thread_ts') or ts)
    own_ts = str(m.get('message_ts') or '')
    own_thread = str(m.get('thread_ts') or own_ts)
    if ts and thread != ts:
        return own_thread == thread
    return own_thread == own_ts or bool(ts) and own_thread == ts or m.get('subtype') == 'thread_broadcast'


def slack_reply_to(m):
    """The stamp of the message a Slack thread reply answers, '' for a top-level message."""
    thread = str(m.get('thread_ts') or '')
    return thread if thread != str(m.get('message_ts') or '') else ''


def slack_message(db, anchor, ts):
    """The message with this stamp in the anchor's Slack conversation, when it is stored, else None. One deleted in Slack
    too: without its words, it is still what its thread hangs under."""
    row = db.execute("SELECT id,account_id,kind,occurred_at,metadata,deleted FROM events WHERE account_id=? AND source_id=? AND kind='slack.message'",
                     (anchor['account_id'], f"{_meta(anchor)['channel_id']}:{ts}")).fetchone()
    return row if row and (not row['deleted'] or _meta(row).get('subtype') == 'tombstone') else None


def thread_reply(anchor):
    """Whether the anchor is a reply in a Slack thread (not the thread's first message)."""
    m = _meta(anchor)
    return anchor['kind'] == 'slack.message' and bool(m.get('message_ts') and slack_reply_to(m))


def thread_start(db, anchor):
    """A Slack thread reply's first message, None when it isn't stored (older than the first import) or for no reply."""
    return slack_message(db, anchor, slack_reply_to(_meta(anchor))) if thread_reply(anchor) else None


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


def _rows(db, anchor, side, cursor, limit):
    """The conversation's rows on one side of the cursor, nearest first, whatever thread they are in."""
    kind, key = anchor['kind'], CONTEXT_KEYS[anchor['kind']]
    value = str(_meta(anchor)[key])
    return db.execute(
        _SIDE_SQL['before' if side == 'before' else 'after', key, thread_rows.short(db, key, value)],
        (anchor['account_id'], kind, COMPANION.get(kind, kind), value, cursor['occurred_at'], cursor['occurred_at'], cursor['id'], limit))


def conversation_ids(db, anchor, side, cursor=None):
    """Event ids of the anchor's conversation on one side ('before': newest first; 'after': oldest first), up to SCAN.
    cursor: an event of that conversation to page from instead of the anchor."""
    if anchor['kind'] != 'slack.message':
        return _rows(db, anchor, side, cursor or anchor, SCAN).fetchall()
    m = _meta(anchor)
    return list(itertools.islice((r for r in _rows(db, anchor, side, cursor or anchor, SLACK_SCAN) if slack_member(m, _meta(r))), SCAN))


def slack_rows(db, anchor, since):
    """The rows of a Slack conversation from this moment on, oldest first, whatever thread they are in."""
    return _rows(db, anchor, 'after', {'occurred_at': since, 'id': 0}, SLACK_SCAN)


def slack_threads(db, anchor, shown, since, until=None, lines=(), new=True):
    """What a Slack conversation's view says about the threads in it, [{'ts' (their first message's stamp), 'n' (its
    replies, None when nobody knows), 'kept' (how many of them are stored, when all were looked through), 'at' (the last
    one's time), 'parent' (its event id, for one not in `shown`)}]:
    those of the top-level messages `shown`, and with `new` those of older ones answered from `since` to `until` (rows),
    the newest THREAD_LINES. lines: stamps of threads to name anyway.

    n is Slack's own number (the first message's reply_count, as of its latest_reply) and the stored replies since, one
    just sent from here among them; never fewer than are stored."""
    tops = {str(m['message_ts']): m for m in map(_meta, shown) if m.get('message_ts') and not slack_reply_to(m)}
    stored, read = {}, 0
    for read, r in enumerate(_rows(db, anchor, 'before', until or NEWEST, SLACK_SCAN), 1):
        if r['occurred_at'] < since['occurred_at']:
            break
        m = _meta(r)
        if (ts := slack_reply_to(m)) and m.get('message_ts'):
            stored.setdefault(ts, set()).add(float(m['message_ts']))
    others = [ts for ts in dict.fromkeys([*lines, *sorted(stored, key=lambda ts: -max(stored[ts]))[:THREAD_LINES if new else 0]]) if ts not in tops]
    found = []
    for ts in [*tops, *others]:
        parent = None if ts in tops else slack_message(db, anchor, ts)
        m, mine = tops.get(ts) or (_meta(parent) if parent else {}), stored.get(ts, set())
        count, latest = int(m.get('reply_count') or 0), float(m.get('latest_reply') or 0)
        n = max(count + sum(at > latest for at in mine), len(mine))
        if n or ts in lines:
            last = max([latest, *mine])
            found.append({'ts': ts, 'n': n if m else None, 'at': last and dt.datetime.fromtimestamp(last, dt.timezone.utc).isoformat(),
                          **({'kept': len(mine)} if ts in tops and not until and read < SLACK_SCAN else {'parent': parent and parent['id']} if ts not in tops else {})})
    return found


def slack_newer(db, anchor, start):
    """What the channel said after a thread's first message, outside its thread: (rows newest first, whether that is all)."""
    rows, m = _rows(db, anchor, 'before', NEWEST, SLACK_SCAN).fetchall(), _meta(start)
    at = (start['occurred_at'], start['id'])
    newer = [r for r in rows if (r['occurred_at'], r['id']) > at]
    return [r for r in newer if (own := _meta(r)) and slack_member(m, own) and slack_reply_to(own) != str(m['message_ts'])], len(newer) < SLACK_SCAN


def context_cursor(db, anchor, event_id, start=None):
    """Only a message in the same conversation can be used as a paging cursor (a deleted one too: only its place counts)."""
    cursor = db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id=?', (int(event_id),)).fetchone()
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

    def slack_views(self, threads):
        """slack_threads as the dashboard gets them: a first message that isn't shown as event_views shows it."""
        views = {v['event_id']: v for v in self.event_views([t['parent'] for t in threads if t.get('parent')])}
        return [{**t, 'parent': views.get(t['parent'])} if 'parent' in t else t for t in threads]

    def slack_news(self, event, after):
        """The threads answered in a Slack conversation since the event `after`, for a view of it that is open."""
        with self.connect() as db:
            anchor = event_anchor(db, [int(event)])
            if not anchor or anchor['kind'] != 'slack.message':
                return {}
            top = thread_start(db, anchor) or anchor
            threads = slack_threads(db, anchor, [top], context_cursor(db, anchor, after, top), new=not thread_reply(anchor))
        return {'threads': self.slack_views(threads)}

    def slack_thread(self, event, ts):
        """A thread of the event's Slack conversation, opened in place: its newest stored replies, oldest first."""
        with self.connect() as db:
            anchor = event_anchor(db, [int(event)])
            if not anchor or anchor['kind'] != 'slack.message':
                raise OwnerError('Original not available')
            found = self.slack_thread_rows(db, anchor, ts)
        return self.event_views([r['id'] for r in found])

    def slack_thread_rows(self, db, anchor, ts):
        """The newest THREAD_OPEN stored replies of a thread in the anchor's Slack conversation, oldest first."""
        start = slack_message(db, anchor, ts)
        rows = itertools.takewhile(lambda r: not start or r['occurred_at'] >= start['occurred_at'], _rows(db, anchor, 'before', NEWEST, SLACK_SCAN))
        return list(itertools.islice((r for r in rows if slack_reply_to(_meta(r)) == ts), THREAD_OPEN))[::-1]

    def slack_later(self, event, before=None):
        """What the channel said after the thread a Slack reply is in: the newest EARLIER_PAGE before the event `before`,
        oldest first, and how many more there are between (None: more than were looked through)."""
        with self.connect() as db:
            anchor = event_anchor(db, [int(event)])
            start = anchor and thread_start(db, anchor)
            if not start:
                raise OwnerError('Original not available')
            rows, all_ = slack_newer(db, anchor, start)
            if before:
                cursor = context_cursor(db, start, before)
                rows = [r for r in rows if (r['occurred_at'], r['id']) < (cursor['occurred_at'], cursor['id'])]
            page = rows[:EARLIER_PAGE]
        return {'items': self.event_views([r['id'] for r in page][::-1]), 'later': {'n': len(rows) - len(page) if all_ else None, 'at': None} if len(rows) > len(page) else None}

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

        A Slack thread reply: its thread's first message and the replies before it (up to THREAD_MAX), under the channel's
        run before that message (the same rule as for a channel message), so the reply reads with what it answers. Show
        earlier pages the channel before it. threads: what the view says about the threads in it (slack_threads). later:
        {'n', 'at'} of what the channel said after a reply's thread began. opened: the replies in other threads among
        `also`, with their threads, each of which shows in its place."""
        with self.connect() as db:
            anchor = event_anchor(db, [int(event)]) if event is not None else self.context_anchor(db, suggestion_id)
            if not anchor:
                return None
            slack, start = anchor['kind'] == 'slack.message', thread_start(db, anchor)
            also = {int(i) for i in also} - {anchor['id']}
            more = {}
            if before is not None:
                cursor = context_cursor(db, anchor, before, start)
                if start and (cursor['occurred_at'], cursor['id']) > (start['occurred_at'], start['id']):
                    cursor = start
                rows = self.conversation_ids(db, start or anchor, 'before', cursor)
                page, earlier = list(reversed(rows[:EARLIER_PAGE])), len(rows) > EARLIER_PAGE
                if slack and page:
                    more['threads'] = slack_threads(db, anchor, page, page[0] if earlier else OLDEST, cursor, new=not thread_reply(anchor))
                shown, later, rest = page, [], []
            else:
                older = list(reversed(self.conversation_ids(db, anchor, 'before')))
                later = self.conversation_ids(db, anchor, 'after')
                all_later = len(later)
                later = later[:reaching(later, also, AFTER_MAX)]
                if start:
                    older = [r for r in older if r['id'] != start['id']]
                    lead, earlier = self.channel_lead(db, start)
                    shown = [*lead, start, *older[-reaching(older[::-1], also, THREAD_MAX):]]
                    newer, all_ = slack_newer(db, anchor, start)
                    if newer:
                        more['later'] = {'n': len(newer) if all_ else None, 'at': newer[0]['occurred_at']}
                else:
                    size = BEFORE_MAX if anchor['kind'] == 'gmail.message' or thread_reply(anchor) else len(same_day_run(older, _at(anchor)))
                    shown = older[-reaching(older[::-1], also, size, BEFORE_MIN):] if older else []
                    earlier = len(older) > len(shown)
                if slack:
                    seen, reply = {r['id'] for r in shown + later}, thread_reply(anchor)
                    apart = {} if reply else self.slack_replies(db, anchor, also - seen)
                    also -= set(apart)
                    top, end = [r for r in (*shown, anchor, *later) if not slack_reply_to(_meta(r))], later[-1] if len(later) < all_later else None
                    more['threads'] = slack_threads(db, anchor, top, (shown or [anchor])[0] if earlier else OLDEST, end, dict.fromkeys(apart.values()), not reply)
                    opened = [r['id'] for ts in dict.fromkeys(apart.values()) for r in self.slack_thread_rows(db, anchor, ts)]
                rest = self.other_threads(db, anchor, also, {r['id'] for r in shown + later})
        if more.get('threads'):
            more['threads'] = self.slack_views(more['threads'])
        if before is None and slack and opened:
            more['opened'] = self.event_views(opened)
        return {'event_id': anchor['id'], 'before': self.event_views([r['id'] for r in shown]),
                'after': self.event_views([r['id'] for r in later]), 'earlier': earlier, **{k: v for k, v in more.items() if v},
                **({'rest': [{**found, **{side: self.event_views(found[side]) for side in ('before', 'after')}} for found in rest]} if rest else {})}

    def slack_replies(self, db, anchor, ids):
        """{event id: its thread's stamp} of the thread replies among `ids` in the anchor's own Slack conversation."""
        found = {}
        for r in db.execute("SELECT id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND +account_id=? AND +kind='slack.message' "
                            'AND deleted=0', (json.dumps(sorted(ids)), anchor['account_id'])):
            m = _meta(r)
            if m.get('channel_id') == _meta(anchor)['channel_id'] and slack_reply_to(m):
                found[r['id']] = slack_reply_to(m)
        return found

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
