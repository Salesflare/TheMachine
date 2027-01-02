"""The Store's core (refactor PR 13, the first Store step): opening the database, its schema (the DDL in __init__, as
is), message protection (sealing, the safety copy, restores) and the purges of excluded sources, connect and
checkpoint. assistant.py's Store subclasses StoreCore and keeps the rest of its methods until they move here by table
group (machine/store/ mixins, docs/code-map.md). Moved out of assistant.py as is."""
import contextlib
import datetime as dt
import hashlib
import html
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import threading
import time

from machine.runs import activity
from machine.runs import activity_log
from machine import ai_access, todo_states
from machine.people import bounces
from machine import chat_files
import chat_model
from machine.learning import corrections
import deletion_reach
from machine.search import asked_vectors, embeddings, newest
from machine.sources import enrichment
from machine import error_feed
from machine.runs import experience
from machine.runs import quotes_left
from machine.people import follow_ups
from machine.graph import core as graph
from machine.graph import boards as graph_boards
from machine.fleet import handoff_mail
from machine import grant_history
from machine import voice_prefs
import help_topics
from machine.skills import learned as learned_skills
import linkedin_sequences
from machine.sources import chat_groups
from machine.learning import loop as learning_loop
from machine import action_basis
from machine.config import LOG
from machine.sources import browser_history, imessage, obsidian
from machine.sources.gmail import LATE_DAYS as MAIL_LATE_DAYS, late_line as mail_late_line
from machine.sources.exclusions import calendar_title_excluded, email_subject_excluded, excluded_by_rules, routine_rules
from machine.graph import fill as graph_fill
from machine.store import coverage_spans, event_versions, history as history_store
from machine.store.profile import QUALITY_TABLES
from machine.store import ahead_hold, ai_asks, archive_on_done, decision_rows, inbox_areas, inbox_state, review_whys, send_later, thread_snoozes, todo_moves
from machine.store import action_outcomes, browsing_refs, event_counts, findings, kinds_held, list_refs, mail_met, mail_spacing, proposals, row_sides, said_days, schema_version
from machine.search import recall_index
from machine.store import runtime_items, todo_context, tool_server_use
from machine.store.views import CARD_TABLES
from machine import stamps
from machine.bot import jobs as bot_jobs
from machine.store import main_chat, telegram_said
from machine.text import QUOTED_HISTORY_KEPT, encoded, open_copy, seal_copy, trim_quoted_history
from machine.timing import StoreConnection, _REQUEST_TIMING, _ROUND, aside
from machine.routines import inbox_cleanup, mail_cleanup, spam_auto
from machine.routines import reading_digest
from machine.routines import discoveries
from machine.fleet import meet_link
from machine.learning import memory_use
from machine.runs import run_record
from machine.runs import run_stamp
from machine.runs import note_history
from machine.runs import result_files
from machine.search import result_search
from machine import message_seal
from machine.store import seal_all
from machine.briefings import prep as meeting_prep
from machine.knowledge import note_pages
from machine.search import passages
from machine.search import attachment_passages
from machine.admin import papers as admin_papers
from machine.knowledge import school_days, trip_notes
from machine.upkeep import pacing
from machine.people import leaddelta as leaddelta_people
from machine.sources import detail_sources
from machine.people import person_summary
from machine.people import departures, signature_details
import portable
from machine.runs import preparation_state
from machine.todos import recurring
from machine.routines import asked as routine_asks
from machine.routines import core as routines
import retention
from machine import talk_live
from machine.fleet import task_pages
from machine.todos import task_sync
from machine.learning import team_learnings
from timeutil import now
from machine.sources import whatsapp_hd
from machine.sources import whatsapp_images
from machine.sources import whatsapp_voice
import timeutil


def check_sealed(db):
    for table, column, _ in message_seal.sealed_columns(db):
        for _ in db.execute(message_seal.WHOLE[(table, column)]):
            pass


def forget_learned(db, facts, todos=(), decisions=(), accounts=(), before='9999'):
    """Of these facts, the ones nothing that stays says go for good (facts.leave): what they rest on goes, or is gone already."""
    from machine.store.facts import leave
    gone = set(facts) - leave(db, facts, todos, decisions, accounts, before)
    if gone:
        experience.forget_facts(db, gone)
        deletion_reach.gone(db, 'fact', gone)


def exclude_sources(db, account, source_ids, reason='account_content_filter', later=None):
    """later: a list that gets what ties tool calls and run evidence to them (experience.forget_quoting's found and tied), for
    a caller that clears those once this transaction commits: matching them takes seconds, and every other writer waited."""
    source_ids = set(source_ids)
    from machine.sources.coding_chats import ACCOUNT_IDS, parts
    if source_ids and account in ACCOUNT_IDS:  # a session's id stands for all its notes
        source_ids |= {r['source_id'] for sid in source_ids if ':' not in sid for r in parts(db, account, sid)}
        _forget_coding_cursors(db, account, source_ids)
    removed = set()
    for source_id in source_ids:
        row = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?',
                         (account, source_id)).fetchone()
        if row:
            removed.add(row['id'])
    taken_out = reason != 'notification_update_merged'  # taken out, not merged into a newer reading of itself
    found = experience.messages(db, removed) if removed and taken_out else {}  # what ties run detail to them, read before they go
    if removed and taken_out:  # which were private, before their thread's marks go with them (the knowledge export)
        from machine.knowledge import core as knowledge
        knowledge.mark_private_gone(db, removed, now())
        result_search.events_gone(db, removed)  # what a result rested on: no longer found, before the to-do's link goes
    for event_id in removed:
        db.execute('DELETE FROM events WHERE id=?', (event_id,))
    if removed and taken_out and account in ACCOUNT_IDS:  # a chat with an AI that goes takes what was learned from it (machine/learning/learn_ai_chats.py)
        from machine.store.facts import from_messages
        forget_learned(db, {fact for fact, event in from_messages(db) if event in removed})
    if removed:
        # Keep historical review receipts, but clearly mark evidence that
        # the owner excluded. No source text is retained in these receipts.
        held = list_refs.keys(db, 'analyses', 'items', removed)  # the reviews that had them, by index: a store has thousands
        for review in (db.execute('SELECT id,items FROM analyses').fetchall() if held is None else
                       db.execute('SELECT id,items FROM analyses WHERE id IN (SELECT value FROM json_each(?)) ORDER BY rowid', (json.dumps(sorted(held)),)).fetchall()):
            items = json.loads(review['items'])
            if any(item['id'] in removed for item in items):
                for item in items:
                    if item['id'] in removed:
                        item['excluded'] = reason
                db.execute('UPDATE analyses SET items=? WHERE id=?', (encoded(items), review['id']))
                review_whys.drop(db, review['id'], removed)
        if taken_out:  # their first-pass verdicts, memory-use lines, and the tool calls and run evidence tied to them, which no clock clears
            if later is None:
                experience.forget_messages(db, found)
            else:
                later.append((found, experience.ties(db, found)))
                experience.forget_events(db, set(found))
            proposals.events_gone(db, removed)  # what was proposed from them loses its words
            deletion_reach.gone(db, 'message', removed, origins=dict.fromkeys(removed, account))  # every other row tied to them (inventory.LINKS)
    return len(removed)


def checkpoint(db, account):
    row = db.execute('SELECT state FROM checkpoints WHERE account_id=?', (account,)).fetchone()
    return json.loads(row[0]) if row else None


def _forget_coding_cursors(db, account, source_ids, *, clear_at=None):
    from machine.sources.coding_chats import checkpoint_state, session_key
    if not db.in_transaction:
        db.execute('BEGIN IMMEDIATE')
    source_ids = {sid.partition(':')[0] for sid in source_ids}
    state = checkpoint_state(checkpoint(db, account))
    erased = state.setdefault('erased', {})
    if clear_at is not None:
        erased.update({cur['session']: True for cur in state['scan'].values() if cur.get('session')})
        state.update(scan={}, sessions={}, cleared_at=max(clear_at, state.get('cleared_at', '')))
    else:
        keys = {session_key(sid) for sid in source_ids}
        erased.update(dict.fromkeys(keys, True))
        state['scan'] = {key: cur for key, cur in state['scan'].items() if cur.get('session') not in keys}
        for sid in source_ids:
            state['sessions'].pop(sid.lower(), None)
    db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?) ON CONFLICT(account_id) DO UPDATE SET state=excluded.state',
               (account, encoded(state)))


def fix_done(db, name):
    """A one-time fix by this name already ran (store_fixes)."""
    db.execute('CREATE TABLE IF NOT EXISTS store_fixes(name TEXT PRIMARY KEY,at TEXT NOT NULL)')
    return bool(db.execute('SELECT 1 FROM store_fixes WHERE name=?', (name,)).fetchone())


# Where a row names a person or an organization by a string, and the column next to it for their permanent id
# (machine/store/entities.py, entity_ids, off by default): (table, the string's column, the id's column). The columns
# are only made on a Machine that turned entity_ids on, and nothing reads them yet. record_changes is a record's
# timeline (machine/people/crm.py): the history that names someone.
ENTITY_REFS = (('promises', 'who', 'entity_id'), ('fact_about', 'node_id', 'entity_id'), ('suggestions', 'org', 'org_entity_id'),
               ('record_changes', 'node_id', 'entity_id'))
# Where a row names a project by its name, and the column next to it for the project's own id (projects.id, which a
# project keeps through a rename): the same rules as ENTITY_REFS, with entity_ids on. A to-do keeps its project by name.
PROJECT_REFS = (('suggestions', 'project', 'project_id'),)
LINK_ENTITY = {table: f'UPDATE {table} SET {column}=? WHERE rowid=? AND {column} IS NULL' for table, _, column in ENTITY_REFS}
LINK_PROJECT = {(table, column): f'UPDATE {table} SET {column}=? WHERE rowid=? AND {column} IS NULL' for table, _, column in PROJECT_REFS}


def entity_columns(db):
    """Adds each ENTITY_REFS and PROJECT_REFS id column that is missing (a table that isn't there is skipped), with a
    trigger that clears the id when its row's name changes, so the next build sets the one of the new name: every
    writer of the name is covered without knowing of the id."""
    for refs, kind, prefix in ((ENTITY_REFS, 'TEXT', 'entity_ref'), (PROJECT_REFS, 'INTEGER', 'project_ref')):
        for table, name, column in refs:
            have = {r[1] for r in db.execute(f'PRAGMA table_info({table})')}
            if have and column not in have:
                db.execute(f'ALTER TABLE {table} ADD COLUMN {column} {kind}')
            if have:
                db.execute(f'CREATE TRIGGER IF NOT EXISTS {prefix}_{table} AFTER UPDATE OF {name} ON {table} WHEN old.{name} IS NOT new.{name} '
                           f'BEGIN UPDATE {table} SET {column}=NULL WHERE rowid=new.rowid; END')


def entity_link(db, table, pairs, column=None):
    """Sets a row's permanent id once: pairs of (entity id, rowid). A row that has one keeps it, whatever is passed.
    column: a PROJECT_REFS one (a project's id); else the table's ENTITY_REFS column."""
    db.executemany(LINK_ENTITY[table] if column is None else LINK_PROJECT[table, column], pairs)


def entity_unlink(db, gone):
    """Takes these entity ids off every row that carries one (Delete permanently). Returns how many rows."""
    count = 0
    for table, _, column in ENTITY_REFS:
        if column in {r[1] for r in db.execute(f'PRAGMA table_info({table})')}:
            count += sum(db.execute(f'UPDATE {table} SET {column}=NULL WHERE {column}=?', (entity,)).rowcount for entity in gone)
    return count


OWN_SLACK_IDS = 'own_slack_ids'  # enrich_prefs: every Slack user ID of the owner's ever connected (StoreCore.own_slack_ids)


