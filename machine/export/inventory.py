"""Everything a Machine knows, by part: the one list that an export, an import and any other way out (a portable copy
for another AI, say) read from, so none of them misses a table, a folder or a conversation (docs/moving.md).

- PARTS: the parts an export's manifest lists, in the owner's words.
- TABLES: every table The Machine creates, with its part. tests/test_export_complete.py fails when the code creates a
  table that is not in it, so a new table can't be left out of an export by accident.
- RETENTION: every table's retention class (keep, regenerable, operational, ephemeral), checked against the code's
  time prunes. A change to the set of tables raises the schema version (machine/store/schema_version.py).
- Deletion reach (LINKS, TEXT, NO_PERSONAL, LEDGER, OWN): what ties every table's rows to what each deletion path
  removes, or why it holds nothing about a person or a message. deletion_reach.py deletes by it.
- DATA_FILES: what sits in the data folder by name, with its part (the whole folder moves; this only names it).
- HOME_AREAS: what lives outside the data folder, under the home folder (OpenClaw's conversations, the send logs).
- NOT_EXPORTED: what can't move, and why. An export's manifest carries it, with what is true on that install.

- COPY_NAME, is_copy: older copies of a database, one rule for the rotation (retention.py), the export and below.

Reading:
- databases(config_path): the live SQLite files of an install, [(name, path)].
- rows(path, table, key): one table's rows as dicts, opened (sealed message text in the clear), streamed.
- walk(config_path, ...): one iterator over everything, [Item]: each row of each table, each file. It reads, never
  writes, and holds one row or one file name at a time, so it runs on a small hosted Machine too.
- digest(db, table): (rows, sha256) of a table in a stable order: what the manifest lists and an import checks."""
import base64
import collections
import hashlib
import json
import os
import re
import sqlite3
from contextlib import closing
from pathlib import Path

from machine.store import list_refs

PARTS = {
    'messages': 'Messages from all sources',
    'conversations': 'Conversations with your AI',
    'todos': 'To-dos, with their history and events',
    'drafts': 'Drafts, sends and their undo history',
    'decisions': 'Decisions',
    'promises': 'Promises',
    'memories': 'Memories and what it learned about people',
    'preferences': 'Learned preferences',
    'graph': 'The Graph: people, organizations and projects',
    'skills': 'Skills',
    'agents': 'Agent jobs, their transcripts and work folders',
    'attachments': 'Attachments and photos',
    'sharing': 'Fleet, Network and sharing',
    'activity': 'Activity and history',
    'settings': 'Configuration',
    'workspace': "Your AI's workspace (memory notes, USER.md)",
    'index': 'Search and similarity indexes',
}


def _names(text):
    return text.split()


# Every table The Machine creates (CREATE TABLE in the code), by part. An index (search, similarity) is exported too:
# rebuilding it would cost hours on a big mailbox.
_BY_PART = {
    'messages': _names('''events event_versions source_deletions private_gone checkpoints sync_activity sync_daily coverage_spans coverage_span_counts history_backfill read_gaps android_inbox browser_inbox obsidian_notes imessage_receipts
        android_receipts android_feed_health chats messages state outbox signal_state signal_chats signal_messages signal_outbox signal_receipts photo_asks group_asks chat_groups email_bounce_events email_bounce_scan email_bounce_cc email_bounce_cc_scan
        email_bounces email_bounce_backfill own_addresses own_address_choices own_address_fetched own_domains slack_members meet_links meet_log
        meet_pins meet_seen meet_sessions meet_prefs meeting_moves talk_lines main_chat moved_in'''),
    'todos': _names('''suggestions suggestion_keys todo_moves card_moves card_uses decision_asks analyses review_runs review_save_failures review_given review_cut review_missed review_missed_counts first_pass first_look_ahead ahead_holds feedback_prompts
        recaps recap_items thread_snoozes mail_archives slipped milestones chat_stops todo_private_notes preparations preparation_runs preparation_calls quotes_left tool_servers
        recurring_cards recurring_offers recurring_series routines routine_offers time_drain_times time_drain_mark findings finding_events finding_state finding_parts work_kinds work_kind_items offers offers_shown try_log try_state routine_runs routine_changes routine_asks openclaw_jobs openclaw_import_state inbox_cleanup inbox_cleanup_senders mail_cleanup_items mail_cleanup_senders mail_cleanup_spam mail_spam_moved facebook_birthdays digest_items digest_spend secondhand_seen secondhand_spend secondhand_todos subs_items subs_state reorder_mail purchases reorder_todos discover_topics discover_finds discover_seen task_pages task_links follow_up_advice follow_up_basis follow_up_cards
        follow_up_changes follow_up_days_off follow_up_ends follow_up_holds follow_up_pace follow_up_pauses follow_up_rules follow_up_threads
        missed_audits missed_audit_items missed_audit_calibration review_misses project_success project_success_checks project_stall_runs project_stall_items opportunity_runs opportunity_items opportunity_facts opportunity_asked calendar_clashes meeting_preps meeting_prep_web gateway_starts
        runs run_attempts run_inputs run_turns runtime_items runtime_runs runtime_calls model_use run_imports prompt_parts result_files
        ref_suggestion_events ref_suggestion_accounts ref_analysis_events ref_card_use_events'''),
    'drafts': _names('''draft_edits draft_saves draft_seen proposal_revisions proposal_evidence deliveries action_jobs action_states outcomes outcome_links outcome_reply_scan done_elsewhere_judged done_elsewhere_turns action_effects scheduled_sends scheduled_send_log calendar_writes meeting_writes handoff_mails
        follow_up_sends merge_effects edits_offered linkedin_sequences linkedin_limits linkedin_welcome_people linkedin_welcome_steps'''),
    'decisions': _names('decisions decision_annotations inbox_areas inbox_state tool_approval_proposals'),
    'promises': _names('promises promise_log'),
    'memories': _names('''facts fact_about fact_said fact_overturns goals goal_evidence goal_runs experiments experiment_steps ai_questions ai_question_days bring_in_items bring_in_lines bring_in_state person_summaries person_summary_runs gbrain_meta gbrain_notes gbrain_pages
        note_kinds memory_use note_versions'''),
    'preferences': _names('''learned_fixes learning_changes learning_signals learning_claims learning_change_signals learning_outdated learning_state rule_changes voices voice_merges voice_prefs
        pacing_prefs pacing_starts security_prefs enrich_prefs notify_prefs error_feed_prefs handoff_mail_prefs archive_prefs
        whatsapp_photo_prefs team_learning_prefs digest_interests subs_kept touch_people secondhand_searches'''),
    'graph': _names('''graph_nodes graph_identifiers graph_edits graph_events graph_doubles graph_history graph_history_events graph_imports graph_links graph_merges graph_names graph_offers
        graph_org_asks graph_parted graph_probable graph_relations graph_resources graph_role_asks graph_same graph_state graph_unnamed manual_nodes
        hidden_domains identity_names leaddelta_people forgotten_people forgotten_salt title_groups signature_reads departure_reads owner_numbers person_edits person_facts detail_sources person_orgs
        person_photo_tries person_photos person_profiles person_roles role_corrections org_aliases org_apart org_edits
        org_profiles org_logo_retries org_logo_tries projects project_moves project_org_backfill project_org_checks project_org_fills
        project_splits project_spread_kept project_people event_projects doc_mentions doc_mention_mark doc_about doc_about_state doc_about_names doc_meaning doc_meaning_state doc_meaning_projects doc_off boards board_backfill_asks board_backfills board_backfills_queued board_fit_undo
        board_fits board_offers board_suggestions side_changes side_rule self_record_backups crm_fields crm_tags crm_values
        record_changes changes record_owners contact_photo_links contact_photo_runs reconnect_asks ms_photo_asks ms_photo_accounts telegram_photo_asks whatsapp_photo_asks mail_hidden
        mail_shown note_pages note_page_lines note_page_links trip_bookings trip_state trip_pending school_mail admin_queue admin_state admin_papers admin_refs admin_buys admin_contracts admin_uses admin_said admin_lines section_topics section_state topic_routes topic_state topic_aliases note_writeups folder_overviews
        memory_seed_pages memory_seed_state
        entities entity_identifiers entity_assertions entity_returns ref_board_backfill_ask_events ref_graph_unnamed_events'''),
    'skills': _names('skills skill_hints skill_task_decided skill_clusters learned_drafts help_topics'),
    'agents': _names('''agent_jobs agent_result_receipts agent_key_pins agent_relayed chat_models chat_fast_sessions'''),
    'attachments': _names('chat_files whatsapp_photos whatsapp_pairs whatsapp_voice_notes whatsapp_media_left_out'),
    'sharing': _names('''fleet_briefs fleet_claims fleet_handled fleet_in fleet_log fleet_meta fleet_notices fleet_out
        fleet_rules fleet_scopes fleet_requests fleet_splits fleet_reviews fleet_questions fleet_learnings fleet_learn_read
        fleet_learn_removed fleet_learn_seen fleet_learn_used fleet_learn_vectors network_aliases network_outbox network_pins
        network_replies network_sealed network_taken network_twins network_request_nodes network_looked network_people
        share_lines share_meta share_out share_people share_private share_rules share_threads team_asks team_blobs
        team_files team_mail team_pending team_records team_sources team_wants team_learnings team_learning_votes
        contact_shares contact_marks family_invite_log family_invite_offers bot_jobs bot_conversations bot_outbox telegram_said ai_asks ai_clients ai_codes ai_connections ai_tokens
        ai_folded ai_writes ai_activity ai_draft_reads ai_event_subs ai_event_seen ai_event_outbox ai_event_verified ai_ledger'''),
    # r0_*: the R0 eval's own run.sqlite (evals/regeneration/run.py), outside the data folder and never in a Machine's
    # database; it purges itself after 14 days. r2_*: the same for the R2 check (evals/regeneration/rebuild.py)
    'activity': _names('''r2b_units r2b_pages r2b_regen r2b_grade r2b_calls r2b_safety r2b_counts r2b_digest r2_meta r2_people r2_digest r2_rows r2_passes r2_pages r2_calls r2_audit r2_judge r0_meta r0_units r0_calls r0_findings r0_clusters r0_review r0_heldout r0_left_out activity_accounts activity_blocks activity_seen search_order_counts load_speed speed_days faults fault_versions error_feed retention_runs
        store_fixes schema_migrations plain_key_pass seal_backfills data_stamps profile_runs notify_queue notify_digests notify_app_lines notify_app_devices notify_desks push_subscriptions phone_devices browser_devices browser_forgotten browser_seen browser_hidden browser_retired browser_generation browser_rules browser_dkey browser_reach browser_removals browser_ahead'''),
    'index': _names('event_days graph_who graph_message graph_on graph_days graph_names_on graph_accounts graph_talks graph_flags graph_says graph_pairs graph_own graph_root graph_due graph_person graph_find graph_who_due graph_about graph_touched graph_kept graph_left graph_lists recall_files recall_passages recall_vectors recall_search event_search event_vectors event_passages kinds_held event_counts_saved mail_met mail_met_left doc_passages doc_passage_state passage_search attachment_files attachment_scan result_passages result_passage_state result_passage_search event_vector_skips event_vector_changes fact_vectors forgotten_vectors todo_vectors fact_search'),
    'settings': _names('grant_history action_grants grant_lists_key'),  # what was allowed and when (machine/grant_history.py): no credential in it; the key of its lists' fingerprints
}
TABLES = {table: part for part, names in _BY_PART.items() for table in names}

