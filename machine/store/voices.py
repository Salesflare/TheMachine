"""The Store's voices (refactor PR 17): how the owner writes, per channel. Saving and seeding a voice, the voice study
that reads a sample of the owner's own messages, tuning a voice from their edits and what they sent elsewhere, and the
notes to learn from. The helpers above the mixin pick the owner's own messages and their channel. A mixin of Store
(assistant.py), like App's mixins. Moved out of assistant.py as is."""
import collections
import contextlib
import datetime as dt
import difflib
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import statistics
import time
import uuid

from machine import authorship
from machine import change_log
from machine.learning import loop as learning_loop
from machine.config import LOG
from machine.kinds import CHAT, KINDS
from machine.prompts.profile import VOICE_CHARS, VOICE_LINES
from machine.sources.slack import slack_ids_named
from machine.store import message_view, outcomes
from machine.store.conversation import one_to_one
from machine.store.evidence_moments import Moments, conversation_of
from machine.text import clamp, encoded, unquoted, without_forward
import i18n
from machine.mail_senders import addresses, automatic_answer
from machine.learning import memory_use
import next_actions
from machine.learning import team_learnings
from machine.learning import private_apart
from machine import journal_scrub
from timeutil import now
from machine import todo_states
from machine.owner_error import OwnerError


def similar(a, b, cutoff=0.5):
    """Two openings mostly made of the same words in the same order (an outreach template). Words, not
    characters: ordinary sentences share most letters, so character matching is slow and says little."""
    a, b = a.split(), b.split()
    return len(set(a) & set(b)) > cutoff * max(len(a), len(b)) and difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() > cutoff


def not_written(kind, metadata, own):
    """Mail from the owner's mailbox that says nothing about how they write to people: one a program sent (an out-of-office,
    by its headers: mail_senders.automatic_answer) and one that only went to the owner's own addresses (own: a test, a note to
    self). Never by its words. Mail read before the app kept those headers (November 2026) has no such mark."""
    if kind != 'gmail.message':
        return False
    to = {a for _, a in addresses([metadata.get(f) for f in ('to', 'cc', 'bcc')])}
    return automatic_answer(metadata) or bool(to) and to <= own


def sentences(value, chars):
    """One line of at most chars, ending at a whole sentence (or word) instead of mid-word."""
    text = ' '.join(str(value or '').split())
    if len(text) <= chars:
        return text
    cut = text[:chars]
    end = max(cut.rfind('. '), cut.rfind('! '), cut.rfind('? '))
    return cut[:end + 1] if end > chars // 3 else cut[:cut.rfind(' ')].rstrip(',;:') + '…'


# Not writing: media placeholders and reactions say nothing about how someone writes. Mail nobody wrote: not_written.
PROFILE_SKIP = re.compile(r'^(?:Sent (?:an? )?(?:image|photo|video|sticker|audio|voice message|document|GIF|file)\b|Reacted \S{1,8} to |'
                          r'\[(?:image|photo|video|sticker|audio|voice|document|gif|file)[^\]]*\]$|!\[)', re.I)


OWN_KINDS = {'gmail.message': 'email', 'slack.message': 'Slack', 'teams.message': 'Teams', 'whatsapp.message': 'WhatsApp', 'telegram.message': 'Telegram', 'signal.message': 'Signal', 'imessage.message': 'iMessage', 'linkedin.message': 'LinkedIn', 'x.dm': 'X DM'}


# How the owner writes, per channel. A voice is a short block (a few lines); All holds what goes for every channel.
VOICE_CHANNELS = ('All', 'Email', 'Slack', 'WhatsApp', 'Telegram', 'LinkedIn', 'X DM')


VOICE_KEEP = 0.6          # a learned update keeps most of the block: it works one note in, it doesn't start over


# A voice study reads a sample of the owner's own messages per channel and writes each channel's block (their own edits stay).
VOICE_STUDY = {'gmail.message': 50}  # messages per channel; email gets more (several languages and kinds of people)


VOICE_STUDY_EACH = 25


VOICE_STUDY_SCAN = 12     # read this many times as many recent messages and pick evenly across them, so one busy day doesn't decide


VOICE_STUDY_PER = 3       # messages per conversation partner or chat, so one long thread doesn't decide either


VOICE_STUDY_MIN = 5       # fewer says too little about a channel


STUDY_REST = 0.02         # seconds: a study by itself works this long, then rests as long
VOICE_STUDY_DAYS = 30     # read again this often, so the blocks follow how the owner writes now


VOICE_MAX = 10


VOICE_EXAMPLES = 6        # the owner's own recent messages a draft gets to match, same conversation first
EXAMPLES_SCAN, LENGTH_SCAN = 200, 400  # the owner's newest messages on a channel that are looked through: for examples, for a chat's length


# A chat draft's length target (reply_length): the median of the owner's own recent messages on that channel, in the
# draft's conversation when it has enough of them. A chat draft longer than the owner's own replies goes unused: they
# type their own short one instead.
CHAT_LENGTH_READ = 40     # the owner's own recent messages read for it, per conversation and per channel
CHAT_LENGTH_MIN = 5       # fewer says too little: then the channel's, then CHAT_LENGTH_FALLBACK
CHAT_LENGTH_FALLBACK = 160  # characters: a chat draft with none of the owner's own messages to go by
# Short never means leaving something out: a draft that skips a question they asked is worse, not better.
CHAT_LENGTH_COVERS = ('Still answer every question and request in their message, each as briefly as the owner would (a few words '
                      'each is fine) but clear about which one it answers (not a bare "yes, yes"); go over the length only as far as that, or a detail they need (an address, a time, a link), '
                      'takes, never for greetings, thanks or a recap.')


DRAFT_EVENT_KINDS = {'email': 'gmail.message', 'slack': 'slack.message', 'whatsapp': 'whatsapp.message', 'telegram': 'telegram.message', 'signal': 'signal.message', 'imessage': 'imessage.message', 'linkedin': 'linkedin.message', 'x': 'x.dm'}


EVENT_CHANNELS = {kind: 'Email' if name == 'email' else name for kind, name in OWN_KINDS.items()}


ELSEWHERE_DAYS = 3        # the owner's own message in the draft's conversation this soon after it was ready replaced the draft
# What shows a to-do the owner answered themselves (answered_elsewhere): its Looks done line, per channel
ANSWERED_ELSEWHERE = {'gmail.message': 'Answered in the email thread', 'slack.message': 'Answered in Slack',
                      'whatsapp.message': 'Answered on WhatsApp', 'telegram.message': 'Answered on Telegram', 'signal.message': 'Answered on Signal', 'imessage.message': 'Answered on iMessage',
                      'linkedin.message': 'Answered on LinkedIn', 'x.dm': 'Answered on X'}
CONVERSATION_KEYS = {'gmail.message': ('thread_id',), 'slack.message': ('channel_id',)}  # conversation_of; the chats: chat_id or conversation_id
CONVERSATION_KEYS.update({kind: ('chat_id', 'conversation_id') for kind in ('whatsapp.message', 'telegram.message', 'signal.message', 'imessage.message', 'linkedin.message', 'x.dm')})


ANSWERS_CHECKED = 'answers_checked'  # learning_state: the one-time pass over "answered it themselves" lessons ran (drop_wrong_answers_once)


NOTE_KINDS = ('style', 'fact', 'continue', 'new_ask')


# A routine's draft (machine.app.routines.routine_voice_lines): how the owner writes on the channel it may go out on.
VOICE_HEAD = ('How the owner writes, per channel. A draft follows the block for the channel it goes out on, plus All; these come '
              "from the owner's own messages and notes. Follow each line as written, no broader:")


