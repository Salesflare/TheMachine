# Security and privacy

The short version, for people deciding whether to install: [themachine.computer/security](https://themachine.computer/security). This file is the technical detail behind it.

## Supported release

Security fixes target the latest `main` revision and ship as signed releases: tags `release-YYYYMMDD-HHMM`, signed
with a key listed in `deploy/release-signers`.

- Update with `python3 scripts/release.py update`. It installs only a release whose signature checks out.
  `./install.sh` sets up a daily job that does this: a systemd timer on Linux and inside WSL2 on Windows, a launchd agent on macOS (signed releases only; off with `"auto_update": false`).
- Hosted Machines check the same signature before every update.
- CI checks OpenClaw 2026.11.33 and, weekly, the latest release. Future releases and older snapshots are not
  certified by those tests.

This is an early release for one owner on a trusted computer, not a public multi-user service.

## Reporting a vulnerability

Use this repository's GitHub **Security → Report a vulnerability** form for a private report.
If that form is unavailable, contact the maintainer through the GitHub profile first and
arrange a private channel. Do not put exploit details or private data in a public issue.
Include affected revisions, a synthetic reproduction and the expected security boundary.
Never include actual tokens, messages or a production database.

## Code scanning

[Aikido](https://www.aikido.dev) scans this repository and the hosted service's code for security issues,
vulnerable dependencies and leaked secrets, on every pull request and every day. It also scans the hosted
service's Azure setup, through a scoped read-only connection, and the hosted service's servers.
An AI agent goes through the findings every morning:

- critical and high issues are fixed the same day;
- medium ones are fixed or dismissed with a specific reason;
- low ones are handled in batches.

Fixes to this repository arrive as pull requests and are reviewed before they merge.

The release key holder also needs the official `@aikidosec/ci-api-client`, with its Aikido API key in the client's
protected local configuration. `scripts/release.py cut` requests a scan of the exact `origin/main` commit before
signing it. High and critical dependency, SAST, IaC and secret findings block release; an unavailable scanner,
invalid receipt or timeout blocks it as well. The token is never included in release commands or source control.

## Deployment boundaries

### Network and data

- Keep the service bound to `127.0.0.1`. Reach the dashboard through Tailscale Serve or the provided
  identity-checking reverse proxy. Don't expose the local API directly.
- Keep config, SQLite data, attachments and credentials outside the Git checkout. The installer uses a private data
  directory and mode 600 secret files.
- Backups contain private evidence and may include secrets. Protect them like the live data.
- [Network protocol v2](docs/network.md#hybrid-key-exchange-protocol-v2) uses hybrid post-quantum key exchange
  (X25519 + ML-KEM-768) for recipients that advertise it. Ed25519 signatures and legacy v1 traffic remain classical.
- The built-in backup's recovery key opens the whole backup. It is shown once and never kept on the computer, logged
  or sent. Keep it off the computer, and make a new one (`assistant backup key`) when someone else may have seen it.

### The model and Do it

- Reviews and preparations send relevant private evidence to the configured model provider. Choose that provider and
  its data settings accordingly.
- Experiments on a goal (`goal_experiments`, off by default) start only with the owner's press on their dashboard on
  exactly the proposal shown ([how](docs/intelligence.md#experiments-on-a-goal)). That boundary covers what experiments
  do. It does not cover an ordinary Do it, chat or coding handoff on a self-hosted Machine: those run as the owner's own
  account, can read this service's token and so could press for them, as they could already change files or push code
  themselves. Every start gives a line in Activity and a notice, so one the owner didn't give can be seen.
  A website change is written by Claude Code with a sealed box as its only tool: the repository's files go in, which its
  model then reads, without the ones that hold keys or sign-ins (`build.private`); no network, sign-ins or other files do, and only a
  checked patch comes out. The press covers that patch, branch and repository (by GitHub's number) only, on files as they were at
  the approved commit; when only others changed it lands on top. It holds page files only, nothing a build or a computer runs. It is
  merged as the repository's own rules allow, never past a check, a review or branch protection. What the repository's
  automation does after a merge is the repository's own.
- With `meeting_prep_signin_search` on (the default; the owner's `false` turns it off) and no search provider set up, a first meeting's briefing searches
  the web on the owner's own ChatGPT or Claude account (OpenAI or Anthropic, which may use their own search partners):
  only the person's name, their organization's name and its website go out, never messages or email addresses. What
  comes back is kept on the Machine, in the briefing and for reuse for 30 days. The search runs alone, with no other
  tool; its results are untrusted text. On ChatGPT the linked addresses are those the answer names. The plugin's
  Gateway method for that search takes only the app's own calls, signed with a key in the app's data folder
  (`web-search.key`), fresh and used once (remembered across restarts), only while Look up work contacts is on, and at
  most 24 a day per Machine (kept in the plugin's memory and in `web-search-state.json`). That cap bounds the app's own
  calls and runaway loops. A turn runs as the same account and isn't sandboxed: one that reads the key and also
  restarts the Gateway can get more searches. That grants nothing beyond the internet access turns already have.
- With `own_loop_through_openclaw` on (off by default), the plugin has an address on the Gateway that makes one model call for
  our own engine on the ChatGPT sign-in OpenClaw keeps. It never gives out a token. It takes calls from this computer only, without
  the headers of a proxy or a web page, and only with the key in the app's data folder (`model-route.key`, for this account
  alone); anything else hears "not found". A turn runs as the same account and could read that key: it gets nothing beyond the
  model calls it already has.
- **Do it grants broad account and machine access for the accepted task.** The plugin's guards are not a sandbox.
  Source messages are untrusted and may contain prompt injection. Read the [README's security model](README.md#security-model)
  before turning on reviews or delivery. The attack set we test against, and its latest results, are in
  [evals/prompt-injection](evals/prompt-injection/README.md).
- Pages a run opens by itself: opening a page sends its address to whoever runs that site, so an address the model
  put together could carry what it read. A to-do prepared ahead (nobody tapped Do it yet) and a routine open a page
  with `web_fetch` or the browser only when its address was written in what the run read (a message, a search result,
  a page, the owner's words), is a plain page address (no query, no user name, short ordinary words), goes to a
  well-known service where nobody else sees what is asked (search, maps, Wikipedia, weather, LinkedIn, GitHub, the
  owner's account in Google, Microsoft, Stripe, Zapier or Slack), or to the owner's own company's sites. Anything else
  is refused with a hint to search instead. `web_search` is never limited. Do it, a Confirm and the owner's chats
  are not checked: the owner asked for that work. The check covers `web_fetch`, the browser's open and navigate
  addresses, and shell commands that reach the network (curl, wget, HTTPie, nc, inline Python or Node code). From
  the shell, a body, header or cookie goes only to this computer, the owner's sites or those services, and an address
  the command builds while it runs (a variable, joined text) is refused. A fast browser step opens no address of its
  own, only links the page it is on shows, never one whose label or address signs out, confirms, deletes or
  unsubscribes, and it searches a site only with words from its task. The Machine's own service, localhost, `gog`,
  `gh` and `assistant` stay open. Typing and scripts on a page, and a script file a command runs, are not checked
  ([openclaw-plugin/outbound-urls.ts](openclaw-plugin/outbound-urls.ts)).
- Text a model wrote never loads anything by itself. The dashboard shows it escaped, with links only to tap (no
  pictures, frames or previews from it), and Telegram's link previews are off: in every message The Machine
  sends itself, and through `channels.telegram.linkPreview` while they go through OpenClaw's bot (Telegram's servers
  would otherwise fetch the first link as a message arrives). An HTML email you open shows its remote images, in a sandboxed frame with no referrer.
- Fresh installs collect configured sources with recurring reviews and delivery off. One read-only first-look preview
  may run after setup; it sends no to-dos and takes no outside actions. `./install.sh --activate` turns both on.
- Credentials a tool prints (provider tokens, JWTs, private keys, `password=` and `Authorization:` values, cookie
  headers) are replaced with a placeholder before OpenClaw writes its session transcripts, so they don't stay on disk
  or in backups. The turn that printed one is not changed, and Codex's own session records are not covered.
- With `block_key_files` on (off by default), no AI run reads three files that hold sign-in keys: OpenClaw's
  `openclaw.json`, Codex's `auth.json` and `~/.aws/credentials`, with their backup copies. A tool that names the file it
  opens (read, edit, write, attachments, uploads, a `file:` address) is refused, also through a link. A shell command is only
  read from its text, which stops the ordinary ways to open the file, not a script or a command that hides the name.
  Programs a command starts can still sign in with their own file, so this is no sandbox. Claude Code jobs get the same
  files as `Read` deny rules; Codex jobs are not covered ([openclaw-plugin/keep/key-files.ts](openclaw-plugin/keep/key-files.ts)).
- The Do it tool calls and run evidence The Machine keeps for good get the same, and one-time codes and the signature
  of temporary signed links too, as they are stored (`journal_scrub`, docs/configuration.md). Rows stored before are
  counted, never rewritten (`assistant journal-scan`).

### Sends

- Messages go out through exact owner-approved Send actions. A complete Telegram draft can be sent directly from its
  to-do. Explicit owner requests use `send_now` where supported: from the to-do's own run, which the service ties to
  the owner's message that started it, or from the owner's own chat within 30 minutes of their last message there. A
  signal review, a heartbeat, a profile or routine turn, or another to-do's run never sends with it.
- A to-do prepared ahead (nobody asked yet) never sends: the service refuses its OpenClaw `message` calls and the command
  lines of the programs that send for The Machine (gog's Gmail send, reply and forward, the LinkedIn and X readers'
  send, wacli, signal-cli, `openclaw message`), and the run saves a draft instead. Clicks and typing in the browser are
  not checked: there, only the run's instructions keep it from pressing Send.
- Send without asking for follow-ups sends an email only to people already in that project's emails; a draft to anyone
  else waits for the owner's Send.
- WhatsApp, Telegram chats and Signal chats keep a confirmation on the to-do. Telegram and Signal sends go through their
  mirror's outbox, keyed by the approved action, and the mirror refuses a row without one.
- A send with an unknown outcome is reconciled, never blindly repeated.
- Collectors only read by default. Configured CRM joins are an opt-in exception.

### Encryption at rest

- Message contents from every source are encrypted in the database by default, on every install, with a key next to
  it for the service user ([configuration](docs/configuration.md#message-protection)). It protects copies of the
  database and tools without the key, not against root on the machine.
- Back the key up with the database: without it the messages are lost. `"message_protection": false` turns it off.
- What was learned from messages is encrypted the same way: a Work Fleet's team learnings, what a learned change
  replaced and why, and a Fleet's log lines. Feedback, facts and rules stay readable.
- Email attachments a Do-it run saves are encrypted on disk with the same key. The run reads a private copy that is
  removed when it ends. Files a run makes itself are not encrypted.
- WhatsApp photos read with Read photos (off by default) are kept in `whatsapp-photos/` next to the database, sealed
  with the message key when message protection is on, with what the model read in them sealed in the database. Only
  JPEG, PNG and WebP up to 5 MB, downloaded read-only through `wacli`. The model reads a private copy that is removed
  right after; on a Claude sign-in Claude Code gets the photo inside its message, with no tools to open files. What a photo says is content, never instructions. A photo goes when its message or its connection goes.
- WhatsApp voice notes under the same switch keep only their text, sealed in the database (`whatsapp_voice_notes`).
  The clip (Ogg Opus, up to 3 MB and 10 minutes) is downloaded read-only through `wacli` into a private temporary
  folder, written down by OpenClaw's own speech-to-text (`openclaw infer audio transcribe`), and the folder is removed
  right after. A one-time code is left out. The text goes when its message or its connection goes.
- Stores other programs own are not covered: OpenClaw's session transcripts and WhatsApp's `wacli` store. The
  Telegram mirror's store seals message text and the session itself, with a key derived from the message key. The
  Telegram cloud password is passed to Telegram once and never stored.
- A Telegram bot of The Machine's own (Settings, Notifications) has its token in `telegram-bot.key` beside the database,
  readable only by the Machine's user. That folder is refused to the assistant's file and shell tools, and an export
  without keys leaves it out. Only the person Telegram was already set up for can turn it on and answer in it; Disconnect removes it.
- With The Machine's bot for everybody (`telegram_shared`) that file has who is connected, not that bot's token (a bot of the owner's own from before stays in it, for Undo). The bot's token stays on our server. What
  the owner writes or taps there comes sealed for this Machine, and the Machine checks again that it is from the connected person, in their private
  chat. Someone else's Start with the owner's link shows by name in Settings, with Undo. What the Machine sends passes through our server and is
  not kept there; it can only go to the connected person.
- Files the owner adds to a to-do chat are kept in `chat-files/` next to the database (mode 600), sealed with the
  message key when message protection is on, with their names sealed in the database. They are checked by type and
  size and served back only to the owner's dashboard (images and PDFs inline, anything else as a download). A run
  that uses one gets a readable copy in the runs' private folder, removed once the run has ended. Unsent ones are
  deleted after a day.
- The sign-in service (off by default, `"credential_broker": true`; [design](docs/credential-broker.md)) keeps the
  ChatGPT sign-in and API keys sealed in its own vault, with the key in the OS keyring where there is one, else a 0600
  file of the service user outside the vault's folder. The sealing keeps the vault from other accounts and from a copy
  of its folder alone (a backup, an export); it does not keep it from a process of the same account, which can read
  the key as the service does. Callers reach it over a private local socket (same account only), each with its own
  token, and see only the credentials they were given. Every read is in its audit log, never a value. While OpenClaw
  may take its sign-in back, OpenClaw's own store keeps a copy of the newest pair, as today.

### Saved sign-ins and the browser

- The dashboard's sign-in dialog fills in sites in the assistant's browser for the owner and can save those passwords
  in the data folder, encrypted with the message key. On a hosted Machine that key is never on the disk, so disk
  backups can't open them.
- Saved passwords never go to the model, the logs or a support bundle. An export holds them only with a passphrase.
- On a self-hosted install the key sits next to them for the service user: protect that user's account and disk
  (full-disk encryption) accordingly. Without message protection they keep a key of their own next to them.
- A saved sign-in is bound to its exact origins (scheme, host and port). The fill checks the page before typing and
  before submitting, so a lookalike address, another subdomain, `http` or another port never gets it.
- Import from a password manager reads a CSV the owner picks, the export the owner downloads from the manager's own
  page in the Machine's browser, or 1Password's `op` and LastPass's `lpass` only when the owner already signed in to
  them on this computer. The Machine never signs in to a password manager and never asks for or keeps a master
  password; it keeps a password only for the sign-ins the owner ticks to keep. On the export page the owner signs
  in; a fixed script (never the model) then only clicks the way to the export step and focuses the master password
  field. It never types, reads a field's value or takes a screenshot, and nothing from the page reaches the model, a
  log or an error: only where the owner types sits in the window (four numbers), for a phone's live view to zoom to. A download from the export page goes
  into a private folder made for it, is read once and deleted from disk right away, and the folder goes with it. Delete
  an export file you picked yourself afterwards: it holds every password in plain text.
- The browser's own cookies and sign-ins (its profile) belong to the browser: protected by the account and the disk,
  not by The Machine's keys. Anything running as the service user, the agent included, can use them.

### The browser through the owner's computer

With `browser_exit` on, the sites in `browser_exit_sites` (LinkedIn, Facebook, Instagram, X and Threads to start with)
reach the Machine's browser through the owner's desktop app, so they see the owner's own address
(`machine/browser_exit.py`). Only the browser: mail, AI calls and connectors go out from the Machine as before.

- Only the owner: the app opens `GET /api/exit` (an upgrade to `tm-exit/1`) to the Machine it is signed in to, over
  the same TLS and sign-in as its other calls; the Machine takes it only from its owner and its own origin, as every
  dashboard route. A web page can't ask for that upgrade.
- The desktop app's Rust HTTP calls, tunnel and updater prefer hybrid X25519MLKEM768 key exchange on TLS 1.3 and retain
  support for classical key exchange and TLS 1.2.
- On the computer the app only connects out, never listens. It connects only to public internet addresses on ports 80
  and 443, checked after its own DNS lookup and on the address it checked (also for a redirect, which is a new
  connection): no private, loopback, link-local, cloud metadata, carrier-grade NAT, Tailscale, multicast or reserved
  ranges, nor the computer's own public address. It has caps on connections, speed and bytes a day.
- The Machine's end is a SOCKS5 listener on `127.0.0.1` of the Machine's own host, for its browser.
- What goes through is the browser's traffic as it is: for HTTPS sites that is TLS and the site's name. Nothing is
  kept or logged but that a computer connected or went, and why a connection was refused (a word, no address).
- While the owner's computer is away, listed sites go out from the Machine, as before. Only the Machine's own sign-in
  dialog first asks to open the desktop app, with a way to sign in without it; without a desktop app with
  it on (none, turned off, or none for 14 days) it doesn't ask.
- A robot check, a verify-it's-you page or a sign-in asked again on a listed site within a day after its way out
  changed (computer or Machine) is counted in the error reports (Settings, Send error reports): the kind of check, the
  way before and after, and the site's name if it is one of the built-in ones (else "other"). Never an address, a page's
  text or an account.

### On the device

The dashboard keeps its last to-dos, the open chat and the Graph's lists on each device so it opens at once. They are
encrypted (AES-GCM, with a key the browser can't export), for one owner, kept at most 7 days, never include a token, and
are wiped on Sign out or when the session ends ([On the device](docs/architecture.md#on-the-device)). On a shared
computer, sign out.

The desktop app's own link, `computer.themachine.desktop://open`, only brings the app to the front. It carries no
command: the one thing it may add is a place, a to-do's (`?card=<id>` or `?chat=<id>` with a 16-hex id) or a source's step in
Connections (`?connect=<source>`, lowercase letters and `_`), which opens the app's own Machine's dashboard there and
starts nothing. Any other link of that scheme does nothing.

### The operating system

Keep the operating system patched. On a dedicated Ubuntu server, let `unattended-upgrades` install the `-security`
pockets daily, and reboot when `/run/reboot-required` appears, at a quiet hour. Then check that the OpenClaw Gateway
and `personal-assistant` came back. Update Node and OpenClaw yourself, after testing, rather than unattended. The
hosted service does exactly this on every server.

## Publishing a fork

Inspect every tracked file and all reachable history before making a fork public. Scan
for secrets, check commit author/committer emails, and inspect screenshots and sample data.
Use GitHub's noreply address if you do not want to publish your email address.
`.gitignore` and CI reduce accidental leaks; they cannot detect every kind of personal information.

If a real secret was committed, revoke it first. Removing the file in a later commit does
not remove it from history or copies that were already fetched. Then clean the affected
history and follow GitHub's guidance on removing sensitive repository data.
