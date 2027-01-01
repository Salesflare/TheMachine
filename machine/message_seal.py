"""Message contents sealed at rest in The Machine's database (docs/configuration.md#message-protection;
SECURITY.md, "Encryption at rest").

Every source writes its signals through one table, `events`: a subject or title, a body, and metadata. When
`message_protection` is on, those are stored sealed, whatever the source (mail, chat, notifications, transcripts,
calendar descriptions, and any connector added later):

- `title` and `body` become sealed blobs (an event's earlier readings, `event_versions`, are sealed the same way);
- `metadata` keeps in the clear only the keys the app looks up in SQL (PLAIN_METADATA: thread and chat ids, sender
  and recipients, labels, when a meeting ends, whether it is canceled, its series, whether a chat is a group);
  every other key, including any a new connector adds, is sealed with the rest;
- the keyword index (`event_search`) holds keyed hashes of the words instead of the words;
- text the app derives from messages (card text, drafts, edits, prepared tool results, role quotes,
  promises) is sealed too (DERIVED).

The app itself reads everything as before: its connections open sealed values as they are read (`attach`). A
connection without the key (sqlite3 on the command line, a support tool) sees only blobs, and its writes to these
tables fail rather than store plain text.

On by default, on every Machine: only `"message_protection": false` in config.json keeps (or makes) the database plain
(`wanted`). The key is 32 random bytes in `message-content.key` next to the database, readable only by the owner's account. It
protects against reading the database without that account: a copied database file, a support tool that opens the
file, someone signed in as another user. It does not protect against root on the same server, which can read the key
or the running app's memory; nor against what other programs keep (OpenClaw's session transcripts, a chat bridge's
own store). A phone notification waiting for the app (android_inbox) is sealed by the Gateway's plugin, or by the upload from The Machine app (machine/sources/phone_app.py), both INBOX. Backups and exports carry the key with the database, so they stay readable for the owner.
The built-in backup (machine/backup/core.py) never carries the key itself: it carries the key sealed with the owner's recovery key
(RECOVERY_NAME, below), which only the owner holds.

A hosting layer may keep the key off the disk instead (`held_elsewhere`): `message-content.key` is then a link to a file
in memory (under /run) that the host puts there at every start. Backups of the disk then don't hold the key, and a
missing key is waited for (`wait_for_key`), never made anew: a new key would leave the messages unreadable.

A self-hosted Machine on a Linux desktop can keep it in the desktop's keyring instead (machine/message_keyring.py,
`assistant message-key to-keyring`): `message-content.keyring` next to the database says so, and the key file is then
a link to memory too, which the app fills from the keyring at each start (waiting while the keyring is locked or not
running yet) and keeps in memory once read.

Sealing: a fresh 16-byte nonce; the keystream is SHAKE256(key, nonce); a 16-byte BLAKE2b MAC over all of it
(encrypt-then-MAC); keys for sealing, MAC and the index are derived from the stored key with BLAKE2b. Standard
library only, as in machine/fleet/network_crypto.py."""
from __future__ import annotations

import base64
import contextlib
import functools
import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import tempfile
import time
import unicodedata
import zlib
from contextlib import closing
from pathlib import Path

from machine import unspaced

LAYER = 0  # the seal on message text, and the key's place

MAGIC = b'\x00\xffMC1\x00'
# A value compressed (zlib) before it was sealed: an old tool call's body, compacted at night (retention.compact).
# It opens as any sealed value does, to the same text, byte for byte, so every reader takes both forms.
PACKED_MAGIC = b'\x00\xffMZ1\x00'
FILE_MAGIC = b'\x00\xffMF1\x00'  # a sealed file: an email attachment kept on disk (machine/sources/mail_attachments.py)
VECTOR_MAGIC = b'\x00\xffMV1\x00'  # a sealed vector (machine/search/embeddings.py stored): opens to bytes, not to a str
NONCE, TAG = 16, 16
# Opened values kept per key: up to 4 KB each (a body or a long draft is opened each time), 2048 of each kind
KEEP_OPENED = (4096, 2048)
KEY_NAME = 'message-content.key'
KEYRING_NAME = 'message-content.keyring'  # the key is in the desktop's keyring (machine/message_keyring.py)
SEALED_KEY = 'mc1_sealed'
# Metadata keys the app queries in SQL (json_extract, instr): routing and identity, never what a message says.
# ROUTING_KEYS joined later: when a meeting ends (end_at), whether it is on or canceled (status), the series it
# belongs to (recurring_event_id) and whether a chat is a group (chat_kind): a time, a fixed word or an id, never
# text someone wrote. Rows sealed before they joined keep them sealed until machine/store/plain_keys.py has been
# over them: SQL that filters on one of these also takes the rows where it cannot see the key (NULL beside a
# sealed member) and decides those from the opened row.
ROUTING_KEYS = frozenset({'end_at', 'status', 'recurring_event_id', 'chat_kind'})
PLAIN_METADATA = frozenset({'thread_id', 'from', 'to', 'labels', 'notification_key_hash', 'user_id', 'from_me',
                            'channel_id', 'chat_id', 'conversation_id'}) | ROUTING_KEYS