# The retention class of every table (docs/intelligence.md, "Retention classes"). `keep`, the default: what was seen,
# said, decided and done, and what was learned from it. `regenerable`: built again from kept rows (the index part, a
# cache of a page's or a model's answer). `operational`: queues, leases, sign-in codes, health and counters the code
# needs for a while. `ephemeral`: phone notification lines, with a bound. Only the last two go by a clock, and a
# regenerable cache; a kept table only after a period its owner set (OWNER_LIMIT, kept by default).
# tests/test_export_complete.py checks each time prune in the code against these lists.
REGENERABLE = _names('time_drain_times time_drain_mark work_kinds work_kind_items meeting_prep_web opportunity_facts fleet_briefs graph_probable title_groups signature_reads departure_reads') + list(list_refs.MIRRORS)
OPERATIONAL = _names('''activity_seen findings finding_events finding_state finding_parts search_order_counts tool_servers ai_activity ai_asks ai_clients ai_codes ai_draft_reads ai_event_outbox ai_event_seen ai_event_verified ai_tokens
    ai_writes android_receipts board_fit_undo bot_conversations bot_jobs bot_outbox telegram_said digest_spend email_bounce_backfill error_feed
    fault_versions faults fleet_notices gateway_starts
    help_topics learned_drafts load_speed speed_days meet_seen network_aliases network_replies network_request_nodes network_sealed
    network_taken network_twins notify_queue opportunity_asked pacing_starts photo_asks group_asks quotes_left retention_runs runtime_calls runtime_items runtime_runs secondhand_spend
    sync_activity whatsapp_media_left_out''')
EPHEMERAL = _names('notify_app_lines')
OWNER_LIMIT = _names('memory_use first_pass')  # kept, unless the owner set days (retention.py, _prune_days)
RETENTION = {table: ('regenerable' if part == 'index' else 'keep') for table, part in TABLES.items()}
RETENTION.update({t: 'regenerable' for t in REGENERABLE} | {t: 'operational' for t in OPERATIONAL} | {t: 'ephemeral' for t in EPHEMERAL})

