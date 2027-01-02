# Code map

[Documentation index](../README.md). For contributors and coding agents: which module owns what, where new code goes,
and the checks that keep it that way. How the parts work together: [Architecture](architecture.md).

To-do text keeps its Markdown in storage. `dashboard/todos-code.js` shares code parsing with the card, chat, and
connected AI apps. `machine/text.py` separates code from prose for plain notifications and titles; Telegram sends standard
code fences to the Gateway's renderer.

The app is a modular monolith in the making. `assistant.py` (the service, `python3 assistant.py serve`) and the
dashboard (`dashboard.html`, served as one page, with most of its script in parts in `dashboard/`) still hold most of
the code. Domains move out of them one at a time, each in its own pull request, with the code moved as is. Until a domain has moved, its code stays where this map says.

## Modules and the tables they own

Code lives in one package, `machine/`, with the root keeping the entry files (`assistant.py`, `cli.py`,
`installer.py`) and the modules that haven't moved yet. The code moving out of `assistant.py` and the root's modules,
one domain per pull request, go into its subpackages (`machine/store/`, `machine/sources/`, `machine/fleet/`, ...).
Add no other top-level package, and don't name a root folder after a standard library module (`http/` would hide
`http.server`). A moved root module keeps a thin stand-in at its old path, until the date it names, only when
something outside the service's own process uses that path or name: a systemd, launchd or Windows unit, the hosted
agent, an installer, a packaged app, the OpenClaw plugin or a documented command; or when a service still running the
release before an update imports it only on an owner's press (setting up Telegram or Signal chats) or in a routine's run, which would fail
until its restart: `python3 scripts/update_window.py <last release>` lists those imports, and is run for each move; or when a connector we shipped imported it, since one made on a Machine may be a copy. A data file such a service reads late (`discover_words.txt`) keeps a copy the same way. Nothing in the repository imports a stand-in. `assistant.py` stays the entry
file (`python3 assistant.py serve`) and keeps the names it hands out for the code and tests that use them. A table belongs to
the module that creates it, in that module's `ensure(db)` (or, for `assistant.py`, in `Store.__init__`). Only the owner
writes it; other modules call the owner's functions.