class StoreCore:
    """The database: one per Machine. Store (assistant.py) adds the methods by table group."""

    exclusions = {}  # account id -> owner exclude rules, set by App from config

    # How long a connection waits for another's write before it fails (sqlite3 timeout): every writer, a press on a
    # to-do too. Background work keeps its write transactions far shorter (history: HISTORY_WRITE events at a time)
    BUSY_TIMEOUT = 20

    owner_user_ids = set()  # The owner's own chat user IDs (Slack), set by App (own_slack_ids)

    accounts = []  # configured accounts with their boundaries, set by App (Work/Personal labels)

    config = {}  # the service's config, set by App (browser and dashboard addresses for a card waiting on a sign-in)

    code_version = None  # the running code's version, set by watch_faults (error reports carry it)

    def __init__(self, path, protect=None):
        """`protect`: seal message contents (True), open them again (False), or keep what the database has (None).
        See machine/message_seal.py."""
        self.path = Path(path).expanduser()
        self.path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        key = message_seal.load_key(self.path)
        self.sealer = message_seal.Sealer(key) if key else None
        self._seal_key = key  # for a process of its own (machine/shared_graph/apart.py, machine/graph/apart.py), over a pipe only
        self.protected, self._sealed_schema, self._guarding = False, None, threading.Lock()
        self.preparation_wake = threading.Event()  # a run was queued (_wake_runs)
        with self.connect() as db:
            db.executescript('''
              PRAGMA journal_mode=WAL;
              CREATE TABLE IF NOT EXISTS facts(id INTEGER PRIMARY KEY,text TEXT NOT NULL,decision_id TEXT NOT NULL,suggestion_id TEXT,created_at TEXT NOT NULL,removed_at TEXT);
              CREATE TABLE IF NOT EXISTS push_subscriptions(endpoint TEXT PRIMARY KEY,p256dh TEXT NOT NULL,auth TEXT NOT NULL,created_at TEXT NOT NULL,last_status INTEGER,last_sent_at TEXT);
              CREATE TABLE IF NOT EXISTS android_inbox(id TEXT PRIMARY KEY,payload TEXT NOT NULL,received_at TEXT NOT NULL);
              CREATE TABLE IF NOT EXISTS android_receipts(id TEXT PRIMARY KEY,account_id TEXT NOT NULL,processed_at TEXT NOT NULL);
              CREATE TABLE IF NOT EXISTS android_feed_health(id INTEGER PRIMARY KEY,last_checked TEXT,last_recorded TEXT,error TEXT);
              CREATE TABLE IF NOT EXISTS phone_devices(id TEXT PRIMARY KEY,token_hash TEXT NOT NULL,label TEXT NOT NULL,created_at TEXT NOT NULL,
                last_seen TEXT,received INTEGER NOT NULL DEFAULT 0,ended_at TEXT,ended_why TEXT,access_off_at TEXT,
                notes_declined INTEGER NOT NULL DEFAULT 0);
              CREATE INDEX IF NOT EXISTS phone_devices_token ON phone_devices(token_hash);
              CREATE TABLE IF NOT EXISTS events(
                id INTEGER PRIMARY KEY AUTOINCREMENT, account_id TEXT NOT NULL, source_id TEXT NOT NULL,
                kind TEXT NOT NULL, occurred_at TEXT NOT NULL, title TEXT NOT NULL,
                body TEXT NOT NULL, metadata TEXT NOT NULL, deleted INTEGER NOT NULL DEFAULT 0,
                content_hash TEXT NOT NULL, version INTEGER NOT NULL DEFAULT 1,
                analyzed_version INTEGER NOT NULL DEFAULT 0, ingested_at TEXT NOT NULL,
                UNIQUE(account_id,source_id));
              CREATE INDEX IF NOT EXISTS events_pending ON events(analyzed_version,version);
              CREATE INDEX IF NOT EXISTS events_account_time ON events(account_id,occurred_at);
              CREATE TABLE IF NOT EXISTS checkpoints(
                account_id TEXT PRIMARY KEY,state TEXT NOT NULL,last_success TEXT,error TEXT,
                error_at TEXT,failures INTEGER NOT NULL DEFAULT 0);
              CREATE TABLE IF NOT EXISTS sync_activity(
                id TEXT PRIMARY KEY,account_id TEXT NOT NULL,at TEXT NOT NULL,
                status TEXT NOT NULL,signals INTEGER,error TEXT,retry_at TEXT);
              CREATE INDEX IF NOT EXISTS sync_activity_account_time ON sync_activity(account_id,at);
              CREATE TABLE IF NOT EXISTS analyses(
                id TEXT PRIMARY KEY,started_at TEXT NOT NULL,finished_at TEXT,items TEXT NOT NULL,
                status TEXT NOT NULL,summary TEXT);
              CREATE TABLE IF NOT EXISTS suggestions(
                id TEXT PRIMARY KEY,dedupe_key TEXT UNIQUE NOT NULL,title TEXT NOT NULL,
                body TEXT NOT NULL,event_ids TEXT NOT NULL,account_ids TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',created_at TEXT NOT NULL,snoozed_until TEXT);
              CREATE TABLE IF NOT EXISTS decisions(
                id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL REFERENCES suggestions(id),
                choice TEXT NOT NULL,feedback TEXT NOT NULL,source TEXT NOT NULL,created_at TEXT NOT NULL,
                UNIQUE(source,id));
              CREATE TABLE IF NOT EXISTS decision_annotations(
                decision_id TEXT PRIMARY KEY REFERENCES decisions(id),status TEXT NOT NULL,
                reason TEXT NOT NULL,superseded_by TEXT);
              CREATE TABLE IF NOT EXISTS deliveries(
                suggestion_id TEXT PRIMARY KEY REFERENCES suggestions(id),status TEXT NOT NULL,
                message_id TEXT,error TEXT,updated_at TEXT NOT NULL,needs_edit INTEGER NOT NULL DEFAULT 0);
              CREATE TABLE IF NOT EXISTS preparations(
                suggestion_id TEXT PRIMARY KEY,decision_id TEXT NOT NULL,job_id TEXT UNIQUE NOT NULL,
                status TEXT NOT NULL,created_at TEXT NOT NULL,updated_at TEXT NOT NULL,
                error TEXT,reason TEXT,retry_at TEXT,attempts INTEGER NOT NULL DEFAULT 0);
              CREATE TABLE IF NOT EXISTS recaps(
                week TEXT PRIMARY KEY,status TEXT NOT NULL,created_at TEXT NOT NULL,message_id TEXT,error TEXT);
              CREATE TABLE IF NOT EXISTS feedback_prompts(
                request_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,card_id TEXT NOT NULL,title TEXT NOT NULL,
                status TEXT NOT NULL,created_at TEXT NOT NULL,updated_at TEXT NOT NULL,
                message_id TEXT,error TEXT,retry_at TEXT,attempted_at TEXT);
              CREATE TABLE IF NOT EXISTS action_jobs(
                id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,revision TEXT NOT NULL,payload TEXT NOT NULL,
                status TEXT NOT NULL,created_at TEXT NOT NULL,updated_at TEXT NOT NULL,
                approval_id TEXT NOT NULL,source TEXT NOT NULL,rfc_message_id TEXT NOT NULL,
                message_id TEXT,error TEXT,retry_at TEXT,whatsapp_ack TEXT,UNIQUE(suggestion_id,revision));
              CREATE TABLE IF NOT EXISTS draft_edits(
                id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,old_revision TEXT NOT NULL,new_revision TEXT NOT NULL,
                kind TEXT NOT NULL,before_subject TEXT,before_body TEXT NOT NULL,after_subject TEXT,after_body TEXT NOT NULL,
                source TEXT NOT NULL,created_at TEXT NOT NULL);
              CREATE TABLE IF NOT EXISTS draft_saves(
                suggestion_id TEXT NOT NULL,revision TEXT NOT NULL,saved_at TEXT NOT NULL,PRIMARY KEY(suggestion_id,revision));
              CREATE TABLE IF NOT EXISTS suggestion_keys(
                dedupe_key TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,created_at TEXT NOT NULL);
              CREATE TABLE IF NOT EXISTS tool_approval_proposals(
                id TEXT PRIMARY KEY,title TEXT NOT NULL,detail TEXT NOT NULL,created_at TEXT NOT NULL);
              CREATE TABLE IF NOT EXISTS profile_runs(
                run_id TEXT PRIMARY KEY,status TEXT NOT NULL,started_at TEXT NOT NULL,updated_at TEXT NOT NULL,
                finished_at TEXT,attempts INTEGER NOT NULL DEFAULT 0,error TEXT,draft TEXT);
              CREATE TABLE IF NOT EXISTS review_runs(
                run_id TEXT PRIMARY KEY,status TEXT NOT NULL,started_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,finished_at TEXT,attempts INTEGER NOT NULL DEFAULT 0,error TEXT);
              CREATE VIRTUAL TABLE IF NOT EXISTS event_search USING fts5(title,body,content='events',content_rowid='id');
              CREATE TRIGGER IF NOT EXISTS search_insert AFTER INSERT ON events BEGIN
                INSERT INTO event_search(rowid,title,body) VALUES(new.id,new.title,new.body); END;
              CREATE TRIGGER IF NOT EXISTS search_update AFTER UPDATE OF title,body ON events BEGIN
                INSERT INTO event_search(event_search,rowid,title,body) VALUES('delete',old.id,old.title,old.body);
                INSERT INTO event_search(rowid,title,body) VALUES(new.id,new.title,new.body); END;
            ''')
            todo_context.ensure(db)  # private notes attached to a to-do
            # a phone whose owner never said yes to its notifications (calls only): off on its card, never in Needs you
            if 'notes_declined' not in {r['name'] for r in db.execute('PRAGMA table_info(phone_devices)')}:
                db.execute('ALTER TABLE phone_devices ADD COLUMN notes_declined INTEGER NOT NULL DEFAULT 0')
            # whether a phone sends its calls now (phone_app.accept: the app's call_log, else a batch with calls): 'on',
            # 'off', or NULL before it said. A Machine that had calls before this was kept: they came from its one live
            # phone when that phone was set up before they came in (no other phone could have sent them), else unknown
            if 'calls_state' not in {r['name'] for r in db.execute('PRAGMA table_info(phone_devices)')}:
                db.execute('ALTER TABLE phone_devices ADD COLUMN calls_state TEXT')
                live = db.execute('SELECT id,created_at FROM phone_devices WHERE ended_at IS NULL').fetchall()
                last = db.execute("SELECT max(ingested_at) FROM events WHERE kind='android.call'").fetchone()[0]
                if len(live) == 1 and last and last >= live[0]['created_at']:
                    db.execute("UPDATE phone_devices SET calls_state='on' WHERE id=?", (live[0]['id'],))
            prompt_columns={r['name'] for r in db.execute('PRAGMA table_info(feedback_prompts)')}
            if 'attempted_at' not in prompt_columns:
                db.execute('ALTER TABLE feedback_prompts ADD COLUMN attempted_at TEXT')
            if 'kind' not in prompt_columns:
                db.execute("ALTER TABLE feedback_prompts ADD COLUMN kind TEXT NOT NULL DEFAULT 'change'")
            columns = {r['name'] for r in db.execute('PRAGMA table_info(suggestions)')}
            if 'next_action' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN next_action TEXT')
            if 'feedback_until' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN feedback_until TEXT')
                db.execute('ALTER TABLE suggestions ADD COLUMN feedback_request_id TEXT')
            if 'resume_status' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN resume_status TEXT')
            if 'completed_from' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN completed_from TEXT')
            if 'feedback_kind' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN feedback_kind TEXT')
            if 'urgent' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN urgent INTEGER NOT NULL DEFAULT 0')
            # importance ('high', 'low') and shape ('rising', 'fading'): the review's words for effective priority (machine/todos/priority.py)
            for column in ['deliver_after', 'source_line', 'due_at', 'importance', 'shape']:  # due_at: a due time, when the owner gave one (New to-do)
                if column not in columns:
                    db.execute('ALTER TABLE suggestions ADD COLUMN '+column+' TEXT')
            for column in ['feedback_requested_at','feedback_after_message_id','feedback_prompt_message_id','feedback_card_message_id']:
                if column not in columns:
                    db.execute('ALTER TABLE suggestions ADD COLUMN '+column+' TEXT')
            for column in ['closed_from','closed_decision_id','undo_until','closed_state']:
                if column not in columns:
                    db.execute('ALTER TABLE suggestions ADD COLUMN '+column+' TEXT')
            # A to-do whose whole point is a moment (a confirmation or reminder before a meeting): the review's expires_at and
            # expires_what ("the meeting with Sam"). Once it passes the to-do closes by itself (Store.expire_passed: expired_at).
            for column in ['expires_at','expires_what','expired_at']:
                if column not in columns:
                    db.execute('ALTER TABLE suggestions ADD COLUMN '+column+' TEXT')
            # The message from someone else the to-do's draft or decision follows (a teammate's input in Slack, another
            # thread): the review's or the preparation's based_on (Store.mark_based_on). The to-do shows it ("Based on Sam in #ops").
            if 'based_on' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN based_on INTEGER')
            # A to-do its confirmed final step closed by itself, in a run the owner didn't watch (a submitted form, a filed
            # issue): when, until the owner saw it. The list shows it under Just done and the phone hears of it (report_done).
            if 'done_report' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN done_report TEXT')
            # What the owner may want to say in the to-do's chat, from the review that wrote it (Store.set_chat_asks):
            # a JSON list of up to two short lines, shown as taps over its message box
            if 'chat_asks' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN chat_asks TEXT')
            # The organization the to-do is about, in the review's word (CardsStore.suggest org): its graph node id, ''
            # when the review said it is about none, NULL when no review said (an older to-do)
            if 'org' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN org TEXT')
            # The result that counts as done (outcomes.py): one line, sealed, and who set it (review, run, promise, project)
            if 'done_when' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN done_when TEXT')
                db.execute('ALTER TABLE suggestions ADD COLUMN done_when_by TEXT')
            # The page that will show that result and what it must show, with the check's state (done_checks.py), sealed
            if 'done_check' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN done_check TEXT')
            if 'result_check' not in columns:  # what came for a waiting to-do, checked against what was agreed (result_checks.py)
                db.execute('ALTER TABLE suggestions ADD COLUMN result_check TEXT')
            # A bill to pay by hand, in the review's words (family_done.bill_fields): {"payee", "invoice", "amount"}, sealed.
            # Matches the same bill on another Family member's Machine when it has no IBAN and reference (family_done.sources)
            if 'bill' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN bill TEXT')
            db.execute('CREATE INDEX IF NOT EXISTS suggestions_bills ON suggestions(id) WHERE bill IS NOT NULL')  # the few that are one (search/new_account.py)
            # The teammate the review offers the to-do to, as the Fleet member ({"fleet", "member_id"}): its Hand off starts with them
            if 'handoff_to' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN handoff_to TEXT')
            delivery_columns = {r['name'] for r in db.execute('PRAGMA table_info(deliveries)')}
            if 'reminder' not in delivery_columns:
                db.execute('ALTER TABLE deliveries ADD COLUMN reminder INTEGER NOT NULL DEFAULT 0')
                db.execute("ALTER TABLE deliveries ADD COLUMN previous_message_ids TEXT NOT NULL DEFAULT '[]'")
                db.execute('ALTER TABLE deliveries ADD COLUMN last_notified_at TEXT')
                db.execute("UPDATE deliveries SET last_notified_at=updated_at WHERE status='sent'")
            if 'edit_failures' not in delivery_columns:
                db.execute('ALTER TABLE deliveries ADD COLUMN edit_failures INTEGER NOT NULL DEFAULT 0')
                db.execute('ALTER TABLE deliveries ADD COLUMN edit_retry_at TEXT')
            if 'notification_message_id' not in delivery_columns:
                db.execute('ALTER TABLE deliveries ADD COLUMN notification_message_id TEXT')
            if 'send_kind' not in delivery_columns:
                db.execute("ALTER TABLE deliveries ADD COLUMN send_kind TEXT NOT NULL DEFAULT 'card'")
            # When the push went for a notification whose Telegram message failed (machine/delivery/deliver.py)
            if 'pushed_at' not in delivery_columns:
                db.execute('ALTER TABLE deliveries ADD COLUMN pushed_at TEXT')
            # Per Telegram message, the draft its text shows in full ({message id: revision, or ''}): its Send sends only that one
            if 'shown_drafts' not in delivery_columns:
                db.execute("ALTER TABLE deliveries ADD COLUMN shown_drafts TEXT NOT NULL DEFAULT '{}'")
            checkpoint_columns = {r['name'] for r in db.execute('PRAGMA table_info(checkpoints)')}
            if 'last_sync_signals' not in checkpoint_columns:
                db.execute('ALTER TABLE checkpoints ADD COLUMN last_sync_signals INTEGER')
            if 'retry_at' not in checkpoint_columns:
                db.execute('ALTER TABLE checkpoints ADD COLUMN retry_at TEXT')
            review_columns = {r['name'] for r in db.execute('PRAGMA table_info(analyses)')}
            for column in ['owner_session', 'owner_run', 'last_error', 'error_at', 'resumed_at', 'resumed_from', 'whys', 'refused']:
                if column not in review_columns:
                    db.execute('ALTER TABLE analyses ADD COLUMN ' + column + ' TEXT')
            if 'attempts' not in review_columns:
                db.execute('ALTER TABLE analyses ADD COLUMN attempts INTEGER NOT NULL DEFAULT 1')
            if 'failures' not in review_columns:  # runs that failed on this batch itself (machine/store/review_split.py)
                db.execute('ALTER TABLE analyses ADD COLUMN failures INTEGER NOT NULL DEFAULT 0')
            if 'computer' not in {r['name'] for r in db.execute('PRAGMA table_info(push_subscriptions)')}:
                db.execute('ALTER TABLE push_subscriptions ADD COLUMN computer TEXT')
            if 'room' not in {r['name'] for r in db.execute('PRAGMA table_info(profile_runs)')}:
                db.execute('ALTER TABLE profile_runs ADD COLUMN room INTEGER')
            if 'evidence' not in {r['name'] for r in db.execute('PRAGMA table_info(profile_runs)')}:
                db.execute('ALTER TABLE profile_runs ADD COLUMN evidence TEXT')
            if 'kind' not in {r['name'] for r in db.execute('PRAGMA table_info(profile_runs)')}:
                db.execute("ALTER TABLE profile_runs ADD COLUMN kind TEXT NOT NULL DEFAULT 'profile'")
            if 'auto' not in {r['name'] for r in db.execute('PRAGMA table_info(profile_runs)')}:
                db.execute('ALTER TABLE profile_runs ADD COLUMN auto INTEGER NOT NULL DEFAULT 0')
            worker_columns = {r['name'] for r in db.execute('PRAGMA table_info(review_runs)')}
            for column in ['retry_at', 'unavailable_since', 'error_phase', 'last_error', 'last_error_phase', 'error_at', 'agent_why']:
                if column not in worker_columns:
                    db.execute('ALTER TABLE review_runs ADD COLUMN ' + column + ' TEXT')
            if 'preview' not in worker_columns:
                db.execute('ALTER TABLE review_runs ADD COLUMN preview INTEGER NOT NULL DEFAULT 0')
            if 'auto' not in worker_columns:  # a preview The Machine started by itself: the first look
                db.execute('ALTER TABLE review_runs ADD COLUMN auto INTEGER NOT NULL DEFAULT 0')
            if 'planned' not in worker_columns:  # how many signals the run set out to review, for its progress
                db.execute('ALTER TABLE review_runs ADD COLUMN planned INTEGER')
            if 'window_hours' not in worker_columns:  # a quick first look: only this many hours back, at most `budget` signals
                db.execute('ALTER TABLE review_runs ADD COLUMN window_hours INTEGER')
                db.execute('ALTER TABLE review_runs ADD COLUMN budget INTEGER')
            if 'promising' not in worker_columns:  # the review after the quick look: the most promising signals first
                db.execute('ALTER TABLE review_runs ADD COLUMN promising INTEGER NOT NULL DEFAULT 0')
            # When setup steps first happened (first import per source, first card shown): timestamps and counts only.
            # `tracking_since` tells a new install from one that had cards before this was recorded.
            db.execute('CREATE TABLE IF NOT EXISTS milestones(name TEXT PRIMARY KEY,at TEXT NOT NULL,detail TEXT)')
            # The Calendar form's own writes, one row per owner tap (request_id): a repeated tap is that same write. payload is
            # a hash of the change and result the Google event id, so no event text is kept here.
            db.execute('CREATE TABLE IF NOT EXISTS calendar_writes(id TEXT PRIMARY KEY,account_id TEXT NOT NULL,op TEXT NOT NULL,payload TEXT NOT NULL,'
                       'status TEXT NOT NULL,result TEXT,error TEXT,created_at TEXT NOT NULL,updated_at TEXT NOT NULL)')
            # First-look cards its reviewer wanted prepared ahead, prepared once reviews are on (Store.prepare_first_look)
            db.execute('CREATE TABLE IF NOT EXISTS first_look_ahead(suggestion_id TEXT PRIMARY KEY,created_at TEXT NOT NULL)')
            db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES('tracking_since',?)", (now(),))
            if 'due' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN due TEXT')
            if 'handled_hint' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN handled_hint TEXT')
            if 'done_elsewhere' not in columns:  # a Family member already did it: who and when (Fleet.handled_round)
                db.execute('ALTER TABLE suggestions ADD COLUMN done_elsewhere TEXT')
            if 'early' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN early INTEGER NOT NULL DEFAULT 0')
            if 'awaiting' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN awaiting TEXT')
            if 'outcome' not in columns:
                db.execute('ALTER TABLE suggestions ADD COLUMN outcome TEXT')
            # A card the owner made themselves: origin 'owner' (NULL is The Machine's own) and what they typed, kept as is.
            # title_suggested: the generated title, held while the owner's own title is in `title` (a rename); NULL when
            # not renamed. Every reader of `title` (Telegram, push, the Fleet, the CLI, older dashboards) shows theirs.
            # merge_offer: on an owner's card, the card the review thinks it is the same as ({"card_id"}, "kept" once they said no).
            for column in ['origin', 'owner_words', 'title_suggested', 'merge_offer']:
                if column not in columns:
                    db.execute('ALTER TABLE suggestions ADD COLUMN ' + column + ' TEXT')
            if 'title_source' not in columns:  # 'auto': written by The Machine and kept current; 'user': the owner named it; 'picture': read from its picture (picture_fill)
                db.execute("ALTER TABLE suggestions ADD COLUMN title_source TEXT NOT NULL DEFAULT 'auto'")
            if 'kind' not in {r['name'] for r in db.execute('PRAGMA table_info(facts)')}:
                db.execute("ALTER TABLE facts ADD COLUMN kind TEXT NOT NULL DEFAULT 'fact'")
            if 'merged_into' not in {r[1] for r in db.execute('PRAGMA table_info(facts)')}:  # condensed: 'fact:<id>' or 'voice:<channel>'
                db.execute('ALTER TABLE facts ADD COLUMN merged_into TEXT')
            # What sort of fact (FACT_SORTS: event, commitment, preference or fact; NULL on a draft rule and on older ones,
            # read as fact), the day it stops holding (valid_until, YYYY-MM-DD, through that day) and when it was last said
            # again (confirmed_at: its decay starts over). Past valid_until the condense pass retires it as 'expired:<id>'.
            have_facts = {r[1] for r in db.execute('PRAGMA table_info(facts)')}
            # source: who told it when it wasn't the owner's own note ('ai:<name>': a connected AI, machine/app/ai_access.py); NULL: the owner.
            # side: a connected AI's fact is in that AI's area (work or personal), so it stays out of the other one's preparations
            # used_at: when a preparation last picked it as close to its to-do (recency order, facts.py LAST_USE); kept_at:
            # the owner edited it or brought it back, so it is theirs (never dropped at facts.py FACTS_LIMIT). Facts kept
            # before use was tracked count as used when tracking starts.
            # quote: the owner's own words the fact was found in, from the message it cites (Store.remember_fact checks
            # they are there); NULL on one from before, from a connected AI, from the owner's notes or condensed.
            # scope: where a rule or fact the learning loop wrote holds (learning_loop.scope_of): 'global', 'area' (its side),
            # 'channel:<name>' or 'with:<node id>' (one person or organization, also in fact_about). NULL: everywhere, as before.
            for column in ('fact_kind', 'valid_until', 'confirmed_at', 'source', 'side', 'used_at', 'kept_at', 'quote', 'scope'):
                if column not in have_facts:
                    db.execute('ALTER TABLE facts ADD COLUMN ' + column + ' TEXT')
                    if column == 'used_at':
                        db.execute('UPDATE facts SET used_at=? WHERE removed_at IS NULL', (now(),))
            # Who a fact is about: a person, organization or project in the graph (its node id), never the owner, who is no node.
            # A fact without one is about the owner or the world and shows on nobody's page. removed_at: the owner said it isn't about them.
            # Every other place the owner said a fact: ids and when, no words (machine/store/facts.py leave)
            db.execute('CREATE TABLE IF NOT EXISTS fact_said(fact_id INTEGER NOT NULL,decision_id TEXT NOT NULL,suggestion_id TEXT,at TEXT NOT NULL,PRIMARY KEY(fact_id,decision_id))')
            db.execute('CREATE TABLE IF NOT EXISTS fact_about(fact_id INTEGER NOT NULL,node_id TEXT NOT NULL,by TEXT NOT NULL,created_at TEXT NOT NULL,removed_at TEXT,PRIMARY KEY(fact_id,node_id))')
            # part: where it goes on their page (machine/people/fact_sort.py): 'care', 'about', 'write', 'account' or 'off' it; 'them', 'rule' and 'once' are from its first version
            if 'part' not in {r[1] for r in db.execute('PRAGMA table_info(fact_about)')}:
                db.execute('ALTER TABLE fact_about ADD COLUMN part TEXT')
            # What each Change note was: a style fix, a missing fact, keep going, or a new ask.
            db.execute('CREATE TABLE IF NOT EXISTS note_kinds(decision_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,kind TEXT NOT NULL,source TEXT NOT NULL,created_at TEXT NOT NULL)')
            # Changes to how cards and drafts are made, shown on the hit-rate chart.
            db.execute('CREATE TABLE IF NOT EXISTS rule_changes(id INTEGER PRIMARY KEY,at TEXT NOT NULL,kind TEXT NOT NULL,text TEXT NOT NULL,ref TEXT)')
            # The weekly recap as sent (its text, so a tap's result shows in place) and the lines it offers a choice on:
            # a busy source to filter or keep, a card snoozed again and again to drop, do now or keep.
            if 'text' not in {r[1] for r in db.execute('PRAGMA table_info(recaps)')}:
                db.execute('ALTER TABLE recaps ADD COLUMN text TEXT')
            if 'page' not in {r[1] for r in db.execute('PRAGMA table_info(recaps)')}:  # the whole week, for the dashboard's page
                db.execute('ALTER TABLE recaps ADD COLUMN page TEXT')
            db.execute('CREATE TABLE IF NOT EXISTS recap_items(id TEXT PRIMARY KEY,week TEXT NOT NULL,n INTEGER NOT NULL,kind TEXT NOT NULL,ref TEXT,'
                       'line TEXT NOT NULL,data TEXT NOT NULL,status TEXT NOT NULL,decision_id TEXT,decided_at TEXT)')
            # Each choice goes out as its own message (with its own buttons), so a tap is checked against that one.
            if 'message_id' not in {r[1] for r in db.execute('PRAGMA table_info(recap_items)')}:
                db.execute('ALTER TABLE recap_items ADD COLUMN message_id TEXT')
            # How the owner writes, a short block per channel (and All): learned from their style notes, their edits
            # and their own messages, editable in Settings. Like facts, what was learned, not what messages say.
            db.execute('CREATE TABLE IF NOT EXISTS voices(channel TEXT PRIMARY KEY,text TEXT NOT NULL,source TEXT NOT NULL,ref TEXT,updated_at TEXT NOT NULL)')
            db.execute('CREATE TABLE IF NOT EXISTS voice_merges(channel TEXT PRIMARY KEY,previous TEXT,merged_text TEXT NOT NULL,merged_ref TEXT)')
            # Notes about one kind of task, offered as a skill on a card (Create skill / Update <skill> / Not now).
            # fact_ids: the notes; target_id: the owner's own skill they'd go into, else a new one with name/description/body.
            db.execute('CREATE TABLE IF NOT EXISTS skill_clusters(id TEXT PRIMARY KEY,fact_ids TEXT NOT NULL,name TEXT NOT NULL,description TEXT NOT NULL,'
                       'body TEXT NOT NULL,target_id TEXT,target_name TEXT,suggestion_id TEXT,status TEXT NOT NULL,skill_id TEXT,created_at TEXT NOT NULL,updated_at TEXT NOT NULL)')
            # Checked against the owner's skills first (checked=1): related_* names a separate skill it sits next to, with
            # relation in one line; base_sha is the target skill the update's body (the whole skill, rewritten) was written on,
            # reviewed_sha the target as the owner saw it in the before/after on Update. No base_sha: an older addition.
            have = {r[1] for r in db.execute('PRAGMA table_info(skill_clusters)')}
            for column in ('related_id TEXT', 'related_name TEXT', 'relation TEXT', 'checked INTEGER', 'reviewed_sha TEXT', 'base_sha TEXT'):
                if column.split()[0] not in have:
                    db.execute('ALTER TABLE skill_clusters ADD COLUMN ' + column)
            # What a fact means, to pick the ones a task needs (when embeddings are on).
            db.execute('CREATE TABLE IF NOT EXISTS fact_vectors(fact_id INTEGER PRIMARY KEY,model TEXT NOT NULL,vector BLOB NOT NULL)')
            asked_vectors.ensure(db)  # what the open to-dos' starts search with
            # A forgotten fact's vector, kept apart from fact_vectors so no search or prompt ever finds it: read only so
            # what the owner removed is not learned again in other words (history_notes.removed_near)
            db.execute('CREATE TABLE IF NOT EXISTS forgotten_vectors(fact_id INTEGER PRIMARY KEY,model TEXT NOT NULL,vector BLOB NOT NULL)')
            # Offered to one review once: an edit (or the owner's own reply instead of the draft) by its id,
            # an unlearned style note as 'note:<decision id>', and the condense pass as 'condense:<date>'.
            db.execute('CREATE TABLE IF NOT EXISTS edits_offered(edit_id TEXT PRIMARY KEY,run_id TEXT NOT NULL,offered_at TEXT NOT NULL)')
            # Emails offered to a review as possibly slipped, so each is offered once.
            db.execute('CREATE TABLE IF NOT EXISTS slipped(event_id INTEGER PRIMARY KEY,kind TEXT NOT NULL,run_id TEXT,offered_at TEXT NOT NULL)')
            # The service's own errors per code location and day: where, and the latest message with anything
            # private taken out (fault_message), never values or content.
            db.execute('CREATE TABLE IF NOT EXISTS faults(fingerprint TEXT NOT NULL,day TEXT NOT NULL,kind TEXT NOT NULL,frames TEXT NOT NULL,'
                       'location TEXT NOT NULL,version TEXT,first_at TEXT NOT NULL,last_at TEXT NOT NULL,count INTEGER NOT NULL,'
                       'reported INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(fingerprint,day))')
            fault_columns = {r['name'] for r in db.execute('PRAGMA table_info(faults)')}
            if 'message' not in fault_columns:
                db.execute('ALTER TABLE faults ADD COLUMN message TEXT')
            if 'origin' not in fault_columns:  # an outside service that failed (fault_origin), as JSON
                db.execute('ALTER TABLE faults ADD COLUMN origin TEXT')
            # Keep version timing independently of daily signal aggregation. Legacy rows only
            # prove their last occurrence belongs to their last recorded version.
            db.execute('CREATE TABLE IF NOT EXISTS fault_versions(fingerprint TEXT NOT NULL,version TEXT NOT NULL,day TEXT NOT NULL,kind TEXT NOT NULL,'
                       'first_at TEXT NOT NULL,last_at TEXT NOT NULL,count INTEGER NOT NULL,PRIMARY KEY(fingerprint,version,day))')
            db.execute('INSERT OR IGNORE INTO fault_versions SELECT fingerprint,version,day,kind,last_at,last_at,1 FROM faults WHERE version IS NOT NULL')
            # Git receipts survive a service restart before optional push/restart work.
            db.execute('CREATE TABLE IF NOT EXISTS merge_effects(action_id TEXT NOT NULL,operation TEXT NOT NULL,receipt TEXT NOT NULL,status TEXT NOT NULL,'
                       'updated_at TEXT NOT NULL,PRIMARY KEY(action_id,operation))')
            db.execute(task_pages.SCHEMA)  # task pages offered or shared from handoffs by email (machine/fleet/task_pages.py)
            db.execute(meet_link.SCHEMA)  # booking links for meetings with someone without a Machine (machine/fleet/meet_link.py), sealed at rest
            handoff_mail.ensure(db)  # handoffs by email and their take links (machine/fleet/handoff_mail.py)
            team_learnings.ensure(db)  # learnings for The Machine team (machine/learning/team_learnings.py), with their use cases
            error_feed.ensure(db)  # error reports for The Machine team: signatures only (machine/error_feed.py)
            activity.ensure(db)  # daily activity counts for the hosted health report (machine/runs/activity.py)
            activity_log.ensure(db)  # Activity: the connections it has seen, for added and removed lines (machine/runs/activity_log.py)
            ai_access.ensure(db)  # connected AIs: their connections, sign-ins and activity (machine/ai_access.py)
            main_chat.ensure(db)  # Chat, the one conversation with the owner (machine/store/main_chat.py)
            telegram_said.ensure(db)  # the chat with the Telegram bot (machine/store/telegram_said.py)
            bot_jobs.ensure(db)  # messages to the bot, their replies and to-dos (machine/bot/jobs.py)
            ai_asks.ensure(db)  # what a connected AI asked its owner to do (machine/store/ai_asks.py)
            browser_history.ensure(db)  # paired browsers and their visits waiting, sealed (machine/sources/browser_history.py)
            imessage.ensure(db)  # the owner's own iMessages' delivery, from Messages on the Mac (machine/sources/imessage.py)
            obsidian.ensure(db)  # what the Machine has of an Obsidian vault: each note's key, hash and time (machine/sources/obsidian.py)
            pacing.ensure(db)  # how often background work paced (machine/upkeep/pacing.py): made here, not inside someone's write
            learning_loop.ensure(db)  # the learning loop's changes, each undoable (machine/learning/loop.py)
            person_summary.ensure(db)  # the summary on top of a person's page (machine/people/person_summary.py)
            detail_sources.ensure(db)  # each source's own value of a detail about someone (machine/sources/detail_sources.py)
            departures.ensure(db)  # what automatic replies say of who left, codes only (machine/people/departures.py)
            signature_details.ensure(db)  # whose email signature was read last (machine/people/signature_details.py)
            leaddelta_people.ensure(db)  # LeadDelta's connections, kept as listed (machine/people/leaddelta.py)
            # The dashboard's first view reads it: made here, never by the view itself, which would wait for the
            # write lock behind a first import (tests/test_first_view_no_lock_wait.py)
            help_topics.ensure(db)  # what help was asked about (help_topics.py)
            send_later.ensure(db)  # messages that wait for their time (machine/store/send_later.py)
            ahead_hold.ensure(db)  # drafts ahead that wait while reviews are far behind (machine/store/ahead_hold.py)
            task_sync.ensure(db)  # which task in a task app is which to-do (machine/todos/task_sync.py)
            todo_moves.ensure(db)  # each to-do's moves between statuses (machine/store/todo_moves.py)
            inbox_state.ensure(db)
            inbox_areas.ensure(db)  # the owner's Work or Personal per Inbox conversation (machine/store/inbox_areas.py)
            thread_snoozes.ensure(db)
            archive_on_done.ensure(db)  # whether a finished to-do's mail is archived too, and each such move
            inbox_state.end_todo_snoozes(db)  # a to-do's snooze no longer snoozes its conversation
            inbox_state.end_todo_chats(db)  # nor does a to-do done move its chat to Done
            inbox_state.end_gone(db)  # a snoozed conversation whose newest message was deleted shows again
            # Promises the owner made and promises made to them, from reviewed messages. Each is
            # checked when due: still open, it becomes a card (status carded, suggestion_id).
            db.execute('CREATE TABLE IF NOT EXISTS promises(id INTEGER PRIMARY KEY,direction TEXT NOT NULL,who TEXT NOT NULL,what TEXT NOT NULL,due TEXT,'
                       'check_at TEXT NOT NULL,event_id INTEGER NOT NULL,account_id TEXT NOT NULL,watch TEXT,status TEXT NOT NULL,note TEXT,suggestion_id TEXT,'
                       'created_at TEXT NOT NULL,updated_at TEXT NOT NULL,UNIQUE(event_id,direction,who,what))')
            promise_sql = db.execute("SELECT sql FROM sqlite_master WHERE name='promises'").fetchone()[0]
            if re.search(r'UNIQUE\s*\(event_id,\s*direction,\s*who\)', promise_sql, re.I):
                if not db.in_transaction:
                    db.execute('BEGIN IMMEDIATE')
                db.execute(re.sub(r'UNIQUE\s*\(event_id,\s*direction,\s*who\)', 'UNIQUE(event_id,direction,who,what)', re.sub(r'^CREATE TABLE\s+"?promises"?', 'CREATE TABLE promises_next', promise_sql, count=1), flags=re.I))
                db.execute('INSERT INTO promises_next SELECT * FROM promises')
                db.execute('DROP TABLE promises')
                db.execute('ALTER TABLE promises_next RENAME TO promises')
            db.execute("CREATE INDEX IF NOT EXISTS promises_open ON promises(status,check_at)")
            # What happened to a promise after it was recorded, for its page: a kind and a date or id, never message text
            db.execute('CREATE TABLE IF NOT EXISTS promise_log(id INTEGER PRIMARY KEY,promise_id INTEGER NOT NULL,at TEXT NOT NULL,kind TEXT NOT NULL,detail TEXT)')
            db.execute('CREATE INDEX IF NOT EXISTS promise_log_promise ON promise_log(promise_id)')
            if 'together' not in {r['name'] for r in db.execute('PRAGMA table_info(promises)')}:
                db.execute('ALTER TABLE promises ADD COLUMN together INTEGER NOT NULL DEFAULT 0')  # a plan made with them: theirs and the owner's
            if 'owner_step' not in {r['name'] for r in db.execute('PRAGMA table_info(promises)')}:
                db.execute('ALTER TABLE promises ADD COLUMN owner_step INTEGER NOT NULL DEFAULT 0')  # only the owner can do it (go there, pick it up)
            if 'unverified' not in {r['name'] for r in db.execute('PRAGMA table_info(promises)')}:
                db.execute('ALTER TABLE promises ADD COLUMN unverified INTEGER NOT NULL DEFAULT 0')  # from a sender the owner doesn't know (promises.unknown_sender)
            if 'refund' not in {r['name'] for r in db.execute('PRAGMA table_info(promises)')}:
                db.execute('ALTER TABLE promises ADD COLUMN refund TEXT')  # money back owed to the owner (machine/todos/refunds.py), sealed
            if 'area' not in {r['name'] for r in db.execute('PRAGMA table_info(promises)')}:
                db.execute('ALTER TABLE promises ADD COLUMN area TEXT')  # the review's company or personal, for its to-do (todo_areas.said)
            job_columns = {r['name'] for r in db.execute('PRAGMA table_info(action_jobs)')}
            if 'whatsapp_ack' not in job_columns:
                db.execute('ALTER TABLE action_jobs ADD COLUMN whatsapp_ack TEXT')
            db.execute('CREATE INDEX IF NOT EXISTS action_jobs_whatsapp_ack ON action_jobs(whatsapp_ack) WHERE whatsapp_ack IS NOT NULL')
            db.execute("CREATE INDEX IF NOT EXISTS action_jobs_sent_message ON action_jobs(message_id) WHERE status='sent'")
            if 'basis' not in job_columns:
                # What allowed each step (machine/action_basis.py); the ones before it say so
                db.execute('ALTER TABLE action_jobs ADD COLUMN basis TEXT')
                db.execute('UPDATE action_jobs SET basis=?', (action_basis.BEFORE,))
            preparation_columns = {r['name'] for r in db.execute('PRAGMA table_info(preparations)')}
            if 'action_id' not in preparation_columns:
                db.execute('ALTER TABLE preparations ADD COLUMN action_id TEXT')
                db.execute("UPDATE preparations SET action_id=(SELECT id FROM action_jobs WHERE approval_id=preparations.decision_id AND suggestion_id=preparations.suggestion_id AND status='local_preparation')")
            # move_to: the area a stuck run asks to be moved to; use_events: messages from another area it asks to use (JSON ids);
            # connect: a source it needs that isn't connected (the to-do offers Connect <it>)
            # update_retry: the Machine version a stuck run was tried once more for (preparation.retry_after_update)
            for column in ['details', 'started_at', 'questions', 'move_to', 'use_events', 'connect', 'update_retry']:
                if column not in preparation_columns:
                    db.execute('ALTER TABLE preparations ADD COLUMN ' + column + ' TEXT')
            if 'auto_retries' not in preparation_columns:
                db.execute('ALTER TABLE preparations ADD COLUMN auto_retries INTEGER NOT NULL DEFAULT 0')
            # retries_spent: automatic retries the to-do had since something new came in (preparation_state.AUTO_RETRIES)
            if 'retries_spent' not in preparation_columns:
                db.execute('ALTER TABLE preparations ADD COLUMN retries_spent INTEGER NOT NULL DEFAULT 0')
            if 'deferrals' not in {r['name'] for r in db.execute('PRAGMA table_info(events)')}:
                db.execute('ALTER TABLE events ADD COLUMN deferrals INTEGER NOT NULL DEFAULT 0')
                # Count earlier deferrals of each event's current version.
                db.execute('''UPDATE events SET deferrals=(SELECT count(*) FROM analyses a, json_each(a.items) j
                    WHERE a.status='complete' AND json_extract(j.value,'$.deferred')=1
                      AND json_extract(j.value,'$.id')=events.id AND json_extract(j.value,'$.version')=events.version)
                    WHERE analyzed_version<version''')
        with self.connect() as db:
            preparation_state.initialize(db)
            tool_server_use.ensure(db)
            retention.initialize(db)
            chat_files.initialize(db)
            whatsapp_images.ensure(db)
            whatsapp_hd.ensure(db)
            whatsapp_voice.ensure(db)
            chat_model.initialize(db)
            voice_prefs.initialize(db)
            talk_live.initialize(db)
            proposals.ensure(db)
            decision_rows.ensure(db)
            db.execute('CREATE TABLE IF NOT EXISTS chat_stops(job_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,text TEXT NOT NULL,at TEXT NOT NULL)')
            if 'via' not in {r['name'] for r in db.execute('PRAGMA table_info(chat_stops)')}:  # where Stop was pressed: NULL the chat, 'browser'
                db.execute('ALTER TABLE chat_stops ADD COLUMN via TEXT')
        os.chmod(self.path, 0o600)
        self.ensure_monotonic_event_ids()
        with self.connect() as db:
            # Backlog counts/selection filter on a column comparison that the plain
            # events_pending index cannot serve; this keeps them off a full scan.
            db.execute('CREATE INDEX IF NOT EXISTS events_pending_account ON events(account_id,ingested_at,id) WHERE analyzed_version<version')
            history_store.ensure(db)  # after the monotonic-ID rebuild, as its indexes are
            mail_spacing.ensure(db)
            event_versions.ensure(db)  # earlier readings, and their triggers on events (after that rebuild too)
            # Mail a live read kept as a signal before the mail sync marked it late (machine/sources/gmail.py late), still
            # waiting for the review, that came in more than LATE_DAYS after it happened: history, as it is kept now. Mail
            # that came in on time and only waits behind a long review backlog stays.
            db.execute("UPDATE events SET history=1,analyzed_version=version WHERE analyzed_version<version AND history=0 "
                       "AND kind='gmail.message' AND first_seen_at IS NOT NULL AND occurred_at<? "
                       'AND julianday(first_seen_at)-julianday(occurred_at)>?',
                       (mail_late_line(self.config, now()).isoformat(), MAIL_LATE_DAYS))
            coverage_spans.ensure(db)  # which periods of each account were read
            row_sides.ensure(db)  # Work or Personal on the row, stamped when written (after that rebuild too)
            action_outcomes.ensure(db, self.config)  # outcomes with proof, and the job states' triggers on action_jobs
            # A thread's messages by its key: a person's page asks which of its threads are automated mail (shared_graph
            # Scope.automated_only), and bounces and replies look up a thread's messages, without a pass over all mail
            db.execute("CREATE INDEX IF NOT EXISTS events_thread_id ON events(json_extract(metadata,'$.thread_id'))")
            db.execute("CREATE INDEX IF NOT EXISTS events_conversation ON events(json_extract(metadata,'$.conversation_id'))")
            if 'linkedin_seen_ms' not in {r['name'] for r in db.execute('PRAGMA table_info(events)')}:
                db.execute('ALTER TABLE events ADD COLUMN linkedin_seen_ms INTEGER')
            db.execute("CREATE INDEX IF NOT EXISTS events_linkedin_seen ON events(account_id,json_extract(metadata,'$.conversation_id'),occurred_at DESC,id DESC) "
                       "WHERE linkedin_seen_ms IS NOT NULL AND deleted=0")
            newest.ensure(db)  # by channel or chat, and by From and To; what a database with messages lacks is made after the start
            # The few kinds a record's timeline reads in full on each page open (graph.timeline: the owner's to-dos, Zoom
            # summaries, Intercom conversations, notes and transcripts added to meetings), each a pass over all events
            # without these. One partial index per kind, never one on kind itself: SQLite would then pick it over the
            # better index of many other queries.
            for sql in ("CREATE INDEX IF NOT EXISTS events_kind_owner_card ON events(occurred_at) WHERE kind='owner.card'",
                        "CREATE INDEX IF NOT EXISTS events_kind_zoom_summary ON events(occurred_at) WHERE kind='zoom.summary'",
                        "CREATE INDEX IF NOT EXISTS events_kind_intercom_conversation ON events(occurred_at) WHERE kind='intercom.conversation'",
                        "CREATE INDEX IF NOT EXISTS events_kind_meeting_notes ON events(occurred_at) WHERE kind='meeting.notes'",
                        "CREATE INDEX IF NOT EXISTS events_kind_meeting_transcript ON events(occurred_at) WHERE kind='meeting.transcript'",
                        # and the Calendar tab's week (Store._calendar): without it, a pass over every event of every account
                        "CREATE INDEX IF NOT EXISTS events_kind_calendar_event ON events(occurred_at) WHERE kind='calendar.event'",
                        # and the phone's calls on its card and the Android calls tile (phone_calls.received)
                        "CREATE INDEX IF NOT EXISTS events_kind_android_call ON events(occurred_at) WHERE kind='android.call'",
                        # and the documents linked to projects by their title or a link in the project's messages (machine/graph/doc_links.py)
                        "CREATE INDEX IF NOT EXISTS events_kind_docs_page ON events(source_id) WHERE kind='docs.page'"):
                db.execute(sql)
            db.execute('CREATE INDEX IF NOT EXISTS analyses_owner ON analyses(owner_run,owner_session)')
            # Each status poll and each round of the review worker asks for the last or the running reviews. status comes after
            # the review's list of messages, so without these a look read every review ever made, whole.
            db.execute('CREATE INDEX IF NOT EXISTS analyses_status ON analyses(status,finished_at)')
            db.execute("CREATE INDEX IF NOT EXISTS analyses_newest ON analyses(started_at) WHERE +started_at>''")  # views.NEWEST_REVIEWS, sync.FIRST_ACTIVITY
            db.execute("CREATE INDEX IF NOT EXISTS suggestions_first ON suggestions(created_at) WHERE +created_at>''")  # sync.FIRST_ACTIVITY
            db.execute('CREATE INDEX IF NOT EXISTS review_runs_status ON review_runs(status,finished_at)')
            # Status asks each connection for its last failed read and its failures today. Most never fail, so without
            # this each ask walked all that connection's reads (hundreds of thousands for the phone feed) and found none.
            db.execute("CREATE INDEX IF NOT EXISTS sync_activity_failed ON sync_activity(account_id,at) WHERE status='failed'")
            # Status counts each connection's signals, pending and new today, and all of them for review health: from
            # the index alone, not a row read per signal.
            db.execute('CREATE INDEX IF NOT EXISTS events_signal_counts ON events(account_id,ingested_at,analyzed_version,version,deferrals) WHERE history=0')
            # and the few of them not checked yet, which nearly every message changes
            db.execute('CREATE INDEX IF NOT EXISTS events_unchecked ON events(account_id,analyzed_version,version,deferrals) WHERE history=0 AND analyzed_version<version')
            # The backup's journal looks for messages deleted at their source every ten minutes: a pass over every message
            db.execute('CREATE INDEX IF NOT EXISTS events_deleted ON events(account_id,source_id) WHERE deleted=1')
            # A to-do's decisions: the to-do list and the Done list ask each to-do's latest one, a pass over all decisions each
            db.execute('CREATE INDEX IF NOT EXISTS decisions_suggestion ON decisions(suggestion_id,created_at)')
            db.execute("CREATE INDEX IF NOT EXISTS deliveries_active ON deliveries(status,reminder DESC) WHERE status='queued' OR status='sending' OR status='uncertain'")
            db.execute("CREATE INDEX IF NOT EXISTS deliveries_edits ON deliveries(edit_retry_at) WHERE needs_edit=1 AND message_id IS NOT NULL")
            db.execute("CREATE INDEX IF NOT EXISTS deliveries_notified ON deliveries(last_notified_at) WHERE last_notified_at IS NOT NULL")
            db.execute("CREATE INDEX IF NOT EXISTS deliveries_pushed ON deliveries(pushed_at) WHERE pushed_at IS NOT NULL")
            db.execute("CREATE INDEX IF NOT EXISTS suggestions_undo ON suggestions(undo_until) WHERE undo_until IS NOT NULL")
            db.execute("CREATE INDEX IF NOT EXISTS suggestions_snoozed ON suggestions(snoozed_until) WHERE status='snoozed'")
            db.execute(f"CREATE INDEX IF NOT EXISTS suggestions_open ON suggestions(due) WHERE status IN {todo_states.sql(todo_states.OPEN)}")  # what is open (search/looks.py)
            db.execute("CREATE INDEX IF NOT EXISTS suggestions_pending ON suggestions(id) WHERE status='pending'")
            db.execute("CREATE INDEX IF NOT EXISTS suggestions_waiting ON suggestions(id) WHERE status='prepared' AND handled_hint IS NULL")
            db.execute("CREATE INDEX IF NOT EXISTS suggestions_awaiting ON suggestions(id) WHERE awaiting IS NOT NULL")  # no JSON read in an index: one broken old value would stop the start
            db.execute("CREATE INDEX IF NOT EXISTS suggestions_owner_created ON suggestions(created_at) WHERE origin='owner'")
            db.execute("CREATE INDEX IF NOT EXISTS events_background_mail_time ON events(kind,occurred_at) WHERE deleted=0 AND (kind='gmail.message' OR kind='slack.message')")
            db.execute("CREATE INDEX IF NOT EXISTS action_jobs_sent_time ON action_jobs(updated_at DESC) WHERE status='sent'")
            embeddings.ensure(db)  # after the monotonic-ID migration, which rebuilds events
            from machine.graph import doc_about, doc_links, doc_meaning  # noqa: PLC0415 - the Graph reads this store
            doc_links.ensure(db)  # the documents in messages, and what kept documents are about: new columns and tables, filled a little at a time
            doc_about.ensure(db)
            doc_meaning.ensure(db)
            from machine.routines import drains  # noqa: PLC0415 - it reads this store
            drains.ensure(db)  # what the owner does again and again, counted: new tables, empty
            from machine.routines import takeover  # noqa: PLC0415 - as drains
            findings.ensure(db)  # what the proactive work found before it is a to-do (machine/store/findings.py): new tables, empty
            takeover.ensure(db)  # and which kind of work each counted time is: new tables, empty
            passages.ensure(db)  # documents' and notes' passages (machine/search/passages.py): new tables, filled as they come and a batch at a time
            attachment_passages.ensure(db)  # email files' parts (machine/search/attachment_passages.py): new tables, filled in history's gaps
            graph.ensure(db)
            follow_ups.ensure(db)  # automated follow-ups on boards and projects (machine/people/follow_ups.py): new tables only
            bounces.ensure(db)  # addresses that bounce (machine/people/bounces.py): new tables only
            recurring.ensure(db)  # recurring to-dos (machine/todos/recurring.py): new tables only
            routines.ensure(db)  # routines (machine/routines/core.py): new tables only
            routine_asks.ensure(db)  # routines asked for in a chat (machine/routines/asked.py): a new table, empty
            spam_auto.ensure(db)  # what Spam cleanup moved by itself (machine/routines/spam_auto.py): a new table, empty
            inbox_cleanup.ensure(db)  # Inbox Cleanup's settings, and with them
            mail_cleanup.ensure(db)  # a routine template's cleanup to-dos (machine/routines/mail_cleanup.py): new tables only
            reading_digest.ensure(db)  # the Daily digest template's to-dos and interests (machine/routines/reading_digest.py): new tables only
            discoveries.ensure(db)  # the Discoveries template's topics, finds and pages read (machine/routines/discoveries.py): new tables only
            memory_use.ensure(db)  # what prompts read of what was learned (machine/learning/memory_use.py): a new table, empty
            run_record.ensure(db)  # The Machine's own record of runs and their conversation (machine/runs/run_record.py): new tables, empty
            quotes_left.ensure(db)  # messages that went, until what quotes them is gone (machine/runs/quotes_left.py)
            runtime_items.ensure(db)  # a to-do session of our own engine (machine/store/runtime_items.py): a new table, empty while own_loop is off
            if runtime_items.came_back(db):
                db.execute("INSERT OR REPLACE INTO milestones(name,at,detail) SELECT ?,at,detail FROM milestones WHERE name='preparation_version'", (runtime_items.VERSION,))
            recall_index.ensure(db)  # notes and conversations as our own engine's memory_search finds them (machine/search/recall_index.py): new tables, empty while own_loop is off
            run_stamp.ensure(db)  # the fixed prompt text runs were given, once each (machine/runs/run_stamp.py): a new table, empty
            note_history.ensure(db)  # earlier versions of USER.md and MEMORY.md (machine/runs/note_history.py): a new table, empty
            result_files.ensure(db)  # Do it result files kept as records (machine/runs/result_files.py): a new table, empty
            result_search.ensure(db)  # their parts, found by later work (machine/search/result_search.py): new tables, filled a batch at a time
            linkedin_sequences.ensure(db)  # LinkedIn sequences (linkedin_sequences.py): their tables, sent texts sealed; the welcome's moved in
            chat_groups.ensure(db)  # a chat group's own picture and members from its source (machine/sources/chat_groups.py): a new table, empty
            run_stamp.columns(db, 'facts', 'promises', 'person_roles', 'person_orgs', 'graph_relations')  # the run and try that wrote it; old rows NULL
            grant_history.ensure(db)  # what was allowed and when (machine/grant_history.py): new tables, a record nothing reads to decide
            learned_skills.ensure(db)  # what waits for a learned skill's check (machine/skills/learned.py): a new table, empty
            note_pages.ensure(db)  # where trips and events are kept (machine/knowledge/note_pages.py): new tables only
            admin_papers.ensure(db)  # what the owner bought and pays for (machine/admin/papers.py): new tables, empty while `admin` is off
            school_days.ensure(db)  # days from mail of a school, daycare, club or camp (machine/knowledge/school_days.py): a new table only
            trip_notes.ensure(db)  # the bookings trips are built from (machine/knowledge/trip_notes.py): new tables only
            meeting_prep.ensure(db)  # which meetings have a briefing (machine/briefings/prep.py), which the to-dos' views read: an empty table
            # The question(s) a note of the owner's answered (Store._decide): its own line in the chat, the run's question
            db.execute('CREATE TABLE IF NOT EXISTS decision_asks(decision_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,'
                       'questions TEXT NOT NULL,created_at TEXT NOT NULL)')
            # Change counters for what a status poll keeps between requests, after the tables (machine/stamps.py:
            # graph.slack_names, the to-dos' quality: profile.QUALITY_TABLES, and the Projects board's organizations: graph_boards)
            stamps.watch(db, ('graph_nodes', 'person_roles', 'identity_names', 'slack_members', *QUALITY_TABLES, *graph_boards.ORG_TABLES,
                              *CARD_TABLES))  # and the to-dos' views (views.CARDS)
            stamps.watch_activity_opened(db)  # the opens of a to-do, which its view reads
            stamps.watch_events_told(db)
            stamps.watch_calendar_told(db)  # the meetings, for whose series someone kept private is on (shared_graph/series.py)
            stamps.watch_graph_who(db)
            stamps.watch_events_moved(db)  # each connection's messages, counted on (event_counts.py)
            event_counts.ensure(db)
            if 'project' not in {r[1] for r in db.execute('PRAGMA table_info(suggestions)')}:
                db.execute('ALTER TABLE suggestions ADD COLUMN project TEXT')
            # Who set a to-do's project: 'review' (or NULL, from before 2026-10-27), 'auto' (graph.link_cards: its thread or
            # people are on it) or 'owner' (by hand, also "no project"), which nothing automatic changes again.
            # A to-do the owner moved to another area (machine/todo_areas.py): that area, so a later signal from the old one doesn't
            # pull it back; card_moves keeps what each move changed, for its event line and Undo.
            if 'area' not in {r[1] for r in db.execute('PRAGMA table_info(suggestions)')}:
                db.execute('ALTER TABLE suggestions ADD COLUMN area TEXT')
            db.execute('CREATE TABLE IF NOT EXISTS card_moves(decision_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,area TEXT NOT NULL,'
                       'accounts_before TEXT NOT NULL,area_before TEXT,created_at TEXT NOT NULL,undone_at TEXT)')
            # Messages from another area the owner let a stuck run use (Store.use_sources): its event line
            db.execute('CREATE TABLE IF NOT EXISTS card_uses(decision_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,event_ids TEXT NOT NULL,'
                       'mail INTEGER NOT NULL,created_at TEXT NOT NULL)')
            if 'project_by' not in {r[1] for r in db.execute('PRAGMA table_info(suggestions)')}:
                db.execute('ALTER TABLE suggestions ADD COLUMN project_by TEXT')
                db.execute("UPDATE suggestions SET project_by='review' WHERE project IS NOT NULL AND project<>''")
            # A project's page asks for the to-dos named by it (graph.PROJECT_CARDS)
            db.execute('CREATE INDEX IF NOT EXISTS suggestions_project ON suggestions(project COLLATE NOCASE) WHERE project IS NOT NULL')
            # A step only the owner can do themselves, in person or offline (a visit, a pickup, attending): the review's
            # judgment. The card offers Mark done and help around it (Plan it), never Do it.
            if 'owner_step' not in {r[1] for r in db.execute('PRAGMA table_info(suggestions)')}:
                db.execute('ALTER TABLE suggestions ADD COLUMN owner_step INTEGER NOT NULL DEFAULT 0')
            # The version of each evidence message the to-do last took in ({event id: events.version}, cards.taken_in):
            # a message edited since is news for the review's same key (cards.edited_news). Empty on older to-dos.
            if 'evidence_versions' not in {r[1] for r in db.execute('PRAGMA table_info(suggestions)')}:
                db.execute('ALTER TABLE suggestions ADD COLUMN evidence_versions TEXT')
            # Notes saved before a meeting's Notes and Transcript were apart: a transcript among them becomes the meeting's
            # Transcript, once (what each row was is kept in meeting_moves)
            moved = self.move_meeting_transcripts(db)
            if moved:
                LOG.info('Moved %d meeting transcript(s) out of Notes into Transcript: %s', len(moved), moved)
            graph_fill.ensure(db)  # who is on each message, for the Graph's builds; filled a little at a time (machine/graph/fill.py)
            list_refs.ensure(db)  # the ids of six JSON lists as rows, with their triggers (every list table is made by now)
            browsing_refs.ensure(db)  # the owner's browsing never stored as evidence or a link (every such table is made by now)
            said_days.ensure(db)  # which days each message names; the older ones a little at a time (workers.py)
            kinds_held.ensure(db)  # which kinds each account ever held; filled after the first list (serve.late_indexes)
            mail_met.ensure(db)  # who the owner wrote to and who wrote to them, filled a little at a time (history_step)
            schema_version.ensure(db)  # last, with every table made: user_version and its schema_migrations row
        with self.connect() as db:  # a connection of its own: the guards of a column just made are there
            review_whys.move(db)
            corrections.drop_quotes(db)
        with self.connect() as db:
            left = browsing_refs.legacy(db)
        if left:  # kept before the rule: readers leave it out; counted for the error reports, never rewritten
            LOG.warning('Legacy browsing references: %d', left)
            self.record_error('service', 'OwnerError', f'legacy browsing references: {left}', 'machine/store/browsing_refs.py', 'legacy')
        restored = self.restore_ahead_blockers()
        if restored:
            LOG.info('Showed the blocker again on %d prepared-ahead to-do(s)', restored)
        late_todos = self.close_late_mail_todos()  # once: to-dos made from old mail that came in late (decisions.py)
        if late_todos:
            LOG.info('Closed %d to-do(s) made from old mail that came in late', late_todos)
        self.bring_back_set_aside()  # once: nothing is set aside for disuse any more (facts.py bring_back_aside)
        if self.index_facts():
            LOG.info('Indexed the facts for retained-fact recall')
        self.clean_protection_leftovers()
        try:
            self.message_protection(True if protect is None and os.environ.get('MESSAGE_PROTECTION_TEST') else protect)
        except Exception as error:  # the app keeps running as it was; the next start tries again
            with self.connect() as db:
                sealed = message_seal.is_protected(db)
            if sealed and not self.sealer:
                raise
            self.protected = sealed
            LOG.error('Message protection left as it was (%s): %s', 'sealed' if sealed else 'plain', error)

    def message_protection(self, protect):
        """Bring the database to the wanted state: sealed message contents, or plain. A change is one transaction,
        after a consistent copy of the database, encrypted with the message key in a private folder (put back when the
        change does not check out, overwritten and removed once it does), then a VACUUM so no page keeps the old text.
        Returns what changed, or None."""
        with self.connect() as db:
            sealed = message_seal.is_protected(db)
            if sealed and not self.sealer:
                raise message_seal.SealError(f'The messages in {self.path} are sealed and {message_seal.key_path(self.path)} is missing')
            if sealed and protect is not False:
                self.protected = True
                return None
            if not sealed and not protect:
                return None
        if not self.sealer:
            self._seal_key = message_seal.load_key(self.path, create=True)
            self.sealer = message_seal.Sealer(self._seal_key)
        safety = self.safety_dir()
        safety.mkdir(mode=0o700, exist_ok=True)
        os.chmod(safety, 0o700)
        copy = safety / (self.path.name + '.before-protection.sealed')
        portable.shred(copy)
        seal_copy(self.path, copy, message_seal.load_key(self.path))
        changed, restored, done = None, False, False
        try:
            with self.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                changed = seal_all.protect(db) if protect else seal_all.unprotect(db) or {}
                if protect and message_seal.leftovers(db):
                    raise message_seal.SealError('Some message contents could not be sealed; nothing was changed')
            self.protected = bool(protect)
            try:
                self.check_sealed()  # every sealed value opens with this key before the copy goes
            except Exception:
                restored = self.restore_copy(copy)
                raise
            with contextlib.closing(sqlite3.connect(self.path, timeout=60)) as db:
                db.execute('PRAGMA secure_delete=ON')
                db.execute('VACUUM')
                db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
            done = True
        finally:
            if done or changed is None or restored or self.database_ok():
                portable.shred_tree(safety)  # unchanged, put back, or checked: the copy is not needed
            else:
                LOG.error('The encrypted copy of the database before the change is kept at %s', copy)
        LOG.info('message contents %s: %s', 'sealed' if protect else 'opened', changed)
        return changed

    def safety_dir(self):
        """The private folder (700) next to the database that holds its encrypted copy while message protection
        switches on or off."""
        return self.path.with_name('.' + self.path.name + '.before-protection.d')

    def check_sealed(self):
        with self.connect() as db:
            check_sealed(db)

    def database_ok(self):
        """The live database is whole and, when sealed, every sealed value opens with this Machine's key."""
        try:
            with contextlib.closing(sqlite3.connect(self.path, timeout=60)) as db:
                if db.execute('PRAGMA quick_check').fetchone()[0] != 'ok':
                    return False
                sealed = message_seal.is_protected(db)
            if sealed and not self.sealer:
                return False
            if sealed or self.sealer:
                self.check_sealed()
            return True
        except Exception as error:
            LOG.error('The database did not check out: %s', error)
            return False

    def restore_copy(self, copy):
        """Put the encrypted copy back over the live database. The plain copy only exists in the private folder
        for the moment it takes, and is overwritten before it is removed."""
        plain = copy.with_name(copy.name.replace('.sealed', '.tmp'))
        try:
            open_copy(copy, plain, message_seal.load_key(self.path))
            with contextlib.closing(sqlite3.connect(plain)) as source, contextlib.closing(sqlite3.connect(self.path, timeout=60)) as target:
                source.backup(target)
            with contextlib.closing(sqlite3.connect(self.path)) as db:
                self.protected = bool(message_seal.is_protected(db))
            LOG.error('Message protection did not check out; the database was put back as it was')
            return True
        except Exception as error:
            LOG.error('The database could not be put back from %s: %s', copy, error)
            return False
        finally:
            portable.shred(plain)

    def clean_protection_leftovers(self):
        """Copies an interrupted switch left behind: a plain events.sqlite.before-protection from earlier versions,
        and the private folder with its encrypted copy. Removed (overwritten first) once the live database checks
        out; an encrypted copy is put back when it does not. What can't be cleaned, doctor reports."""
        legacy = self.path.with_name(self.path.name + '.before-protection')
        safety = self.safety_dir()
        if not legacy.exists() and not safety.exists():
            return
        if not self.database_ok():
            copy = safety / (self.path.name + '.before-protection.sealed')
            if not (copy.is_file() and self.restore_copy(copy) and self.database_ok()):
                LOG.error('Left the copies from an interrupted message protection change in place: the database did not check out')
                return
        portable.shred(legacy)
        portable.shred_tree(safety)
        LOG.info('Removed the copies an interrupted message protection change left behind')

    def ensure_monotonic_event_ids(self):
        # Purged evidence IDs remain in review/suggestion provenance. Never let
        # SQLite reuse an old ID for an unrelated later message.
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            schema = db.execute("SELECT sql FROM sqlite_master WHERE name='events'").fetchone()[0]
            if 'AUTOINCREMENT' not in schema.upper():
                migration = re.sub(r'^CREATE TABLE\s+"?events"?', 'CREATE TABLE events_monotonic', schema, count=1)
                db.execute(migration.replace('id INTEGER PRIMARY KEY,', 'id INTEGER PRIMARY KEY AUTOINCREMENT,', 1))
                db.execute('INSERT INTO events_monotonic SELECT * FROM events')
                from machine.routines import takeover  # noqa: PLC0415 - as drains
                browsing_refs.drop(db)  # they read events: a rename with them in place fails
                takeover.drop_triggers(db)
                db.execute('DROP TABLE events')
                db.execute('ALTER TABLE events_monotonic RENAME TO events')
                browsing_refs.ensure(db)
                takeover.ensure(db)
                db.execute('CREATE INDEX events_pending ON events(analyzed_version,version)')
                db.execute('CREATE INDEX events_account_time ON events(account_id,occurred_at)')
                db.execute('''CREATE TRIGGER search_insert AFTER INSERT ON events BEGIN
                    INSERT INTO event_search(rowid,title,body) VALUES(new.id,new.title,new.body); END''')
                db.execute('''CREATE TRIGGER search_update AFTER UPDATE OF title,body ON events BEGIN
                    INSERT INTO event_search(event_search,rowid,title,body) VALUES('delete',old.id,old.title,old.body);
                    INSERT INTO event_search(rowid,title,body) VALUES(new.id,new.title,new.body); END''')
            db.execute('''CREATE TRIGGER IF NOT EXISTS search_delete AFTER DELETE ON events BEGIN
                INSERT INTO event_search(event_search,rowid,title,body) VALUES('delete',old.id,old.title,old.body); END''')

    def purge_excluded(self, account, rules):
        """Remove already-stored signals matching the owner's exclude rules; checkpoints untouched."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            rules = routine_rules(rules)[0]
            ids = [r['source_id'] for r in db.execute('SELECT source_id,title,body,metadata FROM events WHERE account_id=?', (account,))
                   if excluded_by_rules(rules, {'title': r['title'], 'body': r['body'], 'metadata': json.loads(r['metadata'])})]
            return self.exclude_sources(db, account, ids, reason='owner_exclude_rule')

    def exclude_sources(self, db, account, source_ids, reason='account_content_filter', later=None):
        return exclude_sources(db, account, source_ids, reason, later)

    def clear_coding_chats(self, account, at=None):
        from machine.sources.coding_chats import ACCOUNT_IDS
        if account not in ACCOUNT_IDS:
            raise ValueError('Not a coding chat source')
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            ids = [r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=?', (account,))]
            removed = exclude_sources(db, account, ids)
            _forget_coding_cursors(db, account, (), clear_at=at or now())
            return removed

    def trim_stored_quoted_history(self):
        """One-off cleanup: trim quoted reply history from already stored emails, as new
        mail is trimmed on collection. Run with the collector stopped. Versions and review
        state are unchanged; set-aside emails whose text changed are offered again."""
        changed = 0
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute("SELECT * FROM events WHERE kind IN ('gmail.message','salesflare.email')").fetchall()
            for row in rows:
                metadata = json.loads(row['metadata'])
                if 'quoted_history_chars' in metadata:
                    continue
                if row['kind'] == 'salesflare.email':
                    header, _, text = row['body'].partition('\n\n')
                    text, quoted = trim_quoted_history(text, row['title'])
                    body = header + '\n\n' + text
                else:
                    body, quoted = trim_quoted_history(row['body'], row['title'])
                if not quoted:
                    continue
                # A body cut at the size limit was cut inside the quoted part.
                metadata.update(truncated=bool(metadata.get('truncated')) and len(body) > 40000,
                                quoted_history_chars=quoted, quoted_history_shortened=quoted > QUOTED_HISTORY_KEPT)
                event = {'account_id': row['account_id'], 'source_id': row['source_id'], 'kind': row['kind'],
                         'occurred_at': row['occurred_at'], 'title': row['title'], 'body': body,
                         'metadata': metadata, 'deleted': bool(row['deleted'])}
                # not a version: once after an upgrade: quoted history cut from a mail, which the quoted mails hold themselves
                db.execute('UPDATE events SET body=?,metadata=?,content_hash=?,deferrals=0 WHERE id=?',
                           (body, encoded(metadata), hashlib.sha256(encoded(event).encode()).hexdigest(), row['id']))
                changed += 1
        return {'trimmed': changed, 'emails': len(rows)}

    def purge_gmail_exclusions(self, account):
        terms = [term.casefold() for term in account.get('excluded_terms', []) if term]
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            source_ids = []
            for row in db.execute("SELECT source_id,title,body,metadata FROM events WHERE account_id=? AND kind='gmail.message'",
                                  (account['id'],)):
                if any(term in html.unescape(value).casefold() for term in terms
                       for value in [row['title'], row['body'], *json.loads(row['metadata']).values()]
                       if isinstance(value, str)):
                    source_ids.append(row['source_id'])
            return {'removed': self.exclude_sources(db, account['id'], source_ids)}

    def purge_email_subject_exclusions(self, config):
        """Remove already-stored emails whose subject the owner excluded; checkpoints untouched."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            removed = {}
            for row in db.execute("SELECT account_id,source_id,title FROM events WHERE kind IN ('gmail.message','salesflare.email')").fetchall():
                if email_subject_excluded(config, row['title']):
                    removed.setdefault(row['account_id'], []).append(row['source_id'])
            return {account: self.exclude_sources(db, account, ids, reason='email_subject_excluded')
                    for account, ids in removed.items()}

    def purge_calendar_exclusions(self, account):
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            source_ids = [r['source_id'] for r in db.execute(
                "SELECT source_id,title FROM events WHERE account_id=? AND kind='calendar.event'", (account['id'],))
                if calendar_title_excluded(account, r['title'])]
            return {'removed': self.exclude_sources(db, account['id'], source_ids,
                                                   reason='calendar_title_excluded')}

    @contextlib.contextmanager
    def keep_open(self):
        """Service lifetime only, after startup migrations and message protection. Never used for queries by workers."""
        with contextlib.closing(sqlite3.connect(self.path, timeout=20, isolation_level=None)) as keeper:
            keeper.execute('PRAGMA query_only=ON')
            # Opening SQLite is lazy. Enter WAL mode, then finish the read so no snapshot pins the WAL.
            keeper.execute('SELECT 1 FROM sqlite_master LIMIT 1').fetchall()
            # Writer connections still run SQLite's default passive autocheckpoint.
            self._ready = []
            try:
                yield
            finally:
                with self._ROOM:
                    ready, self._ready = self._ready, None
                for db in ready:
                    db.close()

    # A few connections stay open for the next request or worker's round, while the service runs (keep_open). A new one
    # reads the whole schema at its first query, some 10 ms: a fifth of a person's page, half of its head.
    READY = 3
    _ROOM = threading.Lock()
    _ready = None

    def _file(self):
        found = os.stat(self.path)
        return found.st_dev, found.st_ino  # a restore puts another file there

    # One new connection at a time for the background, and one for the pages: reading the schema takes and gives back memory
    # hundreds of thousands of times, under SQLite's one lock for it. Alone it is 20 ms; the fifty threads of a start
    # took a second of the processors for each, and every page with them.
    _OPENING = {True: threading.Lock(), False: threading.Lock()}

    def _open(self, timing):
        """A new connection, set up and its schema read; or one that came back while this waited its turn."""
        began = time.monotonic()
        with self._OPENING[timing is None]:
            db = self._take_ready()
            if db is not None:
                return db
            file = self._file() if self._ready is not None else None
            db = sqlite3.connect(self.path, timeout=self.BUSY_TIMEOUT, factory=StoreConnection, check_same_thread=self._ready is None)
            db.file, db.sealer, db.give_back = file, self.sealer, self._give_back if file else None
            with contextlib.suppress(sqlite3.OperationalError):  # locked: its first query says so
                db.execute('SELECT 1 FROM sqlite_master LIMIT 1').fetchone()  # reads the schema, as that query would
        db.row_factory = sqlite3.Row
        db.protected = self.protected
        if self.sealer:
            message_seal.attach(db, self.sealer)
            db.execute('PRAGMA secure_delete=ON')  # a deleted or replaced message leaves no copy in a free page
        db.kept_rows = db.row_factory
        db.wipes = db.execute('PRAGMA secure_delete').fetchone()[0]
        db.as_new = dict(db.__dict__)
        if timing is not None:
            timing['db_open'] = timing.get('db_open', 0) + time.monotonic() - began
            timing['db_connections'] += 1
        return db

    def _take_ready(self):
        while ready := self._ready:
            try:
                db = ready.pop()
            except IndexError:  # another thread took the last one
                return None
            if db.file == self._file() and db.sealer is self.sealer and db.protected == self.protected:
                return db
            db.close()
        return None

    def _give_back(self, db):
        """A request's or round's connection when that ended (timing.close_kept): kept if there is room and nothing of it
        is left behind (an open query pins the log file, a table of its own is somebody else's)."""
        try:
            db.end_reads()
            if self._ready is not None and len(self._ready) < self.READY and not db.in_transaction and \
                    not db.execute('SELECT 1 FROM temp.sqlite_master LIMIT 1').fetchone() and \
                    db.execute('PRAGMA secure_delete').fetchone()[0] == db.wipes:  # a removal turned it on for itself
                db.execute('PRAGMA shrink_memory')  # the pages it read
                db.set_authorizer(None)
                # What was read and kept on it (crm.aliases, by its own changes) doesn't know what other connections write
                as_new = db.as_new
                db.__dict__.clear()
                db.__dict__.update(as_new, as_new=as_new)
                with self._ROOM:  # others may have come back meanwhile
                    if self._ready is not None and len(self._ready) < self.READY:
                        self._ready.append(db)
                        return
        except (sqlite3.Error, AttributeError):  # AttributeError: the service stopped meanwhile
            pass
        db.close()

    def empty_wal(self):
        """What was deleted or sealed since leaves the log file too. The service's idle connection keeps that file, so no
        step's close removes it any more: upkeep calls this every ten minutes. A busy reader keeps it until the next time."""
        with contextlib.closing(sqlite3.connect(self.path, timeout=1)) as db:
            return not db.execute('PRAGMA wal_checkpoint(TRUNCATE)').fetchone()[0]

    def log_gone(self):
        """Whether another program deleted the log this one still writes to, as it can once this one lost its locks (tests/live_files.py):
        what is written from here on may be lost. Seen on Linux only, and until a restart. Said once, and counted."""
        mine = f'{os.path.realpath(self.path)}-wal (deleted)'
        found = False
        with contextlib.suppress(OSError):
            for one in os.scandir('/proc/self/fd'):
                with contextlib.suppress(OSError):  # closed meanwhile
                    found = found or os.readlink(one.path) == mine
        if found and not self._log_gone_said:
            self._log_gone_said = True
            LOG.error('the database log was deleted while in use: what is saved now can be lost')
            self.record_error('service', 'DatabaseLogDeleted', 'database log deleted while in use', 'machine/store/core.py', 'log_gone')
        return found

    _log_gone_said = False

    @contextlib.contextmanager
    def connect(self):
        """A connection in a transaction of its own (committed when the block ends, rolled back on an error). During a
        request (the dashboard's, the API's) the connection goes back for the request's next connect instead of being
        closed, and the request closes it when it ends (timing.close_kept): opening one reads the whole schema, sets it
        up and attaches the sealer, and the status poll asked for some 40 of them. A connect inside another one's block
        gets a connection of its own, as before."""
        timing = getattr(_REQUEST_TIMING, 'value', None)  # a request being answered on this thread: its database time
        if timing is None:
            with self._connect() as db:
                db.write_caller = sys._getframe(2).f_code  # past contextlib.__enter__, at the caller's with block
                yield db
            return
        started = time.monotonic()
        held = None
        try:
            with self._connect(timing, started) as db:
                held = time.monotonic()
                db.write_caller = sys._getframe(2).f_code
                yield db
        finally:
            done = time.monotonic()
            timing['db_held'] += done - (held or done)
            if held is None:
                timing['db_wait'] += done - started

    def _wake_runs(self, db):
        """A run was queued in the transaction that just went in: its worker looks now (prep_starts.py)."""
        if db.queued_run:
            db.queued_run = False
            self.preparation_wake.set()

    @contextlib.contextmanager
    def _connect(self, timing=None, started=0.0):
        keeps = getattr(_ROUND, 'value', None) if timing is None else timing
        kept = None if keeps is None else keeps.setdefault('kept', {}).setdefault((str(self.path), id(self.sealer), self.protected), [])
        db = kept.pop() if kept else self._take_ready() or self._open(timing)
        db.row_factory, db.isolation_level = db.kept_rows, ''  # kept from an earlier connect: as a new one would be
        version = db.execute('PRAGMA schema_version').fetchone()[0] if self.sealer and self.protected else None
        if version is not None and version != self._sealed_schema and (
                timing is None or aside(self.guard_new_tables, 'sealed guards')) and self._guarding.acquire(blocking=False):
            # a table made since (a migration, joining a Fleet): its guards, and anything it got meanwhile
            # (message_seal.seal_new). Only columns not on record as sealed through are read: reading them all is
            # seconds of CPU on a large database. A request (a page's read, a press) never waits for it behind an
            # import: it hands this to the side thread (timing.aside) and goes on. One thread at a time does it;
            # another goes on, what it writes before a guard is there is sealed by that read. The version cached
            # is the one read before the columns were: a table made meanwhile is checked on the next connect.
            try:
                sealed_now = message_seal.seal_new(db)
                self._sealed_schema = version
                if sealed_now:  # their plain text leaves the log too (secure_delete already cleared the old cells)
                    LOG.info('message contents sealed in place: %s values', sealed_now)
                    with contextlib.suppress(sqlite3.OperationalError):
                        self.empty_wal()  # 1 s at most; a busy reader keeps it until upkeep's next empty_wal
            except sqlite3.OperationalError as error:  # busy: the next connect tries again; this one goes on
                if 'locked' not in str(error):
                    raise
                LOG.warning('sealed guards wait: %s', error)
            finally:
                self._guarding.release()
        db.execute('PRAGMA foreign_keys=ON')
        db.keep_proposals = self.config.get('keep_proposals', True) is not False  # machine/store/proposals.py
        db.journal_scrub = self.config.get('journal_scrub', True) is not False  # machine/journal_scrub.py
        db.accounts = self.accounts  # the side a row is stamped with when written (machine/store/row_sides.py)
        db.ai_ledger = self.config.get('ai_ledger', True) is not False  # machine/ai_access.py: a connected AI's calls, content-free, for good
        db.keep_outcomes = action_outcomes.keeps(self.config)  # machine/store/action_outcomes.py
        if db.keep_outcomes is not getattr(self, '_outcome_triggers', True):  # the config came after ensure(): its job-state triggers follow once
            with db:
                action_outcomes.triggers(db, db.keep_outcomes)
            self._outcome_triggers = db.keep_outcomes
        if timing is not None:  # opened and set up: waiting on a lock to read the schema counts here
            timing['db_wait'] += time.monotonic() - started
        if timing is None and (kept is not None or db.give_back) or kept is not None and db.reads is None and db.give_back:
            db.reads = []
        try:
            with db:
                yield db
            self._wake_runs(db)  # it is in; before the connection goes back, where the next one may take it at once
        finally:
            if timing is None:
                db.end_reads()  # a round's next step starts on the database as it is then
            if kept is not None and not db.in_transaction:
                kept.append(db)
            elif kept is None and db.give_back:  # a thread with no round of its own (a connection's reads, a run)
                db.give_back(db)
            else:
                db.close()

    def guard_new_tables(self):
        with self.connect():  # outside a request, the connect itself makes them (_connect)
            pass

    def checkpoint(self, account, *, db=None):
        if db is not None:
            return checkpoint(db, account)
        with self.connect() as db:
            return checkpoint(db, account)

    def own_slack_ids(self, accounts):
        """The owner's own Slack user IDs (own_message): those of the Slack accounts connected now, and of every one
        connected before, kept for good (enrich_prefs OWN_SLACK_IDS). A workspace disconnected later keeps its messages,
        and the owner's own replies among them stay theirs, never someone waiting on them."""
        ids = {str(a['user_id']) for a in accounts or () if a.get('service') == 'slack' and a.get('user_id')}
        with self.connect() as db:
            try:
                kept = json.loads(enrichment.pref(db, OWN_SLACK_IDS) or '[]')
            except ValueError:
                kept = []
            kept = {str(i) for i in kept} if isinstance(kept, list) else set()
            if not ids <= kept:
                enrichment.set_pref(db, OWN_SLACK_IDS, json.dumps(sorted(kept | ids)))
        return kept | ids

    def tool_approval_proposal(self, proposal_id, title, detail):
        if (not re.fullmatch(r'[a-f0-9]{64}', str(proposal_id)) or not isinstance(detail, str) or
                len(detail.encode()) > 55000 or hashlib.sha256(detail.encode()).hexdigest() != proposal_id or
                not isinstance(title, str) or len(title) > 80):
            raise ValueError('Invalid full approval proposal')
        with self.connect() as db:
            # Content-addressed and immutable: retries reuse the same exact proposal.
            db.execute('INSERT OR IGNORE INTO tool_approval_proposals VALUES(?,?,?,?)',
                       (proposal_id, title, detail, now()))
        return proposal_id

    def tool_approval_document(self, proposal_id):
        if not re.fullmatch(r'[a-f0-9]{64}', str(proposal_id)):
            raise ValueError('Unknown approval proposal')
        with self.connect() as db:
            row = db.execute('SELECT * FROM tool_approval_proposals WHERE id=?', (proposal_id,)).fetchone()
            if not row:
                raise ValueError('Unknown approval proposal')
            return dict(row)

        # Rows older than 30 days go in the nightly retention run (retention.py), after their daily counts are kept.

    AHEAD_BLOCKERS = ("FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id WHERE p.status='cancelled' "
                      "AND trim(coalesce(p.reason,''))<>'' AND (s.status='pending' OR s.status='snoozed' AND s.resume_status='pending')")
    COUNT_AHEAD_BLOCKERS = 'SELECT count(*) ' + AHEAD_BLOCKERS
    BLOCK_AHEAD_AGAIN = "UPDATE preparations SET status='blocked' WHERE suggestion_id IN (SELECT p.suggestion_id " + AHEAD_BLOCKERS + ')'

    def keep_linked_number(self, jid):
        """graph.keep_linked_number, for the WhatsApp source."""
        with self.connect() as db:
            graph.keep_linked_number(db, jid, now())

    def fix_done(self, name):
        with self.connect() as db:
            return fix_done(db, name)

    def requeue_once(self, name, find):
        """Once (store_fixes): the messages find(db) gives go back to the review, pending with no deferrals, after a copy
        of the database (copy_before). find is asked again in the write transaction, so it acts on them as they are then.
        Returns how many (review_requeue.py)."""
        if self.fix_done(name):
            return 0
        with self.connect() as db:
            found = find(db)
        if found:
            self.copy_before(name)
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute('SELECT 1 FROM store_fixes WHERE name=?', (name,)).fetchone():
                return 0
            found = sorted(find(db))
            db.executemany('UPDATE events SET analyzed_version=min(analyzed_version,version-1),deferrals=0 WHERE id=?', [(i,) for i in found])
            db.execute('INSERT INTO store_fixes(name,at) VALUES(?,?)', (name, now()))
        return len(found)

    def mark_fix_done(self, name):
        """A one-time fix that keeps its own progress (plain_keys.py) is over: fix_done(name) says so from here on."""
        with self.connect() as db:
            db.execute('INSERT OR IGNORE INTO store_fixes(name,at) VALUES(?,?)', (name, now()))

    @staticmethod
    def restore_metadata(db, row_id, metadata, hashes=None):
        """One message's metadata stored again as given: the same metadata sealed with today's plain keys, or with a
        key renamed (plain_keys.py, which made it from the stored one), or with an old link made the current one
        (salesflare_links.py). hashes (old, new) moves its content hash along when it is still the old one, so the
        next sync finds the same event."""
        # not a version: the same metadata, sealed again with other plain keys, a key renamed or a link made current
        db.execute('UPDATE events SET metadata=? WHERE id=?', (metadata, row_id))
        if hashes:
            db.execute('UPDATE events SET content_hash=? WHERE id=? AND content_hash=?', (hashes[1], row_id, hashes[0]))

    def copy_before(self, name):
        """A copy of the database next to it before a one-time fix changes it (events.sqlite.before-<name>-<time>Z, only
        the owner can read it; retention rotates it like other copies)."""
        copy = self.path.with_name(f'{self.path.name}.before-{name}-{timeutil.clock():%Y%m%dT%H%M%SZ}')
        fd = os.open(copy, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.close(fd)
        with contextlib.closing(sqlite3.connect(self.path, timeout=60)) as source, contextlib.closing(sqlite3.connect(copy)) as target:
            source.backup(target)  # a consistent copy while the service keeps writing
        return copy

    def restore_ahead_blockers(self):
        """Once: settle_ahead used to cancel the blocker of a prepared-ahead run it sent out as a new to-do, so the owner
        never saw its reason, questions, Answer or Try again. Those preparations (canceled, reason kept, on a waiting or
        snoozed new to-do) are blocked again. A copy of the database comes first, next to it (retention rotates it).
        Returns how many."""
        name = 'ahead-blockers'
        with self.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS store_fixes(name TEXT PRIMARY KEY,at TEXT NOT NULL)')
            if db.execute('SELECT 1 FROM store_fixes WHERE name=?', (name,)).fetchone():
                return 0
            found = db.execute(self.COUNT_AHEAD_BLOCKERS).fetchone()[0]
        if found:
            self.copy_before(name)
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute('SELECT 1 FROM store_fixes WHERE name=?', (name,)).fetchone():
                return 0
            changed = db.execute(self.BLOCK_AHEAD_AGAIN).rowcount
            db.execute('INSERT INTO store_fixes(name,at) VALUES(?,?)', (name, now()))
        return changed