# Deletion reach (docs/intelligence.md, "Deletion reach"): for every table, what ties its rows to what a deletion
# removes, so each deletion path reaches each table by one rule. tests/test_deletion_reach.py fills every link below
# with made-up rows and runs each path; a table missing here fails it.
# - LINKS: '<kind>:<column>' for each column that holds one of DELETION_KINDS. After the column: '[]' a JSON list of
#   them: the value leaves the list, and the row goes when its list is empty; '/col=value' only rows where col has
#   that value; '-' the column is cleared and the row stays (it belongs to something else, like a role learned once or
#   a permanent id first seen there), with the words it quoted from that message (CLEARED_WITH), and keeps the
#   message's account in its own account_id when it has one, so leaving a Work Fleet still finds it; '=' the row stays as
#   it is, with the bare id and no words (its key column can't be empty); for a person '@' a plain address and '~' a
#   name in text, else an identifier or graph id; '*' the row is a copy of the message's own words, which a deletion
#   at the source clears too (D4).
# - NO_PERSONAL: why a table holds nothing about a person or a message.
# - LEDGER: content-free lines that keep the id of what went, with times and the kind of change (D4, D7): a deletion
#   leaves the line, never text.
# Account deletion (the control plane) deletes the server and its disk whole, and the keys of its backups: it reaches every table.
DELETION_KINDS = {
    'message': "a message's id (events.id)",
    'todo': "a to-do's id (suggestions.id)",
    'decision': "a decision on a to-do (decisions.id)",
    'job': "a Do it job's id (preparations.job_id)",
    'fact': "something learned (facts.id)",
    'person': "a person: an identifier or graph id, '@' an address, '~' a name",
    'account': "a connected account's id",
    'fleet': "a Fleet's id, for what it shared here (shared_graph.FLEET_DELETE)",
    'store': "a chat source's own copy of its chats, in its own database (Telegram, Signal)",
    'text': 'words with no key that can name someone or quote a message; reached by what they say',
}
# Each path: what it is, the code, and the kinds it clears
DELETION_PATHS = {
    'message': ('An exclusion takes a message or thread out', 'machine/store/core.py exclude_sources', ('message',)),
    'person': ('Delete permanently on a person', 'machine/app/graph_actions.py delete_person_everywhere', ('message', 'person', 'fact')),
    'work': ('Leaving a Work Fleet', 'work_removal.remove, shared_graph._graph_forget',
             ('message', 'todo', 'decision', 'job', 'account', 'fleet')),
    'source': ('Deleted or revoked at the source', 'machine/store/events.py commit_page (the tombstone)', ('message',)),
    'connection': ('Disconnect: it stops reading, what it brought in stays', 'onboarding.disconnect', ('store',)),
    'data': ('Delete data for one connection', 'machine/connection_data.py run', ('message', 'todo', 'decision', 'job', 'account', 'store')),
    'account': ('Account deletion: the server and its disk go whole, and the keys of its backups', 'the control plane', tuple(DELETION_KINDS)),
}
LINKS = {line.split()[0]: tuple(line.split()[1:]) for line in '''
    action_effects todo:suggestion_id job:job_id message:anchor_id/anchor_kind=event-
    action_grants todo:suggestion_id job:job_id account:account_id
    action_jobs todo:suggestion_id
    action_states todo:suggestion_id
    activity_accounts account:account_id
    agent_jobs todo:suggestion_id
    ahead_holds todo:suggestion_id
    ai_activity todo:todo_id
    ai_draft_reads todo:todo_id
    ai_event_outbox todo:todo_id
    ai_question_days account:account_id
    ai_questions account:account_id
    ai_writes person:node_id
    analyses message:items[]
    android_receipts account:account_id
    board_backfill_asks message:event_ids[]
    calendar_clashes message:event_id message:other_id todo:suggestion_id
    calendar_writes account:account_id
    card_moves todo:suggestion_id decision:decision_id
    card_uses todo:suggestion_id decision:decision_id message:event_ids[]
    changes person:node_id person:other_id message:event_id message:old_event_id- account:account_id account:old_account_id
    chat_files todo:suggestion_id decision:decision_id
    chat_models todo:suggestion_id
    chat_stops todo:suggestion_id job:job_id
    chat_groups account:account_id
    chats store:id
    checkpoints account:account_id
    contact_marks person:identifier
    contact_photo_links person:identifier
    contact_shares person:node_id
    coverage_span_counts account:account_id
    coverage_spans account:account_id
    crm_tags person:node_id
    crm_values person:node_id
    decision_annotations decision:decision_id
    decision_asks todo:suggestion_id decision:decision_id
    decisions todo:suggestion_id
    deliveries todo:suggestion_id
    digest_items todo:suggestion_id message:event_id account:account_id
    discover_finds todo:suggestion_id
    draft_edits todo:suggestion_id
    draft_saves todo:suggestion_id
    draft_seen todo:suggestion_id
    email_bounce_cc message:event_id person:address@
    email_bounce_events message:event_id person:address@ account:account_id
    email_bounces message:event_id person:address@ account:account_id
    email_bounce_backfill account:account_id
    entity_identifiers person:identifier message:event_id- account:account_id
    doc_passage_state message:event_id
    doc_passages message:event_id*
    attachment_files message:event_id account:account_id
    event_passages message:event_id*
    doc_mentions message:event_id person:who@
    time_drain_times message:event_id todo:suggestion_id account:account_id
    findings todo:suggestion_id
    finding_events message:event_id
    finding_parts message:event_id
    finding_state account:account_id
    doc_about person:node_id message:event_id
    doc_about_state message:event_id
    doc_meaning message:event_id message:beside
    doc_meaning_state message:event_id
    doc_off message:event_id
    mail_met message:event_id person:who@
    event_days message:event_id
    event_projects message:event_id
    event_search message:rowid
    event_vector_skips message:event_id
    event_vectors message:event_id*
    event_versions message:event_id
    events message:id account:account_id
    facebook_birthdays todo:suggestion_id
    fact_about person:node_id fact:fact_id
    fact_overturns message:event_id fact:fact_id
    fact_said fact:fact_id todo:suggestion_id decision:decision_id
    fact_search fact:rowid
    fact_vectors fact:fact_id
    forgotten_vectors fact:fact_id
    todo_vectors todo:suggestion_id
    facts fact:id todo:suggestion_id decision:decision_id
    experiments todo:suggestion_id
    family_invite_offers person:node_id
    feedback_prompts todo:suggestion_id
    first_look_ahead todo:suggestion_id
    first_pass message:event_id
    fleet_claims todo:suggestion_id
    fleet_handled todo:suggestion_id
    fleet_learn_read fleet:fleet
    fleet_learn_removed fleet:fleet
    fleet_learn_seen fleet:fleet
    fleet_learn_used todo:suggestion_id
    fleet_learnings fleet:fleet
    fleet_splits message:event_id
    follow_up_advice todo:suggestion_id
    follow_up_basis todo:suggestion_id
    follow_up_cards todo:suggestion_id message:after_event=
    follow_up_changes todo:suggestion_id decision:decision_id
    follow_up_ends message:after_event
    follow_up_holds todo:suggestion_id job:job_id
    follow_up_pace person:sender@
    follow_up_sends job:job_id person:sender@
    follow_up_threads message:event_id
    gbrain_notes person:node_id
    gbrain_pages person:node_id
    goal_evidence message:event_id fact:fact_id
    grant_history account:account_id
    group_asks store:chat_id
    graph_events person:node_id message:event_id
    graph_history_events person:node_id message:event_id
    graph_probable message:event_id
    graph_identifiers person:identifier person:node_id
    graph_links person:a person:b
    graph_doubles person:a person:b
    graph_parted person:identifier person:was
    graph_merges person:a person:b
    graph_names person:node_id
    graph_nodes person:id
    graph_org_asks person:identifier
    graph_relations person:a person:b message:event_id- account:account_id
    graph_resources person:identifier message:event_id- account:account_id
    graph_role_asks person:identifier
    graph_same person:a person:b
    graph_unnamed message:event_ids[]
    handoff_mails todo:card_id
    hidden_domains message:event_id- account:account_id
    history_backfill account:account_id
    read_gaps account:account_id
    identity_names person:identifier
    leaddelta_people account:account_id person:node
    learned_drafts todo:suggestion_id
    learning_change_signals message:ref/kind=miss
    learning_claims message:ref/kind=miss
    learning_signals message:ref/kind=miss
    inbox_cleanup_senders account:account_id person:address@
    mail_cleanup_items todo:suggestion_id account:account_id person:address@
    mail_cleanup_senders person:address@
    mail_cleanup_spam account:account_id person:address@
    mail_spam_moved message:event_id account:account_id person:address@
    mail_hidden person:identifier
    mail_shown person:identifier
    manual_nodes person:identifier
    meet_links todo:card_id
    meet_sessions todo:card_id person:email@
    meeting_moves message:event_id
    meeting_preps message:event_id todo:suggestion_id
    meeting_writes message:event_id=
    memory_use todo:suggestion_id message:row_id/kind=signal fact:row_id/kind=fact
    messages store:chat_id
    missed_audit_items message:event_id
    ms_photo_asks person:identifier
    network_looked person:email@
    network_people person:node_id person:email@
    note_kinds todo:suggestion_id decision:decision_id
    note_page_lines message:event_id- fact:fact_id-
    opportunity_items todo:suggestion_id
    outbox store:chat_id
    outcome_links message:id/kind=event
    outcomes todo:suggestion_id
    own_address_fetched account:account_id
    person_edits person:identifier
    person_facts person:identifier message:event_id* account:account_id
    signature_reads person:identifier message:event_id*
    departure_reads person:identifier message:event_id*
    detail_sources person:identifier person:ref message:event_id* account:account_id
    person_orgs person:identifier message:event_id- account:account_id
    person_photo_tries person:identifier
    person_photos person:identifier
    person_profiles person:identifier
    person_roles person:identifier message:event_id- account:account_id
    person_summaries person:node_id
    photo_asks store:user_id
    preparation_calls job:job_id
    preparation_runs todo:suggestion_id job:job_id
    preparations todo:suggestion_id decision:decision_id job:job_id
    project_moves message:event_id-
    project_people person:node_id
    project_stall_items todo:suggestion_id
    project_success message:evidence_event_id- todo:todo_id-
    projects message:stage_event_id- message:next_step_event_id-
    promises message:event_id account:account_id todo:suggestion_id- person:who~
    proposal_evidence todo:suggestion_id message:event_id
    proposal_revisions todo:suggestion_id
    purchases message:event_id account:account_id
    reconnect_asks account:account
    record_changes person:node_id
    record_owners person:node_id
    recurring_cards todo:suggestion_id
    reorder_mail message:event_id
    reorder_todos todo:suggestion_id
    result_files todo:suggestion_id job:job_id
    review_misses message:event_id todo:suggestion_id
    review_save_failures message:event_id
    review_given message:event_id
    review_cut message:event_id
    review_missed message:event_id
    role_corrections person:identifier
    routine_asks todo:suggestion_id job:job_id
    routine_changes todo:suggestion_id decision:decision_id
    run_inputs message:event_id todo:suggestion_id
    run_turns todo:suggestion_id decision:decision_id
    runs todo:suggestion_id decision:decision_id
    runtime_items job:session job:run_id
    runtime_runs job:id job:session
    scheduled_send_log todo:suggestion_id
    scheduled_sends todo:suggestion_id
    secondhand_todos todo:suggestion_id
    self_record_backups person:identifier
    share_lines message:event_id
    share_out fleet:fleet
    bot_conversations fleet:fleet todo:suggestion_id
    bot_jobs fleet:fleet todo:suggestion_id
    bot_outbox fleet:fleet todo:suggestion_id
    telegram_said todo:suggestion_id
    share_private person:node_id person:identifiers[]
    share_threads message:event_id
    side_changes person:node_id
    signal_chats store:id
    signal_messages store:chat_id
    signal_outbox store:chat_id
    signal_receipts store:sender_id
    signal_state store:key
    skill_hints todo:suggestion_id
    slipped message:event_id
    source_deletions message:event_id account:account_id
    private_gone message:event_id
    state store:key
    subs_items todo:suggestion_id
    suggestion_keys todo:suggestion_id
    suggestions todo:id message:event_ids[] account:account_ids[]
    sync_activity account:account_id
    sync_daily account:account_id
    talk_lines todo:suggestion_id
    main_chat todo:suggestion_id
    task_links todo:suggestion_id account:account_id
    task_pages todo:card_id
    todo_private_notes todo:suggestion_id
    team_asks fleet:fleet
    team_blobs fleet:fleet
    team_files fleet:fleet
    team_mail fleet:fleet
    team_records fleet:fleet
    team_sources fleet:fleet
    team_wants fleet:fleet
    telegram_photo_asks person:identifier
    inbox_areas message:event_id account:account_id
    inbox_state message:event_id message:latest_id message:ended_event account:account_id
    thread_snoozes job:job_id account:account_id
    mail_archives todo:suggestion_id message:event_id account:account_id
    todo_moves todo:suggestion_id
    topic_routes message:event_id
    touch_people person:node_id
    admin_papers message:event_id account:account_id
    admin_queue message:event_id
    admin_said message:event_id
    admin_uses message:event_id
    trip_bookings message:event_id account:account_id
    trip_pending message:event_id account:account_id
    school_mail message:event_id account:account_id
    whatsapp_photo_asks person:identifier
    whatsapp_media_left_out account:account_id
    whatsapp_pairs account:account_id
    whatsapp_photo_prefs account:account_id
    whatsapp_photos account:account_id
    whatsapp_voice_notes message:event_id* account:account_id
'''.strip().splitlines()}
# Words that can name someone or quote a message, kept with no key that a deletion follows: Delete permanently
# reaches them by what they say where its code reads them (graph.delete_person, experience.forget_mentions,
# change_log, proposals); the rest are listed in docs/intelligence.md, "Deletion reach".
TEXT = _names('''agent_relayed ai_folded android_inbox browser_inbox board_fits board_suggestions boards bring_in_items changes
    family_invite_log fleet_briefs fleet_in fleet_log fleet_out fleet_questions fleet_requests fleet_reviews
    folder_overviews follow_up_pauses follow_up_rules goals graph_imports learned_fixes learning_changes linkedin_welcome_people
    linkedin_welcome_steps meet_log
    meeting_prep_web memory_seed_pages merge_effects network_outbox note_versions network_replies note_page_lines note_pages
    note_writeups notify_app_lines notify_queue openclaw_jobs opportunity_facts profile_runs project_splits promise_log recap_items
    recaps recurring_offers recurring_series result_files result_passages routine_runs routines rule_changes run_turns runtime_items section_topics share_people
    share_rules skill_clusters skills slack_members team_learning_votes team_learnings team_pending
    todo_private_notes tool_approval_proposals topic_routes voice_merges voices work_kinds''')
