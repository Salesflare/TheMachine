"""The database's schema version: `PRAGMA user_version` says which schema a database is at, and `schema_migrations`
keeps one row per step that brought it there (its number, what it was, when, what it did). An export's manifest
carries it (machine/export/moving.py), so an archive says which schema wrote it, and a newer program opening an older database
knows where it starts.

Tables are made with CREATE TABLE IF NOT EXISTS and columns added when missing, so the schema needs no numbered step
to come into being. What gets a number is the set of tables: a pull request that adds, renames or drops a table
raises SCHEMA_VERSION, adds its line to MIGRATIONS and sets TABLES_DIGEST, and tests/test_schema_version.py fails
until it does. A column added to a table that exists keeps the number: older rows have NULL or its default there,
as every reader already expects.

A step that changes data (a drop, a backfill) is a function in STEPS. It runs once, in the store's start-up
transaction, and its note says what it did. A database newer than the code (after a rollback) keeps its number:
nothing is undone, and the newer code's rows stay."""
import hashlib

import timeutil
from machine.store import list_refs, salesflare_links

SCHEMA_VERSION = 89

MIGRATIONS = {
    1: 'Baseline: the tables of machine/export/inventory.py; network_sent (no code since 2026-10-21) dropped when empty',
    2: 'private_gone: ids of private messages that went (an exclusion or Delete permanently), for the knowledge export',
    3: 'note_versions: earlier versions of USER.md and MEMORY.md (machine/runs/note_history.py), a new table, empty',
    4: "r2_*: the R2 check's own run database (evals/regeneration/rebuild.py), listed; a Machine's tables are unchanged",
    5: 'whatsapp_voice_notes: what a WhatsApp voice note said, written down (machine/sources/whatsapp_voice.py)',
    list_refs.STEP: 'Ids in six JSON lists as rows, one side table each (machine/store/list_refs.py), filled from the lists',
    7: "openclaw_jobs and openclaw_import_state: OpenClaw's own jobs kept as records (machine/routines/openclaw_records.py)",
    8: "grant_lists_key: the key of grant history's Only about and Never about fingerprints (machine/grant_history.py), a new table",
    9: 'result_files: Do it result files kept as records (machine/runs/result_files.py), a new table, empty',
    10: "phone_devices: phones that send their notifications through The Machine's app (phone_app.py), a new table, empty",
    11: "r2b_*: the R2b check's own run database (evals/regeneration/kinds.py), listed; a Machine's tables are unchanged",
    12: "whatsapp_media_left_out: messages whose photo or voice note the owner's rules left out, ids only (machine/sources/whatsapp_images.py), a new table, empty",
    13: 'done_elsewhere_judged and done_elsewhere_turns: what a Mark done read and the turns it spent (done_elsewhere.py), new tables, empty',
    14: "browser_devices, browser_inbox and browser_forgotten: browsers that send their history through The Machine's extension (browser_history.py), new tables, empty",
    15: 'mail_cleanup_spam: Spam cleanup picks per mailbox and address (machine/routines/mail_cleanup.py), new table, empty',
    salesflare_links.STEP: "Salesflare links: stored account links to the broken info page open the account's feed (salesflare_links.py)",
    17: 'task_links: which task in a task app (Todoist) is which to-do (machine/todos/task_sync.py), a new table, empty',
    18: 'leaddelta_people: LeadDelta connections as listed (machine/people/leaddelta.py), a new table, empty',
    19: "obsidian_notes: what the Machine has of an Obsidian vault the desktop app sends, keys and hashes only (machine/sources/obsidian.py), a new table, empty",
    20: 'graph_probable: what a Graph build keeps so the next one compares again only what changed (machine/graph/kept.py), a new table, empty',
    21: 'linkedin_welcome, linkedin_welcome_people and linkedin_welcome_steps: the LinkedIn welcome (machine/people/linkedin_welcome.py), new tables, empty',
    22: "chat_groups: a chat group's own picture and members from its source (machine/sources/chat_groups.py); group_asks in the Telegram store, new tables, empty",
    23: "browser_seen, browser_hidden, browser_retired, browser_generation, browser_rules, browser_dkey, browser_reach, browser_removals and browser_ahead: Browser history's search keys, Delete shared history, key rules, deletion keys, removals' reach and visits stamped ahead (browser_history.py), new tables",
    24: 'signal_receipts: outgoing delivery and read receipts in the Signal store (machine/chat_stores/signal_store.py), a new table, empty',
    25: 'inbox_state: Inbox Done and Snooze choices and their history, a new table, empty',
    26: 'goals, goal_evidence and goal_runs: the owner\'s goals, the quotes they were found in and the weekly run that finds them (machine/routines/goals.py), new tables, empty',
    27: "forgotten_vectors: a forgotten fact's vector, read only so it is not learned again (machine/learning/history_notes.py), a new table, empty",
    28: 'discover_topics, discover_finds and discover_seen: the Discoveries template (machine/routines/discoveries.py), new tables, empty',
    29: 'doc_mentions and doc_mention_mark: which messages link which Google Docs, for kept documents on their projects (machine/graph/doc_links.py), new tables, empty',
    30: 'doc_passages, doc_passage_state and passage_search: kept documents and notes in parts with where each is, and their word index (machine/search/passages.py), new tables, filled a little at a time',
    31: 'attachment_files and attachment_scan: which email holds the parts of which file, and how far the scan for email files went (machine/search/attachment_passages.py), new tables, filled a little at a time',
    32: 'result_passages, result_passage_state and result_passage_search: kept Do it results in parts, found by later work (machine/search/result_search.py), new tables, filled a little at a time',
    33: "linkedin_sequences and linkedin_limits: LinkedIn sequences and the account-wide limits (linkedin_sequences.py); the LinkedIn welcome's "
        'linkedin_welcome moved in as the first sequence and dropped, its people tagged with it',
    34: 'imessage_receipts: delivery and read states of the owner\'s own iMessages (machine/sources/imessage.py), a new table, empty',
    35: 'offers and offers_shown: what the owner said to a connected AI\'s suggestions, and which went out where (machine/app/offers.py), new tables, empty',
    36: 'ai_asks: what a connected AI asked its owner to do, found by a hash of its link (machine/store/ai_asks.py), a new table, empty',
    37: 'email_bounce_backfill: how far the look back for missed delivery reports went per mailbox (machine/people/bounce_backfill.py), a new table, empty',
    38: 'todo_private_notes: private background a connected AI saved on a to-do (machine/store/todo_context.py), a new table, empty',
    39: 'ai_draft_reads: which exact draft a connected AI showed its owner, before it may ask to send it (machine/ai_access.py), a new table, empty',
    40: 'bot_jobs, bot_conversations and bot_outbox: messages to the bot, the to-do each conversation is about and the replies (machine/bot/jobs.py), new tables, empty',
    41: 'todo_private_notes arrives here: number 38 was reserved for it, but 40 went out first without the table (machine/store/todo_context.py), a new table, empty',
    42: 'ai_draft_reads arrives here: number 39 was reserved for it, but 40 went out first without the table (machine/ai_access.py), a new table, empty',
    43: 'try_log and try_state: Try next\'s picks and answers, its off switch and holdout group (machine/app/try_next.py), new tables, empty',
    44: 'inbox_areas: the owner\'s own Work or Personal per Inbox conversation (machine/store/inbox_areas.py), a new table, empty',
    45: 'seal_backfills: the seal guards in place over columns sealed through, by hash (machine/message_seal.py), a new table, empty',
    46: "ai_questions and ai_question_days: an AI visibility service's numbers per question, for experiments (machine/experiments/questions.py), new tables, empty",
    47: 'read_gaps: stretches of time the live reads left out, read behind them (machine/sources/read_gaps.py), a new table, empty',
    48: "experiments: tests proposed for the owner's goals, what was approved and what came of them (machine/experiments/ledger.py), a new table, empty",
    49: "experiment_steps: what an approved experiment's program did, one row per step with its receipt (machine/experiments/ledger.py), a new table, empty",
    50: 'tool_servers: when each tool server was first seen, what a session ran without and what a to-do asked back (machine/store/tool_server_use.py), a new table, empty',
    51: 'search_order_counts: how often a cited message stood where in two orders of search (machine/search/compare_orders.py), a new table, empty',
    52: 'recall_files, recall_passages, recall_vectors and recall_search: notes and conversations as our own engine\'s memory_search finds them (machine/search/recall_index.py), new tables, filled a little at a time while own_loop is on',
    53: 'runtime_items, runtime_runs, runtime_calls and model_use: our own engine\'s to-do sessions, its runs, what each call used and one-shot tokens per purpose (machine/store/runtime_items.py, machine/store/model_use.py), new tables, empty',
    54: 'speed_days: how fast this Machine\'s own work went per day, counts and seconds only (machine/speed_days.py), a new table, empty',
    55: 'mail_met and mail_met_left: who the owner wrote to by mail and when each address first wrote, and the messages still to read for it (machine/store/mail_met.py), new tables, filled a little at a time',
    56: 'kinds_held: which kinds of message each account ever held (machine/store/kinds_held.py), a new table, filled by one read after the first list',
    57: "review_given and review_cut: how much of each message a review's answers brought it, and what came back cut (machine/store/review_delivery.py), new tables, empty",
    58: 'review_missed and review_missed_counts: messages a review closed without their full text, and how many (machine/store/review_missed.py), new tables, empty',
    59: 'routine_asks: what a chat did to a routine, ids only (machine/routines/asked.py), a new table, empty',
    60: 'graph_who, graph_message, graph_on and their totals: who is on each message, for the Graph\'s builds (machine/graph/lists.py), new tables, filled a little at a time',
    61: 'event_counts_saved: how many messages each connection has, as last counted, for the first list after a start (machine/store/event_counts.py), a new table, empty',
    62: 'graph_person, graph_find, graph_who_due and graph_about: per person what a Graph build of only the changed people asks of the others (machine/graph/part.py), new tables, filled by the next build',
    63: 'doc_about and doc_about_state: which people, organizations and projects a kept document or note is about, by its own words (machine/graph/doc_about.py), new tables, filled a little at a time; doc_mentions also has what a document is called, its link and who shared it, and every message is read again for them',
    64: 'quotes_left: messages that went whose quotes in tool calls are still to be cleared, ids and hashes only (machine/runs/quotes_left.py), a new table, empty',
    65: 'doc_about_names: which change last touched each name kept documents are read for, numbers and digests only (machine/graph/doc_names.py), a new table, filled by the next step',
    66: 'telegram_said: the last days of the chat with the Telegram bot, sealed (machine/store/telegram_said.py), a new table, empty',
    67: "whatsapp_pairs: which WhatsApp message is only the sharp file of an HD photo or video before it, ids and answers only (machine/sources/whatsapp_hd.py), a new table, empty",
    68: 'doc_meaning, doc_meaning_state and doc_off: which project a kept document is close to by meaning, and what the owner took off, ids only (machine/graph/doc_meaning.py), new tables, empty',
    69: 'doc_meaning_projects: how each project was when documents were last compared with it by meaning, counts and days only (machine/graph/doc_meaning.py), a new table, empty',
    70: 'todo_vectors: what the open to-dos\' starts search with, kept across restarts, sealed where messages are (machine/search/asked_vectors.py), a new table, filled a few at a time',
    71: 'time_drain_times and time_drain_mark: what the owner does again and again, hashes, times and ids only (machine/routines/drains.py), new tables, empty',
    72: 'detail_sources: what each source says of a detail about someone (machine/sources/detail_sources.py), a new table, filled a batch at a time once its flag is on; person_facts and changes say which account and message, and changes by which rule (new columns, empty)',
    73: 'admin_queue, admin_state, admin_papers, admin_refs, admin_buys, admin_contracts, admin_uses and admin_said: what the owner bought and pays for, read from their mail '
        '(machine/admin/papers.py), new tables, filled a little at a time while `admin` is on',
    74: 'mail_spam_moved: the mail Spam cleanup moved to spam by itself, codes, times and addresses only (machine/routines/spam_auto.py), a new table, empty',
    75: 'admin_lines: which purchases stand in the sections of the Admin page (machine/admin/lines.py), a new table, filled once from the purchases there are while `admin` is on',
    76: 'title_groups: what kind of work a job title is, for the counts on a page',
    77: 'event_days: which days each message names in digits, message ids and days only (machine/store/said_days.py), a new table, filled a little at a time',
    78: 'signature_reads: whose email signature was read last, by its fingerprint, and who is next (machine/people/signature_details.py), a new table, filled once its flag is on',
    79: 'graph_doubles: the same person or company twice, asked once or merged, and what each had before (machine/graph/doubles.py), a new table, empty',
    80: 'admin_queue.sender, line and weigh: whose mail waits, as hashes, so a sender is asked about once (machine/admin/sieve.py), new columns, filled a batch at a time while `admin` is on',
    81: 'departure_reads: which automatic replies say that someone left, codes and fingerprints only (machine/people/departures.py), a new table, filled once its flag is on',
    82: 'school_mail: which mails from a school, daycare, club or camp were read and the days in them (machine/knowledge/school_days.py), a new table, empty while `school_days` is off',
    83: 'graph_parted: whose identities a Graph build told apart, until what was kept on them went to whom it is about (machine/graph/parted.py), a new table, empty',
    84: 'follow_up_days_off: the public holidays on the holidays calendars the owner follows, dates only (machine/people/follow_ups.py), a new table, empty',
    85: 'fact_said: where else the owner said a fact, ids and times only (machine/store/facts.py), a new table, empty',
    86: 'archive_prefs and mail_archives: whether the mail of a finished to-do is archived too, and each such move, ids and codes only (machine/store/archive_on_done.py), new tables, empty',
    87: 'inbox_cleanup and inbox_cleanup_senders: Inbox Cleanup’s switches, what it took over and what archiving learned (machine/routines/inbox_cleanup.py), new tables, empty; mail_cleanup_items gets batch, was and moved, empty',
    88: 'main_chat: Chat, the one conversation with the owner, sealed, kept until they delete it (machine/store/main_chat.py), a new table, empty',
    89: 'findings, finding_events, finding_state, finding_parts, work_kinds and work_kind_items: what the proactive work found, checked and was told no to, before it is a to-do '
        '(machine/store/findings.py, machine/routines/consequences.py, machine/routines/takeover.py), new tables, empty',
}

