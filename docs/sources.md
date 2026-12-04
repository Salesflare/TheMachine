# Sources and collection

[Documentation index](../README.md). Current reference; dated repair evidence lives in [History](history.md).

## Sources

Collectors read existing source content. The optional Salesflare `join_pipelines` setting also adds your own user to matching CRM accounts; it is empty by default. Each collector runs in its own thread with its own checkpoint, so a slow or failing source never blocks the others. Absence from a later read is never treated as deletion on its own: see [Deleted at the source](#deleted-at-the-source).

| `service` | Needs | Account keys |
|---|---|---|
| `gmail` | `gog` OAuth for the account, or a token broker | `email`, `client` (gog OAuth client), `excluded_terms` (text that drops a message, e.g. a warmup tag) |
| `calendar` | `gog` OAuth, or a token broker | `email`, `client`, `calendar_id`, `excluded_title_terms`, `writable` (a shared calendar you may change events on) |
| `outlook` | Your own Entra app (`graph`), or a token broker | `transport`, `email`, `credential` (with `graph`), `connected_at` (with `broker`, set when connected), `excluded_terms` |
| `imap` | Any mailbox with IMAP over TLS, and its password (often an app password) | `email`, `imap_host`, `imap_port`, `imap_security` (`ssl` or `starttls`), `username`, `smtp_host`, `smtp_port`, `smtp_security`, `smtp_refused`, `sent_folder`, `credential`, `excluded_terms` |
| `outlook_calendar` | The same sign-in as `outlook` | `transport`, `email`, `credential`, `calendar_id` (`primary`), `excluded_title_terms` |
| `icloud_calendar`, `caldav` | CalDAV over https and a password (iCloud: an app-specific password) | `email`, `username`, `caldav_url` (where discovery starts), `caldav_home` (found), `calendar_name` (only this one), `credential` |
| `proton_calendar`, `ics` | A calendar's share link (.ics), kept as a credential | `credential`, `excluded_title_terms` |
| `exchange` | Exchange Server 2013 to 2019 or SE over EWS, NTLM or Basic | `email`, `username` (`DOMAIN\name` or a UPN), `ews_url` (from Autodiscover), `ews_auth`, `credential` |
| `slack` | A [Maton](https://maton.ai) Slack connection, or Sign in with Slack (The Machine's Slack app, user token through the `slack_broker`, `transport: broker`; the way Connections connects Slack, Maton the other way) | `team_id`, `user_id`, `email`, `slack_host`, `fair_incremental`; Maton only: `credential` + `credential_variable` (file with `MATON_API_KEY=`), `connection_id` (found in Maton during setup) |
| `salesflare` | Salesflare API key | `api_base`, `app_base`, `credential`, `credential_variable`, `user_id`, `team_id`, `email`, `owner_emails`, `join_pipelines`, `accounts_per_batch`, `meeting_window_days`, `timeout_seconds`, `feed_timeout_seconds` |
| `android` | The Machine app on the phone, with notification access; or (before) the OpenClaw Android app paired as a node | `transport: app-feed`; or `transport: openclaw-feed`, `node_id`, `reconcile_seconds`, `direct_fallback`, `fallback_seconds` |
| `whatsapp` | `wacli` with a synced local store | `store`, `identity_sha256` (sha256 of the linked JID; the collector refuses a different account) |
| `telegram` | Your Telegram account, logged in as a device by `telegram_mirror.py` (Telethon, pinned in `telegram-pin.json`) | `store` (the mirror's folder), `identity_sha256` (sha256 of `telegram:<user id>`; the collector refuses a different account), `telegram_include` (chat IDs to read although muted, archived or over 50 members); config `credentials.telegram_app` (file with `TELEGRAM_API_ID=` and `TELEGRAM_API_HASH=`) |
| `signal` | Your Signal account, linked as a device by `signal_mirror.py` (signal-cli, pinned in `signal-pin.json`) | `store` (the mirror's folder), `identity_sha256` (sha256 of `signal:<number>`; the collector refuses a different account); config `signal_cli` (a signal-cli of your own) |
| `browser` | The Machine's browser extension (`extension/`), paired from the dashboard with a one-time code | `transport: extension` (`boundary` `personal:browser` until the owner says Work on its card) |
| `obsidian` | An Obsidian vault on the owner's computer, read by The Machine desktop app (`desktop/src/vault.rs`) and sent over its signed-in link; or a vault folder the Machine reads itself (`machine/sources/obsidian_local.py`): one already on a self-hosted Machine's computer, or one Obsidian Sync keeps current through Obsidian Headless | `transport: obsidian-desktop`, `obsidian-folder` or `obsidian-sync` (with `path`, and `skip`, the folders left out), `display_name` the vault's name (`boundary` `personal:obsidian` until the owner says Work on its card) |
| `gateway` | journald | `unit` (default `openclaw-gateway.service`), `bootstrap_hours` |
| `github` (plugin) | `gh` CLI logged in as you | `login`, `repos` (optional filter), `ci_repos` + `ci_branch` (failed runs) |
| `stripe` (plugin) | Sign in with Stripe (The Machine's read-only Stripe app, through a token broker), a restricted read-only Stripe key, or a Maton Stripe connection | `transport` (`broker`, `api` or `maton`), `credential` (+ `credential_variable`, and `connection_id` found in Maton), `stripe_account`, `large_subscription_monthly` (500) |
| `intercom` (plugin) | Sign in with Intercom (the app The Machine): hosted, or on a self-hosted Machine paired with an account | `credential` (+ `credential_variable` for an env file); `workspace_id`, `workspace_name`, `region` and `admin_id` are read from the token when you connect; it is always Work, for the company the workspace names (`work:<workspace name>`, renamed like any account) |
| `linkedin` (plugin) | LinkedIn signed in to the OpenClaw browser | `active_hours` (`[7, 22]`, local time); config `linkedin_inbox` for the reader path |
| `x` (plugin) | X signed in to the OpenClaw browser | `handle`, `primary` (the account the browser is normally on), `active_hours` (`[7, 23]`), `long_posts` (X Premium: replies up to 25000 characters); config `x_inbox` for the reader path |
| `trello` (plugin) | Sign in with Trello (the app The Machine, scope read, no expiry): hosted, or on a self-hosted Machine paired with an account | `board` (URL or ID, one board per account, picked after signing in), `credential` (`{"key", "token"}`; a token alone with `api_key` still works), `bootstrap_days` (7) |
| `zoom` (plugin) | A Zoom sign-in through a token broker, or a [Maton](https://maton.ai) Zoom connection (a paid plan with AI Companion for summaries) | `transport` (`broker` or `maton`), `email`, `bootstrap_days` (7); broker: config `zoom_broker`, `zoom_transcripts` (true); Maton: `credential` + `credential_variable` (file with `MATON_ZOOM_KEY=`), optional `connection_id` |
| `google_meet` (plugin) | None: Connect Google Meet signs in with Meet's own Google app (`meetings.space.readonly`, `documents.readonly`), apart from Gmail (`transport` `broker`) | `email`, `bootstrap_days` (7, at most 30); config `google_meet_broker` |
| `teams` (plugin) | None: Connect Microsoft Teams (hosted, or a paired self-hosted Machine through the control plane: `microsoft_teams`, `microsoft_grants.teams`) adds Teams scopes to the Microsoft sign-in for that address, or signs in for Teams alone (`transport` `broker`). Work or school accounts only | `email`, `bootstrap_days` (7); config `teams_consent` |
| `granola` (plugin) | A Granola personal API key (Settings, Connectors, API keys, Personal notes; Business and Enterprise plans), pasted, read-only | `email` (the address used for Granola), `credential`, `bootstrap_days` (7), `boundary` |
| `leaddelta` (plugin) | A LeadDelta API key (Integrations, API Key; paid plans), pasted, read-only | `credential`, `poll_seconds` (3600; the list is read about once a day) |
| `salesforce` (plugin) | None: Connect Salesforce on a hosted Machine's setup page signs in with your own Salesforce user, through a token broker (`salesforce_broker`) | `email` |
| `docs` (plugin) | The owner's own Google (broker) or Microsoft sign-in for that address, plus a separate consent for files | `email`, `transport` (borrowed from the mail account), `provider` (`google` or `microsoft`, else from the mail account), `boundary` |
| `shortcut` (plugin) | Sign in with Shortcut, or a Shortcut API token | `credential` (`workspace` is filled in from the sign-in or token) |
| `notion` (plugin) | Sign in with Notion, or a Notion internal integration token | `credential` (`workspace_name` and the member are filled in from the sign-in or token), `boundary` |
| `todoist` (plugin) | Sign in with Todoist (`data:read_write`), or a Todoist API token | `credential` (the member is filled in from the sign-in or token), `boundary` |
| `ms_todo` (plugin) | Sign in with Microsoft through The Machine's own To Do consent (`Tasks.ReadWrite`); hosted or paired self-hosted | `email`, `boundary`, `transport: broker`; hosted config `todo_consent` |
| `linear` (plugin) | Sign in with Linear, or a Linear personal API key | `credential` (`workspace_name` and the member are filled in from the sign-in or key), `boundary` |
| `rss` (plugin) | none | `url` |
| `web_page` (plugin) | none: a public https page | `url`, `display_name` (the page, set when you add it), `poll_seconds` (21600; never under an hour) |

Add a plugin account with `assistant connect github` (or `stripe`, `intercom`, `x`, `linkedin`, `trello`, `google_meet`, `shortcut`, `notion`, `linear`, `todoist`, `granola`, `leaddelta`, `rss`, `web_page`): it asks for the fields that connector needs. The dashboard does the same under Connections, **+ Add** (see [Usage](usage.md#adding-a-source)). You can also add accounts to `config.json` by hand, using the keys above (each connector's header has a full example), and restart the service.

### Deleted at the source

A message, note or event deleted or revoked where it lives is deleted here too, and stays deleted: its subject and text go from the message, from its earlier readings, from the evidence of the to-dos built on it (their earlier wordings lose their words) and from the run detail kept about it. What was learned from it stays without its words: a role, an organization or a note from your older mail keeps no line quoted from the message, nor does the old value it replaced (`source_quotes.py`), and a booking mail waiting to be read for a trip is not read. A tombstone without content keeps that it existed: the account, its id, its kind, when it was sent and when the deletion was learned here, and whether it was deleted or revoked for everyone (`source_deletions`). The experience behind a to-do then says "deleted at its source" and when, instead of not knowing. A tombstone goes with its message when you delete that one yourself.

- **Gmail:** history's deleted messages, and a message that answers 404 when it is read. Moved to the Trash is not deleted.
- **Outlook and IMAP:** their changes never name a deleted message, so once an hour the messages kept from the last 30 days (at most 2,000) are compared with the mailbox. One missing there counts only with proof: Outlook answers 404 for it or has it among Recoverable Items' deletions; IMAP no longer has its UID in its folder (same `UIDVALIDITY`) and finds its `Message-ID` in no folder. Moved to another folder or to Deleted Items or the Trash is not deleted; a renumbered folder, a message without a `Message-ID` or a folder that can't be opened proves nothing, and a check that fails waits for the next one.
- **Slack, Microsoft Teams and Granola:** a deleted message or note.
- **WhatsApp, Telegram and Signal:** a message revoked for everyone or deleted. A row with nothing to read (a notice or placeholder) is not a deletion.
- **Calendars:** an event gone from a complete read of the window is deleted. A canceled meeting is a change of status, not a deletion: its title and time stay, its status becomes canceled and its description is cleared.

There is no per-source choice to keep deleted text.

## How each source reads

### Gmail and Calendar through a token broker

Instead of `gog`, a Gmail or Calendar account can use `"transport": "broker"`. A service you run (a hosted control plane, say) keeps the Google OAuth client and its secret. This machine keeps the account's refresh token (`mail_grants.py`: `mail-grants.json` next to the database, mode 600, sealed with the message key).

- **Setup:** set `google_broker.url` and put this machine's token in the `google-broker` credential.
- **Each call:** `google_api.py` asks the broker for a short-lived access token for that one account and scope, sending the refresh token along, then calls Google's REST API directly.
- **The protocol:** the broker answers `POST {"email", "scope", "refresh_token"}` with `{"access_token", "expires_in", "scopes"}` and keeps neither token (an account connected before this asks without `refresh_token` until its sign-in is moved here). It answers `POST {"email"}` with the granted `scopes`, and 403 for a scope the owner didn't grant.
- **Allowlist:** only a fixed list of Gmail and Calendar methods can be called; anything else is refused before a token is asked for.
- **Sending and snoozing** work only when the owner granted `gmail.send` or `gmail.modify` at the broker, as with `gog`. The hosted control-plane broker currently grants read-only plus optional send, not `gmail.modify`, so thread snoozing needs another already-granted route.
- **Paired self-hosted Machines** get the same from the dashboard's **Sign in with Google** (and Microsoft and Zoom). The broker is then the control plane's `/api/fleet/<provider>-token`, and the credential its own device token ([the Fleet](fleet.md)).

### Gmail

Follows Gmail history after a seven-day import, and replays the retained window when history expires. Replies keep their new text whole, with answers written between quoted lines, and only 3,000 characters of the quoted history under it. The quote is told by its structure, in any language (`machine/mail_quotes.py`); mail already stored keeps its text. A mail's text is its own: not a mailing list's footer, and not an attached message's. A mail with no text but a sealed part (S/MIME, PGP, `winmail.dat`) is kept as one that couldn't be read (`unreadable` in its metadata), so nothing is concluded from it. Sending approved drafts and snoozing threads use separate workers and only scopes already granted.

Through `gog`, Gmail reads run in the service itself with gog's own current access token: one `gog auth tokens export` hands it over, and `google_api.py` makes the reads (only its fixed list of read methods) until the token is a minute from expiring. gog keeps refreshing that token in its keyring as before. It is the same account, OAuth client and grant, nothing new is asked of Google, and the token stays in memory; the refresh token the export also carries is dropped at once. When there is no token to take (a gog without that command, Windows, a token Google refuses), each read is one `gog api call` as before, and so is every Calendar read. Each gog process runs with `GOMAXPROCS=1`, `GOGC=off` and `GOMEMLIMIT=256MiB`, which cut its CPU by about a third with the same output; any of the three set in the service's own environment wins.

### Outlook and Outlook Calendar

Microsoft 365 and Outlook.com. `ms_graph.py` reads them through Microsoft Graph with delegated scopes only: `User.Read`, `Mail.Read` and `Calendars.Read`, plus `Mail.ReadWrite` and `Mail.Send` when you turn sending on.

**Two transports:**

- `"broker"` works like the Google broker (`microsoft_broker.url`, the `microsoft-broker` credential, the same protocol with Graph scope names). The refresh token Microsoft rotates comes back as `refresh_token` and replaces the kept one.
- `"graph"` uses your own Entra app registration (`microsoft_graph.client_id`, `tenant`, public client flows on), a device-code sign-in, and a refresh token in a mode 600 credential file per account.

**Mail** follows changed messages after a seven-day import, and is stored like Gmail, so to-dos, replies, sending and snoozing work the same:

- A reply goes out as the exact message (threading headers kept).
- Snoozing moves the thread's Inbox messages to a `Snoozed` folder and back, unread, unless someone already replied.
- Messages deleted for good, rather than moved to Deleted Items, are found by an hourly check (see [Deleted at the source](#deleted-at-the-source)).
- Shared calendars sync by delta like the main one.

**Signing in right after connecting:** Microsoft can refuse a new sign-in for a few minutes while it takes the permissions. A broker account whose `connected_at` is less than 15 minutes old retries with backoff (`microsoft_signin_pending`), and a broker that answers 503 or 429 is asked again after its `Retry-After` (`microsoft_broker_busy`). Later refusals show `microsoft_signin_expired` and retry hourly, or as soon as you connect the account again.

### Other email (IMAP)

Any mailbox a mail app reads over IMAP: iCloud, Yahoo, Fastmail, an internet provider's mail (Telenet), a hosting company's mail on your own domain (OVHcloud, one.com, Combell) or a company's own server. `imap_mail.py` reads it with Python's own `imaplib`, nothing to install, and answers the same reads as Gmail, so its mail is stored like Gmail's (`gmail.message`) and to-dos, threads, History and the first look work the same.

- **Read-only.** Folders are opened with EXAMINE and bodies fetched with `BODY.PEEK`, so nothing is marked read. INBOX and the Sent folder are read: the one the server marks `\Sent` (RFC 6154), else one with a usual name (Sent, Sent Items, Verzonden items, Gesendet…). Other folders are not read: the hourly check for deleted messages only searches them for a missing message's `Message-ID`. The one change it makes is the copy of an email it sent, put in the Sent folder (below).
- **Changes:** each folder's `UIDVALIDITY` and next UID are the cursor. New messages come in every five minutes. When a folder's `UIDVALIDITY` changes (the server renumbered it), the last seven days are read again, as when Gmail's history expires. Flag changes aren't followed; deleted messages are found by an hourly check (see [Deleted at the source](#deleted-at-the-source)).
- **Threads:** a conversation is the first message its `References` (or `In-Reply-To`) names, else the message itself.
- **Connections:** TLS only, implicit (993) or STARTTLS; a plaintext server is refused. Certificates are checked, except for a server on the same computer (`127.0.0.1`, Proton Mail Bridge). One connection per account is kept between reads.
- **Settings:** the Connections form asks the address and password. Server settings come from a short built-in list of providers, then the provider's own autoconfig file, Mozilla's ISPDB, and the domain's MX records (looked up over DNS over HTTPS). Anything found only fills in the form's **Server settings**, which you can always change. Gmail and Microsoft addresses, also on your own domain, are sent to their own connection instead. While the form is open, an address whose MX is Microsoft 365's (`*.mail.protection.outlook.com`) or Outlook.com swaps the password for **Sign in with Microsoft** (`connect_address_signin`, at most a few seconds; no answer keeps the password form).
- **Sending:** `smtp_mail.py` sends what the owner approved through the mailbox's SMTP server (Python's own `smtplib`), with the same password, over TLS only (465, or STARTTLS on 587), the greeting naming no computer. Bcc addresses get it without showing in it. Then a copy goes in the Sent folder (IMAP `APPEND`), unless the server filed one itself within a few seconds. A refusal before the message went (sender, every recipient, or the message, with a 5xx code) is a failed send; a 4xx or no connection is tried again shortly; a connection lost while the message went is unknown and never sent again. Before each send it signs in once more, so a changed password stops it with nothing sent. Signing in to SMTP is checked when you connect: a mailbox whose SMTP server refuses still connects and only reads (`smtp_refused`). A sent reply's thread isn't moved out of the inbox, as Gmail's and Outlook's are. The signature is yours from Settings, else the one your sent mail ends with.
- **Password:** kept in its own mode 600 credential file (`imap-<account id>`), checked by logging in before it is saved, never in `config.json`, logs or the dashboard. Errors are fixed labels: `imap_auth_failed` (any NO or BYE in answer to the login; retried after an hour, or as soon as you connect it again with a new password), `imap_tls_failed`, `imap_unreachable`, `imap_rate_limited`, `imap_unavailable` (also the server's own trouble, like `[SERVERBUG]` or `[INUSE]`), `imap_network` (the connection dropped). A login that gets no answer, or `[SERVERBUG]`, `[INUSE]` or `[CORRUPTION]`, is retried after 5, then 15 minutes; the next one counts as `imap_auth_failed`, also after a restart, so a server that drops wrong passwords is never tried every few minutes. `[UNAVAILABLE]` and "try again later" are retried every 5 minutes for as long as they last.

### Signatures and attachments

- Graph has no signature API, so an Outlook signature is the one your recent sent mail ends with (found when at least three share it), or the one you set in Settings, Writing.
- There each mailbox has one signature with a small editor (bold, italic, underline, link, image by address, text color, clear, and the HTML itself). With nothing set, it imports the mailbox's own first: Gmail's signature (read with `gmail.readonly`, the scope the send check already uses) or the one Outlook's sent mail ends with.
- **Use mailbox signature** drops yours. What you save is cleaned to plain formatting, links and images.
- Each email keeps the names and types of its attachments (up to 10, without pictures shown in the body), never their contents, encrypted with the rest of the message. The review sees them, so a bill or statement sent as a file still becomes a to-do whose run opens it.
- Preparations read email attachments (Gmail and Outlook) through the mail connection, read-only: `assistant_signals` `mail_attachment` in the run, or `assistant attachment` in a shell. The browser is only for links to cloud files. With message protection on they are kept encrypted ([configuration](configuration.md#email-attachments)).

### Calendar

Seven past and thirty future days, recurring events expanded, incremental sync token with a daily full refresh. A missing event is "unavailable", not "canceled". Context for email and preparation, not a reminder feed.

An event keeps its title, times, status, description, location, organizer, guests (with their answers and booked rooms), Google's Meet link (`video`) and the files attached to the invite. Those files are links only (`attachments`: up to 10 of `{title, url, type}`, titles cut to 120 characters, http and https links only): The Machine never downloads or opens them. They show under **Files** in the meeting's details, the review sees them with the event, and a meeting's briefing gets their titles. They live on the event, so they go with it: a meeting canceled or deleted at its source loses them, like its description, in its row and its earlier readings, and Delete permanently takes the meeting. Google Calendar only: Outlook keeps an event's files behind a separate call per event (`/events/{id}/attachments`), so Outlook Calendar reads none.

### Other calendars: iCloud, CalDAV, calendar links and Exchange Server

Read only, each answering the same reads as Google Calendar (`events.list` with a window, sync tokens), so their meetings go through the same sync, Calendar view, meeting prep and History. Nothing to install: Python's own `http.client` and an iCalendar reader (`ical.py`) that expands recurring events (RRULE, RDATE, EXDATE, changed occurrences) in their own time zones.

- **iCloud Calendar and Other calendar** (`caldav_calendar.py`): discovery from `/.well-known/caldav`, the principal and its calendar home (iCloud starts at caldav.icloud.com; Fastmail, Yahoo and Zoho are known), every calendar with events or the one named. Each calendar's sync-token, else its ctag, else its etags, make the change marker.
- **Proton Calendar and Calendar link (ICS)** (`ics_feed.py`): the link is a secret, kept in a credential file. Asked at most every 15 minutes, with If-None-Match and If-Modified-Since.
- **Exchange Server** (`ews_calendar.py`): EWS with NTLMv2 or Basic; Autodiscover (JSON, then the signed-in XML) finds the server. A calendar view expands recurring meetings; SyncFolderItems' state is the sync token. A Microsoft 365 mailbox (MX at Microsoft 365, or Autodiscover points to outlook.office365.com) is sent to Outlook Calendar: the form swaps the password for **Sign in with Microsoft** once the address is typed. Exchange mail isn't read.

An unchanged marker answers with nothing new; a changed one answers 410, so the window is read again whole and what is gone is removed. TLS is always verified and https is the only way in; a redirect may only stay on the server's own domain. Errors are fixed labels; a password or link is never logged.

### Slack

Conversations you already belong to; it never joins channels or opens DMs. Per-conversation cursors, overlap rereads for edits, deferred retries for failed thread pages, and provider `Retry-After` honored across restarts (plus a random extra wait, so computers sharing a connection don't retry together).

**Slack's read limit.** Slack allows apps outside its Marketplace about one history or thread read a minute per workspace. A Slack sign-in or Maton connection gets no more than that, shared by everything on the same connection: this collector, another computer running The Machine for the same account, and your own scheduled posts that check a channel first. So:

- The collector spends at most one such read every `slack_read_seconds` and leaves the rest.
- It reads busy conversations within the hour and quiet ones once a day, and reads a direct message only when Slack says it has a new message. When several are due at once, the one most overdue for how busy it is goes first, so a day's batch of quiet conversations never holds up a busy channel. A conversation a to-do's run waits on goes before all of them, also before one whose read is under way (that one carries on after it, unless it is this conversation's own first read), and reads only what is new, with the threads that to-do comes from. The run doesn't wait for such reads: it ends its turn, the to-do stays Preparing, and the run carries on by itself in the same session once they are in (after 2 hours, it carries on without them). A run that is still at it 15 minutes after its own first ask records what it waits for instead, and a restart doesn't reset that clock: the to-do carries on by itself once the reads are in, if that is within 2 hours. After that it waits for Try again.
- A conversation Slack no longer lets you read (you left it, or were removed) never holds up the others. It is set aside, counted as unavailable on the Slack card, and tried again after an hour, then less often, up to once a day. Once Slack no longer lists it among your conversations and it was refused three times in a row, it leaves the list; what was read from it stays. A revoked sign-in or a rate limit is about the whole connection and still shows as a sync error.
- Posting isn't held back by this: a send Slack refuses as rate limited waits and goes out a few minutes later.
- A refused read (HTTP 429) waits at least Slack's `Retry-After`, never retries in a loop, and moves this Machine to another minute (below).
- The read rate and page size per transport are `SLACK_LIMITS` in `machine/sources/slack.py`. When The Machine's Slack app is approved for the Slack Marketplace, its `broker` row is the one thing to change.

**The first import** reads where the activity is. A quick look at every conversation (a call outside that limit) shows when a direct message last had a message and when you last read each channel. Conversations active today get their last 24 hours read first, then the rest of the week, and quiet ones come last. A direct message with nothing in the window isn't read at all. Signals start within minutes; the whole first import of a large workspace still takes hours.

**Several Machines on one workspace** (a team's hosted Machines, or a laptop and a server) share that one read a minute, so each reads in its own minute of a round, on the clock. The round starts at `slack_read_seconds`. When Slack refuses a read for the rate limit, the Machine takes another minute and the round grows by one (up to 10 minutes), so Machines that picked the same minute drift apart and a team of five gets a minute each. After 30 reads without a refusal it shrinks by a minute again.

### Salesflare CRM

Only colleagues' emails that don't involve you (yours come from Gmail) and meetings with notes. With `join_pipelines`, it adds your own user to accounts linked to opportunities in those pipelines (a POST, never another user).

A round lists accounts by their last email and last meeting date, 10 at a time, newest first, and stops at the newest account the last round read. Only accounts whose date changed are read (the account and its feed); a quiet round makes one list call per field and nothing else. Notes added later don't change a meeting's date, so a meeting read without notes (or with notes on its first day) has its account read again about 2 hours, a day, 3 days and a week after the meeting. The first round, **Restart sync** and a weekly round read the whole week.

Each sync first checks that the key still belongs to you. When Salesflare doesn't answer that check in time (a 5xx or a timeout) and the same key passed it within the last hour, the sync goes on. A refused key, another user or a new key still stops it. Feed reads and that check wait `feed_timeout_seconds` (60 by default).

### Android

**The Machine app** (`transport: app-feed`, `machine/sources/phone_app.py`): the app reads the phone's notifications with Android's notification access and posts them in batches to `POST /api/phone/notifications`. That needs both the dashboard's own sign-in (the hosted gate, or Tailscale) and the phone's device token (`X-Phone-Token`). On a hosted Machine, once the app's 30-day sign-in runs out, the gate passes on only that path and method with a well-formed token, capped and rate limited, and the Machine's own Caddy marks it (`X-Machine-Route: phone`) and drops the owner: the token alone then lets it in (`phone_app.gate_passed`), checked on the Machine. The app uploads only to the hosted Machine's slug host, which the cloud gives the signed-in dashboard at `GET /_machine/upload-host` when it pairs the phone, never to its name, which can pass to another account; a phone paired before that keeps its name until it is paired again (mobile/README.md). The signed-in app gets the token once (`phone_notifications_register`, which fails when the running app can't take the new account); the Machine keeps only its SHA-256, and **Remove** on the Android card ends it and drops that phone's rows still waiting (so does Disconnect, for every phone). Setting the same phone up again (`replaces`) ends its old token but keeps what it sent that wasn't read yet. A batch may say `"access": "off"` (Android's notification access is off on the phone): the card says so until a normal upload, and it doesn't count as a sign of life. A notification's `subtext` (Android's account line, up to 200 characters) is sealed with its text and kept as the event's `account_line`. Its `category` (Android's `Notification.category`, kept only when it is one of Android's own, `phone_app.CATEGORIES`, else none) is kept as the event's `category`, as the OpenClaw path keeps it: the overlap rule leaves out only the kinds a connection reads itself. The token is checked before the body is read: an unknown one gets 401 at once (20 a minute for all unknown ones together), and a body must arrive within 15 seconds. A time more than an hour ahead of the Machine's is brought back to it. Notifications wait in `android_inbox` sealed like the plugin's, one row per phone, key, time and change (a key is hashed with its phone, since Android's keys repeat across phones), and become events in the same way. Limits: 256 KB and 100 notifications a batch, 30 requests a minute and 3,000 notifications an hour per phone, 5,000 waiting. One-time codes, ongoing notifications and the app's own never come in, and nothing a notification says is logged. A phone with notification access that hasn't checked in for 4 hours (it does every hour, `SILENT_HOURS`) raises Needs you ("Phone disconnected") once that is also longer than its usual quiet (its longest gap in the week before; a day while it has none), so a night offline isn't flagged; one that says access is off has its own Needs you line instead. The phones push: each upload wakes the account's read at once (`collector_wake`; one that lands mid-read is read right after, and one during a failed read's wait retries it), and the Machine reads on its own only every 10 minutes (`READ_SECONDS`, for the quiet check), whatever `poll_seconds` says. A notification held back to settle (60 seconds after its last update, at most 5 minutes) is read as soon as it settles, and a failed read retries at the short `poll_seconds` backoff. A read that finds nothing adds no Recent syncs row (`commit_page(empty_receipt=False)`), and the empty rows an earlier Machine kept are dropped once. Until a phone has sent anything (its hourly heartbeat is enough), the card and the + Add tile say "Waiting for the phone", not Connected (`phone_app.waiting`), and the card is named after the phones' models (`Build.MODEL`; two as "A and B", more as "A and 2 more"), never "Android 2".

**Calls** (`machine/sources/phone_calls.py`, see mobile/README.md, Calls): a batch may also carry `calls` (at most 100: call id, time, direction incoming/outgoing/missed/declined, duration, number, the phone's contact name, presentation, country and the calling app when it isn't the phone's own). Each waits in `android_inbox` once per phone, call id and time, its number and name sealed, and becomes an `android.call` event (shown as a notification from Phone, with the phone mark). The metadata keeps the phone's own number and name next to `number_e164` (the call's country, else the owner's region, `crm_fixes.calling_code`; none when a national number doesn't fit that country's length, `phone_calls.NATIONAL`), so a reading can be redone. The Graph links a call by its number like WhatsApp's (`wa:` digits): an answered one both ways, a missed one only as seen. A number only calls show is marked `call_only` on its person and never goes to Network discovery (`discovery.network_numbers`). A call through an app whose connection here brings in its calls itself (`machine/services.py` `calls`, empty today) stays out while that connection is healthy, like notifications below; the phone's own calls always come in. They come in on the phone's own account, so its card is theirs too: `phone_calls.received` counts them (by the partial index `events_kind_android_call`) and the card shows them apart from its notifications. Each upload says `"call_log": "on"` or `"off"` (an app from before it: a batch with calls counts as on), kept per phone as `phone_devices.calls_state`. The Android calls tile under + Add is connected by the live phones whose last word was on (`phone_calls.sending`), named each, `via` that account.

**OpenClaw** (phones paired before, which keep working): the plugin peeks OpenClaw's event queue for notifications from your phone node, with periodic direct reads to catch gaps. That queue holds 20 events, so once more than 10 wait, the oldest Android notifications the plugin has saved leave it; other events stay. Repeated updates merge into one episode; one-time codes are omitted. Not a complete history.

A new notification from an app that has its own connection here (`machine/services.py` `android`), of a kind that connection brings in (`exclusions.COVERS`, by Android's notification category: `email` for Gmail and Outlook, `msg` for Slack, Telegram and Signal; never Teams, whose connection reads channel posts only with an admin's OK), is left out while that connection is on, reads and is healthy (a good read within 6 hours and no error since, `exclusions.connected_apps`), so the same message never comes in twice. It is worked out for each page (`EventsStore.connected_app_repeats`), so a connection added, signed out or mended counts from the next one. An app that can hold several accounts (`exclusions.SEVERAL_ACCOUNTS`) is matched only by its account line (Android's subText, metadata `account_line`), which must be exactly a connected address or workspace name (casefolded, spaces collapsed; never a username or handle, which can be a first name or another workspace's), never its title or text; one with no account line, another account's, or a longer line that contains the name ("Acme Community" for workspace "Acme") comes in. Any other category (a call, reminder or event) or none comes in, and so does every notification from an app not in `COVERS`: LinkedIn, Salesflare, X and GitHub (their connections read only part of what they notify), WhatsApp, WhatsApp Business, Google Calendar, Stripe and Intercom (which account can't be told). A notification already kept stays and takes its updates; nothing kept before is hidden or removed. Each one left out is counted in coverage spans as `default_rule` `android_connected_apps:<connection id>` with the rule's version.

### WhatsApp

Reads your existing `wacli` store (`auth status`, `messages list` only, always `--read-only`), rereading the last seven days. With `wacli sync --follow --profile-picture-budget 50`, it also asks that sync for the pictures of people in your Graph, at most 50 a day ([WhatsApp pictures](intelligence.md)). New messages arrive through the `wacli sync` that `assistant connect whatsapp` sets up (or your own). When WhatsApp logs the linked device out, wacli has no session left and the source stops with `whatsapp_unlinked` until you link it again; a session on another number is `account_identity_mismatch`.

### Telegram chats

`telegram_mirror.py`, a user service (`the-machine-<account>.service`, for example `the-machine-personal-telegram.service`), is the only process that holds the Telegram session. The collector reads its store read-only.

- **What it reads:** private chats and groups of up to 50 members; never channels, bots, Saved Messages or Telegram's service messages. It skips muted and archived chats unless listed in `telegram_include`.
- **First start:** the last `bootstrap_days` (7 by default, at most 30) of up to 100 chats, the window the other sources use, slowly. Then only what arrives.
- It never marks anything read and tells Telegram it is offline. Flood waits are kept.
- Message text and the session are sealed with a key derived from the message key (or the store's own `store.key`).
- **Sends** go through the store's outbox, keyed by the approved action, at least 20 seconds apart. A send that may have gone out is never repeated.
- When Telegram ends the login (`telegram_logged_out`) or stops accepting the app ID (`telegram_app_blocked`), the mirror stops for good and Connections says so. It never logs in again by itself.
- Disconnect (and `./install.sh --uninstall`) logs the device out at Telegram and deletes the store.

### Signal chats

`signal_mirror.py`, a user service (`the-machine-<account>.service`, for example `the-machine-personal-signal.service`), is the only process that runs [signal-cli](https://github.com/AsamK/signal-cli) for the account, as a linked device of the owner's phone. The collector reads its store read-only.

- **What it reads:** one-to-one chats and groups, from the moment of linking: Signal gives a new linked device no older messages. Attachments are kept as what they are (photo, voice message, file), never their content; view-once media keeps no content. Stories, reactions, calls and Note to Self are skipped.
- Edits replace the text, deletes for everyone clear it, and a disappearing message's text goes once its timer is up.
- It never sends read receipts or typing indicators.
- The linked device's keys stay in the store's `signal-keys/` folder. Message text and names are sealed with a key derived from the message key (or the store's own `store.key`).
- **Sends** go through the store's outbox, keyed by the approved action, at least 20 seconds apart, only into a chat the store already has. A send that may have gone out is never repeated.
- When Signal unlinks the device (`signal_unlinked`) or no longer accepts this signal-cli (`signal_outdated`), the mirror stops and Connections says so. It never links again by itself. That includes a signal-cli that refuses to start because it marked the account as no longer registered: the service stays down instead of restarting.
- When signal-cli exits, the mirror writes its exit code to the service's journal. If the account is no longer registered, it logs that reason too. The child's stderr text is never logged.
- Disconnect (and `./install.sh --uninstall`) deletes the keys and the store. The phone lists the device until it is unlinked there.

### Browser history

`machine/sources/browser_history.py`, from The Machine's browser extension (`extension/`, its store listing in `extension/STORE.md`; Chrome and Edge from one build, Firefox from `manifest.firefox.json`). The extension holds the `history` permission only once its owner agreed on its own first page (an optional permission, asked for on Agree and given back on Withdraw), never reads Incognito, and cleans every address before it is stored or leaves the browser (`extension/sanitize.js`), best effort: http(s) only; no address with a user name or password; no local, private or Machine addresses; no sign-in, password, invite, reset, bank or payment pages (by domain, first label and path, each path segment read decoded and normalized, so `%69nvite` is `invite`); no address that carries a token-like parameter; a billing, invoice, payment or checkout page (`ORIGIN_ROUTES`, a word of any path segment) comes in as its origin with no title; the path cut at its first segment that looks like a token (a UUID, a JWT, base64, a long hex, numeric or mixed id), nothing after it; everything after `?` dropped except Google's search words (`q`, and `tbm`, `udm` only with their own short values) and a few ids checked by shape (a YouTube video's `v`, a Hacker News item's `id`); a search whose words carry a token is dropped; a title with a one-time code is blank (`title`, `title_of` on the Machine). Other engines' result pages come in as visits without their words, as the privacy policy says. Every cut counts characters, never half of one. The owner's excluded sites stay out and a pause reads nothing, also not after it.

Pairing: **Connections**, + Add, Browser history (`browser_history_pair`) makes the account and a code (8 letters and digits, `[A-HJ-NP-Z2-9]{8}` shown as ABCD-EFGH, 10 minutes, once). The extension sends it to `POST /api/browser/pair` over the owner's own sign-in (the hosted gate's cookie, or Tailscale), never from a web page (an `http(s):` Origin is refused), and gets its token once: `tmbr1_[A-Za-z0-9_-]{43}`, kept as its SHA-256 in `browser_devices`. No web page can message the extension (no `externally_connectable`): the owner types the code, and the settings page shows the Machine's host before Connect. A browser sends to one Machine: another needs Disconnect first, which ends the old token. Another Machine's own https address is asked for as an optional host permission when it pairs. On a hosted Machine the upload host must come from `GET /_machine/upload-host` and differ from the dashboard name; any other answer, a 404 too, means no pairing (a Machine of its own, never under `themachine.computer`, uploads to its own address). No other name under `themachine.computer` is taken: those are the cloud's or, like `<name>.mcp.themachine.computer`, end TLS on another tenant's Machine ([Where it runs](ai-connections.md#where-it-runs)). A pairing made earlier to such an address ends on the next sync, with nothing more sent there. Every request refuses redirects.

`POST /api/browser/history` (exactly one `X-Browser-Token`, more is refused; sent without cookies to the upload host the extension stored when pairing: on a hosted Machine the one `GET /_machine/upload-host` names, never the dashboard name, which can pass to another account; with the owner's sign-in, or on a hosted Machine the token alone as the gate passes it on, `X-Machine-Route: browser`) takes `{ops: [...], synced, end}`, one ordered stream of the browser's operations, each with a stable `id`: `{op: 'visit', url, title, at_ms, transition, synced}`, `{op: 'remove', url, at_ms}` (that address forgotten up to then) and `{op: 'clear', at_ms}` (everything up to then). At most 256 KiB and 500 operations a batch, 30 requests a minute and 5,000 visits an hour per browser, 20,000 rows waiting, 10 browsers. The Machine checks every address again with the same rules (`clean`, the same cases in `extension/tests/sanitize-cases.json`) and seals address and title in `browser_inbox` (message_seal INBOX). A malformed operation is left out alone, the rest still count. It answers `{accepted, left_out}`, and the extension drops the operations it sent, by id, only when those add up to what it sent; any other answer keeps them, sent again with the same ids. One operation the Machine refuses on its own (400 or 413) is set aside and counted, so it holds up nothing behind it. 401 and 410 make the extension forget its token. The extension's worker owns its state: the pages ask it, it checks the settings again before each request and purges what they no longer allow (synced visits after that switch goes off, an excluded site), packs batches by their UTF-8 size, reads a long backfill with a stored cursor, and says when its queue had to leave old visits out (removals are never left out). Every 6 hours it reads the last 7 days again, at most 300 addresses, for visits a phone synced late with old times. An address longer than 2,048 characters is never stored or sent, and its removal is set aside. It remembers what was removed (address and time, or the time all history was cleared) so a backfill after pairing again never sends it back. A Disconnect it couldn't tell the Machine waits, one per browser pairing with its removals, and is retried: the removals go in bounded batches, each kept off the list once counted, then an empty batch with `end`; the settings page says so. Optional address permissions are given back once neither a pairing nor a waiting Disconnect needs them.

The sync turns them into `browser.visit` (title: the page's, else its host; body: the address) and `browser.search` (title: the words) events, marked reviewed: context for search and Talk, never a review, a to-do or a model call by itself. `source_id` is the address's hash and the second (a search's ten minutes), never the address, so one visit synced to two browsers is one event. The inbox leaves in the same transaction as the events it made (`commit_page`'s `consumed`). A removal is remembered when it is accepted, as the address's hash and its time (`browser_forgotten`, `'*'` for all history): every visit of that address up to then is deleted, and none comes back later, whatever the order, a backfill, another browser's copy or a token that ended since. A later visit comes in. All history cleared deletes every one this connection brought before then, 1,000 a read. Visits and searches are kept like every other source's events, with no age limit, until the owner removes them (a page removed, history deleted or cleared in the browser); a removal stays in `browser_forgotten` for good, one row per address, so an old visit sent again never comes back. A deleted one keeps only its id, kind and time, no address, title or metadata, and no version of a browser event is ever reviewed. Only search, Ask and Talk read them, through one path (`search_ask_browsing`): Ask keeps room for at most 4 pages and searches beside the messages, each labeled as a page they opened or a search they made, from nobody; a question about the owner's own web searches or pages (the first turn's `web`, asked only with Browser history in view) reads only those (`search_ask_web`): at most 12 searches, its subject's first, then spread over the days asked, each with at most 2 pages opened in the 10 minutes after it and before the next one, or at most 20 pages, answered as topics; a page or search that repeats is one, with each time (`search_ask.collapse`), in Ask and in search; Talk's search tool lists them as Browser history. Embeddings, review's events and related reads (`browser_history.readable`), family answers (`family_question_sources.accounts`) and every background job leave them out, so they go to the owner's chosen model provider only in search, Ask and Talk. The agent's own reads (`assistant_signals` events in `openclaw-plugin`) go through review's, so they never see them either. A page or search is never a to-do's evidence, a result's, a project's message, a stage move's, a relation's or a Graph link, held in one place (`machine/store/browsing_refs.py`): every reader of stored evidence drops it by the event's kind (so whatever was kept before stays out of an agent's brief, a preparation, a card chat, a result check and a connected AI), every writer is told so, triggers keep it out of the tables and lists that hold one, and the Graph never takes browsing in as a signal. Browser history never goes to a Fleet or the Shared Graph (`fleet.work_accounts`) or a connected AI (`AiApp.ai_accounts`), Work or not, and stays out of the Knowledge export. A move to another Machine never takes it, nor the browsers' pairings (`moving._without_browsing`): the new Machine pairs them anew. A restore from a backup ends every browser's pairing (`backup.apply_journal`), so a token ended after the snapshot never comes back: the browsers pair again. Remove on the card ends one browser; Disconnect, or the extension's own, ends its token, and what it sent that wasn't read goes with it.

### Obsidian

`machine/sources/obsidian.py`, from The Machine desktop app (`desktop/src/vault.rs`): a vault is a folder of Markdown files on the owner's computer, so the app reads it there. No Obsidian plugin and no port of its own: the app calls three owner actions over the link it already has (`api/action` with the dashboard's CSRF token and the Machine's Origin; TLS through the hosted gate, or the owner's own Network). **Settings, Obsidian** in the app lists the vaults in Obsidian's own `obsidian.json`, or takes a typed folder, and the folders to leave out.

- `obsidian_connect {vault, connection}` makes the account (`obsidian`, Personal) with a new connection id and takes the vault's folder name as its `display_name`, live, without a restart. The app saves the vault only after the owner selects Save, so the folders to leave out are set before the first read. The same vault again (its connection id) keeps its account; another vault disconnects the old account first (its notes go, as on Disconnect) and starts a new one, so it never inherits the old one's area. `obsidian_known` and `obsidian_notes` carry the connection id and are refused without it, so only the app that has the vault sends or deletes its notes.
- `obsidian_known {after}` pages through what the Machine has, `[key, hash]` 2,000 at a time. The key is `sha256("obsidian\n" + path)[:32]`, so a path never sits in an id, a checkpoint or `obsidian_notes`; the hash is the first 16 hex of the file's SHA-256.
- `obsidian_notes {ops, vault, done}` takes at most 200 operations in the action's 64 KB: `{op: 'note', path, mtime_ms, hash, text}` or `{op: 'gone', key}`. The app sends a note whose hash differs from the Machine's, and `gone` for a key the Machine has that is not in the vault now (deleted, renamed or newly left out), so deletes hold after a reinstall too. A read that couldn't open a folder or an entry sends no `gone`. `done` ends a full read.

The Machine checks every path again (`clean_path`): relative, `/` only, no empty, `.` or `..` part, no hidden part (`.obsidian`, `.trash`, `.git`), no control character, `.md`, at most 512 characters; a bad operation is left out alone. A note is an `obsidian.note` event (title: the file's name; body: its Markdown, up to 40,000 characters; metadata: path, folder, vault), stored with the manifest row in one transaction under the account's fence (`commit_page`'s `after`), sealed with the rest when message protection is on. A gone key is a tombstone with no name, path or text. The first full read of a vault is context (reviewed); after it, a note changed in the last 2 days is reviewed like a new message, so a task in it can become a to-do, in Work or Personal by what it is about (`todo_areas`). A vault keeps at most 50,000 notes. The app skips hidden folders, files that aren't `.md`, notes over 1 MB and the folders left out, waits until a note has been still for 2 minutes, and looks every 5 minutes.

#### A folder on the Machine, and Obsidian Sync

`machine/sources/obsidian_local.py`: two more ways in, set up with `assistant connect obsidian` or **+ Add, Obsidian, Other ways**. Both are a vault folder the Machine reads itself every 5 minutes with the desktop app's rules (one scanner for both), and the same `plan()`, events and manifest. Each new folder is a new connection, Personal; a folder already connected is refused.

- **A folder on this computer** (`obsidian-folder`, self-hosted Machines only): a vault already on the Machine's computer, kept current by Obsidian itself or by the owner's own sync. Read where it is, never written.
- **Obsidian Sync** (`obsidian-sync`): [Obsidian Headless](https://obsidian.md/help/sync/headless) (`obsidian-headless`, pinned, installed beside the Machine's data the first time; Node.js 22 or later; an Obsidian Sync subscription). Setup signs in to Obsidian (the password and the vault's encryption password go to `ob` on its stdin, never its command line or a log), picks the remote vault and runs `ob sync-setup` on the folder, then `ob sync-config --mode pull-only`, so nothing on the Machine goes back to the vault. Each read runs one `ob sync` first; there is no sync process between reads. Sign-in and keys stay in Obsidian Headless's own store on the Machine (`~/.config/obsidian-headless`, readable by this user only). Pull-only makes the folder match the vault, so a new setup needs an empty or new folder (a vault already on the computer is read with **A folder on this computer**); a self-hosted Machine takes any such folder, a hosted one keeps the vault in a folder of its own beside its data, one connection per vault. Disconnect unlinks the vault (`ob sync-unlink`) and, on a hosted Machine, removes that folder after the unlink. A read that finds no note at all (a drive not mounted) marks nothing gone.

Obsidian advises against running its desktop Sync and Obsidian Headless on one computer. Where Obsidian itself runs on the Machine's computer, use **A folder on this computer**.

Moving your own Obsidian Headless sync over (self-hosted): when the vault folder already syncs with an `ob` setup of your own (say a `systemd` user service running `ob sync --continuous --path ~/vault`), setup takes that folder in place, with no new sign-in and no download into another folder, and says to stop the other sync first: two syncs on one folder fight, and `ob` refuses a second one while the first runs.

1. Stop and disable your own sync: `systemctl --user disable --now <your ob service>`.
2. Run `assistant connect obsidian`, pick **Obsidian Sync** and give the same folder.
3. The Machine syncs that vault before each read, with the setup as it is (its mode too). Its files stay where they are, and Disconnect leaves that setup alone.

Read only: the Machine has no action that writes to a vault. Note text is untrusted like any message: reviews read it as evidence, and connected AIs get it inside `<untrusted source="obsidian">` through `search_notes` and `get_note` ([AI connections](ai-connections.md)), in the connection's area as to-dos are. A to-do's run reads them as knowledge too: its preparation gets the notes in its area that bear on it (recall's `notes` block, `ObsidianApp.note_lines`: up to 4 by meaning, or by words without it, each cut to 280 characters, 2,000 in all, inside `<untrusted source="obsidian">`), and the run can look further with `assistant note-find '<words>' --job <job>` and read one whole with `assistant note <id> --job <job>`. The area is the to-do's one area (`todo_areas.current`, a pin included); with none, no notes. A note is in the area of what it is about where the review judged its thread (`share_threads`: the owner's own life Personal, a client's or the team's Work), else its vault's; judged Work in a Personal vault, it reaches a Work to-do only when the owner has one company. A connected AI's tools judge each note the same way. In a to-do's run, `events` and `related` leave Obsidian out (its notes come through `note-find` and `note` only), and anywhere else they return a note's name and text inside `<untrusted source="obsidian">`. Notes export, move and delete like every other source's events; Disconnect removes a vault's notes, their versions and `obsidian_notes` (`obsidian.forget`, `Store.exclude_sources`), which holds only hashes. The Mac App Store build leaves Obsidian out for now: its sandbox needs a security-scoped bookmark to read a folder later.

### OpenClaw Gateway

Failed agent runs on Telegram, refused hand-offs and failed Telegram sends, grouped per half hour with secrets redacted. The first Gateway source also carries **The Machine's own errors** (`machine.fault`): see [The Machine fixes itself](usage.md#the-machine-fixes-itself).

### GitHub

Notifications on threads you take part in (review requests, mentions, assignments, comments, threads you opened), each with the issue or PR and its latest comment. GET requests only; nothing is marked read. Each run checks that `gh` is logged in as `login`. Optional failed workflow runs per repository.

### Stripe

Only events worth a look are stored: failed payments, disputes, ended subscriptions, scheduled cancellations, past due or unpaid, and new subscriptions of at least `large_subscription_monthly` a month. GET on the account, events and customers only; it never refunds, retries or changes anything. Each run checks the key belongs to `stripe_account`. Signed in with Stripe, the refresh token stays on the Machine (like Zoom's) and a Work Fleet admin can share the account with the team. For a direct key, create a restricted key with read access to Events, Customers and Account.

### Intercom

Conversations updated in the last seven days (`bootstrap_days`), read in frozen search windows whose cursor commits with the conversations. Polls overlap six hours, the whole window is reread daily, and an expired cursor replays its window.

Each conversation also keeps who on the team last closed or answered it and when the customer last wrote (admins only: bots, Fin and notes never count). An open to-do made only from Intercom closes by itself, with Undo, once someone on the team closed the conversation after the to-do was made, or answered it there and the customer hasn't written since, when a reply was all the to-do asked. A close or reply from before the to-do that the sync read in only after it counts too (each keeps when it was first read, `seen`): the review that made the to-do never saw it. The first sync after an update reads the conversations of open to-dos once more (up to 50) to fill this in.

**Read-only by design:**

- REST with API version 2.11, and only `GET /me`, `GET /conversations/<id>` and the conversation search (a read-only POST). Anything else is refused before the token is read, so reading never writes.
- Replies are separate: see [Intercom replies](usage.md#intercom-replies).
- Connecting reads the workspace from the token on `GET /me` and keeps its ID and name, the admin and the region (US, EU or Australia). Every sync checks the workspace and admin again, exactly.
- A token from another workspace can't replace an account's own: add it as another account.

**Limits:** Intercom returns at most 500 parts per conversation. The opening message keeps up to 20,000 characters and the latest history fills the rest of a 40,000-character body; anything cut is flagged. Attachments aren't collected.

**Connecting:** Sign in with Intercom, through the app The Machine (Read conversations, Write conversations, Read one admin).

- From a hosted Machine's account page or dashboard. Its token reaches the Machine sealed and lands in the same private credential file, with the same allowlist. The dashboard's Add links there.
- A self-hosted Machine paired with an account can too, from its own dashboard: Connections, Customers, Intercom, then Sign in with Intercom (see [the Fleet](fleet.md)).
- There's no token to paste from a developer console.
- A Work Fleet's admins can share one Intercom with the team's Machines over The Machine Network, sealed ([Network](network.md#shared-connectors)).

### LinkedIn

Inbox conversations and messages (`connectors/linkedin.py` with `integrations/linkedin_inbox.py`), read through LinkedIn's own messaging API from a tab parked on `linkedin.com/robots.txt`, so nothing is marked read. No API key needed.

- **When:** hourly in waking hours only (`poll_seconds`, `active_hours`), to keep automated LinkedIn traffic low. Outside them Connections says when it reads again, and the night doesn't count as a stale sync.
- **Paging:** pages follow LinkedIn's own cursors and commit with the messages. An unfinished scan continues after 30 seconds and keeps its lower bound through outages, however long; only a completed scan advances it.
- Spam is skipped.
- **Signed out:** a busy browser retries in 10 minutes, a signed-out one hourly. Connections shows "Signed out of LinkedIn", and setup and doctor say in plain words that LinkedIn is signed out in that browser.
- **Tabs:** every tab the reader opens is closed when it's done, also tabs a stopped run left behind. A sign-in tab you opened yourself stays.
- **Slow or stalled:** each LinkedIn request gets 12 seconds; one that takes longer shows as "LinkedIn was slow to answer". Through a DevTools address the reader wakes its tab before running in it, since a browser that stays up for hours can hold a background tab frozen. A tab that still doesn't answer shows as "The browser didn't answer" (`linkedin_browser_stalled`), not as LinkedIn being slow. Both retry in 15 minutes. X reads the same way (`x_read_timeout`, `x_browser_stalled`; see [X](#x) for how long it waits).
- **Connections:** each connection's title and company, profile link and the day they connected (`linkedin_since`, shown with the LinkedIn link) go onto the people already in the Graph (`linkedin_connections.py`), from the My Network, Connections list, 40 at a time. The headline's part before its first separator gives them: "Head of Sales at Acme" both; a role without "at" ("VP Sales and Strategy", one with a role word in English, Dutch, French, German, Spanish, Italian or Portuguese) the title alone; "Founder, Acme" the title and Acme only when the Graph knows them at Acme, else the title in their words. Slogans ("Helping teams grow") give nothing. No profile is opened and no person is made: a connection matches by profile link (vanity or member id), else by full name and company when exactly one person fits, else, without a company to compare, by a full name (case, accents and spacing aside) that exactly one Graph person has, who has no other profile link, and no other connection on the page has. Never by a first name alone. A new title or company is a line in the person's timeline ("Now Head of Sales at Acme, was Sales Lead at Acme"), only when the headline itself changed. Paced like a person: one page per step, a random 8 to 20 minutes apart, at most 24 a day, 9 to 21 local time, never while the sync fails or before its first import, a day off after any failed or odd answer, a new pass a week after the last one started. 500 connections take about 3 hours, 3,000 about four days. `"connections": false` on the account turns it off.
- LinkedIn's query IDs are pinned; `linkedin_inbox.py discover` refreshes them when LinkedIn changes its client.

**Which browser:** by default the reader uses OpenClaw's `openclaw` browser profile. A browser holds one LinkedIn sign-in per profile, so a second account gets a browser profile of its own: `"browser_profile"` on the account, or `"browser_cdp"` to read through a browser's DevTools address instead of OpenClaw's browser commands (like `http://127.0.0.1:9222`). It reads and sends there. Without those on the account, the reader takes `LINKEDIN_INBOX_BROWSER_PROFILE` and `LINKEDIN_INBOX_BROWSER_CDP` from its environment.

### X

Replies, mentions and the DM inbox for each X account signed in to the OpenClaw browser (`connectors/x.py` with `integrations/x_inbox.py`). It reads through the owner's own signed-in x.com session (the same requests x.com makes, not X's developer API) from a background tab, so nothing is marked seen. No API key needed.

- **Several accounts** can share the browser through X's account switcher. x-inbox switches to the one it reads and always back to `primary`, one run at a time, and only while no other job holds the browser lease.
- **When:** poll it hourly or less often (`poll_seconds`, default waking hours 07:00 to 23:00 via `active_hours`): X is sensitive to frequent automated reads. Outside its hours Connections says when it reads again, and the night doesn't count as a stale sync.
- Encrypted X Chat isn't read.
- **X's web app:** the reader takes the web app's public client token from what X serves: from the page of its new web app, or from the main script of the one before it. X moves accounts between the two. The token in neither shows as `x_query_unavailable`.
- **Short outages:** a read X's web app answers oddly or slowly (`x_query_unavailable`, a 5xx, `x_read_timeout`, `x_browser_stalled`) is tried again after 15 minutes, then 30, 60 and so on up to `poll_seconds`. The first two leave the connection as Connected, with the tries under Recent syncs; the third in a row shows on it, until a read works.
- **Signed out:** as with LinkedIn, Connections shows "Signed out of X" with a plain-language hint, and the reader closes the tabs it opened.
- Replies and DMs can be sent too, only after your approval (see [message actions](usage.md#x-replies-and-dms)).

**Which browser:** by default the reader uses OpenClaw's `openclaw` browser profile. A browser holds one X sign-in per profile, so an account can also have a browser profile of its own: `"browser_profile"` on the account, or `"browser_cdp"` to read through a browser's DevTools address instead of OpenClaw's browser commands (like `http://127.0.0.1:9222`). It reads and sends there. Without those on the account, the reader takes `X_INBOX_BROWSER_PROFILE` and `X_INBOX_BROWSER_CDP` from its environment.

### Trello

Actions on the cards of one board per account (created, moved, renamed, due dates, comments, a card deleted), GET only, so the board is never marked viewed. It connects with Sign in with Trello, through the app The Machine (scope read, expiration never), from a hosted Machine's account page or dashboard, or a paired self-hosted Machine's dashboard; the board is picked on the way back. Starts with the last seven days (`bootstrap_days`), then follows new actions with a short overlap; a long catch-up continues where it stopped.

### Google Meet

Generated transcripts (`google_meet.transcript`) and Gemini notes (`google_meet.notes`) of meetings the signed-in user organized, GET only: Meet conference records, their participants, transcript entries and smart notes (Meet REST API, `meetings.space.readonly`), and the Gemini notes Google Doc by its document id (Docs API `documents.get`, `documents.readonly`). No Drive scope. It never turns on transcription and writes nothing. Meet signs in on its own, with The Machine's Google Meet app (its own Google Cloud project and client, apart from the one for Gmail and Calendar), so Gmail need not be connected and Gmail's and `gog`'s scopes never change. It works like Zoom: the broker (`google_meet_broker.url`, the `google_meet-broker` credential) keeps the app and its secret, this machine keeps the refresh token in `mail_grants.py` (provider `google_meet`, forgotten on Disconnect, not revoked at Google), and `google_api.py` asks the broker for each access token. Each run replays the last seven days (`bootstrap_days`) for late or edited notes, and resumes from committed page checkpoints. Meet keeps conference records for 30 days. Each carries the call's `start_at`/`end_at`, so the calendar meeting at that time shows Gemini's notes under Notes and the transcript under Transcript, marked From Google Meet (`meeting_notes.py`, matched by time; never in place of the owner's). Gemini's notes go by their doc's title (the meeting's name) and list who was in the call (`participants`), so a review can tell whose an unassigned next step is: the owner's when they were the only one there.

### Salesforce

What changed in the owner's Salesforce (`connectors/salesforce.py`), the way Salesflare's CRM comes in: new opportunities and each change of their stage or amount (`salesforce.opportunity`, on a Graph project named after the opportunity, with its account and contact roles), open tasks assigned to the owner and when one is done (`salesforce.task`), and calls, tasks and meetings logged with notes (`salesforce.activity`; logged emails are left out, since the owner's mail comes in already). The sign-in is the owner's own (OAuth with PKCE, scopes `api` and `refresh_token`) through The Machine's Salesforce app at a token broker; the refresh token stays on the Machine. Calls go only to the org's own `*.salesforce.com` or `*.force.com` instance, GET only, except **Update contact details** (off by default, shown as a preview first): a contact's job title, phone or LinkedIn field, never anything else.

### Granola

Granola's notes (`granola.notes`: its summary, plus the owner's own notes) and transcripts (`granola.transcript`) of meetings the owner was in (`connectors/granola.py`), GET only, from Granola's public API (`public-api.granola.ai/v1`: `/notes`, `/notes/{id}`, `/notes/{id}/transcript`) with a personal API key. Granola offers OAuth only on its MCP server, whose tool answers are free text with no documented shape, so the connector uses the documented REST API and a pasted key. The key is opaque (no prefix or length is assumed) and has no expiry field; a 401 asks for a new key. Each run lists notes updated since the last one (a two-hour overlap), reads at most 25 per run at Granola's pace (5 requests a second), and keeps a note Granola is still writing for the next run. A note matches its Calendar meeting by the calendar event id Granola gives, else by time and host (`meeting_notes.match`); attendees link to the Graph by address. Notes Granola deletes are removed here too.

### LeadDelta

The owner's LinkedIn connections as LeadDelta keeps them (`connectors/leaddelta.py`, `leaddelta_people.py`): GET only, one
endpoint of LeadDelta's REST API (`api.leaddelta.com/profiles/v1/public`, paged with `skip` and `limit`), with an API
key in an `apikey` header. LeadDelta has no OAuth, and its MCP server is in beta, so the connector uses the REST API and
a pasted key. The key can also change the LeadDelta workspace, so the code asks nothing but that one GET, and never
follows a redirect. It brings in no messages and makes no to-dos.

The whole list is read about once a day, 25 pages of 200 a run, at most 50,000 connections, and kept in its own table
(`leaddelta_people`): name, addresses, phones, title, company, location. After each full pass, the connections it no
longer lists are marked gone, and the list is matched to the people already in the Graph: by address first (a shared
inbox's address like sales@ or info@, one two connections list, or one two people have matches nobody), else by full
name when exactly one person and one connection carry it. It never makes a person. A match keeps title, company,
location and phone as facts on that person (source LeadDelta, below what they say on their own profiles), and in each
Graph build the personal addresses of a matched connection LeadDelta still lists join that person, only through the
match, so a later email from one is them from the first message. A connection it didn't match joins nothing. Its
title, company and location reach a model inside `<untrusted>` marks (preparations, the agent's Graph look-ups). A new
title or company is a line on their page, the same one LinkedIn's connections write, and never twice for one move.
Delete permanently empties their rows down to a marker (the account and LeadDelta's id for them), so that connection
is never read in again.

### Microsoft Teams

1:1, group and meeting chat messages (`teams.message`), and with the admin's OK channel threads, meeting transcripts (`teams.transcript`) and Copilot's meeting notes (`teams.notes`), through Microsoft Graph (`ms_graph.py` allowlist): GET only, and one write, a chat reply the owner approved (below). Delegated scopes: `Chat.Read` (no admin consent) for chats; `ChatMessage.Send` (no admin consent) for replies; `Team.ReadBasic.All`, `Channel.ReadBasic.All` and `ChannelMessage.Read.All` for channels; `OnlineMeetings.Read`, `OnlineMeetingTranscript.Read.All` and `OnlineMeetingAiInsight.Read.All` for meetings. `ChannelMessage.Read.All`, `OnlineMeetingTranscript.Read.All` and `OnlineMeetingAiInsight.Read.All` need an admin's consent; the hosted setup page shows the link for it. Copilot's notes (`/copilot/users/{id}/onlineMeetings/{id}/aiInsights`) also need a Microsoft 365 Copilot license. Personal Microsoft accounts are refused (`teams_work_only`): Graph has no chat API for them. A 403, 404 or 410 on one chat, channel or meeting (left, another organization's, kept from the app by a policy, or deleted) sets that one aside (`set_aside` in the checkpoint) and the others are read; a deleted or archived team's channels are left out; a list page Graph no longer serves (410) reads that list again from its first page, once; only an expired or revoked sign-in, or a scope not granted, asks to connect again.

Graph's message delta is application-only, so it reads like this: the chat list ordered by last message is the change feed; each changed chat is read with `$filter=lastModifiedDateTime gt` its own cursor (edits and deletes come back as changes), at most 25 chats a run, the rest in the next. Channels are read once per pass, newest threads first, with replies. A meeting chat's "call ended" or "transcript" system message queues its meeting; for up to two days it is looked up by join link, then its Copilot notes, else its transcript (WebVTT, speaker lines), else nothing: the meeting chat is the record. What is missing and why (`admin`, `license` or `blocked` by the tenant) is kept in the checkpoint and the card says it in one line. Bots, apps and system messages are skipped. Throttling (429 and `Retry-After`) waits as every Graph source does. Each message has `chat_id` (a chat id, or `<channel id>:<root id>` for a channel thread), the sender's work address and a Teams link.

A to-do from a 1:1, group or meeting chat can reply in that chat (`kind: teams`, `teams_send.py`): one `POST /chats/{chat}/messages` as the owner, only after their Send on that exact text. Before it, read-only checks: the sign-in has `ChatMessage.Send`, is the owner's own, and the chat is one they are in. Graph has no idempotency key, so an unclear outcome is looked for in the chat afterwards and never sent again. A Fleet-shared sign-in only reads. Never a channel post: a reply in a channel thread happens in Teams. A connection from before `ChatMessage.Send` keeps `missing.replies: reconnect`: its card says "Reconnect to send replies." with a Reconnect, the planner keeps the reply text for the owner, and an approved reply fails with "Reconnect Microsoft Teams to send replies. Nothing was sent." The first read covers seven days; older chats come in through History (`history_page`, one page per step). No presence and no calendar: Outlook Calendar has those.

### Zoom

The AI Companion summary of each meeting you hosted (`zoom.summary`), and its transcript when Zoom has one (`zoom.transcript`). GET only: nothing is written to Zoom. The matching calendar meeting shows the summary in its Notes and the transcript in its Transcript, marked From Zoom, next to what the owner added there (`meeting_notes.py`).

- **Sign-in:** your own (user-level OAuth through a Zoom Marketplace general app), not an account-wide Server-to-Server app, so it reads only your meetings.
- **Broker:** it works like the Microsoft broker. The broker (`zoom_broker.url`, the `zoom-broker` credential) keeps the app and its secret. This machine keeps the refresh token in `mail_grants.py`, and the one Zoom rotates on every refresh comes back as `refresh_token` and replaces it.
- **Or through Maton** (`transport: maton`): your own Zoom connection at Maton, with the Maton key in a credential file. The key only ever goes to `api.maton.ai`. Maton opens neither the summaries list nor past-meeting instances, so each past meeting's latest instance is read, and transcripts are not read (their download link is on zoom.us, which never gets the key).
- **Scopes:** `user:read:user`, `meeting:read:list_summaries`, `meeting:read:summary`, `meeting:read:list_meetings`, `meeting:read:list_past_instances` and `cloud_recording:read:meeting_transcript`.
- **Each run** lists the summaries made since the last one, with a day of overlap for late or edited ones (the first run reads seven days back). When that list is closed to your sign-in, it lists your past meetings and their instances instead (or each one's latest instance, when the instances list is closed too; one-off meetings from before the window are skipped). Zoom's past meetings list leaves out recurring meetings and your personal meeting room, so those are added from your scheduled meetings and your profile: up to 40 a run, your personal room always and the recurring ones taking turns, read before the one-off meetings. Summaries already read don't count toward a run's cap, and when Zoom slows the sign-in down (a rate limit), the run reads what it found, stops there and waits as long as Zoom asks. A meeting Zoom answers with an error is passed and tried last on the next runs; after three such errors in a row, at least ten minutes apart, it is left alone for a day. When it answers again, it is read back to where its reading stopped (30 days at most, or the first look-back when that is longer), so no summary is lost. From its third rest on, it no longer holds up the one-time look-back. Until each has had its turn in a run that finished, runs look back as far as a first run (`bootstrap_days`). When one personal room link is on several invites, its notes go to the invite the meeting overlapped.
- Summaries need a paid plan, AI Companion on during the meeting, and no end-to-end encryption.
- **Matching:** `meeting_notes.py` matches notes to their calendar meeting by the Zoom meeting ID in the invite at about the same time, else by time (and the host among the guests). Two that fit equally match neither.

### Meeting notes

Notes can also be added to a meeting itself (`meeting.notes`, one per meeting, `source_id` `notes:<the meeting's event id>`, on the meeting's own calendar account):

- pasted or uploaded by the owner in the meeting's details in the Calendar;
- saved by a Do it run or the owner's own chat (`meeting_notes` on the `assistant_signals` tool, `assistant meeting-notes`), up to 400,000 characters of Markdown;
- written by The Machine from the meeting's transcript when the owner taps Generate notes on a meeting with a transcript and no notes (`meeting_writer.py`: on the service, in parts that each fit one model turn for a long transcript, on the owner's model and within its usage limits; marked `written_from: transcript`, dropped if notes come in meanwhile).

They carry the meeting's guests, so they are Work or Personal and shared as the meeting is. A signal review only reads them. Reviews then use the notes for that meeting's follow-ups: a to-do per next step that is the owner's ([Fleet](fleet.md#meeting-follow-ups)).

### Docs

Comments, replies and @mentions on the owner's docs (`docs.comment`, `docs.mention`), suggested edits on docs they own (`docs.suggestion`, Google suggestions or Word tracked changes) and docs shared with them (`docs.shared`).

**Sign-in:**

- It borrows the sign-in of the owner's own Gmail/Calendar (broker transport only, never `gog`) or Outlook account for the same address, and adds no Gmail or `gog` scope.
- Microsoft documents need no Outlook. Without one, the Docs connection has a sign-in of its own (`own_grant`) with only the Docs scopes (`User.Read`, `Files.ReadWrite.All`, `offline_access`, sign-in), which the broker never answers for mail or calendar and the Outlook connectors never use.

**Google scopes:** reads ask the broker for `https://www.googleapis.com/auth/drive.readonly` (Drive files, comments, export, and Docs `documents.get` for suggestions). Posting a reply asks for `https://www.googleapis.com/auth/drive`, a separate opt-in, because `replies.create` takes no narrower scope that covers docs the app didn't open.

**Microsoft scopes:**

- Connecting Microsoft documents asks for `Files.ReadWrite.All` in one consent. A connection from before with `Files.Read.All` only gets **Allow edits** (the source `microsoft_docs_write`, refused when Microsoft doesn't grant it).
- Reads ask for `Files.Read.All` (`/me/drive`, its delta, `sharedWithMe`, and items on shared drives).
- Microsoft's `sharedWithMe` returns nothing after November 2026, and `/insights/shared` goes too. An empty or refused list is no error: the rest of the sync goes on, nothing that came in before changes, and a refused list is asked again an hour later.
- From then on, shares, and mentions in files that aren't the owner's, come in only as Microsoft's own mails in a connected Outlook (or other) mailbox. Mail from `sharepointonline.com` always reaches the review, never set aside by the first pass. Without that mailbox, or when the sharer sends no mail, they are lost. Comments, mentions and tracked changes in the owner's own Word files don't change.
- `.docx` files are downloaded only from Microsoft's pre-signed hosts, without the token, to read comments, mentions and tracked changes.
- Microsoft Graph can't reply to Word comments, so those replies stay drafts.

**The files consent:** without it the sync fails with `docs_not_connected` and the to-do asks for it. A hosted Machine gets it from its account page's Docs tile, which the control plane announces with `docs_consent` (`true`, or the providers it offers it for, such as `["microsoft"]`). A paired self-hosted Machine signs in with the `microsoft_docs` source through the control plane, and `microsoft_grants.docs` keeps the new sign-in and adds the Docs connection, Outlook connected or not.

**Reading:** the first run looks back 30 days and only learns existing suggestions; polls overlap two hours. Events link people by the commenter's email, and follow the account's Work/Personal label and the [Shared Graph](shared-graph.md) rules like mail.

**Acting on docs:**

- A to-do's preparation can read one doc's text with `assistant doc --event <id> --job <job>`, only while that job runs and only for the task's own doc events.
- It can also find docs with `assistant doc-find '<words>' --job <job>` (Docs connections of the to-do's area) and read one by `--file <file id>`: one that search found for this run, or a Google Doc linked in the task's messages or in what the owner wrote in its chat. A link counts in any form (`google_links.py`): with an account or domain in it, a `drive.google.com` link (read as the Doc, Sheet or Slides file it turns out to be), behind a link checker such as Outlook's Safe Links, with its id cut by a line end in a quote, or behind other words in an HTML message.
- A Google Sheet or Slides file linked there reads the same way (`google_files.py`): read-only, for that run. A sheet gives its tabs, then the linked tab or range first and the other visible tabs, as the values they show, up to 2,000 cells (500 rows and 50 columns of a tab, six tabs a call). Slides give text and speaker notes in order, 60 slides a call. `--range 'Tab!A1:H200'` or `--range 21-40` reads another part. Its sign-in needs `spreadsheets.readonly` and `presentations.readonly` (Google classes both as sensitive, not restricted), or a wider scope it already holds.
- In OneDrive, `doc-find` finds files of any kind by name, type and link (the owner's own OneDrive, not SharePoint sites or files shared with them). It reads the text of Word, PDF and plain text files. A PDF is read in a process of its own with a time and memory limit, up to 10 MB; scanned and protected ones give no text. Found files are never docs to edit.
- All of this, and the writes below, only while the connection's **Can do things** is on ([abilities](#abilities)).

### Abilities

Every connection brings in signals; one that can send, reply, change events, work with docs or keep tasks (Todoist, Microsoft To Do) can also do things (`abilities.py`). One with both shows two switches on its card, **Brings in signals** and **Can do things**, and one of them stays on. Off is kept on the account as `"signals": false` or `"actions": false`; a connection without those keys has both on, so nothing changes for connections from before.

- **Brings in signals off:** no sync runs (the service restarts to stop it). The card shows no sync counts. A Docs connection still checks its consent hourly (`docs.refresh`), so its card says what it may write.
- **Can do things off:** no draft through it (`next_actions.validate`), no approval through it (`Store.confirm_action`), no doc reads, finds or writes, no calendar changes, and nothing written to Todoist or Microsoft To Do.
- **Google Docs without drive.readonly:** a Docs connection works with `documents.readonly` (a Google Doc's text by its id) and `drive.file` (new docs, and the docs this app made: finding them and their comments). Neither is a restricted scope. With `drive.readonly` it reads, finds and syncs every doc, as before.
- **Google Sheets and Slides:** a hosted Machine's Google Docs sign-in asks for them only with **Allow Sheets and Slides** on its card (the source `google_docs_files`, announced by the control plane with `docs_files_consent`), never by itself. A self-hosted Machine's `gog` Google sign-in reads them when it already holds `spreadsheets`, `presentations`, `drive` or their read-only forms; nothing asks `gog` for more, and that sign-in's own Google project needs the Sheets or Slides API on. Excel and PowerPoint files in Drive aren't read.
- **Editing Sheets and Slides:** only after **Allow edits to Sheets and Slides** on the same card (the source `google_docs_files_write`, announced with `docs_files_write_consent`), which asks for `spreadsheets` and `presentations` (or a sign-in that already holds `drive`). Never asked by itself, never through `gog` ([Sheet and Slides edits](#sheet-and-slides-edits)).
- A `doc_reply` next action goes through the same review and confirm as email (`next_actions.DocReplyTransport`: posted once, never re-sent on an unknown outcome).
- A `doc_write` next action creates a doc or edits one of the task's own docs, the same way ([Doc writes](#doc-writes)).

### Doc writes

`doc_writes.py` makes a new doc, or an edit to a doc of the task's own doc events, only after the owner's review and confirm. Telegram links to the dashboard's review, chat never writes in the same turn, and Talk reads the whole change aloud and waits for a yes.

**What an edit can do:** replace text within a paragraph (`{find, replace}`), add paragraphs after one (`{after, insert}`) or at the end (`{append}`); `# ` to `### ` lines become headings. Google Docs also takes formatting, in the same `documents.batchUpdate` and scope: `{format, style}` makes text that is in the doc once bold, italic, underlined or plain, or its paragraph a heading (`h1` to `h3`), normal text (`p`), a list item (`bullet`, `number`, `no_list`; these and the headings may run on with `through`), a page break before it (`page_break`) or space after normal paragraphs (`space`, with `through` too: 10 pt, or none on a list item that its list goes on from; a range with nothing to space is refused); `{format, link}` links it (https only). New Google text may hold `- ` and `1. ` list lines, `**bold**`, `*italic*` and `[text](https://link)`; the rest of it is plain. A new Google Doc's normal paragraphs, and each list's last item, get 10 pt after them, through the `batchUpdate` fill and the HTML upload alike, and new paragraphs inserted next to a spaced normal paragraph get the doc's own gap the same way. The paragraph they follow keeps its spacing, unless it is a list item: none when a new item goes on from it, the gap when it now ends its list. A list spaced after every item (the owner's own pattern) is left alone: new items copy its spacing. After a list item the gap is that list's own (after its last item); a list with none there is copied as it is too. Word and Notion take text only. Tables aren't made, and paragraphs with suggestions, tracked changes, fields or text boxes, and tables and images, are left alone.

### Sheet and Slides edits

`file_writes.py`: a `doc_write` edit whose `file_id` is a Google Sheet or Slides file linked in the task's messages or the owner's chat on it, the same places reads take (`doc_texts`). With several Google Docs connections in the area, `doc_writes.context` edits through the first by id that has Allow edits for that kind of file and opens it (at most three tried); with none, the draft is refused as before. Reads of a linked Google Doc try the area's connections in the same order. The draft carries `file_kind`, and everything else is a doc edit's: review in the to-do, Save, one write, a read-back when the outcome is unclear.

- **Sheets:** `{tab, cells: 'B2' | 'B2:C3', values: [[...]]}` sets values (only values; formatting stays), `{tab, append: [[...]]}` adds rows under the tab's last row with anything in it (growing the grid when needed), `{add_tab, values?}` adds a tab. Values go in `RAW`; `formulas: true` on a change enters them `USER_ENTERED`, and is refused on a change without a `=` value, as is a `=` value without it. At most 200 cells and 20 changes; set ranges inside the grid and not overlapping. The review shows each cell before and after.
- **Sheet version:** Google Sheets has no revision to write against, so the draft pins a digest of the tabs, the target cells (as their formulas) and each appended tab's last row. The send reads them again and writes nothing when the digest differs. The write is one `spreadsheets.batchUpdate` (new tabs, more rows) and one `values.batchUpdate` per input option; a refusal after the first went through is an unclear outcome, checked by reading back.
- **Slides:** `{slide, find, replace}` is `replaceAllText` with `pageObjectIds` of that slide only (shapes, tables and groups on it; the find must be on that slide, on one line); `{add_slide, body, at?}` is a `TITLE_AND_BODY` slide with ids from the run's proof token, so a read-back finds it. One `presentations.batchUpdate` with `writeControl.requiredRevisionId`.
- **Scopes:** writes use `spreadsheets` or `presentations`, reads keep the narrowest read scope the sign-in holds (`google_files.scope_for`). `gog` sign-ins never edit them.

**Writing once:** the draft pins the doc's version (Google `revisionId`, Word `cTag`). The send re-reads the doc, refuses when it changed, and writes once. An unclear outcome is checked by reading the doc back, never by writing again.

**Google:**

- Edits use Docs `documents.batchUpdate` with `writeControl.requiredRevisionId`, under the same `drive` opt-in as replies.
- A new doc needs only `drive.file`: a multipart Drive upload of HTML under an id from `files.generateIds`, so an unclear outcome is settled by looking that id up.
- The hosted Google sign-in asks for no Drive scope yet, so Google writes need a self-hosted broker that grants them.

**Microsoft:**

- `Files.ReadWrite.All`, its own incremental consent from Allow edits on the Docs connection (`microsoft_docs_write`; the control plane announces it with `docs_write_consent`), kept on reconnect.
- A Word edit downloads the `.docx`, changes the `w:t` text in place (no new dependency; DTDs refused), and puts it back with `If-Match` on the eTag read just before.
- A new doc is a small `.docx` uploaded with `conflictBehavior=fail` under a free name.

`assistant doc-draft` lets a preparation print a doc's paragraphs and check its draft first (`--event` for a doc event, `--file` for a doc made for the to-do or linked in its messages or chat).

A doc The Machine made for a to-do (its sent `doc_write` create) is one of that to-do's own docs for later edits, through the connection that made it. A gog Google sign-in edits only such a doc, with the Drive access that made it; it edits no other doc. An edit naming a doc that isn't the to-do's own is refused with the ids it may use.

### RSS/Atom

The example plugin; see [Adding a source](adding-a-source.md). One feed per connection (`connectors/rss.py`), on a hosted Machine or your own computer, read every 30 minutes and never more than once every 15 minutes. Each read goes through the watched pages' reader: a plain HTTPS GET of at most 5 MB in 10 seconds, only to public addresses (each redirect too, checked on the connection itself), with `If-None-Match`/`If-Modified-Since` when the feed gives them. Feeds with a DTD or entities are refused.

### Watched pages

One public web page per connection (`connectors/web_page.py`), read every 6 hours and never more than once an hour, as a polite reader: its robots.txt first (kept a day), a plain HTTPS GET of at most 2 MB in 10 seconds, only to public addresses (each redirect too, checked on the connection itself), and `If-None-Match`/`If-Modified-Since` when the site gives them. It keeps the page's main text (its `<main>` when it has one; no scripts, menus, footers, forms, cookie notices or ads) as normalized lines, compared with dates and times masked.

The first read is the baseline: one event per page, kept as reviewed, with the page's text in its sealed metadata. A read with the same text adds nothing, so it costs no model call. A changed page is a new version of that event whose body is only what changed (`−` the lines it had, `+` the lines it has, a line around them); the review decides whether it matters (`source-notes/web_page.md`) and makes a to-do only when it does. The owner adds, lists and removes watched pages under Connections, **Other**, or in their own chat (the bridge's `assistant_page_watch`, `page_watch`).

A to-do's done check uses the same reader without a connection (`machine/store/done_checks.py`): when a waiting to-do's result will show on a public page its messages name, that page is read once right away (a page that already shows the words can't tell the result, so it is never checked) and once when it is time to chase them (at most three reads per wait, one more the morning after a deadline still ahead), and its text is matched against one to three expected words, by plain code. Shown: the page's text (up to 4,000 characters, sealed) is checked against what was agreed in the to-do's thread first (`machine/store/result_checks.py`, one small background model turn), then dropped; only a match closes it, with Undo. Not shown, or not readable: it comes back as before. Nothing else is kept of the page but the result and when.

### Shortcut

Story moves between workflow states (`shortcut.move`), with their owners and deadlines (`connectors/shortcut.py`). Connect it with **Sign in with Shortcut** (Connections, **+ Add**, on a hosted Machine or one paired with your account): the control plane runs Shortcut's OAuth consent with scope `read` only, for The Machine's public client (PKCE, no client secret), and hands the sign-in to the Machine, which keeps it in the account's credential file and refreshes it itself at Shortcut's token endpoint. The fallback is `assistant connect shortcut` with an API token from Shortcut's API Tokens page (https://app.shortcut.com/settings/account/api-tokens). Either way the member check (`GET /api/v3/member`) fills in the workspace, and the account stays with that workspace.

- A sign-in reads only (scope `read`). A pasted token has full account access (there is no read-only token); this connector only reads with it: GET-only story search and story history, and it checks that the token belongs to the chosen workspace.
- It starts with the last seven days, searches with a one-day overlap and commits its paging checkpoints. The story's current context may be newer than a single move.

### Notion

Comments, mentions, assigned database items, new pages and heads-ups from a Notion workspace (`connectors/notion.py`): `notion.comment` and `notion.mention` (a comment on the owner's page, a reply in a discussion they're in, or one that @mentions them), `notion.task` (a database item whose people property names the owner, with its due date and status), `notion.page` (a page someone else added, after the first sync) and `notion.edit` (someone else changed a page the owner left an open comment on: a quiet heads-up, `notion_heads_up.py`, never a buzz). The first sync goes back seven days; later ones search pages by last edit with a two-hour overlap.

Connect it with **Sign in with Notion** (Connections, **+ Add**, on a hosted Machine or one paired with your account): the control plane runs Notion's OAuth consent for The Machine's public integration and hands the sign-in to the Machine sealed for it, keeping nothing. The Machine keeps it in the account's credential file and refreshes it through the control plane (`/api/notion/token` hosted, the Network's `/notion-token` paired), which adds the client secret; only the refresh token goes there. The fallback is `assistant connect notion` with an internal integration token from https://www.notion.so/profile/integrations; its owner is found among the workspace's people by the owner's own addresses.

- The integration asks for read, update and insert content, read and insert comments, and user information with email addresses (to link people to the Graph). Without an address, a person links only by a full name exactly one Graph person has.
- Reads: the API allowlist is search, pages, page blocks, comments, databases (for a task's status options) and users. A to-do or meeting prep reads one page's text only while it runs (`doc_text`, `doc_find`).
- Writes, each only after the owner's OK and through `doc_writes.py`: a reply in a comment's discussion (`doc_reply`), a new private page (`create`, at the workspace level), an edit (`edit`, pinned to a hash of the page's blocks as the owner saw it: a newer page writes nothing) and marking an assigned task done (`done`: its status set to a Done option of the Complete group, else its checkbox ticked, else a Done option of a Status select). An item done in Notion closes its to-do by itself (`Store.close_done_notion`), with Undo.
- Notion has no "shared with me" list: a new page someone else made that the connection can now see stands in for it.
- A 403 or 404 on one page, block, database, comment thread or person (deleted, or no longer shared with the integration) is about that one: it is left out and the rest are read. A page gone, unshared or in the trash when a to-do reads it, edits it, replies on it or marks its task done says so on the to-do (`docs_gone`, like a Google Doc that's gone), nothing is written and it isn't tried again; a block gone between the check and an approved edit asks for a new draft. The connector speaks Notion API version 2026-03-11: a task's status groups come from the data source it sits in, so a database with several data sources reads like any other. A data source Notion won't give leaves out only its status groups: its tasks are still read from their own properties. A search cursor kept from an earlier run that Notion no longer takes (400 or 404) starts the search over from the newest page, once. Only an expired or revoked sign-in asks to connect again.

### Linear

Issues assigned to the owner and their own Linear inbox (`connectors/linear.py`, Linear's GraphQL API): `linear.issue` (an issue assigned to the owner that is new or whose state, due date or title changed; once its state is of type completed or canceled the to-do closes by itself, `Store.close_done_linear`, with Undo), and from the owner's notifications, by Linear's own category: `linear.mention`, `linear.comment` (comments and replies), `linear.review`, `linear.triage` and `linear.due` (due date reminders). Assignment notifications are left to `linear.issue`; the owner's own actions never come in. Whether one needs the owner is the to-do review's call. The first sync goes back seven days; later ones overlap two hours.

Connect it with **Sign in with Linear** (Connections, **+ Add**, on a hosted Machine or one paired with your account): the control plane runs Linear's OAuth 2.0 consent (PKCE, `actor=user`) for The Machine's public app and hands the sign-in to the Machine sealed for it, keeping nothing. Access tokens last a day; the Machine refreshes through the control plane (`/api/linear/token` hosted, the Network's `/linear-token` paired), which adds the client secret; only the refresh token goes there, and Linear's rotated refresh token is kept in the account's credential file. The fallback is `assistant connect linear` with a personal API key from Linear's Settings, Security & access.

- Scopes: `read,write`. `write` is what a status or assignee change needs, and it covers comments and new issues; a sign-in without it only reads.
- Reads: a fixed list of GraphQL operations (viewer, notifications, assigned issues, an issue, a comment, teams, a team's states and members).
- Writes, each only after the owner's OK and through `linear_writes.py`: a comment on an issue the to-do's own events are about (or a reply in its thread), its status (one of its team's states), its assignee (one person on its team) and a new issue in one of the connection's teams. Comments and new issues carry an id made from the approval, so a retry never makes a second one; an unclear outcome is checked by reading Linear back.

### Todoist

The owner's own tasks (`connectors/todoist.py`, Todoist's Sync API v1, `POST /api/v1/sync` with a `sync_token`): each is a `todoist.task` event (source id `task:<id>`), its title the task's content and its body the description, with its due date, project id and whether it is done in the metadata. The first sync is a full one (open tasks only); later ones bring what changed, done and deleted tasks included. A deleted task leaves a tombstone. Every event is reviewed already: no review reads a task by itself.

Left out: tasks in shared projects (other people's text), tasks another person added or assigned to the owner, and the tasks The Machine makes there itself (its own project, its `machine` label). Project names are not kept.

What becomes a to-do (`task_sync.py`, `machine/app/task_sync.py`): an open task that is due today or was due in the last 14 days, or that was added in the last 7, as an owner to-do (`Store.owner_card`) in the area of the Todoist connection, with the task's title, kept as theirs, its due date, and the task as its evidence. The rest is context only. Each task is one to-do, ever: `task_links` ties them, by app, account and task id. From then on `Store.follow_tasks` follows the task: done there closes the to-do (with Undo; not while a send of it is under way), a repeating task done there (its `completed_count` goes up) closes it for that time and a reschedule only moves its due date, reopened there reopens a to-do it closed, and a new title or due date there is the to-do's. A task deleted there ends the tie (a copy's open to-do closes as Not needed, with Undo). A merged to-do hands its tasks to the one that stays.

What goes out (`write`, after each read, through the client that just read, while **Can do things** is on; `task_sync.to_copy` and `to_push`): a copy of each new open to-do whose area is known for sure to be the connection's (pinned, or every account it came in on is in that area, `todo_areas.sources_area`; one the owner added that waits to be placed, `owner_area_open`, waits; and at the first pass with writes on, the last 7 days' open ones), at most 25 a pass, from the area's oldest Todoist connection only, in a project "The Machine" it makes once (`project_add`; the Inbox on a plan with no room for another project, or once that project is shared), labeled `machine`, with its due date and links to `#card=<id>` and `#chat=<id>` as its description, never what its messages say. The outbox is `task_links` itself: a row with `new:<uuid>` first, the uuid sent as the command's `uuid` and `temp_id`, so a lost answer is sent again and made once; the real id replaces it. A to-do closed here, done or Not needed, closes its task (`item_close`), the owner's own too (only on their own decision), and opens it again on Undo (`item_uncomplete`, not a repeating one); a repeating task waits for the Undo. Only decisions made since writes were turned on go out, closes and reopens alike (`writes_since`, kept by `abilities.check` when the owner turns **Can do things** on). Before each close or reopen, a task whose project is shared now (the kept project list) ends its tie instead. The shared layer asks `close` or `reopen`; the connector turns them into commands. Each change has a uuid made from the task and the decision, so it runs once (`task_links.pushed`). A command Todoist refuses (not a rate limit or a server error) is not sent again. Nothing is deleted there. A tied task moved to a shared project or given to someone else ends its tie. Disconnect removes the connection's sign-in or token when no other account uses it; its ties wait, unfollowed. `task_sync.card_for` finds the to-do for a task id.

Connect it with **Sign in with Todoist** (OAuth on the control plane, scope `data:read_write`, never a delete scope) or a pasted API token. Access tokens last an hour; the Machine refreshes through the control plane (`/api/todoist/token` hosted, the Network's `/todoist-token` paired). Todoist rotates refresh tokens and revokes everything on a reused one, so a refresh holds a file lock, keeps the new refresh token only when one comes back, and never sends the used one twice.

## Microsoft To Do

The [Microsoft To Do connection](help/ms_todo.md) reads up to 200 lists through Microsoft Graph and keeps a delta cursor per owned, unshared list (including The Machine's own list, where only tracked copies are followed and never adopted as owner tasks). An expired cursor rereads just that list. The first sync makes all open tasks eligible for import, up to 25 to-dos per worker pass. The next read after every open task has its to-do records the import's count for **Activity**. Completed tasks from the last 30 days come in as context only. Later tasks follow the normal rule for new, due, or recently overdue tasks.

Task evidence is stored as `ms_todo.task`. The first Graph ID is the stable key for owner tasks (and the outbox UUID for Machine copies); the last known Graph ID and list are in the event. A recognized Machine `linkedResource` (`externalId: "tm:<key>"`) lets a task keep its to-do across a list move. A deletion ends the tie (a copy's open to-do closes as Not needed, with Undo). The shared task layer follows completion, reopening, titles and deadlines. A flagged Outlook message can link to an open to-do on the same mailbox thread.

What goes out (`write`, after each finished read round, while **Can do things** is on; `task_sync.to_copy` and `to_push`): a copy of each new open to-do whose area is known for sure to be the connection's (`todo_areas.sources_area`, not `owner_area_open`; last 7 days at first pass), up to 25 a pass, from the area's oldest Microsoft To Do connection, into an owned, unshared "The Machine" list made once (`POST /me/todo/lists`, recreated if deleted; if it becomes shared, no copies go there). Each copy carries only its title, due date and a `linkedResource` (`applicationName: "The Machine"`, `displayName: "Open in The Machine"`, `externalId: "tm:<uuid>"`, and `webUrl` to `#card=<id>` when a dashboard URL is set), never message content. `task_links` is the outbox (`new:<uuid>`); a lost create response settles via `tm:<uuid>` on the next read so it is never created twice. Done or Not needed completes the task (`PATCH status: completed`, owner-made tasks only on the owner's own decision; repeating tasks wait for Undo), Undo reopens it (`notStarted`), nothing is deleted, and only decisions since `writes_since` go out. A list that becomes shared or unowned unlinks its ties (leaving open to-dos open) and blocks writes.

To Do has its own Microsoft consent (`microsoft_todo`), including `Tasks.ReadWrite` for work and personal accounts. Removing it on a paired Machine drops that scope when Outlook, Docs, or Teams still uses the sign-in.

### History

Signals start with the import window above (seven days for most sources). Older WhatsApp messages, Teams chats, email (Gmail and
Outlook) and meetings come in afterwards as history, a year back by default (`history_days`, a number of days or
`"all"`, 0 turns it off), with the sign-ins the connections already have: no new scopes (`machine/app/history.py`).
Each connection's card has its own choice (Details, History: Off, 1 year, 2 years or All; `history_depth`, kept with
when it was made in `history_backfill.depth_choice`), which wins over `history_days`.

- **History is never a signal.** It is stored reviewed (`events.history` = 1) and stays so through later edits, so no
  review, first look, to-do, promise, Graph link or "new" count comes from it. Search, threads, a message and the
  Calendar show it; search results mark it `history`. A model reads it only where a search finds it, for
  booking details (`trip_notes.py`), and in a meeting briefing (`meeting_prep.py`, `earlier_notes.py`): notes of earlier
  meetings and a few messages with the guests, within the briefing's own area, never as the to-do's sources.
- **When it runs:** after the first look ended (or a day after the first read on a Machine from before the first
  look), never while a review or a first import runs, with room on the disk (at least 2 GB free, and 10% of the
  disk up to 5 GB, and twice the size of the database) and 500 MB of memory available, at the lowest CPU and disk priority. A connection's own sync read holds back only that connection,
  so steps slot in between syncs on a Machine with many sources. One small step every 20 seconds: a week of the
  local WhatsApp store, 20 messages of a mailbox, or 100 meetings. The log says `history waits reason=...` once per
  change of reason, and `history goes` when it steps again.
- **How far:** WhatsApp has what `wacli` stored; email and calendars go back `history_days` or the card's choice. A
  deeper setting walks on from where the last walk stopped; a shallower one keeps what came in. "All" walks back to
  1970-01-02 (`history.FLOOR`): mail in one query, calendars two years per read, and past two years an empty WhatsApp
  week doubles the next read (up to a year), so the years before the chats began take a few steps.
- **Fair between connections:** each step goes to the connection whose last step is longest ago, and a walk past two
  years ("All") steps only when no other connection's first two years wait. Live sync keeps every hold above.
- **Cost of "All":** at most 3,600 mails an hour (20 a step, a step every 20 seconds, shared by the connections that
  walk), so 100,000 take about a day and a half. On disk a history mail takes 2 to 12 KB with its search index (800 to 6,000 characters,
  `tests/history_measure.py` on made-up mail), plus its vector. No model call more a day: the Graph counts history of
  the last 400 days only, notes from older email are one pass per mailbox, never again after a deeper choice (at most
  8 turns, `history_notes.py`), and older booking mail waits for at most 12 calls a day (`machine/app/trips.py`).
- **Resumable:** each step saves its cursor in `history_backfill`, and a row already here is never written again, so
  a restart or a replayed step keeps nothing twice. Every Machine starts it by itself after an update.
- **LinkedIn and X:** read through the owner's own signed-in browser with no API, where bulk reads could get the
  account restricted, so they have their own depth (`social_history_days`, 90 by default, 0 to 365, 0 turns it off) and
  pace (`HISTORY_PACE` in `connectors/linkedin.py` and `connectors/x.py`): one small page per step (10 LinkedIn
  conversations or messages, 20 X mentions or DMs), a random 8 to 20 minutes apart, at most 24 steps a day per
  account, only from 9 to 21 local time (inside the account's `active_hours`), and never while that connection's own
  sync is failing. Any failed or odd answer (a 429, a security check, a page it doesn't expect) stops that account's
  history for a day; only a browser busy with another job is just a pause. Same scope as the sync: LinkedIn spam is
  left out, X's encrypted chats aren't read. The readers' `history` commands do the paging.

## The Machine's browser

### Watching it work

While a Do it run is on the browser, its Preparing to-do shows that tab live: a small picture every few seconds, right of its steps (below them on a phone), larger on a click, gone when the run moves on. The larger view has **Stop**, the same stop as the Browser pane's (below). The to-do's chat shows the same picture where its **Open the browser** link was; a click there opens the browser, as that link does.

- It is only ever a tab that task opened itself (by the target ID its own `open` step answered with): that run's, or one an earlier run of the same task left open and this run carries on in (after a sign-in, a retry or a Change). Never another task's tab or yours.
- It comes from the browser `browser_cdp_url` points at (127.0.0.1 only), over DevTools, without bringing anything to the front. When the `open` answer names no DevTools address, the tab is looked for by its ID in that browser; an answer naming an address off this computer names no tab. A tab in the background shows no new picture until the run brings it forward.
- The pictures stay in the service's memory for a few seconds, only for the dashboard, and are never logged or saved.

### Stop from the browser

While a Do it run is using the browser, the Browser pane's header (and the viewer's own tab, `deploy/browser/machine-view.js`, on a phone) shows **Stop** with that to-do's title. `/api/browser-now` lists the running tasks on the browser, the one whose tab is in front (visible over DevTools) first.

Stop posts `chat_stop` with `via: 'browser'`:

1. the chat's own stop (the preparation waits as stopped, and every further tool call is refused);
2. the run's own tab stops loading (`Page.stopLoading`);
3. its Gateway run is aborted at once, instead of on the worker's next round.

The half-done step is not retried, and the chat shows "Stopped from the browser".

### When a task waits on the browser

A to-do whose Do it run has been in the browser for 45 seconds or more, or that stopped right after a browser step to ask for help (a sign-in, a captcha, a code), shows **Open the browser**.

- It brings the tab that task uses to the front on the computer the browser runs on, or opens the task's page again when that tab is gone (never another tab).
- With `browser_url` (or `browser_vnc`) it also opens that viewer, on Telegram too when it is an https page.

### View in browser

A ready to-do whose Do it run worked on a page in the assistant's browser (filled in a form, prepared something to submit, pay or book) gets **View in browser**.

- It shows only while that page is still open there. A run that closed its tab, or a tab closed since, gets none, and the run's own links to that site stay plain links.
- It brings that task's own tab to the front, as the run left it (or opens the page again when it closed after the to-do was drawn), and opens the viewer (`browser_url` or `browser_vnc`). You check and submit with the run's sign-in and entries, not in your own browser.
- A link the run added to the same site works the same way. On Telegram it opens the dashboard, which does the same.
- The to-do never carries the page's address; other links lose token-like query values.

### When a task waits on your sign-in

A Do it run that hands a sign-in to you (a password, a code, a passkey: its blocker says so, and it keeps that tab open) shows **Waiting for you to sign in** with a **Sign in** button on the to-do. On Telegram the to-do gets the same button and a **Needs you to sign in** notification (and phone push). Both open the dashboard's sign-in dialog for that task (`#signin-for=<task id>`, needs `dashboard_host`).

**Carrying on:**

- Signing in through the dialog carries the task on by itself, the same as **Continue**.
- Signing in in the browser itself does too. While a task waits, the service looks every 20 seconds at which sign-in forms the shared browser shows (which fields, never what is in them). Once the form on that task's site was seen and is gone, it carries on, once per blocked run.
- **Continue** stays as a fallback. The service never starts or retries a sign-in on its own.

**Per task:** the site comes from that task's own run steps (the address opened in the tab it last used, also in earlier runs of the same task). The dialog and **Open the browser** only offer that site, and a sign-in on one site never carries on a task waiting on another. When a task's site can't be told, the dialog names none and leaves it to the browser.

**The dialog** opens the task's sign-in page itself in the shared browser, also when its tab was closed (from the address its run left off at; it never types anything there), and waits up to 15 seconds for a form. A sign-in with nothing to type (itsme or eID, a passkey, a captcha, choosing an account) shows the browser's live view right in the dialog (with `browser_vnc`; otherwise **Open the browser**). Once that task's tab is back on its site past the sign-in, the task carries on by itself and the dialog closes.

### Sign in here

A small dialog that signs the assistant's browser in for you. It shows on a signed-out LinkedIn or X source in Connections, and as **Sign in** on a to-do only while its run waits on your sign-in right now (a run that is past that step and still working in the browser offers only **Open the browser**).

**How it works:**

- It asks for the username, password and, when the page wants one, a one-time code. It fills them into the sign-in page in the assistant's browser over DevTools (127.0.0.1 only), then submits.
- For a code it says which one the page wants (a text message, an authenticator app or an email), read from what the page itself says, with its sentence quoted and the number or address masked as the site masks it. It offers the page's own links for another method or a new code as buttons, and shows the site's own error when a code is rejected.
- When the site waits on something with nothing to type after the password (LinkedIn's "approve this sign-in in your app", a two-step or check page: no form left, but the tab is still at a sign-in address), the dialog says to approve it there and keeps checking every few seconds. **Continue** checks at once, and it goes on by itself once the tab is past it.
- For a captcha or anything unusual, use **Open the browser**.

**Who can use it:** only the owner on the dashboard; the agent, the model, the CLI and Telegram cannot. Nothing typed there is logged or quoted in an error. It only fills the site the dialog names, on https, and empties the password field again when the page does not move on.

**Save for next time:**

- Keeps that page's username and password in `browser-logins.v2.sealed` in the data folder (mode 600), encrypted with the message key ([message protection](configuration.md#message-protection); a hosted Machine keeps that key off its disk), on this machine only.
- Without message protection they go in `browser-logins.v2.enc` with a key of their own (`browser-logins.key`, mode 600), and move over to the message key once there is one.
- **Accounts:** a site can keep several, each named: Work, Personal, or a name of the owner's own (**Save as** in the dialog, starting at the to-do's own side; Personal without a to-do). Saving again under the same name replaces that one, never another. Default (not set, shown as "Work or personal?") is only the name of one moved over from one per site. The list keeps every account's side changeable, back to not set too (`browser_login_rename`, which refuses a name the site already has, and drops the to-dos' remembered pick of that sign-in so they pick again by the new name).
- **Two-step pages:** where the username and the password are on separate pages, the username typed at the first step on the same host is saved with the password at the second (`save_username`, never typed into the page).
- **Exact address:** each is bound to the origins it was saved or imported for (scheme, host and port, as the browser says `location.origin`). The fill checks the page's origin before it types anything and again before it submits; a lookalike, another subdomain, `http` or another port gets nothing.
- **Which account:** for a to-do, the dialog offers the one picked for it before, else the only one, else the one named for the to-do's Work or Personal side (or its company). Otherwise it asks once ("Which account for this to-do?") and remembers the choice for that to-do. Using one is still the owner's tap in the dialog; Do it stops at a sign-in as before.
- **The move from one per site:** an older `browser-logins.sealed` (or `.enc`) stays as it is, as the backup; each site in it becomes a Default account for `https://site` and `https://www.site`. The move runs once at start-up and again changes nothing. `LoginStore.revert()` removes the new file to go back. Forget takes a sign-in out of both.
- Connections, Sign-ins lists them: one row per site, its accounts underneath, each with its username (or "No username saved"), a menu with its side, "Password saved" (never the password or its length) and the day it was saved, with **Forget**.
- When a site logs the Machine's browser out, the dialog's **Sign in as** fills them in with one tap.

**Import** (`login_import.py`, Connections, Sign-ins):

- From a CSV export of 1Password (7 and 8), LastPass, Bitwarden or Chrome (and Firefox's or Safari's columns), at most 5 MB and 5,000 rows. Rows without an `https` address (loopback `http` aside) or without a password are left out and counted.
- Or Bitwarden's unencrypted `.json` export (an encrypted one is refused, quoting nothing).
- From the manager's own export page in the Machine's browser: LastPass's vault, Bitwarden's web vault (`/#/tools/export`) or Google Password Manager's settings. The page opens in a new tab with the browser's downloads going into a private folder (mode 0700) next to the database, made for that one export, for at most 20 minutes. The dashboard's call answers at once; the page opens in the background (the browser may start first) and fails with a sentence after 90 seconds. The owner signs in there. Then a fixed script (`login_export_guide.py`, never the model) clicks on to the export step: LastPass's Advanced Options and Export, Bitwarden's Export vault, Google Password Manager's Download file. It finds buttons by fixed selectors and words, never types, never reads a field and takes no screenshot; it focuses the master password field and the dialog says in one line what's left for the owner (sign in, type the master password, confirm an email). The sign-in, 2FA, master password and any confirm step stay the owner's. Nothing from the page leaves it: the script answers with a fixed step name only, and at the sign-in and master password with where the owner types in the window (the field's form or dialog, four numbers, never its text or value). `/browser/focus` (and `/browser/region`) passes that on, on the screen, and a live view narrower than the browser's window (a phone) zooms to it until the step is done or the owner zooms by hand. The dialog shows the page with the Browser pane's own live view (`browser_embed`) as soon as the tab is open, on a computer and a phone alike; Open the browser is only there without one. A sign-in that asks the email first (LastPass's, on the vault's own address) counts as signing in, and so does any email or user name field before the first click; a folded left navigation is opened from its menu button first. A step's words may sit in a plain element with a click handler (no button or role) or be split over pieces of text; the script then clicks the closest button-like or pointer element. A step that starts the export (LastPass's Export, which emails a "Verify export" link on each click) is clicked once per export; nothing up to it is clicked again while the page waits, and after `STARTED` seconds without the master password the dialog says to confirm the email and export again. While that export waits, and only within 10 minutes of that click, `login_export_mail.py` reads the owner's own connected mailboxes (the Gmail, Outlook or IMAP reads they already have, no new scope) for the newest mail since the click from the manager's own domain with its subject, passing the mailbox's DKIM or DMARC check when it records one, and takes its https link on the manager's own hosts (`lastpass.com`, `lastpass.eu`). The export opens that link once in a tab of its own in the same browser, closes it, and the guide may start the export exactly once more. The link and the mail are never logged or kept; an export started anywhere else never gets a link opened, since there is no running export and no click. After a click, the guide waits `SETTLE` seconds for the next step before going back to an earlier one; a second round back stops the clicking and shows the manual steps, the live view staying (log: `login export guide loop`). It looks through the whole page: open shadow roots (web components), frames of the same origin, words given only as `aria-label`, `title` or drawn by the style sheet (`::before`, `::after`), and frames of another origin, which it runs in through DevTools (a world of its own in each, or the frame's own target for another site). It follows the manager's tab used last among its own and those opened since the export started (LastPass may open the vault in a new one), comparing addresses inside the process only; the export's tabs close when it ends, and an earlier export's when the next starts. The log gets fixed words only: the step shown, what the script saw (`at`, the recipe's step number), a tab switch and how the export ended, and on a miss how much of the page it could look into (counts of frames, frames it couldn't read, shadow roots, web components without an open one, visible buttons and frames searched through DevTools), never an address, page text or value. When it finds no next step for 20 seconds while signed in (signing in never counts), or the page stops answering for a minute, the dialog shows the manual steps with a note; a closed tab says so instead of waiting. Once the download is whole it is read into memory and deleted from disk at once, the tab is closed, the browser's downloads are put back to its default and the folder is removed (also on Back, a timeout or a file that isn't an export). 1Password has no web export: its option says to export a CSV from the 1Password app and pick that file.
- From 1Password's `op` or LastPass's `lpass` when it is installed and the owner signed in to it on this computer. The Machine only asks whether it is signed in (`op whoami`, `lpass status`), never signs in, never asks for or keeps a master password, and runs it without a terminal or pinentry. The list holds titles, addresses and usernames; a password is read only for the rows the owner keeps.
- Then a review: tick which to keep and the account they go under. The review lives in the service's memory for 10 minutes and is dropped on close. The export's passwords never reach the page, the model, the logs, an event or an error.
- A move to another computer takes them along only with a passphrase. One-time codes are never saved.
- Anything running as the service's own user, the agent's shell included, can in principle read the key. So this keeps passwords out of the model's context, logs, support bundles and disk backups, not away from a compromised machine.

**From hosted setup:** a hosted setup page opens the dialog for one site (`#signin-site=linkedin` or `x`), titled "Sign in to LinkedIn on your Machine". Once in, it says so and setup connects by itself (a LinkedIn or X connect started there waits up to 10 minutes for the sign-in). Setup says a signed-out LinkedIn or X in plain words, never the raw error code.

### A browser on a server you can see

`./install.sh --browser-viewer` gives the assistant a Chrome of its own on a virtual display (Xtigervnc), shown in noVNC through websockify at `http://127.0.0.1:6080/`. The short address sets the viewer's settings itself; the long `vnc.html?...` keeps working.

- Ctrl+C / Ctrl+V (Cmd on a Mac) work between your computer and that browser, also in the dashboard's Browser pane and the installed app. Pasting takes the text from the paste itself (a phone's long-press Paste too), so it needs no clipboard permission; it is never logged.
- Everything listens on 127.0.0.1 only. Reach it through an SSH tunnel (`ssh -L 6080:127.0.0.1:6080 server`) or your own private proxy.
- It starts on first use and stops after 15 idle minutes.
- OpenClaw gets it as its `machine` browser profile (DevTools on 127.0.0.1:9222), and the dashboard links stuck to-dos to it.
- Needs `tigervnc-standalone-server websockify novnc matchbox-window-manager` and Chrome or Chromium.

### Your desktop's browser from anywhere

When the assistant's browser runs on a desktop you are not sitting at, the dashboard can show that screen live in noVNC and let you use it, from your phone too.

**Setup:**

1. Run a VNC server for the screen that only this computer can reach, ideally on a private unix socket, and set `browser_vnc` to it.
   - Wayland: `wayvnc --config=<file with enable_auth=false> --unix-socket <runtime dir>/vnc.sock` (a wayvnc with `--unix-socket`), with the socket in a 0700 directory, as a user service.
   - X11: for example `x11vnc -localhost -rfbport 5905 -forever -shared` and `browser_vnc` `127.0.0.1:5905`. A 127.0.0.1 port is open to every program on this computer, a unix socket only to you.
2. Get noVNC (your distribution's `novnc` package, or a release from its GitHub project) and build the viewer files with `python3 browser_viewer.py web ~/.local/share/machine-browser/web /path/to/novnc`.

**Using it:** **Open the browser** then opens `https://<dashboard_host>/browser` and brings the task's tab to the front. That short address takes its viewer settings from the dashboard's own noVNC `defaults.json` and `mandatory.json` (noVNC 1.5 or later; with an older one the link is the longer `/browser/vnc.html?...`, which keeps working).

- On Hyprland the view opens on the browser's own window (and focuses it there), fitted to a phone's width. Pinch to zoom, drag with one or two fingers to move around, tap to click, with buttons for the whole screen, zoom and the on-screen keyboard (for a password or a code).
- Elsewhere it opens on the whole screen.

**Security:** only the dashboard's owner gets that page, and the dashboard only connects its websocket for a page on the dashboard's own address, so another site can't use your tailnet identity to reach the screen. The VNC server needs no password of its own as long as only you can open its socket; never put it on a public or tailnet address without one.

### Your own Chrome, one Allow prompt

When agents or scripts on your desktop work in your own Chrome (your sign-ins, through its DevTools), Chrome asks "Allow remote debugging?" for every new connection. `deploy/cdp-relay.mjs` keeps one approved connection open and shares it at `ws://127.0.0.1:9333`, so the prompt comes once per Chrome start.

- **Setup:** turn on remote debugging in Chrome (`chrome://inspect/#remote-debugging`), then run the relay as a user service: `deploy/cdp-relay.service`. It reads Chrome's `DevToolsActivePort` (`CHROME_DEVTOOLS_FILE` for another profile folder) and reconnects by itself after Chrome restarts. `CDP_RELAY_PORT` changes 9333.
- **Clients** connect to `ws://127.0.0.1:9333` with Node's `WebSocket`, Playwright's `connectOverCDP` or the like. Once the last one leaves, the relay switches auto-attach off and detaches what is left, so no new tab stays paused.
- **Security:** anything you run on this computer can drive your Chrome through it, with your sign-ins, as with Chrome's own DevTools port. Web pages can't: a handshake with an `Origin` header (every browser page sends one) or for another host name is refused. It listens on 127.0.0.1 only; never forward it.

### Signing in from a server

X and LinkedIn often refuse sign-ins, or keep asking for checks, from data-center addresses. If The Machine runs on a cloud server, let only its browser go out through a connection at your home or office: start Chrome with `--proxy-server=socks5://127.0.0.1:1055` and point that at Tailscale's userspace SOCKS5 proxy (`tailscaled --tun=userspace-networking --socks5-server=127.0.0.1:1055`, then `tailscale up --exit-node=<your home computer>`), or at a residential proxy of your own. The rest of the server keeps its own route. Sign in once through `x.com/login`; the session stays in the browser profile.

## Reliability and recovery

### Outlook

- Microsoft access tokens and folder lookups are cached per account, connection and credential file version. Reconnecting, or a rotated credential file, makes old cache entries unused.
- Attachment lists follow every Graph page. A response over 40 MB fails clearly rather than leaving a partial file.
- Graph throttling keeps the wait Microsoft asks for (`Retry-After`).
- Graph can fail a share of one mailbox's requests for hours (a 5xx or no answer) and serve each on another try. In a mail round each read is tried up to three times with a short wait (a short `Retry-After` when Graph gives one), within four minutes per round. A message that still fails waits in the checkpoint and is read in the next round; what the round did read is kept and the cursor moves on. A waiting message is never dropped: the log shows how many wait and since when. A round that got anything from Graph counts as a success; one that got nothing is a passing failure, reported only when it keeps happening. A healthy mailbox costs no extra requests, and a message is not read again unless it changed. Calendar rounds, Teams, Outlook contacts and photos, and the Outlook Birthdays calendar retry their reads the same way, so one failed read never fails their round.
- Removing a tag a signature may not have, when it is a void tag such as `<meta>` or `<input>`, keeps the ordinary HTML after it.

### Google sign-in recovery

- After an expired Google sign-in, use the exact reconnect command shown on Connections, on the computer that runs this collector. It pins the account and client, and the same gog file keyring the service uses.
- While the source waits after a sign-in failure, the collector checks for a renewed sign-in every 15 seconds. It doesn't sleep through the retry hour first. Ordinary throttling and network backoff stay as they are.
- A successful committed sync clears the current warning; the failure stays in Recent syncs and Details. There a failure a later sync made up for reads calm, without its Retry time; times read like the rest of the dashboard (Today 08:18, the year only when it isn't this one). Coming back to the dashboard or getting a connection again refreshes it at once.

### Browser recovery

- An unresponsive managed browser (LinkedIn, X) is restarted only while The Machine holds the exclusive browser lease, and at most once every 15 minutes per browser profile.
- If another job is using the browser, recovery waits for the next sync without using up that 15-minute cooldown.
- It uses the configured lease helper (`browser_lease_script`), and leaves the Gateway, browsers read through their own DevTools address (`browser_cdp`) and real-Chrome extension profiles alone.