| domain | modules | tables (owner) |
|---|---|---|
| service core | `assistant.py` (the entry, `main()`), `machine/main.py` (`Store`, `App` and its mixins), `machine/store/said_days.py` (the days a message names in digits: `event_days`), `machine/store/todo_moves.py` (`transition()`: a to-do's move from one status to another, checked against `todo_states.MOVES` and kept in its history), `machine/store/steering.py` (what the owner says while a run works goes into it: `steering`), `machine/store/after_doc.py` (the to-do stays at work while the app makes its doc between two runs), `machine/store/send_later.py` (a message scheduled with Send later, until it goes to the outbox or is taken back; `machine/app/send_later.py` its step and fresh read), `machine/stamps.py` (change counters per table, so a request's answer is kept until one of its tables changes), `machine/store/ahead_hold.py` (the drafts ahead that wait while reviews are far behind; `machine/app/ahead_hold.py` its step), `machine/store/event_versions.py` (what a signal said before its source changed it; deleted or cleared with it), `machine/learning/source_quotes` (a message deleted at its source: the lines learnings quoted from it go, no table), `machine/store/coverage_spans.py` (which periods of each account were read, and what was set aside or left out by what), `machine/store/schema_version.py` (the database's schema version, `PRAGMA user_version`, and the steps that brought it there), `machine/store/list_refs.py` (the ids in six JSON lists of message and account ids as rows, one side table each, kept by trigger, for "what points at X"), `machine/store/todo_context.py` (private notes on to-dos, including what to remove when a person is deleted), `machine/store/mail_met` (who the owner wrote to by mail and when each address first wrote, filled a little at a time), `machine/store/kinds_held` (which kinds of message each account ever held, so a list by kind skips the other accounts), `machine/store/event_counts` (how many messages each connection has, saved for the first list after a start) | `schema_migrations`, `kinds_held`, `event_counts_saved`, `ref_*` (list_refs), `ahead_holds`, `events` (sealed, the only writer), `event_versions` (sealed), `coverage_spans`, `coverage_span_counts`, `suggestions` (to-dos), `todo_moves`, `decisions`, `deliveries`, `preparations`, `action_jobs`, `analyses`, `profile_runs`, `facts`, `promises`, `voices`, `checkpoints`, `faults` and the rest of its 55, `todo_private_notes` (todo_context), `data_stamps`, `mail_met`, `mail_met_left` |
| message sealing | `machine/message_seal`, `machine/message_keyring`, `machine/fleet/network_crypto`, `machine/store/plain_keys.py` (once: the routing keys that became plain, in the messages kept before), `machine/unspaced` (words in text without spaces, as pairs of signs in the same index; `machine/app/unspaced_step`: the messages kept before) | `event_search`, `plain_key_pass` |
| graph and CRM | `machine/graph/core`, `machine/graph/doc_links` (documents on record pages, exchanged in messages or kept, and kept ones on their projects: `doc_mentions`, `doc_mention_mark`), `machine/graph/doc_about` (which records a kept document is about, by the rules in `machine/graph/about_rules`: `doc_about`, `doc_about_state`; `machine/graph/doc_meaning`, behind `docs_by_meaning`: those that name no project, by the vectors of search by meaning: `doc_meaning`, `doc_meaning_state`, `doc_off`; `machine/graph/doc_names` (which of them a changed name can touch: `doc_about_names`)), `machine/sources/doc_shared` (the documents one message links or carries, no table), `machine/forgotten_people` (people deleted permanently, kept as keyed hashes: `machine/forgotten_people`, `forgotten_salt`), `machine/chat_stores/chat_forgotten` (the same, in the Telegram and Signal stores' own state), `machine/graph/join_keys` (which identities a name may join, no table), `machine/graph/lists` (who is on each message, by number, for the builds: `graph_who`, `graph_message`, `graph_on` and their totals), `machine/graph/held` (holds them against the messages, both from one snapshot), `machine/graph/fill` (fills them a little at a time, checks them once a day; no table of its own), `machine/graph/gather` (a build's reader of them, no table), `machine/graph/part` (a build of only the people a change concerns), `machine/graph/follow` (its rows and notes, and that they are there only while it is on: `graph_person`, `graph_find`, `graph_who_due`, `graph_about`), `machine/graph/show` (an edit on its record's page at once, and a project split up or put back, by the same sums as a build, before the next build, no table), `machine/graph/fold` (a merge makes one record at once, before the rebuild, no table), `machine/graph/board_reviews` (a review's board checks: sorting, fits, a new board's look through the history, Add or Leave out with Undo; writes graph's board tables), `machine/people/crm`, `machine/people/crm_fields`, `machine/people/crm_import`, `machine/people/crm_fixes`, `machine/sources/enrichment`, `machine/sources/detail_sources` (each source's own value of a detail about someone, off; `machine/sources/detail_rules` which one counts, `machine/people/departures` (who left, by their automatic reply; `machine/turns` keeps its counts short), `machine/people/signature_details` (details from email signatures: who is next and what is kept; `signature_block` finds and reads one, `signature_places` takes an address apart, `signature_shared` says what is the organization's: `signature_reads`), `machine/people/detail_page` How do you know this? on their page), `machine/people/ms_photos` (photos of colleagues and Outlook contacts through Microsoft Graph), `machine/people/leaddelta` (the owner's LeadDelta connections, kept as listed and matched to people already in the Graph), `machine/own_addresses`, `machine/people/bounces`, `machine/sources/verified_sender` (whether the mail service verified a mail's sender address; no table), `machine/people/places`, `machine/sending/signatures`, `machine/people/person_summary`, `machine/people/person_birthday` (a person's one birthday, kept as a fact, no table), `machine/projects/about` (a project's description), `machine/projects/split` (Split up: one project into two to four, with undo; a catch-all into one per counterpart that answered), `machine/projects/spread` (catch-all projects: a review's label that shares nobody with one is kept off, and its page offers Split up or Keep as one), `machine/projects/success` (a project's done-when, its proof and blocker), `machine/projects/stall` (once a week, a next step for a few projects that went quiet with nothing on them), `machine/routines/opportunities` (once a week, through the opt-in Connect the dots routine template: work that only shows across separate threads), `machine/todos/org` (the organization a to-do is about, no table), `machine/projects/org_checks` (a review keeps or drops the organization the Machine gave a project from its people), `machine/knowledge/core` (what every surface asks about a record, no table), `machine/people/record_log` (a record's Recent changes, no table), `machine/change_log` (what a write on a role, organization, name, relation, merge, fact or the owner's details replaced, kept first), `machine/graph/updates` (what The Machine updated today, for the Graph lists, no table), `machine/store/graph_history.py` (older mail and meetings, counted toward closeness and who knows whom), `machine/store/graph_identifiers.py` (which person has an identifier, an index), `machine/store/entities.py` (a permanent id per person and organization with `entity_ids`, off by default; `machine/graph/publish` writes `graph_nodes.entity_id` for it, the Store owns the id columns next to names, `ENTITY_REFS` and `PROJECT_REFS`), `machine/mail_senders` (which senders are a system, never a person; who a message went to, whatever way its source keeps `to`) | `graph_*`, `projects`, `boards`, `board_*`, `person_*`, `org_*` (graph); `entities`, `entity_identifiers`, `entity_assertions`, `entity_returns` (machine/store/entities.py); `record_*`, `org_aliases` (crm); `changes` (change_log); `crm_fields`, `crm_tags`, `crm_values`; `person_facts`, `enrich_prefs`, photo and logo tries (enrichment); `own_*`; `email_bounce*`; `person_summar*` (person_summary); `project_success`; `project_stall_*` (project_stall); `opportunity_*` (opportunities); `project_org_checks`; `project_splits` (project_split); `project_spread_kept` (project_spread); `leaddelta_people` (leaddelta_people); `ms_photo_*` (ms_photos), `mail_hidden`, `mail_shown` |
| follow-ups | `machine/people/follow_ups`, `machine/fleet/task_invites`, `machine/fleet/task_pages` | `follow_up_*`, `task_pages` |
| one connection per account | `machine/fleet/same_account` (a new sign-in to an account that is connected renews it; a Notion workspace connected twice becomes one at a start); the store moves its messages, to-dos and drafts, `Store.join_account` | none |
| time the live reads left out | `machine/sources/read_gaps` (noted after an outage longer than the import window, read by the history worker) | `read_gaps` |
| chat names, poll votes, calls once | `machine/sources/chat_names` (a chat's name on every message, never its id), `machine/sources/whatsapp_polls` (what a vote says), `machine/sources/phone_calls` (one call is one event), `machine/app/joined_calls` (calls kept more than once before that) |
| chat groups | `machine/sources/chat_groups` (members from WhatsApp, Telegram and Slack; pictures from Telegram sync and the WhatsApp photo worker in `machine/sources/enrichment`. The reply window and Conversation info use these pictures, as do WhatsApp Inbox rows) | `chat_groups` |
| LinkedIn sequences | `linkedin_sequences` (approved steps sent to the people added, within account-wide limits and send hours), `machine/people/linkedin_welcome` (the welcome as the first sequence, its card and tool) | `linkedin_sequences`, `linkedin_limits`, `linkedin_welcome_people`, `linkedin_welcome_steps` |
| LinkedIn connections and Catch Up | `machine/people/linkedin_connections` (titles and companies from the Connections list, and the pace both share), `machine/people/linkedin_catch_up` (job changes and birthdays, once a day), `machine/app/linkedin_catch_up` (what of it becomes a to-do) | none |
| task apps | `machine/todos/task_sync` (which task in Todoist, TickTick, Microsoft To Do or Google Tasks is which to-do; `machine/app/task_sync.py` brings the owner's tasks in, `Store.follow_tasks` follows them, `connectors/todoist.write`, `connectors/ticktick.write`, `connectors/ms_todo.write` and `connectors/google_tasks.write` copy and close to-dos there, `task_sync.outgoing` picks what goes, `task_sync.on_page` answers The Machine: Tasks extension, `extension/tasks/`) | `task_links` |
| purchases, subscriptions and utilities (flag `admin`) | `machine/admin/names` (what a line is called and whether it belongs there, one small question), `machine/admin/alike` (whether two papers name the same supplier, payer or thing), `machine/admin/late_files` (one more look at an invoice whose file was read later), `machine/admin/rates` (exchange rates), `machine/hosted_load` (when our own long work waits on a hosted Machine), `machine/admin/cost` (which model reads, and what waits for the owner's yes on a key paid by use), `machine/admin/whose` (papers of someone else: clients, and the company's own sales), `machine/admin/currencies` (the currency where the owner lives, and older amounts held against it once), `machine/admin/bills` (bills apart from what was bought), `machine/admin/why` (what keeps a line under Subscriptions, for `assistant raw admin_why`), `machine/admin/sieve` (which mail may hold a paper, in any language, and the first question about the senders of the unsure ones), `machine/admin/papers` (the small model call that reads it, its budget and tables), `machine/admin/pace` and `machine/app/admin_reading` (the held mail read call after call on the owner's own plan, and when it will be done), `machine/admin/checks` (every amount, number and day held against the mail; currency names from CLDR in `currency_names.json`), `machine/admin/carriers` (whose tracking number it is, and the Track link), `machine/admin/shop` (what Shop says of a parcel, from the import of Reorders), `machine/admin/rows` (purchases and contracts worked out from the papers, and the owner's corrections), `machine/admin/payers` (who pays for a subscription, and what counts in a group's yearly total), `machine/admin/same` (rows of different senders that are one order: by numbers and names, else a small question, else the owner), `machine/admin/second` and `machine/app/admin_second` (mail read before, asked about once more for what a later version knows), `machine/admin/by_hand` (a purchase no email tells of, and a fact put right), `machine/admin/find` (rows and sums for a question), `machine/admin/lines` (which purchases stand in the page's sections, so it reads only those), `machine/admin/page` (the Admin page: its lists, search, a line taken off and Undo; drawn by `dashboard/admin.js` (`admin-add.js`: Add a purchase, a file for one and Find the manual, on their first press)), `machine/admin/late` (the to-do for a late parcel), `machine/admin/subs` (subscriptions and contracts as one list, shared with the Subscriptions routine: what it confirmed, what it asks about, Keep and Cancel), `machine/admin/documents` (vouchers, inspections and certificates, the first to end on top), `machine/admin/manuals` (Find the manual: one web search when asked, only the maker's own site counts), `machine/admin/own` (what the owner adds: a warranty day, a serial number, their own file, It arrived, Put with a purchase), `machine/app/admin.py` (`AdminApp`: the step, the page's action, and Ask's block), `machine/app/ai_purchases.py` (`list_purchases` and `get_purchase` for connected AIs, and which items a connection may have) | `admin_queue`, `admin_state`, `admin_papers`, `admin_refs`, `admin_buys`, `admin_contracts`, `admin_uses`, `admin_said`, `admin_lines` |
| trips and events | `dashboard/todos-trips.js` (the line above the to-dos for a trip ahead, `trip_notes.ahead`, with `trip_line` on; the closed ones are in `machine/store/trip_line.py`), `machine/knowledge/note_pages` (trips and events kept as pages of lines, `sync` with what an owner changed before on top; also makes the tables of the Notes feature that is gone, whose rows stay untouched), `machine/knowledge/living_pages` (the Pages tab: a page kept as what to show, its actions, and its tables from messages), `machine/knowledge/page_shape` (what can be on a page, the small operations that change it, and a sentence turned into those), `machine/knowledge/page_answer` (the one answer a page is asked for, worked out from its rows), `machine/knowledge/page_fill` (a table read from messages at once, in parts, before a run is needed), `machine/knowledge/page_figures` (connected services' own numbers, by day and brand), `machine/graph/positions` (what kind of work a job title is, for a page's counts: `title_groups`), `machine/app/note_pages` (`NotesApp`: the Calendar's bands and a trip's or an event's page), `machine/knowledge/trip_notes` and `machine/meetings/bookings` (trips from booking mail), `machine/app/trips.py` (`TripsApp`: booking mail without structured data read by a small model call), `machine/knowledge/event_notes` (events from ticket mail), `machine/knowledge/school_days` (days without school and activities, from mail; flag `school_days`, off) | `title_groups`, `note_pages`, `note_page_lines`, `note_page_links`, `trip_bookings`, `trip_pending`, `trip_state`, `school_mail`; kept from Notes, unread: `section_topics`, `section_state`, `topic_routes`, `topic_state`, `topic_aliases`, `note_writeups`, `folder_overviews`, `memory_seed_pages`, `memory_seed_state` |
| recurring to-dos | `machine/todos/recurring`, `machine/app/recurring`, `machine/routines/public_holidays` | `recurring_series`, `recurring_cards`, `recurring_offers` |
| grant history | `machine/grant_history` (what was allowed and when, appended by every writer of a permission; a record nothing reads to decide: [intelligence.md](intelligence.md#grant-history)) | `grant_history`, `action_grants`, `grant_lists_key` |
| routines | `machine/routines/core` (checks repeated failures against current setup before scheduling or watching; a run that was cut off is tried again the same day, as the same run of its date under a new id: `again`), `machine/app/routines`, `machine/routines/triggers` (routines that run when something happens: the trigger read from the owner's words, plain code over new live messages first, one capped small model call per batch only when the words need judging, one run per conversation, and Try it on one past message its test against history found; a routine made with Run when on a skill follows that skill; kept on the routine, no table), `machine/routines/recipe` (the reading part the Machine writes for itself, checked as read-only every run, no table), `machine/routines/routine_imports` (old OpenClaw jobs as suggestions, read-only, no table), `machine/routines/openclaw_records` (OpenClaw's own skills and the jobs `machine/routines/routine_imports` does not take, kept read-only as records once a day; the skill rows go through `skills.keep_record`), `machine/routines/defaults` (the routines a new person gets by themselves, behind `routines_by_default`, their Turn off and the weekly cap), `machine/routines/drains` (what the owner does again and again, counted once a day behind `time_drains`: `time_drain_times`, `time_drain_mark`), `machine/routines/patterns` (suggestions from the owner's own activity, plain code, no table), `machine/routines/asked`, `machine/app/routine_chat` (routines asked for, listed and changed in a chat: what each chat did, ids only, and what a run carries over from its to-do), `machine/routines/changes` (a lasting change to a routine learned from a note on one of its to-dos, saved on the owner's confirm), `machine/routines/templates` (ready-made routines added with one tap, no table), `machine/todo_kinds` (the to-do kinds that behave unlike an ordinary to-do, such as a cleanup or the digest: delivery, the card, decisions and the view ask it instead of naming each kind's module; no table), `machine/routines/offers` (offers a mail cleanup template above the to-dos when a lot of that mail comes in), `machine/routines/mail_cleanup`, `machine/app/mail_cleanup` (their newsletter and spam to-dos), `machine/routines/inbox_cleanup`, `machine/app/inbox_cleanup` (one routine and one to-do in their place), `machine/routines/spam_auto` (what Spam cleanup moves to spam by itself, and Not spam), `machine/routines/unsubscribe_page` (a list's unsubscribe page, done in the Machine's own browser after the owner's confirm, no table), `machine/routines/birthdays`, `machine/app/birthdays` (the Birthdays template: close contacts' birthdays today, no table), `machine/routines/birthdays_facebook`, `machine/app/birthdays_facebook` (its Import birthdays from Facebook to-do: read once on the owner's tap, saved on their OK), `machine/routines/reading_digest`, `machine/app/reading_digest` (the Daily digest template: newsletter picks for the owner's interests, one capped model call a day), `machine/routines/subscriptions`, `machine/app/subscriptions` (the Subscriptions and trials template: recurring charges and trial, renewal and price notices in plain code, one model call only over candidates, Keep or Cancel per row), `machine/routines/stay_in_touch`, `machine/app/stay_in_touch` (the Stay in touch template: people the owner picked, a nudge only with a long gap and something concrete to say, at most two a week; plain code shortlists, one small model call over the shortlisted only), `machine/routines/secondhand`, `machine/app/secondhand` (the Second-hand finds template: a second-hand search read in the Machine's own browser, cheap filters in plain code, one capped model call per new listing), `machine/routines/reorder`, `machine/app/reorder` (the Reorders template: Shopify order mail read once by one small model call, a quiet to-do per item bought at a steady pace when it is nearly due again; it opens the store, never buys), `machine/routines/discoveries`, `machine/app/discoveries` (the Discoveries template: once a week, from the owner's own projects, open to-dos, facts and interests, one small model call picks topics, code-checked queries go through the meeting briefings' web search, and one more call keeps only what could change what the owner does, as quiet to-dos with sources), `machine/app/connect_dots` (the Connect the dots template: the weekly pass across threads of `machine/routines/opportunities`, unchanged, as a routine; its tables are `machine/routines/opportunities`') | `routines`, `routine_runs`, `routine_changes`, `routine_asks`, `mail_cleanup_items`, `mail_cleanup_senders`, `inbox_cleanup`, `inbox_cleanup_senders`, `mail_spam_moved`, `routine_offers`, `time_drain_times`, `time_drain_mark`, `facebook_birthdays`, `digest_items`, `digest_interests`, `digest_spend`, `subs_items`, `subs_kept`, `subs_state`, `touch_people`, `secondhand_searches`, `secondhand_seen`, `secondhand_spend`, `secondhand_todos`, `reorder_mail`, `purchases`, `reorder_todos`, `discover_topics`, `discover_finds`, `discover_seen`, `openclaw_jobs`, `openclaw_import_state` |
| proactive work (off) | `machine/store/findings.py` (what was found before it is a to-do: doubles, the owner's noes, caps, the purse, the parts of a change), `machine/routines/finding_gate.py` (the one check before something is shown, no table), `machine/routines/settled.py` (what may have ended a matter in another account, no table), `machine/routines/money_lines.py` (money that moved after a matter, with the same party or amount, no table), `machine/routines/file_words.py` (what a file says of a matter where its message says nothing, no table), `machine/store/came_with.py` (the files of a message in a few words, no table), `machine/routines/finding_run.py` (a look with tools that only reads, in one area, as our engine's kind `finding` with `machine/engine/tools/finding_result.py`, no table), `machine/routines/finding_steps.py` (the background step that gives each finder its turn, no table), and the three finders with their part of the App: `machine/routines/look_further.py` with `machine/app/findings.py` (the look back, no table), `machine/routines/consequences.py` with `machine/routines/affected.py` (what a change touches), `machine/routines/said_changes.py` (a change that is only said in a message), `machine/routines/counts_on.py` (who counts on it), `machine/routines/same_change.py` (one change, one to-do) and `machine/app/consequences.py` (what follows from a change, no table), `machine/routines/takeover.py` with `machine/app/takeover.py` (work that keeps coming back: `work_only.py` says what counts as Work and keeps everything else out, `takeover_offer.py` prepares one at its next occasion and holds the line under it, `takeover_to.py` says who it may go to, `takeover_follow.py` what became of a yes, `twice.py` only counts the same change made in two systems), and `machine/routines/lookups_again.py` with `machine/app/lookups_again.py` (what is looked up again and again in the browser, asked with `machine/app/small_ask.py`, no table of its own) | `findings`, `finding_events`, `finding_state`, `finding_parts`, `work_kinds`, `work_kind_items` |
| do it and preparation | `next_actions`, `machine/sending/drive_writes.py` (approved changes in Google Drive, no table) with `machine/sources/other_calendars.py` (calendars of a Google sign-in that aren't connected), `machine/app/days_ahead.py` (the owner's calendar on the days a to-do's messages name, for the start message; no table) with `machine/said_dates.py` (dates and times as people write them), `machine/new_post` (the one step that posts a new post, told wherever a run goes another way, no table), `machine/draft_marks` (what a draft's marks say, in any language: a placeholder left in, a sentence's end, a closing's name, no table), `machine/step_labels` (what a step's button label may hold, no table), `machine/hand_back` (a step a refused or held save had, given back when the run's next save lost it, no table), `machine/app/words_only.py` with `machine/prompts/words_only.py` (a result that says something was made while nothing is there, sent back once; `preparation_runs.words_asked`), `machine/app/lasting.py` with `machine/prompts/lasting.py` (a wish for one to-do never kept as a rule, no table), `machine/runs/preparation_state`, `machine/runs/finish_once.py` (an approved last step whose run was cut off never starts again by itself, no table), `machine/app/prep_context.py` (a start's parts read side by side, and the slow ones ahead when a to-do is opened; in memory, no table), `machine/app/draft_first.py` with `machine/prompts/draft_since.py` (a pressed Do it's draft shown while Slack is still read, and what Slack brings then: changed in place, a short line, or looks done; state in `preparation_runs.held_end`, no table), `machine/chatgpt_plan.py` with `machine/credentials/own_chatgpt.py` and `machine/app/chatgpt_own.py` (one-shot turns on the owner's ChatGPT plan over our own official sign-in, and its card in Settings, Model; tokens in the sealed vault, no table), `machine/credentials/tool_sign_in.py` with `machine/app/tool_sign_ins.py` (The Machine's own sign-ins to the owner's tool servers where it doesn't use OpenClaw, and their rows in Connections; tokens in the sealed vault, no table), `machine/app/draft_on_open.py` with `machine/store/open_drafts.py` (the draft of a reply written when the owner opens its to-do: when one may start, Do it joining it, and the to-do going back as it was; a draft ahead with a decision of its own, no table), `machine/app/presses.py` (the owner's press on a to-do: noted in a file of its own, answered within a second, carried out in order; no table), `machine/app/prep_starts.py` (each start on a thread of its own, a press looked at right away, a start that timed out sent again; no table), `machine/app/one_turn.py` with `machine/prompts/one_turn.py` (a plain reply made ahead in one model turn, with a clean handover to the full run; no table), `machine/app/one_turn_lookup.py` (what that turn may look up once, on the to-do's own side, before a second turn; no table), `machine/app/booking_link.py` (the booking link the owner sends people themselves, for a draft that offers to meet; no table), `machine/store/reply_waits.py` (When they reply in a to-do's Snooze menu, and its way back; no table), `machine/app/one_turn_start.py` (what that turn starts from on a to-do with more behind it: longer messages, earlier work, a skill of only words; no table), `machine/app/run_timing.py` (where a run's time went, one log line as it ends; no table), `machine/run_status.py` (a running review's or preparation's status checks through one long-lived helper, `helpers/preparation-status-service.mjs`, falling back to `helpers/preparation-run.mjs`; no table), `machine/todos/gap_note` (what isn't known about a to-do's people, no table), `machine/agents/jobs`, `machine/agents/remote`, `machine/app/agents`, `machine/agents/codex_signin` (Codex's device sign-in, no table), `machine/sending/calendar_writes`, `machine/app/calendar`, `machine/sending/doc_writes`, `machine/briefings/writer`, `machine/meetings/meeting_notes`, `machine/setup/browser_login`, `browser_viewer`, `machine/browser_control` (the browser tool in the owner's own Chrome: the switch on 127.0.0.1:9230 OpenClaw attaches to, through The Machine for Chrome; Browse with, Stop, borrowing; no table), `machine/url_keys` (whether part of an address looks like a key, and the sign-in and payment routes: the browser history rules and the addresses the owner's Chrome shows the Machine; no table), `machine/briefings/prep` (a briefing to-do before a meeting with people from outside, or a team meeting that continues earlier notes), `machine/meetings/calendar_clashes` (a work meeting that overlaps a personal one, or the other way around), `machine/store/proposals.py` (the proposal log: every version of a to-do as it was put forward, and which one was shown), `machine/store/action_outcomes.py` (outcomes with proof: what came of a send, a close or a promise, with the rows it rests on, and every state an outbox job passed through), `machine/store/tool_server_use.py` (the tool servers its runs used, went without or asked back; names and times only), `machine/store/action_effects.py` (what a sent action did in the world: its receipt and effect key, so a second draft for the same effect is recognized) | `preparation_runs`, `preparation_calls`, `tool_servers`, `agent_*`, `meeting_writes`, `meeting_moves`, `meeting_preps`, `meeting_prep_web`, `calendar_clashes`, `proposal_revisions`, `proposal_evidence`, `outcomes`, `outcome_links`, `outcome_reply_scan`, `action_states`, `action_effects` |
| reviews and learning | `machine/learning/loop`, `machine/learning/missed_work`, `machine/app/missed_work`, `machine/learning/bring_in`, `machine/app/bring_in`, `machine/routines/goals` (the owner's goals: found in their own words once a week, asked about one step at a time, used as context), `machine/app/goals`, `machine/todos/priority` (which open to-dos come ahead, worked out when a list is read from the review's importance and shape, promises, goals, closeness, deadlines and quiet days; what stays out of Older; no table), `machine/learning/history_notes` (how the owner works, from their own messages on every mail and chat channel: a first pass per connection, then later passes from a cursor; facts with source `history:<channel>`), `machine/app/history_notes`, `machine/learning/memory_import` (another assistant's answer read, secrets out, compared with what is learned; no table), `machine/app/memory_import`, `machine/learning/corrections`, `machine/app/corrections`, `learnings`, `machine/learning/team_learnings`, `machine/learning/help_improve` (Help improve The Machine: one switch over what goes to the team, no table), `machine/fleet/learnings`, `machine/search/embeddings`, `machine/search/compare_orders`, `machine/search/asked_vectors` (what the open to-dos are about, asked ahead and kept over a restart: `todo_vectors`), `machine/search/passages` (kept documents and notes split by their headings, pages and sheet ranges, found by words with BM25 and no model; vectors only lift it), `machine/search/attachment_passages` (the text of email PDFs and Office files kept as passages under the email, read in history's gaps, once a file per mailbox, no model), `machine/knowledge/gbrain`, `machine/app/gbrain`, `machine/learning/memory_use` (the shape of a piece of memory in a prompt, and the log of what prompts read), `machine/people/fact_links` (which record a fact names, read from its words, read-only, no table), `machine/people/fact_ties` (the one-time pass that ties loose facts to who they are about, one small turn per batch), `machine/learning/history_untie`, `machine/learning/private_out`, `machine/learning/said_numbers` (the one-time pass that moves notes from the owner's messages that were kept with whoever heard them but are only about the owner into the owner's own facts, one small turn per batch, with Undo), `machine/people/notes_people` (facts kept from the owner's notes go on who they are about, in the owner's words, with a birthday for the Birthdays routine; one small turn per batch kept, with Undo), `machine/people/contact_facts` (a phone or email the owner states for one person goes on their Graph record, merging a same-name double, with Undo; no table), `machine/store/review_saves.py` (a review's to-do saves, and the ones that failed), `machine/store/review_delivery.py` (which messages a review was really given, and those of an answer OpenClaw cut), `machine/store/review_missed.py` (once: how many messages reviews missed while OpenClaw cut long answers; with the flag `reread_cut_answers`, off, they go back to the review), `machine/answer_size.py` (how long an answer to OpenClaw's agent may be; no table), `machine/store/review_second_look.py` (the one question before a review with tools ends: messages it left without an answer; flag `review_who_next`; no table), `machine/said_values.py` (the numbers, amounts, dates and times a message gives, compared by value; no table), `machine/store/review_whys.py` (why a review made no to-do of a message, sealed in `analyses.whys`, apart from its items that SQL reads), `machine/store/first_pass.py` (automated signals sorted by a small model before a review; what clearly needs nothing is set aside; `machine/app/first_pass.py` makes the call), `machine/app/settled.py` (whether a review's new to-do says itself that nothing is left; then it is not made), `machine/app/promise_look.py` (whether a recorded promise is one; `machine/store/promise_aside.py` is what one set aside is called, no table), `machine/app/same_ask.py` (whether a new to-do is the same ask as an open one of the same person, also on another channel; flag `same_ask`), `machine/app/same_item.py` (whether a fact or promise read again from a note or message is one the owner removed from it, in other words: one small-model call with `machine/prompts/same_item.py`, set on the Store as `same_item`; no table), `machine/app/batch_review.py` (a review run as batched calls instead of an agent turn, for every run with nothing to look up; its prompt is `machine/prompts/batch_review.py`; no table) | `learning_changes`, `learning_claims`, `learning_change_signals`, `learning_outdated`, `fact_overturns`, `missed_audit*`, `bring_in_*`, `goals`, `goal_runs`, `team_learning*`, `fleet_learn*`, `event_vector*`, `doc_passage*`, `passage_search`, `attachment_files`, `attachment_scan`, `gbrain_*`, `memory_use`, `review_save_failures`, `review_given`, `review_cut`, `review_missed`, `review_missed_counts`, `first_pass` |
| experiments on goals | `machine/experiments/ledger` (what is proposed, the owner's approval of exactly that, and stopping it), `machine/experiments/app` (`ExperimentsApp`: the owner's presses, the notice of each start and the weekly look), `machine/experiments/think` (one proposal from a goal and the numbers: tool-free turns, everything else plain code), `machine/experiments/turns` (a model turn only on a route shown to have no tools), `machine/experiments/results` (what one told, in fixed sentences, and what its goal shows) | `experiments` |
| experiments, measuring | `machine/experiments/questions` (an AI visibility service's numbers per tracked question, written by its connector while experiments are on), `machine/experiments/judge` (which topics get a change by lot, whether a test can tell anything, and what it told: plain code, no table) | `ai_questions`, `ai_question_days` |
| chat, talk, voice | `chat_model`, `machine/chat_files`, `machine/file_text`, `machine/talk_live`, `machine/readback` (whether Talk read a draft out, no table), `machine/voice/voice_input` (its table and Talk's voices: `machine/voice_prefs`), `machine/voice/voice_worker`, `machine/voice/codex_voice` (OpenAI's Codex program as Chat's voice, no table), `dashboard/todos-chat-talk-stop.js` (the words that cancel a send by voice), `machine/voice/voice_labels` and `machine/voice/voice_labels_worker` (who said what in Listen all day, by voice; the owner's profile is a file next to the database, no table), `machine/help/chat`, `machine/help/search` (finds the help passages for a question, no table; people's words in other languages in `help_words.json`), `machine/search/ask` (Ask from search, no table) | `chat_models`, `chat_fast_sessions`, `chat_files`, `talk_lines`, `draft_seen` (talk_live), `voice_prefs` |
| WhatsApp photos and voice notes | `machine/sources/whatsapp_images` (Read photos and voice notes: which chats, keeping a photo, what it says joined to its message), `machine/sources/whatsapp_voice` (voice notes: which ones wait, only the text kept, joined to its message), `machine/sources/whatsapp_hd` (an HD photo's two messages as one), `machine/ai/photo_reading` (a photo read by the model) and `machine/voice/voice_notes` (a voice note written down through OpenClaw's speech-to-text), `machine/app/whatsapp_images` | `whatsapp_photos`, `whatsapp_photo_prefs`, `whatsapp_voice_notes`, `whatsapp_media_left_out`, `whatsapp_pairs` |
| fleet and network | `machine/fleet/core`, `machine/fleet/team_connections` (which kinds of Work connection the team has, behind a switch), `machine/fleet/log` (the Fleet log, and the owner's decisions on requests kept past their notices), `machine/fleet/contact` (who the owner works with, by the messages that may count for a teammate), `machine/fleet/left_accounts` (which accounts were disconnected, noted in config.json for leaving a Work Fleet; no table), `machine/fleet/brief` (the brief by plain code from cleaned facts: assemble_brief, who is on separate threads with the same people, and its ranked lines; no table), `machine/fleet/rounds` (a background round's reads once, and its slow parts logged; no table), `machine/fleet/promises` (the open promises a meeting-context answer may count: its accounts, the Team Graph gate, a Work Fleet's side; no table), `machine/fleet/requests`, `machine/fleet/reviews`, `machine/fleet/trust`, `machine/shared_graph/core`, `machine/shared_graph/private` (who is on a thread: its conversation, automated mail, someone kept private; no table), `machine/shared_graph/messages` (the same two for all threads, opening only the messages that changed; kept in memory, no table), `machine/shared_graph/takeback` (take-backs while sharing is off or paused, no table), `machine/shared_graph/since` (a publish reads again only what could have changed; no table), `machine/fleet/graph_parts` (records in as many blobs as they need, attachments, and one thread that can't go never holding up the rest; no table), `machine/shared_graph/boards` (the Team view, and Shared Boards: a teammate's board laid out as on its owner's, no table), `machine/shared_graph/logos` (organization logos: LinkedIn addresses, and logos from their own site as small pictures; no table), `machine/people/logo_image` (those pictures: decoded and drawn again, pixels only), `machine/shared_graph/photos` (person photos from work sources as small pictures, the same way; no table), `machine/people/jpeg_image` (a small baseline and progressive JPEG decoder for them), `machine/shared_graph/app`, `machine/fleet/shared_connectors`, `machine/fleet/network`, `machine/fleet/friends`, `machine/fleet/family`, `machine/fleet/family_done`, `machine/fleet/family_questions` (a family member's question to this Machine: its path, limits and Activity lines), `machine/fleet/family_question_check` (the turn that judges the question alone; no table), `machine/fleet/family_question_sources` (what an answer may come from, its drafting turn and the checks on it; no table), `machine/fleet/family_question_always` (what lets one go by itself, with its second turn; no table), `machine/fleet/family_question_links` (which messages may be on the same matter, and which mail can be believed; no table), `machine/fleet/family_question_facts` (the turn that says how the matter stands, and whether the answer is that; no table), `machine/fleet/family_question_hold` (the hold before it goes; no table), `machine/people/contact_share`, `machine/fleet/discovery`, `machine/fleet/meet`, `machine/app/meet`, `machine/security_levels`, `machine/fleet/meet_link` (a link to pick a time, for someone without a Machine), `machine/fleet/family_invites`, `machine/fleet/handoff_mail` (a Work to-do handed off by email) | `fleet_*`, `network_request_nodes` (fleet); `fleet_reviews` (fleet_reviews); `fleet_questions` (family_questions); `share_*`, `team_*` (shared_graph); `network_*` (network, discovery); `meet_*` (meet); `contact_*`; `security_prefs`, `family_invite_*`, `handoff_mail*` |
| skills, support | `machine/skills/core`, `machine/app/skills`, `machine/skills/learned` and `machine/app/learned_skills` (skills learned from Do it tasks; their drafts wait in `learned_drafts`), `machine/skills/learned_renames` (the one-time pass that gives learned skills named before the naming rules a plain name and line on when to use them, one small turn per batch, no table), `machine/skills/reads` (a skill's one-call reads: message searches its runs repeated on to-dos that went to Done, tested on those, made by the Machine for its next run; behind `machine/skills/reads`, no table), `machine/setup/support`, `machine/app/support`, `machine/fleet/bug_queue`, `machine/error_feed`, `error_words` (the words, error types and services an error report's message may have; the control plane runs a byte-for-byte copy, no table), `help_topics` | `skills`, `skill_hints`, `error_feed*`, `help_topics` |
| connected AIs (MCP) | `machine/ai_access`, `machine/app/ai_access`, `machine/store/ai_asks` (the link to something only the owner can do), `machine/app/ai_asks` (its page and their one press on it, no table), `machine/ai/meetings` (meeting notes with Messages on, never a transcript; no table), `machine/briefings/titles` (a meeting's title for a connected AI: without codes or dial-ins, none for a meeting kept private; no table), `machine/learning/ai_learnings` (get_learnings and the brief, no table), `machine/ai/experience` (get_todo's history and why_not, no table), `machine/ai/records` (settled promises with how, a record's summary and facts, and adding people and organizations through the Graph; no table), `machine/fleet/pairing` (one-click pairing, no table), `machine/ai/reach` (the address's certificate and dial-back, no table), `machine/ai_events` (MCP Events: subscriptions, signed webhook delivery), `machine/ai/apps` (the apps' ui:// pages, assembled from `apps/`, on unless `machine/ai/apps` is false; no table), `machine/ai/skill_serve` (The Machine's own skills as skill:// resources, on unless `ai_skills_mcp` is false; no table) | `ai_asks`, `ai_clients`, `ai_connections`, `ai_codes`, `ai_tokens`, `ai_activity`, `ai_writes`, `ai_ledger` (content-free, kept for good); `machine/ai_events`: `ai_event_subs`, `ai_event_seen`, `ai_event_outbox`, `ai_event_verified` |
| browser history | `machine/sources/browser_history` (the browser extension's pairing codes, tokens, upload, rules and sync), `machine/app/browser_history` (its dashboard actions, no table), `machine/store/browsing_refs` (the one place that keeps browsing out of evidence and links: readers drop it by the event's kind, writers are refused, triggers on the tables and lists that hold one; no table) | `browser_devices`, `browser_inbox` |
| Inbox choices | `machine/store/inbox_state` (owner decisions, evidence anchors and conversation state), `machine/store/thread_snoozes` (mail moves; also used by reply and snooze), `machine/store/inbox_areas` (Work or Personal per conversation, the owner's moves), `machine/store/archive_on_done` (whether a finished to-do's mail is archived too, what keeps it in the inbox, each move; its worker and actions: `machine/app/archive_on_done`), `machine/sending/mail_archive` (archive and restore a conversation in Gmail or Outlook, no table) | `inbox_state`, `thread_snoozes`, `inbox_areas`, `archive_prefs`, `mail_archives` |
| obsidian | `machine/sources/obsidian` (an Obsidian vault the desktop app sends: paths checked, notes as events, deletes), `machine/sources/obsidian_local` (a vault folder the Machine reads itself: a folder on its computer, or Obsidian Sync through Obsidian Headless; its setup), `machine/app/obsidian` (its owner actions, `search_notes` and `get_note` for connected AIs, and a to-do's notes: its preparation's `notes` block, `note-find` and `note`) | `obsidian_notes` |
| imessage | `machine/sources/imessage` (Messages' chat.db rows as events, read on the Mac itself or sent by the desktop app; names from Contacts; a Mac gone quiet), `machine/app/imessage` (the desktop app's connect and check-ins), `machine/sending/imessage_send` (sends through osascript, or queued in memory for the desktop app) | `imessage_receipts` |
| working without OpenClaw (off) | `machine/openclaw_off.py` (the switch, read by everything that would start OpenClaw), `machine/openclaw_switch.py` (`assistant openclaw off`, `unused`, `back` and `status`: what still needs it), `machine/waiting_work.py` (work nobody does meanwhile), `machine/reader_browser.py` (the browser LinkedIn and X use meanwhile) | none |
| our own way before OpenClaw's | `machine/ours_first.py` (whether our engine, or the app's own ChatGPT sign-in, takes a piece of work while OpenClaw is on), `machine/openclaw_use.py` (every place that still starts an `openclaw` command or calls the Gateway, with why; a count of each per day in `openclaw-use.log`, one line in the service's log) | none |
| own agent engine (off) | `machine/engine/` (the app's half: `machine/engine/route.py`, `machine/engine/trial.py` (a model none of us tested proves itself), `machine/quiet_trial.py` (the same by itself, at a quiet moment), `machine/engine/trial_price.py` (what a trial may cost), `machine/engine/gate.py`, `machine/engine/host.py`, `machine/engine/runner.py`, `machine/engine/finish.py` (when a run is over), `machine/engine/steps_back.py` (a kind of work that keeps failing goes to OpenClaw for a day), `machine/engine/writing.py` (the draft in the save a run is writing, for its page), `machine/engine/gateway_ask.py` (a question to OpenClaw's Gateway without an `openclaw` command), `machine/engine/checks.py` (a look at a result just before it is saved), `machine/engine/sessions.py` (a chat between our engine and OpenClaw), `machine/engine/kinds/rules.py` (which preparation rules fit its tools), `machine/engine/release.py` (installs the built engine, and the program for search by meaning), `machine/engine/kinds/`, `machine/engine/tools/`; the loop itself is `engine/`, Rust; `openclaw-plugin/route/model-route.ts` makes its model calls on a ChatGPT sign-in OpenClaw keeps), `machine/search/recall_index.py` (what its `memory_search` finds: notes and earlier conversations, by words and by meaning), `machine/store/runtime_items.py` (a session's items, and its runs), `machine/store/model_use.py` (what model calls used, in counts) | `runtime_items`, `runtime_runs`, `runtime_calls`, `model_use`, `recall_files`, `recall_passages`, `recall_vectors`, `recall_search` |
| a computer that never had OpenClaw | `machine/own_place.py` (where the AI's settings, keys and workspace are, for every program), `machine/engine/own_ai.py` (`assistant ai`: choosing the AI), `machine/engine/own_install.py` (the installer's part), `machine/engine/own_bring.py` (beside an OpenClaw: its model and API keys, after one yes) | `tests/test_never_openclaw.py` |
| an installed Machine that takes its AI over from OpenClaw | `machine/engine/own_move.py` (what comes along, the copy, what is missing later), called by `machine/openclaw_switch.py` `unused` and `back`; `machine/openclaw_off.py` `ai` (which file says the model and key) | `tests/test_own_move.py` |
| The Machine in Slack | `machine/bot/jobs.py` (the messages to the bot, their conversations and the outbox), `machine/bot/run.py` (what becomes of a message), `machine/app/bot.py` (its worker), `machine/sources/slack_bot.py` (whose messages it takes, and which are the bot's own), `machine/bot/collector.py` (what the Slack source leaves out while it is on) | `bot_jobs`, `bot_conversations`, `bot_outbox` (machine/bot/jobs.py) |
| The Telegram bot that is everybody's, through our cloud | `machine/app/telegram_shared.py` (connect, Undo, the way there and back), `telegram_cache.own_bot` (who is connected), `telegram_bot.carry` |
| Chat, the one conversation | `machine/app/main_chat.py` (its actions, a turn, what comes back from a to-do), `machine/app/ask_connect.py` and the end of `dashboard/main-chat-rows.js` (a source it lacks), `machine/app/owner_turn.py` (one message of the owner's, also for the Telegram bot), `machine/store/main_chat.py` (its lines), `dashboard/main-chat.js`, `dashboard/main-chat-stickers.js` (the stickers behind its +); `machine/stickers.py` and `machine/app/sticker_back.py` (a sticker for a sticker, here and in Telegram), `machine/app/chat_reactions.py` (reactions, from both sides and in all three places), `machine/app/answer_parts.py`, `machine/app/answer_shown.py`, `machine/app/answer_places.py` with `dashboard/answer-map.js` (places and their map) and `dashboard/main-chat-rows.js` (rows, a chart, marked words and differences under an answer), `machine/app/chat_capture.py`, `machine/app/capture_words.py` and `dashboard/main-chat-capture.js` (a line as a picture, and what starts hidden in it), `machine/app/show_there.py` and `dashboard/shell-there.js` (something opens on another device of theirs) | `main_chat` (machine/store/main_chat.py) |
| The + left of a message box | `dashboard/shell-attach.js`: its menu on a phone or tablet (Camera, Photos, Files) and the camera inside the app, for Chat, a to-do's chat and New to-do (`attachOpen`) | |
| The chat with the Telegram bot | `machine/app/telegram_chat.py` (what becomes of a message there), `machine/store/telegram_said.py` (its last turns, kept a week, and which answer still has to go) | `telegram_said` (machine/store/telegram_said.py) |
| notify, Telegram | `machine/notify`, `machine/delivery/desk.py` (the desktop robot in place of its computer's browser: `notify_desks`), `machine/delivery/hand.py` (he raises his hand in place of a notification: `robot_invites`), `telegram_mirror`, `machine/chat_stores/telegram_store`, `machine/upkeep/pacing`, `machine/chat_stores/signal_store` (what the Signal mirror writes and the app reads), `machine/export/chat_mirrors` (a mirror's database as an export, a backup and an import see it) | `notify_*`, `pacing_*`, `signal_*`; `telegram_store` keeps its own database (`chats`, `messages`, `outbox`, `group_asks`, ...) |
| setup and upkeep | `onboarding`, `machine/setup/choose_many` (a setup's list with ticks), `machine/setup/whatsapp_setup` (WhatsApp's sync service, paused while it links again), `machine/setup/bytecode` (the app compiled ahead of a restart), `machine/setup/open_setup` (the nightly update waits for a setup in a terminal), `machine/setup/google_pair`, `machine/fleet/microsoft_grants` (a Docs or Teams sign-in delivered to a paired self-hosted Machine), `installer`, `cli`, `machine/setup/service`, `portable`, `machine/setup/steps` (`./install.sh --plan` and `--step`: a first install as named steps with JSON, over the installer's own functions; no table), `machine/setup/nightly` (which part of the nightly update's install failed, as its exit code, and the wait for the app to answer; no table), `machine/export/moving`, `machine/work_removal`, `deletion_reach` (every row the registry in `machine/export/inventory.py` ties to what a deletion removes, after each path's own code; no table), `machine/learning/kept_lessons` (with `keep_own_lessons`, on: the owner's own lessons that wait after leaving a Work Fleet; `kept_lessons_decide` in `FleetApp`; no table), `retention`, `machine/runs/experience` (run detail kept for good with `keep_experience`, and how the owner's deletes reach it; no table), `machine/runs/quotes_left` (a note of messages that went until what quotes them is cleared, picked up again after a stop), `machine/journal_scrub` (secrets, one-time codes and link signatures taken out of that run detail as it is stored; no table), `machine/runs/run_record` (The Machine's own record of a piece of AI work: the run, each model try, what its prompt was given and the visible conversation, written as a run starts and replies, its text through `machine/journal_scrub`, `own_transcript`), `machine/runs/going` (the background runs going on right now, for `assistant busy` and a switch of OpenClaw), `machine/runs/run_import` (once: the runs from before that record get their start, replies and models from OpenClaw's own store, read-only, in paced batches), `machine/runs/run_stamp` (which run and try wrote an AI row: the call's run as the plugin bound it, the fixed prompt text each run was given once by hash in `prompt_parts`, a signal review's models per try from its session, why a try failed), `machine/runs/note_history` (each version seen of USER.md and MEMORY.md, and which USER.md a run was given), `machine/runs/result_files` (each version of the result files a Do it run links in the workspace, kept as it saves and ends, once for the files from before, and opened when the workspace lost one), `machine/search/result_search` (the newest report, research or plan of those files split the passage index's way and found by later work: a preparation, a routine, Ask and a connected AI, marked as an AI's conclusion; no model call), `machine/setup/rollout_health`, `machine/openclaw_update` (OpenClaw's own update, run as the owner by the hosting agent or on a self-hosted Machine by the owner: the app and node host paused, running work drained, a copy first, then the new one healthy or the old one back; `back`, `settle` and `tidy`; no table of its own, the sign-ins go back through `machine/credentials/openclaw_side.py`), `machine/app/reconnect_asks` (one quiet to-do to sign an account in again for more, done once it has it), `machine/app/setup_nudge` (the setup to-do's one suggestion with its reason in the first two weeks; no table), `machine/app/try_next` (Try next once the setup to-do is closed, or a week in: one feature to try at most every three days, from its catalog's local signals and What's new's pool, with a holdout for its measure), `machine/app/offers` (what could be suggested in a conversation with a connected AI, at most one at a time, and the one memory of what the owner said to it, shared with the dashboard); pinned downloads checked by hash: `machine/setup/openclaw_pin`, `machine/delivery/openclaw_telegram` (its two settings for Telegram), `machine/setup/telegram_release`, `machine/setup/wacli_release`, `machine/store/history.py` (older messages and meetings kept to search and read, never as signals) | `retention_runs`, `sync_daily`, `reconnect_asks`, `offers`, `offers_shown`, `try_log`, `try_state`, `history_backfill`, `moved_in`, `quotes_left`, `runs`, `run_attempts`, `run_inputs`, `run_turns`, `run_imports`, `note_versions`, `result_files`, `result_passage*` |
| shared helpers | `machine/app/draft_language.py` with `machine/prompts/draft_language.py` (which language a run's draft is named to be in; what the notes say about it is kept in `milestones`), `machine/dashboard_link` (the dashboard's own https address: every link to it in a message, push or page is built there from `dashboard_host` and `dashboard_path`; a leaf), `machine/todo_states` (every to-do status and the named groups code and SQL ask about, such as `OPEN` and `CLOSED`, and the moves between statuses a to-do may make, `MOVES`, plus the few outside them that one writer makes today, each allowed only for its named reason, `ALSO`; a leaf, no table), `machine/notify_again` (which `deliveries` rows a to-do's next notification queues again: one stopped by a close that had a message, once the to-do is reopened, as any sent one; a leaf), `machine/owner_error` (`OwnerError`: a ValueError whose message is for the owner, which the dashboard shows; any other ValueError that reaches it is logged and counted for the error reports; a leaf), `timeutil` (the owner's time zone and hours, and the clock: `clock()`, `today()`, `now()` and `stamp()` (to the second) are the only reads of the current time, which a test fixes with `tests/pinned.py`), `models` (which model OpenClaw runs, whether it can), `machine/sources/reading` (`SourceError`, credentials, `gog_read`, mail and calendar accounts), `i18n`, `machine/locale_prefs`, `machine/runs/activity`, `machine/load_speed` (how fast the dashboard opens: a daily summary per device kind), `machine/kept_answer` (an answer a program gives, kept so a to-do's start never waits for it), `machine/speed_days` (how fast its own work goes: a daily summary in seconds), `machine/fast_paths` (how often each quick way to a draft worked, in the same table), `machine/runs/activity_log` (Settings, Activity: reads the other tables, writes only its own), `machine/authorship`, `machine/models/budget`, `model_fallback`, `machine/sources/google_api`, `machine/sources/ms_graph`, `machine/sources/slack_api`, `machine/sources/mail_grants`, `machine/sources/mail_attachments` | `activity_seen`; `load_speed` (load_speed); `speed_days` (machine/speed_days); `activity_accounts` (activity_log) |
| dashboard source | `dashboard_parts` (assembles `dashboard.html` with its parts in `dashboard/`; `LAZY` `press` is a to-do's pickers and the model menu, asked for at the page's first touch) | none |
| connectors | `connectors/*.py`, `integrations/*.py` | none: they hand events to the service, never SQL |
| evals | `evals/fence.py` (every eval that builds the app closes it first: the process ends when anything but the eval's own test key would be used to ask a model, or a program starts), `evals/regeneration/run.py` (the R0 regeneration eval: its own run.sqlite beside a read-only copy, never the live store), `evals/regeneration/rebuild.py` (R2: another model rebuilds person summaries on a copy, in a sandbox without network; its own run.sqlite), `evals/regeneration/kinds.py` (R2b: relationships, preferences, knowledge and commitments rebuilt by several models, graded blind, replayed through the writers on a copy; its own run.sqlite) | `r0_*`, `r2_*`, `r2b_*` |

The full list, computed from the code: `python3 tests/test_architecture.py --owners`.

Outlook thread snoozing lives in `machine/sending/outlook_snooze.py`, which confirms the sent reply through `machine/sources/ms_graph.py` before
moving Inbox messages. `next_actions.ThreadSnooze` still dispatches between Outlook and Gmail. The Store creates
`thread_snoozes` on initialization; `settle_sent` can also finish sent jobs on a database without that table. After a confirmed step it closes only
what `outcomes.left_open` leaves (made-up cases for a model run: `evals/finish-left`).

## Where new code goes

- **A new action** (a dashboard button, a CLI or agent call): in a domain that has an App mixin (`machine/app/<domain>.py`,
  listed in `APP_MIXINS` in `machine/main.py`), a line in its `ACTIONS` (`'name': 'method'`) and the method there, called
  as `method(name, args, owner_dashboard)`; `App.action` looks there first. Otherwise its branch in `App.action`, with
  the code it calls in its domain's module when there is one. Either way, add the name to the right `*_ACTIONS` set in
  `machine/actions.py`, one name per line, sorted. Those sets are the security boundary and stay together there;
  a handler still checks `owner_dashboard` itself where its branch did.
- **A routine template** (Routines, Templates): its catalog entry in `routine_templates.TEMPLATES`, and its code as a
  `routine_templates.Template` listed in `ROUTINE_TEMPLATES` in `machine/main.py`, not an App mixin. It declares the
  keys it runs, its to-do kind (`machine/todo_kinds.py`), its `ACTIONS`, an optional worker `step` and an optional
  `start` at service start; `App.template(key)` loads it. What it sets on itself stays its own: only the template
  reads it back. Today:
  - `machine/app/care_hints.py`: Take care of this suggested on a to-do it fits, on Try next's turn (flag `care_hints`, off)
  - `machine/app/mail_cleanup.py` (`CleanupTemplate`): Newsletter cleanup and Spam cleanup, their one to-do with a choice per
  - `machine/app/inbox_cleanup.py` (`InboxCleanupTemplate`): Inbox Cleanup (flag `inbox_cleanup`), one routine and one to-do in place of those two; its rules, switches and moving over: `machine/routines/inbox_cleanup.py`; its page part: `dashboard/todos-inbox-cleanup.js`.
    mail, only what the owner confirms there, and the offers above the to-dos. With `spam_auto` on, surely spam goes by itself
    (`machine/routines/spam_auto.py`).
  - `machine/app/reading_digest.py` (`DigestTemplate`): the Daily digest, one model call under a daily token cap, the owner's
    More or Less like this.
  - `machine/app/birthdays.py` (`Birthdays`, with `machine/app/birthdays_facebook.py` composed into `BirthdaysTemplate` in
    `machine/main.py`): today's birthdays among close contacts (`machine/routines/birthdays.py`), each a to-do prepared ahead on the
    channel the owner usually uses with them.
  - `machine/app/birthdays_facebook.py` (`BirthdaysFacebook`): the Birthdays template's one Import birthdays from Facebook
    to-do: reads Facebook's birthdays page once in the shared browser on the owner's tap (`machine/routines/birthdays_facebook.py`),
    shows who matched and keeps their birthdays only on Save, through `person_birthday.offer` (the owner's own stays).
    Save also fills in the profile picture of a matched person who shows no photo, from the link in the same read, as a
    small copy (`birthdays_facebook.save_photos`, `enrichment.keep_photo`), one at a time in a thread of its own.
    Add as personal contacts adds the friends nobody in the Graph has as Personal people with their birthday, in one
    transaction and one build, with Undo (`birthdays_facebook.add`, `remove`).
    An older to-do with no friends kept gets them at start, from the same read (`birthdays_facebook_fill_old`); a read
    that comes back short is read again later, a few times at most, with its report kept on the to-do.
  - `machine/store/reveals.py` (`RevealsStore`, flag `reveals`): which Subscriptions to-dos unroll as a receipt or show a saving when opened, which rows count and how often; and when Admin's Subscriptions tab opens as one; drawn by `dashboard/todos-reveal.js`, for Admin with `dashboard/admin-reveal.js`
  - `machine/app/subscriptions.py` (`SubscriptionsTemplate`): Subscriptions and trials, its monthly run and its daily 7-day
    check: plain code over receipts and notices (`machine/routines/subscriptions.py`), one model call only when there are candidates,
    one quiet to-do with Keep or Cancel per row; Cancel only hands the owner a draft or a cancel page.
  - `machine/app/secondhand.py` (`SecondhandTemplate`): Second-hand finds, the one template added many times (`many`), each
    routine with its own search page and filters from the template card's setup. Every 3 hours it reads the search in
    the shared browser (`machine/routines/secondhand.py`, generic: JSON-LD and listing cards, no code per site), filters new listings in
    plain code, and only then has one small model call per listing judge its photo and seller, under a daily cap. One
    to-do per run with what passed; a login, robot check or block is a to-do with Open, never solved here.
  - `machine/app/reorder.py` (`ReorderTemplate`): Reorders, every morning: plain code lists Shopify stores' order mail not read
    yet (`machine/routines/reorder.py`), one small model call only when there is any, then a quiet to-do per item nearly due again.
    Its link opens the store. Do it checks the exact item in Shop MCP (`machine/routines/reorder_checkout.py`) and opens the store's checkout for the owner to review and pay. The local Shop connection (`connectors/shop.py`) can also supply order evidence on Run now.
  - `machine/app/connect_dots.py` (`ConnectDots`): Connect the dots, every week: the pass across threads (`machine/routines/opportunities.py`,
    `SummariesApp.opportunity_pass`) as it was, its to-dos and dedup in the same tables. At start, config
    `opportunities` becomes this routine once; `SummariesApp.opportunity_step` never runs while it exists.
    What changed? (`machine/routines/what_changed.py`) uses the same runner, judgments and tables for new messages against older ones on every mail and chat channel.
  - `machine/app/discoveries.py` (`DiscoverTemplate`): Discoveries, once a week: plain code reads the owner's own context
    (`machine/routines/discoveries.py`; never teammates' shared data), and only when there is any does one small model call plan topics
    and queries per area (Work and Personal apart, each with only its own lines and finds); code puts each query
    together deny by default (`discoveries.search_query`: plain English words from `discover_words.txt`, digest topic
    words and this year or next, never a Graph name, domain or capitalized context word), at most four searches through
    `MeetingPrepApp.meeting_prep_search`, then one more call over pages not read before, each page wrapped as web text.
    A find is a quiet to-do with its pages as sources; its preparation reads it as web text and only reads and drafts.
    Edited, it still runs this code (`routine_templates.bound`). A per-run token budget counts every call's reported
    use and a search on the owner's sign-in; no repeats, Not needed mutes a topic.
  - `machine/app/shop_todos.py`: an ordinary buying to-do's preparation sends a product-only query; the Machine searches the same catalog anonymously, a turn without tools picks offers by number, and they are saved with the result. The preparation agent never sees what merchants wrote. The owner picks an exact offer to open checkout via the same handoff as Reorders. Catalog evidence and the pick outcome use the preparation journal.
- **App methods of a domain** (workers, reads, what its actions call): in its mixin when it has one. A mixin imports
  what it needs like any module, never `assistant`, and only `machine/main.py` imports it (`assistant.py` re-exports it). The mixins today:
  - `machine/app/support.py` (`SupportApp`): Help and Report a bug.
  - `machine/app/calendar.py` (`CalendarApp`): the Calendar's actions.
  - `machine/app/skills.py` (`SkillsApp`): the skill actions and the skills kept here.
  - `machine/app/learned_skills.py` (`LearnedSkillsApp`): a Do it run's procedure, its check by meaning, the learned skills
    it writes, updates and retires (`machine/skills/learned.py`; written through `skills.Skills`), and which skills a run opened, and a skill's one-call reads (`machine/skills/reads.py`).
  - `machine/app/agents.py` (`AgentsApp`): Hand to Claude Code / Codex (the hand-off actions and where agents run).
  - `machine/app/gbrain.py` (`GBrainApp`): GBrain on and off, its view and its sync thread.
  - `machine/shared_graph/app.py` (`SharedGraphApp`): the Shared Graph's controls (`GRAPH_SHARE_ACTIONS`).
  - `machine/app/recurring.py` (`RecurringApp`): recurring to-dos (Repeat, Skip this one, the one-time offer) and their worker.
  - `machine/app/corrections.py` (`CorrectionsApp`): fix it where it came from (a chat turn finds where a wrong thing came from
    and fixes it there).
  - `machine/app/ai_access.py` (`AiApp`): connected AIs: `/mcp`, the OAuth endpoints, the consent page and its tools (`AI_ACTIONS`).
    `machine/app/ai_todos.py` scopes the to-do list to the connection and orders it before paging.
    Ask for changes' turn is `machine/prompts/draft_change.py`.
  - `machine/app/missed_work.py` (`MissedWorkApp`): the weekly missed-work audit's background turn and the owner's label on a
    miss (`missed_work_label`).
  - `machine/app/goals.py` (`GoalsApp`): the owner's goals (config `goals`): the weekly background run that
    finds one to ask about, its own to-do (`goals_todos`, made by `goals.make_todos`), and the owner's answers and changes (`goal_answer`, `goal_change`).
  - `machine/app/bring_in.py` (`BringInApp`): Bring these in: the daily background turn over OpenClaw's notes and the
    owner's ticks (`bring_in_decide`).
  - `machine/app/history_notes.py` (`HistoryNotesApp`): Notes from your own messages: the background passes over what the
    owner wrote on each connection, mail and chats, first all of it and then what came in since (`machine/learning/history_notes.py`);
    they step aside while a review or a preparation runs, and on Included AI stay within a part of its month of their own
    (`machine/learning/learning_budget.py`).
  - `machine/app/learn_older.py` (`LearnOlderApp`): `assistant learn older`: more of the owner's own older messages, read once and
    only when asked (`machine/learning/learn_older.py`: which ones, its counts and its undo; `machine/learning/learn_ai_chats.py`: what they typed to ChatGPT and Claude).
  - `machine/app/private_matters.py` (`PrivateMattersApp`): which of the owner's private matters a Personal to-do is about, asked before it
    is prepared (`machine/learning/private_matters.py`: what a pass, or a run from what they tell it, keeps of their health, money, faith and love life, and who may get one;
    `machine/learning/meal_needs.py`: what they can't eat, told where food is arranged for them;
    `machine/learning/private_apart.py`: the to-dos and talks whose words stay out of other runs).
  - `machine/app/memory_import.py` (`MemoryImportApp`): Import from another AI: the prompt, the review of a pasted answer and
    the owner's picks (`memory_import_prompt`, `memory_import_review`, `memory_import_save`).
  - `machine/app/meet.py` (`MeetApp`): scheduling between Machines: the review's meeting request, the other side's to-do, Book it
    as a calendar write with the invite, and the setting (`MEET_ACTIONS`).
  - `machine/app/picture_reads.py` (`PictureReadsApp`): a picture added to New to-do, read once while the form is open or after
    (flag `screenshot_todos`, off); its prompt, and what is left out of the answer: `machine/ai/picture_todo.py`
  - `machine/app/whatsapp_images.py` (`WhatsAppImagesApp`): Read photos and voice notes on a WhatsApp connection and the worker
    that downloads and reads each photo and writes each voice note down.
  - `machine/app/routines.py` (`RoutinesApp`): routines, work The Machine does on its own on a rhythm: the Routines page's
    actions (`ROUTINE_ACTIONS`), a run's own report (`routine_result`) and the worker that starts each run. It also
    sorts old OpenClaw jobs (`machine/routines/routine_imports.py`), then patterns in the owner's activity (`machine/routines/patterns.py`, at
    most one a day), into suggestions, and turns an old job off on the owner's tap (`helpers/openclaw-cron-off.mjs`). It adds
    a template's routine (`routine_template`), hands each template run to the template's own code, and runs each
    template's `step` in its worker and its `start` at service start (`routine_templates_start`).
  - `machine/app/routine_chat.py` (`RoutineChatApp`): routines by asking, in a to-do's chat or Do it (`routines`, both engines'
    `assistant_signals`), the owner's own chat (`routines_chat`, the bridge's `assistant_routines`) and Talk: list, add, change,
    pause, resume, stop, run now. Who does the work each time decides between a routine and a recurring to-do. Its answers
    and the chat's line come from what was saved (`machine/routines/asked.py`, table `routine_asks`), and a reply that claims a
    schedule that isn't there goes back to the run (`routine_claim`). A to-do's run can't make an OpenClaw job
    (`machine/engine/tools/openclaw_jobs.py`, `review-recovery.ts` `makesJob`); one made before is offered, linked to its to-do.
  - `machine/export/` (with `machine/export/moving.py`): `inventory.py`, the one list of what an install keeps by part, and `walk()`,
    one iterator over it; `home.py`, OpenClaw's conversations and what else an export takes from outside the data
    folder; `hold.py`, what an import holds so nothing goes out by itself ([moving.md](moving.md)); `experience_inspector.py`, a read-only
    reader of the experience behind a to-do with every missing piece named (no table;
    [intelligence.md](intelligence.md#the-experience-behind-a-to-do)).
  - `machine/app/export.py` (`ExportApp`): Settings, Export: an export in the background, its download, an upload
    to import and its Import now (`EXPORT_ACTIONS`; `machine/export/staged.py` marks a staged import confirmed). Another
    way out is one entry of `EXPORT_OPTIONS` in `dashboard/settings-export.js`. On a hosted Machine, Everything is made
    on the server through the control plane's `/_machine/export` (`dashboard/settings-export-hosted.js`, `hostexport`),
    and Settings, Account's address and Sign-in change through `/_machine/username` and `/_machine/security`
    (`dashboard/settings-account-security.js`, `acctsec`).
  - `machine/app/backup_settings.py` (`BackupApp`): Settings, Export, Backup: the built-in backup of a self-hosted
    Machine turned on, its recovery key shown once, a new key, a snapshot now (`BACKUP_ACTIONS`, `machine/backup/core.py`). A
    snapshot is put together and cleared away in a program of its own (`machine/backup/apart.py`). The
    Backup row is `dashboard/settings-backup.js`, a part of its own (`backup`). After a restore, `machine/backup/review.py`
    lists what it kept or restricted, each kept or put back (`backup_review`), drawn by `dashboard/settings-backup-review.js`
    (`restored`), loaded only when there is something to confirm.
  - `machine/store/decision_rows.py`: the one writer of `decisions` (`write()`): who decided (`actor`), where
    (`surface`), which version of the to-do was on screen (`on_revision`, the status's `rev` sent back with the tap)
    and until when a snooze runs (`until`). Record only, never a check
    ([intelligence.md](intelligence.md#decisions-bound-and-typed), `tests/test_decision_rows.py`).
  - `machine/action_basis.py`: what allowed each outward step (a tap, Do it, the owner's words, a setting), recorded
    with the step in `action_jobs.basis` and `preparation_runs.basis` and said in Settings, Activity. Record only,
    never a check (`tests/test_action_basis.py`).
  - `machine/app/page_watch.py` (`PageWatchApp`): Watch a page from the owner's own main chat (`page_watch`, the
    bridge's `assistant_page_watch`): list, add and remove Web page connections (`connectors/web_page.py`) with
    Settings' own connect steps.
  - `machine/app/message_reads.py` (`MessageReadsApp`): the read-only `read_around` (the messages just before and
    after one in its conversation) and `filter_messages` (messages by person, sender, days, channel, kinds, conversation
    and words; fixed parameters, no SQL from a model) for the bridge's `assistant_signals` and Talk. Every row passes
    connected AIs' gates (message kinds only, the chosen accounts and area, `message_check`, `knowledge.held`); bounded
    in rows and characters.
  - `machine/store/done_checks.py` with `machine/app/done_checks.py` (`DoneChecksApp`): a waiting to-do whose done when
    a public page will show (`suggestions.done_check`, sealed) has that page read when its time to chase comes, before
    it comes back: shown, it is checked (below); not there or unread, it comes back as before. Read only.
  - `machine/app/done_elsewhere.py` (`DoneElsewhereApp`) with `marked_done`, `done_accounts` and `done_elsewhere`
    (`machine/store/action_outcomes.py`): for a day after Mark done, what the owner did elsewhere (their own message to
    the to-do's people on the connected accounts of its area, a meeting that was held) is linked to the to-do as its
    outcome, by one small background turn per to-do. Outcomes only, never a draft lesson. Undo, Reopen or deleting the
    message drops it. What each turn judged is kept in `done_elsewhere_judged`, and the turns it spent in
    `done_elsewhere_turns`, until the window and its grace are past.
  - `machine/store/result_checks.py` with `machine/app/result_checks.py` (`ResultChecksApp`) and
    `machine/prompts/result_check.py`: what came for a waiting to-do (its page, a message, `outcomes.result_seen`)
    read against what was agreed in its thread in one small background turn (`suggestions.result_check`, sealed).
    Closes only on a match with nothing owed in return; a difference, a skipped OK, the owner's half of an exchange
    or can't tell comes back with its line. The thread says who wrote each message and when (`review.own_message`);
    a match quotes the page and the thread, and code checks both quotes are there (`machine.text.quoted_in`).
    Eval: `evals/result-checks`.
  - `machine/app/note_pages.py` (`NotesApp`): trips and events for Calendar: their bands (`calendar_notes`) and a trip's or an
    event's page on `api/graph?node=note:<id>`, opened from its band (dashboard: `dashboard/graph-notes.js`). Nothing
    on it is edited. `note_pages.sync` keeps them under Trips and Events, with what an owner changed before on top.
    With `living_pages` on, `living_action` answers the Pages tab (`dashboard/pages.js`, `pages-blocks.js`, `pages-change.js`)
    and the routine clock runs `living_tick`: a page that waited for a service, a table whose messages changed. A page
    keeps what to show, never the numbers; a tap and a sentence both become `page_shape` operations, checked in code, with Undo. The model gets the latest numbers to pick with; the words it writes hold none of them. Why a sentence changed nothing (`living_pages.why`) is checked in code before the page says it. `page_figures.lines` reads a list by its label and how that label's numbers are written: a connector that writes a new list adds its label there.
    `page_own` adds what The Machine keeps itself, first in what the model picks from: boards with their moves (`project_moves`), projects, people, to-dos, goals,
    routines and calendar, counted by plain code each time (`count`, `rows`). A page that is only read builds just the sources its blocks use (`living_pages.used`).
    A page opens in two requests: `read` with `first` gives it at once from what is stored (`living_pages.first`), its numbers as they were last drawn (`machine/knowledge/page_drawn.py`: `note_pages.drawn`, sealed,
    each part shown only when everything it names is still there), and `read` then gives them as they are now, each source read with a connection of its own that is given back at once.
    What has to be found in the owner's messages is work kept with the page (`machine/knowledge/page_work.py`): a run of our own engine of kind `page`, which only reads and hands over
    tables with `page_save` (`machine/engine/tools/pages.py`), one page at a time. `page_work.save` checks that each row's messages are there and that every number is in them. A
    sentence said meanwhile goes into that run (`runner.TOLD`), or begins it again where steering is off. It ends at `Kind.tokens`; what still waits is for Go on.
    `machine/knowledge/page_gone.py` takes what a deleted message or person gave out of every page, its undo and removed pages; `deletion_reach.gone` calls it, and `living_tick` looks for what went some other way.
    A new connector (`own_connector_writer`, off): `machine/app/connector_builds.py` starts a run of kind `connector` for a hosted Machine's agent and says how it stands. The run works in a copy
    of the app (`machine/sources/connector_builds.py`: the copy, the new texts, putting it in place), with the tools of `machine/engine/tools/connector_files.py`: it reads that copy, changes only the
    new connector's files, and has no shell; `connector_result` runs the checks itself and only then puts the files in the app. An answer to its question goes on in the same session.
    The Notes feature is gone: its rows stay in the database untouched (other kinds in `note_pages`, and the tables
    `note_pages.KEPT_SCHEMA` still makes), no code reads or writes them, and the full export still has them.
    Trips: the mail source reads a confirmation's schema.org reservations, JSON-LD or microdata (`machine/meetings/bookings.py`), into the message's sealed
    metadata; `machine/knowledge/trip_notes.py` keeps them (`trip_bookings`). A booking-like mail without them (`bookings.looks_booked`,
    plain code) waits in `trip_pending` for `machine/app/trips.py` (`TripsApp.trip_extract_step`): one small background
    call reads a few at a time into the same rows (`bookings.extract_prompt`, `parse`), at most `EXTRACT_CALLS_DAY` a day.
    `machine/knowledge/trip_notes.py` groups one journey into one trip by dates and connecting places, adds what is missing (`gaps`), and
    `trip_notes_step` (every ten minutes, plain code) syncs them under Trips. Events: ticket mail's EventReservation rows, kept with them,
    become one dated note per event under Events (`machine/knowledge/event_notes.py`, the same step; a to-do from the ticket mail opens
    from its line).
  - `machine/names.py`: what the owner calls a service, app or agent; every key from data shown on screen goes
    through it, so a tool underneath (gog, wacli, msgraph-cli) is never a name (`tests/test_owner_names.py`).
  - `machine/table_names.py`: the one place that puts a table's or column's name in a statement, for what goes over every table: only a
    name that database has, quoted. Every other query is written out (`tests/test_fixed_sql.py`).
  - `machine/owner_name.py`: the owner's own name for what greets them, signs their drafts or names them on a page to pick a time: config, else USER.md, else (a
    greeting only) their work mailbox's. Whose message is whose keeps to `owner_name` (`machine/own_addresses.py`, `machine/graph/core.py`).
  - `machine/services.py`: every service a connection reads (`gmail`, `slack`, `web_page`), one row each: its name,
    its + Add label, group and sign-in, and the transports that mean it. A leaf; `names`, `sources/groups`, `fleet`,
    `onboarding` and the mail and calendar lists read it, and the page carries its dashboard fields as JSON
    (`SERVICE_ROWS` in `dashboard/shell-core.js`; `tests/test_services.py`).
  - `machine/omarchy.py`: the current Omarchy theme's colors (`GET /api/omarchy-theme`), for Settings, General, This
    device, Omarchy theme (`dashboard/settings-omarchy.js`, painted by `paintOmarchy` in dashboard.html).
  - `machine/app/inbox.py` (`InboxApp`): the Inbox tab (`GET /api/inbox`, `dashboard/inbox-view.js`), on by default.
    Only `"inbox": false` turns it off. It shows mail and chat threads with their linked to-dos, paged by the newest
    message's time; plain code, no model call. To do and Waiting filter the open Inbox by open to-dos and promises,
    never by who wrote last. Snoozed, Done and All live under the overflow chip. `machine/store/inbox_state.py`
    keeps choices and their message anchors, mirrors owner Done and Reopen decisions (a to-do's snooze never snoozes
    its conversation) and brings a snoozed conversation back when someone else writes in it.
    `machine/store/inbox_areas.py` puts each conversation under Work or Personal by meaning (the owner's move, a Work
    account, its to-dos' and promises' area, the Graph's people, else the account), cached in memory, no model call; an open conversation's ⋮ moves it (`dashboard/inbox-move.js`).
    Done and Snoozed use fixed queries with their own sort indexes. `machine/store/inbox_threads.py` uses literal
    metadata paths for thread indexes and binds a path from `check_now.THREAD_FIELDS` to find linked to-dos in the
    same account. With no thread, it matches the message ID. `machine/inbox_gmail.py` uses the existing
    `ThreadSnooze` transport for Gmail moves and Undo, with the same permission and a check against newer replies.
    On a wide screen it is a chat app's window (`dashboard/inbox-split.js`): the list in its column, the open
    conversation beside it, the page exactly the window; each row named by its thread (`thread`) so it stays marked as
    new messages come in. The split waits for the list, and `dashboard/inbox-link.js` waits for the Inbox controls before
    opening a conversation from **Open in Inbox**. Email threads and inline replies are centered in the conversation
    pane. With room for all three columns, the Inbox shows Conversation info beside it (`dashboard/inbox-dock.js`). A
    page mark hides the floating info pane while the dock is visible. While a conversation opens, its side shows the
    row's photo and name over Loading…, or why it didn't open with Try again (`dashboard/inbox-wait.js`), never the
    reply window's bare box. On a touch screen a row swipes (`dashboard/inbox-swipe.js`): right for Mark done, left
    for Snooze (or Unsnooze, Reopen), the row's own buttons; a mouse and a keyboard keep the buttons. Small controls
    get 44px to press there (`dashboard/shell-touch.css`, also for a conversation's head and the Calendar's).
    It stays live (`dashboard/inbox-fresh.js`): new messages merge in on their own, and at once when a check ends.
    Search (`GET /api/inbox?q=…`, `machine/app/inbox_search.py`, lazy `dashboard/inbox-search.js`) covers every view:
    conversation names and subjects first, then the most recent indexed message match per conversation.
    In the reply window, `message_reply_status` and `replyCopy` (`dashboard/events-reply-sent.js`) follow each send even
    if its synced copy arrives behind the open thread's cursor. `machine/store/sent_echo.py` recognizes stored copies
    by receipt or by an owned message's thread, text and send time. It also collapses old copies for display without removing rows.
  - `machine/app/message_reply.py` (`MessageReplyApp`): Reply on a message opened anywhere (the message
    viewer, an Inbox row, a to-do): the reply window (`dashboard/events-reply-window.js`, in the send dialog, the conversation
    with its box, older ones as it's scrolled, from `dashboard/events-reply-context.js`; the box as a chat app's or a
    mail app's from `dashboard/events-reply-box.js`; ⋮ with Open in its app and Send later and an
    from `dashboard/events-reply-more.js`; an email's head from `dashboard/events-reply-mail.js`; its thread as Gmail's
    (the subject over a flat list of messages, the newest open, a long run folded, "N more messages", on a wide thread each folded one a line with its address and date, unread ones open,
    files as cards, Reply, Reply all and Forward after the last) and its compose (a named Send at the bottom left; From with each mailbox's signature, `message_reply_from`; the reply
    mode at To's start; Bcc and the subject behind the chevron; Back keeping a draft, Discard draft) from
    `dashboard/events-reply-gmail.js`; on a computer that compose as a card under the thread (the people as one line to edit, Edit subject
    and Pop out in the mode menu, Ctrl+Enter, Esc keeping a draft, the trash with Undo) from `dashboard/events-reply-inline.js`; the head (photo or initials with the channel's mark,
    `pic`: `message_view.event_photos`, also the Inbox rows'; a group's own initials, `group`: `message_view.in_group`), a chat's pill with a small Draft it for me, a message that can be answered opened
    in it from everywhere (`msgRoute`; the viewer for the rest, its Open in in a ⋮, `kebab`) and the window shown only once whole (`replyReady`) from `dashboard/events-reply-chat.js`; a to-do's messages opened in that same window (the reply window, else the viewer), its own messages marked "This to-do" and in view, ⋮'s Back to the to-do, from `dashboard/events-todo-open.js` (`todoOpen`), an email thread's mark and scroll from `dashboard/events-todo-mail.js` (`todoMail`); files where the send kind's `files` (`machine/kinds.py` SENDS) says its send path carries them (a WhatsApp chat's paperclip and phone camera, an email's paperclip and phone camera, chips over the box) and an email's Forward from `dashboard/events-reply-attach.js`; Conversation info from a tap anywhere on the head or ⋮ (the viewer's ⋮ too; its to-dos, people, organizations and projects: the `message_info` action, `message_view.conversation_info`; a group's members: `message_view.with_members`; the line under the top's name: `message_view.head_line`; the photos, files and links its messages carry: `message_view.conversation_files`; every organization the Graph has for its people: `message_view.with_orgs`) from `dashboard/events-reply-info.js`, what it shows (the top, its buttons and its parts) from `dashboard/events-reply-info-view.js`; on a phone the viewers (a message, a meeting, a result, a skill, the live browser, a digest) and the window are screens pushed over the list, from `dashboard/events-pushed.js`; a meeting's Original invite and Open in in its ⋮ (`kebab`) and a message viewer opening on its newest, from `dashboard/events-viewer.js`), its Draft it for
    me turn (`machine/prompts/message_reply.py`), and Send, which keeps what the window shows as a draft that only
    `confirm_action` sends (an email with the message it answers quoted under it, `machine/mail_quotes.py` `quote_tail`); where a reply goes is `machine/reply_target.py` (also the Reply gate in `Store.event_views`
    and the Inbox); no table.
    `dashboard/events-message-ticks.js` reads delivery receipts, new rows and phone previews in one request. The open
    thread (`dashboard/events-thread-end.js`) follows new rows; the message viewer supplies its own preview redraw.
    Reactions are grouped onto their messages in `dashboard/events-reactions.js` (`rx`). Loading `rx` also loads the picker
    (`reactpick`, `dashboard/events-react-picker.js` and `.css`) with the conversation, using the existing chat bubble
    and email wrappers. The owner-only `message_react` action resolves the target from the stored message and uses
    its connected account's send path in `machine/reaction_send.py`.
    A quoted reply (`machine/quotes.py`, resolved by `message_view.quoted_messages` in `Store.event_views`) is drawn on
    top of its bubble by `dashboard/events-quote.js` (`quote`), loaded wherever `rx` is.
  - `machine/app/teammate_line.py` (`TeammateLineApp`): the line over the send dialog's box when a teammate was just in
    touch with who it goes to, from the Team Graph's shared copies only (`teammate_line`, the owner's dashboard only;
    `dashboard/events-teammate.js`, run by `editSend`); no table;
  - `machine/app/history.py` (`HistoryApp`): the history backfill's worker, when it may run and one step per source;
    after a mailbox's walk, `history_bookings` reads its held mail once more per `trip_notes.WALK_VERSION` for bookings,
    Personal mailboxes first, and queues booking-like mail without structured data for the model (`trip_notes.queue`);
    `machine/store/history.py` owns `history_backfill` and the line between history and signal (`events.history`);
    `machine/sources/read_gaps.py` owns `read_gaps`, the stretches the live reads left out (`HistoryApp.history_gaps`).
    `machine/store/graph_history.py` lets history into the Graph's people and organizations in bounded passes, newest first.
  - `machine/graph/`: the passes of a Graph build, one function each, in the order `graph._build_in` runs them:
    identities, joins, strength, projects, decisions, sides, people, organizations, same person, organization and
    project nodes, relations, rows. `machine/graph/core.py` keeps the transactions and the publish. `tests/test_graph_golden.py`
    holds every `graph_*` row a sandbox build writes, so a change to a pass shows each row it changes.
    `machine/graph/card_lead.py` is no pass: it says who a to-do is about and who is only background (`about`: its chip,
    last-contact line, area, project and what Do it reads), who asked first. `machine/sources/phone_chats.py` reads who a
    chat is with from the phone's notifications, for the build and for it.
    `machine/graph/describe.py` is none either: a sentence in the Graph's search as the list's filters (its prompt is
    `machine/prompts/graph_filter.py`, the dashboard's side `dashboard/graph-describe.js`), and the filters on job
    title, role, city and country.
    `machine/graph/asked.py` notes who asked for a build and what a try waited for, for a slow build's log line (`asked=`, `waited=`).
    `machine/graph/resume.py` keeps what the last published build stood for (graph_state.kept), so a restart with no edit,
    setting or new Graph code waits out the rest of its half hour instead of building again. An edit whose build was stopped or failed gets the next
    one after a minute, three times at most, never beside a backup's copy nor when memory ran out: then it waits for the half hour.
    `machine/graph/setup.py` is the setup before the passes (writes only what changed) and a build's mark, by which the
    graph worker skips a timed build while nothing it reads changed. `machine/graph/kept.py` is what a build keeps for
    the next one (`graph_probable`: each signal's probable projects and a mark of what they were computed from), so a
    rebuild compares only the signals whose candidates changed; once a week (Sunday 04:00, the owner's time) it computes
    everything again. `tests/test_graph_kept.py` checks a build that reuses it equals one that keeps nothing. The plan to make the whole build incremental: [graph-incremental.md](graph-incremental.md).
    `machine/graph/units.py` is how contact adds up in whole units, so the same rows give the same strengths in any
    order; `tests/graph_equality.py` checks a store's Graph equals a build from scratch after each kind of change.
  - `machine/app/search_ask.py` (`SearchAskApp`): Ask from search: the messages a question in Search finds in the area
    in view and the one-shot turn that answers it (`search_ask.py` has the prompt and the answer). `machine/app/ai_ask.py` gives that
    answer to Slack, Telegram, Siri and the Android assistant (`owner_tools.ASK`).
  - `machine/search/changed_accounts.py`: the bank accounts Ask leaves out of what its turn reads: changed, or from another
    address than the party writes from. By shape, in every language; no model.
  - `machine/search/passed_on.py`: what others wrote about someone the Machine doesn't know ("the roofer"): when Ask may pass it on, with who
    wrote it and when, and when not (health, money and law: only what the owner wrote).
  - `machine/app/ask_people.py`: which of someone's messages a question about them reads, in groups too: by words, by meaning,
    just before the subject was named in one of their chats, and their newest, with what stands right beside the best of them.
  - `machine/app/ask_time.py`: the weeks before a feast or birthday a question asks for, and the messages that name the day it asks about (`search_time`).
  - `machine/app/ask_further.py`: a question one search falls short of, looked into further (`ask_further`): when, for whom and what it may see.
    `machine/search/loop.py` has the turns, `machine/search/looks.py` the five looks (around a record, by words, on days, what was said between two times, around a message),
    `machine/search/claims.py` what of an answer may stand, and `machine/store/said_days.py` which days messages name in digits.
  - `machine/app/ask_joined.py`: one question asked twice at once (the search box and the results page) is made once, and
    one typed over since stops.
  - `machine/search/word_ranking.py`: which messages a search by words scores over a large history: the rarest words asked choose them
    (common ones alone: the newest), once for all the searches that ask it at the same time. One typed over stops.
  - `machine/graph/labels.py`: people and organizations by what they are to the owner ("my accountant", "our bank"): the
    labels Ask's first turn picks from by meaning, and the hint the lookups by name give when no one has that name.
  - `machine/graph/name_starts.py`: where the names of organizations, projects and people begin or have a word, and who has a label:
    small lists Ask looks in instead of reading every record for a question, made again when a name or info changes
  - `machine/app/ask_connections.py`: a question about the owner's own mailbox or chat account: the list the first turn
    picks from, the check of what it picks, and what the Machine knows of it (how it is doing in Connections' own words,
    up to when it was read, or not connected).
  - `machine/app/ai_connections.py`: what a connected AI learns about the owner's sources (`list_connections`): the ones in its
    area with how each is doing, and the ones + Add lists.
  - `machine/app/ai_connect.py`: `connect_source`: the link for the owner to connect a source or sign one in again, and how it went.
  - `machine/app/ai_propose.py`: `propose_routine` and `propose_setting`: what the page shows, and the owner's press doing it.
  - `machine/app/ai_suggest.py`: the one `suggestion` an answer may carry (`offers.py` picks it), and `decline_suggestion`.
  - `machine/app/ai_gaps.py`: the sources an answer to a connected AI may miss something from, with since when (`gaps`).
  - `machine/connection_state.py`: how one connection is doing (a code, since when, Connections' own words, what it
    means for an answer), for Search's answers and connected AIs. The dashboard's `connectorHealth` says the same: both
    are checked against `tests/fixtures/connection_states.json`.
  - `machine/app/source_stopped.py`: a source only the owner can start again (its sign-in ended, its access was taken
    away) is told once an hour later and once more after 3 days, with a link to its Reconnect (`#reconnect=`).
  - `machine/app/sequence_stops.py`: LinkedIn sequences that stopped by themselves: one to-do per reason with its button, told
    the same way, closed once they run again. When a failure is tried again, pauses or ends: `machine/people/linkedin_trouble.py`.
  - `machine/app/silent_stops.py`: reads that are off for days, a learned skill that switched itself off, a phone or Mac not heard
    from: told once each, the same way (`source_stopped.tell_once`).
  - `machine/app/ask_memory.py`: what Ask reads besides messages, as blocks on the `ask` recall: promises, facts,
    the asked-about record's summary, meeting notes and more that match the question, cited as what they are. The open to-dos:
    `machine/app/ask_todos.py`.
  - `machine/app/ask_open.py`: what is open, for a question about no one in particular: who the owner waits for, what they still have to do and who waits for them.
  - `machine/app/ask_heard.py`: what was said aloud, recorded or met about in a stretch of time: recordings, every meeting app's notes and
    transcripts, and calls, by when they were. For Ask's first turn (`heard`, `hours`) and as a further look.
  - `machine/app/ask_owner.py`: a question about its own owner ("who am I"; the first turn says so): who they are, their own facts
    by fit and weight, and where each one was learned. What an answer in the bot rested on is kept with it (`owner_tools.rests`).
  - `machine/app/recall.py` (`recall(app, purpose, about, budget)`): the one way a prompt reads memory. The review,
    preparation and Ask builders ask it for each block's text; the pickers behind it are unchanged and say what they
    put in (`memory_use.note`), and the builder logs that once its run is admitted (`memory_use.record`). A new reader
    of memory is a block there, not another call in a builder. `machine/app/senders.py` is the review's `sender`
    block: one line per sender of the claimed batch the Graph knows something specific about.
  - `machine/app/start_message.py`: a run's start message, put together within its limit (`App.start_limit`: in our own engine by the model's window, in OpenClaw 60,000 characters; what had no room is in the service log by name and length): what always goes is
    set aside first, the rest by rank. A new block of a preparation's start is an `add` there, never appended to the
    message. Also the codes of a start that can never go out (`REFUSED`). The rules for the owner's own notes
    (`preparation.note_rules`) are in it only when the to-do has one, and in every chat turn.
  - `machine/app/review_facts.py` (`ReviewFacts`): the rules from dismissed to-dos first of all, in room
    of their own, and which other facts a review gets once they no longer all fit its cap: the standing ones first, then each waiting signal's nearest fact and the closest to the waiting signals (stored
    vectors), and a turn for the one a review saw longest ago.
  - `machine/learning/alert_rules.py`: which alerts of the computer's own logs a reason for Not needed is about, kept by the review that
    makes the fact and matched by plain code.
  - `machine/app/retained_facts.py`: the `retained` block of the review, preparation and chat recalls: ended
    or replaced facts as history, that bear on the to-do or the waiting signals, in a small slice.
  - `machine/app/start_status.py`: a run's `status` and `preparation_history` in its start message (`status_text`,
    `history_text`), the owner's newest message in a chat turn (`said_text`), and marking the history read once that start is admitted (`start_history_read`).
    In our own engine the history is shorter: a call that only looked something up is one line (`preparation_state.looked`); one that may have
    changed something, or whose end isn't known, stays as it is.
  - `machine/app/tool_servers.py` (`ToolServersApp`): which tool servers a to-do's run starts without (`servers_left_out`)
    and how it gets one back (`tool_server_back`); `machine/store/tool_server_use.py` holds what was used and left out.
  - `machine/app/words_rest.py`: what a search by words found beyond the messages it shows, one line each.
  - `machine/app/prep_reads.py`: a to-do's run reads less. `review_brief` is the preparation's "What the review
    found" block (the to-do as saved and a header line per message it came from, no text); `inline_block` (with the newer messages in its conversations when they fit) adds what
    `events` returns for the messages it came from when they come whole within
    `INLINE_CHARS`: one read through the run's own read gates, its own accounts in its own area only, Slack members by
    name as a run gets them, marked untrusted. When the start runs out of room it goes after the blocks that only may
    bear on the to-do; the start
    that is sent marks them read (`preparation_gateway`). `RunReads` keeps
    which messages each run got whole from `events` or `related`, so a repeat read gets `already_read` and a note.
    `history_once` does the same for `preparation_history` pages, and `slack_read` uses it to list only new messages.
  - `machine/app/review_status.py`: a signal review's status, light and read once. `light` lists every open to-do
    by its title and `body_start` and every done one as a line, kept under the review page size by `fit`; `read_once`
    gives a second status in the same review only the to-dos new or changed since (on `RunReads`); `here` puts the
    open to-dos on the claim's own threads, chats and senders whole in its reply (`open_todos_here`).
  - `machine/app/claim_reply.py`: what a claim (`begin_analysis`) carries next to its signals: the boards with only
    the claim's own projects (`boards`), one whole board on request (`lookup`, `graph` `board`), and `fit`, which
    keeps the whole reply under the review page size and says in `left_out` what it dropped.
  - `machine/meetings/calendar_busy.py`: what takes the owner's time (one rule for free/busy and clashes), and which times aren't known;
    no table.
  - `machine/sources/calendar_ahead.py`: the days past what the calendars are read in, read live and kept in memory; no table.
  - `machine/meetings/video_links.py`: which video call service a link belongs to, and the link in a text that joins a call.
  - `machine/meetings/conversations.py`: recordings on no meeting (the watch's Listen all day, and one that matched none), read from
    their transcript and notes for the Calendar only: `/api/calendar` gives them as `talks`, apart from `meetings`, so nothing counts
    them as an event. `CalendarApp.conversation_delete` deletes both halves. Drawn by the lazy part `dashboard/calendar-conversations.js`.
  - `machine/meetings/calendar_clashes.py` with `machine/app/calendar_clashes.py` (`CalendarClashesApp`): a work meeting overlapping a
    personal event, found by plain code (`pairs`), one to-do per event (`grouped`) that names only its own side, raised
    once; later overlaps join it (`plan`). A block that only frames the day never clashes (`mark_frames`). The owner's
    dashboard reads the other side at view time (`annotate`), so no Fleet sees it.
  - `machine/app/morning_story.py`, `machine/prompts/morning_story.py`: the morning digest as a story (flag `morning_story`, off): each area's items with what the to-dos say about themselves, the call that writes it ahead, what plain code and a small model check of each sentence, the one rewrite (`tell`), and its part of the digest that is kept (`notify.digest_kept`). Shown by `dashboard/todos-area-digest.js`, with Listen (`adVoice`; in the Android app `PhoneVoice.java`). Measured in `evals/morning-story`
  - `machine/app/school_days.py`, `machine/knowledge/school_days.py`, `machine/prompts/school_days.py`: days from mail of a school, daycare, club or camp (flag `school_days`, off): which mails (the first pass names them, `first_pass.KEYS`), the one call that reads them, which days stand (`school_mail`), the day in the Calendar (`school_calendar`) and the to-do. Measured in `evals/school-days`
  - `machine/meetings/chat_plans.py`: what the owner agreed in a chat to do on a day, as the batched review answers it (`plans`, flag `chat_plans`, off): the field, its rule and what plain code checks. `machine/app/plan_days.py` stops a plan only where the quoted words surely say another day; what it can't read, the model's day stands, and `machine/app/plan_todos.py` (`PlanTodosApp`) makes the to-do with its Add to calendar step, only on a model that passed `evals/chat-plans`; no table. On Included AI the review only names the chats (`chat_plans.LOOSE`) and `machine/app/plan_look.py` has Terra read each once (`machine/prompts/plan_look.py`); a day a chat's words can mean two of is asked on the to-do (`plan_todos.picked`), `plan_todos.days` tells the day offered from the day kept, and `machine/app/plan_later.py` takes what the chat says of an offer after that (`plan_news`, of the same review or look: a time or place given, only suggested or taken back) to its step, or as a change of the event it made
  - `machine/meetings/bookings.py` and `machine/knowledge/trip_notes.py` with `machine/app/trips.py` (`TripsApp`): booking mail without structured data
    read by one small background call for a few mails at a time, so it lands on its trip too.
  - `machine/briefings/prep.py` with `machine/app/meeting_prep.py` (`MeetingPrepApp`): before a meeting with people
    from outside (a recurring one only when something is new since the one before it: `repeated`, `news`), one briefing to-do from what the Machine already has (the Graph, looked-up profiles, where the
    conversation started and its latest messages (a day of one chat as one: `_folded`), open promises, and the notes of earlier meetings with the same people:
    `machine/briefings/earlier_notes.py`, which meetings, which record of each, how much, and what happened since; no table; its eval is
    `evals/meeting-briefings/`; messages and notes may come from history, `graph_history.BOTH`) and, for a first meeting, the organization's
    own home page (`enrichment.site_text`) and a short web search on their name and organization (unless `meeting_prep_signin_search` is false, on the owner's ChatGPT or Claude sign-in; where that can't, `openclaw infer web
    search` with a provider set up there
    (the app's own ChatGPT sign-in first, OpenClaw's when OpenAI refuses it):
    `machine/signin_search`, `claude_print.search`, `openclaw-plugin/web-search.ts`, which puts the hosted search in that one
    request and no other; on ChatGPT the addresses are those the answer names), both cached (`meeting_prep_web`), written in one background turn, or
    none when there is nothing useful; a due one takes the next background gap before all other background turns, once per meeting (`briefing_first`); once per meeting, by its iCalUID (and the planned time in a series). Each briefing carries its format
    (`meeting_prep.FORMAT`); once after an upgrade that raises it, open, unedited briefings for meetings still ahead
    are written again (`stale`, `meeting_prep_rebuild`; done per format in `learning_state`). A note in a briefing's
    chat runs as any to-do's chat, told `meeting_prep.chat_rule`; `Store.prepare` saves only an answer or the briefing
    with the note in it, never a step or a send, and puts it back to read (`_briefing_saved`).
  - `machine/model_reply.py`: the JSON in a small background turn's reply (`read`, `rows`), the one more ask when it can't
    be read (`ask`), and the rest and cap after that (`waiting`, in memory, no table). Used where an unreadable reply
    would otherwise stand as an answer: briefings, the checks that close to-dos and promises, person summaries; the first
    pass only reads with it. A new small turn that keeps a verdict uses it too.
    Native structured output was measured in its place and not used (`evals/structured-output`): OpenClaw's one-shot
    turn takes no schema, and on Claude Code it doubled the input with no unreadable reply to save.
  - `machine/experiments/box.py`: the box a goal experiment's code is built and tested in (Bubblewrap: no network, home,
    credentials or other processes, one folder of its own). Every `Box.run` proves its own box first and
    refuses otherwise; nothing calls it yet. No table.
  - `machine/upkeep/agent_workspaces.py`: the nightly cleanup of Claude Code and Codex job folders nothing needs any
    more (retention.py runs it; it only reads `agent_jobs`, `suggestions` and `agent_relayed`).
  - `machine/upkeep/memory_rebuild.py`: an OpenClaw memory index rebuild that never ends by itself (the installer
    stops waiting for it) and the quiet night that lets it finish (the retention worker runs it, `background_pause` holds).
  - `machine/upkeep/serve_heal.py`: the dashboard's `:8443` tailscale serve entry, added back when another tool's Serve
    config dropped it (the retention worker runs it; `assistant doctor` shows it; never on a hosted Machine).
  - `machine/app/knowledge_export.py` (`KnowledgeExportApp`): Knowledge for another AI (Settings, General, Export) and its
    one-time download; the format is `machine/export/knowledge.py`, with the experience records in
    `machine/export/experience_records.py` ([knowledge-export.md](knowledge-export.md)).
- **A question about a person, organization or project** (who they are, their latest messages, what is open with them,
  when the owner last talked to them), from any surface: through `machine/knowledge/core.py` with the caller's `Caller`
  (`knowledge.owner()`, or `knowledge.connection(config, area)` for a connected AI), never a query of its own. Add a
  case to `tests/knowledge_eval.py` for every surface that answers it.
- **A new route:** in `machine/web/handler.py` (`make_handler(app)`, which `App.serve` runs). A GET path is a line in
  `GET_ROUTES` (`'/api/x': 'get_api_x'`) and its `Handler` method, called as `method(path)` after do_GET's owner
  check; only patterns stay branches of `do_GET` (`tests/test_get_routes.py`). A POST goes in `do_POST`. JSON reads go
  through `App` methods; owner-only and CSP headers stay as the neighboring routes have them
  (`tests/test_owner_boundary.py`).
- **A new table:** in its domain module's `ensure(db)`, called from `Store.__init__`, with the functions that write it in
  that same module.
- **A new domain:** a new module in its area of `machine/` (a new subpackage with its `LAYER` when none fits) that the
  others import. It never imports `assistant`.
- **Code moved out of `assistant.py`:** in its area of `machine/`, in that area's layer (below). Nothing in `machine/`
  imports `assistant` or a module of a higher layer. Moved so far, besides the mixins above: `machine/config.py`
  (`ROOT`, `WORKSPACE`, `DEFAULT_CONFIG`, `LOG`, the brand assets and rule files), `machine/private_life.py` (whether a fact nobody marked reads as someone's private life), `machine/folding.py` (names and words compared without case or accents, with the letters of every script), `machine/graph_lookups.py` (what the sources ask the Graph: meeting rooms, Slack members' names; `graph` hands them out too), `machine/phone_numbers.py` (a number read with the owner's own country when it has none), `machine/bounce_reports.py` (a delivery report read from a mail), `machine/shared_accounts.py` (whose sign-in a connector shared in a Fleet is), `machine/people_names.py` (names as messages give them: cleaned, compared, never a team address or a meeting room), `machine/slack_names.py` (Slack member ids in text and titles, by name), `machine/relation_words.py` (the words for family and friends that make someone Personal), `machine/write_turns.py` (`turns`: a background write that gives the lock back on a slow disk; `unsynced`), `machine/timing.py` (a request's
  timing, `SLOW_REQUEST_SECONDS`, `aside`: a write a request leaves for after its answer; every write goes through its `StoreConnection`, which makes sure of the schema before
  a transaction's first write to a table with a full-text index, `INDEXED_TABLES`), `machine/mail_quotes.py` (which lines of a mail
  its sender wrote and which they quote, in plain text and HTML), `machine/ai_press.py` (the tokens that prove a press in a connected AI's card), `machine/ai_text.py` (message text on its way to an AI: marked untrusted, kept back when it holds a one-time code), `machine/text.py` (message text: quoted history, bodies, attachments, `clamp`,
  `encoded`, `seal_copy`, `body_after_title`: a to-do's body without its title again, as the dashboard's `bodyAfterTitle`), `machine/prompts/` (`review.py`: the review prompt, source notes, how facts are worded;
  `profile.py`: the profile, voices, skills, roles, organizations, history and import prompts; `bias.py`: model bias
  corrections, such as plain drafts, per model family), `machine/cards.py`
  (how a to-do reads: snooze times, titles, source lines, handoffs, ask and blocker text, controls, to-do states),
  `machine/browser.py` (browser leases, sign-in handoffs, tab peeks, safe links, preparation steps), `machine/chat.py`
  (a to-do's chat: its items, replies, drafts, handoffs and redaction), `machine/faults.py` (the Machine's own errors:
  where they happened, their scrubbed message, the code version and release, the fault log), `machine/system_logs.py`
  (the computer's own logs: journald and crash dumps read only, the real problems in them and their to-dos),
  `machine/update_watch.py` (whether a self-hosted Machine's nightly update goes in: a failed or late one, its to-do and
  its error report signature), `machine/backup_watch.py` (whether a self-hosted Machine's built-in backup keeps failing, and
  its to-do),
  `machine/sources/exclusions.py`, `salesflare.py` and `telegram.py` (the exclusion rules and the Salesflare and
  Telegram sources), `machine/sources/gmail.py` and `calendar.py` (the Gmail and Calendar sources with their sync,
  rooms, guests, owners and write helpers), `machine/model_usage.py` (the model's usage and resets, the Codex app
  server, Node and Telegram environment helpers), `machine/work_report.py` (how the background jobs went in the last
  24 hours, counts only, for the hosted health report), `machine/runs/todo_worth.py` (Worth it per week, by
  source and by what made the to-do, counts only, for the same report and `assistant activity`), `machine/app/settings_changed.py` (the names of
  the settings that differ from their default, never what they were set to, for the same report), `machine/ai_training.py` (whether the owner's AI plan trains on
  chats by default, the provider's setting to turn it off, and Done), `machine/sources/android.py` and `gateway.py` (the Android
  notification feed and the Gateway journal source), `machine/sources/phone_app.py`, `phone_words.py` and `machine/app/phone_notifications.py`
  (Android notifications from The Machine app: device tokens, the upload, its sync, its own setup words), `machine/sources/obsidian.py` and `machine/app/obsidian.py` (Obsidian notes the desktop app reads from a vault), `machine/sources/obsidian_local.py` (Obsidian from a folder on the Machine, or Obsidian Sync), `machine/sources/browser_history.py` and `machine/app/browser_history.py` (Browser history from The Machine's browser extension: pairing codes, browser tokens, the upload, its rules, its sync), `machine/sources/connectors.py` (connector plugins and helpers,
  hosted sign-ins, silent failures, read windows, the connector prompt lines) and `whatsapp.py` (the WhatsApp source), `machine/sources/slack_text.py` (what a Slack message says: its text, forwards, app posts and file names), `machine/sources/slack_emoji.py` (a Slack workspace's own emojis: their names and pictures, kept in `slack-emoji/`, no table; drawn by `dashboard/events-own-emoji.js`; `machine/app/emoji_ask.py`: allowed at a message, asked once per workspace), `machine/sources/live_arrival.py` (new WhatsApp, Telegram and Signal messages within seconds: the watch on their local stores that wakes a collector, and a woken read's window),
  `machine/delivery/` (`push.py`: phone pushes, app notices, reminders and setup hints; `telegram.py`: Telegram sends; `telegram_bot.py` and `machine/app/telegram_taps.py`: the bot without OpenClaw, or The Machine's own beside it, set up in `machine/app/telegram_own.py`, with what the owner asks there in `machine/app/telegram_chat.py`;
  `deliver.py`: the delivery loop, Fleet pushes and uncertain sends), `machine/actions.py` (the `*_ACTIONS` sets: who
  may call which action), `machine/store/core.py` (`StoreCore`: opening the database, its schema, message protection,
  exclusion purges, connect; `Store` in `assistant.py` subclasses it), `machine/store/events.py` (`EventsStore`:
  committing and reading events, the Android feed, tombstones, sync checkpoints), `machine/store/event_versions.py`
  (what a signal said before its source changed it, and when it was first seen), `machine/store/coverage_spans.py`
  (which periods of each account were read: dated spans from the checkpoint before it is overwritten),
  `machine/store/row_sides.py` (Work or Personal on a message, a fact and a proposal, stamped when written, and the
  nightly backfill of older rows, labeled inferred), `machine/store/read_times.py` (the disk doesn't write down when the
  databases were last read), `machine/store/review.py`
  (`ReviewStore`: claiming signals for a review, the context it reads, keeping its result; how a signal is weighed and
  shown; `review_catch_up.py`: what it claims while far behind; `ahead_hold.py`: the drafts ahead that wait meanwhile), `machine/store/cards.py` (`CardsStore`: making and changing to-dos: suggest, update, rename, move, merge,
  the owner's own, their sources), `machine/store/decisions.py` (the `DecisionsStore` mixin: decisions, handoffs,
  feedback, preparing a to-do, sends and merges with their undo), `machine/store/voices.py`, `machine/store/facts.py`
  and `machine/store/promises.py` (the `VoicesStore`, `FactsStore` and `PromisesStore` mixins),
  `machine/store/views.py`, `machine/store/profile.py` and `machine/store/first_look.py` (the `ViewsStore`,
  `ProfileStore` and `FirstLookStore` mixins), `machine/store/message_view.py` (how each event kind reads in the message
  viewer: its view, email, chat, notification or card, and the rules every source keeps there; connectors declare
  `VIEWS` and `APP`), `machine/store/judged_words.py` (what the checks that close to-dos and promises by themselves
  read of a message: its own words, and its files where the source keeps them; made-up cases for a model run:
  `evals/closing-checks/`), `machine/store/came_with.py` (the names and kinds of the files a message came with, as a
  prompt says them), `machine/store/evidence_moments.py` (from when on something is news on a to-do: per
  conversation its evidence is in, and since its newest message elsewhere), `machine/store/newer_messages.py` (the messages newer than that, and who wrote them), `machine/store/whats_new.py` (the `WhatsNewStore` mixin and `ENTRIES`: the
  pool of What's new candidates, the morning's pick of up to five (`pick_step`, run by `retention_worker`; an entry
  for a Work Fleet, an owner's own AI plan, or one main model only goes where that fits) and what a
  person saw; its dialog is
  `dashboard/shell-whats-new.js`), `machine/store/done_milestones.py` (the `DoneMilestonesStore` mixin and
  `LEVELS`: the milestone on done to-dos due on To-dos, shown once; its card and share image are
  `dashboard/todos-milestone.js`), `machine/store/event_counts.py` (each connection's messages, counted on as they come in), `machine/store/done_tally.py` (the `DoneTallyStore` mixin: the owner's done
  today, this week and in one click, and the day's celebration plan from a seed, `day_plan`; its line is
  `dashboard/todos-tally.js`, which passes the reduced-motion preference to `dashboard/todos-cheer.js` when a
  celebration starts; the cheer part doesn't need the tally part to draw), `machine/store/machine_cards.py` (the
  `MachineCardsStore` mixin: The Machine's own to-dos, through `Store.machine_card`), `machine/web/serving.py` (the dashboard page, hosts, CSRF,
  compression, ETags, status) and `machine/web/waiting.py` (`KeyWaitingPage`, `message_key_keeper`),
  `machine/web/handler.py` (`make_handler(app)`: the dashboard's HTTP `Handler`, out of `App.serve`),
  `machine/web/graph_page.py` (what a Graph record's page and the Graph's lists answer, once for all who ask at the same time),
  `machine/web/comments.py` (what a browser gets, without its comments), `machine/web/newest.py` (search as you type, in
  messages, the Graph, Done and the Inbox: one search at a time per page, only the newest waits, and one typed over stops and answers 409, never "nothing found"),
  `machine/web/loopback.py` (`Server`: both web servers on 127.0.0.1, bound without a reverse DNS lookup),
  `machine/web/local_caller.py` (which account's program a connection came from, so Serve's login counts from Serve),
  `machine/web/local_sign_in.py` (the dashboard at this computer's own address: `assistant open`'s link, its sessions and page),
  `machine/web/passkey.py` (passkeys for the address for AIs: `assistant passkey`'s secret, the page there, what is checked and kept),
  `machine/web/passkey_consent.py` (the consent page there, which takes a passkey instead of the dashboard's sign-in),
  `machine/web/consent_page.py` (the owner's consent page for a connecting AI, on the dashboard and at that address),
  `machine/app/cert_watch.py` (a certificate for that address this Machine didn't ask for, told to the owner),
  `machine/app/talk.py` (`TalkApp`: Talk's view, actions, tools, drafts and sends), `machine/app/talk_lookup.py` (`TalkLookup`: Talk's one lookup, in to-dos, meetings, people and messages at once),
  `machine/app/talk_codex.py` (`TalkCodex`: its part for Chat's voice through Codex), `machine/app/bot.py` (`BotApp`: the Slack bot's worker), `machine/app/siri.py` (`SiriApp`:
  what the iPhone app's Siri shortcuts and the Android app's assistant functions ask, through the connected AIs' tools and
  Talk's send), `machine/app/fleet.py`
  (`FleetApp`: attaching the Fleet, its pings, notices, votes, shared learnings and connectors), follow-up and promise
  steps into `FollowUpsApp` and `PromiseChecksApp` (`machine/app/follow_ups.py`, `promise_checks.py`; a refund
  promise's check, money-back match, chase text and draft are plain code in `refunds.py`), the graph
  worker and timeline methods into `GraphActionsApp` (`machine/app/graph_actions.py`), `machine/app/card_chat.py`
  (`CardChatApp`: a to-do's chat turn, its models, stop and hand-offs), `machine/app/recap.py` (`RecapApp`: the weekly
  recap, its steps, page and choices), `machine/app/recap_week.py` (what the recap says, once for Telegram, a push, an
  email and the page, and the count of opened lines), `machine/store/conversation.py` and `machine/app/conversation.py`
  (`ConversationStore`, `ConversationApp`: what was said around a message),
  `machine/store/thread_rows.py` (which index finds a conversation's messages), `machine/app/first_look.py`
  (`FirstLookApp`: the quick first review, the dig after it and its ending, with their timing constants),
  `App.meeting_notes` (the meeting_notes tool) into `MeetingWritesApp` (`machine/app/meeting_writes.py`),
  `machine/app/preparation.py` (`PreparationApp`: starting and checking a to-do's preparation run, its progress, peek
  and worker, with the preparation prompt and its helpers), `machine/app/review.py` (`ReviewApp`: the review step, its
  queue, tick and worker, the live view and the preview on a new install, with their timing constants and step names),
  `machine/store/faults.py` (`FaultsStore`: recording The Machine's own errors, reporting them and settling the ones
  that stopped), the tool approval reads and the one-time ahead-blockers fix into `StoreCore`, the graph actions of
  `App.action` (graph, its people, organizations, roles, pictures, merges and facts) into `GraphActionsApp.ACTIONS`
  handlers, the follow-up and promise actions of `App.action` into `FollowUpsApp.ACTIONS` and
  `PromiseChecksApp.ACTIONS` handlers, the review, preparation, recap, signature, to-do chat, voice and Talk actions
  of `App.action` into their mixins' `ACTIONS` handlers, `machine/app/settings_actions.py` (`SettingsActionsApp`) and
  `machine/app/notifications.py` (`NotificationsApp`): the Settings and Notifications actions of `App.action`,
  `machine/app/browser.py` (`BrowserApp`): the browser and site sign-in actions of `App.action`,
  `machine/app/profile.py` (`ProfileApp`) and `machine/app/feedback.py` (`FeedbackApp`), with the projects, boards and
  CRM actions into `GraphActionsApp`, `learning_undo` into `FleetApp` and the review run's own actions into
  `ReviewApp`, `machine/app/card_actions.py` (`CardActionsApp`: a to-do's own actions of `App.action`: prepare,
  decide, revise_draft, confirm_action, refresh_card, chat files and task_import, with the helpers only they use),
  `machine/app/docs.py` (`DocsApp`: doc_text, doc_find, doc_write_draft; `machine/sources/live_lookup.py` answers a run's question to Intercom or Salesflare, for the engine's `service_lookup`, and `machine/engine/tools/own_records.py` with `machine/app/own_records.py` (`OwnRecordsApp`) looks up what the owner bought and their chats with other AIs for a run (`all_data`), `machine/engine/tools/notes.py` (`owner_notes`) reads notes and documents through the same actions as the `assistant` commands, and `machine/sources/google_lookup.py` one to the owner's Google Drive and contacts (`google_look`), `machine/app/live_reads.py` (`LiveReadsApp`) one to the calendars and the code a site just mailed; a linked Google Sheet or Slides file is read by `machine/sources/google_files.py`, `machine/google_links.py` finds the links, and `machine/app/reply_place.py` says in a run's start that its reply belongs in the Intercom conversation) and `machine/app/status.py` (`StatusApp`: the
  status action with `needs_you`, `compact_status`, `sign_in_help` and `agent_work_status`), App methods for feedback
  prompts, profile steps, digest and notify, gbrain, skills and support: into FeedbackApp, ProfileApp,
  NotificationsApp, GBrainApp, SkillsApp and SupportApp, Browser and sign-in App methods into BrowserApp;
  first-profile, share-history and orgs backfill steps into ProfileApp; skills sign-in, notify views and prompt
  receipts into SkillsApp, NotificationsApp and FeedbackApp, Settings views (hours, locale, setup hints, agents,
  account, security, learnings, activity) into SettingsActionsApp; voice warm-up into VoiceApp; model usage workers
  into ModelPacingApp; retention, embedding, enrichment, Help topics and error report workers and Google contact
  photos into new WorkersApp (machine/app/workers.py), Approved-action workers, merge effects, Undo and stale-run
  stops into new ActionRunsApp (machine/app/action_runs.py); style, expire, thread snooze and config-follow steps into
  WorkersApp; doc runs into DocsApp; gbrain_save into GBrainApp; task import, handoff email and import checks into
  CardActionsApp; bug_offer into SupportApp, Each account's collector, its lock and waits, connector sync and
  action-only ability checks into new SyncApp (machine/app/sync.py); sync_source, sync_slack and Slack title naming
  stay in assistant.py (they write the sealed events table), Slack title naming (name_slack_titles) into EventsStore
  as a Store method, so the code that calls it can leave assistant.py without another writer of the sealed events
  table, sync_source, sync_slack, remember_slack_names, sync_retrying and sync_soon into SyncApp (after
  name_slack_titles became a Store method), The owner's email (Gmail message and source email, attachments, mailbox
  lookups, own addresses, handoffs by email and task pages) into new MailApp (machine/app/mail.py); WhatsApp source
  and photo event into SyncApp; calendar_write into MeetingWritesApp, New to-dos (new_card, agent_card with its
  message, background and chat helpers, is_work) into new NewCardsApp (machine/app/new_cards.py); review evidence
  paging and the first-cards report into machine/app/review.py; split_notes_text into ReviewApp; short_window into
  ModelPacingApp; activity_report, active_work and weekly_recap next to their features, ai_card's events insert into
  EventsStore as a Store method (add_ai_request), so ai_card can leave assistant.py without another writer of the
  sealed events table, ai_card into NewCardsApp (after its events insert became EventsStore.add_ai_request), stop_all
  and message protection into `WorkersApp`; `serve` and `packed_page` into the new `ServeApp`
  (`machine/app/serve.py`), `dictation_openai` into `VoiceApp`, its script path from `machine.config.ROOT`, the mail
  attachment methods (`mail_attachment`, `gmail_attachments`, `outlook_attachments`, `share_files`) into `MailApp`,
  `still_needed_step` into `RecapApp`, calling `FirstLookStore.still_needed_ask`, adding a source from the dashboard
  (`connect_action`, `connect_run`, `connect_view`, `team_domains`, `connect_form`, `same_signin` and the sign-in
  pages) into the new `ConnectApp` (`machine/app/connect.py`), the dispatcher's card, source and learning branches
  into `ACTIONS` handlers (`card_owner_action` in `CardActionsApp`, `connect_owner_action` in `ConnectApp`,
  `learnings_action` in `SettingsActionsApp`), and the rest of them: `events_action` (events, related, begin_analysis)
  in `ReviewApp`, `mail_attachment_action` and `task_page_action` in `MailApp`, `client_error_action` in `ServeApp`,
  `bug_offer_action` in `SupportApp`; only the Fleet and Family prefix route stays in `App.action`.
  Then `Store`, `APP_MIXINS` and `App` themselves into `machine/main.py`; `assistant.py` keeps `main()` and re-exports them.
- **Dashboard code:** in its area's part in `dashboard/` (`<area>-<what>.js`: shell, todos, settings, graph, calendar,
  routines, connections, help, events, new, fleet), next to the functions it works with, never at the end of the script. The
  page's core is in the `shell-*` parts too: locale and error reports (`shell-core.js`), network and outbox, `render()`
  and `refresh()`, `toast()` and the start (`shell-start.js`), the i18n script's body (`shell-i18n.js`).
  What the AI apps (`apps/`, `machine/ai/apps.py`) share with the page lives in `*-kit*` parts the apps include as they are:
  the `html` helper (`shell-kit-html.js`), `t()` and its plurals (`shell-kit-i18n.js`), the to-do status words and tones
  (`todos-kit.js`). They use nothing else of the page.
  Which to-dos stand in For you and in which order is `todos-for-you.js`: plain rules on the status, no page, so
  another program can run the same file.
  `dashboard.html` itself holds the head (with its small theme script, which runs before paint), the page's
  elements that wrap the parts, and the include lines in order: what the page is made of, at a glance. A new top-level
  statement goes in a part only whole (each part parses on its own). Parts run in the page's order, as they were in
  the one file, so a part may use what an earlier one declares. New UI strings go in `i18n/en.json`; the daily translator writes the other catalogs.
  HTML email displays in a sandboxed frame (`events-email-frame.js`). The `mailhtml` part detects HTML saved as text.
  The separate `mailfit` part folds quoted history and makes wide tables scroll without blocking the first display.
  `threadend` follows new messages in an open thread.
- **Dashboard styles and markup:** the same way, in parts: a stylesheet part `dashboard/<area>-<what>.css` fills a
  line `/*@include dashboard/<name>.css*/` inside the page's `<style>`, a markup part `dashboard/<area>-<what>.html` a
  line `<!--@include dashboard/<name>.html-->` in the markup (`base` is the area of the shared design layer). A
  stylesheet part is whole rules and the parts follow each other in the page's order, so the cascade is the one of the
  whole sheet: a rule that overrides another comes after it, in the same part or a later one. A markup part is whole
  elements. `tests/test_dashboard_parts.py` checks both, and that each include line is in its place. The markup is in
  parts by area (`shell-head.html` the icons and manifest links, `shell-head-links.html` the header's Update ready, Browser, Help and Settings, `shell-update.html` the Update ready button, `shell-sidebar.html`, `shell-banners.html` the notices over the page, `shell-main.html`, `shell-browser.html`, `settings-panels.html`, the dialogs); a new element goes in
  its area's part. The stylesheet
  is in parts already, in the page's order (`base-tokens.css` with the shared design tokens first); some runs still mix
  areas, as the sheet grew: a new rule goes in its area's part, after any rule it overrides.
  The reply composer loads its attachment tray and drop cue on demand (`replyattach` and `replytransfer`). The reply
  tray's remove button spacing lives with the tray in `events-reply-attach.css`; the shared chips live in `todos-talk.css`.
- **One to-do on its own**: `?compact=1#card=<id>` shows only that to-do, for a small window another app frames (300 px
  and up; `GET api/session` answers `"compact": 1` where it's there). It is the dashboard's own card, chat and dialogs
  with the page around them left out: `dashboard/todos-compact.js` and `.css`, a lazy part no other page fetches. Never
  in a frame. What leads out of the to-do is a new window with the whole dashboard's address, Escape is the app's when
  nothing is open, and the page's title is `<state>: <title>`, never translated: open, done, snoozed, gone, offline or
  signed-out.
- **Reading the dashboard's source** (a test, a script): through `dashboard_parts.assemble()` in Python or
  `dashboardPage()` from `tests/dashboard-page.mjs` in Node, never `dashboard.html` itself. Only the assembled source
  has all the parts inline. `scripts/split_dashboard.py readers` rewrites a test that still reads the file directly.
  The script's parts are edited by hand; `scripts/split_dashboard.py split-css` and `split-html` cut the stylesheet
  and markup into parts at named anchors, and `verify origin/main` proves the assembled page is byte for byte main's.
- **Serving the dashboard:** `dashboard_files()` in `machine/web/serving.py` calls `dashboard_parts.assemble_split()`.
  The main script and each lazy bundle are named by their contents and negotiate compression regardless of size.
  Comments never reach a browser: `machine/web/comments.py` takes them out of the page, its scripts and styles, the
  service worker and the AI apps (license notices stay), keeps every line on its number, and sends a file it isn't sure
  of as it was. A new file a browser loads goes through it too; `tests/test_served_comments.mjs` checks what is served.
  The raw `dashboard/` parts are never served. Recovery stays inline so it can offer Try again if the main script
  fails to load, and retry when the device comes back online or the page is visible again.
- **First load:** keep the Messages page's route and the shared message openers in `events-open.js`; load its results
  in `events-list.js` on demand. Snooze and Send later share the picker in `todos-snooze.js`. The full-size photo
  dialog in `events-photo-zoom.js` loads on a thumbnail tap; the thumbnails can draw without it. The message
  viewer and Conversation info share the link and media helpers in `events-message-media.js`, fetched in
  parallel with `msgview` by `lazyPart`.
- **A big page or script** is split before it nears 450 KiB: Aikido skips big files (some just over 500 KiB already
  go unscanned), so a bigger one ships unchecked (see the size rule below).
- **Markup in the dashboard:** build elements with `make()`, or write markup with ``html`...` `` and put it in the page
  with `setHTML(el, h)`. In ``html`` `` every `${}` is escaped unless it is itself an ``html`` `` result (or `raw()` of
  a vetted constant), so no `esc()` call can be forgotten; `setHTML` takes nothing else. An ``html`` `` result that is
  joined, added to a string or passed to `t()` is text again, and its tags show on screen: put the array in ``html`` ``
  (``${parts.map((x,i)=>html`${i?' · ':''}${x}`)}``), and use `htmlT()` for a sentence with markup in it. Older renderers that build
  strings with `esc()` move to ``html`` `` one at a time.

## The rules and their checks

Run them with `python3 scripts/test.py test_architecture.py test_message_seal.py test_dashboard_parts.py
test_app_mixins.py` (they run in CI with every suite).

| rule | check |
|---|---|
| Each module defines or imports every global name it uses. A function moved without its import fails here, not with a `NameError` at runtime. Covers every `*.py`, subfolders and tests included. | `tests/test_architecture.py` |
| No module loads `assistant.py`. The service runs it as `__main__`, so an import elsewhere makes a second copy with its own `Store` and globals. The entry points that do so today are listed in `LOADS_ASSISTANT`; tests may. Only `machine/main.py` composes the `*_app.py` modules and those moved into `machine/app/` (`APP_PARTS`; `assistant.py` re-exports them). | `tests/test_architecture.py` |
| `assistant.py` is frozen: `main()` and the names it hands out to code and tests that still read them through it. No new def, class or assignment goes in (`ASSISTANT_OWN`), and the count of names it binds (`ASSISTANT_NAMES`) may only come down: import a name from its own module instead, and lower the count when one goes. | `tests/test_architecture.py` |
| Each table is created by one module, its owner (today's few shared ones are in `SHARED_SCHEMA`). | `tests/test_architecture.py` |
| Only the owner writes a table. Today's other writers are listed in `OTHER_WRITERS`. That list may only shrink: a new writer fails with the owner's name, and an entry that no longer writes fails until it's removed. | `tests/test_architecture.py` |
| Every text column of the database is sealed (`message_seal.DERIVED`) or in `tests/plain_columns.py`: a code, or words that stay plain with the reason. Words written to a code column fail the suites `scripts/test.py` runs guarded (`PLAIN_CHECKED`). | `tests/test_message_seal.py` |
| Only the Store and App (`machine/main.py`, `machine/store/*`) write `events`, the sealed table (and the sandbox's fixture loader, through the sealed connection). Covers subfolders. | `tests/test_message_seal.py` |
| Nothing reads `dashboard.html` itself; every part in `dashboard/` is included once, its include line is in its place (a script, the stylesheet, the markup), and it is whole (statements that parse on their own, whole rules, whole elements); the service serves the assembled page; Python and Node assemble the same page. | `tests/test_dashboard_parts.py` |
| No ``html`` `` result of the dashboard is used as plain text (joined, added to a string, in an attribute, through `t()`), where its tags would show on screen, and no escaped text is escaped twice. | `tests/test_html_flow.mjs` |
| A script of the dashboard uses only names that are there when it runs: its own, the main script's, and those of a part loaded later that the code makes sure is in (`lazyRun`, `lazyOpen` for a dialog, `lazyPart`, `lazyIn`) or `dashboard_parts.LAZY_WITH` says always is. | `tests/test_lazy_names.mjs` |
| Every CSS custom property the dashboard or the app's own screens use is defined there: in a stylesheet, an inline style or a script. A name nothing defines takes its fixed fallback color, which follows no theme. | `tests/test_css_tokens.py` |
| No action is mapped by two mixins, no member is defined in two of them or in both `App` and a mixin, every handler is a method, every name in `OWNER_ACTIONS` or `DASHBOARD_ACTIONS` reaches a mixin's handler or a branch of `App.action`, no branch of `App.action` names an action a mixin maps (it would never run), and every action the dashboard sends is in `DASHBOARD_ACTIONS` and has a handler. Each routine template runs keys no other one runs, names a to-do kind the registry has, maps its actions to its own methods and hides no App member. | `tests/test_app_mixins.py` |
| Code in `machine/` imports only from its own layer or the ones below it, and any root module, never with `import *`; `machine/__init__.py` imports nothing. Each area declares its layer, `LAYER = <n>` at the top of its module or its package's `__init__.py`, from 0 (leaves such as `owner_error` and `todo_states`) up to 4 (`app`, `main`); a new area declares it in the pull request that adds it. `python3 tests/test_architecture.py --layers` prints them. | `tests/test_architecture.py` |
| Python files (tests aside) stay under 2,500 lines and 450 KiB. A bigger module is hard to review, and Aikido's scan skips it. `PY_OVER_BUDGET` lists today's bigger files with ceilings that only come down: a file that grows past its ceiling fails, one that shrinks well under it fails until the ceiling is lowered, and one back within the budget fails until its entry is removed. | `tests/test_architecture.py` |
| To-do statuses come from `machine/todo_states.py`: two or more of them spelled out elsewhere, as a tuple, list or set or as an SQL `IN` list, fail; so does a list of them in the dashboard's scripts, which read the groups the page carries (`TODO.CLOSED`, from `dashboard_parts.kinds_json`). Name a group from it, or add one there with its reason when a module means something else. | `tests/test_architecture.py` |
| A to-do's status changes only through `machine/store/todo_moves.transition()`, which checks the move against `todo_states.MOVES` and keeps it in the to-do's history: a raw `UPDATE suggestions SET status=` anywhere else in the app fails. The writer sets its other columns in its own UPDATE, then moves it. | `tests/test_todo_moves.py` |
| Services (`gmail`, `slack`, `web_page`) come from `machine/services.py` (a leaf: each service's names, group, sign-in, transports and video links), whose dashboard fields the page carries as JSON (`SERVICE_ROWS`). A new hand-written list or map of four or more of them, in Python or the dashboard's scripts, fails; `SERVICE_LISTS` counts today's per file, and those counts only come down. | `tests/test_services.py` |
| Kinds of event (`slack.message`) and of message a to-do sends (`email`, `slack`) come from `machine/kinds.py` (a leaf: each kind's service, name, view, family, timeline group and mark), which the page also carries as JSON (`<script id="source-kinds">`). A new hand-written list of them (two or more event kinds, or three or more send kinds with `email` or `doc_reply`, in a tuple, list, set, dict's keys, SQL `IN` list, or a dashboard array or object) fails; `KIND_LISTS` counts today's per file, and those counts only come down. | `tests/test_kinds.py` |
| Every dashboard area in `scripts/i18n_extract.py` resolves. | `tests/test_architecture.py`, `python3 scripts/i18n_extract.py --area <name>` |
| Shipped `.html`, `.css`, `.js` and `.mjs` files stay under 450 KiB. Aikido's code scan skips big files (some just over 500 KiB already go unscanned), so a bigger one ships unchecked, and splitting it later turns up its findings all at once. The dashboard's source has smaller budgets: `dashboard.html` 24 KB, each part in `dashboard/` 160 KB (`.js`), 64 KB (`.css`) or 32 KB (`.html`); a part over its budget is split into another `<area>-<what>` part next to it. `OVER_BUDGET` lists today's bigger files with a ceiling that may only come down. The page's first load (the page and its main script, without the parts that load when first needed, `dashboard_parts.LAZY`) and each of those groups stay under their budgets in `dashboard/budgets.json`, raised only on purpose. Sizes count gzip of the text without its whole-line `//` and `/* */` comments, so comments cost nothing; the budgets sit about 3% over the size when they were set. A new page, panel or dialog goes in a part that loads when first needed, not in the first load. | `tests/test_architecture.py` |

The table checks read the SQL in each module's strings. A statement whose table name is computed
(`f'DELETE FROM {table}'`) isn't seen, so keep table names literal in new code.

## Moving code out of assistant.py

- Move code as is, one domain per pull request, with no other change in it.
- Keep names that other code or tests use from `assistant` available there until those callers move.
- When the move takes a table's writes along, update `OTHER_WRITERS` in the same pull request.
- Move with `scripts/move_code.py`, so a rebase is a rerun of the script on the newer `assistant.py`, not a merge by
  hand. `move_code.py --export assistant.py machine/text.py message_body QUOTED_MARK` moves top-level functions,
  classes and constants, text unchanged, to the end of the target, and imports them back in `assistant.py` (one name
  per line, sorted). `move_code.py assistant.py machine/app/<domain>.py:<Class> App.<member> ...` moves App methods and class
  attributes to the end of a mixin's class. Each item goes with the comment lines above it; the script checks the text
  is the same. Then add the imports `tests/test_architecture.py` says the moved code lacks. Code that uses a helper
  defined in `assistant.py` stays until that helper has a module of its own.
- `assistant.py` is within the general Python budget and out of `PY_OVER_BUDGET`; keep it there.
- When the moved code is named by file elsewhere (`scripts/help_check.py` `FEATURES`, `scripts/i18n_extract.py`
  `SERVER_TEXT`, a test that reads source text), point that at the new file in the same pull request.
- Tests patch names on `assistant` with `seams.patch_everywhere` (tests/seams.py), never plain `patch.object`: it
  also patches every module of the app that binds the same object, so code moved out of `assistant.py` sees the
  patch too. tests/test_seams.py fails on a plain patch or assignment; methods go through the class
  (`patch.object(a.App, ...)`).
- Tests import names from their own modules (`machine.main.Store`, `sources.SourceError`), not through `assistant.py`,
  and patch them where the code looks them up. The shared test helpers (test_assistant, test_connectors, test_graph,
  test_intercom_replies, test_ux) do so too, so importing one doesn't run `assistant.py`; they still hand it out as `a`
  (test_assistant: `assistant`), loaded on first use (tests/assistant_on_use.py), to the tests not yet converted.
- Only the entry points in `LOADS_ASSISTANT` load `assistant.py`. `onboarding.assistant()` hands setup what it reads
  from the rest of the app (`onboarding._Reads`), each name looked up in its own module at every use, so a test's
  `patch_everywhere` on that module reaches setup too; a test may still patch `onboarding.assistant` (as
  `test_connectors.FOR_ONBOARDING`).
- **Prefer plain modules to mixins.** A mixin still reaches into `App` (`self.store`, `self.config`, other mixins), so
  it moves code without separating it. New domain code goes to a flat module of plain functions that take `db`,
  `config` and the values they need as arguments (`notify.py`, `machine/people/follow_ups.py`); `App` keeps a thin method that
  passes them in. The mixins above stay until their code moves that way.
  Store mixins go the same way: a method that needs nothing of the Store becomes a function of `db` in its module
  (`card_channels(db, suggestion_id)` in `machine/store/voices.py`), and the Store keeps a thin method that passes
  `db` in, so callers and tests that patch `Store` are unchanged. A `@staticmethod` already is one: it moves out as is
  and the class keeps `name = staticmethod(name)` (`fact_state` in `machine/store/facts.py`).
- **Shared helpers** go to plain modules of plain functions that take what they need as arguments (`timeutil.py`,
  `models.py`, `machine/sources/reading.py`), never a mixin. `assistant.py` imports their names, so its own code and the
  tests that patch them on `assistant` keep working; state such as the zone or the hours lives in the helper module, so
  a test patches it there (`patch.object(timeutil, 'LOCAL_TZ', ...)`, `patch.dict(timeutil.WORK_HOURS, ...)`). When
  one helper calls another in the same module (`models.has_model` calls `model_ready`), a test that wants the patch
  seen there patches the helper module too.
- **A table's writes** go to its owner module as functions that take `db` (`notify.digest_claim`,
  `follow_ups.add_card`); the caller keeps its transaction. Then remove the caller from `OTHER_WRITERS`.
