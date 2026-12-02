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
import uuid

import authorship
import change_log
import learning_loop
from machine.config import LOG
from machine.kinds import CHAT, KINDS
from machine.prompts.profile import VOICE_CHARS, VOICE_LINES
from machine.sources.slack import slack_ids_named
from machine.store import action_outcomes, message_view, outcomes
from machine.store.conversation import one_to_one
from machine.store.evidence_moments import Moments, conversation_of
from machine.text import clamp, encoded, unquoted, without_forward
import i18n
from mail_senders import addresses
import memory_use
import next_actions
import team_learnings
import journal_scrub
from timeutil import now
from machine import todo_states
from machine.owner_error import OwnerError


def similar(a, b, cutoff=0.5):
    """Two openings mostly made of the same words in the same order (an outreach template). Words, not
    characters: ordinary sentences share most letters, so character matching is slow and says little."""
    a, b = a.split(), b.split()
    return len(set(a) & set(b)) > cutoff * max(len(a), len(b)) and difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() > cutoff


def sentences(value, chars):
    """One line of at most chars, ending at a whole sentence (or word) instead of mid-word."""
    text = ' '.join(str(value or '').split())
    if len(text) <= chars:
        return text
    cut = text[:chars]
    end = max(cut.rfind('. '), cut.rfind('! '), cut.rfind('? '))
    return cut[:end + 1] if end > chars // 3 else cut[:cut.rfind(' ')].rstrip(',;:') + '…'


# Not writing: media placeholders, reactions and automated mail say nothing about how someone writes.
PROFILE_SKIP = re.compile(r'^(?:Sent (?:an? )?(?:image|photo|video|sticker|audio|voice message|document|GIF|file)\b|Reacted \S{1,8} to |'
                          r'\[(?:image|photo|video|sticker|audio|voice|document|gif|file)[^\]]*\]$|!\[)', re.I)


OWN_KINDS = {'gmail.message': 'email', 'slack.message': 'Slack', 'teams.message': 'Teams', 'whatsapp.message': 'WhatsApp', 'telegram.message': 'Telegram', 'signal.message': 'Signal', 'linkedin.message': 'LinkedIn', 'x.dm': 'X DM'}


# How the owner writes, per channel. A voice is a short block (a few lines); All holds what goes for every channel.
VOICE_CHANNELS = ('All', 'Email', 'Slack', 'WhatsApp', 'Telegram', 'LinkedIn', 'X DM')


VOICE_KEEP = 0.6          # a learned update keeps most of the block: it works one note in, it doesn't start over


# A voice study reads a sample of the owner's own messages per channel and writes each channel's block (their own edits stay).
VOICE_STUDY = {'gmail.message': 50}  # messages per channel; email gets more (several languages and kinds of people)


VOICE_STUDY_EACH = 25


VOICE_STUDY_SCAN = 12     # read this many times as many recent messages and pick evenly across them, so one busy day doesn't decide


VOICE_STUDY_PER = 3       # messages per conversation partner or chat, so one long thread doesn't decide either


VOICE_STUDY_MIN = 5       # fewer says too little about a channel


VOICE_STUDY_DAYS = 30     # read again this often, so the blocks follow how the owner writes now


VOICE_MAX = 10


VOICE_EXAMPLES = 6        # the owner's own recent messages a draft gets to match, same conversation first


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


DRAFT_EVENT_KINDS = {'email': 'gmail.message', 'slack': 'slack.message', 'whatsapp': 'whatsapp.message', 'telegram': 'telegram.message', 'signal': 'signal.message', 'linkedin': 'linkedin.message', 'x': 'x.dm'}


EVENT_CHANNELS = {kind: 'Email' if name == 'email' else name for kind, name in OWN_KINDS.items()}


