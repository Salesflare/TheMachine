# Architecture and reviews

[Documentation index](../README.md). Current reference; dated repair evidence lives in [History](history.md).

## Architecture

```text
Gmail · Google Calendar · Outlook · Outlook Calendar · Other email (IMAP) · Other calendars (CalDAV, ICS, Exchange) · Slack · Salesflare CRM
Android notifications · Browser history · Obsidian · WhatsApp · Telegram chats · Signal chats · iMessage (Mac) · OpenClaw Gateway
plugins: Docs · GitHub · Google Meet · Google Search Console · Google Tasks · Granola · Fireflies · Intercom · LeadDelta · Linear · LinkedIn · Microsoft Teams · Microsoft To Do · Notion · Rankshift · RSS · Salesforce · Shop · Shortcut · Stripe · TickTick · Todoist · Trakkr · Trello · Web page · X · Zoom
                │  (read-only collectors, one thread and checkpoint per account)
                ▼
assistant.py (systemd user service) → private SQLite + full-text search, local API on 127.0.0.1
                │
                ▼
OpenClaw main agent, isolated review turns started by the service → to-dos
                │
                ▼
Telegram bot (via OpenClaw) ⇄ owner decisions ⇄ dashboard on your tailnet · `assistant` CLI
                │
                ▼
A draft made ahead → one model turn when it is a plain reply with everything at hand (`one_turn_replies`, off by default; with `one_turn_lookups` also after a few fixed lookups and a second turn; with `draft_on_open` when the owner opens the to-do). Do it, a Change and any other draft → an isolated preparation turn of the same agent → result, draft + Send, or blocker
```