# tables_digest(machine/export/inventory.TABLES) at SCHEMA_VERSION
TABLES_DIGEST = '14dc903fbedc3c4df6b84512cb9ef7857c0f8a38beb5c841f27c9f497dba3c98'


def tables_digest(names):
    return hashlib.sha256('\n'.join(sorted(names)).encode()).hexdigest()


def _drop_network_sent(db):
    """network_sent: which Network questions went out, kept for one day in October 2026 (ids and times, no text);
    the code that wrote and read it is gone. Dropped when empty; with a row left it stays, and exports as it is."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='network_sent'").fetchone():
        return 'network_sent: not there'
    left = db.execute('SELECT count(*) FROM network_sent').fetchone()[0]
    if left:
        return f'network_sent: kept, {left} row(s)'
    db.execute('DROP TABLE network_sent')
    return 'network_sent: dropped, empty'


def _fill_list_refs(db):
    """The side tables of the six id lists, filled from every list in chunks (list_refs.fill); again gives the same."""
    return list_refs.note(list_refs.fill(db))


STEPS = {1: _drop_network_sent, list_refs.STEP: _fill_list_refs, salesflare_links.STEP: salesflare_links.move}


def version(db):
    return db.execute('PRAGMA user_version').fetchone()[0]


def ensure(db):
    """Bring the database to SCHEMA_VERSION: each step above its version once, with its row, then user_version.
    Returns the version the database is at (a newer one is left as it is)."""
    db.execute('CREATE TABLE IF NOT EXISTS schema_migrations(version INTEGER PRIMARY KEY,name TEXT NOT NULL,at TEXT NOT NULL,note TEXT)')
    have = version(db)
    if have >= SCHEMA_VERSION:
        return have
    for number in sorted(n for n in MIGRATIONS if have < n <= SCHEMA_VERSION):
        step = STEPS.get(number)
        db.execute('INSERT OR IGNORE INTO schema_migrations(version,name,at,note) VALUES(?,?,?,?)',
                   (number, MIGRATIONS[number], timeutil.stamp(), step(db) if step else None))
    db.execute(f'PRAGMA user_version={int(SCHEMA_VERSION)}')
    return SCHEMA_VERSION