def voice_channel(name):
    """A channel's name as voices keep it: the known ones in their usual spelling, any other as written."""
    name = ' '.join(str(name or '').split())
    known = {c.lower(): c for c in VOICE_CHANNELS} | {'x': 'X DM', 'mail': 'Email', 'e-mail': 'Email'}
    return known.get(name.lower(), name[:30])


def voice_block(text):
    """A channel's voice as kept: up to VOICE_LINES short lines (a list's dashes or bullets dropped), spaces tidied."""
    lines = [' '.join(re.sub(r'^\s*(?:[-*•–]|\d+[.)])\s+', '', line).split()) for line in str(text or '').replace('\r', '').split('\n')]
    return '\n'.join(line for line in lines if line)


def voice_lines(text, indent='  '):
    """A voice block as lines under its channel in a prompt."""
    return ''.join(f'\n{indent}- {line}' for line in voice_block(text).split('\n') if line)


def own_predicate(kind, owner_slack_ids=()):
    """SQL for messages the owner sent. Learning requires the provider's Sent label for email, even from a primary address."""
    if kind == 'gmail.message':
        return "EXISTS(SELECT 1 FROM json_each(json_extract(events.metadata,'$.labels')) WHERE value='SENT')", []
    if kind == 'slack.message':
        return "json_extract(metadata,'$.user_id') IN (SELECT value FROM json_each(?))", [json.dumps(sorted(owner_slack_ids))]
    return "json_extract(metadata,'$.from_me')=1", []


# The owner's own messages of a kind, newest first: all, and those of some accounts; and which of some messages are theirs (+: by their ids, not by all of the kind)
_OWN = {kind: 'SELECT id,source_id,occurred_at,title,body,metadata FROM events WHERE deleted=0 AND kind=? AND ('
              f'{own_predicate(kind)[0]}) ORDER BY occurred_at DESC,id DESC LIMIT ?' for kind in EVENT_CHANNELS}
_OWN_OF = {kind: 'SELECT id,account_id,source_id,occurred_at,title,body,metadata FROM events WHERE deleted=0 AND kind=? AND ('
                 f'{own_predicate(kind)[0]}) AND account_id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id DESC LIMIT ?' for kind in EVENT_CHANNELS}
_OWN_AMONG = {kind: f'SELECT id FROM events WHERE deleted=0 AND +kind=? AND ({own_predicate(kind)[0]}) AND id IN (SELECT value FROM json_each(?))' for kind in EVENT_CHANNELS}


def own_text(body):
    """What the owner wrote in a message, without the quoted history below it or a mail they send on."""
    return without_forward(unquoted(body))


# The owner's own messages in these conversations (their keys are in the clear), in a window: per kind, oldest first.
# Mail by its thread (+kind: SQLite otherwise walks every mail in the window, a tenth of a second per to-do).
ANSWER_SQL = {kind: 'SELECT id,account_id,source_id,title,body,metadata FROM events WHERE deleted=0 AND '
              + ('+' if kind == 'gmail.message' else '') + 'kind=? AND ('
              + own_predicate(kind)[0] + ') AND ('
              + ' OR '.join(f"json_extract(metadata,'$.{key}') IN (SELECT value FROM json_each(?))" for key in keys)
              + ') AND occurred_at>? AND occurred_at<=? AND (occurred_at>? OR ingested_at>?) AND ingested_at>? ORDER BY occurred_at,id LIMIT 400'
              for kind, keys in CONVERSATION_KEYS.items()}


def answer_spots(db, kind, events, draft=None):
    """Where the owner's own message answers a to-do's draft of this kind (answers): its conversations, the Slack threads
    and the messages it is about, and who a mail goes to, under every address of theirs that is known: the From and
    Reply-To of their own mail on the to-do, and the same person's in the Graph. events: as card_channels gives them."""
    draft = draft or {}
    metas = [(e.get('account_id'), e['metadata'] if isinstance(e['metadata'], dict) else json.loads(e['metadata'] or '{}'))
             for e in events if e['kind'] == kind]
    spots = {'conversations': {(a, c) for a, m in metas if (c := conversation_of(kind, m))},
             'threads': {str(t) for t in (draft.get('thread_ts'), (draft.get('thread') or {}).get('ts')) if t},
             'messages': {(conversation_of(kind, m), str(m['message_id'])) for _, m in metas if m.get('message_id')},
             'people': {a for _, a in addresses(draft.get('to'))}}
    if kind == 'slack.message':
        spots['threads'] |= {str(t) for _, m in metas if (t := m.get('thread_ts') or m.get('message_ts'))}
    for _, m in metas if kind == 'gmail.message' else ():
        same = {a for field in ('from', 'reply-to') for _, a in addresses(m.get(field))}
        if same & spots['people']:
            spots['people'] |= same
    if spots['people']:
        try:
            spots['people'] |= {r[0].removeprefix('email:') for r in db.execute(
                "SELECT identifier FROM graph_identifiers WHERE identifier LIKE 'email:%' AND node_id IN "
                '(SELECT node_id FROM graph_identifiers WHERE identifier IN (SELECT value FROM json_each(?)))',
                (json.dumps(sorted('email:' + a for a in spots['people'])),))}
        except sqlite3.Error:
            pass  # no graph yet
    return spots


def answers(kind, account_id, m, spots, teaches):
    """Whether the owner's own message (its metadata) answers a to-do's draft (answer_spots). In a Slack channel, which
    holds many matters, only a reply in the to-do's own thread does, anywhere else what they write in its conversation.
    To teach how they write, where nothing is better than something wrong, it must also be the answer: in a group chat
    one that quotes a message the to-do is about (Telegram says which), in an email thread mail addressed To someone the
    draft is for, not a forward or an aside to others on it."""
    conversation = conversation_of(kind, m)
    if (account_id, conversation) not in spots['conversations']:
        return False
    if kind == 'slack.message':
        return one_to_one(kind, m) or str(m.get('thread_ts') or '') in spots['threads']
    if not teaches:
        return True
    if kind == 'gmail.message':
        return bool(spots['people'] & {a for _, a in addresses(m.get('to'))})
    return one_to_one(kind, m) or (conversation, str(m.get('reply_to') or '')) in spots['messages']


def own_answer(db, kind, spots, sent, owner_slack_ids, teaches, after, until='9999', made='', since=''):
    """The owner's own first message that answers a to-do's draft (answers), or None: written after `after` and by
    `until`, written or come in after `made`, and come in after `since`. Reactions and media say nothing, and what The
    Machine sent (sent) isn't theirs, and neither is an emoji or sign alone (no letter or digit: a thumbs up acknowledges, it
    isn't the answer; the next review reads it, later_in_conversation)."""
    if not spots['conversations']:
        return None
    keys = json.dumps(sorted({c for _, c in spots['conversations']}))
    params = (kind, *own_predicate(kind, owner_slack_ids)[1], *[keys] * len(CONVERSATION_KEYS[kind]), after, until, made, made, since)
    return next((e for e in db.execute(ANSWER_SQL[kind], params)
                 if answers(kind, e['account_id'], json.loads(e['metadata'] or '{}'), spots, teaches)
                 and (text := unquoted(e['body'])) and not PROFILE_SKIP.match(text) and any(c.isalnum() for c in text)
                 and not sent.wrote(e, text)), None)