| Path | Role |
|---|---|
| `assistant.py` | Collectors, SQLite store, local API, dashboard server, Telegram outbox, review and preparation workers |
| `dashboard.html` (its main script in parts in `dashboard/`, served as one page), `sw.js`, `manifest.webmanifest`, `brand/` | Owner dashboard and installable web app |
| `cli.py` | The `assistant` command line |
| `next_actions.py` | Approved sends: email (Gmail through `gog` or the token broker, Outlook through Microsoft Graph, other mailboxes through their SMTP server with `machine/sending/smtp_mail.py`), Slack direct messages (Sign in with Slack, or Maton), Intercom replies, Teams chat replies (Microsoft Graph, through `machine/sending/teams_send.py`), LinkedIn messages and X replies and DMs (OpenClaw browser), WhatsApp messages and files (`wacli`, through `machine/sending/whatsapp_send.py`), and Telegram and Signal messages (the outboxes of `telegram_mirror.py` and `signal_mirror.py`); calendar changes and doc writes go through `machine/sending/calendar_writes.py` and `machine/sending/doc_writes.py` |
| `machine/runs/preparation_state.py`, `machine/setup/rollout_health.py` | Preparation bookkeeping and health checks |
| `retention.py` | Nightly housekeeping: old sync history and preparation logs go, free space goes back to the disk, local database copies rotate |
| `openclaw-plugin/` | `personal-assistant-bridge`: the `assistant_signals` tool (and `assistant_bug_report`, which only writes up a bug report, for main chats on other channels; `assistant_memory`, which reads back what was learned, and `assistant_forget`, which forgets one fact the owner asks it to, `assistant_routines`, which lists, adds and changes their routines, and `assistant_page_watch`, which watches a web page for them, for the owner's own main chat; `assistant_browser_step`, fast browser steps for Do it unless `fast_browser` is off, `fast-browser.ts`), Telegram buttons and replies, Android feed capture, review/preparation guards |
| `openclaw-plugin/keep/` | `the-machine-keep`: what stays in an OpenClaw that is the owner's alone (`assistant openclaw unused`): blanks keys in its saved chats and keeps runs off key files, with the code of `openclaw-plugin/` |
| `helpers/` | Small Node helpers the service runs, most of them calls to the OpenClaw Gateway (`helpers/openclaw-root.mjs` finds the installed package). The same names at the root only start the moved helper, for a service still on the release before an update; they go on 2027-02-01. `preparation-status-service.mjs` stays running and answers status checks with `preparation-run.mjs`'s own code (`machine/run_status.py`) |
| `pins/` | What The Machine pins outside its own code: OpenClaw's npm checksum (`openclaw-pin.json`, `machine/setup/openclaw_pin.py`), the wacli, signal-cli and Telethon builds with their sha256 (`wacli-pin.json`, `signal-pin.json`, `telegram-pin.json`, `telegram-requirements.txt`) and the voice packages (`voice-requirements.txt`), and The Machine's own engine (`engine-pin.json`: built from `engine/` by `.github/workflows/engine.yml`, installed by `machine/engine/release.py`) and the program and model for search by meaning (`search-pin.json`: the program is built from `search-core/` by `.github/workflows/search.yml`; `machine/app/search_files.py` fetches both while `meaning_search` is on, with the terms of its maker, `Gemma-Terms.txt`). Data only, no code. The hosted service reads `pins/openclaw-pin.json`, and the root path for releases from before this folder |
| `extension/` | The Machine for Chrome (Chrome and Edge, a Firefox manifest beside it): the owner's Machine browses in their own Chrome, in tabs the extension opens for it (`control.js`, `chrome.debugger`; the Machine's side is `machine/browser_control.py`), and, if they turn it on, it sends their browsing history to Browser history (`machine/sources/browser_history.py`); its store listing in `extension/STORE.md`; `extension/tasks/` is The Machine: Tasks, a separate extension that puts The Machine's buttons on tasks in Todoist, Microsoft To Do and Google Tasks on the web (`POST /api/tasks/extension`, its listing in `extension/tasks/STORE.md`); `extension/ai-chats/` keeps the ChatGPT and Claude chats the owner opens, behind the flag `ai_chats`, and opens older ones by itself only once they turn that on (`ai_chats_older`) and in no store (`POST /api/ai-chats/extension`, `machine/sources/ai_chats.py`) |
| `integrations/browser-lease.py` | Shares the OpenClaw browser between concurrent Do it runs; the service claims and releases it for them (`hold_browser_lease` in `machine/app/browser.py`) |
| `browser_viewer.py`, `deploy/browser/` | Optional: a browser of its own on a virtual display that you watch and use from yours (noVNC, 127.0.0.1 only), and bringing a tab to the front on a desktop |
| `machine/sources/mail_attachments.py` | Email attachments a preparation saves: encrypted on disk with the message key, a private readable copy for the run, encrypted in place after runs that saved them with `gog` |
| `machine/setup/browser_login.py` | The sign-in dialog: fills a sign-in page in the assistant's browser with what you type on the dashboard, and keeps saved sign-ins encrypted, several accounts per site, each bound to its exact origins |
| `machine/setup/login_import.py` | Import sign-ins from a password manager: reads a CSV export (1Password, LastPass, Bitwarden, Chrome), the download from a manager's export page in the Machine's browser (read once, then deleted) or a signed-in `op` or `lpass`, then keeps only what the owner ticks |
| `machine/sources/login_export_mail.py` | The link in a password manager's "verify export" mail, for an export the Machine is running: only mail since its click, from the manager's own domain, its https link on the manager's own hosts |
| `machine/setup/login_export_guide.py` | Clicks a password manager's export page on to its export step once the owner signed in, with a fixed script (never the model); sign-in, 2FA and the master password stay the owner's, and nothing from the page leaves it |
| `integrations/browser_cdp.py` | Talks to a browser's DevTools address directly, for the LinkedIn and X readers when one is set |
| `deploy/cdp-relay.mjs` | Optional: one shared DevTools connection to your desktop Chrome, so its Allow prompt comes once per Chrome start ([sources](sources.md#your-own-chrome-one-allow-prompt)) |
| `AGENTS.md`, `PREPARATION.md` | Instructions the plugin gives the agent for reviews and for Do it runs (templates; see below) |
| `source-notes/` | How to read each connector, one file per service; a review or Do it run gets only the notes for the sources this Machine has connected |
| `install.sh`, `installer.py` | Install, upgrade and uninstall |
| `config.example.json` | Every configuration key with example values |
| `machine/search/embeddings.py` | Optional related signals by meaning, through a local embedding server or the search program |
| `search-core/` | The search program (Rust, `meaning_search`): makes the vectors of search by meaning on this computer, in a little memory, and its model file from the published one |
| `machine/search/compare_orders.py` | Counts which of two orders of search is better on real use, numbers only |
| `machine/graph/core.py` | People and projects: a living graph rebuilt from signals, to-do decisions, project labels and merges |
| `machine/knowledge/core.py` | One brain behind every surface: who someone is, their latest messages, what is open with them and when you last talked, the same for the chat, Talk, connected AIs and the Graph pages, under each caller's rules (see below) |
| `machine/people/crm.py`, `machine/people/crm_import.py`, `machine/people/crm_fixes.py` | The Graph as a CRM: owners, change history, filters and sorts done on the Machine, merged organizations with several websites, and CSV import with undo, easy fixes shown before and after, and a check by the owner's model (an `import` agent run that sees headers, a few values and unclear cells) |
| `machine/voice/voice_input.py`, `machine/voice/voice_worker.py`, `machine/voice/tiny.py`, `machine/voice/pauses.py`, `pins/voice-requirements.txt` | [Voice input](voice.md): the mic in the dashboard's message boxes; speech to text with OpenAI when the Machine has it, else on the Machine (faster-whisper in its own virtualenv, without its media decoder, prepared ahead of time once the Machine is live and quiet) |
| `machine/voice/voice_labels.py`, `machine/voice/voice_labels_worker.py` | [Voice labels](voice.md#voice-labels-listen-all-day), an owner-only experiment: who said what in Listen all day's transcripts, told apart by voice on the Machine, in Voice input's virtualenv |
| `machine/talk_live.py`, `helpers/talk-live-run.mjs` | [Talk](talk-live.md): a spoken conversation in a to-do's chat with OpenAI's Realtime voice, started by the Gateway (ChatGPT sign-in or API key); read-only tools, requests to the to-do's chat, a send only after a confirm question and a clear yes (with Undo), the transcript kept in the chat |
| `machine/people/crm_fields.py` | Custom fields per record type (text, number, date, choice; values sealed at rest) and tags, kept through rebuilds and merges |
| `machine/fleet/meet.py`, `machine/app/meet.py` | [Scheduling between Machines](scheduling-between-machines.md): a meeting request asks the other person's Machine, and **Book it** writes the owner's own calendar |
| `deploy/` | Example systemd units (the service, an optional local embedding server) and Caddyfile |
| `tests/` | Offline tests (`test_*.py`, `test_*.mjs`), run by `scripts/test.py` from the repository root |

This table lists the main pieces. Every module, and where new code goes: [Code map](code-map.md).

Python's standard library and SQLite are enough: no database server, queue, web framework or extra scheduler. Runtime data lives in `~/.local/share/personal-assistant/`: `config.json`, `events.sqlite`, tokens and receipts.

**Data model.** The main tables are `events` (with an `event_search` full-text index), `checkpoints`, `sync_activity`, `analyses` (reviews), `review_runs`, `suggestions` (to-dos), `decisions`, `deliveries` (the Telegram outbox), `preparations` and `action_jobs` (approved sends).

- Provider IDs deduplicate events per account. A changed event gets a new version and becomes reviewable again.
- Each source page commits its events and next cursor in one transaction, so a crash replays the page instead of losing or duplicating it.

**One brain.** The chat's tools, Talk, connected AIs (MCP) and the dashboard ask the same questions about people,
organizations and projects. `machine/knowledge/core.py` answers them once:

- `find` and `record`: a name, address, handle or phone number, however it is written;
- `latest_messages`: what the record's Graph page timeline shows (every merged identity, an organization's people,
  never a meeting ahead);
- `search_messages`, `open_with` (promises both ways and open to-dos, an organization's people's too) and
  `last_contact`.
- `recall`: what the owner said in earlier conversations and the notes, through OpenClaw's memory search
  (`helpers/memory-recall-run.mjs`). Only for a caller that sees everything: transcripts carry no area to cut them to.

A `Caller` carries the rules. The owner sees everything. A connected AI sees its connection's area, never the owner's
own record or a teammate's, and no message the app holds back. Surfaces only format the answers.
`tests/knowledge_eval.py` asks every surface the same questions over the sandbox. MCP uses a stored read grant with
Messages on, so a refused request fails the eval just as a wrong answer does. The optional database audit puts the
test grant and its Activity in a disposable snapshot and leaves the input database unchanged.

**Boundaries.** Every account has an explicit ID and `boundary` (`work:Acme`, `personal:me`, `owner:system`…). Every personal source joins `personal:me` (older ones may keep a source's or a family member's name, as `personal:phone`; only Personal counts). Every read names its accounts explicitly; app names and chat labels never decide which company an item belongs to. A to-do's area follows its accounts (`machine/todo_areas.py`), with one exception toward the safe side: a matter of the owner's own life on a work mailbox (the review's `personal`, or only Family, Friends or relations on it) is Personal from the start, with the Personal area's accounts or, without one, pinned Personal on its own mailbox. Either way no Work Fleet sees it, and its reply goes from the mailbox its thread came in on, also one labeled Work. That is one rule for every to-do (`next_actions.reply_home`): a reply goes where its thread lives, whatever the area, also after a move, so a work matter from a personal mailbox or chat replies there too. Work or Personal decides filtering and sharing, never the reply channel. A to-do the owner adds without an area never lands on the Machine's own source (`owner:system`): it takes their only area, or the one its people point to (`owner_card_area`); otherwise it stays unplaced until the review places it by meaning, the message linked to it does, or its run moves it there by itself (`owner_area_open`). A run may search mailboxes live for older mail (`events` with `mailbox:true`, `App.mailbox_lookup`): read-only, the owner's own mail accounts only, never a Fleet-shared one; what it finds is kept as reviewed context.

### On this computer

`assistant open` opens the dashboard at `http://127.0.0.1:8787` (the service's `port`) in a browser on the computer The
Machine runs on, without Tailscale (`machine/web/local_sign_in.py`). Self-hosted Machines only. A first guided
install ends with it (`assistant open --if-browser`, which does nothing on a computer without a browser, such as a server).

- **The link** works once, for 2 minutes. The CLI gets it from the service with the service's own token. Its secret comes
  after the `#`, so no request or log has it. Where the service can't tell which account a connection comes from (macOS, WSL),
  the link goes to the browser through a file only you can read, because other accounts can see a program's arguments.
- **The session** is a cookie no script can read (HttpOnly, SameSite=Strict), for 30 days after its last use.
  `data/local-sessions.json` (0600, in no export) keeps only digests. `assistant open --sign-out` ends them all,
  and any open view of the Machine's browser with them.
- **Only this computer.** The address must be exactly `127.0.0.1:<port>`. A request that a proxy passed on, or that another
  page sends, never counts, and a Tailscale login means nothing here. On Linux, other accounts' connections are refused
  too. On WSL they aren't checked, because the browser is on Windows; on macOS they can't be, so there the cookie alone
  decides.
- **By number, not `localhost`.** A browser tries `::1` for that name first, where another account on the computer could
  answer instead. `http://localhost:<port>` only forwards to the number.
- **Known limit.** Don't use this address on a computer you share with people you don't trust: another account there could
  answer in the Machine's place while the service is stopped, or get your cookie when you open its own page on `127.0.0.1`
  and use it where connections can't be checked (macOS, WSL, or a Linux that hides `/proc/net/tcp` from the service).
- **macOS and WSL** are not tested yet.
- **Connecting an AI** still happens at the dashboard's https address. The consent page doesn't exist here.

### On the device

The dashboard opens from the device and then refreshes. Until the first real data is known it shows a quiet outline of the to-dos (as many as last time, never their content). The outline holds the page's shape: the head over the to-dos keeps its place, and the parts for what can stand over the to-dos (the mail check's line, a milestone, the row that names more than three extras) are fetched with the page and in the first drawing. What only some owners have over the to-dos keeps the place it had on the last load on that kind of screen: a new owner's hello, the setup to-do, and Talk and the Fleet in the sidebar (only their sizes and whether they showed are kept in the browser, never their content). So the to-dos don't jump when they come in. Only the very first load in a browser can't know those yet. "All clear" shows only when the Machine itself says there are no to-dos, never from a kept copy.

- **The page.** `sw.js` keeps a copy of the dashboard page (the app shell) and every brand image and font (Inter's Cyrillic letters once a page has shown them), and opens the app from them. It stores all of them as soon as it runs, so offline looks the same as online.
  - The copy keeps the page's own security headers, so no other page can put it in a frame either.
  - The page never holds the CSRF token: the server leaves it out, and the service worker takes out one an older page still had. The page gets it from `api/session`, and a change waits for it.
  - On each start it first asks the Machine for the page with the copy's ETag and waits up to 1.5 s. A 304 opens the copy. A new page (a release) opens that page and replaces the copy, so a start or reload after an update never shows the old version.
  - Offline, or without an answer in time, it opens the copy at once and the answer replaces it later. The page then sees the new release in `api/status` and loads it as soon as nobody is using it (also in a background window nobody used for 45 s). A new release drops the copy before the page reloads.
- **The data.** The last to-dos (`api/status`), what was learned (`api/learned`, asked for after the first list and only when it changed), the open to-do's chat and the Graph's overview and the first page of each list are kept in IndexedDB.
  - Encrypted with AES-GCM under a non-extractable key that never leaves that browser's IndexedDB, each row bound to its name and owner.
  - Keys that look like secrets (`csrf`, `token`, `*_token`, `password`, `*_key` and the like) are removed first.
  - Read-only copies older than 7 days are dropped, one row is at most 3 MB, and read-only copies are trimmed within an 8 MB budget (oldest first). Waiting owner changes, unsent chat drafts and unsent messages are not evicted by that rule; they stay until sent, canceled or signed out.
  - Saves snapshot their input and commit in order for each record, so an older slow encryption can't replace a newer copy.
  - A database the browser can't open (the Linux app went from the system's WebKitGTK to an AppImage with an older one, which can't read the newer file) is deleted once it has failed for over a minute, and a new one starts. A shorter failure deletes nothing.
- **Pressed again.** People, Organizations and Projects, **Mine** and **Team**, show at once what the page already holds, while the Machine is asked for what changed since (`?since=`). After any change made on that page, a press waits for the live answer, so nothing just kept private shows again.
  - The team's lists are fetched ahead once Mine is drawn and the page is quiet, where someone has pressed Mine or Team before. Without them, a press says Loading.
- **A moment ago.** The page's first `api/status` read may get the status the Machine built less than 3 minutes ago, marked with its age, and never one from before a restart or update. The page shows it as a kept copy and asks for the current one right after its first paint; to-dos that changed or closed meanwhile update in place, and every action is checked by the Machine as always.
- **Compressed.** The page, `sw.js`, `api/status` and the other data answers go compressed (Brotli when the Python module is there, else zstd on Python 3.14+, else gzip; the browser's `Accept-Encoding` decides), with `Vary: Accept-Encoding` and an ETag per coding that still gives a 304. Only answers without a secret are compressed: a secret compressed next to text an outsider can influence (an email's words on a to-do) could be guessed from the size (BREACH). So the page carries no CSRF token, and `api/session`, file downloads, the browser view and streams go as they are. `api/status` also leaves out what the to-dos never read (a finished review's signal list, saved pre-close state).
- **Whose.** The page (and `api/session`) carries `cache_scope`, an HMAC of the Machine's token and its owner that says nothing about either. A different scope (another owner, or a new Machine) wipes what the device kept.
- **Wiped** on Sign out (before the sign-out request goes), when the session is gone (the sign-in gate's redirect or a 401/403 on `api/status` or `api/session`, also seen by the service worker), and on another owner. Nothing is kept inside a frame (the site's demo).
- **Stale.** A kept copy shown while the Machine can't be reached says so at the foot of the sidebar: "Offline · updated 10:42". A bar over every view says it too ("Offline. Showing what was here at 10:42.", or "Your Machine is restarting."), with how many changes wait and Try now. A self-hosted Machine answers its owner over their tailnet only, so when a call to one gets no answer at all (not a server's error, the device online) the bar says "Can't reach your Machine. Tailscale may be off on this device." instead, with Open Tailscale on a phone: the Android app opens Tailscale itself (`machinePhone.tailscale`), else its store page. A hosted Machine (`manage_url`) keeps the plain line. One failed or slow call (often the first after reopening the app on a phone) is not offline: the kept copy shows quietly and a retry follows in a moment. Offline shows when the device has no network for over a second, or when calls keep failing for about 4 seconds. A restart the Machine reports shows at once. Slow is not offline either: a call that waited 8 s or more and then broke, or a gateway's 504, while the Machine answered in the last 2 minutes or its host answers (`manifest.webmanifest`), only shows a quiet "Your Machine is slow to answer." where "Updated" goes, as does a read still waiting after 8 s. What is on screen stays, a change still waits like offline, and a toast for it is quiet, without Report a bug. A status read or a decision that gets no answer at all within 45 s (a connection that died while the phone switched networks or VPN) ends as offline and goes again, and the device coming back online or Try now ends one already waiting 8 s or more at once (a call just started goes on, so resume events still share one status read), so a call that never settles can't keep the page offline. The read of the session ends the same way, and any call whose answer starts and then stops coming (a Machine restarting halfway through it) counts as cut off after 45 s. Any answer from the Machine ends offline.
- **Calendar.** Each week the Calendar read is kept the same way (`cal:<monday>`), so it opens offline with the meetings it had.
- **Waiting changes.** Offline (the browser says so, or a request fails with no answer or a 5xx), the owner's own decisions on a to-do wait on the device instead of failing: Snooze, Not needed, Mark done, Reopen, and a note or chat message to The Machine without files (`decide`).
  - Each is kept encrypted with the rest (`outbox`) and shown on its to-do or in the chat as waiting, with Cancel. A canceled chat message goes back into the box.
  - They go by themselves, oldest first, when the Machine answers again: the `online` event, the next good `api/status`, or a retry that waits 2 s, doubling up to a minute, with jitter.
  - Each carries its `decision_id`, so one sent again after a lost answer is saved once. One the Machine refuses (the to-do is gone) is dropped and explained, never called saved; its unsent chat text returns to the draft.
  - A waiting change is acknowledged only after its device-storage transaction commits. When storage is unavailable, the page says to keep it open: the change is in memory, not durable.
  - Nothing that goes to other people ever waits. Send (`confirm_action`) needs the Machine to answer while the owner looks, and says it is offline.
  - A change that has no CSRF token yet (a page from the device) fails at once when the browser is offline, and waits up to 8 s for `api/session` when only the Machine is away.
- **Typing.** A chat message being typed is kept per to-do (`chat-drafts`, encrypted, saved a moment after typing stops and on leaving the page), so a reload or a lost connection never loses it; sending it clears it. It shows in and goes to that to-do only, also when another chat is open by the time it is sent or refused.
- **A calendar change is edited on its to-do** (`dashboard/todos-cal-edit.js`), as a draft is: the press first saves what the form shows with `revise_draft` and its `event` (`calendar_writes.revise`, only the fields that changed), which gives the step a new revision, then approves that one. So another tab's older version can't be added, one whose outcome is unknown can't be edited into a second event. Guests join or leave in the Invite field, the Calendar page's own (`dashboard/calendar-invite.js`), only on the owner's own calendar and an event they organize; who it offers with one press (`calendar_guests.usual`) is read from past events and stored nowhere. Its `draft_edits` row has kind `calendar`, which nothing learns writing from.
- **Unsent messages.** What the owner typed into a message and didn't send is kept as one record (`kept`, encrypted, `dashboard/todos-kept.js`): a new email, any draft in the send dialog (the subject, From, recipients and Ask for changes with it) and a follow-up edited in its review. A reply is kept by its conversation, never by the name shown: two chats can share one.
  - Only the difference from the draft is kept, saved on each change, for 30 days after the last one and at most 40. Nothing of it goes to the Machine, a log, the address or the cloud. `localStorage` holds only the flag `kept`, so the part loads at once on the next start.
  - The boxes that ask for a line are in the same record (`data-keep` in the markup, `dashboard/todos-kept-box.js`, its own part): New to-do with its chips, Ask for changes and Answer on a to-do, in its chat and in Go through, the follow-ups' Ask for changes, and an Ask to review's note, edits and comment. A key names the question or the review, so text never moves to another one. The last typed counts, and a box nobody typed in follows. Cancel and Discard drop it, Undo brings it back.
  - Each entry names its message (the to-do, the kind and its place, or the new email's address) and the draft's revision it was typed on. On another revision the Machine's draft shows and the typed text waits beside it. Tabs read before they write under a Web Lock and tell each other, so different text in two tabs stays as two versions.
  - It never sends. Where a draft would go out without opening it (Go through, the follow-ups' Send), one with typed text opens its editor instead.
  - It ends on Discard, when it is sent or saved as a new revision, and when the status shows the message went out from elsewhere. Where nothing can be sealed (a frame, plain http), it lasts while the page is open.
- **Reconnecting.** `api/status` is retried after 2.5 s, doubling up to 30 s with jitter (or the server's `Retry-After`), and at once when the browser comes back online or the owner taps Try now.

The copy protects against someone reading the browser's files (a lost laptop's disk, a backup). Anyone using the unlocked browser profile itself sees what the dashboard shows anyway, so on a shared computer sign out when done.


### The desktop robot

The desktop robot (a prototype; the app, its install and its releases are in [desktop/README.md](../desktop/README.md))
shows a to-do's notification in a small bubble instead of its computer's browser, never next to it
(`machine/delivery/desk.py`). Whether something notifies is decided before: hours, the day's cap, a
dashboard in use, the kinds turned off, hidden text.

- **No channel of its own.** It reads `api/status?look=1` every half minute for its dot (that opens nothing: no visit,
  no to-do seen). `desk=` (its random id) and `up=1` (it may speak) add what waits for it to that answer, as
  `notices` (ids and the snooze choices; the words come from `api/notice`, as for the phone app) and `meeting` (one that
  starts within 10 minutes and has a briefing: `machine/briefings/prep.py`; its first guest as `who`, its own name as `title`).
  `desk=` alone, also while it may not speak, gives `call`: a Zoom, Meet or Teams meeting on the calendar going on now
  (or starting within 2 minutes), for the app to offer recording it (`desk.call`), unless that service's own notes
  already come in (Zoom's come only for meetings the owner organizes). A recording it makes goes through the watch's `wear_meeting_chunk` and `wear_meeting_finish`, with
  `via: desktop` and that meeting's `event_id` (`machine/app/wear.py`).
- **Which browser is its computer's.** It opens the dashboard with `?desk=<id>`; the page says its push subscription
  with `push_desk`. Unknown: the robot stays quiet while a browser that may be on it has notifications on: one on the
  same system (`on=`; what each browser runs on is kept with its subscription), and not on another robot's computer.
  Without the robot the app asks the person (`browser` in the answer), and says when none is here (`none=`).
- **Nothing lost.** Its next look names what it got (`got=`); until then it gets it again, and says it once. Not named
  in 90 seconds, or the robot went quiet before: that computer's browser gets the push after all. Without notifications on in that browser it waits 15 minutes for the
  robot (its box was open, something was full screen). Phones and other computers get theirs either way. What it names
  was shown on a computer: its waiting email goes, except for what's urgent or due today (`notify.reached`).
- **A raised hand** (`robot_invites`, `machine/delivery/hand.py`; the rule is `notify.invites`): the same notification as an invitation into Chat.
  It is offered to one robot while the notification stays queued. Named in `got`: nothing else buzzes. Not in 90 seconds, or `up=0`, or a dashboard
  in use: the notification goes its usual way. Which hands there were is one row of `notify_prefs`, so a restart in the middle loses nothing. A
  robot that knows hands sends `hand=1` and `there=1` (somebody touched the computer since its last look); one without them only gets a hand for
  what wouldn't have buzzed. With the flag on a run also says when its work came to nothing (`nothing:true`, kept in `outcome`): no hand then. The next
  morning summary leaves out what was opened by a hand (`App.without_opened`), except what is due that day.

## Reviews

### How a review runs

The service starts reviews itself (`review_worker.enabled`). When at least `min_signals` wait (40 by default), or the
oldest signal from a person has waited `max_wait_minutes` (15), it starts a review run: batched calls to the model
(below), or, when the run has things to look up, one isolated turn of your main agent,
`agent:main:assistant-review-signals-<run>`, with message delivery off.

- **Automated signals wait for a batch.** Each review pays a large fixed start, so newsletters, notifications,
  receipts, marketing, no-reply senders, other apps' Android notifications, Slack bots, payment events and failed CI
  runs don't start one on their own: they join the next review, and start one only after `batch_wait_minutes` (45),
  so their to-dos are there within the hour. No model decides this (`machine/store/review_wait.py`): List-Unsubscribe,
  List-Id, Precedence and Auto-Submitted headers, Gmail's categories, the sender's address and the Graph's mailings.
  The owner's own mail, every reply, someone in the Graph, chats, calendar changes, a time-sensitive title and
  anything unsure go as before.
- **A review sees what came after a chat message.** Next to the earlier lines (`earlier_in_conversation`), a chat
  message carries up to three that came after it in that chat and are already in (`later_in_conversation`), so an
  answer an earlier review read still counts: one that settles it means no to-do, one that leaves the owner a step
  still does. Chats are reviewed as fast as before; when the owner answers after the to-do came, it closes by itself
  (`answered_soon` right after the read that brings their reply, for a reply to-do; the next review's `looks_handled`
  for the rest), with Undo.
- **A review sees where an Intercom conversation stands.** One line (`latest`) says whether the team answered the
  customer's last message or closed it, who (the owner or a colleague) and when. It comes only from what Intercom says for
  certain: a note, a bot or an automatic message is no answer, and a conversation Intercom cut off gets no line. A
  batched review can't look that up; before, it had to find it among the conversation's parts (`intercom_latest` in
  `machine/store/review.py`).
- **Another customer's news closes nothing.** When a review says a to-do looks handled, dropped or paid, the messages it
  names must have something in common with that to-do: a thread, person, organization, project or number (an invoice, an
  amount), or one side's words name the other (`machine/store/whose_matter.py`). A colleague who names the customer or a
  bank that names the invoice counts. When everyone who can be read from the messages is someone else, the review is told
  so and the to-do stays open; when nobody can be read, as from a signing service, nothing is refused. Names are compared
  whole ("Unit 7" is not "Unit 67"). Between two organizations a first name or "Support" alone says nothing, while the
  same full name at another address is the same person.
- **Another customer's news rewrites nothing.** When a review puts messages on an existing to-do, open or closed, that is
  about someone else, the save makes them a to-do of their own and leaves that one as it reads (`own_todo` in
  `machine/app/review_saves.py`, `whose_matter.apart`). A Stripe event updates only a to-do that already rests on an event
  of the same Stripe customer; when that customer isn't known, it gets its own. Mail, chats and support conversations are
  judged by what they have in common, as above. Words that still name only the first customer are told back, not saved. The same holds the other way: words about somebody in another open to-do never go over a to-do that is already right for these messages (`whose_matter.words_of_another`). The next payment or message of the same customer still updates theirs.
  A review that marks a to-do done on a message, while it says that to-do covers the message or put the message on it, is asked once; said again, the mark comes off.
  A review that gives a message no to-do because an open one covers it is asked once more when that one is about someone else, or, in our own engine, lacks an amount, date, time or number the message gives (`review_who_next`, on).
- **A first pass sets the clear ones aside.** It reads the first 400 characters of each, and of a long one also what it says further on
  with a day, a time or an amount in it (at most 400 more, picked by code); a review's title line for bulk mail (its first 200 characters) carries the same. While they wait, those automated signals are sorted in batches of 40 by
  the sign-in's small model (`models.small_model`: GPT-6 Luna on a ChatGPT sign-in, Claude Code's `haiku` on the
  Claude CLI route; none on other providers), one call a minute at most, within the same usage pacing as reviews of
  new signals. What clearly needs nothing (a newsletter, marketing, a digest, a social network's activity, a routine
  receipt, an app's status) is marked reviewed without a review turn: it stays stored and searchable, the Graph,
  local embeddings and the routines read it as before (they read signals by time), and the weekly recap counts it as
  checked. The model only names what to set aside, judged by meaning: a person writing, a bill due, a security alert,
  a delivery problem, a sign-in code and anything unsure go to the review, and so does whatever it didn't sort (a
  failed call, a reply that isn't one, a review's running claim). Never sent to it: anything plain code doesn't call
  automated, mail in a thread the owner wrote in or on an open to-do, a message an open to-do waits on, a signal put
  off before. Each sort is kept per signal version in `first_pass` (for good with `keep_experience`, else 30 days), without message text
  (`machine/store/first_pass.py`, `machine/app/first_pass.py`). Before the first review, and with
  `review_worker.first_pass: false`, every signal goes to the review as before. The missed-work audit samples the
  skips too ([intelligence](intelligence.md#missed-work-audit)); a skip the owner calls a miss is kept, and its
  sender's signals then go to the review without the small model.
- **Removed stays removed in other words.** A fact, rule or promise read again from a note or message the owner
  removed one from asks the same small model once whether it says a removed one again (GPT-6 Luna only: on the Claude
  CLI route only the same words stay out; `machine/app/same_item.py`;
  [intelligence](intelligence.md#keeps-learning)). Most saves make no call: only a note or message with removed items
  does, and never one of a connected AI.
- **Handled says who is next.** In a batched review's answer, a to-do the owner did their part of names who has the next
  step (`handled`'s `next`): nobody closes it (it looks done, then closes after a day), someone else puts it under Waiting on
  others with what it waits for, and the owner leaves it open (`BatchReviewApp.batch_apply`; `review_handled_next`, on).
- **One refused project move never fails a review.** A batched review's finish leaves out a move or project condition it
  can't save (no condition named, a stage the board lacks) and saves the rest; an agent turn is told and finishes again
  (`ReviewStore.finish_analysis`).
- **A to-do that says nothing is left is not made.** When a batched review's answer has new to-dos, the same small
  model gets one short question about all of them, their titles and texts only: does each still have something to do
  (`machine/app/settled.py`, `machine/prompts/settled.py`)? A settled one becomes a "no to-do" line with its own first
  sentence. No new to-do makes no call; on any doubt, failure or unclear answer, and on the Claude CLI route, whose small
  model isn't measured on it, every to-do is made. Asking the review itself for the open step cost needed to-dos
  (`evals/nothing-left`). Reviews that run as an agent turn don't have this check.
- **One question before a new to-do joins an open one.** Before a new to-do is saved, each open one of the same people gets
  one short question to the small model: the same ask or another one (`machine/app/same_ask.py`,
  `machine/prompts/same_ask.py`)? Only at "same" is the review asked to update that one with `card_id`, and it decides:
  the review alone, once asked, also merged asks that differ, which hid the older one (`evals/same-ask`). Without a clear
  answer the review is asked, as before. With `same_ask` (off by default) people with the sender's name count too, so the
  same ask on another channel finds its to-do. Both kinds of review save this way.
- **A second look at each recorded promise** (`promise_look`, off by default). Many recorded promises wait on the other
  person first ("I'll book once you choose") or were never promised. Once a minute the small model reads the new ones,
  and where it says drop the better model reads it too (`machine/app/promise_look.py`, `machine/prompts/promise_look.py`,
  `evals/promise-look`). Only when both say drop is it set aside, with the reason, under To-dos, Promises, where Put back
  is for good. Without a better model, room or a clear answer it stays. The log counts them (`promise look`), also for
  the day so far.
- **Batched calls instead of an agent turn.** A review run with nothing to look up claims its batch itself
  (begin_analysis, every page, the light status, the rest of clipped bodies, and the signals a long first page left
  out) and asks the model once per 40 messages or about 90,000 characters with a lean prompt
  (`machine/prompts/batch_review.py`) for one JSON answer. Each call gets the owner's `USER.md` as an agent review
  does (who they are, what matters, what to leave alone, their own rules; up to the same 40,000 characters), right
  after the fixed rules so it stays in the cached prefix, and the run records which version it read. Every call's
  whole prompt stays within the model runner's 200,000 characters: the messages per call shrink to the room USER.md
  and the rest leave, and a follow-up that would pass it is not sent. The answer goes through the actions an agent turn calls
  (suggest with done_check, looks_handled, promise with a refund, remember_fact, handoff_on_it, graph for a role a
  message shows, finish_analysis) under the run's stamp, so dedupe, the newer-message and automated-mail checks, Work
  or Personal, Work Fleet sharing, the proposal log and the run record stay where they are. A batch with a meeting's
  notes or transcript gets the meeting notes rule; the room for messages counts that rule and the list's commas, so
  a call filled to its last character still fits the limit. A clipped body is read page by page, up to 30,000 characters
  for the claim; one that doesn't fit what is left waits for the next run, unreviewed, and a run with a body longer than
  that hands its claim to an agent turn in the same run, no failure: a message is never judged on part of its body.
  The same goes for a run whose context leaves too little room for messages. Each call gets the run's preferences,
  promises, facts and notes whole, also when the agent prompt's smaller limit leaves some out.

  A run that ends ok but leaves its claim unfinished (an agent turn that never got to finish_analysis) is a review
  loop: an error in the log and the error reports, and a failure counted on its batch. The report says in fixed words
  why the run was an agent turn, what refused its finish (if anything did) and which kind of AI ran it, never a
  message's text; a review on The Machine's own engine that stops short ends as an error with the same words. Its next run reviews the claim
  batched and defers a body too long to read here instead of handing it to an agent turn again, so that message is
  set aside after two deferrals until it changes. Resuming the same claim waits 1, 2, 4 minutes and so on by its
  attempts, up to `max_retry_seconds`. At most `max_runs_per_hour` (20) regular runs start in an hour; past that the
  next one waits and an error goes to the error reports once an hour. The first look and Review now don't count
  (`machine/app/review_loop.py`).

  Before the first review, a live page commit or a passing AI check wakes the review worker. The quick look takes
  up to 20 signals already saved, without waiting for the rest of the import or for hosted reviews to turn on.
  The worker claims the run in SQLite before starting it; live sync keeps writing and history still waits.
  The dashboard keeps the first look visible when the live view sees the end before the full status has the summary.
  An ending without a to-do offers a question about someone the reviewer read as a person (`machine/app/first_ask.py`:
  "Ask what Lena said last week", per view, no model call until it is pressed). The first to-do that
  comes later gets one notification without a sound (`machine/delivery/first_todo.py`), under the usual settings and hours.
  A first look that read the week and has fewer than 3 to-dos goes on at once, once, with the look back
  (`machine/store/look_back.py`): the past 30 days of mail are read ahead of the ordinary history (`App.history_month`: at
  most 200 messages or a minute, newest first, without Gmail's promotions, social and forums, and nothing more after a 429),
  and at most 40 of them, chosen without a model (unanswered questions from people, bills and bookings with a day still
  ahead), become signals for its next batch. If that read was cut short and there is no to-do yet, it chooses once more when
  the ordinary history is there, at most a day later. A new Machine whose first look ended before this gets it once within
  7 days. A mailbox with history off is left out. On the first day,
  until the first to-do and for at most 12 reviews, new mail waits 3 and 15 minutes (`first_day_waits`).

  What a check tells back goes to the model in at most two short calls more, and so does an answer entry in the
  wrong shape. A to-do still refused after them leaves its messages deferred for a later review (a save that failed
  is held back without a deferral, as for an agent turn), and the batch's other messages finish without it. A wrong
  extra costs itself, never the to-do: a teammate address that isn't one is left out at once, a wrong deadline, time,
  link to another to-do or promise, or a title or text that is too long is told back once and then left out or
  shortened (`machine/store/review_saves.py`, `without`). A Work
  Fleet sharing verdict that can't be applied is left out (that thread stays Only you until a review judges it); it
  never fails the run.

  A run makes at most 6 calls of messages. No call, re-asks and follow-ups included, starts after its deadline
  (`timeout_seconds` less a minute), and each call's timeout is capped by the time left. The messages past either
  limit go back unreviewed with no deferral counted, in their place for the next run. A call of messages that runs
  out of time (the Gateway waits about two minutes) is asked again as two halves, each its own call, instead of
  failing the run: a reasoning model now and then writes many times its usual output for one batch. One message
  that runs out of time still fails the run.

  A run with boards to sort, a board's look through the history, organizations or people with no role to check,
  unnamed work, possibly slipped mail, or drafts and notes on how to write goes to the agent turn as before. So does
  the run after a batched one failed, whatever the error (its claim goes back unreviewed and the error type goes to
  the error reports), or after a batched run was lost because the service stopped mid-run. A first look's run that
  failed is the exception: its next run stays batched, with half the messages per call for each failure in a row,
  so a new owner never waits on a long agent turn. Once that agent turn
  ends, runs are batched again (`machine/app/batch_review.py`; the eval is `evals/review-batch`). That fallback is
  per run, so a model that can't give the JSON answer (a weaker self-hosted one) still reviews everything: every
  other run is an agent turn that takes the claim back. There is no setting: `review_worker.batch` in an older
  config.json changes nothing. Do it stays an agent turn.

  The run record has what the calls used, as for an agent turn (the model that answered, tokens in without cache
  reads, tokens out), from what the model helper or the sign-in service says each answered call used. A call through
  the CLI says nothing.
  The calls of one review share the to-do list read at its start; each later call also gets the id and title of the to-dos
  made before it in that review, so a mail and the phone's notification of it in two calls stay one to-do.

- **A night pause.** In the quiet hours (`ASSISTANT_QUIET_HOURS`, 00:00 to 07:00 by default, the ones the nightly
  update uses) no review of new signals starts: they are read and stored, and reviewed together 30 minutes before the
  quiet hours end (or an hour before the morning summary, or at the start of the owner's hours, when that comes
  first), so the to-dos are there for the morning. A chat's earlier message that a newer one in the same batch shows in
  full (`earlier_in_conversation`) reaches the review as one line next to it, so a chat that went on all night costs
  little more than its last message. Never paused: the first look and its first batches, a new install's first day,
  a review running or recovering, Check now, and anything outside the reviews (chat, Do it, routines, outward
  safety). Any use of the Machine at night (a dashboard or the app in use, a chat or Telegram message, a tap on a
  to-do) lets reviews run as usual until it has been unused for an hour, and what waited goes right away. In use
  takes a person's own input on a page in front and in focus: a page loading or reloading itself, its polls, push
  subscription or service worker, a background tab and a headless or automated browser never count. The owner's
  own hours (`work_hours`) are never night. Time-sensitive titles wait too: nothing reaches the owner outside their
  hours anyway. `review_worker.night_pause: false` turns it off (`machine/night_pause.py`).
- **Waiting by design, in its own words.** Each look, the review worker keeps whether reviews of new signals wait now,
  for what (the `5h` or `week` usage window, a usage `limit`, the `memory` rebuild, the `night` pause), since when and
  until when: the kind and times only, in `milestones` (`machine/store/review_pause.py`). A hosted Machine's agent
  reports it, so its stall alert doesn't take a planned wait for a stall. The routines' worker keeps the same for a
  routine that is due (`routine_pause`: `busy` behind another one, `gap`, or the budget), for the alert on work nobody
  does (`machine/waiting_work.py`).
- **Routines start on time.** One with a time of its own starts within about a minute of it, and one that reacts to a
  message within a few minutes of that message coming in, whatever background work just ran; the usage budget still holds it. Only on a computer under 6 GB where OpenClaw does the work it first lets a
  running review end, for 30 minutes at most. They go one at a time, those with a time of their
  own first; each conversation keeps a run of its own, because a run gives one result and one draft. Only the sorting of
  OpenClaw's jobs keeps the 10-minute gap between background turns (`App.routine_held`).
- **A new mailbox first.** A newly connected mailbox (Gmail or Outlook, on a new install or added later) doesn't wait:
  its first review starts as soon as its first import of the last 7 days is in, as one review. None starts halfway
  through the import, and never later than `max_wait_minutes`. Meanwhile the dashboard says "First review starts when
  your mail is in".
- **The turn.** The plugin adds `USER.md` and `AGENTS.md`. The agent claims up to 120 signals, reads them through the
  `assistant_signals` tool, checks decisions, earlier to-dos and related evidence, saves to-dos with `when`/`due`
  timing, and finishes the analysis. Skills OpenClaw's skill workshop wrote about `assistant_signals` repeat these
  instructions, so reviews and Do it runs skip them. Your own chats still load them, and the files stay as they are.
- **Behind, recent messages first.** Normally a claim is shared out over the sources by how much waits in each, the
  oldest and the newest by turns. When more than two whole reviews' worth waits (after a usage limit or a long pause),
  two thirds of each new claim go to what likely needs you, recent first and by turns over the sources: to-dos you
  wrote, meetings in the next 48 hours (at most a tenth), people writing to you directly whom you haven't answered,
  then other people's messages, never mailings or notifications. A conversation is claimed together, so a question and
  what came after it are judged in one review. The other third goes to what came in first, so a signal with N older ones
  waiting is claimed within about N / 40 new reviews, whatever keeps coming in. An unfinished claim still resumes
  first. Plain code, no model call; previews and the first look keep their own order
  (`machine/store/review_catch_up.py`).
- **Behind, drafts ahead wait.** While the same backlog waits and the AI sign-in reports usage windows, a draft ahead a
  regular review asks for with a to-do is kept as a row in `ahead_holds` instead of starting. The to-do is saved and sent
  as any without a draft ahead, and takes its place in the day's prepared-ahead room. Caught up means one whole review's
  worth or less (a lower line than the one it starts at): then every row may start, newest first. A row starts anyway
  after 15 hours (three 5-hour windows, oldest first), and at once when its to-do turns pressing or is opened. The others
  start one at a time, all only while nothing holds drafts ahead (the gate of `preparation_step`) and a run can start.
  A row whose to-do looks done waits for the answer and takes no room meanwhile. A row whose to-do closed, was snoozed, merged, handed off or worked on
  is dropped. Never held: pressing to-dos, a new Machine's first look, first draft and first day, the owner's own to-dos,
  anything the owner asks for, and what the service makes itself (promises, follow-ups, birthdays, calendar clashes). The
  rows are the only state (`machine/store/ahead_hold.py`, `machine/app/ahead_hold.py`).
- **Tool servers.** OpenClaw connects to every configured tool server (`mcp.servers`) before a run's first word and waits
  for the slowest. A to-do's run goes without the ones no such run called in the last 30 days (by the journal's tool
  names), unless the to-do, the owner's own words on it or a skill that fits it names the server or its service. `USER.md`,
  facts, rules and the messages it came from don't count: a company's name in them says nothing about needing its tools.
  Nothing is left out with under 30 days or 20 runs
  on record, for a server first seen here less than 30 days ago, or for a confirmed step; The Machine's bridge is a
  plugin, not a tool server, and is never touched. The start names what was left out. A run that needs one says so
  (`preparation_blocked` with `tool_server`) and carries on by itself in the same session with it connected; that to-do
  keeps it, and every to-do does for 30 days. It is the session's own switch in OpenClaw (`sessions.patch`
  `toolOverrides`): its config isn't changed, and scheduled jobs and the owner's own chats keep every server
  (`machine/app/tool_servers.py`, `machine/store/tool_server_use.py`, off with `leave_out_tool_servers`).
- **Handed on.** A to-do's preparation starts from what its review found: the job message lists the to-do as saved
  and each message it came from with who wrote it, to whom, the subject, the thread and the time (never the text), and
  asks the run to look up only what is still missing. It also holds what most runs asked for first: the to-do's own
  `status` with the owner's latest words, and the calls of its earlier runs when they are short, which then count as read
  (`machine/app/start_status.py`). A chat turn on it, which leaves the status out to stay short, holds the owner's newest
  message in full. Within one run, a message it already read whole comes back from
  `events` or `related` as its id under `already_read` with a short note, instead of the whole text again;
  `again: true` reads it anew. A `preparation_history` page it already got comes back as `unchanged`, and `slack_read`
  lists only the messages new since the run's last read of that conversation. `slack_read`
  answers from what is here when that is recent and Slack told of nothing newer (`slack_fresh`), with up to when it was
  read (`as_of`). Else the run ends its turn and carries on by itself in its session once its conversation, and the
  thread its to-do comes from, are read, or after 3 minutes with what is here. A to-do waits once: the run that carried on
  never waits for Slack again. One prepared ahead never does. Meanwhile the to-do says Waiting for Slack and counts no
  time (`preparation_state.waiting_for_slack`). A tool call resends
  the whole session, so each call saved is a large share of a run. Slack is asked for the resting conversations with the
  to-do's people as the run starts, so they are usually in by the time it saves. A message or handoff saved while
  Slack still reads the people's conversations doesn't wait at all. On the owner's own Do it the draft shows at once, with the line
  "Still checking Slack" (`machine/app/draft_first.py`; state in `preparation_runs.held_end`, `shown`). Once the reads
  are in, only if something came, one short turn (`machine/prompts/draft_since.py`) says whether the draft stands,
  changes (rewritten in place, in one transaction with the check that nobody took it in hand) or is done already (it
  looks done, never closed under them). A draft they edited, have open to send or sent stays, with a short line in the
  chat. For a draft made ahead, or with `draft_before_slack: false`, the save is held on the Machine
  (`preparation_runs.held`, sealed) and the run ends its turn, in our own engine without asking the model anything more
  (`machine/engine/finish.py`). It lands by itself once those reads are in, at most 15
  minutes later, through the same checks as the run's own save. If the people wrote since, one short background turn
  judges it: done already closes it by itself; otherwise the run's session carries on with those messages to read
  (sealed with the run, `preparation_runs.held_note`), since its draft may be stale. That happens once per save, with
  the retries it had left. It gets one judgment turn at most: after a hand-back, a turn with no answer for it, or no
  turn before the 15 minutes are up (resting, paused), it lands as it is and the
  shown to-do's own check reads what came. A held save ends the run's wait for reads, so it is never carried on over
  its own save. A restart carries on from the database, a newer run or a Stop drops the held
  save, a release never saves a hold the run replaced meanwhile, and one that can't be released ends the run as without
  a result, with its retry (`machine/app/handled_check.py`, `held_release`). Under OpenClaw's Code Mode a call that runs
  long makes the model ask `wait` again and again, each a turn that resends the session, and a run that gave up lost
  its save.
  A run that ended its turn and only waits for Slack (its save held, or reads it carries on after) uses no AI
  (`preparation_state.RESTING`): the Gateway isn't asked about it, it takes none of `preparation_concurrency`, a restart
  needn't wait for it, and the owner's own work never moves it aside. A held save goes back to a run at most once per
  to-do since the owner's last word, whatever other waits came between. When a held save never landed (a newer run took
  over, or it was refused), the next run is told so, since the session still says that save goes out by itself.
- **A lean turn.** Every Machine run, a Do it and the to-do's chat included, gets OpenClaw's smaller prompt (the one
  for sub-agents) and none of the workspace's own files (`AGENTS.md`, `SOUL.md`, `IDENTITY.md`); the plugin adds
  `USER.md` and the instructions it needs (`PREPARATION.md` for a Do it). Your rules on how drafts come out belong in
  `USER.md` or in what you tell a to-do's chat; your own OpenClaw chat keeps reading the workspace files. A review, a
  profile draft, Find my skills and a routine only read: on OpenClaw's embedded runtime their turn also lists only the
  tools they may call, so the model never tries the others. Codex app-server can't narrow a turn's tools: there every
  call is still checked when it's made. A Do it keeps every tool and skill.
- **One at a time.** One run at a time, with a gap between runs; failed runs back off. Unfinished claims move safely
  to the next run, and the service never restarts the Gateway. A version that was deferred stays searchable; two
  deferrals set a signal aside until it changes.
- **What you see.** Connections, **Checks**, shows a running review at the top: how far it is (12 of
  40 signals), from which accounts, and its latest step from its own tool calls ("Reading 20 emails", "Looking up
  Globex", "3 suggestions so far"), updated every few seconds. Never message text or search words. Then when the next
  one starts. Finished runs move to **Recent runs**.

### One to-do per matter

A new signal about something that already has a to-do updates that to-do instead of starting another one.

- A later message in the same email or Slack thread finds the thread's to-do by itself. Across threads the review
  judges sameness by meaning (the same people and the same ask or commitment) and passes `card_id`.
- When open to-dos share people or the project with a new one, `suggest` asks the review which to-do it is
  (`card_id`) or whether it's a different matter (`separate:true`) before saving.
- An open to-do gets the new evidence, title and body. A snoozed one, or one waiting for a reply, comes back open with
  one new notification.
- A done or dismissed to-do reopens only when the review says it needs you again (`reopen:true`). Otherwise the
  message is kept on it as evidence.
- Each update is in the to-do's history, and the old key keeps pointing at the to-do.
- A title The Machine wrote stays current: a review update or a preparation result gives it a new one when the
  situation changed (not for a mere rewording). A title you chose yourself (`title_source` `user`) is never replaced.

A preparation can snooze its to-do and schedule a check. The snooze wake queues a new run in the same session with
the earlier request for context, without treating it as a fresh approval. The normal result delivery follows the run.
A draft prepared ahead leaves a long, old session (100,000 characters of earlier calls, an hour since its last run)
and starts one of its own, so the model doesn't read all of it again. Its start holds the earlier results and calls,
each readable in full. A run you ask for, a retry, a confirmed step and a to-do you chatted in keep their session.
Waits on others use the review's return schedule unless a run supplies a time or the owner asks for no reminder.
Old waits without a time are spread over local mornings, at most two per day, overdue first. Return times are read
in Python on both plain and sealed Machines.

### Things that slipped

Each review prompt also gets up to five "Possibly slipped" lines of each kind:

- **Your unanswered asks:** your own sent emails whose new text asks something (a ? in a link doesn't count) and whose
  thread has had no answer since, 4 to 21 days later: nothing from anyone you asked, at any address of theirs, or from
  someone at their company (`promises.someone_answered`). An out-of-office, a notice naming them or somebody else in the
  thread is no answer. Only in threads the other person started, or to people who had
  written to you before you started the thread, so your outreach never shows up. Three or more emails sent the same
  day with the same subject pattern count as outreach too and are left out.
- **Questions to you:** questions addressed directly to you (at most two To recipients, not Gmail's Updates,
  Promotions, Social or Forums, from someone you have emailed before) with no reply from you in the thread after 2 to
  14 days.

Anything already on a to-do is skipped. The `slipped` table records which review got each one; it's offered again only
if that review didn't save within six hours. The review checks for an answer elsewhere before making a to-do.

Who you have emailed, and when somebody first wrote to you, comes from `mail_met`: one row per address per mail
(`machine/store/mail_met.py`). It is read from your messages a little at a time while nothing else runs. Until then a
review reads what is left itself, so its answer is the same. A mail that goes takes its rows along, and the table can be
made again from the messages at any time.

### Promises

Reviews record every promise they find in a message, with `promise`, instead of making a to-do:

- one you made in something you sent (`mine`);
- one someone made to you (`theirs`, in their message, or in your ask they took on);
- with who, what, and a date when one was said.

Most promises are never spelled out and look different per person, language and relationship. So the review judges
what a message means in its conversation (reading the request in `earlier_in_conversation`), with examples as a guide
rather than words to look for.

Each goes into the `promises` table, once per message, person, direction and distinct promised action. A plan made
together (their "let's do it Sunday" and your yes) reads as a promise both ways: while one with that person for the
same action is open, the second is not recorded again, and the open one becomes yours, marked as made together. The
same open promise stored twice from before is kept once. Nothing shows up on Telegram yet.

- **When it's checked:** yours the morning before it's due (at `digest_at`, never sooner than three hours after it was
  recorded), theirs the morning after their date. Without a date: yours after 3 days, theirs after a week.
- **When they reply:** a reply is no sign it was kept (a "Sure", part of it). When someone else's email
  promise gets a reply that sender wrote (from any address the Graph knows them by, never an automatic one) in the
  original thread (sender-only fallback if no thread was recorded), it is
  logged once as `replied` and the promise stays open. Chat promises have no watch at all. Their new message is
  reviewed as usual: every review prompt lists the open promises, and the review closes one (`kept` or `dropped`, with
  the reason) or moves its date when a later message shows it. A reply that delivers only part of it keeps nothing. If
  the review leaves it, the check when it's due reads the reply and decides: its own words without quotes and signature
  (past 1,500 characters its start and end, marked cut) and the names of its files, where the source keeps them.
- **The to-do:** a promise still open when it's checked becomes a to-do (`promise:<id>`), prepared ahead under the
  usual limits: for yours the thing you promised, for theirs a short nudge. If they answer while the nudge is queued,
  the nudge is canceled and the to-do stays open with a "They wrote again" line: it waits for its done when, and the
  review closes it (`looks_handled`) when the reply delivers. At most 5 such to-dos a day. With reviews off (a new install, its first look included) a due promise
  waits: no to-do and nothing prepared until reviews are on.
- **One matter, one to-do:** the check also reads the open to-dos with the promise's people or project
  (`promise_alike`), those made from other promises too, and by meaning names the one it goes with: the same thing to
  do, or an exchange in which the owner's part only comes after theirs ("send your comments and you get a month").
  `join_todo` then puts both on that to-do. Theirs coming due brings a to-do that only waits back with its nudge. When
  The Machine closes the wait because theirs came, the owner's part opens again and is due at once
  (`promises.owners_part_next`). Due promises with one person are read one per pass, so the second sees the first
  one's to-do. `evals/closing-checks/goes_with.py` measures it.
- **A reply that only promises the work:** the run marks a message draft that only acknowledges the ask or promises
  the owner's real work for later with `still_owed` (`{what, due}`), judged by meaning when it writes the draft. After
  the send, `settle_sent` keeps that to-do open (`promises.keep_owed`) instead of Done: due the promised day, nothing
  drafted left on it, and a promise of yours recorded as already carded on it, so the review that reads the sent reply
  finds it. A reply that does the work closes the to-do as before. `still_owed` is bound to the words it was judged
  on: `next_actions.revise` drops it when an edit changes the subject or body (spacing aside) and marks the draft
  `owed_unsure`; after that send the to-do stays open with its own due and no promise (decision `still-owed:` with
  feedback `unsure`). `follow_worker` then runs `owed_step` (`machine/app/promise_checks.py`) in the background (within
  seconds of the send and once a minute for restarts or retries, bounded to `OWED_CHECK_HOURS`, 24 hours, never
  blocking the send or the page): one short model call (`model_service.run`, purpose `owed_check`) judges the exact
  sent words and attachment names by meaning, without seeing the dropped `still_owed`. If the sent reply still promises
  work for later, `promises.settle_owed` validates it with `next_actions.still_owed`, records the carded promise on the
  to-do, sets its due day to the promised day when one was said (preserving the soonest day across multiple edited
  sends and keeping an owner change made during the turn), and updates the body if it still holds the unsure line. If
  the sent reply does the work, drops the promise, or is ambiguous, the to-do stays open with its own due and no promise
  (for `handled_check` or the review to settle). Each completed judgment is recorded append-only as decision
  `still-owed-checked:<job id>` (`owed`, `none`, or `unsure`, `BY_MODEL`); unavailable or unreadable replies leave it
  unrecorded so today's open state stays and retries stay bounded (`model_reply.waiting`). If the regular signal review
  records a promise from the sent reply instead, `owed_unsure_card` matches it back to the open to-do by the send's job
  id (`sent_job`, `sent_echo.job`, or `linkedin_sent_job`, covering chat channels and new threads) before falling back
  to `same_thread_card` for unlinked email and Slack-thread copies while an unsure send remains unchecked, and marks
  that job checked; a repeat on the synced copy after `settle_owed` recorded a promise deduplicates against it. `settle_sent` reads every message of the to-do that went out, so each still_owed
  is kept whichever was sent last, and a due promise's to-do closed only by its own send (`sent:`) comes back with it
  (`promise_closed_at(owner=True)`). Until it is sent, a to-do with only such a reply
  ready reads Needs you with the work still to do (`cards.holding_reply`, in `needs_owner`), never Prepared.
- **After a confirmed final step.** The step can be only part of what its messages asked. The run that did it has them in
  its start (`prep_reads.inline_block`) and says in its save what they asked and what is still open (`asked`,
  `preparation.FINISH_LEFT`), with no further model call. Something open is saved as the next step, such as the reply that it
  is done. `outcomes.left_open` keeps the to-do then: a step that waits, or an outcome that leaves something. Else it closes
  (`settle_sent`). On a to-do with a done when the run also says whether the step was that result itself (`done_when_met`,
  `preparation.FINISH_RESULT`): yes closes it, no or no answer waits for it (`outcomes.result_reached`). A calendar, doc,
  Linear or Drive change says the same in the step the owner confirms. The step's `finish_result` keeps the outcome and `asked`, which closing would clear. Measured in
  `evals/finish-left`.
- **Where you see them:** the To-dos page has a **Promises** list (You promised, Promised to you) with Done and Drop
  for open ones. Every promise link (that list, the Calendar, Open between you on a person, organization or project
  page) opens the promise's own page (`#promise/<id>`, read from `GET /api/promise?id=`): its state, the message it
  came from, the people, organization and project of that message, its to-do as a link, and a history from
  `promise_log` (kinds and dates only, never message text). Change date there is `promise_due`, owner only.
  One named after exactly one person on its message is not on the pages of the others on it (`machine/store/graph_promises.py`).
  `assistant promises` lists them, and the weekly recap counts kept and open ones.

### Follow-ups

`machine/people/follow_ups.py` follows up on Graph projects when nobody replies, per board (`follow_up_rules` scope `board`) or per
project (scope `project`, which wins). Off by default. What the owner sets ([help](help/follow-ups.md)):

- the shortest and longest wait (3 and 7 days);
- at least and at most this many follow-ups (1 and 3);
- stages: all open ones, or per stage with its own wait;
- channels: connected ones that can send, the last conversation's channel first, switching on request;
- asking first, or a standing approval;
- **Only on work days**: on for Work and off for Personal unless set. The work days come from the owner's
  [work hours](usage.md#work-hours). January 1 is a day off, and so is a public holiday on a Google holidays calendar the
  owner follows (`App.follow_up_holidays`, read twice a day). On a day off nothing is drafted and nothing goes out by itself; what comes due
  moves to the next work day, at the start of the owner's hours;
- the move to the board's Stalled or declined row after the last one.

`schedule()` is the pure math over a project's messages (`event_projects` plus `graph_events`).

**The round.** Every five minutes the follow worker runs `App.follow_up_step`:

- It settles open ones: sent, skipped, replied, won, lost, archived, a teammate's project, a stage turned off. A run's
  `already_done` closes one only with a newer message in its own conversation (`follow_ups.thread_news`: theirs is
  replied, anyone else's handled); without it the to-do stays open for the owner. One an earlier version closed as
  handled on the run's word alone opens again and is drafted (`rewrite_judged`).
- It ends rounds past the maximum (`follow_up_ends`, plus the optional move with source `follow_up`).
- It drafts the due ones as early to-dos (`suggest(ahead=True)`, one per project; `follow_up_cards` remembers which).
  Drafting runs last in the preparation queue and pauses earlier than other work on usage
  (`model_budget.follow_up_pause`), unless the longest wait has passed. Follow-up drafts skip the one-draft-per-tick
  gap of other work prepared ahead: they have their own pacing.
- Every draft run saves its draft (`card_actions` refuses one without it), unless they answered (`already_done`) or
  something is needed first (`needs_you` with `needs`, which the review shows with **Write it**). An open one an earlier
  run left prepared with neither is drafted again (`rewrite_judged`).
- The preparation prompt adds the follow-up's number, channel and earlier texts. Past the minimum, the model judges
  from the thread whether another one is worth it and can add `follow_up: stop` with `follow_up_why` to the draft
  (`follow_ups.advise`); the owner decides. Before drafting,
  `newer_activity` skips projects with something newer.
- With a standing approval, a single unrepeated draft goes through `confirm_action` (approval
  `auto-follow-up:<id>:<revision>`, so it never sends twice), only in work hours and never in Careful mode. Anything
  else waits for the owner.
- A board's follow-ups show as one to-do from the start ("Writing 3 follow-ups…" while drafted), with a fast review
  once ready. Their phone notifications are grouped (delivery status `grouped`).
- The owner's earlier unanswered sends that were never collected (sent from another app before the mailbox was read)
  count in the round. `earlier_sends` reads the real thread once per waiting point (Gmail `threads.get` or the Outlook
  conversation, metadata only, cached in `follow_up_threads`), else the quoted reply headers in the owner's latest
  email, until the first quoted message from someone else.

**Bounces.** `machine/people/bounces.py` records email addresses that bounce.

- `message_event` reads a delivery report from its structure (multipart/report with message/delivery-status:
  Final-Recipient, Action, Status; X-Failed-Recipients; the original's Message-ID from the attached message or
  In-Reply-To) into `metadata.bounce`.
- `scan()` records them per address (`email_bounces`), and on its first pass reads reports collected before from their
  stored text. Hard failures (5.x.x) count at once, soft ones (4.x.x, a full mailbox) after 3 over 7 days.
- `clear()` drops the flag when the address writes again, or a later send to it went 48 hours without a bounce.
- Where it shows: the person's page (`graph.with_bounces`). Drafts never get a bounced To when a working address is
  known (`steer`; the draft says "Bounced, now to <address>", `moved`). Follow-ups go to the working address, or skip
  email when there is none. A follow-up whose To bounced after its draft is held right before it goes and moved to the
  working address under a new revision (`follow_ups.hold_bounced`). The review gets it as a hint.
- `follow_up_route` can also use a resend in the follow-up's own evidence: the same mailbox sent matching subject and
  text to exactly one other address in a different thread within seven days of the bounced email. An open email
  follow-up with a `needs_you` outcome and no draft is prepared again once when this route is available. The
  `follow_up_address` move records the retry.

### Cancel a message before dispatch

`cancel_send` is an owner dashboard action. It updates only the approved message job named by the button, as long as
its state still allows cancellation. A retry can reuse the job ID, so the write also matches the approval ID. The
outbox claims the job in a write transaction and records `sending` before calling the connector. Once that claim
wins, cancellation is refused. Approval still wakes the send worker immediately. If the connector confirms nothing
was sent and the worker queues a retry, the message can be canceled again. Cancellation keeps the draft and adds an
owner decision in the same transaction.
The reply window loads the shared cancel control (`sendcancel`) before showing a conversation. To-do chat can
load it on its own. In-progress states with a cancel option read **Waiting to send**; **Sending…** has no cancel
option. Cancel results use a reserved line in the reply composer. The reply's retry and redraw handlers stay in
`replysent`.

### Send later

An approved message waits for the time the owner picked (`machine/store/send_later.py` the rows, `machine/app/send_later.py`
the service's side; [help](help/send-later.md)). It adds no way to send: at its time it becomes an ordinary outbox job.

- **Approval.** `confirm_action` with `later`, from the owner's dashboard only (OwnerError elsewhere: never chat, voice,
  Telegram, MCP or Fleet). All of Send's own checks run first. `scheduled_sends` keeps the action as approved; no
  `action_jobs` row exists until its time, so no second worker, retry or Send path can send it.
- **The to-do** sleeps under Later until exactly then (`snoozed_until`, back to prepared). `sweep` ends the scheduled send
  when the to-do left that sleep or its draft isn't the approved revision anymore: edited, replaced, done, dismissed,
  unsnoozed, superseded. Whatever ended it, the to-do's chat says that the message wasn't sent (`chat_items`). Another
  draft of the same to-do that is already queued still goes (`may_go`).
- **A message tried before**: it is scheduled only once Send may send it again (`send_retry_ok`); else the press is refused
  with the reason (`scheduled`). When the first try turns up after all, the scheduled one is canceled (`found_sent`).
- **Someone wrote first** (`replied`): since the approval, in the message's own conversation, in those of the to-do's
  messages, and for email from any address the Graph knows for the To recipients in any of the owner's mailboxes; also a
  message between the draft and the approval. A forward or a person's post through a list counts. The owner's own,
  history and automatic messages (`mail_senders`, as in follow-ups) don't. One already collected takes the message back on
  the action worker's next round.
- **At its time** it is queued, and `action_step` runs `send_later_admit` right before it would send: a fresh read of the
  conversation's accounts (`sync_source` until caught up; Slack's own history and replies; the Telegram and Signal
  mirrors must have reached their service in the last 15 minutes; WhatsApp's local mirror as it is), then one transaction
  that checks the replies again and moves the job from `queued` to `sending`. Canceled or sent by another worker in
  between, that update matches nothing.
- **It can't be read, or a check before the send can't run now**: the job stays queued and is tried every 2 minutes
  (`RETRY`), with that on the to-do. An hour after its time (`LATE`) it asks; the same hour bounds a computer that was off,
  asleep or paused. A send whose outcome is unknown is `uncertain` and reconciled, as any other.
- **Asking** (`ask`) puts the to-do back with its draft, a blocked outbox job with the reason, the Activity line and the
  notice a snooze gives. Sending it then is a new approval.
- **Channels** (`CHANNELS`): email, Slack, WhatsApp, Telegram, Signal, Teams and Intercom. LinkedIn and X are read in
  the shared browser at a person's pace, so nothing fresh can be promised for that minute; a reply in a doc has no conversation.
- **Time** is stored in UTC. The picker takes the owner's time zone and refuses a local time that daylight saving skips.
  The recipient's working day is never guessed.

### What reviews learn from you

Your decisions and written reasons are summarized into every review prompt. Lasting facts you state are saved
(`remember_fact`) and listed, removable, under Learning: from a note on a to-do, in a to-do's chat, or said to your
assistant in your own private Telegram chat (tied to the message you wrote, whose words are not kept). More on the Graph and facts: [Intelligence](intelligence.md).

A review prompt always fits its limit (60,000 characters, less 4,000 for blocks added after it). While it is over,
context a review can do without is left out, in this order: the decision summary, open promises, the facts picked for
the batch, notes not learned from yet, your facts, the reading notes per source. A board's look through the history and
the once-a-day board check then take the room left. A review refused for its size (by the runner, or by the model's
context) makes the next one smaller (3/4 each time, down to half), until one ends well; its signals are never claimed,
so the next review reads them. The log says once which blocks went, with their sizes.

**How you write** is kept per channel: a short block (up to five lines) each for Email, Slack, WhatsApp, Telegram, LinkedIn,
X DMs and any other channel, plus Everywhere. They're under Settings → Writing → **How you write**, where you can edit or
remove them.

- A voice study reads a sample of your own sent messages per channel (a few dozen emails across languages) and writes
  each block: greetings and sign-offs per language, length and structure, tone per kind of person, habits, with your
  style notes worked in. It runs once on its own and again every 30 days, and never touches a block you wrote yourself.
  The first one is queued once reviews are on and, like the onboarding profile and roles, takes the next free slot
  for background turns after the first to-dos: other background work (booking mail, summaries) waits behind it.
- A style note that holds beyond one to-do (length, greeting, sign-off, language, capitals, punctuation, links) is
  worked into that channel's block instead of piling up next to it.
- A review compares drafts you edited, or answered yourself instead of tapping Send, with what you wrote, and folds
  lasting habits into that block. Such an update keeps the rest of the block: it can't shrink it to one note.
- Every preparation gets all the blocks (its to-do's channel marked), your own recent messages on that channel within
  the to-do's source accounts (the same conversation first) as examples, and your earlier edits on that channel.

**Draft rules and facts.** How a kind of task is done (what to include, where things go) stays a **draft rule**.

- A preparation doesn't get everything learned. While the list is short it gets all of it. After that: the facts and
  draft rules learned on that to-do, plus the ones closest in meaning to it (with
  [local embeddings](intelligence.md#related-signals-optional-local-embeddings) on; without them, the ones that share
  at least two distinctive words, and a third of their own, with the to-do's title, text or latest note, then the
  newest), in the same limit.
- Each fact has a sort (event, commitment, preference or fact, given by the review that saves it) and can have an end
  day (`until`). An event without one ends after 30 days.
- A review can also call one a contact (it only says how to reach one person). Plain code then checks it
  (`machine/people/contact_facts.py`): one phone or email in it, and one certain person (the record with that number already, or the
  one its words name). It goes on that record as the owner's, merged with the one other record of the same name, and
  not into facts; one change under Learning, Changes with Undo. Otherwise it stays a fact.
- A preparation weighs facts by how fresh they are: half-lives of 7 days for events, 90 for commitments and
  preferences, 365 for other facts, after GBrain's decay. A fact past its end day is left out; the next review retires
  it, and Learning lists it under **Ended** with **Bring back**.
- Nothing learned is removed for not being used. A preparation picks by closeness and decay, so a lasting fact that
  is rarely needed costs no prompt room and stays. A save never fails for room. Only a runaway list is bounded: at
  1,000 facts and rules about no one (facts about someone in the Graph don't count), the lowest-weight lines from a
  connected AI or an import the owner didn't edit go, logged and noted in Learning's changes; never the owner's own
  or one they edited or brought back. An ended or replaced fact, marked as history, still reaches a review,
  preparation or to-do chat when it bears on it, in a small slice of its own ([how](intelligence.md)).
- Facts set aside as not used lately by earlier versions come back once, as current facts (`bring_back_aside`).
- A review gets the facts used or said most lately first, up to its limit, so a long list leaves out the stalest.
- A fact or rule about no one saved again is checked against the current ones by their content words. When a current
  one already holds every word, it counts as said again. When the new one holds every word of a current one and more,
  it takes its place, and the old one stays behind it (**Undo merge**; the to-do chat's **Undo** brings it back). A
  difference in a number, a capitalized word or a negation keeps them apart. One the owner edited is never replaced.
  The condense pass marks facts whose stored vectors are close in meaning (cosine 0.88 or more) as likely the same, to
  check first.
- Now and then a review condenses the list. Notes that say the same thing or contradict each other become one (the
  newer wins), a note about how you write on one channel moves into that channel's block, and the originals stay
  behind it.

**Where you see it.**

- Learning → **What I've learned** lists it newest first, grouped as How you write, Facts and How to do things, with
  "Merged from N notes" and **Undo merge** on each condensed one. You can edit or remove each fact and rule there.
- A to-do's chat shows what its notes taught, read from the database (not from the reply): a quiet
  **Saved to what I’ve learned** line under the reply, with **Edit** and **Undo**.
- Five or more notes about one kind of task can become a skill, on a to-do you decide
  ([skills](skills.md#from-your-notes)).
- Each Do it result says whether it's finished or what it needs from you, and the run sorts your Change notes (style,
  missing fact, keep going, new ask). Learning → **How it's going** shows the split and Worth it over time, from the
  first decided to-do (per day for two weeks, then per week).