# The owner's own message in the draft's conversation this soon after it was ready replaced the draft: for a to-do still
# open, or one that closed by itself (answered_elsewhere). One the owner marked done goes by DONE_WINDOW_HOURS instead.
ELSEWHERE_DAYS = 3
# After Mark done: what the owner did elsewhere within this many hours of the tap (either side of it, as syncs lag) is
# linked to the to-do as its outcome (done_elsewhere), while it comes in during the hours after the tap
DONE_WINDOW_HOURS = 24
DONE_LATE_HOURS = 2  # still looked at this long after the window: a message written at 23:50 that syncs at 24:10 counts
DONE_ROWS = 60  # to-dos looked at per pass, newest Mark done first, after the ones with nothing new are skipped
# A decision row that is the owner's own Mark done: their tap anywhere (decision_rows), or a row from before actor was kept
OWNER_DONE_SQL = ("d.choice='complete' AND (d.actor='owner' OR (d.actor IS NULL AND d.source IN ('dashboard','telegram','voice')))")
# What shows a to-do the owner answered themselves (answered_elsewhere): its Looks done line, per channel
ANSWERED_ELSEWHERE = {'gmail.message': 'Answered in the email thread', 'slack.message': 'Answered in Slack',
                      'whatsapp.message': 'Answered on WhatsApp', 'telegram.message': 'Answered on Telegram', 'signal.message': 'Answered on Signal',
                      'linkedin.message': 'Answered on LinkedIn', 'x.dm': 'Answered on X'}
CONVERSATION_KEYS = {'gmail.message': ('thread_id',), 'slack.message': ('channel_id',)}  # conversation_of; the chats: chat_id or conversation_id
CONVERSATION_KEYS.update({kind: ('chat_id', 'conversation_id') for kind in ('whatsapp.message', 'telegram.message', 'signal.message', 'linkedin.message', 'x.dm')})


ANSWERS_CHECKED = 'answers_checked'  # learning_state: the one-time pass over "answered it themselves" lessons ran (drop_wrong_answers_once)


NOTE_KINDS = ('style', 'fact', 'continue', 'new_ask')


# A routine's draft (routines_app.routine_voice_lines): how the owner writes on the channel it may go out on.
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
    """SQL for "the owner wrote this" on one kind of message, with its parameters (same rule as own_message)."""
    if kind == 'gmail.message':
        return "EXISTS(SELECT 1 FROM json_each(json_extract(events.metadata,'$.labels')) WHERE value='SENT')", []
    if kind == 'slack.message':
        return "json_extract(metadata,'$.user_id') IN (SELECT value FROM json_each(?))", [json.dumps(sorted(owner_slack_ids))]
    return "json_extract(metadata,'$.from_me')=1", []


def own_text(body):
    """What the owner wrote in a message, without the quoted history below it or a mail they send on."""
    return without_forward(unquoted(body))


