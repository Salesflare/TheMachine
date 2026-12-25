"""Two daily counts of finished to-dos a review may have missed (machine/runs/activity.py): the owner wrote in a to-do's own
conversation, and the to-do stayed open.

- done_after_writing: to-dos the owner marked done themselves within WITHIN of writing there, on the day they did
- open_after_writing: to-dos still open QUIET after the owner wrote there, with no word from anyone in that conversation and
  no decision on the to-do since, on the day that was so. Some of them are rightly open: it says where to look, not how many
  are finished

Not counted: a to-do that already looks done or waits on someone, one snoozed now, and one whose message The Machine itself sent.
The conversation is a mail thread or a chat with one person that one of the to-do's messages is in (at most CONVERSATIONS); a
group or a channel holds many matters, so nothing there counts. Nor does a mail thread or LinkedIn chat of over SHORT messages.
A LinkedIn group counts as a chat with one person: whether it is one is sealed for the health report's connection.

The health report asks every few minutes, over a plain connection: only ids, times, labels and whose message it is are read,
never a text, and every search names its index and has a limit. An index that isn't there (yet) means that conversation isn't
counted, never a pass over all messages."""
import datetime as dt
import json
import sqlite3

from machine import todo_states
from machine.store import conversation, core, decision_rows, review  # core loads this module too: its names are read when used

WITHIN, QUIET = dt.timedelta(days=1), dt.timedelta(days=3)
TODOS = 500  # to-dos looked at, the newest first
EVIDENCE, CONVERSATIONS = 20, 5  # of one to-do: messages its conversations are read from, and conversations
MESSAGES = 200  # of one conversation, the newest first
SHORT = 200  # messages in a conversation whose index has no time in it, so all of them are read
WAITING = ('waiting', 'still_waiting')
CLOSES = ('complete', 'reject')
INDEXES = {'thread_id': 'events_thread_id', 'conversation_id': 'events_conversation', 'channel_id': 'events_channel', 'chat_id': 'events_chat'}
TIMED = ('channel_id', 'chat_id')  # their index has the time in it
_WROTE = {key: f"SELECT occurred_at,metadata FROM events INDEXED BY {index} WHERE json_extract(metadata,'$.{key}')=? AND +account_id=? AND +kind=? "
               'AND deleted=0 AND occurred_at>? AND occurred_at<=? ORDER BY occurred_at DESC LIMIT ?' for key, index in INDEXES.items()}
_LENGTH = {key: f"SELECT count(*) FROM (SELECT 1 FROM events INDEXED BY {index} WHERE json_extract(metadata,'$.{key}')=? LIMIT {SHORT + 1})" for key, index in INDEXES.items()}
_EVIDENCE = ('SELECT e.account_id,e.kind,e.metadata FROM ref_suggestion_events r CROSS JOIN events e ON e.id=r.ref '
             'WHERE r.suggestion_id=? AND e.deleted=0 ORDER BY e.id DESC LIMIT ?')
_OPEN = (f"SELECT id,created_at FROM suggestions WHERE handled_hint IS NULL AND status!='{todo_states.SNOOZED}' AND created_at<=? "
         f"AND coalesce(json_extract(outcome,'$.state'),'') NOT IN {WAITING} AND (status IN {todo_states.sql(todo_states.OPEN)} OR id IN "
         f'(SELECT suggestion_id FROM decisions WHERE created_at>=? AND choice IN {CLOSES})) ORDER BY created_at DESC LIMIT ?')
_DONE = ("SELECT d.suggestion_id,s.created_at,d.created_at FROM decisions d JOIN suggestions s ON s.id=d.suggestion_id WHERE d.created_at>=? "
         "AND d.choice='complete' AND d.actor=? AND s.handled_hint IS NULL ORDER BY d.created_at DESC LIMIT ?")


def _at(stamp):
    at = dt.datetime.fromisoformat(str(stamp).replace('Z', '+00:00'))
    return at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc)