# Text the app derives from messages: card text and the drafts behind it, edits, what a preparation's tools returned, a person's summary (machine/people/person_summary.py), a project's description (machine/projects/about.py),
# why a preparation stopped and what it asks, a review's own summary (and its answer on a board check), what teammates' Machines asked and answered, what they shared in the team's Graph (and the review's
# line for each shared thread), a Claude Code or Codex job's brief and result, a task page's record (with its link's key), the weekly recap as sent and the lines it offers a choice on, the line a role or an organization was read from, promises (what
# and the note closing one, and the refund one is about), and the messages a profile, roles or skills run was given. JSON columns keep the named
# keys in the clear. Not here, on purpose: columns the app matches in SQL, and what the Machine learned (facts, rules,
# feedback, skills, profile, voices, roles), which support may read (docs/configuration.md). The words around a
# learning are here: a Fleet's team learnings, what a learned change replaced and why, and the Fleet's log lines.
DERIVED = {'main_chat': ('text', 'data'),  # Chat (machine/app/main_chat.py)
           'telegram_said': ('owner_wrote', 'machine_wrote'),  # a chat with the Telegram bot (machine/app/telegram_chat.py)
           'bot_jobs': ('body', 'said'), 'bot_outbox': ('body',),  # what the owner asked the bot and what it said (machine/bot/jobs.py)
           'graph_who': ('who',),  # who is on the messages, by number (machine/graph/lists.py)
           'graph_person': ('what',),  # names, addresses, companies and strengths, for a build of only some others (machine/graph/part.py)
           'todo_private_notes': ('text',),  # a connected AI's private notes on a to-do, for its next visit (machine/store/todo_context.py)
           'ai_asks': ('asked_for',),  # what a connected AI asked its owner for: a routine's own words can be in it (machine/store/ai_asks.py)
           'suggestions': ('title', 'body', 'handled_hint', 'owner_words', 'title_suggested', 'expires_what', 'chat_asks', 'done_when', 'done_check', 'result_check', 'bill',
                           'source_line'),  # the line may name a meeting (machine/store/cards.py)
           'feedback_prompts': ('title',),
           'email_bounce_backfill': ('look_back',),  # a mailbox cursor and the sender filters it is repairing
           'person_roles': ('quote', 'hints'), 'person_orgs': ('quote',), 'person_summaries': ('lines', 'proposal'), 'person_facts': ('value',),
           'detail_sources': ('value',),  # what each source says of someone (machine/sources/detail_sources.py)
           'leaddelta_people': ('phones', 'title', 'company', 'location', 'moved_from'),  # what LeadDelta lists about a connection (machine/people/leaddelta.py)
'promises': ('what', 'note', 'refund'), 'profile_runs': ('evidence',),
           'draft_edits': ('before_subject', 'before_body', 'after_subject', 'after_body'),
           'graph_unnamed': ('titles',), 'preparation_calls': ('params', 'result', 'error'),
           'preparation_runs': ('held', 'held_note'),  # a save held for Slack's reads: its draft, and what its run is handed back (handled_check.py)
           # why a run stopped, in the model's words, and what it asks the owner (decisions.preparation_blocked)
           'preparations': ('reason', 'details', 'questions'), 'tool_approval_proposals': ('title', 'detail'),
           'gateway_starts': ('request',),  # a run's whole start, its prompt too, while it may have to be sent again (machine/runs/preparation_state.py)
           'review_save_failures': ('error',),  # it can quote what the review tried to save (review_saves.py)
           'analyses': ('summary', 'whys'),
           'fleet_questions': ('draft', 'answer'),  # a family member's question: its draft and the exact answer that went
           'fleet_in': ('question', 'draft'),'fleet_out': ('question', 'answer'), 'network_replies': ('body',),
           'task_pages': ('record',), 'meet_links': ('record',), 'handoff_mails': ('record',), 'recaps': ('text', 'page'), 'chat_stops': ('text',),  # a stopped chat reply's partial text
           'chat_files': ('name',),
           'whatsapp_photos': ('description', 'text'),  # what the Machine read in a WhatsApp photo (machine/sources/whatsapp_images.py)  # a file's name the owner added to a chat message (machine/chat_files.py)
           'whatsapp_voice_notes': ('text',),  # what was said in a WhatsApp voice note, written down (machine/sources/whatsapp_voice.py)
           'chat_groups': ('members',),  # a chat group's members as its source lists them: names and numbers (machine/sources/chat_groups.py)
           'talk_lines': ('text',),  # what the owner and The Machine said in Talk live (machine/talk_live.py)
           'run_turns': ('text',),  # a run's start message, the owner's chat messages and the replies (machine/runs/run_record.py)
           'quotes_left': ('what',),  # ids and hashes of messages that went, until what quotes them is cleared (machine/runs/quotes_left.py)
           'runtime_items': ('item',),  # a to-do session as our own engine's model gets it: start, tool results, replies (machine/store/runtime_items.py)
           'runs': ('steps',),  # a to-do run's step lines: the sites it was on, its own titles for steps (run_record.ran)
           'note_versions': ('text',),  # earlier versions of the owner's USER.md and MEMORY.md (machine/runs/note_history.py)
           'result_files': ('path', 'text'),  # a Do it result file a to-do linked, and its name (machine/runs/result_files.py)
           'note_pages': ('title', 'owner_title', 'data', 'drawn'), 'note_page_lines': ('text', 'owner_text', 'links', 'data'),  # trips and events (machine/knowledge/note_pages.py), and the kept notes of the Notes feature that is gone
           # what a mail says was bought or is paid for, the purchases and contracts worked out from it, and the owner's corrections (machine/admin)
           'admin_papers': ('said',), 'admin_buys': ('said',), 'admin_contracts': ('said',), 'admin_said': ('said',),
           'school_mail': ('rows',),  # the days a school's mail names (machine/knowledge/school_days.py)
           'trip_bookings': ('rows',),  # the bookings a mail held, for its trip (machine/knowledge/trip_notes.py)
           # kept from the Notes feature that is gone, unread by any code: still sealed, and the full export opens them
           'section_topics': ('note',), 'note_writeups': ('page',), 'folder_overviews': ('page',), 'topic_routes': ('note', 'title'),
           'recurring_series': ('text',), 'recurring_offers': ('title', 'text'),  # a recurring to-do's words (machine/todos/recurring.py)
           'outcomes': ('note',),  # the line the judging code had on what came of an action (machine/store/action_outcomes.py)
           'doc_mentions': ('title', 'url'),  # a document a message links or carries, by its name (machine/graph/doc_links.py)
           'action_effects': ('url',),  # a link a provider gave back for what it made, which can carry its title (machine/store/action_effects.py)
           'proposal_revisions': ('title', 'body', 'reason'),  # a to-do as it read in an earlier version, and why one was not made (machine/store/proposals.py)
           'opportunity_facts': ('facts',),  # what the weekly pass across threads read in a thread, with quotes (machine/routines/opportunities.py)
           'findings': ('text',), 'finding_parts': ('text',),  # what the proactive work found, with quotes, and what a change affects (machine/store/findings.py, machine/routines/consequences.py)
           'work_kinds': ('label', 'procedure'),  # a kind of recurring work and how the owner does it (machine/routines/takeover.py)
           'goals': ('care', 'experiments'),  # delegated plan, limits and evidence references; what experiments found on it
           'experiments': ('design', 'result'),  # an experiment on a goal: its texts and evidence, and what came of it
           'experiment_steps': ('receipt',),  # what GitHub said of a step of its change: the repository and its pull request
           'ai_questions': ('text', 'rivals', 'pages'),  # what an AI visibility service asks for the owner's brand, who it names and cites
           'goal_evidence': ('quote',),  # the owner's own words a goal was found in (machine/routines/goals.py); the goal itself is learned, in the clear
           'routines': ('name', 'instructions', 'steps', 'recipe', 'trigger'),  # a routine's words, what its run read, and when it runs (machine/routines/core.py)
           'routine_runs': ('result', 'why', 'trial', 'steps', 'recipe', 'data', 'draft'),
           'routine_changes': ('instructions',),  # a routine's new words, offered on one of its to-dos (machine/routines/changes.py)
           'purchases': ('title', 'variant', 'link', 'status_link'), 'reorder_todos': ('shown',),  # an item bought, as its order mail names it (machine/routines/reorder.py); matched in SQL by its plain key, item
           'mail_cleanup_items': ('link',),  # a list's unsubscribe page, left for the owner to open (machine/routines/mail_cleanup.py)
           'trip_pending': ('text',),  # a booking mail's text the history walk read, waiting for the model (machine/knowledge/trip_notes.py)
           'digest_items': ('feedback', 'topic'),  # More or Less like this on a Daily digest's pick, and what the pick is about (machine/routines/reading_digest.py)
           'discover_topics': ('topic',), 'discover_finds': ('title',),  # what Discoveries looked up, from the owner's to-dos and projects, and its finds (machine/routines/discoveries.py)
           'follow_up_advice': ('why',),  # why a run would stop following up (machine/people/follow_ups.py)
           'skill_hints': ('why',),  # why a run wants a skill, in its own words (machine/skills/core.py)
           # a review a teammate was asked for: the draft, their answer and its steps (machine/fleet/reviews.py); the retired follow-up splits
           'fleet_reviews': ('sent', 'reply', 'history'), 'fleet_splits': ('title', 'parts'),
           'self_record_backups': ('rows',),  # rows as they were, opened: a person's quotes and facts among them (machine/graph/core.py)
           'agent_relayed': ('progress',),  # the job's progress line as last told (machine/agents/remote.py)
           'record_changes': ('old', 'new'),  # a custom field's value before and after (machine/people/crm_sync.py)
           'changes': ('old', 'new', 'old_row'),  # a role, organization, name or detail before and after, with its old row's quote (machine/change_log.py)
           'recap_items': ('line', 'data'),
           'graph_imports': ('undo',),  # an import's Undo: what it changed, which can hold a project's notes
           'crm_values': ('value',),  # custom field values the owner typed on a record (machine/people/crm_fields.py)
           'project_success': ('condition', 'evidence_url', 'evidence_note', 'blocker'),  # done when, its proof and blocker (machine/projects/success.py)
           'missed_audit_items': ('reason',),  # why the missed-work audit saw work in a signal (machine/learning/missed_work.py)
           'review_misses': ('what', 'why'),  # a confirmed miss: the work the audit saw, the review's line on why none (machine/learning/missed_work.py)
           'projects': ('stage_reason', 'next_step', 'next_review_why', 'sort_note', 'notes', 'outcome_reason', 'about'),
           'graph_merges': ('project_why', 'project_undo'), 'graph_doubles': ('undo',),  # what each of two had when they became one (machine/graph/doubles.py)
           'board_fits': ('why',), 'board_backfill_asks': ('why',), 'project_moves': ('reason',), 'board_suggestions': ('about', 'reason'), 'board_offers': ('answer',),
           'team_mail': ('body',), 'team_records': ('body',), 'team_files': ('name', 'data'), 'team_blobs': ('dk',), 'share_lines': ('line',),
           'agent_jobs': ('brief', 'asks', 'progress', 'summary', 'diff', 'files', 'error', 'answers'),
           'ai_activity': ('detail',),  # what a connected AI asked for and got, in short (machine/ai_access.py)
           'ai_event_outbox': ('body',),  # an event for a connected AI: to-do titles, why, promise text (machine/ai_events.py)
           'ai_event_subs': ('secret', 'old_secret'),  # the AI's key that signs what it is sent (machine/ai_events.py)
           'ai_writes': ('changes',),  # a connected AI's Graph change, before and after, for its Undo (machine/ai_access.py)
           # a to-do's title while its push, email line or handoff email waits to go, and the line a woken phone shows (machine/notify.py)
           'notify_queue': ('title', 'payload'), 'notify_app_lines': ('line', 'body'),
           'notify_digests': ('body',),  # a sent morning or evening digest, kept a week to open again (notify.digest_done)
           'contact_marks': ('note',), 'contact_shares': ('card',),  # the note a teammate wrote on a contact they shared (machine/people/contact_share.py)
           'gbrain_notes': ('text',),  # the owner's own notes on a GBrain page (machine/knowledge/gbrain.py)
           # a Work Fleet's team learnings, also a removed one kept so it is not learned again (machine/fleet/learnings.py)
           'fleet_learnings': ('text',), 'fleet_learn_removed': ('text',),
           'learned_drafts': ('data',),  # a Do it run's procedure that waits for its check (machine/skills/learned.py)
           'learned_fixes': ('text',),  # what the first look's old summary said of someone, left off it
           'learning_changes': ('before', 'after', 'why'),  # a learned change, what it replaced and why (machine/learning/loop.py)
           'fleet_log': ('what', 'outcome'),  # what was asked, answered or learned in a Fleet, a line each, and the answer (machine/fleet/log.py)
           # a line of the owner's OpenClaw notes offered as a fact, kept also once dismissed (machine/learning/bring_in.py)
           'bring_in_items': ('text',),
           # an OpenClaw job kept as a record: what it says can name people (machine/routines/openclaw_records.py)
           'openclaw_jobs': ('name', 'description', 'schedule', 'prompt'),
           'linkedin_welcome_people': ('personal_line',),  # what was written about one person, for their messages (linkedin_sequences.py)
           'linkedin_welcome_steps': ('text',),  # an invite note or message as sent to someone, their name in it (linkedin_sequences.py)
           'decision_asks': ('questions',),  # the question a note of the owner's answered, beside it (decisions.waiting_questions)
           # a document's or note's parts and where each is (machine/search/passages.py); the words its index matches are hashed instead
           'doc_passages': ('head', 'spot', 'text'),
           'recall_files': ('path',),  # which note files memory_search finds (machine/search/recall_index.py): a name can name someone
           'result_passages': ('head', 'spot', 'text')}  # a kept Do it result's parts (machine/search/result_search.py), the same way