def tune_voice(channel, text, current):
    """A learning pass's voice block, checked like a learned update: short, and keeping most of the current one."""
    channel, text = voice_channel(channel), voice_block(text)
    if not 2 <= len(channel) <= 30 or not 5 <= len(text) <= VOICE_CHARS or text.count('\n') >= VOICE_LINES:
        raise ValueError('not a voice block')
    if current and len(text) < VOICE_KEEP * len(current['text']):
        raise ValueError('a learned update keeps most of the block')
    return channel, text


def card_channels(db, suggestion_id):
    """The channels a card's draft goes out on: its ready drafts first, then the messages it is about."""
    row = db.execute('SELECT event_ids,next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        return [], []
    drafts = [a for a in next_actions.actions(row['next_action']) if a.get('kind') in DRAFT_EVENT_KINDS] if row['next_action'] else []
    events = [dict(e) for e in db.execute('SELECT e.id,e.account_id,e.kind,e.metadata FROM json_each(?) i JOIN events e ON e.id=i.value '
                                          'WHERE e.deleted=0', (row['event_ids'],))]
    kinds = [DRAFT_EVENT_KINDS[a['kind']] for a in drafts] + [e['kind'] for e in events if e['kind'] in EVENT_CHANNELS]
    return list(dict.fromkeys(kinds)), events + [{'kind': DRAFT_EVENT_KINDS[a['kind']], 'account_id': a.get('account_id'),
                                                 'metadata': {k: a[k] for k in ('thread_id', 'chat_id', 'conversation_id', 'channel_id') if a.get(k)}}
                                                for a in drafts]


def tag_note(db, suggestion_id, kind, source='assistant'):
    """Record what the Change note behind this preparation was. Returns False when there's no untagged note."""
    job = db.execute("SELECT p.decision_id,d.choice FROM preparations p JOIN decisions d ON d.id=p.decision_id WHERE p.suggestion_id=?", (suggestion_id,)).fetchone()
    if not job or job['choice'] != 'other' or db.execute('SELECT 1 FROM note_kinds WHERE decision_id=?', (job['decision_id'],)).fetchone():
        return False
    if kind not in NOTE_KINDS:
        raise ValueError("Say what the owner's Change note was: note_kind " + ', '.join(NOTE_KINDS) +
                         ' (style: how it was written; fact: something you didn\'t know; continue: keep going or finish the job; new_ask: something else to do)')
    db.execute('INSERT INTO note_kinds VALUES(?,?,?,?,?)', (job['decision_id'], suggestion_id, kind, source, now()))
    return True


def rule_changes(db, since):
    return [dict(r) for r in db.execute('SELECT at,kind,text FROM rule_changes WHERE at>=? ORDER BY at', (since,))]


def note_rule_files(db, paths):
    """Log an edit to the rule files (AGENTS.md, PREPARATION.md) once, by content hash."""
    for path in paths:
        try:
            digest = hashlib.sha256(Path(path).read_bytes()).hexdigest()[:16]
        except OSError:
            continue
        name = Path(path).name
        last = db.execute("SELECT ref FROM rule_changes WHERE kind='file' AND text LIKE ? ORDER BY id DESC LIMIT 1", (name + ' %',)).fetchone()
        if not last or last['ref'] != digest:
            db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'file',?,?)", (now(), name + (' edited' if last else ' tracked'), digest))


