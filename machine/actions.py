"""Who may call which action: the *_ACTIONS sets. OWNER_ACTIONS is what only the owner may do (the CLI refuses them),
DASHBOARD_ACTIONS what the dashboard may post to /api/action, and each domain's set is added to them here. These sets
are the security boundary and stay together in this one file, one name per line, sorted (tests/test_owner_boundary.py
checks; scripts/merge_friendly.py lays them out). Moved out of assistant.py as is; assistant.py imports every name back."""
LAYER = 0  # the *_ACTIONS sets, the security boundary


# Owner decisions/feedback. Only the bridge's verified Telegram handlers and the
# authenticated dashboard may record them; never the local CLI the agent can run.
CONNECT_ACTIONS = (
    'codex_signin',
    'codex_signin_state',
    'connect_abilities',
    'connect_address_signin',
    'connect_answer',
    'connect_cancel',
    'connect_docs_read',
    'connect_emoji',
    'connect_poll',
    'connect_remove',
    'connect_running',
    'connect_scope',
    'connect_signin',
    'connect_signin_state',
    'connect_site_signin',
    'connect_sources',
    'connect_start',
)


OWNER_ACTIONS = {
    *CONNECT_ACTIONS,
    'admin_page',
    'ai_training_done',
    'archive_answer',
    'archive_setting',
    'archive_told',
    'bind_feedback_prompt',
    'board_default',
    'board_delete',
    'board_dismiss',
    'board_fit',
    'board_save',
    'board_stages',
    'browser_control_prefer',
    'browser_focus',
    'browser_history_forget',
    'browser_history_pair',
    'browser_history_remove',
    'browser_login_borrow',
    'browser_login_check',
    'browser_login_choose',
    'browser_login_fill',
    'browser_login_forget',
    'browser_login_import',
    'browser_login_open',
    'browser_login_pages',
    'browser_login_refused',
    'browser_login_rename',
    'browser_logins',
    'card_chat',
    'chatgpt_own',
    'confirm_action',
    'connection_data',
    'connection_delete_data',
    'connector_contact_sync',
    'connector_sync',
    'conversation_delete',
    'decide',
    'detect_signature',
    'digest_row_hide',
    'doc_off',
    'done_milestone_seen',
    'edit_fact',
    'fact_settle',
    'feedback_reply',
    'fleet_ask',
    'fleet_brief',
    'fleet_brief_hide',
    'fleet_brief_todo',
    'fleet_decide',
    'fleet_free',
    'fleet_learning_remove',
    'fleet_meetings',
    'fleet_notice_decide',
    'fleet_rule',
    'fleet_take',
    'follow_up_bring_back',
    'follow_up_change',
    'follow_up_end',
    'follow_up_pause',
    'follow_up_save',
    'follow_up_settings',
    'follow_up_stop',
    'forget_fact',
    'forget_learned',
    'graph_describe',
    'graph_fact_add',
    'graph_fact_unlink',
    'graph_new',
    'graph_org_delete',
    'graph_org_edit',
    'graph_org_wrong',
    'graph_person_delete',
    'graph_person_edit',
    'graph_person_org',
    'graph_picture',
    'graph_pictures_found',
    'graph_relation',
    'graph_rename',
    'graph_role',
    'graph_same',
    'graph_same_all',
    'graph_show_person',
    'graph_stage',
    'graph_summary',
    'graph_warmup',
    'history_depth',
    'imessage_connect',
    'imessage_rows',
    'inbox_change',
    'kept_lessons_decide',
    'knowledge_export',
    'learning_undo',
    'living_page',
    'load_speed',
    'meeting_notes_write',
    'model_reset',
    'model_usage_refresh',
    'obsidian_connect',
    'obsidian_known',
    'obsidian_notes',
    'obsidian_writes',
    'own_address',
    'own_ai',
    'own_domain',
    'page_watch',
    'person_account',
    'person_invite_draft',
    'phone_notifications_register',
    'phone_notifications_remove',
    'project_about',
    'project_archive',
    'project_delete',
    'project_outcome',
    'project_save',
    'project_split',
    'project_visibility',
    'promise_close',
    'promise_due',
    'promise_reopen',
    'promise_todo',
    'recap_decide',
    'recap_page',
    'recap_set',
    'recap_tap',
    'request_feedback',
    'review_now',
    'revise_draft',
    'security_level',
    'security_setting',
    'set_people_lookup',
    'set_signature',
    'set_voice',
    'set_work_hours',
    'setup_dismiss',
    'setup_restore',
    'telegram_own',
    'telegram_shared',
    'tip_done',
    'tool_sign_in',
    'trip_line_hide',
    'try_answer',
    'try_setting',
    'undo_merge',
    'unmerge_fact',
    'web_chat_said',
    'whats_new_seen',
    'whatsapp_photos',
    'whatsapp_same_photo',
}
# By email to someone outside the Fleet (machine/fleet/handoff_mail.py), and the page they can open (machine/fleet/task_pages.py)
HANDOFF_MAIL_ACTIONS = (
    'fleet_handoff_email_parts',
    'fleet_handoff_take_line',
)
TASK_PAGE_ACTIONS = (
    'task_page_dismiss',
    'task_page_share',
    'task_page_stop',  # Mark done on the card closes the page (card_closed)
)
# Warm intros and handoffs (machine/fleet/requests.py): the owner's own, from their dashboard only.
FLEET_REQUEST_ACTIONS = {
    *HANDOFF_MAIL_ACTIONS,
    *TASK_PAGE_ACTIONS,
    'fleet_handoff',
    'fleet_handoff_checkin',
    'fleet_handoff_draft',
    'fleet_handoff_email',
    'fleet_handoff_mine',
    'fleet_handoff_not_mine',
    'fleet_handoff_take_back',
    'fleet_intro',
    'fleet_review_apply',
    'fleet_review_ask',
    'fleet_review_options',
    'fleet_review_reply',
    'fleet_review_view',
    'fleet_review_withdraw',
    'task_import',
}
OWNER_ACTIONS |= FLEET_REQUEST_ACTIONS
# Friends (machine/fleet/friends.py): adding, accepting, removing and blocking friends, and asking a friend when they are free.
# Shared connectors (machine/fleet/shared_connectors.py): sharing, OKs, replacing and stopping, from the owner's dashboard only.
SHARE_ACTIONS = {
    'fleet_share',
    'fleet_share_ok',
    'fleet_share_replace',
    'fleet_share_state',
    'fleet_share_stop',
    'fleet_slack_add',
    'fleet_slack_state',
}
OWNER_ACTIONS |= SHARE_ACTIONS
# The Shared Graph (machine/shared_graph/core.py): a thread's Team or Only you, Keep private, asking an admin to stop sharing, and
# Ask <name>, the owner's own.
GRAPH_SHARE_ACTIONS = {
    'graph_ask',
    'graph_board_share',
    'graph_connection',
    'graph_optout',
    'graph_pause',
    'graph_policy',
    'graph_private',
    'graph_rekey_no',
    'graph_remove',
    'graph_rule',
    'graph_share',
    'graph_share_all',
    'graph_share_many',
    'graph_start',
    'graph_thread_share',
}
OWNER_ACTIONS |= GRAPH_SHARE_ACTIONS
FRIEND_ACTIONS = {
    'fleet_availability',
    'fleet_friend',
    'fleet_network',
}  # fleet_network: finding people on the Network (machine/fleet/discovery.py)
OWNER_ACTIONS |= FRIEND_ACTIONS
# Sharing a contact (machine/people/contact_share.py): what can go, the exact preview, Send, and Add or Dismiss on one shared here.
# The owner's own, from their dashboard only.
CONTACT_ACTIONS = {
    'fleet_contact_decide',
    'fleet_contact_options',
    'fleet_contact_preview',
    'fleet_contact_send',
}
OWNER_ACTIONS |= CONTACT_ACTIONS
# Family (machine/fleet/family.py): asking when everyone is free, proposing a to-do or a plan. The owner's own, from their dashboard.
FAMILY_ACTIONS = {
    'family_event',
    'family_free',
    'family_invite',
    'family_invite_setting',
    'family_plan_undo',
    'family_question',
    'family_question_ask_first',
    'family_still_needed',
    'family_todo',
}
OWNER_ACTIONS |= FAMILY_ACTIONS
# Cards the owner makes, renames, moves to another area, or merges when the review asks: theirs alone, from the dashboard.
CARD_ACTIONS = {
    'card_merge',
    'card_move',
    'card_new',
    'card_project',
    'card_rename',
    'card_repeat',
    'card_repeat_skip',
    'card_report_seen',
    'card_use_sources',
    'recurring_method_edit',
    'recurring_method_undo',
    'recurring_offer',
    'repeat_read',
    'shop_pick',
}
OWNER_ACTIONS |= CARD_ACTIONS
# A card chat's Stop button and the files added to a message (machine/chat_files.py): the owner's own, from the dashboard.
# The model and thinking level for chats (chat_model.py): the default (Settings, Model) and one to-do chat's own;
# the person's Fast choice for to-do chats.
CHAT_ACTIONS = {
    'ai_switch',  # Settings, Model: Included AI or their own, so what starts next waits for it
    'ai_test',  # Settings, Model: whether the sign-in they just made works (machine/app/ai_test.py)
    'chat_fast_set',
    'chat_file_remove',
    'chat_model_default',
    'chat_model_set',
    'chat_stop',
    'chat_upload',
    'model_trial',  # Settings, Model: the whole trial of a model none of us checked (machine/quiet_trial.py)
    'picture_read',  # what a picture added to New to-do looks like (machine/app/picture_reads.py)
}
OWNER_ACTIONS |= CHAT_ACTIONS
# Ask from search (machine/search/ask.py): a question typed into Search answered from the owner's own messages in the area
# they look at, as a one-shot turn without tools. It reads and answers; it never sends, drafts or makes a to-do.
SEARCH_ASK_ACTIONS = {
    'search_ask',
    'search_ask_examples',
}
OWNER_ACTIONS |= SEARCH_ASK_ACTIONS
# Voice input (machine/voice/voice_input.py): the owner's mic in the dashboard's message boxes, and its choices in Settings. The text
# lands in the box; it never sends anything. voice_forget: Settings' Delete for the owner's voice profile (machine/voice/voice_labels.py).
VOICE_ACTIONS = {
    'voice_agree',
    'voice_forget',
    'voice_prefs',
    'voice_prepare',
    'voice_status',
    'voice_transcribe',
}
OWNER_ACTIONS |= VOICE_ACTIONS
# What a to-do's Do it needs, read before the press (machine/app/prep_context.py): reads only, from the dashboard only
OWNER_ACTIONS |= {'todo_ready'}
OWNER_ACTIONS |= {'draft_touched'}  # a draft opened to edit or send stays as it is (machine/app/draft_first.py)
OWNER_ACTIONS |= {'draft_on_open'}  # the draft of a to-do they opened (machine/app/draft_on_open.py): never sent, once per state
# Talk live (machine/talk_live.py): a spoken conversation about a to-do, from the owner's dashboard only. It reads, asks the
# to-do's chat as a typed message would, and sends one draft on screen only after a confirm question and a clear yes.
TALK_ACTIONS = {
    'draft_seen',
    'talk_alive',
    'talk_ask_send',
    'talk_codex',
    'talk_end',
    'talk_focus',
    'talk_line',
    'talk_offer',
    'talk_say',
    'talk_send',
    'talk_start',
    'talk_status',
    'talk_tool',
    'talk_turn',
    'talk_undo',
}
OWNER_ACTIONS |= TALK_ACTIONS
# Chat (machine/app/main_chat.py): the one conversation with the owner, from their dashboard only
MAIN_CHAT_ACTIONS = {
    'main_chat_capture',
    'main_chat_clear',
    'main_chat_connect',
    'main_chat_part',
    'main_chat_react',
    'main_chat_remove',
    'main_chat_say',
    'main_chat_show',
    'main_chat_stop',
    'main_chat_undo',
    'main_chat_view',
    'show_there',
}
OWNER_ACTIONS |= MAIN_CHAT_ACTIONS
# Siri on the iPhone app (machine/app/siri.py): the owner's own sign-in from their phone, after it unlocks. Reads go
# through the connected AIs' tools; a send only after Siri's own confirmation, as Talk sends.
SIRI_ACTIONS = {
    'siri_add',
    'siri_ask',
    'siri_draft',
    'siri_person',
    'siri_promises',
    'siri_send',
    'siri_todos',
}
OWNER_ACTIONS |= SIRI_ACTIONS
# Wear OS companion app (machine/app/wear.py): through the owner's phone app, under the owner's sign-in.
WEAR_ACTIONS = {
    'wear_act',
    'wear_add',
    'wear_chat',
    'wear_draft_seen',
    'wear_meeting_chunk',
    'wear_meeting_finish',
    'wear_meetings',
    'wear_send',
    'wear_send_undo',
    'wear_todo',
    'wear_todos',
    'wear_undo_add',
}
OWNER_ACTIONS |= WEAR_ACTIONS
# The LinkedIn welcome's card (machine/app/linkedin_welcome.py): its texts, cap and source, Approve and turn on, Pause,
# Resume and Stop. A standing approval that sends by itself: the owner's own, from the dashboard only.
LINKEDIN_WELCOME_ACTIONS = {
    'linkedin_welcome_approve',
    'linkedin_welcome_save',
    'linkedin_welcome_state',
    'linkedin_welcome_view',
}
OWNER_ACTIONS |= LINKEDIN_WELCOME_ACTIONS
# LinkedIn's Catch up, turned back on after LinkedIn refused it (machine/app/linkedin_catch_up.py)
OWNER_ACTIONS |= {'linkedin_catch_up_on'}
# LinkedIn sequences (machine/app/linkedin_sequences.py): the list, each one's steps, limits and people, Approve and
# turn on, Pause, Resume, Stop and Delete, and the account-wide limits. Standing approvals: the owner's own, too.
LINKEDIN_SEQUENCE_ACTIONS = {
    'linkedin_limits_save',
    'linkedin_sequence_approve',
    'linkedin_sequence_create',
    'linkedin_sequence_get',
    'linkedin_sequence_people',
    'linkedin_sequence_person',
    'linkedin_sequence_save',
    'linkedin_sequence_state',
    'linkedin_sequences_resume',
    'linkedin_sequences_view',
}
OWNER_ACTIONS |= LINKEDIN_SEQUENCE_ACTIONS
# Skills (machine/skills/core.py): writing, sharing and installing them is the owner's own, from the dashboard. The agent can only
# propose one (skill_propose), which waits for the owner's Approve.
# Everything else OpenClaw has (skill_installed*, skill_hub_*): shown read-only; OpenClaw's own on/off and ClawHub install, on the owner's tap.
# Importing from Claude and ChatGPT (skill_import_*): listed for the owner to tick; a skill with scripts only as OpenClaw's own, after reading.
SKILL_ACTIONS = {
    'skill_decide',
    'skill_delete',
    'skill_example',
    'skill_get',
    'skill_hint_dismiss',
    'skill_hub_get',
    'skill_hub_install',
    'skill_hub_search',
    'skill_import_find',
    'skill_import_install',
    'skill_import_paste',
    'skill_import_read',
    'skill_import_run',
    'skill_import_signin',
    'skill_import_status',
    'skill_import_upload',
    'skill_installed',
    'skill_installed_get',
    'skill_installed_toggle',
    'skill_save',
    'skill_share',
    'skill_toggle',
}
OWNER_ACTIONS |= SKILL_ACTIONS
# Bigger requests only for these (an uploaded skill export, the Find my skills turn's report), marked X-Upload: skill-import.
# Hand to Claude Code / Hand to Codex (machine/agents/jobs.py): the owner's own, from their dashboard only.
AGENT_ACTIONS = {
    'agent_cancel',
    'agent_draft',
    'agent_follow_up',
    'agent_outcome',
    'agent_retry',
    'agent_send',
    'set_agents',
}
OWNER_ACTIONS |= AGENT_ACTIONS
# Experiments on goals (machine/experiments/app.py): starting exactly what the page showed, and turning them on or off,
# is the owner's own, from their dashboard only: never Telegram, voice, a connected AI or an agent.
EXPERIMENT_ACTIONS = {
    'experiment_approve',
    'experiment_change',
}
OWNER_ACTIONS |= EXPERIMENT_ACTIONS
# Work that comes back (machine/app/takeover.py): the yes or no under a prepared piece, and going on or stopping, from their dashboard only.
TAKEOVER_ACTIONS = {
    'takeover_answer',
    'takeover_follow',
}
OWNER_ACTIONS |= TAKEOVER_ACTIONS
# Learnings for The Machine team (machine/learning/team_learnings.py): sharing, Not now, Never ask and the Settings switch are the owner's
# own, from their dashboard only. Nothing is sent without their Send on exactly what they saw, or their choice to send
# automatically from now on; withdrawing a sent one is theirs too.
LEARNING_ACTIONS = {
    'bring_in_decide',
    'goal_answer',
    'goal_change',
    'learnings_later',
    'learnings_never',
    'learnings_share',
    'learnings_votes_decide',
    'learnings_withdraw',
    'memory_import_prompt',
    'memory_import_review',
    'memory_import_save',
    'missed_work_label',
    'profile_line_edit',
    'profile_line_remove',
    'set_error_reports',
    'set_help_improve',
    'set_help_topics',
    'set_learnings_auto',
    'set_learnings_offer',
    'set_learnings_vote',
}
OWNER_ACTIONS |= LEARNING_ACTIONS
# The Graph as a CRM (machine/people/crm.py, machine/people/crm_import.py): who owns a record, one organization with several websites, and a
# spreadsheet imported; the owner's own, from their dashboard only.
CRM_ACTIONS = {
    'graph_birthday',
    'graph_field_delete',
    'graph_field_save',
    'graph_field_set',
    'graph_import_ai',
    'graph_import_ai_status',
    'graph_import_preview',
    'graph_import_run',
    'graph_import_undo',
    'graph_org_apart',
    'graph_org_merge',
    'graph_org_split',
    'graph_owner',
    'graph_tag',
}
OWNER_ACTIONS |= CRM_ACTIONS
# How do you know this? on a person's or organization's page (machine/people/detail_page.py): where a detail comes from
# (reads only), and "Not right", which keeps a value away; the owner's own, from their dashboard only.
DETAIL_ACTIONS = {
    'graph_detail',
    'graph_not_right',
}
OWNER_ACTIONS |= DETAIL_ACTIONS
# Help (machine/help/chat.py) and Report a bug (support.report): the owner's own, from their dashboard only. help_ask answers
# and changes nothing; help_article reads one public help article in the owner's language; bug_send sends what the
# owner wrote, after their tap, with the scrubbed support report (bug_preview, the same report) only when they left
# Include a support report ticked. bug_offer_open reads a report the agent wrote up in chat (bug_offer, which sends
# nothing) to fill Report a bug, and marks it sent once the owner sent it.
# support_access: the owner's switch for Support access on a paired self-hosted Machine (fleet.Fleet.support_access).
SUPPORT_ACTIONS = {
    'bug_fixed',
    'bug_later',
    'bug_offer_open',
    'bug_preview',
    'bug_queued',
    'bug_send',
    'help_article',
    'help_ask',
    'support_access',
}
OWNER_ACTIONS |= SUPPORT_ACTIONS
# GBrain (machine/knowledge/gbrain.py, optional): turning it on (with the owner's consent), Work too, and off; the owner's own, from the
# dashboard only (Connections, + Add, GBrain).
GBRAIN_ACTIONS = {
    'gbrain_off',
    'gbrain_on',
    'gbrain_status',
    'gbrain_work',
}
OWNER_ACTIONS |= GBRAIN_ACTIONS
# Connected AIs (machine/app/ai_access.py, docs/ai-connections.md): which outside AIs reach this Machine over MCP, at what access,
# for how long, Turn off now, and their activity. The owner's own, from the dashboard only; never the agent's.
AI_ACTIONS = {
    'ai_apply',
    'ai_ask',
    'ai_ask_dismiss',
    'ai_ask_press',
    'ai_change',
    'ai_connections',
    'ai_dismiss',
    'ai_key',
    'ai_off',
    'ai_pair_start',
    'ai_pair_state',
    'ai_remove',
    'ai_undo',
    'ai_unpair',
}
OWNER_ACTIONS |= AI_ACTIONS
# Scheduling between Machines (machine/app/meet.py, docs/scheduling-between-machines.md): Book it, Other time or Not needed on
# a time another Machine agreed, and what other Machines may ask this one. The owner's own, from the dashboard only.
MEET_ACTIONS = {
    'meet_decide',
    'meet_setting',
}
OWNER_ACTIONS |= MEET_ACTIONS
# New email (MailApp, docs/help/email-composer.md): the From choices for an address, and Send, which makes the email a
# draft on a to-do of its own that only confirm_action sends. The owner's own, from the dashboard only.
COMPOSE_ACTIONS = {
    'compose_email',
    'compose_from',
}
OWNER_ACTIONS |= COMPOSE_ACTIONS
# Reply on a message (MessageReplyApp, machine/app/message_reply.py): where the reply goes and a draft to edit, who is on
# it (message_info, the Conversation info panel), and Send,
# which keeps the reply as a draft that only confirm_action sends. The owner's own, from the dashboard only.
REPLY_ACTIONS = {
    'cancel_send',
    'message_info',
    'message_mentions',
    'message_person',
    'message_react',
    'message_reply',
    'message_reply_send',
    'message_reply_status',
    'teammate_line',
}
OWNER_ACTIONS |= REPLY_ACTIONS
# Send later (SendLaterApp): change the time of a message the owner scheduled, cancel it, or send it now. Scheduling one is
# confirm_action's, from the dashboard. The owner's own, from the dashboard only.
SEND_LATER_ACTIONS = {
    'send_later_cancel',
    'send_later_move',
    'send_later_now',
}
OWNER_ACTIONS |= SEND_LATER_ACTIONS
# Settings, Export: export everything and import an export (machine/app/export.py). The owner's own, from the dashboard only.
EXPORT_ACTIONS = {
    'export_delete',
    'export_start',
    'export_status',
    'import_confirm',
    'import_discard',
    'import_stage',
}
OWNER_ACTIONS |= EXPORT_ACTIONS
# Settings, Export, Backup: the built-in backup of a self-hosted Machine, its recovery key shown once
# (machine/app/backup_settings.py). The owner's own, from the dashboard only.
BACKUP_ACTIONS = {
    'backup_key',
    'backup_now',
    'backup_review',
    'backup_setup',
    'backup_status',
}
OWNER_ACTIONS |= BACKUP_ACTIONS
# Routines (machine/app/routines.py): make one, add a suggested one, edit it, change when, pause, resume, stop, Run now and turn an old
# OpenClaw job off; a to-do's offer to change its routine, saved or kept as is (machine/routines/changes.py). The owner's own, from the
# dashboard only. A run's own report (routine_result) is the Gateway's, bound to its session by the plugin: never in these sets.
ROUTINE_ACTIONS = {
    'birthdays_facebook',
    'digest_feedback',
    'digest_interest',
    'inbox_clean',
    'inbox_move',
    'inbox_switch',
    'inbox_undo',
    'matter_line',
    'reorder_checkout',
    'reveal_seen',
    'routine_accept',
    'routine_change_keep',
    'routine_change_save',
    'routine_cleanup',
    'routine_edit',
    'routine_new',
    'routine_offer',
    'routine_old_job',
    'routine_run_again',
    'routine_run_now',
    'routine_state',
    'routine_template',
    'routine_try',
    'routine_when',
    'routines_chat',
    'secondhand_open',
    'secondhand_search',
    'spam_back',
    'subs_pick',
    'touch_people',
}
OWNER_ACTIONS |= ROUTINE_ACTIONS
# What the dashboard (and any client that isn't the Gateway) may call through /api/action; everything else is 403.
# test_dashboard_actions checks that every action dashboard.html posts is here.
DASHBOARD_ACTIONS = frozenset({
    *AGENT_ACTIONS,
    *AI_ACTIONS,
    *BACKUP_ACTIONS,
    *CARD_ACTIONS,
    *CHAT_ACTIONS,
    *CONNECT_ACTIONS,
    *CONTACT_ACTIONS,
    *CRM_ACTIONS,
    *DETAIL_ACTIONS,
    *EXPERIMENT_ACTIONS,
    *EXPORT_ACTIONS,
    *FAMILY_ACTIONS,
    *FLEET_REQUEST_ACTIONS,
    *FRIEND_ACTIONS,
    *GBRAIN_ACTIONS,
    *GRAPH_SHARE_ACTIONS,
    *LEARNING_ACTIONS,
    *LINKEDIN_SEQUENCE_ACTIONS,
    *LINKEDIN_WELCOME_ACTIONS,
    *MAIN_CHAT_ACTIONS,
    *MEET_ACTIONS,
    *REPLY_ACTIONS,
    *ROUTINE_ACTIONS,
    *SEARCH_ASK_ACTIONS,
    *SEND_LATER_ACTIONS,
    *SHARE_ACTIONS,
    *SIRI_ACTIONS,
    *SKILL_ACTIONS,
    *SUPPORT_ACTIONS,
    *TAKEOVER_ACTIONS,
    *TALK_ACTIONS,
    *VOICE_ACTIONS,
    *WEAR_ACTIONS,
    'admin_page',
    'ai_training_done',
    'app_push_register',
    'app_push_unregister',
    'archive_answer',
    'archive_setting',
    'archive_told',
    'area_digest',
    'board_default',
    'board_delete',
    'board_dismiss',
    'board_fit',
    'board_save',
    'board_stages',
    'browser_control_prefer',
    'browser_focus',
    'browser_history_forget',
    'browser_history_pair',
    'browser_history_remove',
    'browser_login_borrow',
    'browser_login_check',
    'browser_login_choose',
    'browser_login_fill',
    'browser_login_forget',
    'browser_login_import',
    'browser_login_open',
    'browser_login_pages',
    'browser_login_refused',
    'browser_login_rename',
    'browser_logins',
    'browser_show',
    'calendar_write',
    'card_chat',
    'chatgpt_own',
    'check_now',
    'client_error',
    'compose_email',
    'compose_from',
    'confirm_action',
    'connection_data',
    'connection_delete_data',
    'connector_contact_sync',
    'connector_sync',
    'conversation_delete',
    'decide',
    'detect_signature',
    'digest_row_hide',
    'digest_sent',
    'doc_off',
    'done_milestone_seen',
    'draft_on_open',
    'draft_touched',
    'edit_fact',
    'fact_settle',
    'fleet_ask',
    'fleet_brief',
    'fleet_brief_hide',
    'fleet_brief_todo',
    'fleet_decide',
    'fleet_free',
    'fleet_learning_remove',
    'fleet_meetings',
    'fleet_notice_decide',
    'fleet_rule',
    'fleet_take',
    'follow_up_bring_back',
    'follow_up_change',
    'follow_up_end',
    'follow_up_pause',
    'follow_up_save',
    'follow_up_settings',
    'follow_up_stop',
    'forget_fact',
    'graph_describe',
    'graph_fact_add',
    'graph_fact_unlink',
    'graph_new',
    'graph_org_delete',
    'graph_org_edit',
    'graph_org_wrong',
    'graph_person_delete',
    'graph_person_edit',
    'graph_person_org',
    'graph_picture',
    'graph_pictures_found',
    'graph_relation',
    'graph_rename',
    'graph_role',
    'graph_same',
    'graph_same_all',
    'graph_show_person',
    'graph_stage',
    'graph_summary',
    'graph_warmup',
    'history_depth',
    'imessage_connect',
    'imessage_rows',
    'inbox_change',
    'kept_lessons_decide',
    'knowledge_export',
    'learning_undo',
    'linkedin_catch_up_on',
    'living_page',
    'load_speed',
    'meeting_notes',
    'meeting_notes_write',
    'model_reset',
    'model_usage_refresh',
    'notify_active',
    'notify_preview',
    'notify_set',
    'obsidian_connect',
    'obsidian_known',
    'obsidian_notes',
    'obsidian_writes',
    'own_address',
    'own_ai',
    'own_domain',
    'person_account',
    'person_invite_draft',
    'phone_notifications_register',
    'phone_notifications_remove',
    'project_about',
    'project_archive',
    'project_delete',
    'project_outcome',
    'project_save',
    'project_split',
    'project_visibility',
    'promise_close',
    'promise_due',
    'promise_reopen',
    'promise_todo',
    'push_desk',
    'push_subscribe',
    'push_test',
    'push_unsubscribe',
    'recap_decide',
    'recap_page',
    'recap_set',
    'recap_tap',
    'review_now',
    'revise_draft',
    'security_level',
    'security_setting',
    'set_locale',
    'set_people_lookup',
    'set_signature',
    'set_voice',
    'set_work_hours',
    'setup_dismiss',
    'setup_restore',
    'telegram_own',
    'telegram_shared',
    'tip_done',
    'todo_ready',
    'tool_sign_in',
    'trip_line_hide',
    'try_answer',
    'try_setting',
    'undo_merge',
    'unmerge_fact',
    'whats_new_seen',
    'whatsapp_photos',
    'whatsapp_same_photo',
})
UPLOAD_ACTIONS = {
    'bug_fixed',  # Still not right on a fix notice: its optional screenshot
    'bug_later',
    'bug_send',
    'graph_import_ai',
    'graph_import_preview',
    'graph_import_run',
    'meeting_notes',
    'skill_import_report',
    'skill_import_upload',
    'skills_found',
    'wear_meeting_finish',
}