DERIVED_JSON = (('action_jobs', 'payload', frozenset({'kind'})), ('scheduled_sends', 'payload', frozenset({'kind'})),
                ('action_jobs', 'basis', frozenset({'kind'})),
                ('suggestions', 'next_action', frozenset({'kind'})), ('proposal_revisions', 'next_action', frozenset({'kind'})),
                ('suggestions', 'outcome', frozenset({'state'})))
# The phone's notifications reach the app through android_inbox, written by the Gateway's plugin
# (openclaw-plugin/android-feed.ts), which reads the key but has no BLAKE2b with a key in Node: their text is sealed
# with HMAC-SHA256 derived keys instead, the same SHAKE256 keystream and a 16-byte HMAC-SHA256 tag, as
# INBOX + base64(nonce, sealed, tag). Deleted once the app has read it.
INBOX = 'mci1:'
WORD = re.compile(r'[^\W_]+')
NOT_ASCII = re.compile(r'[^\x00-\x7f]')
# The Machine's own signals (its Gateway's log, its own faults): logs, not anyone's message
SYSTEM_KINDS = ('gateway.', 'machine.')


class SealError(ValueError):
    pass


def wanted(config):
    """Message protection is on unless config.json turns it off explicitly with "message_protection": false."""
    return config.get('message_protection') is not False


def work_running(database, minutes=40):
    """Review, preparation and profile turns heard from in the last `minutes` (one quiet longer is stuck, not running),
    counted as the hosted updater counts them: sealing or opening the database waits until this is 0. None when the
    database can't be read: not proof that nothing runs."""
    import timeutil
    import datetime
    path = Path(database).expanduser()
    if not path.is_file():
        return 0
    since = (timeutil.clock() - datetime.timedelta(minutes=minutes)).isoformat(timespec='seconds')
    active = 0
    try:
        with closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=10)) as db:
            present = _tables(db)
            for table, query in (('review_runs', "SELECT count(*) FROM review_runs WHERE status IN ('starting','running','recovering') AND updated_at>?"),
                                 ('preparations', "SELECT count(*) FROM preparations WHERE status IN ('starting','running') AND updated_at>?"),
                                 ('profile_runs', "SELECT count(*) FROM profile_runs WHERE status IN ('starting','running','recovering') AND updated_at>?")):
                if table in present:
                    active += db.execute(query, (since,)).fetchone()[0]
    except sqlite3.Error:
        return None
    return active


def problems(database):
    """What the owner has to fix about the key, as [(id, text, fix)] (assistant doctor and the dashboard's Needs you).
    Without the key the messages are lost for good, so it goes in every backup of the database."""
    path = Path(database).expanduser()
    key, out = key_path(path), []
    has_key = key.is_file()
    # Whether the messages are sealed says something only without a plain key file. Each status poll asks, and reading it
    # opens the database anew: its whole schema, then every trigger.
    sealed = state(path)[0] if not has_key or in_keyring(path) else None
    if in_keyring(path):
        out += _keyring_problems(path, sealed, has_key)
    elif sealed and not has_key and held_elsewhere(path):
        out.append(('message-key-waiting', 'Your messages are encrypted and their key is kept off this server\'s disk by your hosting. '
                    'It has not arrived yet, so the app waits for it.', 'it comes once this Machine reaches its hosting; check the connection'))
    elif sealed and not has_key:
        out.append(('message-key-missing', f'Your messages are encrypted, but their key {key} is missing. Without it they can\'t be read.',
                    f'put {KEY_NAME} back from your backup, next to {path.name}'))
    elif has_key and key.stat().st_mode & 0o077:
        out.append(('message-key-open', f'The message key {key} is readable by others.', f'chmod 600 {key}'))
    copy = path.with_name(path.name + '.before-protection')
    if copy.exists():
        out.append(('message-protection-failed', f'An unencrypted copy of your messages from an earlier version waits at {copy}.',
                    'assistant service logs; it is removed at the next start once the database checks out'))
    if path.with_name('.' + path.name + '.before-protection.d').exists():
        out.append(('message-protection-failed', 'Encrypting or opening your messages did not finish; an encrypted copy of the database before it is kept.',
                    'assistant service logs; it is put back or removed at the next start'))
    return out


def _keyring_problems(path, sealed, has_key):
    from machine import message_keyring
    key, out = key_path(path), []
    mark = message_keyring.marker(path)
    if not key.is_symlink():
        if key.is_file():
            out.append(('message-key-keyring-unfinished', f'Moving the message key between {key} and your keyring did not finish. '
                        'The file still holds it, so nothing is lost.', 'assistant message-key to-keyring (or to-file)'))
        elif sealed:
            out.append(('message-key-missing', f'Your messages are encrypted and their key is in your keyring, but {key} is gone.',
                        'assistant message-key to-file'))
    elif not has_key and not (mark and message_keyring.cached(path, mark)):
        error = message_keyring.last_error(path)
        out.append(('message-key-keyring-waiting', 'Your messages are encrypted and their key is in your keyring, which can\'t be read '
                    f'right now ({error or "not answering"}). The app waits for it and starts by itself once it can.',
                    'unlock your keyring or sign in to the desktop; details: assistant message-key status'))
    if key.with_name(message_keyring.MOVING).exists():
        out.append(('message-key-leftover', f'A copy of the message key from the move to your keyring is still in {key.with_name(message_keyring.MOVING)}.',
                    'assistant message-key to-keyring (it finishes the move)'))
    return out


def in_keyring(database):
    """The key is kept in the desktop's keyring (machine/message_keyring.py); the key file is then a link to memory."""
    return key_path(database).with_name(KEYRING_NAME).exists()