def _text(at):
    return at.astimezone(dt.timezone.utc).isoformat()


def _conversations(db, todo):
    """[(key, its value, account, kind)] of the mail threads and chats with one person the to-do's messages are in."""
    found = {}
    for account, kind, metadata in db.execute(_EVIDENCE, (todo, EVIDENCE)):
        m = json.loads(metadata or '{}')
        key = conversation.CONTEXT_KEYS.get(kind)
        if key and m.get(key) and (key == 'thread_id' or conversation.one_to_one(kind, m)):
            found[key, m[key], account, kind] = True
    return list(found)[:CONVERSATIONS]


class _Conversations:
    """The messages of each conversation from `after` until `until`, each read once however many to-dos are about it."""

    def __init__(self, db, after, until, slack_ids):
        self.db, self.after, self.until, self.slack_ids, self.read = db, after, until, slack_ids, {}

    def messages(self, where, after, until):
        """[(time, whether the owner wrote it)] between these times, newest first."""
        if where not in self.read:
            self.read[where] = self._messages(*where)
        return [(at, own) for at, own in self.read[where] if after < at <= until]

    def _messages(self, key, value, account, kind):
        try:
            if key not in TIMED and self.db.execute(_LENGTH[key], (value,)).fetchone()[0] > SHORT:
                return []
            rows = self.db.execute(_WROTE[key], (value, account, kind, _text(self.after), _text(self.until), MESSAGES)).fetchall()
        except sqlite3.OperationalError:  # its index isn't made yet
            return []
        return [(_at(at), review.own_message({'kind': kind, 'metadata': metadata}, self.slack_ids)) for at, metadata in rows]


def _sent_by_us(db, todo, after, until):
    return db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status='sent' AND updated_at>? AND updated_at<=? LIMIT 1", (todo, _text(after), _text(until))).fetchone()


def _left_open(db, read, todo, born, since, current):
    """When this to-do had been quiet for QUIET after the owner wrote, the first time since `since`, or None."""
    for where in _conversations(db, todo):
        after = []
        for at, own in read.messages(where, born, current):
            after.append(at)
            quiet = at + QUIET
            if not own or not since <= quiet <= current or len(after) > 1 and after[-2] < quiet:
                continue
            last = db.execute('SELECT choice FROM decisions WHERE suggestion_id=? AND created_at<=? ORDER BY created_at DESC,rowid DESC LIMIT 1', (todo, _text(at))).fetchone()
            moved = db.execute('SELECT 1 FROM decisions WHERE suggestion_id=? AND created_at>? AND created_at<=? LIMIT 1', (todo, _text(at), _text(quiet))).fetchone()
            if not moved and not (last and last[0] in CLOSES) and not _sent_by_us(db, todo, at - dt.timedelta(minutes=10), at + dt.timedelta(minutes=10)):
                return quiet
    return None


def counted(db, since, current):
    """[(when, kind)] of the two counts since `since` (ISO times), each to-do at most once per count and closing."""
    kept = db.execute('SELECT value FROM enrich_prefs WHERE key=?', (core.OWN_SLACK_IDS,)).fetchone() if db.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='enrich_prefs'").fetchone() else None
    start, end, out = _at(since), _at(current), []
    read = _Conversations(db, start - QUIET, end, set(json.loads(kept[0])) if kept else set())
    for todo, born, closed in db.execute(_DONE, (since, decision_rows.OWNER, TODOS)).fetchall():
        until = _at(closed)
        after = max(_at(born), until - WITHIN)
        if any(own for where in _conversations(db, todo) for _, own in read.messages(where, after, until)) and not _sent_by_us(db, todo, after, until):
            out.append((closed, 'done_after_writing'))
    for todo, born in db.execute(_OPEN, (_text(end - QUIET), since, TODOS)).fetchall():
        quiet = _left_open(db, read, todo, _at(born), start, end)
        if quiet:
            out.append((_text(quiet), 'open_after_writing'))
    return out
