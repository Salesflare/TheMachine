# Getting started

From installation to your first to-dos. Setup time depends on account sign-in, source catch-up and the model; each step says how to check it worked.

The short way: install it (step 1), open the dashboard, pair the Machine with your account and press **Sign in with Google** (or Microsoft). No OAuth client, keyring or app registration of your own. The terminal way for each source stays, second, in step 2.

## Before you start

- [ ] **Node.js** 24.16+ (24.x) or 26.1+, and **Python 3.12+**.
- [ ] **Tailscale** on this machine and your phone, logged in (`sudo tailscale up`), for the dashboard.
- [ ] Your own user account, not root. Linux: a systemd user session (a normal login; over SSH that works too). macOS: you are signed in to the desktop. Windows: see [Windows](#windows-beta).
- [ ] Gmail, Google Calendar and Outlook need nothing extra: once the Machine is paired with your account, **Sign in with Google** or **Sign in with Microsoft** in the dashboard connects them ([step 2](#2-connect-your-sources)). Other sources, any time later: `wacli` for WhatsApp, the OpenClaw Android app paired as a node for phone notifications ([how](#pairing-your-android-phone)), [Sign in with Slack](help/slack.md) and [Sign in with Zoom](help/zoom.md), a Salesflare API key, `gh` for GitHub. Only the terminal way for Gmail needs `gog` with your own OAuth client.

## 1. Install

```bash
git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app
cd ~/.the-machine/app
./install.sh
```

The installer first moves the checkout to the newest signed release and checks its signature, so you never run unreleased code from main. The Machine's own engine, the part that runs your AI, is fetched and checked against the checksums in that release.

Signed in to Claude Code on this computer? Then it asks whether your Machine may use it. Signed out, it offers to start `claude auth login` first. This needs a paid Claude plan or an API key in Claude Code. See [Your Claude plan](models.md#your-claude-plan).

Otherwise paste an Anthropic API key, or press Enter and choose your AI in the dashboard, under **Settings**, **Model**: your ChatGPT plan, your Claude plan, or a key from Anthropic, OpenAI, Google, Mistral or OpenRouter. `assistant ai` does the same in a terminal. A new choice is tried with one short question and kept only when that is answered. Keys go into a folder only you can read (`~/.local/share/personal-assistant/ai`).

**OpenClaw already on this computer?** The Machine works with it as before: it takes its model and sign-in, and adds a bridge to its Gateway. Or say yes when the installer asks whether it should work without it: it then copies the model and API keys you set up there, tries each once, and leaves your OpenClaw as it is. A ChatGPT plan needs its own sign-in in the dashboard.

For Telegram, nothing to do now: once your Machine is [paired with an account](help/friends.md#a-machine-on-your-own-computer), press **Connect** next to Telegram in **Settings**, **Notifications** ([how](help/telegram.md#connect-it)). Rather have a bot of your own, with OpenClaw? Message @BotFather, send /newbot, choose a name, find a free username ending in "bot", and paste the token it gives you. Check: your bot answers you in Telegram.

The wizard fills in what it can find, so most questions only need Enter:

- **Telegram ID (optional, only with OpenClaw):** press Enter to skip Telegram. Otherwise taken from OpenClaw (your owner entry or approved senders). If OpenClaw doesn't know you yet, the installer asks you to message your bot, reads your ID from the pairing request and offers to approve it.
- **Tailscale login and dashboard host:** from `tailscale status` (on a tagged machine, type the login you use on your phone).
- **Company:** from your email address; answer "personal" if these are private accounts.
- **Sources:** suggested from what is installed and linked here (gog, a linked WhatsApp, a paired Android phone).
- **Email:** from the Google accounts gog already knows, if you use it. Otherwise skip it and use **Sign in with Google** in the dashboard ([step 2](#2-connect-your-sources)). Outlook: **Sign in with Microsoft** there too, or `assistant connect outlook`.

### macOS (beta)

The same three commands. Get the prerequisites with [Homebrew](https://brew.sh): `brew install python@3.12 node@24 git`, plus `brew install gogcli` only for the terminal way to Gmail and Calendar, and the [Tailscale app](https://tailscale.com/download/mac). The service runs as a launchd agent (`~/Library/LaunchAgents/computer.themachine.assistant.plist`) that starts at login; its log is in `~/Library/Logs/TheMachine/assistant.log`. An OpenClaw you have keeps its Gateway in a launchd agent of its own. Not on macOS yet: the browser viewer (`--browser-viewer`) and the Gateway log source.

### Windows (beta)

The Machine runs inside WSL2 (Linux). In PowerShell:

```powershell
irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex
```

What it does:

1. Installs WSL2 if needed (once as Administrator, then a restart) and Ubuntu 24.04 (it asks for a new Linux user name and password), and turns on systemd.
2. Installs Git, Python, Node.js 24 and Tailscale inside it. Sign Tailscale in to your tailnet when it shows a link.
3. Gets The Machine's newest signed release and runs `./install.sh`, which continues as below. Nothing of The Machine runs before the release's signature checks out, against the key inside `install.ps1`.
4. Starts WSL when you sign in to Windows, so the service keeps running.

Already use OpenClaw's Windows Hub with its own `OpenClawGateway` distro? It installs into that one. Run commands through WSL: `wsl -- bash -lc 'assistant doctor'`. Set `THE_MACHINE_DRY_RUN=1` first to only see what it would do. Running the same command again later updates The Machine to the newest signed release; when no release verifies, it stops and changes nothing. An install that ran unreleased code from main goes to the release too, unless you changed something in it.

## 2. Connect your sources

### Sign in with Google (the short way)

1. Open the dashboard at the address the installer prints ([step 3](#3-open-the-dashboard)).
2. **Connections**, **Email**, pick Gmail and press **Pair this Machine**. Your account page opens; sign in there (or make an account) and confirm the code it shows. Nothing to copy, no restart. Said yes to pairing in the installer, or ran `assistant pair`? Then this is done already.
3. Back in the dashboard, press **Sign in with Google** and sign in in the tab that opens. Gmail and Google Calendar connect together. It asks Google for sending too, and sends an email only after you approve it. Outlook works the same with **Sign in with Microsoft**.

Pairing also gives the Machine its address for the phone app and the Network ([Pairing](ai-connections.md#pairing)). Check: Connections shows Gmail with its first sync.

### In the terminal (your own app or client)

For your own Google OAuth client or Entra app, or a Machine you'd rather not pair. Right after the service starts, the installer walks through each source (skip Gmail, Calendar and Outlook there to use the short way instead):

| Source | What happens |
|---|---|
| Outlook, Outlook Calendar | Asks the client ID of your own Entra app registration (Microsoft Entra admin center, App registrations, New registration; allow public client flows), then signs you in with a device code: **read-only** mail and calendar, plus sending if you say yes. Calendar reuses the same sign-in. |
| Gmail, Calendar | Picks your gog OAuth client (or helps you add one), stores a keyring password (typed or generated, mode 600) and signs you in with **read-only** Gmail and Calendar access. Calendar reuses the same sign-in. |
| Slack and Zoom | In **Connections**, pick the source and sign in with Slack or Zoom. |
| Salesflare | Asks for an API key (hidden), then finds your user and team. |
| WhatsApp | Finds the wacli store, offers to link it (QR code), records which account it is and keeps it synced with a user service. |
| Telegram chats | Unpacks the pinned Telethon, asks for your Telegram app ID when the Machine has none, logs in with a QR code and keeps your chats read with a user service. |
| iMessage (Mac) | On a Mac: checks that your Machine can read Messages (Full Disk Access) and reads from the newest message on if it takes over from your own iMessage connector. Anywhere else: points you to The Machine desktop app on your Mac. |
| Signal chats | Unpacks the pinned signal-cli, links it as a device of your phone with a QR code and keeps your chats read with a user service. |
| Android | Picks your paired Android phone from OpenClaw. For each source you connect that also has a phone app (Gmail, Slack, WhatsApp, …) it asks whether to skip that app's notifications; the default keeps them, since the phone may show other inboxes too. |
| Gateway log | Finds the Gateway's systemd unit. |
| Plugins | `github`, `stripe`, `intercom`, `x`, `linkedin`, `trello`, `rss`, `shortcut`, `notion`, `linear`, `todoist`, `ticktick`, `granola`, `fireflies`, `leaddelta`, `rankshift`, `search_console`, `trakkr`, `web_page`: not part of the installer; `assistant connect github` (and so on) asks for the few fields each needs. Zoom, Google Meet, Google Docs, Microsoft Teams, [Microsoft To Do](help/ms-todo.md), and [Google Tasks](help/google-tasks.md) sign in through The Machine's hosted sign-in (Shortcut, Notion and Linear can too, or take a pasted token): on a hosted Machine, or one paired with The Machine Network. Salesforce connects with Connect Salesforce on a hosted Machine's setup page. |

Setup checks a real read before it calls the account connected. A busy or rate-limited browser source can be saved for its first sync, marked unverified: a saved setting is not proof a read worked. Afterwards you see the first sync per source: how many signals came in and from how far back.

Skipped one? `assistant connect gmail` (or `crm`, `whatsapp`, `telegram`, `android`, `github`, …) does the same any time, and so does the dashboard: Connections, then the source's kind. `assistant connect` on its own lists what is still missing.

### Pairing your Android phone

The Android source reads your phone's notifications through the OpenClaw Android app, paired with your Gateway as a node. The Gateway stays on loopback; the phone reaches it over `wss://` (OpenClaw refuses plain `ws://` outside your LAN):

1. Install OpenClaw on the phone from [Google Play](https://play.google.com/store/apps/details?id=ai.openclaw.app).
2. Give the phone a `wss://` way in. Pick one:
   - **Tailscale:** both on your tailnet, then `openclaw config set gateway.tailscale.mode serve` and restart the Gateway. `openclaw qr` then advertises that address.
   - **Your own reverse proxy with TLS** (Caddy, nginx), for a phone that is not on your tailnet. Forward only WebSocket upgrades on a long random path to the Gateway, let the proxy set `X-Forwarded-For` to the phone's address, and trust only that proxy:
     ```bash
     openclaw config set gateway.trustedProxies '["127.0.0.1","::1"]' --strict-json
     ```
     Without it the Gateway refuses proxied clients (`proxy_attribution_required`). With it, a phone coming through the proxy is never taken for a local client, which OpenClaw would approve without asking. A Caddy example:
     ```
     gateway.example.com {
     	@phone {
     		path /node-<long random string>
     		header Connection *Upgrade*
     		header Upgrade websocket
     	}
     	handle @phone {
     		rewrite * /
     		reverse_proxy 127.0.0.1:18789
     	}
     	handle {
     		respond 404
     	}
     }
     ```
3. Make a setup code and scan it in the app (add a Gateway, scan the QR, or paste the code). It is single use, works for 10 minutes and, with `--limited`, gives the phone no admin access to your Gateway:
   ```bash
   openclaw qr --limited --url wss://gateway.example.com/node-<long random string>   # or without --url for Tailscale
   ```
4. The official app is usually approved by the code itself. If it still waits, approve only your phone's request (platform `android`): `openclaw devices list`, `openclaw devices approve <requestId>`, then the same with `openclaw nodes list` and `openclaw nodes approve <requestId>` if a node request follows.
5. On the phone, allow notification access when the app asks. In the app's settings, turn on **Forward Notification Events**: the source reads that live feed, with a direct read every 10 minutes to catch gaps.
6. `assistant connect android` picks the paired phone. Check: `openclaw nodes list` shows it connected, and the dashboard's Connections show Android.

When it stops reading, the source says why: `android_offline` (the app is not connected; Android may have stopped it to save battery), `android_notifications_unavailable` (notification access was taken away), `android_feed_unavailable` (Forward Notification Events is off, or the bridge plugin is not loaded), `android_identity_mismatch` (the phone was unpaired: pair it again and run `assistant connect android`). A phone that is asleep or out of reach while the feed works is not a failed sync: the direct read waits longer each time (up to an hour), and the card says "Phone disconnected" only once it has been quiet longer than usual. While the bridge is down, the feed is read with a growing wait (up to 5 minutes) instead of every 15 seconds. WhatsApp, Telegram, Signal and Discord notifications never come through: OpenClaw leaves them out.

## 3. Open the dashboard

The installer offers to publish the dashboard on your tailnet (`tailscale serve`, at `https://<machine>.<tailnet>.ts.net:8443/`). No domain or certificate to set up, and only your Tailscale login can open it. If Serve is not enabled on your tailnet yet, it prints the link to enable it. On your phone, open the address it prints and add it to your home screen.

### Phone notifications (no Telegram needed)

The dashboard installs as a phone app and notifies you of each to-do, result, reminder and the weekly recap. With it, Telegram is optional.

Or get the mobile app: [App Store](https://apps.apple.com/app/id6829875215) for iPhone and iPad, [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) for Android. On a self-hosted Machine it connects with the code in **Settings** → **Apps**, under **Not on the Network?** ([help](help/mobile-app.md)).

- **Android (Chrome):** open the dashboard and tap **Install** on the note at the top of To-dos (or ⋮ → **Install app**). Open The Machine from your home screen and tap **Turn on** on the note, then allow notifications.
- **iPhone/iPad (iOS 16.4 or newer):** open the dashboard in Safari, tap **Share** → **Add to Home Screen**. Open The Machine from your Home Screen (not a Safari tab: iOS only allows notifications there) and tap **Turn on**.
- **A computer:** the desktop app for Windows, Mac and Linux, in **Settings** → **Apps** ([help](help/desktop-app.md)). Or, in Chrome or Edge, **Install app** in **Settings** → **General** → **This device** puts The Machine in its own window, to pin to the taskbar or dock. Safari on a Mac: **File** → **Add to Dock**. Firefox can't install it, but notifications work in the tab.

These notes show up once you've handled your first to-do, one at a time: the mobile app (on a computer until a phone has it; on a phone's browser before anything else, until it was declined twice), notifications, the app, then what setup left out (more sources, Telegram, Codex). Anything already done on that device is skipped. **Not now** waits 14 days (a second one stops it on that device). The same controls stay in **Settings** → **General** → **This device**: install the app, notifications on or off with **Send a test**, and light mode. If notifications are blocked, it says where to allow them again in the browser's site settings.

Turn Telegram off or on later with `assistant telegram off` / `assistant telegram on <your Telegram user ID>`.

## 4. Tell the agent who you are

The installer offers a starter `USER.md` in your OpenClaw workspace with your name, companies and email (added under OpenClaw's template if that is all it has). Reviews and drafts read it every time, up to 40,000 characters; past that the dashboard says so.

Then it offers to fill in the rest from what you actually write. Your agent reads your own recent messages once (nothing is sent) and drafts:

- your role, languages and what matters to you, and what to leave alone;
- how you write on each channel (email, Slack, WhatsApp, …).

You see the draft first. It's saved only if you say yes, and it never overwrites what you wrote. Redo it later with `assistant profile`, or edit `USER.md` yourself. Check: `USER.md` has an "Observed from my messages" section.

It also reads your first and latest messages with your closest people and notes what each is to you ("cofounder", "accountant", "customer at Globex") and what their organizations are ("customer", "supplier"), where the messages show it, each with the line it read it in. They show on each page right away; fix a wrong one with **Edit** on that page, and reviews learn from your changes. `assistant roles` runs that step again later.

## 5. Preview, then turn it on

The installer offers a **preview**: your agent reviews the last 7 days once and shows the to-dos in the terminal and on the dashboard. Nothing is sent and nothing is done in your accounts.

Skip it and the service starts that same preview by itself (the *first look*) once the first messages arrive and your main model answers one short fixed test call (no content of yours goes in). It does not wait for the rest of the mail import. If the test fails, the dashboard says so with the provider's own error under Details, and tries again within minutes. If another AI is signed in and answers, the first look runs on that one meanwhile. It goes like this:

1. a quick pass over the week's mail that most likely needs you, as soon as it starts coming in (people waiting on you first);
2. then more of the week, a batch at a time, until it has three to-dos or has read the week (or used its share of your model's 5-hour limit).

A pass that fails is tried again within five minutes (after a rate or usage limit, once the limit allows).

The dashboard shows its progress between batches and until the summary is ready, with each to-do as soon as it is ready. The summary says what it read (in counts, like 8 emails: 5 newsletters and 3 notifications) and suggests a next step, such as connecting your calendar.

If the to-dos look useful, say yes to **turning on reviews and to-do delivery** (Telegram and/or the dashboard app). Read the [security model](../README.md#security-model) first: **Do it** authorizes the offered task. Work prepared ahead may start before a tap, but stops before the final step that commits something. You can also do both later with `./install.sh --preview` and `./install.sh --activate`.

On a server without a screen, `./install.sh --browser-viewer` gives the assistant a browser you can watch and use from your own (sign in to LinkedIn or X there, or help when a task waits on a sign-in). On a desktop you are not always at, the dashboard can show its screen live instead (`browser_vnc`), so you can take over from your phone. A short note in the viewer says what the browser is for, which task is using it, and when one waits there for you to sign in. See [The Machine's browser](sources.md#the-machines-browser).

## Check everything

```bash
assistant doctor
```

One pass over the service, the OpenClaw bridge, your Telegram approval, every source's last sync, reviews, the dashboard and `USER.md`. Every problem comes with the command that fixes it. It contacts none of your accounts; it only reads what is on this machine and checks that your dashboard address answers (your own domain counts, not just `tailscale serve`).

## Later

- Add or redo a source: `assistant connect <source>`. With one already there it asks whether to redo it or add another (a second company, a partner's calendar); the new one reuses your client, keys and settings and follows your naming. `assistant connect` on its own also shows accounts this machine has that nothing reads yet.
- Sending approved emails: **Sign in with Google** asks for it already. With gog it needs `gmail.send` on top of read-only access; add it when you want it. Connecting with gog never asks for more than read access.
- Company facts next to each organization (industry, size, location): add a key for an enrichment service you use (Apollo, People Data Labs, Hunter or any that looks companies up by domain). Only domains are sent. When a look-up gets a company wrong, Edit on its page fixes the details or clears them. See [Organization data](intelligence.md#organization-data-optional-enrichment). With a service that knows people too, people with a company address get a job title, photo and location ([People data](intelligence.md#people-data)).
- Upgrade: a nightly job installs each new signed release by itself (a systemd timer on Linux and inside WSL2 on Windows, a launchd agent on macOS); a to-do says so when one fails or the Machine falls a week behind. By hand: inspect local changes, then `python3 scripts/release.py update` (it takes the newest signed release, and only if its signature checks out) and `./install.sh`. Preserve custom work; see [Operations](operations.md#update-and-rollback). Your config, data and secrets are kept.
- Backups: use the built-in backup (off until you set it up). With [restic](https://restic.net) installed, turn it on in **Settings** › **General** › **Export** › **Backup**, or run `assistant backup setup --repository <where>`. Either shows a recovery key once. Write it down or print it, or save it with `--save <file>` and move that file off this computer: it is not kept here. Then a snapshot goes to the repository every night, copies made before an update become snapshots of their own, restic keeps 7 daily, 5 weekly, 12 monthly and every yearly one, and once a month a restore check reads one back. On a new computer, `assistant backup restore --repository <where>` asks for the key and puts the newest snapshot back, with anything you deleted or took back since already applied. `assistant backup status` shows the last runs, `assistant backup key` makes a new key. More: [Configuration](configuration.md#backup).
- A full export also works, by hand: `assistant export --keys` writes one encrypted file with everything, and `assistant import` puts it back on a fresh install (a test restores one into an empty folder on every change). Make one regularly, keep it on another disk, and the passphrase somewhere else.
  - A nightly encrypted [restic](https://restic.net) backup of your home folder works too. It holds `~/.openclaw` (workspace, memory, settings) and The Machine's data, including the message key `message-content.key`. Without that key the messages can't be read. Moved to your keyring with `assistant message-key to-keyring`, the key is in your keyring instead (for GNOME in `~/.local/share/keyrings`).
  - Leave out what an install makes again (`~/.npm`, `~/.cache`, `~/.local/lib`, `~/.openclaw/npm`, `node_modules`, model files such as `*.gguf`), and keep the repository password somewhere else.

## Moving from hosted to your own computer

Everything moves in one file: what The Machine knows, your settings, connectors you built, your workspace files (`AGENTS.md`, `USER.md`, memory) and who may talk to your Telegram bot.

1. On a hosted Machine, open **Settings** › **Account**, press **Export** next to Your data, then **Export everything**. The file is always encrypted. Pick a passphrase if your keys should come along; without one you get an export code to save, and you connect those sources again. Download the file; it is deleted from your server after 24 hours.
2. On your own computer, follow step 1 above to install The Machine.
3. Stop the target service first: `systemctl --user stop personal-assistant.service`. Close other database readers, then
   put it back: `assistant import the-machine-export-<date>.tar.gz.enc` (it asks the export code or passphrase).
4. Connect what the import lists. Always: your model, and Google or Microsoft (hosted access works through the hosting and does not move along: `assistant connect gmail --account <id>`, or `outlook`, and the same for the calendar). Without a passphrase also every source's key and your Telegram bot token.
5. `systemctl --user start personal-assistant.service`, then `assistant doctor`.

The same works between two of your own computers: `assistant export --keys` on the old one.
