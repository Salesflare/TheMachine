"""Votes in a WhatsApp poll. wacli keeps a vote as a message that says only "Poll vote"; which option it was is in the poll
itself (`polls list`, `poll show`: read-only, from wacli's own store, no call to WhatsApp), by voter and time. A vote
that can be read is "Voted: Pizza" with the poll's question under it. One that can't is stored without content, like
WhatsApp's own notices, so no list or preview shows it. Either way it is something done to the poll, never a message that
makes a to-do or waits for an answer (reactions.silent)."""
import datetime as dt
import json
import logging

from machine import reactions
from machine.sources.reading import SourceError

LOG = logging.getLogger('personal-assistant')
CHATS, POLLS = 5, 10  # a read asks about at most this many chats, and this many of the newest polls in each
NEAR = 2.0  # seconds between a vote's own time and its row's


def read(store, account, source, state, events, raws):
    """The page with its votes read. A vote stored with its choice before stays as it is: a poll keeps only each
    person's latest vote, so a later read of the same row can't say more."""
    votes = [e for e in events if e['kind'] == 'whatsapp.message' and reactions.POLL_ROW.fullmatch(e['body'] or '') and not (raws.get(e['source_id']) or {}).get('Text')]
    older = state.pop('votes', None) or []
    if not votes and not older:
        return events
    done = set()
    with store.connect() as db:
        for e in votes:
            row = db.execute('SELECT metadata FROM events WHERE account_id=? AND source_id=?', (account['id'], e['source_id'])).fetchone()
            if row and (json.loads(row['metadata']).get(reactions.VOTE) or {}).get('choice'):
                done.add(e['source_id'])
    votes = [e for e in votes if e['source_id'] not in done]
    polls = _Polls(source)
    for e in votes:
        e['body'], e['metadata'], e['deleted'] = _said(polls, e['metadata'], e['occurred_at'])
    if older:
        left = _stored(store, polls, older)
        if left:
            state['votes'] = left
    return [e for e in events if e['source_id'] not in done]


def older(state):
    """For chat_names.settle's look back: older rows that say only "Poll vote" wait in the checkpoint for the next read."""
    def seen(row, meta):
        if row['kind'] == 'whatsapp.message' and reactions.VOTE not in meta and reactions.POLL_ROW.fullmatch(row['body'] or '') \
                and meta.get('display_text') is not False:
            state.setdefault('votes', []).append(row['id'])
    return seen


def _stored(store, polls, ids):
    """Older votes, read or left without content. The same row: never a new version, never reviewed again. Returns those of
    chats past what one read asks about, for the next."""
    with store.connect() as db:
        rows = db.execute('SELECT id,body,metadata,occurred_at FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),)).fetchall()
    rows = [(r, json.loads(r['metadata'])) for r in rows if reactions.POLL_ROW.fullmatch(r['body'] or '')]
    left = [r['id'] for r, m in rows if not polls.asks(str(m.get('chat_id') or ''))]
    found = [(r['id'], *_said(polls, m, r['occurred_at'])) for r, m in rows if r['id'] not in left]
    store.keep_reread(found)
    LOG.info('poll votes read=%d left_out=%d waiting=%d', sum(not f[3] for f in found), sum(f[3] for f in found), len(left))
    return left


def _said(polls, meta, at):
    """(body, metadata, deleted) of a vote."""
    vote = polls.vote(meta, dt.datetime.fromisoformat(at).timestamp())
    if vote:
        return f"Voted: {', '.join(vote['choice'])}\n{vote['question']}".strip(), {**meta, reactions.VOTE: vote}, False
    return '', {**meta, reactions.VOTE: {}, 'no_content': True}, True


class _Polls:
    def __init__(self, source):
        self.source, self.chats = source, {}

    def asks(self, chat):
        """Whether this read has this chat's polls (at most CHATS chats): each asked once, with their voters."""
        if chat not in self.chats and len(self.chats) < CHATS:
            self.chats[chat] = []
            try:
                for poll in (self.source.read(['polls', 'list', '--chat', chat, '--limit', str(POLLS)]).get('polls') or ()):
                    self.chats[chat].append(self.source.read(['poll', 'show', '--to', chat, '--id', str(poll['msg_id'])]))
            except (SourceError, KeyError, TypeError, AttributeError):  # a wacli without polls, or a poll it can't show
                pass
        return chat in self.chats

    def vote(self, meta, at):
        """{'question', 'choice'} of the vote cast in this chat at this moment by this person, None when no poll has it: by
        their id, else (a hidden id in one place, a number in the other) the only one cast then. A vote taken back has none."""
        near, chat = [], str(meta.get('chat_id') or '')
        for poll in self.chats[chat] if self.asks(chat) else ():
            for voter in poll.get('voters') or ():
                try:
                    when = dt.datetime.fromisoformat(str(voter.get('voted_at')).replace('Z', '+00:00')).timestamp()
                except ValueError:
                    continue
                choice = [' '.join(str(c).split())[:200] for c in voter.get('selected') or () if str(c).strip()]
                if abs(when - at) <= NEAR:
                    near.append((voter.get('jid') == meta.get('sender_id') and bool(voter.get('jid')),
                                 {'question': ' '.join(str(poll.get('question') or '').split())[:500], 'choice': choice}))
        theirs = [v for same, v in near if same]
        found = theirs[0] if len(theirs) == 1 else near[0][1] if len(near) == 1 else None
        return found if found and found['choice'] else None