# The owner's own messages in these conversations (their keys are in the clear), in a window: per kind, oldest first.
ANSWER_SQL = {kind: 'SELECT id,account_id,source_id,title,body,metadata FROM events WHERE deleted=0 AND kind=? AND ('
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
    Machine sent (sent) isn't theirs."""
    if not spots['conversations']:
        return None
    keys = json.dumps(sorted({c for _, c in spots['conversations']}))
    params = (kind, *own_predicate(kind, owner_slack_ids)[1], *[keys] * len(CONVERSATION_KEYS[kind]), after, until, made, made, since)
    return next((e for e in db.execute(ANSWER_SQL[kind], params)
                 if answers(kind, e['account_id'], json.loads(e['metadata'] or '{}'), spots, teaches)
                 and (text := unquoted(e['body'])) and not PROFILE_SKIP.match(text) and not sent.wrote(e, text)), None)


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


def done_draft(row):
    """A to-do's ready draft (its next_action), or None."""
    return next((a for a in next_actions.actions(row['next_action']) if a.get('kind') in DRAFT_EVENT_KINDS
                 and (next_actions.draft_text(a) or '').strip()), None) if row['next_action'] else None


def elsewhere_edit(db, suggestion_id, draft, kind, found):
    """What the owner wrote themselves (found: their message of this kind) instead of a to-do's draft, kept as a lesson
    for the next drafts (draft_edits 'elsewhere'). Its id; None when it says too little or the same as the draft."""
    text, before = own_text(found['body']), next_actions.draft_text(draft).strip()
    if len(text.split()) < 2 or ' '.join(text.split()) == ' '.join(before.split()):
        return None
    edit_id = uuid.uuid4().hex
    db.execute('INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_subject,before_body,after_subject,after_body,source,created_at) '
               "VALUES(?,?,?,?,?,?,?,?,?,'elsewhere',?)", (edit_id, suggestion_id, draft.get('revision') or '', f"elsewhere:{found['id']}", draft['kind'],
                                                           draft.get('subject'), before, found['title'] if kind == 'gmail.message' else None, text, now()))
    return edit_id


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
            rows = db.execute("SELECT d.id,d.feedback,s.title FROM note_kinds k JOIN decisions d ON d.id=k.decision_id JOIN suggestions s ON s.id=d.suggestion_id "
                              "WHERE k.kind='style' AND d.feedback!='' AND d.created_at>=? AND d.id NOT IN (SELECT decision_id FROM facts) "
                              "AND d.id NOT IN (SELECT decision_id FROM decision_annotations) "
                              "AND 'decision:'||d.id NOT IN (SELECT ref FROM rule_changes WHERE kind='voice' AND ref IS NOT NULL) "
                              "AND 'note:'||d.id NOT IN (SELECT edit_id FROM edits_offered) ORDER BY d.created_at DESC LIMIT ?", (since, limit)).fetchall()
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
                    change_log.keep(db, 'voices', current, None, now(), source)  # what it was, kept first (change_log.py)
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

    def voice_sample(self):
        """For a voice study: the owner's own recent messages per channel (email gets more: several languages and kinds of
        people), spread over time and over the people they wrote to, outreach templates and media left out, each with who
        it went to and what they are to the owner when known."""
        ids, items = sorted(self.owner_user_ids), []
        own = {str(a.get('email', '')).lower() for a in self.accounts}
        with self.connect() as db:
            db.execute('BEGIN')
            sent = authorship.MachineSent.load(db)  # only what the owner wrote themselves (authorship.py)
            for kind, channel in EVENT_CHANNELS.items():
                limit, picked, copies, per = VOICE_STUDY.get(kind, VOICE_STUDY_EACH), [], [], collections.Counter()
                predicate, params = own_predicate(kind, ids)
                for row in db.execute(f'SELECT id,source_id,occurred_at,title,body,metadata FROM events WHERE deleted=0 AND kind=? AND ({predicate}) '
                                      'ORDER BY occurred_at DESC,id DESC LIMIT ?', (kind, *params, limit * VOICE_STUDY_SCAN)):
                    text = own_text(row['body'])
                    if len(text.split()) < 2 or PROFILE_SKIP.match(text) or sent.wrote(row, unquoted(row['body'])):
                        continue
                    gist = ' '.join(re.sub(r'^\W*(?:hey|hi|hello|dear|hoi|dag)\b[^,\n!]{0,40}[,\n!]', '', text[:400], flags=re.I).split()).lower()[:120]
                    if sum(gist == other or (len(gist) > 60 and len(other) > 60 and similar(gist, other)) for other in copies) >= 1:
                        continue  # one copy of a template says all it can
                    m = json.loads(row['metadata'] or '{}')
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
            notes = [{'decision_id': r['id'], 'date': r['created_at'][:10], 'note': clamp(slack_ids_named(db, r['feedback']), 300), 'card': clamp(r['title'], 100)}
                     for r in db.execute("SELECT d.id,d.feedback,d.created_at,s.title FROM note_kinds k JOIN decisions d ON d.id=k.decision_id "
                                         "JOIN suggestions s ON s.id=d.suggestion_id WHERE k.kind='style' AND d.feedback!='' "
                                         "AND d.source IN ('telegram','dashboard') AND d.id NOT IN (SELECT decision_id FROM decision_annotations) "
                                         "ORDER BY d.created_at DESC LIMIT 40")]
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
        evidence = self.voice_sample()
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

    def voice_study_due(self):
        """A voice study when there never was one, and again every VOICE_STUDY_DAYS (a failed one after a day)."""
        stamp = dt.datetime.fromisoformat(now())
        with self.connect() as db:
            last = db.execute("SELECT status,finished_at,started_at FROM profile_runs WHERE kind='voices' ORDER BY started_at DESC LIMIT 1").fetchone()
        if last and (last['status'] in ('starting', 'running') or (last['finished_at'] or last['started_at']) >
                     (stamp - dt.timedelta(days=VOICE_STUDY_DAYS if last['status'] == 'ok' else 1)).isoformat()):
            return None
        return self.voice_study_start(auto=True)

    def learnings_due(self, current=None):
        """At most once a day, with new material, when the owner wants to be offered: one cheap turn distils what was
        learned since the last one into a few general learnings for The Machine team (team_learnings.py). Nothing is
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
        reads the next batch and brings voices, rules and facts up to date (learning_loop.py). It waits for the usage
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
                change_log.keep(db, 'voices', current, text, now(), 'study')  # what it was, kept first (change_log.py)
                db.execute("INSERT INTO voices(channel,text,source,ref,updated_at) VALUES(?,?,'study',?,?) ON CONFLICT(channel) DO UPDATE SET "
                           'text=excluded.text,source=excluded.source,ref=excluded.ref,updated_at=excluded.updated_at', (channel, text, ref, now()))
                written += 1
            db.execute("INSERT INTO rule_changes(at,kind,text,ref) VALUES(?,'voice',?,?)",
                       (now(), f'How you write, read again from your own messages: {written} channel' + ('' if written == 1 else 's'), ref))
        return written


    def card_channels(self, suggestion_id, db):
        return card_channels(db, suggestion_id)

    def card_own_messages(self, suggestion_id, scan):
        """The owner's own recent messages (up to scan, newest first) on the card's channel and accounts, with what
        places them: (kind, the card's conversations, the people on it, its accounts, rows, MachineSent), or None."""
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
            predicate, params = own_predicate(kind, ids)
            rows = db.execute(f'SELECT id,account_id,source_id,occurred_at,title,body,metadata FROM events WHERE deleted=0 AND kind=? AND ({predicate}) '
                              f'AND account_id IN ({",".join("?" for _ in accounts)}) '
                              'ORDER BY occurred_at DESC,id DESC LIMIT ?', (kind, *params, *sorted(accounts), scan)).fetchall()
            sent = authorship.MachineSent.load(db)
        return kind, conversations, people, accounts, rows, sent

    def own_examples(self, suggestion_id, limit=VOICE_EXAMPLES, scan=200):
        """The owner's own recent messages on the card's channel: in the same conversation first, then to the same
        people, then on the same account. Real examples of how they write there, for the draft to match."""
        found = self.card_own_messages(suggestion_id, scan)
        if not found:
            return []
        kind, conversations, people, accounts, rows, sent = found
        picked = []
        for row in rows:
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

    def reply_length(self, suggestion_id, scan=400):
        """How long the owner's own messages are on a chat to-do's channel, for its draft to match: {'channel',
        'median', 'high' (9 in 10 are no longer), 'count', 'here' (counted in this conversation)}, from their last
        CHAT_LENGTH_READ in the to-do's conversation when it has CHAT_LENGTH_MIN, else on the channel; 'median' None
        when the channel has fewer too. None when the to-do's channel isn't a chat (an email has its examples)."""
        with self.connect() as db:
            kinds, _ = self.card_channels(suggestion_id, db)
        if not kinds or KINDS[kinds[0]]['family'] != CHAT:
            return None
        none = {'channel': EVENT_CHANNELS[kinds[0]], 'median': None, 'high': None, 'count': 0, 'here': False}
        found = self.card_own_messages(suggestion_id, scan)
        if not found:
            return none
        kind, conversations, _, _, rows, sent = found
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

    def reply_length_text(self, suggestion_id):
        """The length line of a chat to-do's draft: its target from the owner's own messages there (reply_length), or
        the fixed CHAT_LENGTH_FALLBACK without them. '' for a to-do whose channel isn't a chat."""
        size = self.reply_length(suggestion_id)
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
        parts = [part for part in (self.reply_length_text(suggestion_id),) if part]
        if voices:
            parts.append('How the owner writes, per channel. A draft follows the block for the channel it goes out on, plus All; these '
                         'come from the owner\'s own messages and notes and win over general tone notes elsewhere. Follow each line as written, '
                         'no broader: a habit about how sentences start leaves names, places, brands and I capitalized unless the line '
                         'says those are lowercase too, and one channel\'s habits stay on that channel:\n' +
                         '\n'.join(f"- {v['channel']}{' (this card)' if v['channel'] in here else ''}:{voice_lines(v['text'])}" for v in voices))
        examples = self.own_examples(suggestion_id)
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
        a message that answers it (answers, stricter than for closing): the wrong message teaches worse than none.
        A to-do the owner marked done goes by the day around that tap instead (own_answers_after_done)."""
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
        ids, learned = sorted(self.owner_user_ids), 0
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute("SELECT s.id,s.next_action,p.updated_at ready FROM suggestions s JOIN preparations p ON p.suggestion_id=s.id "
                              f"WHERE p.updated_at>=? AND s.next_action IS NOT NULL AND s.status IN {todo_states.sql(todo_states.PREPARED, todo_states.COMPLETED)} "
                              f"AND NOT (s.status='completed' AND EXISTS(SELECT 1 FROM decisions d WHERE d.id=s.closed_decision_id AND {OWNER_DONE_SQL})) "
                              "AND NOT EXISTS(SELECT 1 FROM action_jobs j WHERE j.suggestion_id=s.id AND j.status NOT IN ('cancelled','blocked')) "
                              "AND NOT EXISTS(SELECT 1 FROM draft_edits d WHERE d.suggestion_id=s.id AND d.source='elsewhere')", (since,)).fetchall()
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
                if elsewhere_edit(db, row['id'], draft, kind, found):
                    learned += 1
        return learned

    def marked_done(self, db, suggestion_id=None, skip=None):
        """To-dos the owner marked done in the last DONE_WINDOW_HOURS (and DONE_LATE_HOURS, for late syncs) that are still
        done by that tap (an Undo or Reopen since takes them out) and have nothing linked to it yet, newest tap first, at
        most DONE_ROWS after the ones skip(row) leaves out. Each with done_id and done_at (the tap), and the window its
        signals fall in: start (a day before the tap, and after the to-do's own newest message) and until (a day after
        the tap)."""
        hours = dt.timedelta(hours=DONE_WINDOW_HOURS)
        since = (dt.datetime.fromisoformat(now()) - hours - dt.timedelta(hours=DONE_LATE_HOURS)).isoformat()
        rows = db.execute('SELECT s.id,s.title,s.event_ids,s.next_action,s.created_at,d.id done_id,d.created_at done_at FROM suggestions s '
                          f'JOIN decisions d ON d.id=s.closed_decision_id WHERE s.status=? AND d.created_at>=? AND {OWNER_DONE_SQL} '
                          'AND (? IS NULL OR s.id=?) AND NOT EXISTS(SELECT 1 FROM outcomes o WHERE o.id=?||d.id) ORDER BY d.created_at DESC',
                          (todo_states.COMPLETED, since, suggestion_id, suggestion_id, action_outcomes.DONE_ELSEWHERE)).fetchall()
        out = []
        for row in rows:
            if skip and skip(row):
                continue
            done = dt.datetime.fromisoformat(row['done_at'])
            ids = [i for i in json.loads(row['event_ids'] or '[]') if isinstance(i, int)]
            newest = Moments(db, ids).everywhere if ids else None
            out.append({**dict(row), 'start': max((done - hours).isoformat(), newest or row['created_at']), 'until': (done + hours).isoformat()})
            if len(out) >= DONE_ROWS:
                break
        return out

    def own_answers_after_done(self):
        """Plain lookups, no model: a to-do the owner marked done whose draft they answered themselves in its own
        conversation (answers, as strict as for teaching) within the day around that tap has that message linked as
        its outcome, and it teaches the next drafts (link_done). Other channels, and to-dos without a draft, go to
        a judge (done_elsewhere.py), which links but never teaches. Read without a lock; only a link takes the write
        lock, and checks the to-do again under it. A to-do is looked at again only once something new came in.
        Nothing when outcomes aren't kept. Returns the ids linked."""
        ids, linked, found = sorted(self.owner_user_ids), [], []
        looked = self.__dict__.setdefault('_done_rule_looked', {})  # Mark done decision -> the newest event then
        with self.connect() as db:
            if not action_outcomes.on(db):
                return []
            top = db.execute('SELECT MAX(id) FROM events').fetchone()[0] or 0
            rows = [(row, done_draft(row)) for row in self.marked_done(db, skip=lambda r: looked.get(r['done_id']) == top or not done_draft(r))]
            sent = authorship.MachineSent.load(db) if rows else None  # another to-do's send in that conversation isn't theirs
            for row, draft in rows:
                looked[row['done_id']] = top
                kind = DRAFT_EVENT_KINDS[draft['kind']]
                spots = answer_spots(db, kind, self.card_channels(row['id'], db)[1], draft)
                if answer := own_answer(db, kind, spots, sent, ids, True, after=row['start'], until=row['until']):
                    found.append((row, answer['id'], i18n.t(ANSWERED_ELSEWHERE[kind])))
        for row, event_id, note in found:
            if self.link_marked_done(row['id'], row['done_id'], event_id, 'rule:own_answer', 'proven', note, teach=True):
                linked.append(row['id'])
        if len(looked) > 4 * DONE_ROWS:
            looked.clear()  # taps long past their window; the next pass looks once more
        return linked

    def link_done_elsewhere(self, suggestion_id, done_id, event_id, note):
        """A judge's pick for a to-do the owner marked done (done_elsewhere.py): linked as its outcome, never as a
        lesson for the drafts (a judgment is no proof the message answers the draft). Returns whether it was."""
        return self.link_marked_done(suggestion_id, done_id, event_id, 'model:done_elsewhere', 'likely', note)

    def link_marked_done(self, suggestion_id, done_id, event_id, judged_by, certainty, note, teach=False):
        """Under the write lock: linked when the to-do is still done by that tap and nothing is linked to it yet
        (link_done). Returns whether it was."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = next((r for r in self.marked_done(db, suggestion_id) if r['done_id'] == done_id), None)
            return bool(row) and self.link_done(db, row, event_id, judged_by, certainty, note, teach)

    def link_done(self, db, row, event_id, judged_by, certainty, note, teach=False):
        """Link what the owner did elsewhere to a to-do they marked done (marked_done's row): an outcome that says what
        was done (note), where and when (the message or meeting). teach: the plain rule found the owner's own answer in
        the draft's own conversation (own_answers_after_done), so it also teaches the next drafts like an edit
        (draft_edits 'elsewhere'), once per to-do. Only a signal inside the to-do's window counts, and nothing is
        written when outcomes aren't kept. Returns whether it was linked."""
        if not action_outcomes.on(db):
            return False
        event = db.execute('SELECT id,account_id,source_id,kind,occurred_at,title,body,metadata FROM events WHERE id=? AND deleted=0',
                           (event_id,)).fetchone()
        if not event or not row['start'] < event['occurred_at'] <= row['until']:
            return False
        draft, edit = done_draft(row), None
        if teach and draft and DRAFT_EVENT_KINDS[draft['kind']] == event['kind'] and not db.execute(
                "SELECT 1 FROM draft_edits WHERE suggestion_id=? AND source='elsewhere'", (row['id'],)).fetchone() and not db.execute(
                "SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status NOT IN ('cancelled','blocked')", (row['id'],)).fetchone():
            predicate, params = own_predicate(event['kind'], sorted(self.owner_user_ids))
            text = unquoted(event['body'])
            if db.execute(f'SELECT 1 FROM events WHERE id=? AND ({predicate})', (event['id'], *params)).fetchone() \
                    and text and not PROFILE_SKIP.match(text) and not authorship.MachineSent.load(db).wrote(event, text):
                edit = elsewhere_edit(db, row['id'], draft, event['kind'], event)
        return action_outcomes.done_elsewhere(db, row['id'], row['done_id'], event['id'], judged_by, certainty, note, event['occurred_at'], edit)

    def drop_done_elsewhere(self, db, suggestion_id):
        """Undo or Reopen on a to-do (decisions._decide): what was linked to its Mark done goes, with the lesson it taught."""
        db.executemany("DELETE FROM draft_edits WHERE id=? AND source='elsewhere'", [(e,) for e in action_outcomes.drop_done_elsewhere(db, suggestion_id)])

    def answered_elsewhere(self):
        """An open to-do with a reply draft the owner answered themselves in that conversation (from Gmail, Slack,
        WhatsApp..., not from the card) is done: their reply was its step. It closes by itself (Done, "Closed by itself:
        Answered in the email thread", with Undo for a day), once for that message, and Done shows that line under its
        title. One with a done when (outcomes.py) isn't done by their reply, as by a send from the card
        (settle_sent): it waits for that result under Waiting on others, and a review reading the answer closes it.
        Their message counts when it answers the draft (answers), and came after what the to-do is about and after the
        to-do was made (or reached the Machine after that, so the review that made it never saw it). The Machine's own
        sends, reactions and media don't count, and a Not done, Undo or Reopen after that message stands. Returns the
        ids closed or set waiting."""
        ids, marked = sorted(self.owner_user_ids), []
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute(f"SELECT s.* FROM suggestions s WHERE s.status IN {todo_states.sql(todo_states.WAITING_ON_OWNER)} "
                              'AND s.handled_hint IS NULL AND s.next_action IS NOT NULL '
                              "AND NOT EXISTS(SELECT 1 FROM action_jobs j WHERE j.suggestion_id=s.id AND j.status NOT IN ('cancelled','blocked'))").fetchall()
            sent = None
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
                if row['done_when']:  # their part went out, the result it is for hasn't come yet
                    outcomes.wait_for_result(db, row, '', now())
                    marked.append(row['id'])
                    continue
                # Their own reply is the to-do's step done: it closes by itself (once for this message, Undo for a day)
                decision_id = 'handled:' + hashlib.sha256(f"{row['id']}:{[int(found['id'])]}".encode()).hexdigest()[:32]
                if db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                    continue  # closed for this message before and the owner took it back
                reason, stamp = i18n.t(ANSWERED_ELSEWHERE[kind]), now()
                db.execute('UPDATE suggestions SET handled_hint=? WHERE id=?',  # Done shows what closed it under the title
                           (encoded({'reason': reason, 'event_ids': [found['id']], 'at': stamp}), row['id']))
                outcomes.close_handled(db, row, decision_id, reason, stamp, proof=('done', 'rule:own_answer', 'proven', [found['id']]))
                marked.append(row['id'])
        return marked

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
                              "WHERE e.id NOT IN (SELECT edit_id FROM edits_offered) AND e.created_at>=? AND e.source!='agent' "  # an agent's rewrite is not the owner's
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
        """Keeps a changed USER.md or MEMORY.md as a version (note_history.py). Never fails the run it is called for."""
        import note_history
        try:
            with self.connect() as db:
                return note_history.keep(db, workspace, now(), made_by, config)
        except (OSError, sqlite3.Error) as error:
            LOG.error('note history error=%s', type(error).__name__)
            return []