NO_PERSONAL = {line.split(':')[0].strip(): line.split(':', 1)[1].strip() for line in '''
    activity_blocks: a Do it job's id, a time and a fixed reason word
    activity_seen: which activity lines were seen: a day, a kind and a row id
    agent_key_pins: key fingerprints of paired agent computers
    agent_result_receipts: a hashed ticket and two counters
    time_drain_mark: up to which message, to-do change and skill use the daily count of what comes back again and again got, and on which day
    work_kind_items: which counted time is of which kind of work, ids only; each goes with its time, and that with its message or to-do
    doc_meaning_projects: how many messages and people each project had, and its last day, when documents were last compared with it
    ai_clients: an AI app's registration: its name, addresses and a hashed secret
    ai_asks: what a connected AI asked its owner for, by a hashed link, gone after a week
    ai_codes: hashed sign-in codes
    quotes_left: ids and hashed fingerprints of messages that went, until what quotes them is cleared and no run that read them still goes on
    linkedin_sequences: the owner's LinkedIn sequences: their names, texts with placeholders, steps, limits and state
    linkedin_limits: the account-wide LinkedIn limits, numbers only
    follow_up_days_off: the public holidays on the holidays calendars the owner follows, dates only
    ai_connections: a connected AI: the name the owner gave it, its level and a hashed key
    ai_event_seen: ids of to-do events an AI subscription has seen
    ai_event_subs: an AI's subscription: its address and hashed secrets
    ai_event_verified: an AI subscription's address and when it was checked
    ai_ledger: the content-free line kept per connected-AI call (D7)
    ai_tokens: hashed tokens
    android_feed_health: when the phone feed was last read
    board_backfills: a board's backfill state and counts
    board_backfills_queued: a time
    board_fit_undo: undo steps: board and project ids
    board_offers: when a board was offered and the answer
    bring_in_lines: which line of an imported file was read
    bring_in_state: bookkeeping of the import
    browser_devices: the owner's browsers with the extension: a name, hashed token and code, consent version, times and counts
    browser_forgotten: hashes of addresses and sites removed from Browser history, their cutoff and pending purge cursor
    browser_hidden: which stored visits and searches (event ids and versions) Delete shared history took, per Browser history account
    browser_retired: Browser history visits a change of key rules retired, by deletion key (a hash) and time, kept while a backfill may send them
    browser_generation: a count of Delete shared history and key rules refills, so a Browser history read begun before one starts again
    browser_rules: the key rules Browser history's visits are kept by, and since when (what came before was dropped then)
    browser_ahead: Browser history visits stamped ahead of the Machine's clock, by event id, time, browser and deletion key
    browser_dkey: each Browser history visit's deletion key (a hash of its original address) and its id
    browser_reach: the latest time a Browser history visit came in for each deletion key
    browser_removals: the operation ids of the Browser history removals and clears a browser sent, and whether a clear was partial
    browser_seen: hashes of searches' addresses with their times, until Delete shared history
    chat_fast_sessions: a job id and a time
    contact_photo_runs: when a photo source last ran
    crm_fields: the custom fields the owner made
    data_stamps: counters
    digest_interests: topics the owner reads about
    discover_seen: hashes of web pages Discoveries read
    discover_topics: topics Discoveries looked up, from what the owner works on; its queries name no one
    digest_spend: tokens spent per day
    done_elsewhere_judged: ids and versions of messages judged for a Mark done, and the turn
    done_elsewhere_turns: the turns a Mark done spent, and when
    edits_offered: ids and times
    email_bounce_cc_scan: a scan's last message id
    doc_mention_mark: the last message id read for document links
    kinds_held: which kinds of message an account ever held, no message in it
    event_counts_saved: how many messages each account has, and a fingerprint of the last one counted
    mail_met_left: the ranges of message ids not read yet for mail_met
    attachment_scan: the newest and oldest message ids looked at for email files
    email_bounce_scan: a scan's last message id
    enrich_prefs: settings
    entities: an id and a kind; who it is sits in entity_identifiers
    entity_assertions: joins and splits between ids, with the run that made them
    entity_returns: keyed hashes, never an identifier
    experiment_steps: which step of an approved code change went out and when, with its repository and pull request; it goes with its experiment
    error_feed: the code's own error messages and places
    error_feed_prefs: settings
    fault_versions: counts per fault
    faults: the code's own faults: frames and places
    fleet_learn_vectors: vectors of team learnings, gone with them
    fleet_meta: a Fleet's bookkeeping
    fleet_notices: notices about the Fleet's settings
    fleet_rules: what the owner shares with each Fleet member
    fleet_scopes: what the owner shares with each Fleet member
    forgotten_people: keyed hashes of the identifiers of people deleted permanently: what keeps them out
    forgotten_salt: the key of those hashes
    gateway_starts: a job id and a request id
    gbrain_meta: bookkeeping
    goal_runs: a run's counts and a hash of what it read
    grant_lists_key: the key of grant history's list fingerprints
    graph_edits: a counter
    graph_history: when the Graph was built
    graph_who: who the messages the Graph counts are with, sealed; their text goes with them at once (machine/graph/fill.py forget)
    graph_message: of a message the Graph counts, times, flags and keyed marks; follows its message by trigger (machine/graph/fill.py)
    graph_on: numbers for who is on a message, no name; follows its message by trigger
    graph_days: totals per number and day
    graph_names_on: how often a number goes with a name's number
    graph_accounts: counts per number and account
    graph_talks: keyed marks of conversations per number
    graph_flags: counts per number
    graph_says: numbers for what a message says about someone; follows its message by trigger
    graph_pairs: totals per two numbers and day
    graph_own: numbers for what says an address is the owner's
    graph_root: which numbers the last Graph build made one person
    graph_due: message ids to build the Graph's rows of
    graph_person: per person what a build of only some others asks of them, sealed (machine/graph/part.py); goes with the lists at once
    doc_about_names: per name in the Graph the numbers of its words and a digest, to know which kept documents a change can touch; made again from the Graph
    graph_find: keyed marks to find those rows by
    graph_who_due: numbers of people on a message that changed since the last Graph build
    graph_about: in which table something changed about whom since the last Graph build, as a group of ids; emptied by it
    graph_touched: message ids to read again
    graph_kept: keyed marks of whom the owner's word is on
    graph_left: the ranges of message ids not read yet for the Graph's lists
    graph_lists: how far those lists are
    graph_offers: when an offer was made
    graph_state: when the Graph was built and how long it took
    handoff_mail_prefs: settings
    archive_prefs: a setting, how often its question was answered, and the ids of the connections it works for
    help_topics: help topics asked about per day
    inbox_cleanup: Inbox Cleanup's switches, when each part last read, and the ids of its open to-do and last press
    learning_outdated: ids of learned rules and facts
    learning_state: bookkeeping
    load_speed: page timings
    speed_days: how fast its own work went
    meet_pins: key fingerprints of Machines met
    meet_prefs: settings
    meet_seen: ids of messages seen
    memory_seed_state: bookkeeping
    milestones: the owner's own milestones in the app
    missed_audit_calibration: ids and verdicts of an audit
    missed_audits: an audit's counts
    moved_in: when this Machine was moved in
    ms_photo_accounts: the owner's own Microsoft accounts and their scopes
    network_aliases: ids of Network asks
    network_pins: key fingerprints of Network members
    network_request_nodes: which Graph record a Network ask was about, gone with the ask
    network_sealed: ids of sealed Network asks
    network_taken: ids of Network asks
    network_twins: ids of Network asks
    note_page_links: links between note pages
    notify_app_devices: the owner's phones
    notify_desks: the owner's computers
    notify_digests: when digests went
    notify_prefs: settings
    obsidian_notes: hashes of the Obsidian notes the desktop app sent, of their paths and texts, and their times
    imessage_receipts: whether the owner's own iMessages were delivered or read
    openclaw_import_state: when OpenClaw's skills and jobs were last read (machine/routines/openclaw_records.py)
    offers: what the owner said to a suggestion: its key, a count and which AI
    offers_shown: which suggestion an AI was given when, by its key, a count and a hash of the conversation
    review_missed_counts: how many messages reviews missed while long answers were cut: whole numbers and two times
    search_order_counts: how often a cited message stood where in two orders of search: a day, a kind of place and a number
    try_log: which feature Try next suggested on which day, the row it showed (the code's own line with a count) and the answer
    try_state: whether Try next is off, and this Machine's holdout group
    opportunity_asked: keys of what was asked
    opportunity_runs: a run's counts
    org_aliases: organization names
    org_apart: organizations kept apart
    org_edits: the owner's details on an organization
    org_logo_retries: domains whose logo was asked for again
    org_logo_tries: domains whose logo was looked up
    org_profiles: what an organization's site says
    outcome_reply_scan: a scan's last message id
    own_address_choices: the owner's own addresses
    own_addresses: the owner's own addresses
    own_domains: the owner's own domains
    owner_numbers: the owner's own phone numbers
    passage_search: no rows of its own: the word index (FTS5, external content) of doc_passages, kept in step with its rows by triggers; an event's deletion removes them
    result_passage_search: no rows of its own: the word index (FTS5, external content) of result_passages, kept in step with its rows by triggers; a kept result's deletion removes them
    recall_files: the names of the owner's notes files (sealed) and when they changed; a file that is gone takes its row out
    recall_passages: the words the index matches on, as passage_search's, of run_turns, talk_lines, main_chat and the notes files, by their ids; a deleted or emptied line takes its rows out by triggers, a file at the next minute's step
    recall_search: no rows of its own: the word index (FTS5, external content) of recall_passages, kept in step with its rows by triggers
    event_vector_changes: ids of messages whose vector changed or went, so the search in memory drops it too; the oldest go by themselves
    recall_vectors: numbers only, one row per recall_passages row, removed with it by a trigger
    result_passage_state: the ids of kept result versions already split (machine/search/result_search.py), no text
    pacing_prefs: settings
    pacing_starts: when pacing ran
    person_summary_runs: a run's counts
    phone_devices: the owner's phones with the app: a name, a hashed token and times
    plain_key_pass: a pass's ids and counts
    project_org_backfill: a pass's counts
    project_org_checks: a project's organization check
    project_org_fills: which organization a project got
    project_spread_kept: groups of a project kept together
    project_stall_runs: a run's counts
    project_success_checks: when checks ran
    prompt_parts: the fixed parts of prompts: no message
    push_subscriptions: the owner's browsers
    r0_calls: the R0 eval's own database, outside a Machine's data folder; it purges itself after 14 days
    r0_clusters: the R0 eval's own database
    r0_findings: the R0 eval's own database
    r0_heldout: the R0 eval's own database
    r0_left_out: the R0 eval's own database
    r0_meta: the R0 eval's own database
    r0_review: the R0 eval's own database
    r0_units: the R0 eval's own database
    r2_audit: the R2 check's own database, outside a Machine's data folder; purge keeps only the report
    r2_calls: the R2 check's own database, outside a Machine's data folder; purge keeps only the report
    r2_digest: the R2 check's own database, outside a Machine's data folder; purge keeps only the report
    r2_judge: the R2 check's own database, outside a Machine's data folder; purge keeps only the report
    r2_meta: the R2 check's own database, outside a Machine's data folder; purge keeps only the report
    r2_pages: the R2 check's own database, outside a Machine's data folder; purge keeps only the report
    r2_passes: the R2 check's own database, outside a Machine's data folder; purge keeps only the report
    r2_people: the R2 check's own database, outside a Machine's data folder; purge keeps only the report
    r2_rows: the R2 check's own database, outside a Machine's data folder; purge keeps only the report
    r2b_calls: the R2b check's own database, outside a Machine's data folder; purge keeps only the report
    r2b_counts: the R2b check's own database, outside a Machine's data folder; purge keeps only the report
    r2b_digest: the R2b check's own database, outside a Machine's data folder; purge keeps only the report
    r2b_grade: the R2b check's own database, outside a Machine's data folder; purge keeps only the report
    r2b_pages: the R2b check's own database, outside a Machine's data folder; purge keeps only the report
    r2b_regen: the R2b check's own database, outside a Machine's data folder; purge keeps only the report
    r2b_safety: the R2b check's own database, outside a Machine's data folder; purge keeps only the report
    r2b_units: the R2b check's own database, outside a Machine's data folder; purge keeps only the report
    retention_runs: what the nightly pass did: counts
    review_runs: a review run's state and counts
    routine_offers: keys and counts
    run_attempts: which model ran a run and its counts
    runtime_calls: a run's id, its model and tool calls by name, and their counts and times
    model_use: how many tokens each kind of one-shot model call used in a day
    run_imports: what was imported: counts
    schema_migrations: the schema's own steps
    seal_backfills: hashes of the seal guards in place
    secondhand_searches: the owner's own searches
    secondhand_seen: ids of listings seen
    secondhand_spend: checks per day
    section_state: bookkeeping
    security_prefs: settings
    share_meta: the shared Graph's bookkeeping
    side_rule: the owner's rule for Work and Personal
    skill_task_decided: the owner's choices on skills
    event_vector_changes: ids of messages whose vector changed or went, so the search in memory drops it too; the oldest go by themselves
    store_fixes: one-time fixes that ran
    subs_kept: subscriptions the owner keeps
    subs_state: bookkeeping
    team_learning_prefs: settings
    title_groups: a fingerprint of a job title and the kind of work it is, never its words or whose it is
    topic_aliases: topic names
    topic_state: bookkeeping
    admin_state: cursors, a count of calls, and hashes of what to work out again
    admin_refs: hashes of the numbers and suppliers a paper names; follows its message by trigger (machine/admin/papers.py)
    admin_buys: a purchase worked out from its messages, sealed; goes with any of them at once by trigger, through admin_uses, and is worked out again from the rest
    admin_contracts: a subscription or utility worked out from its messages, sealed; goes with any of them at once by trigger, through admin_uses
    admin_lines: which section of the Admin page a purchase stands in and until when, ids and days only; goes with its messages by trigger, through admin_uses
    trip_state: a cursor
    voice_prefs: settings
    tool_servers: names of the tool servers in OpenClaw's config, a run's session or a to-do's id, and a time
'''.strip().splitlines()}
LEDGER = _names('analyses events event_versions source_deletions private_gone')
# The ids of a '[]' list as rows (machine/store/list_refs.py), {side table: (table, column)}: a deletion reaches the
# list, and the list's triggers take its rows along, so a side table has no line in LINKS of its own
LIST_ROWS = {mirror: (table, column) for mirror, (table, _keys, column) in list_refs.MIRRORS.items()}
# '[]' lists without a side table, and why: a deletion reads the table whole for them (deletion_reach.py)
SMALL_LISTS = {
    ('share_private', 'identifiers'): 'a row per person, organization or project the owner keeps private, each with a few addresses: read whole wherever it is used',
}
# Tables whose linked rows a path's own code decides on, by a rule of its own (deletion_reach.py leaves them)
OWN = {
    'suggestions': "a to-do is the owner's work: Delete permanently takes the person's name and addresses out of it, "
                   "leaving a Work Fleet deletes the ones made only from the company's sources (work_removal._leaving)",
}
# A '-' link's other columns that quote the message it cites: cleared with it (the learned role or change stays)
CLEARED_WITH = {
    ('person_roles', 'event_id'): ('quote',),
    ('person_orgs', 'event_id'): ('quote',),
    ('changes', 'old_event_id'): ('old', 'old_row'),  # the owner's change stays; the value it replaced rested on the message
}
Link = collections.namedtuple('Link', 'table kind column json where unlink form words keep cleared')


