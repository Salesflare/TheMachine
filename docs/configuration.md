# Configuration

[Documentation index](../README.md). Current reference; dated repair evidence lives in [History](history.md).

<a id="configuration"></a>
## Top-level keys

`config.json` is plain JSON; paths should be absolute (the installer expands `~`). Restart the service after changes. Top-level keys:

| Key | Default | Meaning |
|---|---|---|
| `owner_name` | none | Your name: the greeting and the digests use your first name, and the email drafts made for you sign with your name. A page to pick a time names you by it too. Without it, The Machine takes the `- Name:` line of your `USER.md`, else the name in its title (`# USER.md - About Sam`), and for the greeting the name your own work mailbox sends under. A company or a mailbox's name ("info") is never used |
| `owner_emails`, `not_owner_emails` | `[]` | Addresses that are always yours, and ones that never are. The Machine also finds your own addresses itself ([Your addresses](intelligence.md#your-addresses)); these override it |
| `timezone` | `Europe/Amsterdam` (the installer sets this computer's) | IANA zone for your work hours, digests, snoozes and recaps (Settings, Notifications, Work hours on the dashboard, or `assistant hours --timezone`) |
| `telegram_owner` | empty | Your Telegram chat ID; the only chat that gets to-dos and whose taps count. Empty: Telegram off, to-dos go to the dashboard app's notifications |
| `telegram_account` | `default` | The OpenClaw Telegram account (bot) that sends to-dos, when you run several; the installer sets it |
| `telegram_direct` | `false` | While OpenClaw is off on this Machine (or lean), talk to the same Telegram bot directly: to-dos, their buttons and your replies keep working there. Chatting with your assistant happens on the dashboard then. It does nothing while OpenClaw runs, since a bot has one reader at a time, and needs the bot's token as text or a file in `openclaw.json`. Not needed with a bot of The Machine's own (Settings, Notifications, Telegram): its token is in `telegram-bot.key` beside the database, not in config.json, and it works whatever OpenClaw does |
| `telegram_shared` | `true` | [The Machine's own Telegram bot, the same one for everybody](help/telegram.md#connect-it), on a hosted or paired Machine for which the Network has it open. Connect in Settings, Notifications then gives a link that works once, for 10 minutes. The bot's token is never here: messages go through The Machine Network (`machine/app/telegram_shared.py`), and the same rules hold as for a bot of your own. Where the Network doesn’t have it open, or without an account, nothing shows and a bot of your own works as before. `false` takes Connect away: disconnect first if it is connected |
| `tailscale_owner` | none (required) | The Tailscale login allowed to open the dashboard |
| `dashboard_host` | none (required) | Host name the dashboard answers on, with `:port` if not 443 (the installer uses `<machine>.ts.net:8443`) |
| `dashboard_path` | `/` | Path the dashboard is served under on `dashboard_host` (`/assistant/` with Tailscale Serve `--set-path`) |
| `dashboard_aliases`, `dashboard_alias_path` | `[]`, `/assistant/` | Extra host names and their path |
| `dashboard_serve_heal` | `true` | `false`: the service never puts the dashboard's :8443 tailscale serve entry back ([operations](operations.md)) |
| `port` | `8787` | Local API and dashboard port on 127.0.0.1 |
| `database` | none | SQLite file; tokens and keys sit next to it |
| `message_protection` | `true` | Encrypts message contents in the database; `false` opens them again ([below](#message-protection)) |
| `credentials` | none | Name → file path of each secret: `api-token`, `owner-token`, `gog-password`, `google-broker` and `microsoft-broker` (with a broker), and one per source credential. systemd `LoadCredential` with the same names takes precedence |
| `app_dir` | `~/.openclaw/workspace/tools/personal-assistant` | This checkout; the plugin reads `AGENTS.md`/`PREPARATION.md` here and protects it from edits |
| `fix_dir` | `~/.cache/the-machine/fixes` | Where Do it clones The Machine to fix it ([The Machine fixes itself](usage.md#the-machine-fixes-itself)) |
| `self_test`, `self_test_seconds`, `self_fix_push` | `scripts/test.py`, `1200`, `true` | The test command Merge now runs in the fix (a list), its time limit, and whether a merged fix is pushed |
| `self_fix_auto`, `self_fix_auto_push` | `true`, `false` | Small proven fixes to its own errors [merge by themselves](usage.md#the-machine-fixes-itself), with Undo merge for 24 hours; whether those are also pushed upstream |
| `keep_experience` | `true` | Keep how work was done for good: Do it tool calls, what learning and profile runs read, which memory each prompt read, the first pass's verdicts, and The Machine's own record of each run (`own_transcript`), with each version of USER.md and MEMORY.md ([Notes files keep their history](intelligence.md#notes-files-keep-their-history): only Delete permanently reaches those, and it leaves the files themselves as they are) and of the result files a Do it run links ([Result files kept as records](intelligence.md#result-files-kept-as-records)). `false`: no new versions of those files; the rest go after 90, 90, 60, 30 and 60 days as before. Every security level keeps them the same, Careful too. Delete permanently, Work Fleet removal and exclusions still delete what is about what they remove ([Retention](operations.md#retention-and-local-copies)) |
| `compact_experience` | `true` | With message contents protected, Do it tool calls older than 90 days on a closed to-do are compressed before sealing, and an old run's inputs are packed into one row, a little each night. Lossless: readers, deletes and export read both forms. `false`: each night expands them again ([Retention](operations.md#retention-and-local-copies)) |
| `entity_ids` | `false` | A permanent id for each person and organization, kept through every rebuild of the Graph, with a log of each join and split, also next to the name on promises, notes, to-dos and a record's history, and a to-do's project by its id ([Permanent ids](intelligence.md#permanent-ids)). Nothing reads it yet. Turning it off again stops the writing and keeps the rows; Delete permanently and Work Fleet removal reach them either way |
| `journal_scrub` | `true` | Keys, tokens, passwords, one-time codes and the signature of temporary signed links are replaced with `[redacted:secret]`, `[redacted:code]` or `[redacted:signature]` (also 4 to 8 digits typed in a page by the browser, as nothing there says whether they are a code) as Do it tool calls, what runs read and the turns of The Machine's own record of a run are stored; the rest is kept as written. `false`: stored as written. It doesn't cover the working copy The Machine's own engine keeps of a to-do's session (sealed, and deleted 30 days after its last turn once the to-do is closed): that always loses keys, tokens, passwords and one-time codes, and always keeps links whole. Rows from before stay as they are; `assistant journal-scan` counts what they hold ([Retention](operations.md#retention-and-local-copies)) |
| `left_accounts` | none | Written by The Machine: the accounts you disconnected, each with its id, service, who it is there (address, workspace, user) and Work or Personal marking (no secret, no message), so leaving a Work Fleet later can tell whose history it is ([Leaving a Work Fleet](fleet.md)), and the same account connected again gets its id back: it reads on from where it was, and nothing comes in twice |
| `keep_own_lessons` | `true` | Leaving a Work Fleet: the few lessons that are only about how you work and name nothing of the company wait 7 days for you to keep or remove, their source deleted either way; unsure, deleted. `false`: everything learned from that work is deleted ([Leaving a Work Fleet](fleet.md#lessons-about-how-you-work)) |
| `own_transcript` | `true` | The Machine keeps its own record of each AI run in its database: the run, each model try (what was asked, and what ran when the runtime says so, else `unknown`), what the prompt was given, and for a to-do the conversation: the start message, your chat messages, the replies and a run's steps. Hidden model reasoning is never stored. A to-do's chat reads its ended runs from it (`own_transcript_reads`). `false`: nothing is written ([what is kept](intelligence.md#the-machines-own-record-of-a-run)) |
| `own_transcript_reads` | `true` | A to-do's chat reads its ended runs from that record instead of OpenClaw's session, so it loads with the Gateway gone. A run from before its steps were kept reads them from the session while the Gateway answers. A running run still reads the session. `false`: the session, as before. Needs `own_transcript` |
| `computer_logs` | `true` | Linux with systemd: read the computer's own logs for real problems and bring each as a to-do ([The computer's own logs](usage.md#the-computers-own-logs)) |
| `desktop_record_windows` | `false` | Let the Windows desktop app offer and start meeting recordings during the pilot. A change works without a restart |
| `desktop_record_mac` | `false` | Let either Mac desktop build offer and start meeting recordings during the pilot. Requires macOS 14.4 or later. A change works without a restart |
| `wear_listen_all_day` | `false` | Experiment, for the owner only and never offered: `true` lets the Wear OS watch app [listen all day](help/wear-os.md#listen-all-day). The watch keeps only voice and sends each piece of talk through the phone; pieces close together are kept as one conversation, quietly, with only real follow-ups becoming to-dos. Off, the watch doesn't offer it and the Machine refuses those pieces. Restart after changing it |
| `listen_richer_notes` | `false` | Experiment on top of `wear_listen_all_day`, for the owner only: richer [Listen all day](help/wear-os.md#listen-all-day) notes. A piece joins only a meeting the owner is going to (not declined, not a colleague's on a shared calendar, not a focus block); a meeting app's own transcript comes first for that meeting's notes, written once it is over; a conversation outside a meeting gets a short title from its notes |
| `listen_voice_labels` | `false` | Experiment on top of `wear_listen_all_day`, for the owner only: [Listen all day](help/wear-os.md#listen-all-day) transcripts and notes say who said what. The owner's turns are "You", told apart by a voice profile learned only from their own Voice input clips; other voices are "Speaker 2" and on. All of it runs on the Machine ([Voice labels](voice.md#voice-labels-listen-all-day)). Restart after changing it |
| `gateway_restart` | `true` | Whether `./install.sh` may restart the OpenClaw Gateway when it does not take a changed bridge live or can no longer run models after the swap. `false`: it never does, and ends with the command for you to run ([Install](operations.md)) |
| `auto_update` | `true` | Installs from git (Linux, Windows through WSL2, macOS): install each new signed release nightly when nothing runs ([Update and rollback](operations.md#update-and-rollback)). Off also stops the to-do about a failed or late update. Rerun `./install.sh` after changing it |
| `openclaw_update_keep_days` | `7` | How long the copies an OpenClaw update or going back left stay once it ended, verified (`~/.local/share/openclaw-before-update`, the package's copy beside it, the live set put aside); the nightly pass removes them after, and going back to the OpenClaw from before goes with them ([Update and rollback](operations.md#update-and-rollback)) |
| `openclaw`, `node` | `openclaw` / next to it | CLI paths for the Node helpers |
| `status_service` | `true` | Status checks on a running review or preparation, and Do it starts, go through one long-lived Node helper, not a new process each. `false`: a new process each, as before ([Operations](operations.md#operations)) |
| `openclaw_package_dir` | `<node prefix>/lib/node_modules/openclaw` | Installed OpenClaw package (Gateway SDK) |
| `own_loop_first` | `false` | On a self-hosted Machine without `own_loop` in config.json: The Machine's own engine does all kinds of work, in the browser too, and OpenClaw does what it can't. It is how that becomes the default, a few Machines first. A model none of us checked is [tested once by itself](models.md#which-providers-run-in-our-own-engine), on your key or plan. A change works without a restart |
| `own_loop` | `false`, or as `own_loop_first` says | `true`: The Machine's own engine does the work instead of OpenClaw, for the kinds of runs that were moved over and only with [the providers that were checked](models.md#which-providers-run-in-our-own-engine) |
| `openclaw_off` | `false` | `true`: this Machine works without OpenClaw: its Gateway is stopped and the app starts no `openclaw` command. Don't set it by hand: `assistant openclaw off` checks first what still needs OpenClaw, and `assistant openclaw back` undoes it ([Operations](operations.md#without-openclaw)). `"lean"`: the Gateway keeps running for the ChatGPT sign-in alone (`assistant openclaw lean`). `"unused"`: OpenClaw keeps running for you alone, and The Machine does nothing with it (`assistant openclaw unused`). `"never"`: this Machine was installed on a computer without OpenClaw: its AI and keys are in `~/.local/share/personal-assistant/ai/` (`assistant ai`), its workspace is `~/.the-machine/workspace` |
| `ai_settings` | not set | The file with The Machine's own choice of AI on a computer where it was installed with OpenClaw, once `assistant openclaw unused` took that over, or on a hosted one that works without OpenClaw, once its owner connected another AI. The model and its keys are read from there and no longer from `openclaw.json`. Don't set it by hand ([Operations](operations.md#without-openclaw)) |
| `openclaw_want` | not set | Written on a hosted Machine that is told to work without OpenClaw: `"off"` or `"lean"`; `"unused"` on your own shows the tool sign-ins before the switch (`assistant openclaw sign-ins`). The Machine goes as far that way as its AI allows and brings OpenClaw back by itself when its own engine can’t use the AI you chose; `openclaw_off` says how it is now. Don't set it by hand ([Operations](operations.md#without-openclaw)) |
| `tool_server_names` | not set | What you call the account behind a tool server, by its name in `mcp.servers`: `{"crm-extra-1": "Acme’s CRM"}`. Shown under Connections, Sign-ins, and told to a to-do that looks for a tool |
| `engine` | the one installed with this release, else `engine/target/release/the-machine-engine` | The Machine's own engine program (used only for the kinds of runs switched over to it) |
| `openclaw_state`, `agent_db` | OpenClaw defaults | OpenClaw state and agent transcript databases (read-only: Telegram receipts, progress steps) |
| `gog`, `wacli` | `gog`, `wacli` | Binaries for Google and WhatsApp |
| `google_broker` | none | `url` of a Google token broker, for accounts with `"transport": "broker"` (below). Their refresh tokens stay on this machine, in `mail-grants.json` next to the database, sealed with the message key ([Sources](sources.md#sources)). Disconnecting forgets it here and never revokes it at Google: the hosting client is shared, and Google ends the grant for every Machine of that address when one token is revoked. `revocations.json` keeps a receipt per disconnect (no token) for Connections. On a self-hosted Machine, a sign-in no connection uses any more (a stop between saving a Disconnect and forgetting it) is forgotten a minute after the next start, then every 6 hours; never one kept in the last hour |
| `microsoft_broker` | none | `url` of a Microsoft token broker, for Outlook accounts with `"transport": "broker"` |
| `zoom_broker` | none | `url` of a Zoom token broker, for Zoom accounts (meeting notes, [sources](sources.md)) |
| `stripe_broker` | none | `url` of a Stripe token broker, for Stripe accounts signed in with Sign in with Stripe ([sources](sources.md)) |
| `slack_broker` | none | `url` of a Slack token broker, for Slack accounts signed in with Sign in with Slack ([sources](sources.md)) |
| `google_meet_broker` | none | `url` of a Google Meet token broker, for Google Meet accounts ([sources](sources.md)) |
| `google_tasks_broker` | none | `url` of a Google Tasks token broker, for Google Tasks accounts ([sources](sources.md)) |
| `search_console_broker` | none | `url` of a Google Search Console token broker, for Search Console accounts ([sources](sources.md)) |
| `google_docs_broker` | none | `url` of a Google Docs token broker, for Google Docs signed in on their own (a hosted Machine's Connect Google Docs, [sources](sources.md#docs)) |
| `salesforce_broker` | none | `url` of a Salesforce token broker, for Salesforce accounts (a hosted Machine's Connect Salesforce, [sources](sources.md#salesforce)) |
| `signal_cli` | the pinned signal-cli | Path of a signal-cli of your own for [Signal chats](sources.md#signal-chats) instead of the pinned one |
| `zoom_transcripts` | `true` | Also store Zoom transcripts, next to the summaries |
| `microsoft_graph` | none | `client_id` and `tenant` (`common`) of your own Entra app, for Outlook accounts with `"transport": "graph"` |
| `salesflare_server` | none | `api_base` and `app_base` a new Salesflare account starts on instead of Salesflare's own (a hosted machine's control plane sets it for a team on staging). Only https addresses on salesflare.com subdomains count. An address typed when a key is rejected must be https too |
| `heartbeat_job_id` | `""` | Optional OpenClaw cron job ID of your main heartbeat, for its health line |
| `manage_url` | `""` | Optional https page where this install is set up (a hosted machine); the dashboard's Settings, **Account** tab reads the account there and opens its pages, and Add a connection links to it |
| `needs_you_file` | unset | Optional JSON list of `{id, text, url, action}` notes from a hosting layer; the dashboard shows them under Needs you, with sources that are not fully set up and connections that need signing in again |
| `browser_url` | unset | Optional page that shows the assistant's browser (a hosted machine's viewer, or `./install.sh --browser-viewer`'s); a to-do waiting on the browser links to it |
| `browser_cdp_url` | `http://127.0.0.1:9222` | That browser's DevTools address on this machine. **Open the browser** brings a task's tab to the front through it, and a Preparing to-do uses it for a live look at its tab. [LinkedIn inbox replies](sources.md#linkedin) use the local managed OpenClaw profile's address by default. When this setting is present, it must match that profile for replies to use the direct route. While OpenClaw is off and The Machine starts that browser itself, it stays open when this is its address, and closes after each use otherwise. |
| `browser_control` | `true` | Lets The Machine for Chrome browse for the browser tool in the owner's own Chrome, in its own tabs (see [Browser history](help/browser.md)); `false` keeps the switch below off |
| `browser_control_port` | `9230` | The switch's DevTools address on `127.0.0.1` the browser tool connects to: the owner's Chrome through the extension when it may, else the Machine's own browser |
| `browser_control_cdp_port` | `9222` | The Machine's own browser's DevTools port the switch falls back to |
| `fast_browser` | `true` | Do it hands the browser work on a tab it opened (searching a site, reading and comparing pages, filling in a form, a wizard) to a fast step model of its own sign-in, through the bridge's `assistant_browser_step` (`openclaw-plugin/fast-browser.ts`): GPT-6.2 Sol at low effort on a ChatGPT sign-in or key, GPT-6.1 Terra on Included AI, else GPT-6 Luna when the model allowlist leaves those out. A Claude sign-in has no step model, so Do it drives every step itself, as with `false`. It uses the browser tool's own snapshot and actions on that tab, opens no address but the links that page shows (up to 5 side by side, in tabs it closes again and the Gateway counts among the run's own), presses Enter only where that just searches, with words from its task, never types a password or code, and hands back before a click that may send, pay, publish, delete or accept, or a link whose address does; Do it checks the page and does the rest itself. What it read comes back as notes with the page each stood on (no address when no single page carries it); a note with a number no page it read shows is refused. **Stop** ends a step within a second. After a click that may change the page, it reads the page again once it changed and shows no sign of loading (a progress bar, a busy region, a short status line ending in an ellipsis), at most 1.5 s on. Each step returns, and logs, where its time went ([Fast browser speed](development.md#fast-browser-speed)) |
| `browser_prepare` | `true` | **Use it to prepare to-dos**, under Browser history in **Connections**. Only applies after a paired browser accepts the updated privacy notice. Turning it off takes effect on the next preparation attempt and does not turn off sharing. |
| `browser_vnc` | unset | Optional VNC server showing this computer's screen, as a unix socket path or a `127.0.0.1:port`; the dashboard then shows that screen live at `/browser` (see [browser setup](sources.md)) |
| `browser_novnc` | `~/.local/share/machine-browser/web` | The noVNC files the dashboard serves for `browser_vnc` (`python3 browser_viewer.py web DIR [NOVNC]` builds them) |
| `browser_exit` | `false` | The Machine's browser goes out through the owner's desktop app for the sites below, so they see the owner's own address (SECURITY.md, The browser through the owner's computer). Its end is a SOCKS5 listener for the browser on `127.0.0.1:browser_exit_port`; a hosted Machine's browser goes through it by itself, elsewhere start the browser with `--proxy-server=socks5://127.0.0.1:1056` |
| `browser_exit_port` | `1056` | Where that listener is, on 127.0.0.1 |
| `browser_exit_sites` | LinkedIn, Facebook, Messenger, Instagram, X, Twitter, Threads | The sites (a host and its subdomains, such as `linkedin.com`) that go through the owner's computer while its desktop app is connected; otherwise, and other sites always, they go out from the Machine. While an app with it on is away, the sign-in dialog asks to open it first, with a way to sign in without it |
| `browser_upload_dir` | `/tmp/openclaw/uploads` | Where the files of a step the owner confirmed are copied for the browser's upload, one folder per run |
| `browser_downloads` | `/tmp/openclaw/downloads` | Where a run on The Machine's own engine finds what the browser downloaded (also as OpenClaw names it there: a number, a dash, the file's name) and keeps pages it saves as a PDF. Unset, it also looks in `~/Downloads` |
| `browser_lease_script` | `integrations/browser-lease.py` | Lease helper for the shared browser: the service claims it for a Do it run at its first browser step and releases it when the run ends |
| `delivery_enabled` | `false` | Send to-do notifications (leave off while you test). Snoozes and scheduled checks still run. |
| `delivery_batch_size` | `5` | To-dos per delivery pass |
| `digest_at` | `08:30` | Morning digest time, but at least 5 minutes after `work_hours.morning` so the snoozes that came back are in it; also when work held over a day off goes out |
| `evening_at` | none: 15 minutes before `work_hours.end` | Evening digest time on work days: what got done and what's open for the next work day (Settings, Notifications, Work hours, or `assistant hours --evening 17:30`; `auto` goes back to the default). Turn it off in its Notifications row |
| `currency` | `EUR` | The currency of project values on boards and lists (an ISO code, like USD or GBP) |
| `country` | from `timezone` | Two-letter country a CSV import puts local phone numbers in (+32…) and reads dates like 03/04 by |
| `locale` | none: US dates, 24-hour times | Language and region, like `en-US` or `en-GB` (Settings, General; hosted: from signup, `ASSISTANT_LOCALE` at install). The region sets the date order and the usual clock; English is the only language for now |
| `clock` | `auto` | `12h` (2:05 PM) or `24h` (14:05) instead of the region's usual clock |
| `import_check` | `true` | Let your model check a CSV import's columns and unclear cells; `false` keeps the guess from the headers |
| `work_hours` | Mon to Fri, `08:00` to `23:00`, mornings `08:00` | [Work hours](usage.md#work-hours): `days` (1 = Monday … 7, or `"mon-fri"`), `start`/`end` (nothing is sent outside them; may wrap past midnight), `morning` (when Tomorrow, 3 days and 1 week snoozes and returning threads land) |
| `bootstrap_days` | `7` | Signals collected on first import |
| `history_days` | `365` | How far back older WhatsApp messages, email, meetings and Notion pages come in as history, after the first look and slowly (days, or `"all"`; `0` turns it off). A connection's card can pick its own (Details, History). Search finds history, reviews never get it ([History](sources.md#history)) |
| `history_notes` | `true` | After a Gmail mailbox's history is in: how you work, learned once from mail you wrote yourself, as notes under Learning ([History](help/history.md#notes-from-your-own-messages)); `false` turns it off |
| `history_notes_channels` | `false` | With `history_notes` on: also learn from what you wrote in chats and on every mail connection, and keep learning about daily as new messages come |
| `learn_private` | `false` | The passes over your own messages, `assistant learn older` and what you tell The Machine itself also keep what you plainly say about health, money, faith and love life, your own and your closest family's: Personal, only yours, and used only where the matter is about it; what you can't eat also goes along at work, where food is arranged for you ([Private matters](intelligence.md#private-matters)). Off again, nothing more is learned; what is there stays until you remove it |
| `social_history_days` | `90` | How far back older LinkedIn and X messages come in as history, read very slowly through the signed-in browser (0 to 365; `0` turns it off; [History](sources.md#history)) |
| `keep_versions` | `true` | Keep what a signal said before its source changed it ([Earlier readings](intelligence.md#earlier-readings)); `false` stops keeping new ones |
| `poll_seconds` | `300` | Default source poll interval (per account `poll_seconds` overrides). Gmail reads every minute unless its account sets its own ([Gmail](sources.md#gmail)). Connectors built on a Machine wait at least a minute between ordinary reads ([Adding a source](adding-a-source.md)). |
| `http_timeout` | `15` | Dashboard request timeout |
| `slack_bot` | `false` | [The Machine's bot in Slack](slack-bot.md). Off while it is tried: the Machine fetches, works and answers nothing written to the bot. Only `true` turns it on |
| `team_connection_suggestions` | `false` | While the Machine shares its Team Graph with a Work Fleet: tells the cloud which kinds of Work connection it has there (`slack`, `github`...), never an account, address or workspace, and shows how many teammates have a kind under **Suggested for you**, once at least 2 others do. Turned off again, the cloud's copy goes. Only `true` turns it on |
| `slack_thread_retention_days` | `30` | How long known Slack threads are rechecked |
| `slack_read_seconds` | `180` | At most one Slack history or thread read this often (never under 65 s); see below |
| `slack_active_minutes` / `slack_recent_hours` / `slack_quiet_hours` | `60` / `6` / `24` | How long a Slack conversation rests after a read: someone wrote in it today / this week / longer ago |
| `slack_dm_check_minutes` | `10` | How often a direct message is checked for a new message (a cheap call; a history read follows only when there is one) |
| `preparation_concurrency` | `3` | Do it runs at once. Runs you ask for may go two over it (one on a computer with under four cores), so work prepared ahead never fills every place; `1` stays one at a time |
| `keep_proposals` | `true` | [The proposal log](intelligence.md#the-proposal-log): every version of a to-do The Machine put forward is kept as it was, with which one was shown to you. `false`: nothing new is logged; what was kept stays and deletion still reaches it |
| `outcomes` | `true` | [Outcomes with proof](intelligence.md#outcomes-with-proof): every state a sent action passed through, and what came of it (sent as written or after an edit, a reply, a bounce, a close), each with what proves it. `false`: nothing new is kept; what was kept stays and deletion still reaches it |
| `ai_ledger` | `true` | [The ledger](ai-connections.md#the-ledger): a content-free line per connected-AI call (when, which connection, which tool, the outcome, the access in force), kept for good, also after the connection is removed. `false`: nothing new is kept; what was kept stays |
| `prepare_ahead`, `prepare_ahead_per_day` | `true`, `24` | [Prepared ahead](usage.md#prepared-ahead): draft work before you ask, within a rolling 24-hour limit. The last quarter is kept for urgent or soon-due work; the rest goes mostly to the kinds of to-dos whose drafts you use. Included AI may allow fewer. |
| `prepare_ahead_top` | `3` | How many eligible For you to-dos to keep ready. Opening the dashboard lets the Machine continue down the list for 15 minutes. Up to six ranked drafts count toward the same 24-hour limit. Set to `0` to stop ranking and opening the dashboard from starting more drafts; reviews can still request them. Values above 10 are treated as 10. |
| `one_turn_replies` | `false` | `true`: a draft made ahead (or, with `draft_on_open`, as you open its to-do) that is a plain reply is written in one model turn when its start already holds every message it needs and nothing newer came in, and goes to the full run otherwise. A press, a Change and a chat message never wait for it: the full run goes at once. Whether a day or time suits you can be settled there too, when your calendar on that day is in its start (`days_ahead`); the turn reads only when you are taken, never with what. |
| `one_turn_lookups` | `false` | `true`, besides `one_turn_replies`: that turn may ask once for a few fixed, read-only lookups (messages by words, someone's latest messages, a listed message whole, older mail in the Gmail or Outlook mailbox itself, one of your skills, what is taken in the calendar), on the to-do's own side only (Work or Personal), and answers in a second turn. It also takes to-dos with a newer message, a meeting with the same person since or its notes (on that side; a private one is only its time), files on its messages (the turn hands over when what is in one matters), longer messages, earlier runs, your own words on it, one that came back because nobody answered (its nudge) or a fitting skill that is only instructions (no files or commands), when all of it fits whole. The full run takes over, with what was found, when that isn't enough. |
| `days_ahead` | on | A run's start lists what is on the owner's own calendars on the days the to-do's messages name (4 at most) and on Monday to Friday of a week they name ("week 2", "next week"; 2 at most), which dates that week has, and which day "tomorrow" was in a message from before today. A title shows only when the meeting is on the to-do's own side (Work or Personal), else it says "taken (private)", also when the run looks a day up itself; to a Work to-do also in what may be related, and when its run searches or opens someone in the Graph. A time in another time zone is counted over only when its zone or offset ("UTC+2") is clear. `false`: none of it, and the run looks them up itself |
| `leave_out_tool_servers` | `true` | A Do it run starts without the tool servers (`mcp.servers` in OpenClaw's config) no Do it run used in the last 30 days, unless the to-do, your own words on it or a skill that fits it names one ([how](architecture.md#architecture)). `false`: every run connects to all of them |
| `draft_on_open` | `false` | `true`, besides `one_turn_replies`: [opening a to-do that waits for a reply](usage.md#draft-on-open) writes its draft, in that one model turn (about 2,500 tokens). Only a to-do you open yourself, once until something new comes in (up to three tries when one fails), at most 8 a day within `prepare_ahead_per_day`; on Included AI, while its month has room for that turn. Not with Careful, while usage is held back or with `prepare_ahead` off. |
| `draft_before_slack` | `true` | Do it shows its finished draft right away while Slack is [still being checked](usage.md#draft-before-slack). `false`: the draft waits for those reads, at most 15 minutes (one made ahead never does) |
| `own_loop_browser` | `false`; `true` with `own_loop_first` | With `own_loop` on: our own engine also works in the assistant's browser. `false`: a to-do's first use of the browser hands it to OpenClaw with its notes, where it stays, and routines run there whole. With OpenClaw off, the run is told that there is no browser and says so on the to-do. While a run works, use that browser through its viewer: [what a run notices](sources.md#when-a-task-waits-on-the-browser) |
| `browser_whole_answers` | `false` | With `own_loop_browser`: after a click or typing our own engine's browser waits until the page shows what it did (1.5 seconds at most, or 2.5 while it puts up a gray block or a spinner), gives a page of up to 16,000 characters whole, says of one that was only drawn again what reads otherwise, and `act` takes `query`. For fewer turns in a run; what may be pressed or sent stays the same |
| `browser_half_loaded` | `false` | `true`: a page that can be used but never finishes loading (a picture or an ad that never comes) is waited for once, 2.5 seconds, and no longer after every step on it. What a step itself asks for is waited for as before. Taken without a restart |
| `main_chat` | `true` | [Chat](main-chat.md): one ongoing conversation over all to-dos, in the menu. `false`: the menu has Talk instead, where the Machine has a voice. A hosted Machine with Included AI but without `own_loop` keeps Talk until that is on, unless this says `true`. Its lines are kept until you delete them, also while it is off. Taken without a restart |
| `chat_fixed_first` | `false` | `true`: over your ChatGPT plan, a question in Chat, Telegram or Slack sends The Machine's own rules and list of tools as a message of their own, before yours, so OpenAI reuses them for the next question instead of reading them again. The words stay the same. Taken without a restart |
| `chat_first_words` | `false` | `true`: an answer from your messages shows in Chat, and is said in Talk, from its first sentences on, while the rest is still written. Only whole sentences that name their message and hold against it come early. When it falls short and The Machine looks further, what is sure stands at once, in Telegram and Slack too, and what it finds comes under it. Taken without a restart |
| `chat_reactions` | `true` | [Reactions in Chat](main-chat.md#reactions), from the owner and from The Machine, also in Telegram and in its private chat in Slack. Needs `main_chat`. Taken without a restart |
| `capture` | `false` | [Capture](main-chat.md#capture) in the box of a line in Chat: that line, the one before it and what is under it as a picture, with names and numbers hidden until a tap shows them. Needs `main_chat`. An experiment. Taken without a restart |
| `answer_parts` | `false` | [Answers they can change](main-chat.md#answers-they-can-change): meeting times, to-dos, a small table, a chart, messages with the words that count marked, or what changed in a text under an answer in Chat, Talk, Telegram and Slack. Needs `main_chat`. Taken without a restart |
| `answer_map` | `false` | [Places](main-chat.md#answers-they-can-change) under an answer, with how far each is and a map above them. Needs `answer_parts`. Without a file to read it is a list without distances or a map. Taken without a restart |
| `answer_map_files` | none | Where the map comes from, for who keeps the files themselves. Without it a Machine asks The Machine Network for links that last a day, which only some accounts get: `{"tiles": a PMTiles file of OpenStreetMap, "addresses": a file made by scripts/map_addresses.py}`, each a path or an https link that answers ranges. What is read through a link is kept on disk in `map/` beside the database, at most 200 MB, and at most 200 MB a day is read: after that it is a list until the next day |
| `ask_connect` | `false` | [A missing source, asked for on the spot](main-chat.md#when-a-source-is-missing): a question, a to-do or a routine that needs a source that isn't connected, is signed out or is switched off shows the button for it and goes on by itself after. Needs `main_chat` for the questions. Taken without a restart |
| `steering` | `true` | What you say in a to-do's chat while it works goes into that work, instead of stopping it and starting again. It is read before the run's next question to the AI; until then the run looks things up but changes, sends and saves nothing. A message as the work ends starts the next turn by itself. On by itself where The Machine's own engine works with GPT-6.1 Terra or GPT-6.2 Sol. Everywhere else a message stops the work and starts it again with what you said. `true` turns it on for every model but GPT-6 Luna: OpenClaw can't hear you while it works, so there it is read as soon as that turn ends, in the same session. Needs The Machine's own record of runs (`own_transcript`). `false` turns it off |
| `detail_sources` | `true` | Each source's own value of a detail about someone is kept beside the one that counts ([how](intelligence.md#where-each-detail-comes-from)), and Google contacts' postal addresses are read. Pressing a detail on someone's page shows where it comes from, and **Not right** keeps a value away |
| `signatures` | `true` | With `detail_sources` on: titles, phones, websites and addresses are read from the signatures under people's own mails in small background turns, at most 250 signatures a month ([how](intelligence.md#email-signatures)) |
| `departures` | `true` | With `detail_sources` on: automatic replies are read for who left their organization, in small background turns ([how](intelligence.md#automatic-replies)). `assistant raw departure_counts` says how many there are, in numbers only, also with it off. `false` takes what was found away again |
| `own_connector_writer` | `false` | With `own_loop` on, on a hosted Machine: a new connector asked for under Connectors is written by our own engine instead of OpenClaw, in a copy of the app. Its files go into the app only when all its checks pass. `false`, or with a model our engine can't ask: OpenClaw writes it, or with OpenClaw off nobody does |
| `own_loop_terra` | `false` | With `own_loop` on and Included AI as the model: Do it and your messages on a to-do run on the model of the drafts made ahead (GPT-6.1 Terra) while our own engine takes the run, until 80% of Included AI's month is used; then on the main model (GPT-6 Luna) until the month resets. Runs that go to OpenClaw, one-turn changes and a model you picked for a chat stay as they were. [Chat](main-chat.md) does the same with `own_loop` alone |
| `own_loop_through_openclaw` | `false`; `true` with `own_loop_first` | With `own_loop` on and a ChatGPT sign-in kept by OpenClaw: our own engine does the run and OpenClaw only makes the model calls, on the sign-in it keeps and renews as before ([Through OpenClaw](models.md#through-openclaw)). `false`: such runs stay with OpenClaw |
| `own_loop_kinds` | `["preparation"]`; all of them with `own_loop_first` | With `own_loop` on: the kinds of runs our own engine takes (`preparation`: Do it and its chat; `once`: one-shot calls; `review`: reviews with tools; `profile`: the profile, roles and what else is learned about the owner in the background; `skills`: Find my skills; `routine`: the owner's routines, with the browser only to look). One-shot calls can also be named by what they are for. `batch_review`, a review as one-shot calls, as most are, has to be: `["preparation", "once", "review", "batch_review", "profile", "routine"]` is everything. A name it doesn't know switches nothing on. Every other kind stays with OpenClaw ([models](models.md#what-each-kind-of-call-uses)) |
| `model_before` | not set | The model a Machine used before it moved to this computer, written by the import. Once its owner signed in here, that AI starts with it (`machine/engine/own_ai.py`). |
| `prompt_receipts` | `<data>/prompt-receipts` | Telegram Change-prompt receipts |
| `attachment_dir`, `attachment_sources` | `<data>/attachments`; workspace `data/assistant-attachments`, `memory/assistant` | Where email attachments are stored, and the only folders they may come from |
| `excluded_email_subjects` | calendar "Accepted:" replies | Regexes; matching mail stays out, with delivery failures still recorded |
| `booking_links` | `{}` | `{"purpose": "url"}`; used when a draft offers to meet (without one: the booking page link you sent at least three people yourself in the last 90 days), and to tell who booked from a link sent in a chat ([Same person?](intelligence.md#same-person)) |
| `do_it_quicker` | `true` | A Do it with fewer turns: the short messages of its "Possibly related" list come whole in its start (at most 2,000 characters each, 6,000 together), and what it learns about who somebody is goes with the save. Taken without a restart |
| `graph_lists` | `on` | How the Graph is built on new mail ([how](graph-incremental.md)): `on` from its lists of who is on each message, `changed` from the lists and only for the people a change concerns, `changed-checked` the same and held against everyone once an hour, `compare` from every message, with the lists only counted against it in the log, `off` from every message and nothing kept up to date. Read at every build, no restart |
| `own_cards` | `on` | After a press on one to-do, whether the to-do list makes only that to-do's view again: `on`, held against a full list on the side an hour after a start and every six hours; `compare`: all are made each time and the kept ones only held against them in the log; `off`: all are made each time. When one differs, all are made each time for the rest of the day. Applies without a restart |
| `all_data` | `false` | `true`: Ask, a to-do's run and the live voice also look where they did not yet. Ask takes your chats with ChatGPT, Claude, Claude Code or Codex as a place you can name. A preparation in our own engine can look up what you bought or pay for (Admin) and your chats with other AIs, when the to-do calls for it. Ask for changes gets the same pages and searches from Browser history as a preparation. The live voice can use Ask. [What each may use](intelligence.md#all-your-data). Applies without a restart |
| `same_ask` | `false` | Before a review makes a new to-do for someone with an open one, the small model gets one short question about the two: the same ask, or another one? At the same ask the review is asked to update the open to-do; another ask becomes a to-do of its own. That goes for people the Graph knows to be the same, always; `true` adds open to-dos of someone with the sender's name, so a WhatsApp message about a to-do that came by mail finds it. Applies without a restart |
| `promise_look` | `false` | `true`: a second look at each promise a review recorded. GPT-6 Luna reads each new one once, and where it says it is no promise (it waits on the other person first, or nobody agreed) GPT-6.1 Terra reads it too. Only when both say so is it set aside, with the reason, under To-dos, Promises, where Put back brings it back for good. On an AI without both models, with no room left, or without a clear answer, the promise stays. Applies without a restart |
| `review_handled_next` | `true` | In a batched review, a to-do the owner did their part of closes only when nobody has a next step: when someone else does, it goes under Waiting on others with what it waits for, and when the owner does, it stays open. `false` turns it off: such a to-do then looks done, as before |
| `review_who_next` | `true` | A review that runs with tools decides for each thread whether it needs a to-do before it saves anything, and says who acts next on each thread it gives none. Before it ends it is asked once about messages it left without an answer: where you act next but nothing was saved, where it said nothing, where it left the message out or a save failed, where it marked a to-do done on a message that its own answer says is still open (the mark then comes off), and where a newer message came in on an open to-do that still says the same. It is asked once more only when its answer names a to-do that is about someone else, says you act next on a message it wasn't asked about, or leaves out a message whose to-do was refused as about someone else. In The Machine's own engine it is also asked where only the other person's promise was saved while you act next, and where it said an open to-do covers a message with an amount, date, time or number that to-do lacks. Nothing to do stays a good answer. Batched reviews don't change. `false` turns it all off |
| `reread_cut_answers` | `false` | `true`: messages a review closed while OpenClaw had cut the answer they came in go back to the review once, at night, the newest first and at most 20 a day. Not those with a to-do or your answer, older than 14 days, past their date, or newsletters |
| `review_worker` | `enabled: false` | `enabled`, `first_look` (true: the automatic first preview, below; false turns it off, as a no to the preview in the installer does), `min_signals` (40), `max_wait_minutes` (15; 60 before 2026-11, which now also means 15), `batch_wait_minutes` (45: how long newsletters, notifications and other automated signals may wait for a review; 0 reviews them like a person's), `first_pass` (true: a small model sets aside automated signals that clearly need nothing before a review, [architecture](architecture.md#how-a-review-runs); false reviews them all), `night_pause` (true: no reviews of new signals in the quiet hours, `ASSISTANT_QUIET_HOURS`, caught up before morning; false turns it off), `gap_seconds` (600), `timeout_seconds` (1500), `outage_grace_seconds` (600), `retry_seconds` (60), `max_retry_seconds` (1800), `max_runs_per_hour` (20: regular review runs an hour at most, [architecture](architecture.md#how-a-review-runs)) |
| `weekly_recap` | on | `enabled`, `weekday` (1 to 7, default 5), `at` (`16:00`); `enabled` counts with `chosen: true` (the Settings switch sets both), so `enabled: false` alone, as older installs wrote it, stays on |
| `recap_email` | `false` | `true` also sends the weekly recap by email, through the control plane's mailer on a hosted or paired Machine, when email is on for Morning digest and Text in notifications is on (not with Careful) |
| `people_relations` | `false` | `true`: a person's page shows the people around them (who you saw them together with, who else you know where they work, the small groups you share), a role worked out from where they work, and Friend, Family or Other in one tap for someone you only have personal chats with. See [People around them](intelligence.md#people-around-them). |
| `people_known` | `true` | An organization's page shows whom you are in touch with there, or who could introduce you when there is nobody; a person's page shows who could introduce you, or whose mail first brought you in touch. How two people are related stays off the page unless you said it or a second sign agrees. See [Who knows whom](intelligence.md#who-knows-whom). |
| `people_doubles` | `true` | The same person or company twice is merged when that is certain, with Undo, and else asked once, ten at a time. See [The same one twice](intelligence.md#the-same-one-twice). |
| `careful_names` | `true` | Before one name makes two addresses or chats one person, The Machine looks at what speaks against it, like both of them writing in one conversation. `false`: a full name is enough, as before. `assistant careful-names` counts whom it tells apart. See [One name, two people](intelligence.md#one-name-two-people). |
| `people_facts_sorted` | `false` | `true`: the facts on people's pages are read in small background turns, all once and then the new ones once a day at most: what comes first, how to write to them, what leaves the page, which say the same or contradict each other, and which are about private life. One entry with Undo under Learning, Changes. See [People around them](intelligence.md#people-around-them). |
| `meaning_search` | `false` | `true`: search by meaning without a server to set up. The Machine fetches a small program and its model (about 280 MB, checked against the release) in the background, and reads your messages in on this computer, the newest first ([how fast](intelligence.md#how-fast-the-messages-you-have-come-in)). It waits for reviews, Do it, Graph builds and short memory; until it is ready, search is by words. Does nothing in a release that names no program (`pins/search-pin.json`), or with an `embeddings` block of your own (the one every installation starts with, off, does not count). Turned off, the files stay for the next time: delete the `search` folder beside the database to get the 265 MB back. The model is Google's EmbeddingGemma, under the [Gemma Terms of Use](https://gemma.ai/resources/terms) |
| `search_time` | `true` | A question in search takes its time as a preference. "For Christmas" or "for her birthday" also reads the weeks before that day (a birthday the Graph knows), "on Saturday" also what names that day and was sent earlier, and with some days asked, the best few from outside them go in too, marked, those first that name a month asked about and came after it. No extra AI request; nothing is stored. `false` turns it off. |
| `ask_further` | off | `true`: when an answer in search says it falls short, the question is looked into with more than one search. What is sure shows at once with "Looking further…", then the fuller answer in its place. At most three rounds of four looks, one AI request each (four in all with the answer, one more when a sentence has to be put right). Every name, day, number and link in it has to be in the messages it cites, and who is at a meeting on its invitation; a sentence that isn't is left out. Only something near what was asked leaves "not found" standing. Read only, in the area in view. The app's own lines in an answer are in the language of the question. Known limit: in a language the app isn't translated into, a bare "I found nothing about it." is in the app's language. |
| `chat_stretches` | `true` | When a question in search finds a chat's message, it also reads the few right before and after it in that chat (at most 8 in all), and looks for the subject in the languages your chats are in, within the days asked about. No extra AI request; nothing is stored. `false` turns it off. |
| `related_area` | `true` | The "Possibly related" list in a to-do's start, when it is found by words, and its list of files in email search every account of the to-do's own area (never across Work and Personal, and for a to-do you share, gave to or got from someone, never a conversation kept private or sensitive, or someone you always keep private) with the words of its newest message too. A to-do of no one area, like one with mail from two companies, keeps to its own accounts. For the first, only the rarest of those words choose, newer messages come first, and each line, also one found by meaning, holds a few of the message's own words |
| `files_in_search` | off | `true`: when a to-do's own work searches your messages by words, it also gets up to two matching parts of files attached to email, from the mailboxes of the to-do's own area only and under the same rules as the list of files in its start. |
| `other_languages` | off | `true`: when the newest messages of a to-do's area (Work or Personal) are in two or three languages, the one-turn reply's lookups (`one_turn_lookups`) are asked for in each of them, and with `files_in_search` on a run's start asks the same of its searches. The languages are told on your Machine from small words, without AI, and nothing is stored. A one-turn reply that is clearly in another language than the message it answers goes to the full run. |
| `embeddings` | `enabled: false` | Optional [related signals](intelligence.md#related-signals-optional-local-embeddings): `url`, `search_url` (a second server with the same model, for searches alone: they never wait for a message that is being read in), `model`, `dims` (256), `floor` (0.6), `query_floor` (0.4), `max_input_tokens` (2048), `max_batch_tokens` (4096), `max_batch_inputs` (16) (for api.openai.com: 8191, 300000, 2048), `bytes_per_token` (1), `closeness_ranking` (`false`; `true`: a search orders what it found by how close it is plus how many of the words asked it has, rare words counting more, instead of by its places in the two lists; `"compare"`: the present order stays, and it [counts which is better](intelligence.md#which-order-is-better)) |
| `place_search` | on | The Calendar's **Where** asks Photon for addresses when local matches are scarce. Use `false` for local places only or [choose a Photon server](#calendar-place-search) |
| `enrichment` | off | Optional [organization data](intelligence.md#organization-data-optional-enrichment): `provider` or `url`, `headers`, `key_file`/`key_env`, `fields`, `per_day` (50; 1000 when paired with the Network); for [work contacts](intelligence.md#people-data) `people_url`, `people_fields`, `people_per_day` (50; 3000 when paired) |
| `memory_rebuild_hours` | `[23, 7]` | A quiet window each night for an OpenClaw memory rebuild that keeps getting cut off; `false` turns it off ([Install](operations.md#install)) |
| `meeting_prep` | on | A briefing to-do before a meeting with people from outside, or a team meeting whose earlier notes leave something for the owner, while reviews are on; `false` turns it off |
| `meeting_prep_research` | on | For a first meeting, the organization's own home page and, on your sign-in (the next row) or a web search provider set up in OpenClaw, a short web search on the guest's public name and organization (only while Look up work contacts is on); `false` turns it off |
| `meeting_prep_signin_search` | on | That short web search runs on your ChatGPT or Claude sign-in, at most once a day per person or organization and reused for 30 days. Only their public name, organization and website go out; where The Machine's own engine works, a provider set up in OpenClaw is asked when yours can't search or fails, and first otherwise. An OpenAI API key or another model has no such search: nothing is searched. On Claude a result counts only at an address the search returned; on ChatGPT the addresses are those the answer names. `false` turns it off |
| `trip_line` | `false` | `true`: one line above the to-dos for a trip ahead, from a week before it starts ([Calendar](help/calendar.md#your-next-trip-above-your-to-dos)), with the nights without a stay also on the Calendar's band. A trip's page then keeps its canceled bookings, with the refund promised for one, and a late refund's to-do names its trip. Plain code, no model call of its own; the first pass's small model also names the booking mail it reads, in any language, for the reading of bookings that is always on. Followed without a restart |
| `morning_story` | `false` | `true`: the morning digest opened in To-dos starts with a short story of the day, over the same list, with Listen ([Notifications](help/notifications.md#as-a-story)). Per area with something to tell (Work, Personal), from 3 minutes before the digest: one call to the model that writes their drafts and a check by the small one, both once more at most, about 1,900 tokens; the owner's switch is **Write it as a story** in Settings, Notifications. None with Text in notifications off or Careful. Followed without a restart |
| `school_days` | `false` | `true`: days without school and activities from mail of a school, daycare, club or camp, in The Machine's own Calendar, with a to-do when a closed day is a work day or the day needs something ([Calendar](help/calendar.md#school-days)). The first pass names the mails in the call it makes anyway; one call reads at most 5 a day, on the main model or Included AI's larger one, never a small one. Followed without a restart |
| `chat_plans` | `false` | `true`: what you agree with someone in a chat to do on a day becomes a to-do that offers it for your Google Calendar ([Calendar](help/calendar.md#plans-from-your-chats)). Only while reviews run on a model that met the bar of `evals/chat-plans` (`PASSED` in `machine/app/plan_todos.py`), today GPT-6.2 Sol, or on Included AI, where a second model reads each chat the review names (`machine/app/plan_look.py`; not from 80% of its month on); on another it does nothing. Followed without a restart |
| `calendar_clashes` | on | A to-do when a work meeting and a personal event overlap, one per event; `false` turns it off |
| `owner_phones` | `[]` | Your own phone numbers (also per account), as About you in Settings sets them |
| `message_key_store` | file | `keyring` keeps the message key in your desktop keyring ([below](#the-key-in-your-keyring-linux-desktop)) |
| `first_profile` | `true` | Without the guided setup, draft how you write into `USER.md` by itself once reviews are on ([Operations](operations.md#your-own-instructions-usermd-and-overlays)) |
| `linkedin_inbox`, `x_inbox` | the bundled readers | Paths of the LinkedIn and X readers (`integrations/`) |
| `linkedin_welcome` | on | The [LinkedIn welcome](sources.md#linkedin) and its `start_linkedin_welcome` tool when LinkedIn is connected. It sends only after you approve it. Set to `false` to turn off the tool and standalone card |
| `linkedin_sequences` | on | [LinkedIn sequences](sources.md#linkedin): sequences and account-wide limits on the LinkedIn connection, and the `list_linkedin_sequences` and `add_to_linkedin_sequence` tools. Each sequence sends only after you approve it. Set to `false` to turn sequences off; set `linkedin_welcome` to `true` to keep the standalone welcome |
| `whatsapp_voice_included` | `true` | On Included AI, WhatsApp voice notes (under Read photos and voice notes) are written down through the control plane, not by OpenClaw ([voice.md](voice.md)) |
| `linkedin_reactions` | `true` | React to LinkedIn messages from the dashboard, through the bundled reader's `react` command: the same send log, browser tab and signed-in mailbox check as a reply, one request, never retried |
| `linkedin_welcome_dry_run` | off | The LinkedIn welcome runs every step but sends nothing, and logs what it would send |
| `skill_reads` | off | [One-call reads](skills.md#one-call-reads): a skill's message searches that its runs made the same way on three to-dos that went to Done, tested on those to-dos, are made by the Machine in one call for the next run of that skill; read-only, and the run reads as usual when they don't fit |
| `voice_tiny` | `false` | [Voice input](voice.md#the-small-model) on this Machine with TinyASR, inside The Machine's own engine, in place of faster-whisper. It downloads about 35 MB per language, and removes faster-whisper's files once it has worked 10 times |
| `voice_own` | `false` | [Voice input](voice.md#without-openclaw-on-a-key-of-your-own), voice messages to the bot and WhatsApp voice notes without OpenClaw on a self-hosted Machine: on the Azure resource or OpenAI key of `talk_gpt_live`, else on this Machine. Azure only after your yes. A change works without a restart |
| `voice_own_model` | `gpt-4o-transcribe` | With `voice_own`: the name of the deployment that turns sound into text on that Azure resource |
| `voice_python` | the service's Python | The Python that makes [voice input](voice.md)'s virtualenv (3.12 or newer, with `venv`) |
| `language` | from `locale`, else English | The dashboard's language (Settings, General) |
| `todo_scope` | `all` | The To-dos filter the dashboard opens on: `all`, `work` or `personal` |
| `job_models` | none | A model per job, today only `drafts` (to-dos prepared ahead), as `{"drafts": "provider/model"}`; used when OpenClaw's allowlist allows it (docs/models.md, A model per job) |
| `chat_model`, `chat_fast` | OpenClaw's own | The default model and thinking level for to-do chats (Settings, Model), only what differs from OpenClaw's; and the Fast choice of a chat's model menu |
| `codex` | `codex` on `PATH` | The Codex CLI that reads ChatGPT usage limit resets; `false` never asks it |
| `claude` | `claude` on `PATH`, else `~/.local/bin/claude` | The Claude Code CLI whose plan (`claude auth status`) decides whether The Machine asks you to turn off model training, and that reports a Claude plan's usage windows; `false` never asks it for usage |
| `ai_setup` | `true` | Gives connected AIs `list_connections`, the owner's sources and how each is doing, `connect_source`, a link for the owner to connect one, one `suggestion` at a time with `decline_suggestion`, `propose_routine` and `propose_setting`, which the owner confirms, and `gaps`, what an answer may miss ([Behind a flag](ai-connections.md#behind-a-flag)) |
| `ai_spoken_brief` | `true` | Gives connected AIs `get_spoken_brief`, the morning brief said aloud; `false` turns it off ([Behind a flag](ai-connections.md#behind-a-flag)) |
| `ai_apps` | `true` | Claude and ChatGPT draw The Machine's own cards for tool results (MCP Apps: [Apps](ai-connections.md#apps)) |
| `ai_skills_mcp` | `true` | Lets an AI that supports it read The Machine's own skills over the connection ([Skills over MCP](ai-connections.md#skills-over-mcp)) |
| `ai_learnings` | `true` | `false` turns it off. Connected AIs get `get_learnings`, `get_brief` and `save_learning`, and the brief at the start of each chat ([Learnings and the brief](ai-connections.md#learnings-and-the-brief)) |
| `pdf_again` | `true` | Once after an update that taught The Machine to read more kinds of PDF: emails of the last 18 months whose PDF gave no text get it read once more, a few at a time while no other email waits, without a model, giving way to a review and to what you ask for (a hosted Machine begins at a moment of its own within twelve hours and rests from 01:30 to 03:30 Brussels time); and Admin's newest 300 mails without an amount too, inside what `admin` may use. `assistant raw pdf_again_counts` says how many beforehand, in numbers only: ask a second time for the answer ([Email files](sources.md#signatures-and-attachments)) |
| `docs_by_meaning` | `false` | (`assistant raw doc_meaning_counts` says how many documents were looked at and why the others are on no project, in numbers only) With search by meaning on: puts a kept document or note that names no project on the project it is clearly close to, or that the notes beside it (same folder, linked, numbered alike) are on, with why it is there and a button to take it off for good (`machine/graph/doc_meaning.py`) |
| `ai_calendar` | `true` | Gives connected AIs `list_events`, the owner's day from their calendars; `false` turns it off ([Behind a flag](ai-connections.md#behind-a-flag)) |
| `ai_training_off` | `[]` | The providers (`chatgpt`, `claude`) you pressed Done for on the line that asks you to turn off model training in a personal plan; the hosted setup page can set it too |
| `agents` | none | Coding agents for **Hand off** ([Coding agents](agents.md)) |
| `learning_scope` | `true` | Each rule or fact the learning loop writes says where it holds (everywhere, an area, a channel, or one person or organization), and goes only there ([Keeps learning](intelligence.md#keeps-learning)). Off: every one holds everywhere, as before |
| `learning_outdated` | `true` | The learning loop also marks a rule or fact outdated when a newer one says otherwise or your signals keep going against it: it counts less, or is set aside, with Undo ([Keeps learning](intelligence.md#keeps-learning)). Off: as before |
| `opportunities` | `false` | Legacy switch for the weekly pass across threads ([Work across threads](intelligence.md#work-across-threads)). Now the Connect the dots routine template: `true` adds that routine once at start, and the old weekly worker stops once it exists |
| `what_changed` | `false` | The What changed? routine template: each week, a to-do only when a new email or chat message changes something discussed or decided months ago, on any channel of the same side, Work or Personal ([What changed?](intelligence.md#what-changed)). `false`: not under Templates, Add refuses it, never offered, and a routine of it from before makes no to-do |
| `what_changed_offer` | `false` | With `what_changed` on too: one line above the to-dos offers it once the older mail is in (at least 200 older emails). `false`: no offer line, Templates only |
| `time_drains` | `false` | Counts once a day, in plain code, what the owner does again and again (`machine/routines/drains.py`), for `assistant drains`. Keeps hashes, times and ids for a year, no names or words. No model, and nothing is shown or suggested. Taken without a restart |
| `findings` | `false` | One check against doubles and one weekly cap for everything that looks for work by itself, Connect the dots, What changed? and Discoveries too (`machine/store/findings.py`). Taken without a restart |
| `look_further` | `false` | A look back over the messages already on The Machine for promises, unanswered questions and plans that were left, at most three to-dos (`machine/routines/look_further.py`). Taken without a restart |
| `consequences` | `false` | When something changes, what else it touches ([What follows from a change](intelligence.md#what-follows-from-a-change)). A booking, an appointment, a release or a supplier that changed makes one to-do with a line for each thing it touches; the other changes are only counted (`assistant changes`). Taken without a restart |
| `takeover` | `false` | Sorts what `time_drains` counts into kinds of work with the small model, once a week, for `assistant drains` (`machine/routines/takeover.py`). Work only: Personal connections, and to-dos that are Personal or of both sides, are never read for it. It counts without `time_drains` too, Work only then. Kept for a year, the names sealed. The next time one of them is due its piece is ready on a to-do, with one line that asks whether to do that each time, once a week at most (`findings` has to be on too). What you say yes to pauses itself and asks when it isn't used. Taken without a restart |
| `lookups_again` | `false` | What is looked up again and again in the browser (shared browser history): plain code finds a search or a page that came back on three or more days over three weeks, the small model says once whether it is a public fact that changes, and one line above the to-dos offers to check it every Monday (`machine/routines/lookups_again.py`). Needs the privacy notice accepted in the extension and `browser_prepare` on. Taken without a restart. For nobody until the extension's notice and [the help page](help/browser.md) name this use |
| `routines_by_default` | `true` | Turns on Birthdays, Subscriptions and trials, and Discoveries for people who finish getting started on 2026-12-28 or later, once there is something for each, at most one a day, and never one they had before (`machine/routines/defaults.py`). Together the weekly routines then make at most four to-dos a week. Taken without a restart. `false` turns it off |
| `spam_auto` | `false` | Spam cleanup moves what is surely spam by itself: a sender marked as spam before in that mailbox, and mail its one model call is sure about, from nobody the owner knows, never through a list, at most 25 a day (`machine/routines/spam_auto.py`). The rest is on one to-do for every mailbox. What it moved is on the routine's card for 30 days, with Not spam. `false`: every spam mail waits for the owner's pick. Taken without a restart |
| `screenshot_todos` | `false` | Reads the first screenshot or photo added to New to-do with one model call (about 2,000 tokens; the same models as [WhatsApp photos](models.md); the form sends a smaller copy of a large picture) and puts the to-do it asks for in the empty field, with a next step and Do it under it ([Make one yourself](help/cards.md#make-one-yourself)). Adding never waits: a later answer fills the to-do in. The reading itself is kept in memory only (`machine/app/picture_reads.py`). Taken without a restart |
| `care_hints` | `false` | With `goals` on: **Take care of this** says what it does, its form gives an example of success and folds the rest under More, and at most once a week it is suggested on a to-do with several people in it or one snoozed three times (plain code, `machine/app/care_hints.py`). It takes [Try next](help/dashboard.md#try-next)'s turn, and twice Not now ends it. Taken without a restart |
| `linkedin_catch_up` | `false` | Reads LinkedIn's Catch Up page once a day, in the connections' own pace: job changes and birthdays onto the people in the Graph, and now and then a to-do for a job change ([LinkedIn](sources.md#linkedin)) |
| `living_pages` | `false` | Experimental [Pages](help/pages.md): private pages in their own sidebar item, shaped by the owner by saying it or by hand, or asked for in a to-do chat (`assistant page-new`). They show connected services' own numbers, read when a page opens, tables from messages, and the owner's own words; never browser history. Uses the routine trigger model: one small call per sentence (given up after 60 seconds, with nothing changed), and none for a change by hand or for numbers. A table from messages is filled by a run on The Machine's own engine that can only read messages, notes and meetings, one page at a time (asked to finish at about 40,000 tokens, stopped at 60,000); without that engine by one small call per table. A table older than a day is read again when the page is opened and its messages changed, never in the background. On, Rankshift, Search Console and Trakkr also read up to a year back, once. Off hides the sidebar item and existing pages, refuses their actions and stops their updates. |
| `pages_by_queries` | `false` | An experiment (`evals/pages/README.md`): with `living_pages` and our own engine on, a new page is made by the main model with read-only queries over a small database of its own (`machine/knowledge/page_making.py`). Only with GPT-6.2 Sol on the owner's ChatGPT plan, the one it was measured with. A run that fails or takes over 180 seconds says so, and leaves what was there |
| `robot_at_work` | `true` | The robot at work next to a running to-do's step, and big in Talk while a to-do Talk asked for runs, and on a running to-do in the watch app: he reads, types or thinks, whatever the step is. `false` shows the step without him |
| `android_assistant` | `true` | In the Android app from version 47, **Settings**, **General**, **This device** offers to pick The Machine as the phone's digital assistant app ([Talk from any app](help/mobile-app.md#talk-from-any-app-android)). The app is in Android's own list either way |
| `hand_over` | `false` | With `main_chat`: "show that on my computer" or "put it on my phone" opens a to-do, a page or an answer on the device they used last, and a page's ⋯ menu has the same ([how](main-chat.md#show-it-on-another-device), `machine/app/show_there.py`). Nothing is pushed |
| `robot_invites` | `false` | With `main_chat`: the desktop robot raises its hand for work the owner asked for, or what can't wait, in place of the to-do's notification, and **Show me** opens Chat at the answer ([help](help/notifications.md#the-robot-raises-its-hand), `machine/delivery/hand.py`). Work that was asked for and would have waited for the morning summary may raise it too, and nothing else buzzes for that. Not shown in 90 seconds: the notification goes as with `false`. Taken without a restart |
| `robot_moods` | `true` | With `robot_at_work`: in Talk, and in Talk on the watch, he listens while you speak, speaks while The Machine does and is calm otherwise; in Talk in the app, for a moment, thumbs up when your yes was taken, a wrench while a to-do you asked for there is being worked on (not while it looks something up or thinks) and a check when what you asked for is finished; on a to-do he asks beside the question that waits for you, and is a little sorry beside why it couldn't be done. The words stay as they are. `false`: only the robot at work. Taken without a restart |
| `robot_alive` | `false` | With `robot_moods`: in Talk he looks at the part that was just added, then at the button of the draft that waits for your yes, and up at you when you talk over him. He looks along the lines while he searches and left and right while he compares, nods on a loud word, answers a tap with a blink and a small hop, and goes from one pose to the next by whole pictures, through calm, with a small dip. Small, on a to-do and in a chat, he has the same poses, blinks, and leans a little where a look aside can't be seen. The rest of the time he is calm, and nothing is drawn. What he can do, how far and how long is one list, `brand/robot-looks.json`. Taken without a restart |
| `robot_model` | `false` | With `robot_alive`: the robot from one 3D model, the same in every pose. He goes from one pose to the next in a few real steps, straight on where two often follow each other, else through calm, breathes, and now and then makes a small movement that goes with the pose. With reduced motion, and on a phone with a fifth of its battery or less that isn't charging, he is a still; in a hidden page or off the screen nothing runs. Off: exactly as `robot_alive` alone. Without `robot_alive` it does nothing. What he can do is one list, `brand/robot-model.json`. Taken without a restart |
| `reveals` | `false` | A Subscriptions to-do (`machine/routines/subscriptions.py`) that is opened unrolls as a receipt: the robot, its rows one at a time and what they cost in a year, in about two seconds. It stays, with Go through them under it: that, a tap or a scroll makes it the list with its buttons. Admin's Subscriptions tab does the same the first time it is opened with 5 running ones of one payer, with the tab's own total (only the largest payer, never while mail is still being read or a total isn't sure); again only when a year costs a quarter more or less, and not within 90 days (`dashboard/admin-reveal.js`). From 5 rows that count; at most 12 are shown, the rest is "and N more" and is in the total. The to-do about one subscription they stopped opening (`machine/routines/unused.py`) shows what a year costs and what is left without it, with the list's own Keep and Cancel it right under it, from about $100 a year. Each currency has its own total. Trials, amounts older than 60 days, a yearly amount its mail doesn't say and private matters (health, debt and the like) don't count, and the list says how many it leaves out. Once per to-do, at most one a day and three a week, Admin's with them; a tap, a key or a scroll while it unrolls shows it whole; with reduced motion it is whole at once. Opened from another device, there is only the list and its total. The routine's own question to the model also asks whether a row is private; there is no call of its own, and rows from before the setting don't count (`machine/store/reveals.py`, `dashboard/todos-reveal.js`). Off: no total, no receipt, the same question as before |
| `chat_sticker_pick` | `true` | The + of the message box in Chat also has **Stickers**: the robot's own, sent with one tap ([Stickers](main-chat.md#stickers)). On a computer the + then opens a small menu, **Files** and **Stickers**. `false`: as it was, a computer's opens the file chooser at once. Taken without a restart |
| `goals` | `true` | Once a week, a goal found in the owner's own messages to ask about on its own quiet to-do and on What I've learned; confirmed goals order Connect the dots proposals and the owner's open to-dos in their area ("Helps: <goal>"), in code. Only **Take care of this** shares the brief with the planner and starts ongoing checks ([Goals](intelligence.md#goals)). Off: nothing runs, no model is asked, nothing shows |
| `goal_experiments` | `false` | Experiments on a goal ([help](help/experiments.md)), tried out on a few Machines first; needs `goals` and, to have numbers, Rankshift or Trakkr connected: a proposed test starts only with the owner's press on exactly what its to-do shows ([Experiments](intelligence.md#experiments-on-a-goal)). Off: nothing runs, no table is made, nothing shows |
| `archive_on_done` | `false` | Marking the last to-do of an email conversation done asks whether to archive the email too, in Gmail accounts with `gmail.modify` and Outlook accounts with `Mail.ReadWrite` ([help](help/inbox.md#archive-the-email-of-a-finished-to-do)). **Settings**, **General** then has Ask, Always and Never. No new permission is asked for, and IMAP mailboxes are never written to. `false`: Gmail with `gmail.modify` archives without asking, as before |
| `inbox_cleanup` | `false` | Inbox Cleanup ([help](help/routines.md#inbox-cleanup)): one routine with four switches and one to-do in place of Newsletter cleanup and Spam cleanup. Those two, on their template's own words, are paused underneath and come back as they were when it is turned off. Nothing is moved, marked or unsubscribed before the press on the to-do, except sure spam with `spam_auto` on: Mark spam then moves it by itself, by that row's rules and limits. At most 28 small background calls a day (spam 24, archive 2, roll-up 2). No new permission is asked for |
| `inbox` | `true` | The owner's [Inbox](help/inbox.md) shows email and chat conversations and shares Done and Snooze with their linked to-dos. Set `"inbox": false` to hide the tab and turn off its API and actions. |
| `doc_pages` | `true` | Keeps the text of the owner's Google Docs and of the Word files in their own OneDrive as knowledge, live and as history ([Documents as knowledge](sources.md#docs)). Set `"doc_pages": false` to turn it off: the kept text is purged, 200 docs a sync, and Docs keeps only comments, shares, suggested edits and reads on demand |
| `gbrain` | off | The [GBrain](gbrain.md) add-on, as **Connect GBrain** saves it |
| `gh` | `gh` | The GitHub CLI the GitHub connection uses |
| `clawhub_registry` | `https://clawhub.ai` | Where Skills searches and reads ClawHub skills |
| `openclaw_config`, `openclaw_workspace` | `~/.openclaw/openclaw.json`, `~/.openclaw/workspace` (or `OPENCLAW_WORKSPACE`) | OpenClaw's config file and workspace |
| `block_key_files` | `false` | `true`: no AI run or OpenClaw chat reads OpenClaw's config (`openclaw.json`, wherever `OPENCLAW_CONFIG_PATH`, the state folder or `openclaw_config` puts it), Codex's sign-in (`auth.json` in `CODEX_HOME` or `~/.codex`) or `~/.aws/credentials`, or a backup copy next to them. `aws`, `codex` and `openclaw` commands keep working. File tools are refused for sure, shell commands by what their text says ([SECURITY.md](../SECURITY.md)). A change works without a restart |
| `ai_chats` | off | Takes in the owner's own ChatGPT and Claude conversations from the separate extension in `extension/ai-chats/`, as they open them. Both services' terms restrict this. See [ChatGPT and Claude chats](agents.md#maintainers-chatgpt-and-claude-chats). |
| `ai_chats_older` | off | With `ai_chats`: that extension offers a switch per site to open the owner's older chats one by one. Both services' terms forbid this and may suspend the account. Only the owner can turn the switch on, in the extension. |
| `coding_chats` | off | Maintainer opt-in for private Claude Code and Codex conversations in terminals, desktop apps, and recognized editor extensions: `{"claude": true, "codex": true, "leave_out": ["folder"], "claude_dirs": ["/path/to/claude-config"]}`. Only JSON `true` enables each reader. Folder names or paths exclude their descendants. Claude Code config folders in the home folder whose name starts with `.claude` are found by themselves; `claude_dirs` adds others. See [Coding agents](agents.md#maintainers-local-coding-conversations). |
| `direct_key_calls` | `false` | `true`: one-shot turns on Included AI, or on a provider of your own with a pasted key, go straight to it instead of through OpenClaw's Gateway ([Direct calls](models.md#direct-calls)). OpenClaw takes whatever that can't |
| `chatgpt_own_sign_in` | `true` | `false` takes The Machine's own official ChatGPT sign-in away here ([Our own sign-in](credential-broker.md#our-own-sign-in)) |
| `chatgpt_own_hosted` | `true` | `false`: the same for a hosted Machine. The hosting service writes it |
| `chatgpt_own_moves` | `false` | Written by the hosting service: this hosted Machine works without OpenClaw once its owner's own ChatGPT sign-in is ready, and To-dos asks them to sign in. On Included AI, with ChatGPT signed in through OpenClaw, it asks for it as the backup for when Included AI is used up. With no AI connected yet, OpenClaw goes off before that first sign-in |
| `chatgpt_own_stands_in` | `false` | Written by the hosting service: Included AI does the work only because this Machine's ChatGPT sign-ins have ended, until its owner signs in again |
| `openai_by` | unset | Written when you pick your AI: `plan` for your ChatGPT plan, `key` for your OpenAI key. With both here, the one you picked does the work and the other never stands in for it. Unset: your ChatGPT sign-in comes first |
| `talk_live_hosted` | `false` | Hosted Machines only, written by the hosting agent: Talk on GPT-Live through the control plane, without a key here ([On GPT-Live](talk-live.md#on-gpt-live)) |
| `talk_gpt_live` | off | Talk on OpenAI's GPT-Live 1.2, straight from the service with a key of its own: `{"key_file": "…", "url": "…", "header": "api-key"}` ([On GPT-Live](talk-live.md#on-gpt-live)). Off, or when it can't start: the Realtime voice through OpenClaw |
| `voice_codex` | `true` | Self-hosted Machines only: [Chat's](main-chat.md) voice on the owner's own ChatGPT plan, through OpenAI's Codex program, which one press downloads ([Through Codex](talk-live.md#through-codex)). `true` goes before a key in `talk_gpt_live`; take it out and that voice is back. `false`: never this way |
| `talk_live_watch` | off | With `talk_gpt_live`: Talk on a watch uses GPT-Live too ([On GPT-Live](talk-live.md#on-gpt-live)). Without OpenClaw it always does |
| `talk_delivery` | off | On GPT-Live and through Codex, the voice stops for a moment before a dry remark, and its pace follows the news ([On GPT-Live](talk-live.md#on-gpt-live)) |
| `admin` | on | While a total has more than one currency, it fetches the European Central Bank's public list of exchange rates (`www.ecb.europa.eu`), once a day at most; the request says nothing about you. What you bought and pay for, read from your own mail: purchases with their invoices, parcels, return and warranty days, subscriptions and utilities. The Machine reads new mail and the last thirteen months of it, the last two months first, then what is paid again and again, then older purchases. Mail that plain rules can't judge is asked about first, by sender: the small model sees a few of a sender's subjects and how those mails start, once each, and a sender that never sells or bills anything is done. An invoice or receipt read before its attached file was gets one more look when the file is there (of the mail read before that existed at most 300, once). Those without an amount whose text does have one beside a currency get another look too, since bills that name several amounts are read better: once, a day after that update, the newest first and at most 60,000 tokens (`assistant raw admin_again_counts` says beforehand how many emails and tokens, numbers only). On your own ChatGPT plan the thirteen months are read call after call, two at a time and at most 2 million tokens a day, so in a day or two; it gives way to what you ask for and to reviews of new mail, and stops while your plan's week is more than 75% used. On Included AI the same, one call at a time, and only while at most half of its month is used. On a Claude plan or a key that is paid per use they take at most 250,000 tokens a day, so up to two weeks. It reads with the small model of your sign-in, or the background model where words cost nothing (a plan, a model at home). A key you pay by use is read with by itself only where a cheap small model is known to be good enough: GPT-6 Luna for OpenAI, Claude Haiku 5.5 for Anthropic, and those two on OpenRouter when the main model is of the same maker, so the thirteen months cost about a dollar at most. On any other key, or when `agents.defaults.models` leaves that small model out, neither the thirteen months nor new mail is read until you press **Start reading** on the page, which says what it costs; another main model asks again. It begins after the first look (a hosted Machine that is no longer new: at a moment of its own within twelve hours) and a hosted Machine rests from 01:30 to 03:30 Brussels time. Either way they stop for good at 1,500 calls or 3.5 million tokens, whichever comes first. After that, and while a plan or Included AI has no room for the older mail, new mail takes at most twelve small calls a day and twelve such questions. What customers order from the owner's own company, and invoices to clients of an accountant (five or more unknown companies, each billed by several suppliers), are left out. `false` turns it off. Ask can then answer "what did my phone cost" or "what do my subscriptions cost a year". It has a page of its own, [Admin](help/admin.md): what is on its way, can go back or is under warranty, and every purchase with search. It makes one kind of to-do, for a parcel three days past the shop's own day with no word since, sends nothing and shares nothing. Connected AIs with Messages on can look things up in it (`list_purchases`, `get_purchase`). `assistant admin count` says beforehand how many messages that is and about how many tokens. `assistant raw admin_why '{"line": "its name"}'` says what keeps a line under Subscriptions and not Bills, and how many amounts an email without one has in its text, without names or amounts |
| `admin_second_look` | on | Once after the update that taught Admin vouchers, inspections, certificates and contract terms: mail it read before is asked about again, by subject, in large batches, and only mail that names a later day and gave nothing then. It only adds. At most 500,000 tokens in all, inside what `admin` may use, one call at a time while nobody is at The Machine. `false` stops it |
| `credential_broker` | `false` | `true` runs The Machine's own sign-in service, the one owner of the ChatGPT sign-in and API keys ([Sign-in service](credential-broker.md)). Needs SQLite 3.51.2 or newer in Python. Off: OpenClaw keeps its own sign-ins, as before |
| `credential_broker_dir`, `credential_broker_window` | `~/.local/state/the-machine/credentials`, empty | The sign-in service's sealed vault, and optional local hours (`HH:MM-HH:MM`) for its renewals. Empty: any time of day, at a quiet moment (never while a to-do run, a review or a chat turn runs) |
| `credential_broker_key` | `~/.local/share/the-machine/credential-broker.key` | The vault's key file when there is no keyring; kept outside the vault's folder |
| `credential_broker_pause`, `credential_broker_resume`, `credential_broker_is_active` | `systemctl --user stop/start/is-active` on the Gateway units, found as onboarding finds them | The commands that pause, resume and check OpenClaw's Gateway around a write into its auth store. A write happens only when the check says inactive or failed |
| `credential_broker_probe_model`, `credential_broker_probe_url` | the model the app runs on the ChatGPT sign-in (models.py), ChatGPT's Codex responses endpoint | The model call on the ChatGPT route that proves a take-over worked |
| `gog_keyring_dir` | gog's own data folder | gog's file keyring, where a Google account's refresh token is |
| `attachment_root`, `open_attachment_dir` | the workspace's `data/assistant-attachments`; the user's runtime folder | Where email attachments are kept, and where runs get readable copies of them |
| `fleet`, `network_urls` | the Network, once paired | A hosted setup's `{"url": ...}` for [The Machine Network](network.md), and more addresses to fail over to |
| `network_keys`, `learnings_keys` | `network-keys.json`, `learnings-keys.json` next to the database | This Machine's Network keys and its team learnings key |
| `started_at` | its first activity | When this Machine started (a hosted Machine's signup) |
| `docs_consent`, `docs_write_consent`, `docs_files_consent`, `docs_files_write_consent`, `teams_consent` | unset | A hosted Machine: set by the control plane once its account page offers the Docs, Docs edits, Sheets and Slides, or Teams consent (`true`, or the providers, like `["microsoft"]`); `docs_files_write_consent` (`["google", "google_pick"]`, once the control plane serves Give access) turns on Sheets and Slides edits, which need no consent of their own (`drive.file`, with Give access per file); `["google"]` alone leaves them off |
| `todo_consent` | unset | A hosted Machine: set by the control plane when **+ Add** can offer Microsoft To Do |
| `ticktick_signin` | unset | A hosted Machine: set by the control plane when **+ Add** can offer Sign in with TickTick |
| `accounts` | `[]` | Sources, below |

For the welcome preset, if you set only one of `linkedin_welcome` or `linkedin_sequences`, that value decides whether it can run. If you set both, either can enable it. Leave both unset to use the default. The welcome always needs your approval before it sends.

### Calendar place search

By default, when you type at least three characters and there are fewer than three local matches, the Calendar
asks `https://photon.komoot.io/api/` for addresses. Only the search text and result limit go out, at most once
a second. Set `"place_search": false` to keep searches local.

To use your own Photon server, set `"place_search": {"url": "http://localhost:2322/api"}` in `config.json`.
Use the full search URL, including the path, without query parameters. If the server requires an API key,
use HTTPS and set `key_env` to the name of the environment variable that holds the key.

```json
{
  "place_search": {
    "url": "https://photon.example.com/api",
    "key_env": "PHOTON_API_KEY"
  }
}
```

The Machine sends the key in the `X-Api-Key` header. If the variable is missing or the server is down, you
still get local suggestions. The Machine won't retry the search on the public server.

### Local Shop prototype

`shop_signin` set to `true` enables the optional Shop connection on a self-hosted Machine. It defaults to `false` and is not offered on hosted Machines. Restart after changing it. The public Shop CLI client is for personal testing only. Set `shop_client_id` to use a different device-flow client enabled for `personal_agent` when one is available.

This setting does not affect checkout without sign-in. See [Shop](sources.md#shop).

## Accounts

Every account has `id`, `service`, `transport` and `boundary` (`work:<Company>` or `personal:<name>`), plus optional `boundary_by` (`owner`: you marked it Work or Personal yourself, in the dashboard or on the setup page; leaving a Work Fleet follows it, see [Fleet](fleet.md#leaving-a-work-fleet-with-your-machine)), `scope` (`work`/`personal`, overrides the label the boundary implies), `poll_seconds` and `exclude` (noise rules, below). An account written before accounts named their service gets one when the service starts: its transport's (`gog` is Gmail, `wacli` WhatsApp), else `gmail`, saved in `config.json`. `config.example.json` has one complete example per built-in source; each plugin in `connectors/` (GitHub, Stripe, X, LinkedIn, RSS) shows its own at the top of its file.

### Noise rules (`exclude`)

A list of rules; an item matching all conditions of any rule is never stored, and stored copies are removed. Conditions: `channels` (Slack channel names), `bots_only`, `packages` (Android package names), `chats` (WhatsApp chat IDs), `senders` (email address substrings), `routine_recurring` (unchanged instances of recurring calendar events), `titles` (exact titles) and `text` (regexes over title and body). A rule with `routine_recurring` only keeps those meetings out of the review: they are still stored and show on the Calendar.

Gmail, Outlook and IMAP still record structured delivery failures from filtered reports. The mail itself stays out of the Inbox, search and reviews. A match in the mailbox's `excluded_terms` leaves nothing, including the bounce.

An existing mail system sender filter gets one quiet catch-up per mailbox, after live sync. It goes back to the filter's saved date, at most 60 days. A filter without a saved date uses the 60-day window.

Built-in noise rules, on top of yours (`"default_exclude": false` on an account turns them off):

- **Android:** the phone's own status notices ("… is displaying over other apps", "Charging this device via USB", USB/wireless debugging, serial console; storage and security warnings still come through). App notifications stay even if one account from that service is connected: the phone may also use personal mailboxes or other workspaces not collected here. When you connect a source that also has a phone app (Gmail, Slack, WhatsApp, …), setup asks once whether to skip that app's notifications; yes adds an `exclude` rule with its `packages` to the Android account, which you can also write yourself.
- **Calendar:** unchanged instances of recurring placeholders: Lunch, Block(ed), Busy, Focus (time), Deep work, Home, Office, Commute, Gym, Stand up / Standup / Daily standup, Happy birthday!. A moved or one-off "Lunch with Ann" still counts.

## Message protection

By default the service encrypts what messages say, from every source, in its database:
subjects, bodies, attachments' names, quoted text and other metadata of email, chats, notifications, tickets,
transcripts and calendar events, plus the text derived from them (to-do text, drafts and their edits, preparation
tool calls and results, why a run stopped and what it asks you, the permissions it asked for, why a review made no
to-do of a message, routines' steps and what they collected, the meeting a to-do came from, Fleet and Network
questions and answers, promises, the line a role was read from, and the messages a profile or roles run reads) and the sign-ins saved with **Save for next time**. The key is
`message-content.key`, next to the
database, readable only by the service user. The dashboard, search, embeddings and reviews work as before: search
uses a keyed hash of each word, and in Japanese, Chinese, Thai and other text written without spaces also of each pair of neighboring
signs, so a word inside a sentence is found (`machine/unspaced.py`; not with protection off).

What the database needs to find a message stays unencrypted: its source, kind and time, its thread or chat id,
sender, recipients and labels, and four routing values: when a calendar event or meeting ends, a calendar event's
status (confirmed, tentative, canceled), the id of the series it repeats in, and whether a chat is one to one or
a group. Names, places, attendees and everything written stay encrypted. An update that adds such a value goes
over the messages already kept once, in the background, after a copy of the database.

**Back up the key with the database.** A backup of the data folder (or your home folder) holds both. Without the
key, the messages in the database and its copies can't be read by anyone, you included. `assistant doctor` and the
dashboard say when the key is missing or readable by others.

A hosting layer can keep the key off the disk: `message-content.key` is then a link to a file in memory (under
`/run`) that the host puts there at each start. Hosted Machines work this way: the control plane keeps the key,
so the disk and its backups never hold it, and deleting the Machine deletes the key, which leaves those backups'
messages unreadable. Until the key arrives the service waits, and says so; it never makes a new one.

### The key in your keyring (Linux desktop)

On a Linux desktop the key can live in your keyring (the Secret Service: GNOME Keyring, KWallet, KeePassXC) instead
of the file, so a copy of the data folder holds no key. It is opt-in:

```
assistant message-key status       # where the key is kept, and whether the keyring looks ready
assistant message-key to-keyring   # move it there
assistant message-key to-file      # move it back to message-content.key (--keep-in-keyring leaves a copy there)
```

Or set `"message_key_store": "keyring"` in config.json: the service then moves it at a start, once the keyring checks
out. It needs `secret-tool` (in libsecret; on Ubuntu `apt install libsecret-tools`) and `busctl` (systemd).

The move tests the keyring first (stores, reads back and removes a throwaway secret), stores the key, reads it back,
checks that it opens your sealed messages and saved sign-ins, and only then overwrites and removes the file.
`message-content.key` becomes a link to a file in memory (`$XDG_RUNTIME_DIR`, emptied at every reboot), and
`message-content.keyring` next to the database says which keyring item holds the key (nothing secret). At each
start the service reads the key from the keyring once and keeps it in memory. A locked keyring is never asked to
unlock: while it is locked or not running yet (at boot, before you sign in), the service waits, says so in its log
and on the dashboard's address, and starts by itself once it can read the key. It never makes a new key.

Moving to another computer works as before: an export opens everything and holds no key. A keyring without a
password (some desktops with automatic login make one) keeps its secrets unencrypted on the disk: the key is then
out of the data folder, but not encrypted at rest. `assistant message-key status` says so.

### What stays readable

The names an AI visibility service gives (the brands it follows, the topics of its questions) stay readable too; the
questions themselves, who their answers name and the pages they cite are encrypted.

Feedback, facts and rules, goals, skills, profile and notes, to-do states and times, errors, sync health and logs stay
readable, for support and to improve The Machine. `python3 learnings.py --database ... --workspace ...` exports
exactly that, without the key. Errors are the code's own line, or what a service answered.

The words of what was learned from messages are encrypted: a Work Fleet's team learnings (also a removed one), what
a learned change replaced and why, what the first look said of someone and you took off, and the lines of a Fleet's
log with its answers. Their kind, Fleet, confidence, state and times stay readable. Without the key they are an error, never an
empty list.

So are the lines of your OpenClaw notes that [Bring these in](intelligence.md#bring-these-in) offers, also a
dismissed one. Their file, kind and state stay readable. A line you tick becomes a fact, readable like every fact.
Without the key the section is not shown, and nothing is read or saved.

Also readable: names, addresses, organizations, sites, labels, projects and roles, which the Graph finds messages by;
your boards, fields, searches and settings; which store and item a purchase was; the name of a kind of conversation a
Shared Graph asks about; and, until they are sent, the sealed envelopes of Fleet and Network messages. Each such column
is in `tests/plain_columns.py` with the reason. A column in neither list, or words in one for codes, fails the tests.

An update that encrypts more goes over the rows already kept at its first start. Backups, exports and copies made
before it, and disk blocks not yet written over, keep what they held.

### Turning it on or off

- It is on by default. To opt out, set `"message_protection": false`. Installs from before it was the default are
  encrypted at their first start after the upgrade.
- A change rewrites the database once at start, when no review, preparation or profile turn is running. While one
  runs, the service waits and restarts itself once it's done.
- First a copy is made, encrypted with the message key in a private folder next to the database. Then the rewrite
  in one step, a check that every message opens (if not, the copy is put back at once), and a wipe of the free
  space. The copy is then overwritten and removed.
- A plain copy an earlier version left behind (`events.sqlite.before-protection`) is removed the same way at the
  next start, once the database checks out. `assistant doctor` says when it can't be.

### Exports and limits

- Exports open the messages inside the encrypted export and leave the key out. An import is encrypted again with
  the new Machine's own key at its next start, so moving between your computer and hosted keeps working.
- The key does not stop someone with root on the machine, who can read it. It stops the database file, its copies
  and tools without the key.
- Also sealed: a phone notification waiting for the app (the Gateway's plugin seals it with the same key) and
  Network replies (one waiting to go out is sealed end to end for the asking Machine).
- The live look at a Preparing to-do's browser stays in memory only.

### Email attachments

- Attachments a Do it run saves (`assistant attachment --save`, Gmail and Outlook) are encrypted with the same key
  in the job's attachments folder (`data/assistant-attachments/<job id>/` in the OpenClaw workspace).
- The run reads a private copy (in the user's runtime folder, in memory, or else `open-attachments/` next to the
  database; mode 700) that is removed once the run has ended. A later run asks for one with
  `assistant attachment --open <path>`.
- Drafts attach them, and sends and the dashboard read them, opened with the key. The draft store keeps its copy
  encrypted too.
- Attachments a run saved with `gog gmail attachment` itself, and those saved before this, are found in the run's
  own tool calls and encrypted in place once it has ended.
- Files a run makes itself (a filled-in form, a CSV, a preview) stay as they are.
- Exports hold attachments opened, like the messages. With protection off they are opened again in place.

### Not covered

Other programs own these: OpenClaw's session transcripts and caches (review and preparation turns
include message text; OpenClaw's `session.maintenance` settings, such as `pruneAfter` and `maxDiskBytes`, bound what it
keeps), WhatsApp's `wacli` store (`wacli store cleanup --days N` drops chats quiet that long) and browser profiles.

## Backup

`backup` in config.json turns on the built-in backup of a self-hosted Machine (`machine/backup/core.py`). It is off until
**Backup** in Settings, General, Export (`machine/app/backup_settings.py`) or `assistant backup setup --repository <where>` sets `{"on": true, "repository": "<where>"}`; `restic` names the
program when it is not on the PATH. The repository is any place restic takes: a folder on another disk, `sftp:`, or a
cloud bucket, whose access keys go in `restic.env` as `KEY=value` lines.

**The recovery key** is made at setup and shown once (`--save <file>` writes it to a file instead; the dashboard offers Print and Save as file). It is not kept
on this computer. New keys have 256 random bits, written in 14 groups of four including the final typo check.
Existing 160-bit keys (nine groups) still work. The repository's password and the key that opens the backed-up messages both come from it, so with
the key alone a clean install can restore. `assistant backup key` makes a new one: the old one no longer opens the
backup, and a fresh snapshot follows. A snapshot from before the change also needs the key it was made with
(`assistant backup restore --earlier-key`).

**What a snapshot holds** is what a full export holds ([Export and import](moving.md)): the databases with their
messages still sealed, settings, keys and tokens, the workspace and OpenClaw's settings and conversations. The
message key is never in it, only its copy sealed with the recovery key. Copies of a database made before a change
go in as snapshots of their own, and only the newest of each kind stays on the disk. A file that is gone by the time it
is packed is skipped. One that can't be read (a container left it as another user's) is left out, and Settings and
`assistant backup status` say how many there are; an export names each one. A database or config.json that can't be read
fails the run. A sparse file keeps its holes, so its copy takes only the space it really uses. Before a run copies
anything it checks that the copies fit on the disk the data folder is on (a database is always copied, other files only
from another file system). When the repository is a folder on this computer, what it grows by (about what the last night
added) has to fit too, and 1 GB always stays free. It looks again before each file it copies. When something doesn't
fit, it stops and removes its copies, and Settings, `assistant backup status` and the to-do below say how much free
space it needs. It also removes the old data no snapshot needs any more, so the next try may fit.

**A journal it can't use stops the restore:** when the newest journal is missing, can't be read, comes from a newer
version, is incomplete (a list missing, or deletions without the key to match them), is older than the snapshot,
is another Machine's (another key for the people deleted), or has lists of connections and exclusions that can't be
opened, the restore stops before anything is put in place and says which. Deleted data and permissions taken back
never come back by themselves. A restore gives the new install a message key of its own, which keys the lists of the
journals it sends; each journal carries that key sealed with the recovery key, the way a snapshot does, so a later
restore opens them. A restore that fails or is stopped with Ctrl+C after it began putting things in place takes it
all out again: the data folder is as it was, the opened export goes, files and folders it added elsewhere go, and
files it wrote over get their earlier copy back (`backup._take_back`). If that take-back fails too, what was there
before stays in the restore's own folder next to the data folder, and the error says where. A crash or power cut
can't take anything back: the next restore first removes what it had opened next to the data folder (not its copies of
files that were here before), and refuses an install that has connected sources by then. The service doesn't start on
one either (`backup.unfinished`): what was deleted since could be back in it, and what waited could go out. Stop the service,
move the data folder aside (keep it until the restore works), then restore again. If it stops at a Telegram or Signal
store the first try left in the workspace, it names the folder: move that aside too. Ids or digests in a journal the
snapshot doesn't hold are skipped.

**A snapshot of a newer version** (its database's schema version) is refused before anything is put in place: the older
version wouldn't know which of its texts are sealed, and those could never be opened again. Update, then restore.

**`--restricted`:** the owner can still restore without such a journal. What of it can be trusted is still applied
(an incomplete journal's whole lists, an older one's deletions and permissions taken back), but the rest of what was
deleted after the snapshot may be back, and the Machine starts restricted: connected AIs are Off, follow-ups and learnings
wait for you instead of going out by themselves, and a Fleet's Always rules ask first. One that follows the Team Graph
is held at Ask me first until you pick Always or Never (`security_levels.hold_for_restore`); brief facts, which have no
Ask me first, go to Never. Shares to the Team Graph (per connection), Finds people on the Network, Can be found on the
Network, Work in the second brain, What other Machines may ask, Looks up work contacts and all that Help improve The Machine
covers are off too. Nothing is deleted: a teammate's own rule stays as it was, and what Help would share waits. Do it, its tools,
coding agents and self-fixes keep what you set. Settings, General, Export, Backup lists each one by name with its value
before, to keep as it is or put back to exactly that value.

**When a night fails** it is tried again after 2 hours, then 4, 8 and 12, not all day long, and still only at the quiet
hour until three days went by without a snapshot. Then you also get one to-do, **Your backup needs a look**, with the
reason; it closes by itself after the next snapshot. A snapshot counts once it is made: when only the clean-up of older
ones fails, that waits for the next night. A restic that was cut off (a power cut, a crash) leaves a lock in the
repository, which each run removes first, only when it is stale (`restic unlock`) and with no other run of ours going.
What a stopped run had put together is removed when the service starts.

**When:** every night at the quiet hour, plus a small journal within ten minutes of a deletion or a permission
taken back. The journal holds no content: digests of the people and messages deleted, ids of facts removed, and
the newest value of each permission. A restore applies the newest journal before the service starts, whatever
snapshot it puts back. It only takes away: what was removed, turned off or narrowed since (a connected AI's access,
area or expiry, a sharing rule, a security setting, a reply sign-in, pairing) is applied. What was turned on or
widened since stays as the snapshot had it. Settings, General, Export, Backup lists each one by name with its value
before the restore, to keep as it is or put back (`machine/backup/review.py`). A sharing rule whose Only
about or Never about list changed since (a name added, dropped or swapped for another), or whose Work-only option
(only people from your work accounts) changed, asks you before each answer until you check it; it has no Put back, since
that would bring the snapshot's older list back with it, so you set it on the Fleet's page. Lists are compared by a keyed fingerprint the snapshot carries. A journal or a snapshot from before
fingerprints can't tell whether a list with the same number of names changed, so every rule with such a list asks
again, and its row says so. And a connected AI moved to the other area
is off until you turn it on again.

**What is kept:** 7 daily, 5 weekly, 12 monthly and every yearly snapshot, the newest 3 before-change snapshots of
each kind and the newest 3 journals. About once a week the data none of them needs any more is pruned. Once a month
restic reads a twelfth of the repository and the newest snapshot's main database is restored into a private folder and
read, then shredded. A database of 64 MB or more goes in cut into pieces of 32 KB, so a night adds about what changed in
it; a restore puts it together again. An app from before this can't restore such a snapshot: use the newest version.

**Connections and exclusions in the journal:** it also holds the connections there are, those whose messages are
kept and the Work Fleets left, as keyed hashes, and the exclusion rules, sealed. The key comes from the message key,
which no journal or snapshot holds in the clear (`backup._journal_key`), so a journal's reader can't test a guess or
read a rule; a restore opens it with the recovery key. A connection removed after the snapshot goes again on a
restore. A Work Fleet goes only when the journal says it was left (`backup.note_left`), never because its rows are
missing; what it brought in goes too, with its own sign-in. Exclusion rules added since are added back; one taken out
since stays. Lists made with another key stop the restore (see above).

**A hosted Machine** is backed up by its server every night (the cloud repository's `cloud/backups.py`), with a
password the control plane keeps. Its owner can hold a recovery key of their own (Make a recovery key in Settings,
General, Export; `backup.hosted_key`): it is made on the Machine and shown once, so the server never sees it. The
Machine seals the message key with it next to the database, where the nightly backup takes it, and leaves the
repository password derived from it in `.<data folder>.backup/owner-key.password` for the server's agent, which adds it
to the repository as a restic key of its own before its next backup and removes the file. A new key replaces the one
before it; the control plane keeps only the newest owner key when it thins the backups out.

A hosted Machine keeps the same journal. The app writes it (`backup.hosted_journal`) and the server's agent sends it to
the Machine's own repository, at most every 30 minutes and only when it changed, as a snapshot tagged `journal`. A
restore puts back the newest nightly snapshot and moves its app to the release the control plane offers, then the
app checks and applies the newest journal (`backup.apply_hosted`; one from before the snapshot changes nothing, whole
or not) before anything starts: what was deleted or taken back since that night stays gone. A journal it can't fully
trust stops the restore before the Machine starts, unless support chooses a restricted restore. Not covered: a change
in the last 30 minutes before the server was lost, what a restricted restore can't trust, and connections removed after
a change of the message key.

| Command | Does |
|---|---|
| `assistant backup status` | On or off, the recovery key's id, the last runs and the last failure (no content) |
| `assistant backup setup --repository <where>` | Make the repository and the recovery key, and turn it on |
| `assistant backup now` / `check` | A snapshot or a restore check right away |
| `assistant backup key` | A new recovery key in place of the current one |
| `assistant backup restore --repository <where>` | With the service stopped on a clean install: the newest snapshot back (`--snapshot <id>` for another; `--restricted` to go on without a journal it can use) |

Next to the data folder, `.<data folder>.backup/` holds the repository's password (owner-only, derived from the
key), `restic.env` and `state.json` (times, snapshot ids and sizes of the last runs). Nothing in it goes into an
export or a snapshot.