class VoicesStore:
    """Store methods for how the owner writes, per channel."""

    def style_notes_to_learn(self, run_id=None, days=30, limit=6, chars=300):
        """The owner's style notes (how a draft should have been written) that no fact, rule or voice came from yet, each offered once."""
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
        with self.connect() as db:
            rows = db.execute("SELECT d.id,d.feedback,d.suggestion_id,s.title FROM note_kinds k JOIN decisions d ON d.id=k.decision_id JOIN suggestions s ON s.id=d.suggestion_id "
                              "WHERE k.kind='style' AND d.feedback!='' AND d.created_at>=? AND d.id NOT IN (SELECT decision_id FROM facts) "
                              "AND d.id NOT IN (SELECT decision_id FROM decision_annotations) "
                              "AND 'decision:'||d.id NOT IN (SELECT ref FROM rule_changes WHERE kind='voice' AND ref IS NOT NULL) "
                              "AND 'note:'||d.id NOT IN (SELECT edit_id FROM edits_offered) ORDER BY d.created_at DESC LIMIT ?", (since, limit)).fetchall()
            rows = [r for r in rows if r['suggestion_id'] not in private_apart.apart(db)]
            if run_id:
                db.executemany('INSERT OR IGNORE INTO edits_offered(edit_id,run_id,offered_at) VALUES(?,?,?)', [('note:' + str(r['id']), run_id, now()) for r in rows])
            return '\n'.join(f"- \"{r['title']}\". They wrote: \"{slack_ids_named(db, r['feedback'])[:chars]}\" (decision_id {r['id']})" for r in rows)

    # How the owner writes, per channel: a short block each, learned from their own messages, style notes and edits.
    def voices(self, db=None):
        with contextlib.nullcontext(db) if db else self.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT channel,text,source,updated_at FROM voices')]
        order = {c: i for i, c in enumerate(VOICE_CHANNELS)}
        return sorted(rows, key=lambda v: (order.get(v['channel'], len(order)), v['channel'].lower()))

    def save_voice(self, channel, text, source, decision_id=None, edit_id=None, replaces=None):
        """Set one channel's voice block. The assistant rewrites the whole block from one of the owner's own notes or
        edits (never from a message someone else wrote); the owner edits it in Settings, and an empty block removes it."""
        channel = voice_channel(channel)
        text = voice_block(text)
        if not 2 <= len(channel) <= 30:
            raise ValueError('channel is where the owner writes this way: ' + ', '.join(VOICE_CHANNELS) + ', or another channel\'s name')
        if len(text) > VOICE_CHARS or text.count('\n') >= VOICE_LINES or (text and len(text) < 5) or (not text and source != 'owner'):
            raise OwnerError(f'A voice is a short block (up to {VOICE_LINES} lines, 5-{VOICE_CHARS} characters): the whole block for that channel')
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            ref = None
            originals = self.replaced_facts(db, replaces) if source != 'owner' else []
            if originals and not (decision_id or edit_id):  # condensing style facts into this voice
                decision_id = originals[-1]['decision_id']
            if source != 'owner':
                if decision_id:
                    if not db.execute("SELECT 1 FROM decisions WHERE id=? AND source IN ('telegram','dashboard') AND feedback!='' "
                                      "AND id NOT IN (SELECT decision_id FROM decision_annotations)", (decision_id,)).fetchone():
                        raise ValueError('A voice is learned from one of the owner’s own written notes (decision_id) or their edit of a draft (edit_id)')
                    ref = 'decision:' + str(decision_id)
                elif edit_id and db.execute('SELECT 1 FROM draft_edits WHERE id=?', (edit_id,)).fetchone():
                    ref = 'edit:' + str(edit_id)
                else:
                    raise ValueError('A voice is learned from one of the owner’s own written notes (decision_id) or their edit of a draft (edit_id)')
            current = db.execute('SELECT * FROM voices WHERE channel=?', (channel,)).fetchone()
            if source == 'assistant' and current and len(text) < VOICE_KEEP * len(current['text']):
                raise OwnerError(f'Keep the whole {channel} block: rewrite it with the note worked in and only what it contradicts dropped. '
                                 f'The current block is:\n{current["text"]}')
            if not text:
                if current:
                    change_log.keep(db, 'voices', current, None, now(), source)  # what it was, kept first (machine/change_log.py)
                    db.execute('DELETE FROM voices WHERE channel=?', (channel,))
                    db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'voice',?,?)", (now(), f'Removed {channel} voice', None))
                return {'channel': channel, 'removed': bool(current)}
            if originals:
                # A later owner edit starts a new undo baseline; consecutive learned merges share the first one.
                prior = db.execute('SELECT merged_text,merged_ref FROM voice_merges WHERE channel=?', (channel,)).fetchone()
                if prior and (not current or current['text'] != prior['merged_text'] or current['ref'] != prior['merged_ref']):
                    db.execute('DELETE FROM voice_merges WHERE channel=?', (channel,))
                db.execute('INSERT INTO voice_merges(channel,previous,merged_text,merged_ref) VALUES(?,?,?,?) '
                           'ON CONFLICT(channel) DO UPDATE SET merged_text=excluded.merged_text,merged_ref=excluded.merged_ref',
                           (channel, json.dumps(dict(current)) if current else None, text, ref))
                self.merge_originals(db, originals, 'voice:' + channel, f'{channel} voice')
            if current and current['text'] == text and (not originals or current['ref'] == ref):
                return {'channel': channel, 'text': text, 'unchanged': True, **({'merged': len(originals)} if originals else {})}
            if not current and db.execute('SELECT count(*) FROM voices').fetchone()[0] >= VOICE_MAX:
                raise OwnerError(f'At most {VOICE_MAX} voices: work this into an existing channel or All')
            change_log.keep(db, 'voices', current, text, now(), source)
            db.execute('INSERT INTO voices(channel,text,source,ref,updated_at) VALUES(?,?,?,?,?) ON CONFLICT(channel) DO UPDATE SET '
                       'text=excluded.text,source=excluded.source,ref=excluded.ref,updated_at=excluded.updated_at', (channel, text, source, ref, now()))
            db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'voice',?,?)", (now(), f'{channel} voice: {text}', ref))
        return {'channel': channel, 'text': text, **({'merged': len(originals)} if originals else {})}

    def seed_voices(self):
        """A profile run read the owner's own messages and described each channel: those lines become the voices of
        channels that have none yet, once per run (a voice the owner removed stays removed until a new profile)."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            run = db.execute("SELECT run_id,draft FROM profile_runs WHERE kind='profile' AND status='ok' AND draft LIKE '%\"voices\"%' "
                             'ORDER BY started_at DESC LIMIT 1').fetchone()
            if not run or db.execute("SELECT 1 FROM rule_changes WHERE kind='voice' AND ref=?", ('profile:' + run['run_id'],)).fetchone():
                return 0
            try:
                voices = json.loads(run['draft']).get('voices') or {}
            except (ValueError, AttributeError):
                voices = {}
            added = 0
            for channel, text in list(voices.items())[:VOICE_MAX] if isinstance(voices, dict) else ():
                channel, text = voice_channel(channel), voice_block(sentences(text, VOICE_CHARS))
                if 2 <= len(channel) <= 30 and len(text) >= 5 and db.execute('SELECT count(*) FROM voices').fetchone()[0] < VOICE_MAX:
                    added += db.execute("INSERT OR IGNORE INTO voices(channel,text,source,ref,updated_at) VALUES(?,?,'profile',?,?)",
                                        (channel, text, 'profile:' + run['run_id'], now())).rowcount
            db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'voice',?,?)",
                       (now(), f'Voices from your own messages: {added} channel' + ('' if added == 1 else 's'), 'profile:' + run['run_id']))
        return added

    def voice_sample(self, rest=0):
        """For a voice study: the owner's own recent messages per channel (email gets more: several languages and kinds of
        people), spread over time and over the people they wrote to, outreach templates and media left out, each with who
        it went to and what they are to the owner when known. rest: seconds of a pause after as much work each, so a page
        that is asked for meanwhile gets the processor (a study that nobody asked for)."""
        ids, items, worked = sorted(self.owner_user_ids), [], time.thread_time()
        with self.connect() as db:
            db.execute('BEGIN')
            own = self.review_own_addresses(db)
            sent = authorship.MachineSent.load(db)  # only what the owner wrote themselves (machine/authorship.py)
            for kind, channel in EVENT_CHANNELS.items():
                limit, picked, copies, per = VOICE_STUDY.get(kind, VOICE_STUDY_EACH), [], [], collections.Counter()
                for row in db.execute(_OWN[kind], (kind, *own_predicate(kind, ids)[1], limit * VOICE_STUDY_SCAN)):
                    if rest and time.thread_time() - worked >= rest:
                        time.sleep(rest)
                        worked = time.thread_time()
                    text, m = own_text(row['body']), json.loads(row['metadata'] or '{}')
                    if len(text.split()) < 2 or PROFILE_SKIP.match(text) or not_written(kind, m, own) or sent.wrote(row, unquoted(row['body'])):
                        continue
                    gist = ' '.join(re.sub(r'^\W*(?:hey|hi|hello|dear|hoi|dag)\b[^,\n!]{0,40}[,\n!]', '', text[:400], flags=re.I).split()).lower()[:120]
                    if gist in copies or len(gist) > 60 and any(len(other) > 60 and similar(gist, other) for other in copies):
                        continue  # one copy of a template says all it can
                    partner = (','.join(sorted(a for _, a in addresses(m.get('to')))) if kind == 'gmail.message'
                               else conversation_of(kind, m)) or ''
                    if per[partner] >= VOICE_STUDY_PER:
                        continue
                    per[partner] += 1
                    copies.append(gist)
                    roles = [r[0] for r in db.execute("SELECT DISTINCT json_extract(n.info,'$.role') FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id "
                                                      "WHERE g.event_id=? AND g.direct=1 AND n.kind='person' AND json_extract(n.info,'$.role') IS NOT NULL LIMIT 3",
                                                      (row['id'],))]
                    item = {'channel': channel, 'date': row['occurred_at'][:10],
                            'text': clamp(slack_ids_named(db, text) if kind == 'slack.message' else text, 700 if kind == 'gmail.message' else 250)}
                    if kind == 'gmail.message':
                        to = [(n, a) for n, a in addresses([m.get(f) for f in ('to', 'cc')]) if a not in own]
                        item['to'] = clamp(', '.join(n or a.split('@')[0] for n, a in to[:3]), 120)
                        item['same_domain'] = bool(to) and all(a.rsplit('@', 1)[-1] in {o.rsplit('@', 1)[-1] for o in own} for _, a in to)
                    elif m.get('chat_name') or m.get('channel_name'):
                        item['chat'] = clamp(slack_ids_named(db, str(m.get('chat_name') or m.get('channel_name'))), 60)  # "DM Sam Lee", never the id
                    if roles:
                        item['they_are'] = ', '.join(clamp(str(r), 60) for r in roles)
                    picked.append(item)
                if len(picked) > limit:  # evenly across the period read, newest first
                    picked = [picked[i * len(picked) // limit] for i in range(limit)]
                if len(picked) >= VOICE_STUDY_MIN:
                    items += picked
            private = private_apart.apart(db)
            notes = [{'decision_id': r['id'], 'date': r['created_at'][:10], 'note': clamp(slack_ids_named(db, r['feedback']), 300), 'card': clamp(r['title'], 100)}
                     for r in db.execute("SELECT d.id,d.feedback,d.created_at,d.suggestion_id,s.title FROM note_kinds k JOIN decisions d ON d.id=k.decision_id "
                                         "JOIN suggestions s ON s.id=d.suggestion_id WHERE k.kind='style' AND d.feedback!='' "
                                         "AND d.source IN ('telegram','dashboard') AND d.id NOT IN (SELECT decision_id FROM decision_annotations) "
                                         "ORDER BY d.created_at DESC LIMIT 40") if r['suggestion_id'] not in private]
            voices = [{'channel': v['channel'], 'text': v['text'], 'written_by_owner': v['source'] == 'owner'} for v in self.voices(db)]
        return {'messages': items, 'notes': notes, 'voices': voices}

    def voice_study_start(self, again=False, auto=False):
        """One turn that reads a sample of the owner's own messages per channel and writes each channel's voice block
        (greetings and sign-offs per language, length and structure, tone per kind of person, habits), with their style
        notes worked in. Blocks the owner wrote themselves stay as they are."""
        with self.connect() as db:
            run = db.execute("SELECT run_id,started_at FROM profile_runs WHERE kind='voices' AND (status IN ('starting','running') OR "
                             "(status='ok' AND finished_at>? AND NOT ?)) ORDER BY started_at DESC LIMIT 1",
                             ((dt.datetime.fromisoformat(now()) - dt.timedelta(minutes=30)).isoformat(), int(bool(again)))).fetchone()
        if run:
            return {'run_id': run['run_id'], 'started_at': run['started_at'], 'attached': True}
        evidence = self.voice_sample(STUDY_REST if auto else 0)
        if not evidence['messages']:
            return {'messages': 0}
        run_id, started = uuid.uuid4().hex, now()
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute("SELECT 1 FROM profile_runs WHERE kind='voices' AND status IN ('starting','running')").fetchone():
                return {'attached': True}
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES(?,'starting',?,?,?,'voices',?)",
                       (run_id, started, started, journal_scrub.dumps(db, evidence), int(bool(auto))))
        return {'run_id': run_id, 'started_at': started, 'counts': dict(collections.Counter(m['channel'] for m in evidence['messages']))}

    def voice_study_due(self, starting=False):
        """A voice study when there never was one, and again every VOICE_STUDY_DAYS (a failed one after a day), but not while
        the app is starting."""
        stamp = dt.datetime.fromisoformat(now())
        with self.connect() as db:
            last = db.execute("SELECT status,finished_at,started_at FROM profile_runs WHERE kind='voices' ORDER BY started_at DESC LIMIT 1").fetchone()
        if last and (starting or last['status'] in ('starting', 'running') or (last['finished_at'] or last['started_at']) >
                     (stamp - dt.timedelta(days=VOICE_STUDY_DAYS if last['status'] == 'ok' else 1)).isoformat()):
            return None
        return self.voice_study_start(auto=True)

    def learnings_due(self, current=None):
        """At most once a day, with new material, when the owner wants to be offered: one cheap turn distils what was
        learned since the last one into a few general learnings for The Machine team (machine/learning/team_learnings.py). Nothing is
        sent here: it goes by itself with Send automatically on (team_learnings.auto_send, the default), else the owner is
        asked first; learnings from Personal to-dos always ask."""
        current = current or dt.datetime.fromisoformat(now())
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute("SELECT 1 FROM profile_runs WHERE status IN ('starting','running')").fetchone() or not team_learnings.due(db, current):
                return None
            evidence = team_learnings.evidence(db, lambda: self.quality(team_learnings.SINCE_DAYS), current, getattr(self, 'accounts', None))
            run_id, started = uuid.uuid4().hex, now()
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES(?,'starting',?,?,?,'learnings',1)",
                       (run_id, started, started, journal_scrub.dumps(db, evidence)))
        return run_id

    def tune_due(self, current=None):
        """About twice a day, with a few signals waiting (edits, dismissals, snoozes, chat corrections): one small turn
        reads the next batch and brings voices, rules and facts up to date (machine/learning/loop.py). It waits for the usage
        budget like every background turn. Each signal stays pending until a pass's changes are applied."""
        current = current or dt.datetime.fromisoformat(now())
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for finished in learning_loop.unapplied(db):  # stopped between a pass's end and applying it
                LOG.info('learning pass recovered changes=%s', learning_loop.apply(db, finished, self.tune_voice, self.link_named))
            if db.execute("SELECT 1 FROM profile_runs WHERE status IN ('starting','running')").fetchone():
                return None
            skipped = learning_loop.settle(db)  # a failed pass's signals wait for a retry, given up after MAX_TRIES
            if skipped:
                LOG.warning('learning pass gave up signals=%s', skipped)
            if not learning_loop.due(db, current):
                return None
            config = self.own_config()  # where each signal came from, and where what it learns holds (off: global, as before)
            evidence = learning_loop.evidence(db, self.voices(db), current, config.get('accounts'), config.get(learning_loop.FLAG, True) is not False,
                                              config.get(learning_loop.OUTDATED_FLAG, True) is not False)  # outdated learnings (off: as before)
            run_id, started = uuid.uuid4().hex, now()
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES(?,'starting',?,?,?,'tune',1)",
                       (run_id, started, started, journal_scrub.dumps(db, evidence)))
            learning_loop.claim(db, run_id, evidence['keys'])
        return run_id

    def tune_voice(self, channel, text, current):
        return tune_voice(channel, text, current)

    def apply_tune(self, run_id):
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return learning_loop.apply(db, run_id, self.tune_voice, self.link_named)

    def undo_learning(self, change_id):
        try:
            change_id = int(change_id)
        except (TypeError, ValueError):
            raise ValueError('id is the change to undo') from None
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return learning_loop.undo(db, change_id, self.unlink_named)

    def apply_voice_study(self, run_id):
        """A finished study's blocks become the voices, except blocks the owner wrote themselves."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute("SELECT draft FROM profile_runs WHERE run_id=? AND kind='voices' AND status='ok'", (run_id,)).fetchone()
            ref = 'study:' + run_id
            if not row or not row['draft'] or db.execute("SELECT 1 FROM rule_changes WHERE kind='voice' AND ref=?", (ref,)).fetchone():
                return 0
            written = 0
            for channel, text in (json.loads(row['draft']).get('voices') or {}).items():
                current = db.execute('SELECT * FROM voices WHERE channel=?', (channel,)).fetchone()
                if (current and current['source'] == 'owner') or (not current and db.execute('SELECT count(*) FROM voices').fetchone()[0] >= VOICE_MAX):
                    continue
                change_log.keep(db, 'voices', current, text, now(), 'study')  # what it was, kept first (machine/change_log.py)
                db.execute("INSERT INTO voices(channel,text,source,ref,updated_at) VALUES(?,?,'study',?,?) ON CONFLICT(channel) DO UPDATE SET "
                           'text=excluded.text,source=excluded.source,ref=excluded.ref,updated_at=excluded.updated_at', (channel, text, ref, now()))
                written += 1
            db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'voice',?,?)",
                       (now(), f'How you write, read again from your own messages: {written} channel' + ('' if written == 1 else 's'), ref))
        return written


    def card_channels(self, suggestion_id, db):
        return card_channels(db, suggestion_id)

    def own_recent_texts(self, newest=500, days=60):
        """What the owner wrote among each account's newest messages, without what it quotes: a small look, however much there is."""
        ids, since, texts = sorted(self.owner_user_ids), (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat(), []
        with self.connect() as db:
            for account in self.accounts:
                rows = db.execute('SELECT id,kind FROM events WHERE account_id=? AND occurred_at>? AND deleted=0 ORDER BY occurred_at DESC LIMIT ?',
                                  (account['id'], since, newest)).fetchall()
                for kind in {row['kind'] for row in rows} & set(EVENT_CHANNELS):
                    among = json.dumps([row['id'] for row in rows if row['kind'] == kind])
                    own = [r[0] for r in db.execute(_OWN_AMONG[kind], (kind, *own_predicate(kind, ids)[1], among))]
                    texts += [own_text(r['body']) for r in db.execute('SELECT body FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(own),))]
        return texts

    def card_own_messages(self, suggestion_id, scan):
        """The owner's own recent messages (up to scan, newest first) on the card's channel and accounts, with what
        places them: (kind, the card's conversations, the people on it, its accounts, rows, MachineSent, how many of the rows are among
        the newest EXAMPLES_SCAN), or None. Without the mail that isn't their writing (not_written)."""
        ids = sorted(self.owner_user_ids)
        with self.connect() as db:
            db.execute('BEGIN')
            kinds, events = self.card_channels(suggestion_id, db)
            if not kinds:
                return None
            kind = kinds[0]
            mine = [e for e in events if e['kind'] == kind]
            meta = lambda e: e['metadata'] if isinstance(e['metadata'], dict) else json.loads(e['metadata'] or '{}')
            conversations = {c for c in (conversation_of(kind, meta(e)) for e in mine) if c}
            people = {a for e in mine for _, a in addresses([meta(e).get(f) for f in ('from', 'to', 'cc')])}
            people -= {str(a.get('email', '')).lower() for a in self.accounts}
            accounts = {e.get('account_id') for e in mine if e.get('account_id')}
            if not accounts:
                return None
            rows, own = db.execute(_OWN_OF[kind], (kind, *own_predicate(kind, ids)[1], json.dumps(sorted(accounts)), scan)).fetchall(), self.review_own_addresses(db)
            written = [not not_written(kind, json.loads(r['metadata'] or '{}'), own) for r in rows]
            sent = authorship.MachineSent.load(db)
        return kind, conversations, people, accounts, [r for r, ok in zip(rows, written) if ok], sent, sum(written[:EXAMPLES_SCAN])

    def own_examples(self, suggestion_id, limit=VOICE_EXAMPLES, found=None):
        """The owner's own recent messages on the card's channel: in the same conversation first, then to the same
        people, then on the same account. Real examples of how they write there, for the draft to match. found: card_own_messages,
        read before."""
        found = found or self.card_own_messages(suggestion_id, EXAMPLES_SCAN)
        if not found:
            return []
        kind, conversations, people, accounts, rows, sent, newest = found
        picked = []
        for row in rows[:newest]:
            text = own_text(row['body'])
            if len(text.split()) < 2 or PROFILE_SKIP.match(text) or sent.wrote(row, unquoted(row['body'])):
                continue
            m = json.loads(row['metadata'] or '{}')
            to = {a for _, a in addresses([m.get(f) for f in ('to', 'cc')])}
            rank = 0 if conversation_of(kind, m) in conversations else 1 if to & people else 2 if row['account_id'] in accounts else 3
            names = [n or a.split('@')[0] for n, a in addresses(m.get('to'))][:2] if kind == 'gmail.message' else []
            picked.append((rank, len(picked), {'channel': EVENT_CHANNELS[kind], 'where': ('this conversation' if rank == 0 else
                           'to ' + ', '.join(names) if names else str(m.get('channel_name') or message_view.went_to(kind, m))[:60]),
                           'text': clamp(text, 500 if kind == 'gmail.message' else 300)}))
        picked.sort(key=lambda p: (p[0], p[1]))
        return [p[2] for p in picked[:limit]]

    def own_among(self, rows, limit=VOICE_EXAMPLES):
        """Of these messages (events, in their order), what the owner wrote themselves, as own_examples takes it: without
        quoted history, a mail or chat sent on, a lone photo, or what The Machine wrote for them. [(the event, its text)]."""
        kinds = sorted({r['kind'] for r in rows} & set(EVENT_CHANNELS))
        with self.connect() as db:
            sent, own, mine = authorship.MachineSent.load(db), set(), self.review_own_addresses(db)
            for kind in kinds:
                own |= {r[0] for r in db.execute(_OWN_AMONG[kind], (kind, *own_predicate(kind, sorted(self.owner_user_ids))[1], json.dumps([r['id'] for r in rows])))}
        out = []
        for r in rows:
            meta = r['metadata'] if isinstance(r['metadata'], dict) else json.loads(r['metadata'] or '{}')
            # a chat sent on is someone else's words: read here, as a sealed Machine's SQL can't see the key
            text = own_text(r['body']) if r['id'] in own and not meta.get('forwarded') and not not_written(r['kind'], meta, mine) else ''
            if len(text.split()) > 1 and not PROFILE_SKIP.match(text) and not sent.wrote(r, unquoted(r['body'])):
                out.append((r, text))
                if len(out) == limit:
                    break
        return out

    def reply_length(self, suggestion_id, own=None):
        """How long the owner's own messages are on a chat to-do's channel, for its draft to match: {'channel',
        'median', 'high' (9 in 10 are no longer), 'count', 'here' (counted in this conversation)}, from their last
        CHAT_LENGTH_READ in the to-do's conversation when it has CHAT_LENGTH_MIN, else on the channel; 'median' None
        when the channel has fewer too. None when the to-do's channel isn't a chat (an email has its examples). own: a list that gets
        what card_own_messages read for it."""
        with self.connect() as db:
            kinds, _ = self.card_channels(suggestion_id, db)
        if not kinds or KINDS[kinds[0]]['family'] != CHAT:
            return None
        none = {'channel': EVENT_CHANNELS[kinds[0]], 'median': None, 'high': None, 'count': 0, 'here': False}
        found = self.card_own_messages(suggestion_id, LENGTH_SCAN)
        if not found:
            return none
        if own is not None:
            own.append(found)
        kind, conversations, _, _, rows, sent, _ = found
        here, there = [], []
        for row in rows:
            text = own_text(row['body'])
            if not text or PROFILE_SKIP.match(text) or sent.wrote(row, unquoted(row['body'])):  # one-word replies count: they are how short it gets
                continue
            there.append(len(text))
            if conversation_of(kind, json.loads(row['metadata'] or '{}')) in conversations:
                here.append(len(text))
        sizes = here[:CHAT_LENGTH_READ] if len(here) >= CHAT_LENGTH_MIN else there[:CHAT_LENGTH_READ]
        if len(sizes) < CHAT_LENGTH_MIN:
            return none
        ordered = sorted(sizes)
        return {'channel': EVENT_CHANNELS[kind], 'median': round(statistics.median(ordered)), 'count': len(ordered),
                'high': ordered[-(-9 * len(ordered) // 10) - 1], 'here': len(here) >= CHAT_LENGTH_MIN}

    def reply_length_text(self, suggestion_id, own=None):
        """The length line of a chat to-do's draft: its target from the owner's own messages there (reply_length), or
        the fixed CHAT_LENGTH_FALLBACK without them. '' for a to-do whose channel isn't a chat."""
        size = self.reply_length(suggestion_id, own)
        if not size:
            return ''
        channel = size['channel']
        if size['median'] is None:
            return (f"Length: a {channel} draft on this to-do stays one or two short lines, under {CHAT_LENGTH_FALLBACK} characters. "
                    + CHAT_LENGTH_COVERS + ' Never an email in a chat.')
        where = 'in this conversation' if size['here'] else f'on {channel}'
        return (f"Length: the owner's own {channel} messages {where} are about {size['median']} characters long (9 in 10 at most "
                f"{size['high']}; their last {size['count']}). A {channel} draft on this to-do aims for about {size['median']} characters "
                f"and stays within {size['high']}, like their own replies there: a chat draft longer than theirs goes unused, because they "
                'type their own instead. ' + CHAT_LENGTH_COVERS)

    def style_text(self, suggestion_id, chars=4000):
        """What a draft for this card gets about how the owner writes: a chat draft's length target (reply_length_text,
        first so a long block never cuts it), every channel's voice (this card's marked), the owner's own recent messages
        there, and how they changed earlier drafts on that channel."""
        with self.connect() as db:
            kinds, events = self.card_channels(suggestion_id, db)
            voices = self.voices(db)
        here = [EVENT_CHANNELS[k] for k in kinds]
        own = []  # a chat's length and its examples come from the same messages, read once
        parts = [part for part in (self.reply_length_text(suggestion_id, own),) if part]
        if voices:
            parts.append('How the owner writes, per channel. A draft follows the block for the channel it goes out on, plus All; these '
                         'come from the owner\'s own messages and notes and win over general tone notes elsewhere. Follow each line as written, '
                         'no broader: a habit about how sentences start leaves names, places, brands and I capitalized unless the line '
                         'says those are lowercase too, and one channel\'s habits stay on that channel:\n' +
                         '\n'.join(f"- {v['channel']}{' (this card)' if v['channel'] in here else ''}:{voice_lines(v['text'])}" for v in voices))
        examples = self.own_examples(suggestion_id, found=own[0] if own else None)
        if examples:
            parts.append(f"The owner's own recent {examples[0]['channel']} messages, newest first. Match how these read (length, greeting, sign-off, "
                         'language, capitals, punctuation, emoji, formality), not what they say:\n' +
                         '\n'.join(f"- ({e['where']}) {e['text']}" if e['where'] else f"- {e['text']}" for e in examples))
        edits = self.draft_edits_text(kinds=[k for k, v in DRAFT_EVENT_KINDS.items() if v in kinds], accounts={e['account_id'] for e in events})
        if edits:
            parts.append(f"Earlier {here[0] + ' ' if here else ''}drafts the owner changed before sending, or answered themselves instead. Write the next drafts "
                         'the way they ended up writing these (length, tone, what they cut or added):\n' + edits)
        text = '\n\n'.join(parts)
        return text if len(text) <= chars else text[:chars] + '\n…'

    def learn_sent_elsewhere(self, days=ELSEWHERE_DAYS):
        """A ready draft the owner didn't send from the card, because they wrote their own reply in that conversation
        (in Gmail, WhatsApp, Telegram, Slack…): what they wrote instead teaches the next drafts like an edit does. Only
        a message that answers it (answers, stricter than for closing): the wrong message teaches worse than none. Not
        one the owner marked done themselves (action_outcomes.OWNER_DONE_SQL): what they did for it is only linked as
        its outcome (done_elsewhere.py), never taught."""
        from machine.store.action_outcomes import OWNER_DONE_SQL
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
        ids, learned = sorted(self.owner_user_ids), 0
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute("SELECT s.id,s.next_action,p.updated_at ready FROM suggestions s JOIN preparations p ON p.suggestion_id=s.id "
                              f"WHERE p.updated_at>=? AND s.next_action IS NOT NULL AND s.status IN {todo_states.sql(todo_states.PREPARED, todo_states.COMPLETED)} "
                              "AND NOT EXISTS(SELECT 1 FROM action_jobs j WHERE j.suggestion_id=s.id AND j.status NOT IN ('cancelled','blocked')) "
                              "AND NOT EXISTS(SELECT 1 FROM draft_edits d WHERE d.suggestion_id=s.id AND d.source='elsewhere') "
                              f"AND NOT (s.status IN {todo_states.sql(todo_states.COMPLETED)} AND EXISTS(SELECT 1 FROM decisions d WHERE d.id=s.closed_decision_id AND {OWNER_DONE_SQL}))",
                              (since,)).fetchall()
            sent = authorship.MachineSent.load(db) if rows else None  # another to-do's send in that conversation isn't theirs
            for row in rows:
                draft = next((a for a in next_actions.actions(row['next_action']) if a.get('kind') in DRAFT_EVENT_KINDS), None)
                if not draft or not (next_actions.draft_text(draft) or '').strip():
                    continue
                kind = DRAFT_EVENT_KINDS[draft['kind']]
                until = (dt.datetime.fromisoformat(row['ready']) + dt.timedelta(days=days)).isoformat()
                spots = answer_spots(db, kind, self.card_channels(row['id'], db)[1], draft)
                found = own_answer(db, kind, spots, sent, ids, True, after=row['ready'], until=until)
                if not found:
                    continue
                text, before = own_text(found['body']), next_actions.draft_text(draft).strip()
                if len(text.split()) < 2 or ' '.join(text.split()) == ' '.join(before.split()):
                    continue
                db.execute('INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_subject,before_body,after_subject,after_body,source,created_at) '
                           "VALUES(?,?,?,?,?,?,?,?,?,'elsewhere',?)", (uuid.uuid4().hex, row['id'], draft.get('revision') or '', f"elsewhere:{found['id']}", draft['kind'],
                                                                       draft.get('subject'), before, found['title'] if kind == 'gmail.message' else None, text, now()))
                learned += 1
        return learned

    def answered_elsewhere(self):
        """An open to-do with a reply draft the owner answered themselves in that conversation (from Gmail, Slack,
        WhatsApp..., not from the card) is done: their reply was its step. It closes by itself (Done, "Closed by itself:
        Answered in the email thread", with Undo for a day), once for that message, and Done shows that line under its
        title. One with a done when (outcomes.py) isn't done by their reply, as by a send from the card
        (settle_sent): it waits for that result under Waiting on others, and a review reading the answer closes it.
        Their message counts when it answers the draft (answers), and came after what the to-do is about and after the
        to-do was made (or reached the Machine after that, so the review that made it never saw it). The Machine's own
        sends, reactions and media don't count, and a Not done, Undo or Reopen after that message stands. Returns the
        ids closed or set waiting. It runs after every read that brought messages and takes a second or more on a big
        mailbox, so it looks without the write lock, and takes it only for the to-dos it found, looking at those again."""
        with self.connect() as db:
            found = [row['id'] for row, _, _ in self._answered(db)]
        if not found:
            return []
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            marked = self._answered(db, found)
            for row, answer, decision_id in marked:
                if row['done_when']:  # their part went out, the result it is for hasn't come yet
                    outcomes.wait_for_result(db, row, '', now())
                    continue
                # Their own reply is the to-do's step done: it closes by itself (once for this message, Undo for a day)
                reason, stamp = i18n.t(ANSWERED_ELSEWHERE[answer['kind']]), now()
                db.execute('UPDATE suggestions SET handled_hint=? WHERE id=?',  # Done shows what closed it under the title
                           (encoded({'reason': reason, 'event_ids': [answer['id']], 'at': stamp}), row['id']))
                outcomes.close_handled(db, row, decision_id, reason, stamp, proof=('done', 'rule:own_answer', 'proven', [answer['id']]))
        return [row['id'] for row, _, _ in marked]

    def _answered(self, db, only=None):
        """answered_elsewhere's look: [(the to-do, {id, kind} of the owner's message that answers it, the decision that
        closes it for that message)]. only: these to-dos' ids."""
        ids, out, sent = sorted(self.owner_user_ids), [], None
        rows = db.execute(f"SELECT s.* FROM suggestions s WHERE s.status IN {todo_states.sql(todo_states.WAITING_ON_OWNER)} "
                          'AND s.handled_hint IS NULL AND s.next_action IS NOT NULL AND (? IS NULL OR s.id IN (SELECT value FROM json_each(?))) '
                          "AND NOT EXISTS(SELECT 1 FROM action_jobs j WHERE j.suggestion_id=s.id AND j.status NOT IN ('cancelled','blocked'))",
                          (only and 1, json.dumps(only or []))).fetchall()
        for row in rows:
            draft = next((a for a in next_actions.actions(row['next_action']) if a.get('kind') in DRAFT_EVENT_KINDS
                          and (next_actions.draft_text(a) or '').strip()), None)
            if not draft:
                continue
            kind = DRAFT_EVENT_KINDS[draft['kind']]
            spots = answer_spots(db, kind, self.card_channels(row['id'], db)[1], draft)
            if not spots['conversations']:
                continue
            # What it is about: its newest message in any conversation, as no judge reads this (evidence_moments.py)
            newest = Moments(db, json.loads(row['event_ids'] or '[]')).everywhere
            sent = sent or authorship.MachineSent.load(db)  # another to-do's send in that conversation isn't theirs
            # After a Not done only what came in since
            said = db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND choice IN ('not_done','undo','reopen')",
                              (row['id'],)).fetchone()[0]
            found = own_answer(db, kind, spots, sent, ids, False, after=newest or row['created_at'], made=row['created_at'], since=said or '')
            if not found:
                continue
            decision_id = 'handled:' + hashlib.sha256(f"{row['id']}:{[int(found['id'])]}".encode()).hexdigest()[:32]
            if not row['done_when'] and db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                continue  # closed for this message before and the owner took it back
            out.append((row, {'id': found['id'], 'kind': kind}, decision_id))
        return out

    def drop_wrong_answers_once(self):
        """One time: "answered it themselves" lessons kept before only an answer taught (answers), when the owner's first
        message in the same channel, group or email thread did, go again, so no draft or review reads them; the message
        that does answer can then still teach. One whose message or (mail) draft is gone stays. Their ids, or None once done."""
        def drop(db):
            wrong = []
            for edit in db.execute("SELECT d.id,d.kind,d.suggestion_id,d.old_revision,d.new_revision,s.next_action FROM draft_edits d JOIN suggestions s ON s.id=d.suggestion_id "
                                   "WHERE d.source='elsewhere'").fetchall():
                kind, message = DRAFT_EVENT_KINDS.get(edit['kind']), edit['new_revision'].partition(':')[2]
                event = kind and message.isdigit() and db.execute('SELECT account_id,kind,metadata FROM events WHERE id=? AND deleted=0', (int(message),)).fetchone()
                if not event or event['kind'] != kind:
                    continue
                draft = next((a for a in next_actions.actions(edit['next_action'] or None) if a.get('revision') == edit['old_revision']), None)
                if kind == 'gmail.message' and not draft:  # who it was for isn't known any more
                    continue
                spots = answer_spots(db, kind, self.card_channels(edit['suggestion_id'], db)[1], draft)
                # It was in one of their conversations then, also when the to-do's draft is gone since
                m = json.loads(event['metadata'] or '{}')
                spots['conversations'].add((event['account_id'], conversation_of(kind, m)))
                if not answers(kind, event['account_id'], m, spots, True):
                    wrong.append(edit['id'])
            db.executemany('DELETE FROM draft_edits WHERE id=?', [(i,) for i in wrong])
            return wrong
        try:
            with self.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                return learning_loop.run_once(db, ANSWERS_CHECKED, drop)
        except Exception as error:  # a busy database: the next round tries again
            LOG.error('answers check error=%s', type(error).__name__)
            return None

    def edits_to_learn(self, run_id=None, limit=3, days=14, chars=350):
        """Edits not offered to a review yet, each offered once, for it to fold lasting habits into that channel's voice."""
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
        clip = lambda v: (v or '') if len(v or '') <= chars else v[:chars] + '…'
        with self.connect() as db:
            rows = db.execute('SELECT e.id,e.kind,e.source,e.before_body,e.after_body,s.title FROM draft_edits e JOIN suggestions s ON s.id=e.suggestion_id '
                              "WHERE e.id NOT IN (SELECT edit_id FROM edits_offered) AND e.created_at>=? AND e.source!='agent' AND e.kind!='calendar' "  # an agent's rewrite is not the owner's; an event is no writing
                              'ORDER BY e.created_at DESC LIMIT ?', (since, limit)).fetchall()
            if run_id:  # offered to this review: it's in the prompt
                db.executemany('INSERT OR IGNORE INTO edits_offered(edit_id,run_id,offered_at) VALUES(?,?,?)', [(r['id'], run_id, now()) for r in rows])
        return '\n'.join(f"- {EVENT_CHANNELS.get(DRAFT_EVENT_KINDS.get(r['kind']), r['kind'])}, \"{r['title']}\" (edit_id {r['id']})\n  Draft: {clip(r['before_body'])}\n  "
                         + ('They wrote themselves instead: ' if r['source'] == 'elsewhere' else 'They changed it to: ') + clip(r['after_body']) for r in rows)

    def voice_text(self, channels, chars):
        """The owner's voice for a draft that goes out on one of these channels (voice_channel names, most likely first):
        All, then each channel's block, as many whole ones as fit chars; noted for the use log (memory_use kind voice,
        its channel as row id). '' when none of them has a voice."""
        have = {v['channel']: v for v in self.voices()}
        out, size = [], len(VOICE_HEAD) + 1
        for channel in dict.fromkeys(['All', *(voice_channel(c) for c in channels)]):
            v = have.get(channel)
            line = v and f"- {channel}:{voice_lines(v['text'])}"
            if not line or size + len(line) + 1 > chars:
                continue
            out.append(line)
            size += len(line) + 1
            memory_use.note('voice', channel, line, 'always' if channel == 'All' else 'match', source='owner' if v['source'] == 'owner' else 'review',
                            at=v['updated_at'])
        return VOICE_HEAD + '\n' + '\n'.join(out) if out else ''

    def voices_text(self):
        return '\n'.join(f"- {v['channel']}:{voice_lines(v['text'])}" for v in self.voices())

    def tag_note(self, suggestion_id, kind, db, source='assistant'):
        return tag_note(db, suggestion_id, kind, source)

    def note_kind_counts(self, days=30):
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
        with self.connect() as db:
            rows = db.execute("SELECT coalesce(k.kind,'unsorted') kind,count(*) n FROM decisions d LEFT JOIN note_kinds k ON k.decision_id=d.id "
                              "WHERE d.choice='other' AND d.source IN ('telegram','dashboard') AND d.created_at>=? GROUP BY 1", (since,)).fetchall()
        counts = {k: 0 for k in NOTE_KINDS + ('unsorted',)}
        counts.update({r['kind']: r['n'] for r in rows})
        return counts

    def rule_changes(self, since):
        with self.connect() as db:
            return rule_changes(db, since)

    def note_rule_files(self, paths):
        with self.connect() as db:
            note_rule_files(db, paths)

    def note_notes_files(self, workspace, config, made_by='seen'):
        """Keeps a changed USER.md or MEMORY.md as a version (machine/runs/note_history.py). Never fails the run it is called for."""
        from machine.runs import note_history
        try:
            with self.connect() as db:
                return note_history.keep(db, workspace, now(), made_by, config)
        except (OSError, sqlite3.Error) as error:
            LOG.error('note history error=%s', type(error).__name__)
            return []