def links(kind=None):
    """LINKS read: [Link], of one kind or all. where: (column, value) or None; form: '', '@' or '~'; words: '*';
    unlink: '-'; keep: '='; cleared: CLEARED_WITH's columns."""
    out = []
    for table, specs in LINKS.items():
        for spec in specs:
            found = re.fullmatch(r'(\w+):(\w+)([@~]?)(\*?)(\[\])?(?:/(\w+)=(\w+))?([-=]?)', spec)
            if not found:
                raise ValueError(f'{table}: {spec}')
            name, column, form, words, many, key, value, end = found.groups()
            if kind in (None, name):
                out.append(Link(table, name, column, bool(many), (key, value) if key else None, end == '-', form, bool(words), end == '=',
                                CLEARED_WITH.get((table, column), ())))
    return out

# SQLite's own bookkeeping and an FTS index's inner tables: copied with their database, never counted on their own
INNER = re.compile(r'^sqlite_|_(?:data|idx|docsize|config|content)$')

# Copies of a database, by name: the one pattern the nightly rotation (retention.py), the export (machine/export/moving.py) and
# databases() below share. Any file: events.sqlite.bak-20261020, events.sqlite.before-merge,
# events.pre-fix-20261020T101010Z.sqlite3. A database file also with a dash or an underscore, dated or not:
# events-before-port-20261116.sqlite, events-pre-fix.db, events_before_x.sqlite. Not `prepared` or `preview`.
COPY_NAME = re.compile(r'\.(?:bak|backup)(?:[-._]|$)|\.before-|\.pre-[^.]*\d{8}'
                       r'|[-._](?:before|pre)(?=[-._]|\d)[^/]*\.(?:sqlite3?|db)$')
