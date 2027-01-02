"""Where every table of The Machine's database goes in Knowledge for another AI (machine/knowledge/core.py), or why it stays out.

tests/test_knowledge_export.py fails when a module creates a table that is in none of these, so new knowledge can't
be added without deciding whether the export carries it. The full export (machine/export/moving.py) carries every table as is."""

# Exported: the table -> where it shows up (records/<name>.jsonl and the Markdown notes built from them)
EXPORTED = {
    'boards': 'entities (a project\'s board)',
    'crm_fields': 'entities (custom fields)',
    'crm_tags': 'entities (tags)',
    'crm_values': 'entities (custom fields)',
    'events': 'sources (id, kind, date; the text only with message text on)',
    'fact_about': 'facts (about)',
    'facts': 'facts, rules',
    'finding_parts': 'findings (parts)',
    'findings': 'findings (shown, or waiting to be)',
    'fleet_briefs': 'team_briefs',
    'graph_links': 'relationships',
    'graph_nodes': 'entities',
    'graph_relations': 'relationships (the owner\'s words)',
    'person_summaries': 'summaries',
    'projects': 'entities (a project\'s stage, next step, value)',
    'promises': 'promises',
    'skills': 'skills',
    'suggestions': 'todos (open ones), closed_todos',
    'voices': 'writing_style',
    'work_kinds': 'work_kinds',
    # the experience (schema version 2, experience_records.py), on the to-dos and records the export has
    'action_effects': 'actions (receipt)',
    'action_jobs': 'actions',
    'action_states': 'actions (states)',
    'changes': 'changes',
    'decisions': 'decisions',
    'draft_edits': 'draft_edits',
    'outcome_links': 'outcomes (proof, sources)',
    'outcomes': 'outcomes',
    'proposal_evidence': 'proposals (evidence), through proposals.history',
    'proposal_revisions': 'proposals, through proposals.history',
    # how AI work was done, for the runs a row above names: no conversation (run_turns stays out)
    'event_versions': 'sources (earlier: version numbers and times of earlier readings, never what they said)',
    'prompt_parts': 'prompt_parts (prompt text by hash: the release\'s, or a rule file as on disk, owner edits included)',
    'run_attempts': 'runs (attempts: each model try)',
    'runs': 'runs',
    'source_deletions': 'sources (a marker for a message deleted at its source: its id and when, nothing else)',
}

# Read to decide what goes in or to connect it, not exported as such
READ = {
    'draft_seen': 'when a proposal\'s draft was shown (proposals: shown)',
    'event_projects': 'which messages belong to an Only-you project (left out unless private is on)',
    'finding_events': 'which messages a finding rests on (findings: sources)',
    'fleet_meta': 'which Work Fleets are Careful',
    'graph_events': 'which records a source message is about',
    'private_gone': 'which messages that went were private then (what rests on them stays out unless private is on)',
    'run_inputs': 'which fixed prompt parts a run started from (runs: prompts; kind instructions only)',
    'time_drain_times': 'when each piece of work that comes back was seen (work_kinds: sources, todos)',
    'work_kind_items': 'which of those times is of which kind of work (work_kinds)',
    'share_threads': 'threads kept private or judged sensitive (left out unless private is on)',
}

# Folded into graph_nodes by the Graph build (graph.build): exported through entities and relationships
FOLDED = {
    'contact_marks', 'graph_doubles', 'graph_merges', 'graph_names', 'graph_resources', 'graph_same', 'hidden_domains', 'identity_names',
    'leaddelta_people', 'mail_hidden', 'mail_shown', 'manual_nodes', 'org_aliases', 'org_apart', 'org_edits', 'org_profiles', 'owner_numbers', 'person_edits', 'person_facts',
    'person_orgs', 'person_profiles', 'person_roles', 'project_org_fills', 'project_people', 'project_moves', 'record_owners',
    'role_corrections', 'side_changes', 'side_rule', 'slack_members',
}