def state(database):
    """(sealed, key present) for the database at this path, read without the key; (None, …) when there is no database."""
    path = Path(database).expanduser()
    key = key_path(path).is_file()
    if not path.is_file():
        return None, key
    try:
        with closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=10)) as db:
            return is_protected(db), key
    except sqlite3.Error:
        return None, key


def key_path(database):
    return Path(database).expanduser().parent / KEY_NAME


def held_elsewhere(database):
    """The key is kept off the disk by a hosting layer: the key file is a link to where the host puts it at each start."""
    return key_path(database).is_symlink()


def load_key(database, create=False):
    path = key_path(database)
    keyring = None
    if path.with_name(KEYRING_NAME).exists():  # even one that can't be read means: never a new key here
        from machine import message_keyring
        keyring = message_keyring.marker(database) or {}
    try:
        raw = path.read_bytes().strip()
    except FileNotFoundError:
        if keyring is not None:  # in the keyring: what this process read before, else the keyring itself
            key = message_keyring.cached(database, keyring) if keyring else None
            if key or not create:
                return key
            raise SealError(f'{path} is kept in your keyring, which can\'t be read right now') from None
        if not create:
            return None
        if path.is_symlink():  # the host's key has not arrived: never a new one here, it would orphan what it sealed
            raise SealError(f'{path} is kept by the hosting and has not arrived yet') from None
        raw = base64.b64encode(secrets.token_bytes(32))
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'wb') as out:
            out.write(raw + b'\n')
            out.flush()
            os.fsync(out.fileno())
    key = base64.b64decode(raw)
    if len(key) != 32:
        raise SealError(f'{path} is not a message key')
    if keyring and path.is_symlink():  # the copy in memory the app filled from the keyring: only this Machine's key
        if not hmac.compare_digest(message_keyring.check_value(key), str(keyring.get('check', ''))):
            raise SealError(f'{path} does not hold this Machine\'s message key')
        message_keyring.remember(keyring, key)
    return key


def wait_for_key(database, say=print, every=5, limit=None, protect=False, waiting=None):
    """At the service's start: a database whose key the host keeps (`held_elsewhere`) or the desktop's keyring keeps
    (`in_keyring`) waits until the key is there when it is sealed (or is to be, `protect`), saying so once a minute,
    rather than starting without it: never a new key, which would orphan what is sealed. A key in the keyring is read
    from it at each try (a locked keyring is never asked to unlock); `waiting(reason)` hears why while it waits, and
    `waiting(None)` once it is over. True when the key is there (or not needed)."""
    path, waited, told = Path(database).expanduser(), 0, False
    try:
        while held_elsewhere(path) and not key_path(path).is_file() and (protect or state(path)[0]):
            reason = None
            if in_keyring(path):
                from machine import message_keyring
                mark = message_keyring.marker(path)
                if mark and message_keyring.cached(path, mark, force=True):
                    return True  # read, kept in memory and put in the runtime file
                reason = str(message_keyring.last_error(path) or 'its marker can\'t be read')
                if waiting:
                    waiting(reason)
                    told = True
            if limit is not None and waited >= limit:
                return False
            if waited % 60 == 0:
                say(f'Waiting for the message key from your keyring ({reason}); the messages stay encrypted until it can be read. '
                    'Unlock the keyring or sign in to the desktop; details: assistant message-key status' if reason else
                    f'Waiting for the message key from the hosting ({key_path(path)}); the messages stay encrypted until it comes')
            time.sleep(every)
            waited += every
        return True
    finally:
        if told:
            waiting(None)


# The recovery key (docs/configuration.md#backup): one key the owner prints or stores away from the Machine. It is
# never written to the disk here. What is kept is the message key sealed with it (RECOVERY_NAME, next to the database,
# so every backup carries it) and, with backups on, the backup repository's password derived from it (machine/backup/core.py). With
# the printed key alone a restore opens the backup repository and then the message key.
RECOVERY_NAME = 'message-content.recovery'
RECOVERY_BYTES = 32  # 256 random bits: 52 letters and digits, then a group that catches a typo
RECOVERY_GROUP = 4


class RecoveryError(SealError):
    pass


def _recovery_check(raw):
    return base64.b32encode(hashlib.blake2b(raw, person=b'mc1-recovery-ck', digest_size=5).digest()).decode()[:RECOVERY_GROUP]


def new_recovery_key():
    """A new recovery key as the owner writes it down: 14 groups of four letters and digits. Shown once, kept nowhere."""
    raw = secrets.token_bytes(RECOVERY_BYTES)
    letters = base64.b32encode(raw).decode().rstrip('=') + _recovery_check(raw)
    return '-'.join(letters[i:i + RECOVERY_GROUP] for i in range(0, len(letters), RECOVERY_GROUP))


def recovery_bytes(text):
    """The key as typed (any case, with or without spaces and dashes; 0, 1 and 8 read as O, I and B) as its bytes.
    RecoveryError when it is not one, or a letter is wrong."""
    letters = re.sub(r'[\s-]', '', str(text or '')).upper().translate(str.maketrans('018', 'OIB'))
    size = len(letters) - RECOVERY_GROUP
    if size not in (32, 52) or not re.fullmatch('[A-Z2-7]+', letters):
        raise RecoveryError('That is not a recovery key: check its letters and digits')
    raw = base64.b32decode(letters[:size] + '=' * (-size % 8))
    if base64.b32encode(raw).decode().rstrip('=') != letters[:size] or not hmac.compare_digest(letters[size:], _recovery_check(raw)):
        raise RecoveryError('A letter or digit of the recovery key is wrong')
    return raw


def _recovery_secret(text, purpose):
    return hashlib.blake2b(b'mc1-recovery-' + purpose, key=recovery_bytes(text), digest_size=32).digest()


def recovery_id(text):
    """Eight letters that tell recovery keys apart, shown next to the key and kept with what it seals: never the key."""
    return base64.b32encode(_recovery_secret(text, b'id')).decode()[:8]


def repository_password(text):
    """The backup repository's password, derived from the recovery key, so the printed key alone opens the backups."""
    return _recovery_secret(text, b'repository').hex()


def recovery_path(database):
    return Path(database).expanduser().parent / RECOVERY_NAME


def recovery_info(database):
    """{'id', 'at'} of the message key's copy sealed with a recovery key, or None when there is none."""
    try:
        found = json.loads(recovery_path(database).read_text())
        return {'id': str(found['id']), 'at': str(found.get('at') or '')}
    except (OSError, ValueError, KeyError, TypeError):
        return None