# Folders of copies next to the database: backups/, backups-manual/, repair-backups/, deployment-backup/, …
BACKUP_FOLDER = re.compile(r'backup', re.I)
DB_SUFFIXES = ('.sqlite', '.sqlite3', '.db')


def is_copy(relative, folders=True):
    """Whether a file (its path relative to the data folder) is an older copy of a database rather than a live one:
    named as one (COPY_NAME), or, with `folders`, a database file in a folder of copies (BACKUP_FOLDER)."""
    relative = Path(relative)
    if COPY_NAME.search(relative.name):
        return True
    return folders and relative.suffix in DB_SUFFIXES and any(BACKUP_FOLDER.search(p) for p in relative.parts[:-1])

# The data folder by name (the whole folder moves; files are found by walking it). Keys are kept apart (moving.plan).
DATA_FILES = {
    'config.json': 'settings', 'events.sqlite': 'messages', 'telegram.sqlite': 'messages', 'telegram': 'messages', 'signal': 'messages', 'chat-files': 'attachments',
    'attachments': 'attachments', 'whatsapp-photos': 'attachments', 'open-attachments': 'attachments',
    'agent-jobs': 'agents', 'prompt-receipts': 'activity', 'voice': 'preferences', 'signatures.json': 'preferences',
    'notes.txt': 'memories', 'slack-rounds.json': 'messages', 'bug-queue.json': 'activity', 'bug-offers.json': 'activity',
    'integrations': 'settings', 'connectors': 'settings', 'git': 'settings', 'model-discovery.json': 'settings',
}