# Left out, by why
LEFT_OUT = {
    'private Inbox choices, kept in the full export with the conversations they apply to': {'inbox_areas', 'inbox_state'},
    'OpenClaw\'s own scheduled jobs (only the sandbox makes a stand-in; an install\'s are in OpenClaw)': {'cron_jobs'},
    'OpenClaw\'s own jobs as found there, a record kept by the full export; one becomes knowledge once it is a routine': {
        'openclaw_jobs', 'openclaw_import_state'},
    'credentials and sign-ins (never exported)': {
        'agent_key_pins', 'ai_asks', 'ai_clients', 'ai_codes', 'ai_connections', 'ai_folded', 'ai_tokens', 'network_pins', 'network_sealed',
        'push_subscriptions', 'notify_app_devices', 'notify_desks', 'phone_devices', 'browser_devices',
        'ai_event_subs', 'ai_event_seen', 'ai_event_outbox', 'ai_event_verified',  # an AI's webhook keys and what it was sent
    },
    'message contents and their search index (only references go in)': {
        'chat_files', 'chats', 'kinds_held', 'event_days', 'event_counts_saved', 'mail_met', 'mail_met_left', 'doc_passages', 'doc_passage_state', 'passage_search', 'attachment_files', 'attachment_scan', 'event_passages', 'event_search', 'event_vector_changes', 'event_vector_skips', 'event_vectors', 'todo_vectors', 'events_monotonic', 'messages', 'outbox',
        'talk_lines', 'main_chat', 'team_mail', 'android_inbox', 'browser_inbox', 'browser_forgotten', 'browser_seen', 'browser_hidden', 'browser_retired', 'browser_dkey', 'browser_reach', 'browser_removals', 'browser_ahead', 'obsidian_notes', 'imessage_receipts', 'signal_chats', 'signal_messages', 'signal_outbox',
        'whatsapp_voice_notes',  # what a voice note said: in its message's text too
    },
    'teammates\' and other Machines\' data, not this Machine\'s learning': {
        'fleet_claims', 'fleet_handled', 'fleet_in', 'fleet_learn_read', 'fleet_learn_removed', 'fleet_learn_seen', 'fleet_learn_used',
        'fleet_learn_vectors', 'fleet_learnings', 'fleet_log', 'fleet_notices', 'fleet_out', 'fleet_questions', 'fleet_requests', 'fleet_reviews', 'fleet_rules',
        'fleet_scopes', 'fleet_splits', 'network_aliases', 'network_looked', 'network_outbox', 'network_people', 'network_replies',
        'network_request_nodes', 'network_taken', 'network_twins', 'share_lines', 'share_meta', 'share_out', 'share_people', 'share_private',
        'share_rules', 'team_asks', 'team_blobs', 'team_files', 'team_pending', 'team_records', 'team_sources', 'team_wants',
        'contact_shares', 'family_invite_log', 'family_invite_offers',
    },
    'our own engine\'s working copy of a to-do\'s session, gone a month after its to-do closed (the run\'s own record is run_turns)': {'runtime_items', 'runtime_runs'},
    'messages that went, until what quotes them in tool calls is cleared: ids and hashes, kept by the full export': {'quotes_left'},
    'counts of what the AI work used: calls, tokens and times, no content': {'runtime_calls', 'model_use'},
    'messages to the bot and its replies, gone after a week (what they led to is in the to-dos)': {'bot_jobs', 'bot_conversations', 'bot_outbox', 'telegram_said'},
    'settings, kept by the full export': {
        'enrich_prefs', 'error_feed_prefs', 'follow_up_rules', 'handoff_mail_prefs', 'archive_prefs', 'meet_prefs', 'notify_prefs', 'pacing_prefs',
        'security_prefs', 'team_learning_prefs', 'voice_prefs', 'whatsapp_photo_prefs', 'own_address_choices', 'own_addresses',
        'own_domains', 'own_address_fetched', 'chat_models', 'digest_interests', 'subs_kept', 'touch_people', 'secondhand_searches',
        'linkedin_sequences', 'linkedin_limits',
    },
    'photos and logos (images, not knowledge)': {
        'contact_photo_links', 'contact_photo_runs', 'org_logo_retries', 'org_logo_tries', 'person_photo_tries', 'person_photos',
        'ms_photo_asks', 'photo_asks', 'group_asks', 'chat_groups', 'telegram_photo_asks', 'whatsapp_photo_asks', 'whatsapp_photos',
        'whatsapp_pairs',  # which messages are one HD photo: ids only
        'whatsapp_media_left_out',  # which messages' photos or voice notes the owner's rules left out: ids only
    },
    'derived from the Graph and rebuilt from it on import': {'graph_identifiers'},
    'every source\'s own value of a detail; the one that counts is in the entities': {'detail_sources'},
    'who is on each message, for the Graph\'s builds (machine/graph/lists.py): made again from the messages': {
        'graph_who', 'graph_message', 'graph_on', 'graph_days', 'graph_names_on', 'graph_accounts',
        'graph_talks', 'graph_flags', 'graph_says', 'graph_pairs', 'graph_own', 'graph_root',
        'graph_due', 'graph_person', 'graph_find', 'graph_who_due', 'graph_about', 'graph_noted', 'graph_touched', 'graph_kept', 'graph_left', 'graph_lists'},
    'what kind of work each job title is, for a page\'s counts (machine/graph/positions.py): read again from the titles': {'title_groups'},
    'whose email signature was read last, by its fingerprint (machine/people/signature_details.py): read again from the mail': {'signature_reads'},
    'which automatic replies say that someone left (machine/people/departures.py): read again from the mail': {'departure_reads'},
    'the ids of a JSON list as rows, an index rebuilt from the list (machine/store/list_refs.py)': {
        'ref_suggestion_events', 'ref_suggestion_accounts', 'ref_analysis_events', 'ref_card_use_events',
        'ref_board_backfill_ask_events', 'ref_graph_unnamed_events'},
    'permanent ids for people and organizations (entity_ids, off by default): kept by the full export, read by nothing yet': {
        'entities', 'entity_identifiers', 'entity_assertions', 'entity_returns'},
    'Notes in the Graph: kept by the full export, not in the knowledge export yet': {'note_pages', 'note_page_lines', 'note_page_links', 'trip_bookings', 'trip_state', 'trip_pending', 'school_mail', 'section_topics', 'section_state', 'topic_routes', 'topic_state', 'topic_aliases', 'note_writeups', 'folder_overviews',
                                                                                     'memory_seed_pages', 'memory_seed_state'},
    'what the owner bought and pays for (machine/admin): kept by the full export, not in the knowledge export yet': {
        'admin_queue', 'admin_state', 'admin_papers', 'admin_refs', 'admin_buys', 'admin_contracts', 'admin_uses', 'admin_said', 'admin_lines'},
    'a connected AI\'s own private notes on a to-do, for its next visit: kept by the full export': {'todo_private_notes'},
    'earlier versions of the owner\'s notes files (USER.md, MEMORY.md): kept by the full export': {'note_versions'},
    'goals (machine/routines/goals.py): kept by the full export, not in the knowledge export yet': {'goals', 'goal_evidence', 'goal_runs', 'experiments', 'experiment_steps'},
    'an AI visibility service\'s numbers per question, for experiments on goals: kept by the full export': {'ai_questions', 'ai_question_days'},
    'in the owner\'s own GBrain already': {'gbrain_meta', 'gbrain_notes', 'gbrain_pages'},
    'Do it result files kept as records (whole drafts and reports): kept by the full export': {'result_files'},
    'their parts and word index, found by later work (machine/search/result_search.py): made again from result_files': {
        'result_passages', 'result_passage_state', 'result_passage_search'},
    'what our own engine\'s memory_search finds (machine/search/recall_index.py): made again from the notes files, run_turns, talk_lines and main_chat': {
        'recall_files', 'recall_passages', 'recall_vectors', 'recall_search'},
    'the R0 eval\'s own run database, outside the data folder; it purges itself after 14 days': {
        'r0_meta', 'r0_units', 'r0_calls', 'r0_findings', 'r0_clusters', 'r0_review', 'r0_heldout', 'r0_left_out',
    },
    'the R2 check\'s own run database, outside the data folder; purge keeps only the report': {
        'r2_meta', 'r2_people', 'r2_digest', 'r2_rows', 'r2_passes', 'r2_pages', 'r2_calls', 'r2_audit', 'r2_judge',
        'r2b_units', 'r2b_pages', 'r2b_regen', 'r2b_grade', 'r2b_calls', 'r2b_safety', 'r2b_counts', 'r2b_digest',
    },
    'proposals the owner has not taken on': {
        'board_suggestions', 'skill_clusters', 'skill_hints', 'team_learning_votes', 'team_learnings', 'board_fits', 'tool_approval_proposals',
    },
    'how The Machine runs: queues, runs, logs, caches and checks': {
        'activity_accounts', 'browser_rules', 'browser_generation', 'activity_blocks', 'activity_seen', 'load_speed', 'speed_days', 'agent_jobs', 'agent_relayed', 'agent_result_receipts',
        'ai_activity', 'ai_draft_reads', 'ai_writes', 'analyses', 'android_feed_health', 'android_receipts', 'board_backfill_asks', 'board_backfills',
        'board_backfills_queued', 'board_fit_undo', 'board_offers', 'bring_in_items', 'bring_in_lines', 'bring_in_state', 'calendar_clashes', 'calendar_writes', 'card_moves', 'card_uses', 'todo_moves', 'decision_asks', 'data_stamps', 'chat_fast_sessions',
        'chat_stops', 'tool_servers', 'checkpoints', 'signal_state', 'signal_receipts', 'decision_annotations', 'deliveries', 'draft_saves', 'outcome_reply_scan', 'done_elsewhere_judged', 'done_elsewhere_turns',
        'doc_mentions', 'doc_mention_mark', 'time_drain_mark', 'finding_state', 'doc_about', 'doc_about_state', 'doc_about_names', 'doc_meaning', 'doc_meaning_state', 'doc_meaning_projects', 'doc_off', 'edits_offered', 'email_bounce_backfill', 'email_bounce_cc', 'email_bounce_cc_scan', 'email_bounce_events', 'email_bounce_scan', 'email_bounces', 'error_feed', 'fact_search', 'fact_vectors', 'forgotten_vectors', 'fault_versions',
        'faults', 'feedback_prompts', 'first_look_ahead', 'ahead_holds', 'gateway_starts', 'follow_up_advice', 'follow_up_basis', 'follow_up_cards', 'follow_up_days_off', 'follow_up_changes',
        'follow_up_ends', 'follow_up_holds', 'follow_up_pace', 'follow_up_pauses', 'follow_up_sends', 'follow_up_threads',
        'forgotten_people', 'forgotten_salt', 'graph_edits', 'graph_history', 'graph_history_events', 'graph_imports', 'graph_parted', 'graph_probable', 'graph_offers', 'graph_org_asks', 'graph_role_asks',
        'graph_state', 'graph_unnamed', 'handoff_mails', 'help_topics', 'history_backfill', 'read_gaps', 'learned_drafts', 'learned_fixes', 'learning_changes', 'learning_signals',
        'learning_state', 'learning_claims', 'learning_change_signals', 'learning_outdated', 'fact_overturns', 'fact_said', 'meet_links', 'meet_log', 'meet_pins', 'meet_seen', 'meet_sessions', 'meeting_moves', 'meeting_preps', 'meeting_prep_web', 'meeting_writes', 'memory_use', 'run_turns', 'run_imports',
        'merge_effects', 'milestones', 'missed_audit_calibration', 'missed_audit_items', 'missed_audits', 'moved_in', 'note_kinds', 'notify_app_lines',
        'notify_digests', 'notify_queue', 'pacing_starts', 'person_summary_runs', 'preparation_calls', 'preparation_runs', 'preparations',
        'profile_runs', 'project_org_backfill', 'project_org_checks', 'project_splits', 'project_spread_kept', 'project_stall_items', 'project_stall_runs', 'opportunity_items', 'opportunity_runs', 'opportunity_facts', 'opportunity_asked', 'project_success', 'project_success_checks', 'promise_log', 'promises_next', 'recap_items', 'recaps', 'record_changes', 'review_misses',
        'scheduled_send_log', 'scheduled_sends', 'recurring_cards', 'recurring_offers', 'offers', 'offers_shown', 'try_log', 'try_state', 'recurring_series', 'routine_asks', 'inbox_cleanup', 'inbox_cleanup_senders', 'mail_cleanup_items', 'mail_cleanup_senders', 'mail_cleanup_spam', 'mail_spam_moved', 'facebook_birthdays', 'digest_items', 'digest_spend', 'secondhand_seen', 'secondhand_spend', 'secondhand_todos', 'subs_items', 'subs_state', 'reorder_mail', 'purchases', 'reorder_todos', 'discover_topics', 'discover_finds', 'discover_seen', 'ms_photo_accounts', 'reconnect_asks', 'retention_runs', 'routine_changes', 'routine_offers', 'routine_runs', 'routines', 'review_runs', 'review_save_failures', 'review_given', 'review_cut', 'review_missed', 'review_missed_counts', 'first_pass','rule_changes', 'self_record_backups',
        'skill_task_decided', 'slipped', 'state', 'store_fixes', 'schema_migrations', 'search_order_counts', 'plain_key_pass', 'seal_backfills', 'suggestion_keys', 'sync_activity', 'sync_daily', 'coverage_spans', 'coverage_span_counts', 'task_links', 'task_pages',
        'thread_snoozes', 'mail_archives', 'voice_merges', 'linkedin_welcome_people', 'linkedin_welcome_steps',
    },
    'settings of this Machine and their history, not knowledge (the full export carries them)': {'grant_history', 'action_grants', 'grant_lists_key', 'ai_ledger'},
}


def classified():
    """{table: where} for every table this file knows."""
    out = {**EXPORTED, **READ, **{t: 'folded into graph_nodes' for t in FOLDED}}
    for why, tables in LEFT_OUT.items():
        out.update({t: 'left out: ' + why for t in tables})
    return out