def seal_with_recovery(database, text, key=None, at=''):
    """Keep this Machine's message key sealed with the recovery key `text`, next to the database (RECOVERY_NAME,
    owner-only). Returns the key's id, or None when the database has no message key (message protection off)."""
    key = key or load_key(database)
    if not key:
        return None
    sealed = Sealer(_recovery_secret(text, b'wrap')).seal_bytes(key)
    path = recovery_path(database)
    body = json.dumps({'format': 1, 'id': recovery_id(text), 'at': at, 'sealed': base64.b64encode(sealed).decode()})
    fd, name = tempfile.mkstemp(prefix='.' + RECOVERY_NAME + '-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as out:
            out.write(body + '\n')
            out.flush()
            os.fsync(out.fileno())
        os.chmod(name, 0o600)
        os.replace(name, path)
    finally:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(name)
    return recovery_id(text)


def open_with_recovery(path, text):
    """The message key from a RECOVERY_NAME file (a restored backup's), opened with the recovery key as typed.
    RecoveryError when the key is not the one it was sealed with."""
    try:
        found = json.loads(Path(path).read_text())
        sealed = base64.b64decode(found['sealed'])
    except (OSError, ValueError, KeyError, TypeError):
        raise RecoveryError('The backup holds no readable copy of the message key') from None
    if not hmac.compare_digest(str(found.get('id', '')), recovery_id(text)):
        raise RecoveryError('This recovery key is not the one this snapshot was made with; a snapshot from before a key change needs the earlier key')
    if not is_sealed_bytes(sealed):  # open_bytes passes plain bytes as they are: a key anyone could have written
        raise RecoveryError('The backup holds no sealed copy of the message key')
    try:
        key = Sealer(_recovery_secret(text, b'wrap')).open_bytes(sealed)
    except SealError:
        raise RecoveryError('This recovery key does not open the message key in this backup') from None
    if len(key) != 32:
        raise RecoveryError('The backup holds no readable copy of the message key')
    return key


class Sealer:
    def __init__(self, key):
        derive = lambda name: hashlib.blake2b(key=key, person=name, digest_size=32).digest()
        self._enc, self._mac, self._index = derive(b'mc1-seal'), derive(b'mc1-mac'), derive(b'mc1-index')
        inbox = lambda name: hmac.new(key, name, hashlib.sha256).digest()  # what Node's crypto can do too (INBOX)
        self._inbox_enc, self._inbox_mac = inbox(b'mc1-inbox-seal'), inbox(b'mc1-inbox-mac')
        self._word = functools.lru_cache(maxsize=100_000)(self._word)  # a mailbox's words repeat a lot
        # Each poll and page reads the same rows again: a small value opened once is kept (KEEP_OPENED)
        self._open_kept = functools.lru_cache(maxsize=KEEP_OPENED[1])(self._open)
        self._open_json_kept = functools.lru_cache(maxsize=KEEP_OPENED[1])(self._open_json)

    def _stream(self, nonce, size):
        return hashlib.shake_256(self._enc + nonce).digest(size)

    def _tag(self, nonce, sealed, magic=MAGIC):
        return hashlib.blake2b(magic + nonce + sealed, key=self._mac, digest_size=TAG).digest()

    def _xor(self, nonce, data):
        return (int.from_bytes(data, 'little') ^ int.from_bytes(self._stream(nonce, len(data)), 'little')).to_bytes(len(data), 'little')

    def seal(self, value):
        """A str becomes a sealed blob; anything else (None, numbers, blobs already sealed, '') stays as it is."""
        if not isinstance(value, str) or not value:
            return value
        nonce = os.urandom(NONCE)
        sealed = self._xor(nonce, value.encode('utf-8'))
        return MAGIC + nonce + sealed + self._tag(nonce, sealed)

    def seal_packed(self, value):
        """A str compressed (zlib), then sealed (PACKED_MAGIC): it opens to the same str. Anything else stays as it is."""
        if not isinstance(value, str) or not value:
            return value
        nonce = os.urandom(NONCE)
        sealed = self._xor(nonce, zlib.compress(value.encode('utf-8'), 9))
        return PACKED_MAGIC + nonce + sealed + self._tag(nonce, sealed, PACKED_MAGIC)

    def open(self, value):
        if not is_sealed(value):
            return value
        return self._open_kept(value) if len(value) <= KEEP_OPENED[0] else self._open(value)

    def _open(self, value):
        magic = value[:len(MAGIC)]  # MAGIC or PACKED_MAGIC, the same length
        nonce, sealed, tag = value[len(MAGIC):len(MAGIC) + NONCE], value[len(MAGIC) + NONCE:-TAG], value[-TAG:]
        if len(nonce) != NONCE or not hmac.compare_digest(tag, self._tag(nonce, sealed, magic)):
            raise SealError('A sealed message did not open: wrong key or a damaged database')
        data = self._xor(nonce, sealed)
        return (zlib.decompress(data) if magic == PACKED_MAGIC else data).decode('utf-8')

    def seal_bytes(self, data):
        """A file's bytes sealed as a whole (FILE_MAGIC): an email attachment at rest. Same key and keystream as
        `seal`, its own magic in the tag, so a sealed file never opens as a value and the other way round."""
        nonce = os.urandom(NONCE)
        sealed = (int.from_bytes(data, 'little') ^ int.from_bytes(self._stream(nonce, len(data)), 'little')).to_bytes(len(data), 'little')
        return FILE_MAGIC + nonce + sealed + self._file_tag(nonce, sealed)

    def _file_tag(self, nonce, sealed):
        return hashlib.blake2b(FILE_MAGIC + nonce + sealed, key=self._mac, digest_size=TAG).digest()

    def open_bytes(self, data):
        """A sealed file's bytes opened; plain bytes pass as they are."""
        if not is_sealed_bytes(data):
            return data
        nonce, sealed, tag = data[len(FILE_MAGIC):len(FILE_MAGIC) + NONCE], data[len(FILE_MAGIC) + NONCE:-TAG], data[-TAG:]
        if len(nonce) != NONCE or len(tag) != TAG or not hmac.compare_digest(tag, self._file_tag(nonce, sealed)):
            raise SealError('A sealed attachment did not open: wrong key or a damaged file')
        return (int.from_bytes(sealed, 'little') ^ int.from_bytes(self._stream(nonce, len(sealed)), 'little')).to_bytes(len(sealed), 'little')

    def seal_vector(self, data):
        nonce = os.urandom(NONCE)
        sealed = self._xor(nonce, data)
        return VECTOR_MAGIC + nonce + sealed + self._tag(nonce, sealed, VECTOR_MAGIC)

    def open_vector(self, value):
        """Its bytes. Not kept (KEEP_OPENED): a search reads some hundreds, other ones each time."""
        at = len(VECTOR_MAGIC)
        nonce, sealed, tag = value[at:at + NONCE], value[at + NONCE:-TAG], value[-TAG:]
        if len(value) < at + NONCE + TAG or not hmac.compare_digest(tag, self._tag(nonce, sealed, VECTOR_MAGIC)):
            raise SealError('A sealed vector did not open: wrong key or a damaged database')
        return self._xor(nonce, sealed)

    def seal_inbox(self, text):
        """Text waiting in android_inbox (INBOX), as the Gateway's plugin seals it: The Machine app's uploads
        (machine/sources/phone_app.py), and tests."""
        if not isinstance(text, str) or not text:
            return text
        data, nonce = text.encode('utf-8'), os.urandom(NONCE)
        sealed = bytes(a ^ b for a, b in zip(data, hashlib.shake_256(self._inbox_enc + nonce).digest(len(data))))
        return INBOX + base64.b64encode(nonce + sealed + self._inbox_tag(nonce, sealed)).decode()

    def _inbox_tag(self, nonce, sealed):
        return hmac.new(self._inbox_mac, INBOX.encode() + nonce + sealed, hashlib.sha256).digest()[:TAG]

    def open_inbox(self, value):
        if not is_sealed_inbox(value):
            return value
        raw = base64.b64decode(value[len(INBOX):])
        nonce, sealed, tag = raw[:NONCE], raw[NONCE:-TAG], raw[-TAG:]
        if len(nonce) != NONCE or len(tag) != TAG or not hmac.compare_digest(tag, self._inbox_tag(nonce, sealed)):
            raise SealError('A sealed notification did not open: wrong key or damaged')
        return bytes(a ^ b for a, b in zip(sealed, hashlib.shake_256(self._inbox_enc + nonce).digest(len(sealed)))).decode('utf-8')

    def seal_json(self, text, plain=PLAIN_METADATA):
        """A JSON object keeps `plain` keys in the clear; the rest goes into one sealed member."""
        if not isinstance(text, str) or not text or is_sealed_json(text):
            return text
        try:
            value = json.loads(text)
        except ValueError:
            value = None
        if not isinstance(value, dict):
            return self.seal(text)
        hidden = {k: v for k, v in value.items() if k not in plain}
        if not hidden:
            return text
        kept = {k: v for k, v in value.items() if k in plain}
        kept[SEALED_KEY] = base64.b64encode(self.seal(json.dumps(hidden, ensure_ascii=False))).decode()
        return json.dumps(kept, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

    def open_json(self, text):
        if type(text) is str and len(text) <= 2 * KEEP_OPENED[0] and SEALED_KEY in text:
            return self._open_json_kept(text)
        return self._open_json(text)

    def _open_json(self, text):
        found = _envelope(text)
        if not found:
            return text
        value, raw = found
        del value[SEALED_KEY]
        hidden = json.loads(self._open(raw))
        return json.dumps({**value, **hidden}, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

    def open_json_object(self, text):
        """Read sealed or plain JSON directly as an object, without serializing an opened copy."""
        try:
            value = json.loads(self.open(text) or '{}')
        except (TypeError, json.JSONDecodeError):
            return {}
        return open_member(value, self) if isinstance(value, dict) else {}

    def open_any(self, value):
        if type(value) is bytes:
            # a plain vector's length is a multiple of four, or one more, so none is taken for a sealed one
            return self.open_vector(value) if len(value) % 4 == 3 and value.startswith(VECTOR_MAGIC) else self.open(value)
        if type(value) is str:
            return self.open_json(value)
        return value

    def words(self, text):
        """The keyword index's words: as SQLite's unicode61 splits and folds them, then keyed-hashed."""
        text = self.open_any(text)
        if not isinstance(text, str):
            return text
        return ' '.join([self._word(w) for w in WORD.findall(folded(text))])

    def words_and_pairs(self, text):
        """The same, with the pairs of signs of text written without spaces (machine/unspaced.py)."""
        text = self.open_any(text)
        if not isinstance(text, str) or text.isascii() or not unspaced.HAS(text := folded(text)):
            return self.words(text)
        return ' '.join([self._word(w) for w in (*WORD.findall(text), *unspaced.index_words(text))])

    def key_hash(self, text):
        """A short keyed hash of a text, to match it again without keeping it (an email file's key, machine/search/attachment_passages.py)."""
        return self._word(str(text))

    def mark_key(self):
        """The key of the Graph's own marks (machine/graph/lists.py): a person or conversation found again by it, never read from it."""
        return hashlib.blake2b(key=self._index, person=b'mc1-graph', digest_size=32).digest()

    def _word(self, word):
        return base64.b32encode(hashlib.blake2b(word.encode(), key=self._index, digest_size=8).digest()).decode().rstrip('=').lower()


def folded(text):
    """A text without its accents, casefolded. Only what isn't ASCII is looked at a character at a time: the search's triggers
    run this over every text a write changes, with the write lock held."""
    if text.isascii():
        return text.lower()
    return NOT_ASCII.sub(lambda c: '' if unicodedata.combining(c[0]) else c[0], unicodedata.normalize('NFKD', text)).casefold()


def is_sealed(value):
    return type(value) is bytes and value.startswith((MAGIC, PACKED_MAGIC))


def is_packed(value):
    """A sealed value that was compressed first (Sealer.seal_packed)."""
    return type(value) is bytes and value.startswith(PACKED_MAGIC)


def is_sealed_bytes(data):
    return type(data) is bytes and data.startswith(FILE_MAGIC) and len(data) >= len(FILE_MAGIC) + NONCE + TAG


def is_sealed_file(path):
    try:
        with open(path, 'rb') as handle:
            return handle.read(len(FILE_MAGIC)) == FILE_MAGIC
    except OSError:
        return False


def is_sealed_inbox(value):
    return type(value) is str and value.startswith(INBOX)


def open_inbox(sealer, value):
    """Opens text the Gateway's plugin sealed (INBOX); plain text passes. Sealed text without the key is an error."""
    if is_sealed_inbox(value) and not sealer:
        raise SealError(f'A sealed notification waits but {KEY_NAME} is missing')
    return sealer.open_inbox(value) if sealer else value


def is_sealed_json(value):
    return _envelope(value) is not None


def _envelope(value):
    """(the object, its sealed blob) for sealed JSON, else None. Parsed once for the check and the open alike: every
    row read opens its JSON columns, and parsing and decoding each twice was a large part of a status poll."""
    if type(value) is not str or SEALED_KEY not in value or not value.lstrip().startswith('{'):
        return None
    try:
        parsed = json.loads(value)
        raw = _sealed_member(parsed.get(SEALED_KEY))
    except (ValueError, AttributeError):
        return None
    return (parsed, raw) if raw else None


def open_member(value, sealer):
    """A JSON object as stored, with what is sealed in it opened in place."""
    if sealer and (raw := _sealed_member(value.get(SEALED_KEY))):
        value.update(json.loads(sealer._open(raw)))
        value.pop(SEALED_KEY, None)
    return value


def opened_member(text, sealer):
    """(the object, the texts it was read from) of JSON as stored: as open_json and json.loads give it, without writing
    the opened object out and parsing it again. Its texts together hold every value in it."""
    value = json.loads(text)
    raw = _sealed_member(value.get(SEALED_KEY)) if sealer and SEALED_KEY in text and isinstance(value, dict) else None
    if not raw:
        return value, (text,)
    hidden = sealer._open(raw)
    del value[SEALED_KEY]
    value.update(json.loads(hidden))
    return value, (text, hidden)


def _sealed_member(marker):
    try:
        raw = base64.b64decode(marker, validate=True) if isinstance(marker, str) else b''
    except ValueError:
        return None
    return raw if is_sealed(raw) else None


def match(db, words, joiner):
    # `db`: a connection or the Store; either carries the sealer when the database is sealed
    """An FTS MATCH expression for these search words, each a phrase; hashed when the database is sealed."""
    sealer = getattr(db, 'sealer', None) if getattr(db, 'protected', False) else None
    phrases = []
    for word in words:
        if sealer:
            hashed = sealer.words(word)
            if hashed and not word.isascii() and (parts := unspaced.asked(folded(word))):  # as one word, and by its pairs of signs
                pairs = ' AND '.join('"' + ' '.join(map(sealer.key_hash, part)) + '"' for part in parts)
                phrases.append(f'("{hashed}" OR ({pairs}))' if pairs != f'"{hashed}"' else pairs)
            elif hashed:
                phrases.append('"' + hashed + '"')
        else:
            phrases.append('"' + word.replace('"', '""') + '"')
    return joiner.join(phrases)


def plain_leaks(event, state=None, run=4):
    """Message text that would be stored in the clear: a run of `run` words of the event's title or body found in what
    stays readable (its source id and kind, plain metadata other than sender and recipients, the source's cursor).
    The connector tests run with MESSAGE_SEAL_AUDIT=1, which makes commit_page refuse such an event."""
    def words(value):
        return WORD.findall(json.dumps(value, ensure_ascii=False).casefold() if not isinstance(value, str) else value.casefold())
    text = words(event.get('title') or '') + ['\0'] + words(event.get('body') or '')
    runs = {tuple(text[i:i + run]) for i in range(len(text) - run + 1) if '\0' not in text[i:i + run]}
    if not runs:
        return []
    plain = {'source_id': event.get('source_id'), 'kind': event.get('kind'), 'cursor': state,
             **{f'metadata.{k}': v for k, v in (event.get('metadata') or {}).items() if k in PLAIN_METADATA - {'from', 'to'}}}
    if str(event.get('kind') or '').startswith(SYSTEM_KINDS):
        return []
    found = []
    for name, value in plain.items():
        seen = words(value) if value is not None else []
        if any(tuple(seen[i:i + run]) in runs for i in range(len(seen) - run + 1)):
            found.append(name)
    return found


class Connection(sqlite3.Connection):
    sealer, protected = None, False


def attach(db, sealer):
    """Let this connection read and write sealed values: functions for the triggers, and rows that open themselves."""
    db.sealer = sealer
    if not sealer:
        return db
    db.create_function('mc_seal', 1, sealer.seal)
    db.create_function('mc_is_sealed_json', 1, is_sealed_json, deterministic=True)
    db.create_function('mc_seal_json', 2, lambda text, column: sealer.seal_json(text, plain_keys(column)))
    db.create_function('mc_words', 1, sealer.words, deterministic=True)
    db.create_function('mc_pairs', 1, sealer.words_and_pairs, deterministic=True)
    opened = sealer.open_any

    def row(cursor, values):
        if any(type(v) is bytes or (type(v) is str and v[:1] == '{') for v in values):
            values = tuple(opened(v) for v in values)
        return sqlite3.Row(cursor, values)
    db.row_factory = row
    return db


def plain_keys(column):
    """`column` is 'table.column'."""
    if column in ('events.metadata', 'event_versions.metadata'):
        return PLAIN_METADATA
    return next((plain for t, c, plain in DERIVED_JSON if f'{t}.{c}' == column), frozenset())


# ------------------------------------------------------------------ the database's state

SEARCH_PLAIN = {
    'search_insert': "CREATE TRIGGER search_insert AFTER INSERT ON events BEGIN\n"
                     "  INSERT INTO event_search(rowid,title,body) VALUES(new.id,new.title,new.body); END",
    'search_update': "CREATE TRIGGER search_update AFTER UPDATE OF title,body ON events BEGIN\n"
                     "  INSERT INTO event_search(event_search,rowid,title,body) VALUES('delete',old.id,old.title,old.body);\n"
                     "  INSERT INTO event_search(rowid,title,body) VALUES(new.id,new.title,new.body); END",
    'search_delete': "CREATE TRIGGER search_delete AFTER DELETE ON events BEGIN\n"
                     "  INSERT INTO event_search(event_search,rowid,title,body) VALUES('delete',old.id,old.title,old.body); END"}
SEARCH_TABLE_PLAIN = "CREATE VIRTUAL TABLE event_search USING fts5(title,body,content='events',content_rowid='id')"
SEARCH_TABLE_SEALED = "CREATE VIRTUAL TABLE event_search USING fts5(title,body,content='')"
SEARCH_SEALED = {name: sql.replace('new.title', 'mc_words(new.title)').replace('new.body', 'mc_words(new.body)')
                 .replace('old.title', 'mc_words(old.title)').replace('old.body', 'mc_words(old.body)')
                 for name, sql in SEARCH_PLAIN.items()}
# Once the database has text written without spaces: a message from the mark on is indexed with its pairs of signs, an earlier
# one as above (machine/unspaced.py)
_PAIRED = "CASE WHEN {row}.id>=(SELECT n FROM data_stamps WHERE name='search_pairs') THEN mc_pairs({row}.{column}) ELSE mc_words({row}.{column}) END"
SEARCH_PAIRS = {name: re.sub(r'mc_words\((new|old)\.(title|body)\)', lambda m: _PAIRED.format(row=m[1], column=m[2]), sql) for name, sql in SEARCH_SEALED.items()}


def _tables(db):
    return {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}


def _columns(db, table):
    return {r[1] for r in db.execute(f'PRAGMA table_info({table})')}


def sealed_columns(db):
    """[(table, column, json plain keys or None)] present in this database."""
    tables, out = _tables(db), []
    if 'events' in tables:
        out += [('events', 'title', None), ('events', 'body', None), ('events', 'metadata', PLAIN_METADATA)]
    if 'event_versions' in tables:  # an event's earlier readings, copied as stored: sealed the same way (machine/store/event_versions.py)
        out += [('event_versions', 'title', None), ('event_versions', 'body', None), ('event_versions', 'metadata', PLAIN_METADATA)]
    for table, columns in DERIVED.items():
        if table in tables:
            present = _columns(db, table)
            out += [(table, c, None) for c in columns if c in present]
    for table, column, plain in DERIVED_JSON:
        if table in tables and column in _columns(db, table):
            out.append((table, column, plain))
    return out


# Every sealed column's statements, written out from this module's own lists (sealed_columns keeps those the database has):
# {(table, column): text}. The guards' text is on record by its hash (seal_backfills): changed, every column is read again.
_ALL_SEALED = ([(t, c, c == 'metadata') for t in ('events', 'event_versions') for c in ('title', 'body', 'metadata')]
               + [(t, c, False) for t, cs in DERIVED.items() for c in cs] + [(t, c, True) for t, c, _ in DERIVED_JSON])
COLUMN_ROWS = 500  # values of a column read at a time: a whole column of a large mailbox is hundreds of megabytes
_SEALED_VALUE = {(t, c): f"mc_seal_json({c},'{t}.{c}')" if j else f'mc_seal({c})' for t, c, j in _ALL_SEALED}
_IN_THE_CLEAR = {(t, c): f"typeof(new.{c})='text' AND new.{c} IS NOT mc_seal_json(new.{c},'{t}.{c}')" if j else f"typeof(new.{c})='text' AND new.{c}!=''"
                 for t, c, j in _ALL_SEALED}
# Triggers that seal whatever reaches the table in the clear, from any code path
_GUARDS = {(t, c): (f"CREATE TRIGGER mc_{t}_{c}_insert AFTER INSERT ON {t} WHEN {_IN_THE_CLEAR[(t, c)]} BEGIN "
                    f"UPDATE {t} SET {c}={_SEALED_VALUE[(t, c)]} WHERE rowid=new.rowid; END",
                    f"CREATE TRIGGER mc_{t}_{c}_update AFTER UPDATE OF {c} ON {t} WHEN {_IN_THE_CLEAR[(t, c)]} BEGIN "
                    f"UPDATE {t} SET {c}={_SEALED_VALUE[(t, c)]} WHERE rowid=new.rowid; END")
           for t, c, _ in _ALL_SEALED}
_FIRST_ROWS = {(t, c): f'SELECT rowid,{c} FROM {t} ORDER BY rowid LIMIT ?' for t, c, _ in _ALL_SEALED}
_NEXT_ROWS = {(t, c): f'SELECT rowid,{c} FROM {t} WHERE rowid>? ORDER BY rowid LIMIT ?' for t, c, _ in _ALL_SEALED}
_PUT = {(t, c): f'UPDATE {t} SET {c}=? WHERE rowid=?' for t, c, _ in _ALL_SEALED}
_CLEAR = {(t, c): f"SELECT rowid,{c} FROM {t} WHERE typeof({c})='text' AND {c}!=''" + (f' AND mc_is_sealed_json({c})=0' if j else '')
          for t, c, j in _ALL_SEALED}
WHOLE = {(t, c): f'SELECT {c} FROM {t}' for t, c, _ in _ALL_SEALED}  # every value of a column (machine/store/core.py check_sealed)
# A few sealed values of a column (message_keyring.sealed_checks)
SOME_SEALED = {(t, c): f'SELECT {c} FROM {t} WHERE ' + (f"typeof({c})='text' AND instr({c},'{SEALED_KEY}')" if j else f"typeof({c})='blob'") + ' LIMIT 3'
               for t, c, j in _ALL_SEALED}


def _guard_sql(table, column):
    return _GUARDS[(table, column)]


def triggers(db):
    return {r[0]: r[1] for r in db.execute("SELECT name,sql FROM sqlite_master WHERE type='trigger'")}


def is_protected(db):
    return any(name.startswith('mc_') for name in triggers(db))


_INDEXED = {'plain': 'INSERT INTO event_search(rowid,title,body) SELECT id,title,body FROM events',
            'words': 'INSERT INTO event_search(rowid,title,body) SELECT id,mc_words(title),mc_words(body) FROM events',
            'pairs': 'INSERT INTO event_search(rowid,title,body) SELECT id,mc_pairs(title),mc_pairs(body) FROM events'}


def _set_search(db, sealed):
    if 'event_search' not in _tables(db):
        return
    pairs = sealed and unspaced.on(db) is not None
    if not pairs:
        unspaced.forget(db)
    wanted = SEARCH_PAIRS if pairs else SEARCH_SEALED if sealed else SEARCH_PLAIN
    for name in wanted:
        db.execute(f'DROP TRIGGER IF EXISTS {name}')
    # Made anew from the table: the old index's words (in the clear, or hashed) go with it. Sealed, the index keeps no
    # link to the table's text (contentless), so nothing in SQLite reads the sealed columns through it.
    db.execute('DROP TABLE event_search')
    db.execute(SEARCH_TABLE_SEALED if sealed else SEARCH_TABLE_PLAIN)
    for sql in wanted.values():
        db.execute(sql)
    db.execute(_INDEXED['pairs' if pairs else 'words' if sealed else 'plain'])
    if pairs:
        unspaced.reached(db, 0)  # every message has them now
    db.execute("INSERT INTO event_search(event_search) VALUES('optimize')")


def rebuild_search(db):
    """The keyword index made anew from the events as they are (after rows went: its words go with them)."""
    _set_search(db, is_protected(db))


def ensure_triggers(db):
    """A sealed database keeps its guards and hashed index triggers, also after a migration remade a table."""
    present = triggers(db)
    for table, column, plain in sealed_columns(db):
        for sql in _guard_sql(table, column):
            name = sql.split()[2]
            if name not in present:
                try:
                    _forget(db, table, column, plain)  # remade: what the column got without it is read again
                    db.execute(sql)
                except sqlite3.OperationalError as error:
                    # another thread's connect made this guard while this one waited for the write lock: it is there
                    if f'trigger {name} already exists' not in str(error):
                        raise
    _search_triggers(db, present)


def index_pairs(db):
    """From the next message on the index holds the pairs of signs too (machine/app/unspaced_step.py). In the caller's transaction."""
    unspaced.turn_on(db)
    _put_triggers(db, SEARCH_PAIRS, {})


def index_again(db, rowid, title, body):
    """A message there already, now with its pairs. In the caller's transaction, which also moves the mark past it."""
    words, pairs = db.sealer.words, db.sealer.words_and_pairs
    db.execute("INSERT INTO event_search(event_search,rowid,title,body) VALUES('delete',?,?,?)", (rowid, words(title), words(body)))
    db.execute('INSERT INTO event_search(rowid,title,body) VALUES(?,?,?)', (rowid, pairs(title), pairs(body)))


def _wanted_search(db):
    return SEARCH_SEALED if unspaced.on(db) is None else SEARCH_PAIRS


def _search_triggers(db, present):
    wanted = _wanted_search(db)
    if 'event_search' not in _tables(db) or all(present.get(name) == sql for name, sql in wanted.items()):
        return
    if wanted is SEARCH_PAIRS:  # an earlier version, after a rollback, wrote without pairs meanwhile: gone through again
        unspaced.turn_on(db)
    _put_triggers(db, wanted, present)


def _put_triggers(db, wanted, present):
    for name in ('search_insert', 'search_update', 'search_delete'):  # all of SEARCH_PLAIN
        if present.get(name) != wanted[name]:
            db.execute(f'DROP TRIGGER IF EXISTS {name}')
            db.execute(wanted[name])


# A sealed column whose guards (as defined now) were in place before all it held was sealed, by its guards' hash. A guard
# seals every write that comes after it, so such a column is never read whole again; a guard with no row here (a table
# made later, a guard remade, a sealing that stopped halfway) is, once, by guard_column.
SEALED_THROUGH = 'CREATE TABLE IF NOT EXISTS seal_backfills(guard_hash TEXT PRIMARY KEY)'
BACKFILL_ROWS = 2000  # rowids read at a time; a write lock only for the few rows found in the clear
# guard_column's statements per sealed column: fixed text built from this module's own lists, never a caller's string.
# (max rowid, one range of rows still in the clear, write one back only if it is still the same)
_BACKFILL_SQL = {
    (t, c): (f'SELECT max(rowid) FROM "{t}"',
             f'SELECT rowid,"{c}" FROM "{t}" WHERE rowid>? AND rowid<=? AND typeof("{c}")=\'text\' AND "{c}"!=\'\''
             + (f' AND mc_is_sealed_json("{c}")=0' if j else ''),
             f'UPDATE "{t}" SET "{c}"=? WHERE rowid=? AND "{c}" IS ?')
    for t, c, j in _ALL_SEALED}


def _guard_hash(table, column, plain):
    return hashlib.sha256('\n'.join(_guard_sql(table, column)).encode()).hexdigest()


def unguarded(db):
    """The sealed columns not yet on record as guarded and sealed through, or whose guards differ from today's."""
    present = triggers(db)
    done = {r[0] for r in db.execute('SELECT guard_hash FROM seal_backfills')} if 'seal_backfills' in _tables(db) else set()
    return [(t, c, p) for t, c, p in sealed_columns(db)
            if _guard_hash(t, c, p) not in done or any(present.get(s.split()[2]) != s for s in _guard_sql(t, c))]


def _forget(db, table, column, plain):
    """The column is no longer on record as sealed through (its guards are being remade: in the caller's transaction)."""
    if 'seal_backfills' in _tables(db):
        db.execute('DELETE FROM seal_backfills WHERE guard_hash=?', (_guard_hash(table, column, plain),))


def _table_made(db, table):
    """The table as made (its SQL and first page): a migration that rebuilds it changes this."""
    return db.execute("SELECT sql, rootpage FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()


def record_guarded(db, columns):
    """These columns are guarded and hold nothing in the clear (in the caller's transaction)."""
    db.execute(SEALED_THROUGH)
    db.executemany('INSERT OR IGNORE INTO seal_backfills(guard_hash) VALUES(?)', [(_guard_hash(*c),) for c in columns])


def guard_column(db, table, column, plain):
    """Today's guards on one sealed column, then what it held from before sealed, then that on record: the record comes
    last, so a sealing that stops halfway (a restart, a locked database) is done again from the start next time. Rows
    are read a range at a time without the write lock; a row found in the clear is sealed only if it is still the same.
    Returns how many were sealed."""
    try:
        top_sql, rows_sql, update_sql = _BACKFILL_SQL[(table, column)]
    except (KeyError, TypeError):
        raise ValueError(repr((table, column))) from None  # not a sealed column of this module's lists
    present = triggers(db)
    wanted = _guard_sql(table, column)
    if any(present.get(s.split()[2]) != s for s in wanted):
        db.execute('BEGIN IMMEDIATE')
        try:  # the old record goes with the old guards, in the same transaction: a sealing cut short is done again
            _forget(db, table, column, plain)
            for sql in wanted:
                name = sql.split()[2]
                if present.get(name) != sql:
                    db.execute(f'DROP TRIGGER IF EXISTS {name}')
                    db.execute(sql)
            db.execute('COMMIT')
        except BaseException:
            db.execute('ROLLBACK')
            raise
    made = _table_made(db, table)
    sealer, found = db.sealer, 0
    top = db.execute(top_sql).fetchone()[0] or 0
    for low in range(0, top, BACKFILL_ROWS):
        changes = []
        for rowid, value in db.execute(rows_sql, (low, low + BACKFILL_ROWS)).fetchall():
            new = sealer.seal_json(value, plain) if plain is not None else sealer.seal(value)
            if new != value:
                changes.append((new, rowid, value))
        if changes:
            with db:
                found += sum(db.execute(update_sql, change).rowcount for change in changes)
    db.execute('BEGIN IMMEDIATE')
    try:  # on record only if the table and its guards stayed as they were while it was read (checked under the lock)
        now = triggers(db)
        if _table_made(db, table) == made and all(now.get(sql.split()[2]) == sql for sql in wanted):
            record_guarded(db, [(table, column, plain)])
        db.execute('COMMIT')
    except BaseException:
        db.execute('ROLLBACK')
        raise
    return found


def seal_new(db):
    """Guard and seal through every sealed column not on record (guard_column), then the index triggers. Returns how
    many values were sealed."""
    found = sum(guard_column(db, *c) for c in unguarded(db))
    present = triggers(db)
    if any(present.get(name) != sql for name, sql in _wanted_search(db).items()) and 'event_search' in _tables(db):
        with db:
            _search_triggers(db, present)
    return found


KEEP_OUT = 'experiment_todo_'  # triggers that let nothing rewrite a to-do's words (machine/experiments/ledger.py)


@contextlib.contextmanager
def _same_words(db):
    """Around sealing or opening every value in place: the words stay the same, so the triggers that refuse other words are
    taken off for it and put back exactly as they were. On the live database that is one transaction (message_protection):
    nobody else sees it without them, and a change that fails has them too. An export and a restore open a copy of their
    own, thrown away when it fails."""
    kept = {name: sql for name, sql in triggers(db).items() if name.startswith(KEEP_OUT)}
    for name in kept:
        db.execute(f'DROP TRIGGER {name}')
    yield
    for sql in kept.values():
        db.execute(sql)


def _values(db, table, column):
    """(rowid, value) of every row, a part at a time: its reader may write the rows it got (a rowid never changes)."""
    rows = db.execute(_FIRST_ROWS[(table, column)], (COLUMN_ROWS,)).fetchall()
    while rows:
        yield from rows
        rows = db.execute(_NEXT_ROWS[(table, column)], (rows[-1][0], COLUMN_ROWS)).fetchall()


STAYED_SEALED = 'A value stayed sealed: this connection has no key'


def leftovers(db, seal=False):
    """How many values a sealed database still holds in the clear (0 when protection is complete). With `seal`, seals
    them: a table made after the database was sealed (joining a Fleet, say) is covered from then on."""
    sealer, found = db.sealer, 0
    for table, column, plain in sealed_columns(db):
        rows = db.execute(_CLEAR[(table, column)]).fetchall()
        for rowid, value in rows:
            new = sealer.seal_json(value, plain) if plain is not None else sealer.seal(value)
            if new != value:
                found += 1
                if seal:
                    db.execute(_PUT[(table, column)], (new, rowid))
    return found