# In the data folder and never moved, backed up or restored: presses on their way into the database (machine/app/presses.py),
# there for seconds. One in a copy would act on to-dos as they were. And Slack's own emojis, which a day's sync reads again
# (machine/sources/slack_emoji.py).
DATA_STAYS = {'presses', 'slack-emoji'}

# Under the home folder, outside the data folder: (path relative to home, part, what it is). Files there move along
# and come back to the same place; OpenClaw's databases are merged with the new install's sign-ins (machine/export/moving.py).
HOME_AREAS = [
    ('.openclaw/agents/*/agent/openclaw-agent.sqlite', 'conversations', "Your AI's conversations, memory index and goals"),
    ('.openclaw/agents/*/sessions', 'conversations', "Your AI's conversation transcripts"),
    ('.openclaw/agents/*/agent/workshop-skills', 'skills', 'skills made in the workshop'),
    ('.openclaw/state/openclaw.sqlite', 'conversations', "Your AI's scheduled jobs, plugin memory and state"),
    ('.openclaw/media/inbound', 'attachments', 'photos and files sent to your AI'),
    ('.openclaw/media/outbound', 'attachments', 'photos and files your AI sent'),
    ('.openclaw/media/tool-image-generation', 'attachments', 'images your AI made'),
    ('.local/share/x-inbox/sends.jsonl', 'drafts', 'what was sent on X, so nothing goes twice'),
    ('.local/share/linkedin-inbox/sends.jsonl', 'drafts', 'what was sent on LinkedIn, so nothing goes twice'),
    ('.cache/the-machine/fixes', 'todos', 'self-fixes being prepared'),
]

# OpenClaw's own tables that hold sign-ins and keys: they stay out of an export without keys, and an import keeps the
# new install's own (machine/export/moving.py)
OPENCLAW_SECRET = re.compile(r'secret|auth_profile|apns|identity_key|revision_key|token|credential|device_pair|pairing_request')

# What can't move, and why. `after` is what the owner does after an import.
NOT_EXPORTED = [
    {'what': 'Sign-ins to Google and Microsoft through the hosted service', 'why': 'they belong to the hosting and only work there',
     'after': 'Sign in to Google or Microsoft again'},
    {'what': 'Your AI plan sign-in (ChatGPT, Claude) and API keys', 'why': 'the providers tie these to one computer or the export leaves them out',
     'after': 'Sign in to ChatGPT or Claude again, or paste your API key'},
    {'what': "WhatsApp's device link", 'why': 'WhatsApp links one device at a time; a copy would not work',
     'after': 'Link WhatsApp again with the QR code. Your messages are kept'},
    {'what': 'Telegram, Slack and other source tokens', 'why': 'keys and tokens come along only when you include them',
     'after': 'Connect those sources again'},
    {'what': 'AI connections (ChatGPT and Claude connectors)', 'why': 'their access tokens are for the old address',
     'after': 'Connect them again in Settings'},
    {'what': 'Phone notifications', 'why': 'each phone signs up with one Machine', 'after': 'Open the app on your phone once'},
    {'what': 'Conversations you deleted', 'why': 'They are kept for a while, but they are deleted', 'after': ''},
    {'what': 'Installed programs, caches and browser sessions', 'why': 'any computer rebuilds them', 'after': ''},
    {'what': 'The Machine Network identity, without keys', 'why': 'it is a key',
     'after': 'Teammates and friends see a key-change notice once'},
]
NOT_EXPORTED_HOME = [
    ('.openclaw/agents/*/agent/codex-home', "Codex's own sign-in and caches for your AI"),
    ('.openclaw/media/browser', 'browser screenshots, a cache'),
    ('.openclaw/media/playback-transcode', 'audio converted for playback, a cache'),
    ('.openclaw/browser', 'browser profiles: sign-ins tied to this computer'),
    ('.local/share/wacli', "WhatsApp's device link and its own copy of your chats (your messages are in the export)"),
    ('.openclaw/credentials', 'keys; included only with keys'),
    ('.local/state/the-machine/credentials', "the sign-in service's sealed sign-ins, tied to this computer's key"),
    ('.local/share/the-machine/credential-broker.key', "the sign-in service's key: never in an export"),
    ('.claude/.credentials.json', "Claude Code's sign-in, tied to this computer (only its date is read, to notice a new sign-in)"),
    ('.claude/settings.json', "Claude Code's settings, with a hosted Machine's Claude sign-in"),
    ('.claude/the-machine-token.json', "when a hosted Machine's Claude sign-in ends, kept with it"),
    ('.config/obsidian-headless', "Obsidian Headless's sign-in, vault keys and sync state: Obsidian Sync is set up again"),
    ('.obsidian-headless', "Obsidian Headless's sign-in, vault keys and sync state (a Mac's): Obsidian Sync is set up again"),
]

DATA_HOME = '.local/share/personal-assistant'  # the data folder's usual place: exported whole, whatever is in it

# Other places under the home folder the code uses, and why an export does not need them as they are
HOME_OTHER = {
    '.openclaw/openclaw.json': "Your AI's settings with its keys: included only with keys",
    '.openclaw/workspace': 'exported as the workspace part',
    '.openclaw': "OpenClaw's folder: its parts are listed one by one",
    '.local/share': 'where the data folder sits',
    '.local/bin': 'installed programs',
    '.local/state/x-inbox/run.lock': 'a lock file',
    '.cache': 'caches',
    '.agents/skills': 'skills for every AI on that computer, not only this one: only read here (machine/engine/tools/skill_list.py)',
    '.codex': "Codex's own folder: the transcripts of agent jobs are exported, its sign-in is not",
    '.claude': "Claude Code's own folder: the transcripts of agent jobs are exported, its sign-in is not",
    'Library/Application Support/gogcli/keyring': 'Google sign-in keys: included only with keys',
    '.config/the-machine-release/signing-key': 'the release signing key of The Machine itself, not yours',
    'Library': "a Mac's own folder: only the desktop robot's smoke run looks in it, on a throwaway computer (desktop/smoke/mac.py)",
    'Library/Containers': "a Mac's App Sandbox folders: only the Mac App Store build's smoke run looks in them, on a throwaway computer (desktop/smoke/store.py)",
    'Library/Keychains': "a Mac's keychains: only the desktop app's smoke run makes a made-up one there, on a throwaway computer (desktop/smoke/hangs.py)",
    '.made-up-home': "the desktop robot's Linux smoke run marks its throwaway home folder with it (desktop/smoke/linux.sh); never on a Machine",
    'Downloads': 'where files are saved: only that smoke run looks in it',
    'Applications': 'where Chrome puts the apps it installs: only that smoke run looks in it',
    '.config/linkedin-inbox/query-ids.json': "LinkedIn's page ids, found again by itself",
    '.the-machine': "the coding chat uploader's folder on another computer (claude-plugin/uploader): never on a Machine",
}


def part_of(table):
    return TABLES.get(table) or ('index' if INNER.search(table) else 'other')


def databases(config_path):
    """The live SQLite files in an install's data folder, [(name relative to it, path)], the main database first.
    Older copies (is_copy) are left out; the main database never is, whatever its name."""
    config_path = Path(config_path).expanduser()
    data = config_path.parent
    try:
        main = Path(json.loads(config_path.read_text()).get('database') or data / 'events.sqlite').expanduser()
    except (OSError, ValueError):
        main = data / 'events.sqlite'
    found = []
    for base, dirs, names in os.walk(data):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ('node_modules', '__pycache__') and not BACKUP_FOLDER.search(d)]
        for name in names:
            path = Path(base) / name
            if path.suffix in ('.sqlite', '.db') and not path.is_symlink() and (path.resolve() == main.resolve() or not is_copy(path.relative_to(data))):
                found.append((str(path.relative_to(data)), path))
    return sorted(found, key=lambda item: (item[1] != main, item[0]))


def tables(db):
    """A database's own tables, without SQLite's bookkeeping and an FTS index's inner tables, [(name, virtual)]."""
    out = []
    for name, sql in db.execute("SELECT name,sql FROM sqlite_master WHERE type='table' ORDER BY name"):
        if name.startswith('sqlite_'):
            continue
        virtual = (sql or '').upper().startswith('CREATE VIRTUAL')
        if not virtual and INNER.search(name) and db.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name=? AND sql LIKE 'CREATE VIRTUAL%'", (re.sub(INNER, '', name),)).fetchone():
            continue
        out.append((name, virtual))
    return out


def _plain(value):
    if isinstance(value, (bytes, memoryview)):
        return {'b64': base64.b64encode(bytes(value)).decode()}
    return value


def quoted(name):
    """A table or column name as an SQL identifier. Names come from sqlite_master, and on an import from the archive,
    so a quote in one never ends the identifier early."""
    return '"' + str(name).replace('"', '""') + '"'


def _order(db, table):
    """A stable order for a table's rows: its rowid, or its primary key for a table without one."""
    info = db.execute('PRAGMA table_info(' + quoted(table) + ')').fetchall()
    keys = [r[1] for r in sorted((r for r in info if r[5]), key=lambda r: r[5])]
    without_rowid = 'WITHOUT ROWID' in (db.execute("SELECT sql FROM sqlite_master WHERE name=?", (table,)).fetchone()[0] or '').upper()
    return ','.join(quoted(k) for k in (keys if without_rowid and keys else [])) or 'rowid'


def connect(path, key=None):
    """A read-only connection whose rows open sealed message text with the install's key (machine/message_seal.py)."""
    from machine import message_seal
    db = sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=30, factory=message_seal.Connection)
    if key:
        message_seal.attach(db, message_seal.Sealer(key))
    else:
        db.row_factory = sqlite3.Row
    return db


def _all_of(db, table):
    """Every row of one of the database's own tables, in a stable order. Only a name sqlite_master has goes in, quoted
    as an identifier, and its order is the table's own columns (_order)."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
        raise sqlite3.OperationalError(table)  # as SQLite's own "no such table" would
    return db.execute(' '.join(('SELECT * FROM', quoted(table), 'ORDER BY', _order(db, table))))


def rows(db, table):
    """One table's rows as dicts, in a stable order, one at a time."""
    for row in _all_of(db, table):
        yield {k: row[k] for k in row.keys()}


def digest(db, table):
    """(rows, sha256 hex) of a table's rows in a stable order, every value as written (blobs in base64)."""
    h, count = hashlib.sha256(), 0
    for row in _all_of(db, table):
        h.update(json.dumps([_plain(v) for v in tuple(row)], ensure_ascii=False, default=str).encode() + b'\n')
        count += 1
    return count, h.hexdigest()


def file_digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


class Item(dict):
    """One thing walk() found: kind 'row' (part, db, table, row) or 'file' (part, path, name: where it sits in an export)."""
    __getattr__ = dict.get


def walk(config_path, workspace=None, openclaw_home=None, files=True, row_data=True):
    """Every row of every table and every file of an install, part by part, streamed. Message text comes opened with
    the install's key. Keys and tokens (moving.plan's secrets) are never in it. The rows of OpenClaw's databases are
    left to OpenClaw's own format; their files are listed."""
    from machine import message_seal
    from machine.export import moving
    config_path = Path(config_path).expanduser()
    for name, path in databases(config_path):
        key = message_seal.load_key(path)
        with closing(connect(path, key)) as db:
            for table, virtual in tables(db):
                if virtual:
                    continue
                part = part_of(table)
                if not row_data:
                    yield Item(kind='table', part=part, db=name, table=table)
                    continue
                for row in rows(db, table):
                    yield Item(kind='row', part=part, db=name, table=table, row=row)
    if not files:
        return
    for kind, path, entry in moving.plan(config_path, workspace, openclaw_home):
        if kind == 'secret' or kind == 'db':
            continue
        yield Item(kind='file', part=file_part(entry), path=path, name=entry)


def file_part(entry):
    """The part of a file by where it sits in an export (moving.plan's names)."""
    parts = Path(entry).parts
    if parts[0] == 'secrets':
        return 'settings'
    if parts[0] == 'workspace':
        return 'workspace'
    if parts[0] == 'config' or parts[0] == 'connectors':
        return 'settings'
    if parts[0] in ('home', 'openclaw'):
        rest = ('.openclaw/' if parts[0] == 'openclaw' else '') + '/'.join(parts[1:])
        for pattern, part, _ in HOME_AREAS:
            if re.match(re.escape(pattern).replace(r'\*', '[^/]+') + '(?:/|$)', rest):
                return part
        return 'other'
    if parts[0] == 'agents-home':
        return 'agents'
    if parts[0] == 'data' and len(parts) > 1:
        return DATA_FILES.get(parts[1]) or ('messages' if entry.endswith(('.sqlite', '.db')) else 'other')
    return 'other'
