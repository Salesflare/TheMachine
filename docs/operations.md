# Operations

[Documentation index](../README.md). Run commands from the checkout, as its owning user. Historical repair/test receipts are in [History](history.md), not instructions to replay.

## Install

```bash
./install.sh                      # interactive install, or upgrade
./install.sh --non-interactive    # same, answers from environment variables (below)
./install.sh --dry-run            # check prerequisites and show what would be written; changes nothing
./install.sh --plan --json        # a first install as named steps: what is here, what is missing; changes nothing
./install.sh --step <name>        # run one of those steps, without questions, and print JSON
./install.sh --no-start           # write files/link plugin; do not start service or reload plugin
./install.sh --preview            # existing install: one review of the last 7 days, shown only (assistant preview)
./install.sh --activate           # existing install: enable AI reviews and Telegram delivery
./install.sh --skip-plugin        # leave the OpenClaw plugin alone
./install.sh --browser-viewer     # existing install: a browser of its own on a virtual display, viewed in yours
./install.sh --uninstall          # remove service, plugin and CLI link; keep your data
./install.sh --uninstall --purge  # also delete ~/.local/share/personal-assistant
./install.sh --from-main          # first install: this checkout as it is, not the newest signed release
```

A first install from git (no config.json yet) moves the checkout to the newest signed release before any of it runs: `scripts/release.py` fetches the release tags, checks the newest one's signature against `deploy/release-signers` and moves there, then the installer starts again from the release. When no release verifies, nothing is installed ("Unsigned install refused"). `--from-main` (or `ASSISTANT_FROM_MAIN=1`) skips this, for development. Hosted Machines skip it: their agent installs the release.

What it does, in order:

1. **OpenClaw** (in a terminal): when the `openclaw` CLI is missing, it offers to install it (`npm install -g openclaw@<tested version>`, into `~/.local` when npm's global folder isn't yours; never sudo; Node.js comes first, and it says where to get it). It installs only the version pinned in `openclaw-pin.json`, and only when the npm registry's checksum (`dist.integrity`) for it matches the pinned one; npm then checks the download against that checksum. Hosted Machines check the same pin before an OpenClaw update and in their image build. Moving to a new OpenClaw: `python3 openclaw_pin.py set <version>` with the plugin's `peerDependencies`, then review the diff. When OpenClaw was never set up, it says what The Machine needs from it (a model, the Gateway as a service, a Telegram bot from @BotFather) and starts OpenClaw's own `openclaw onboard --install-daemon`; with no Telegram bot yet, `openclaw channels add --channel telegram`. Each step asks first. An OpenClaw that is set up with a bot gets no questions.
2. **Prerequisites:** Python, Node and the `openclaw` CLI are required, with fix hints. Run it as your own user, not root. A new install also needs `tailscale` (the dashboard only opens for your Tailscale login), unless you pass the login and host yourself. `gog`, `caddy` and `wacli` are optional per feature. `systemctl` is required to start the managed service; use `--no-start` for manual setup.
3. **Config:** if `~/.local/share/personal-assistant/config.json` doesn't exist, a short wizard (your name, Telegram chat ID (optional, Enter skips), Tailscale login, dashboard host, time zone, which sources, and for mail and chat your email and company, or "personal") builds it from `config.example.json`. A wrong answer is asked again with what is wrong, and Ctrl+C writes nothing. The company defaults to the one in your email address; "personal" keeps everything personal (`personal:me`). When you talk to a named OpenClaw Telegram account (bot), it is saved as `telegram_account`. The Gateway source is only added when the Gateway runs as a systemd user unit. An existing config is kept as is: only missing top-level keys get their defaults (never the example's owner, Telegram, Tailscale or host; the time zone is this machine's), and install paths (`app_dir`, `openclaw`, `node`, `openclaw_package_dir`) are refreshed.
4. **Secrets:** creates `api-token`, `owner-token` and the Web Push key `vapid.json` when absent, mode 600 in a 700 directory. Existing secrets are never replaced.
5. **CLI:** links `~/.local/bin/assistant` to `cli.py`, and says how to add `~/.local/bin` to your PATH when it isn't.
6. **Plugin:** `openclaw plugins install --link --force --accept-capabilities openclaw-plugin/`, `openclaw plugins enable personal-assistant-bridge`, then a reload. Running the installer accepts the local bridge's OpenClaw capability consent: it registers the assistant tool, owner Telegram commands and event hooks described in the security model. The plugin reads `AGENTS.md` and `PREPARATION.md` from `app_dir` (this checkout), so edits there apply to the next turn.
   **A bridge that changed** is swapped into the running Gateway (an unchanged one is left alone). A new OpenClaw around an unchanged bridge needs no swap either: the bridge is a link to this folder, so when OpenClaw's own record still points here, it is enabled and the running Gateway lists it as loaded (`openclaw plugins inspect personal-assistant-bridge --json`, `openclaw gateway health`), the installer only notes the new version. A swap only happens when the bridge's files changed since the Gateway loaded them. Without a stamp that says which files it loaded (`plugin-installed` in the data folder, missing or from an older installer), the bridge counts as loaded when the same checks pass and the Gateway process started after the files last changed on disk. When a failed swap's recovery reload (or restart) brings model calls back, that reload loaded the bridge from this folder, so it counts as in too. OpenClaw cannot swap a plugin while its memory index is running: every swap, of any plugin, asks the memory index to stop and gives it 5 seconds, and a failed swap can leave the Gateway unable to run models until it restarts. So the installer first waits for the index to stop. Two things show a running index. A full rebuild writes a database next to the real one (`agents/<agent>/agent/*.memory-reindex-*` in OpenClaw's state folder) and removes it when it ends: one written in the last 2 minutes (`ASSISTANT_REINDEX_FRESH`, seconds) is a rebuild that runs, also while it embeds nothing. And the Gateway's local embedding server is working. Both have to stay quiet for 60 seconds without a break (`ASSISTANT_SWAP_QUIET`), because a run pauses between batches and then goes on. It waits up to 10 minutes for a busy index (`ASSISTANT_SWAP_WAIT`). It reads the server's request counts (`/metrics`), or which slots are working (`/slots`) on a server without them. An embedding server the Gateway did not start is asked too when `ASSISTANT_EMBEDDING_PORTS` names its port (ports on this computer, separated by commas). It waits the same way again before the reload, since an index can start in between: on a computer with a local embedding server, an update that changes the bridge takes about two minutes longer. With no rebuild and no local embedding server (a remote embedding provider, or none) it cannot tell and does not wait. A rebuild while memory search embeds locally (`memory.search.provider` `local` in openclaw.json) is waited for up to 20 minutes (`ASSISTANT_REBUILD_WAIT`, seconds), in every agent folder OpenClaw uses (also an `agentDir` set in openclaw.json): OpenClaw waits for such a rebuild on every swap and on a Gateway stop, and nothing cuts it off, so a swap fails and a restart hangs until systemd kills the Gateway. One still running after that is never swapped into and the Gateway is not restarted through it, also where the installer may restart the Gateway: the bridge waits for the next run, as below. The one exception is a restart that brings model calls back after a failed swap: it waits the same way, then restarts anyway, since no models is worse than a slow stop. After the install, the enable and the reload it checks that the Gateway still lists its models (`openclaw gateway call models.list`, no model turn). If not, it reloads the bridge once after the same quiet minute, and if that does not help it restarts the Gateway's systemd unit, the same as after a failed reload. An install OpenClaw did not apply while the Gateway still lists its models (most often a plugin service that did not stop within those 5 seconds, a moment the index checks could not see) is tried once more after 30 seconds and the same wait. With `"gateway_restart": false` in config.json it never restarts the Gateway. When the index is still running after the wait, the bridge waits and the rest of the install goes on: nothing in OpenClaw is changed (or, before the reload, the bridge is linked and the Gateway keeps running the one it had), the service is updated, and the install ends well with one line saying that the bridge goes in when the index is done. A bridge that is not in yet leaves `plugin-waiting` in the data folder, removed when it is in; the nightly update runs `./install.sh --non-interactive --if-bridge-waits` on the nights there is no new release, which does nothing unless that file is there, so the bridge goes in by itself on the first night the index is done. After a failed swap it ends with what is wrong and the command to run (`systemctl --user restart openclaw-gateway.service`). `assistant doctor` shows a Gateway that cannot run models with the same command.
   **A rebuild that never ends:** OpenClaw rebuilds its memory index in full when the saved one no longer fits, for example an index from before 2026.11.2 on the local embeddinggemma model, which now wants a newer embedding input format, or one from before 2026.11.33, which cuts notes into chunks in a new way. On local embeddings that takes hours, and each try stops at the agent's next turn (chat, an OpenClaw job, the heartbeat, The Machine's own reviews; `MemoryBackgroundRebuildInterruptedError` in OpenClaw's log) and starts over from scratch, so on a busy Machine it never ends. The installer counts a rebuild as stuck when the saved index is in an older input format than its model wants or has older chunks than this OpenClaw makes, or when 3 or more tries were cut off in the last day (`machine/upkeep/memory_rebuild.py`). OpenClaw's default log folder (`/tmp/openclaw`) is shared by every Gateway on the computer, test and eval runs too, so once the log names another Gateway's agent database, a cut-off try counts only when the last rebuild copy named before it is this Machine's. It does not wait for one: the bridge waits as above. The service then gives it one quiet window a night, from 23:00 to 07:00 local time (`"memory_rebuild_hours": [23, 7]` in config.json, `false` to turn it off). The Machine's background turns wait, and the OpenClaw jobs that run agent turns are turned off. Scripts and commands keep running, and so do the owner's own chats and OpenClaw's own heartbeat monitor (`heartbeat:<agent>`), which OpenClaw lets no cron client turn off. OpenClaw starts a rebuild only when its memory syncs, so when the window opens for an index in an older format, the service asks the running Gateway for one memory search (`openclaw gateway call memory.search`), OpenClaw's documented way to start it: the first search after a format upgrade rebuilds the index, inside the Gateway. The results are thrown away. OpenClaw's own rebuild then runs to the end. The window closes once the rebuilt index is saved, at the end of the window, or after 30 minutes when no rebuild has started in it (OpenClaw starts one only when its memory syncs, which a quiet night may never bring), and every job it turned off is turned on again (`memory-rebuild.json` in the data folder lists them until then). A job counts as on again when `openclaw cron list --all` shows it enabled or no longer lists it, whatever the switch command returned. After 6 tries, ten minutes apart, it logs `gave up turning jobs on again` once and keeps the ones left under `not_on`. It never restarts the Gateway or reloads a plugin, and it does not run `openclaw memory index`: that runs a second index manager next to the Gateway's, which OpenClaw does not coordinate with.
   **Gateway retries:** next to OpenClaw's Gateway systemd unit (when there is one) it writes the drop-in `openclaw-gateway.service.d/keep-retrying.conf` (`StartLimitIntervalSec=0`, `RestartSec=15`), so systemd keeps retrying a Gateway that fails its first starts after a boot instead of giving up after 10. Rewritten only when it differs. On macOS OpenClaw's launchd agent already retries for good (`KeepAlive`).
   **Missed Telegram replies:** with Telegram set up on the pinned OpenClaw or newer, the installer defaults an unset `logging.audit.messages` to `direct` once. This records local metadata for direct messages, with no message text. Existing settings and a disabled audit ledger are respected. On setups that do not run the installer, set the same option in OpenClaw to enable verification; with auditing off, alerts stay in Machine health.
7. **Memory rules:** once, at the end of your OpenClaw workspace's `AGENTS.md`, between `the-machine:memory-rules` markers: one daily note per day at `memory/YYYY-MM-DD.md`, appended to; the session-memory hook's `memory/YYYY-MM-DD-HHMM.md` files merged into it; a lasting fact, decision or preference you state is saved as a fact in The Machine, under Learning, instead of in `MEMORY.md` or `USER.md` (both stay as they are and are still read). Skipped when `AGENTS.md` already has rules for those hook files. Edit or remove them as you like; they are not added again. An update replaces the block only when it is still exactly as installed; one you changed in any way is never touched.
8. **Service:** writes `~/.config/systemd/user/personal-assistant.service` with this checkout's paths, then `daemon-reload`, `enable` and `restart`. Without lingering it says how to keep the service running after you log out (`sudo loginctl enable-linger $USER`); without a systemd user session (`sudo su`, a container) it says how to get one or run `python3 assistant.py serve` yourself.
9. **Health:** waits for `http://127.0.0.1:<port>/health`. Plugin install/enable/reload failures, systemd failures and an unanswered health check return a nonzero exit code; rerun after resolving the reported step.
   **Its other units** that run code from this checkout (the Telegram and Signal chat mirrors, `the-machine-<account>.service`) restart after that wait, so an update reaches them too, but only the ones running now: a stopped or disabled one stays stopped. One that does not restart gets its own Health line with the command to check it. WhatsApp's sync (`wacli`, a program of its own), agent jobs, units you set up by hand from `deploy/` (`cdp-relay`, `caddy-machine`) and anything of OpenClaw's are left alone.
10. **Guided setup** (in a terminal, once healthy): connects each source that isn't set up yet (as `assistant connect`, below), restarts the service once and shows the first sync per source; offers `tailscale serve` for the dashboard (and says what is in the way: Serve not enabled on the tailnet yet, or your user not allowed) and a starter `USER.md` when missing or still OpenClaw's template; then `assistant profile` (below) when `USER.md` doesn't say how you write yet; then a preview and, after it, turning on reviews and Telegram. Every question can be answered no. It ends with what is left, if anything.

`--non-interactive` reads: `ASSISTANT_OWNER_NAME`, `ASSISTANT_TELEGRAM_OWNER` (empty: no Telegram), `ASSISTANT_TAILSCALE_OWNER` (required), `ASSISTANT_DASHBOARD_HOST` (required), `ASSISTANT_TIMEZONE`, `ASSISTANT_LOCALE` (like `en-GB`: date order and clock; default none, US dates and 24-hour times), `ASSISTANT_CONNECTORS` (comma list of `gmail,calendar,slack,crm,android,whatsapp,telegram,signal,gateway`, or `none`; default: what is installed or linked here), `ASSISTANT_EMAIL`, `ASSISTANT_GOG_CLIENT`, `ASSISTANT_BOUNDARY` (a company name, `work:<Company>` or `personal`; default: the company in your email address), `ASSISTANT_ANDROID_NODE_ID`, `ASSISTANT_WHATSAPP_STORE`. Tailscale login and host default to what `tailscale status` reports, the Telegram ID to the one OpenClaw already trusts (`commands.ownerAllowFrom`, the Telegram `allowFrom`, or approved pairing senders), the email to the first Google account gog knows. A tagged machine has no Tailscale login of its own, so set `ASSISTANT_TAILSCALE_OWNER` to the login you use on your phone. Non-interactive installs skip the guided setup; run `assistant connect` afterwards.

### One step at a time

For a program without a terminal, such as an AI client that sets The Machine up with you (`setup_steps.py`). The steps, in order: `node`, `openclaw`, `model`, `tailscale`, `settings`, `bridge`, `service`, `pair`. They run the same code as the guided install.

- `./install.sh --plan --json` gives each step's `state`: `done`, `todo` (`--step <name>` does it) or `needs_you` (you do it), with a `detail`, and where it applies the `command` or `link`, what it `runs` and what it `writes`. `terminal` marks a command that needs your own terminal. `next` is the first step that isn't done. It changes nothing.
- `./install.sh --step <name>` runs one step. It prints JSON on stdout and what the installer says on stderr. The state is then `done`, `needs_you` or `failed`, with the `fix`; only `failed` exits with 1. A step that is done already is left alone, and a step never runs before the ones it needs.
- No step asks a question, uses sudo or prints a secret. Answers come from the variables above.
- `--step model` uses the Claude plan you are signed in to only with `--agree`. Its `detail` says what the agent can do on this computer, so read that first.
- A first install takes the newest signed release here too.

### Connecting a source

`assistant connect <source>` runs the same steps as the installer:

1. It asks only what it can't find.
2. It writes the account to `config.json` (keeping `config.json.bak`) and keys to their credential files (mode 600, typed without echo, never printed).
3. It reads the source once as the service would, and saves nothing if that read fails; it says what to fix instead.
4. It restarts the service, only if that service reads this config, and shows the first sync.

It fits setups that aren't the example:

- **Several accounts per source** (two companies, a partner's calendar): `assistant connect gmail` asks whether to redo one or add another. A new account starts from the one you already have (same gog client, Salesflare server, poll and active hours), never from its identity. It asks which boundary it belongs to (companies and people first, ones that source doesn't cover yet before ones it does) and follows your id naming (`globex-gmail` if yours look like `acme-gmail`).
- **Keys you already saved** are offered by name. A shared key file keeps its other lines: only the one `NAME=value` line changes, and a new key for one source never replaces a key another source still uses.
- **Credential files anywhere** (outside the checkout, or systemd `LoadCredential`): paths in `credentials` are used as they are; doctor checks that the key name is in the file.
- **Calendars:** after sign-in it lists the calendars the account can see, so you can read a shared one (`calendar_id`). Its events are someone else's: the Calendar shows them marked with that person's name, and they never become to-dos or prep, unless you organize one or are invited. When it is shared with "Make changes to events" (a child's calendar, say), set `"writable": true` on that account so you can add and change its events from the Calendar and from to-dos, each change on your tap. This needs a sign-in with Google's calendar write scope. `assistant connect` signs in read-only, so on such a sign-in nothing is offered, and a view-only share is refused before anything is written.
- **Salesflare on another server** (staging, self-hosted): when the key is rejected it asks for the API address and derives the app address.
- **Your own dashboard domain** (Caddy, another proxy): `dashboard_host` counts when it answers, so nothing offers `tailscale serve` on top.
- **Another Gateway unit name:** the Gateway source finds it with `systemctl --user list-unit-files`.
- **Only personal accounts:** answer "personal" for the company. Plugin sources ask too (`work:<Company>` or `personal:<name>`; only `work:` counts as work).
- **Several OpenClaw Telegram bots:** to-dos go out through `telegram_account` (default `default`); doctor says when you are approved on another one.
- `assistant connect` on its own also lists what this machine has that no source reads yet: another Google account in gog, a `gh` login, a paired phone, a linked wacli store.

Per source:

- **Gmail and Calendar:** picks your gog OAuth client, or asks for a downloaded *Desktop app* client JSON (`gog auth setup` explains how to make one). It stores the gog file-keyring password in the `gog-password` credential: your `GOG_KEYRING_PASSWORD` when set, the password of the keyring you already have (never a new one over it), or for a new keyring one you type or a generated one. It signs in with `gog auth add --readonly` for Gmail and Calendar (browserless with `--manual` over SSH). Sending approved emails later needs `gmail.send`, and thread snoozes `gmail.modify`; connecting never asks for more than read access.
- **Slack and Zoom:** use **Sign in with Slack** or **Sign in with Zoom** in Connections. Use the same account to switch an existing Maton connection without losing its history or settings.
- **Salesflare (`crm`):** an API key (or one you saved before); `user_id`, `team_id` and `email` come from `/me`.
- **WhatsApp:** without wacli, offers the pinned build (`wacli-pin.json`: a [Salesflare/wacli](https://github.com/Salesflare/wacli) release, checked against its sha256, installed into the data directory's `bin`). Then the wacli store (the terminal asks for it; the dashboard keeps the account's own store, or takes the default for a new one); it offers `wacli auth` (QR code) when it isn't linked, then records `identity_sha256` from `wacli auth status`. While it links, user services whose unit names that store are stopped and started again after. It then offers to keep the store synced with a user service (`the-machine-wacli-<account>.service`, `wacli sync --follow`), unless another wacli already holds the store; when a service of the owner's own names the store, that one is started instead. With a wacli that has it, the service runs with `--profile-picture-budget 50` for profile pictures, shared between people and groups. The daily `wacli pin` workflow opens a pull request when the fork releases (`python3 scripts/wacli_pin.py bump --verify` does the same by hand: checksums and build attestation); merge it and cut a release. To show group pictures on an existing connection, update its wacli to v0.25.0-picture.3 or a compatible newer build and restart its sync service.
  For fixes to missing delivery receipts and sent check marks on messages from your phone, update wacli to
  v0.25.0-picture.5 or a compatible newer build and restart the sync service.
- **Telegram chats (`telegram`):** unpacks the pinned Telethon and its pure-Python dependencies (`telegram-pin.json`, each file checked against its sha256 before anything is unpacked; `telegram-requirements.txt` lists them for scanners) into `<data>/telegram-lib`. It uses the app ID file (`credentials.telegram_app`, else `<data>/telegram-app.env`, which a hosted Machine gets from its hosting) or asks for your own api_id and api_hash. It logs in with a QR code (or a code sent to your Telegram app) and your cloud password if you have one, which is never stored. Then it runs `telegram_mirror.py follow` as a user service (`the-machine-<account>.service`, for example `the-machine-personal-telegram.service`). `./install.sh --uninstall` and Disconnect log the device out at Telegram.
- **Signal chats (`signal`):** unpacks the pinned signal-cli (`signal-pin.json`: a release from [AsamK/signal-cli](https://github.com/AsamK/signal-cli), checked against its sha256) into `<data>/signal-cli/<version>`: the native build on Linux x86_64, else the Java build, which needs Java 25. A hosted Machine can point `signal_cli` in config.json at its own copy. It then shows a QR code to scan in Signal, Settings, Linked devices, and keeps the store read with a user service. Signal stops accepting old clients, so the monthly signal-pin workflow runs `scripts/signal_pin.py bump --verify` and opens a pull request when signal-cli has a newer release; by hand, `python3 scripts/signal_pin.py check`.
- **Android:** picks your paired Android node from `openclaw nodes list`, then asks per connected source with a phone app whether to skip that app's notifications (default no).
- **Plugins:** each connector declares what it asks in `SETUP` (see [Adding a source](adding-a-source.md)).
- **Telegram ID by hand:** message your bot; with DM pairing its reply shows your user ID. Approve yourself with `openclaw pairing approve telegram <code>`.
- **Dashboard by hand:** `tailscale serve --bg --https=8443 --set-path / http://127.0.0.1:8787`, then open `https://<machine>.<tailnet>.ts.net:8443/`. Its own port makes it its own origin, so the dashboard installs as a phone app next to OpenClaw's web app on :443 (two apps on one origin claim each other's pages). A tailnet name in `dashboard_aliases` serves the dashboard under `dashboard_alias_path` (`/assistant/`); it answers there whether Serve is mounted at that path or at `/`. When another tool's Serve config drops the dashboard's :8443 entry, the service adds it back by itself and `assistant doctor` says so. It only puts back entries it knows: the one setup made (a No in setup keeps it off), or, on an older install, the :8443 entries it saw pointing at the dashboard (kept in `dashboard-serve.json` in the data directory). It acts only when nothing holds :8443 and Serve's state could be read, at most once an hour, never on a hosted Machine. To turn it off, set `"dashboard_serve_heal": false` in config.json. On Linux, when Serve answers the dashboard's address itself, the login it sends counts only from Serve's own program, root or the account The Machine runs as. Where that can't be told (macOS, an address another proxy answers) it counts from any program on this computer; `assistant doctor` says so when other people have an account there, and what to do. On an address Serve answers, only a Caddy that sends its key can vouch for someone. A custom domain is optional: `deploy/Caddyfile` and `deploy/caddy-machine.service`, which proves itself with a key. A Caddy set up before the key keeps working on its own address; Needs you and `assistant doctor` ask for it. The update leaves Caddy's own files alone, so add the key in this order: 1. copy the new `deploy/caddy-machine.service` over the installed unit (it runs the app's own `deploy/Caddyfile`, which the update brings; a copied Caddyfile needs copying too); 2. put a random value as `TAILNET_PROXY_KEY=...` in `~/.config/caddy/machine-proxy.env` (`chmod 600`); 3. `systemctl --user daemon-reload`; 4. `systemctl --user restart caddy-machine`; 5. then the same value in `tailnet-proxy-key` in the data directory (`chmod 600`). Writing the key file last means Caddy already sends it when the Machine starts asking for it. That file never goes into an export. That Caddyfile waits out a service restart (up to 15 s) and then answers the dashboard with a JSON 503, never an empty 502.

Also:

- To start with one source, set `ASSISTANT_CONNECTORS=gateway ./install.sh` (Gateway failures only), or choose just `gmail` in the wizard.
- Restart after config edits: `systemctl --user restart personal-assistant.service`.

### Preview and activation

`./install.sh --preview` (or `assistant preview`) runs one regular review of the last 7 days and prints its to-dos, with progress while the agent works (usually a few minutes).

- The to-dos are real and stay on the dashboard, but they are never sent to Telegram, not even after activation, and nothing is prepared ahead.
- Reviews and delivery stay off. `./install.sh --activate` turns them on.

### First look

You don't have to ask for that preview. With reviews still off, once OpenClaw has a model and a source has sent its first signals, the service starts it by itself, in two passes.

**The quick pass:** the 20 signals of the last 7 days that most likely need you, whatever their age within the week, as soon as the first page of mail is in, so the first to-dos come within minutes. What most likely needs you is worked out on your Machine, with no model call, mainly from who wrote to whom:

1. people writing to you directly whom you haven't answered in that thread (forwarding it to someone else is no answer), and direct messages (Slack, LinkedIn, X, WhatsApp);
2. your appointments (the soonest first);
3. mail you were one of many on, or answered since;
4. automated mail and your own mail last.

Within that, a signal more likely to bring a to-do comes first: a question or an ask in its subject or the top of its body (never the part a reply quotes), an ask with a date, a reply in a thread you wrote in, a sender your Graph knows, Gmail's Important mark, and how recent it is. A thank-you or an FYI, and a newsletter or a system's mail, come later. Each regular review reads the batch it claimed in the same order, and when more than two whole reviews' worth waits, it also claims recent messages that may need you first, with a third kept for what came in first ([how a review runs](architecture.md#how-a-review-runs)). Only the order changes: everything is still reviewed.

**Then it keeps digging**, 40 of the most promising at a time (the rest of the week in one batch when it is at most 60), the next batch within seconds of the last one ending (while it digs the service checks its review every 4 seconds instead of 15), until it has 3 to-dos, has looked through the whole week, or has used 60% of the 5-hour usage window (on an API key or a sign-in without usage windows: 300 signals, not counting runs the provider refused for a limit). Its reviewer is asked to keep its steps few (status and the batch in one step, the lookups for several signals at once) and to save each to-do as soon as it is checked. What one batch reviewed is not reviewed again, so no to-do comes twice. The health report says why it stopped (`dig`: `cards`, `covered`, `usage`, or `expired` a day after it started). A look that ended as `usage` with no to-do while the provider refused its runs (counted before 2026-12-06) digs again once, with a day of its own, as soon as the AI answers its check (`first_dig_reopened` keeps the ending it replaced).

**It stays a read-only preview:**

- Its to-dos show on the dashboard, with "Taking a first look at your last 7 days: 12 of 40 signals" while it runs, and a waiting note instead of "All clear" before it starts.
- Nothing is sent, nothing is prepared and nothing is done in your accounts. Turning reviews on stays your choice.
- A to-do shows on the dashboard as soon as the review saves it, not when the review ends.
- Once reviews are on, a first-look to-do the review would have prepared ahead gets prepared then (a draft ready, nothing sent), while you haven't acted on it yet and within the daily limit for preparing ahead.

**Retries:** a failed try comes back after 2 minutes, then 4, 8 and so on up to 30 (a rate limit waits 30 at once), and keeps coming back every 30 minutes at most. A usage limit holds it until the limit resets, with the limit shown on the dashboard.

It never starts a preview after a preview of your own or once reviews are on; `review_worker.first_look: false` turns that preview off. If reviews turn on before anything was reviewed, the quick review runs first, then it digs on. `App.first_look` still reports its waiting state while the Gateway starts, during the AI check, and until the first batch starts.

The setup page, `get_started` and To-dos share the same estimate (`first_eta_minutes`). It includes the waits before the quick review and its estimated batch time (about one second per signal, with a 30-second minimum). After a batch finishes, it uses this Machine's recent finished batches. Regular reviews take the rest of the backlog after the first look.

### Setup and activity counts

- **Activity counts:** a hosted Machine's health report also carries plain counts per local day for the last 7 days (`activity_report`, activity.py): to-dos shown and opened on the dashboard, Do it, Send, emails and messages the outbox sent, Mark done, Not needed, snoozed, chat messages, page loads and active hours. Numbers only, never a title, name, address or subject. The control plane keeps them to see how new owners keep using The Machine after setup. With them, `work`: per background job, how many runs finished well, failed, and failed on the sign-in or a missing model in the last 24 hours, and how often a job that keeps no runs logged "no model now" (`machine/work_report.py`); counts only, for the control plane's daily check. And `owner`: two dates, each a UTC hour (activity.py `owner_dates`): `last_used_at`, the owner's latest use (the dashboard on screen in a browser or the phone or desktop app, a to-do opened, a press on any surface, a message in their own chat on Telegram or the web, a draft edited, or a call from one of their connected AIs), and `last_todo_handled_at`, their latest Do it, Send, Mark done, Not needed or snooze (also through a connected AI) or their own edit of a draft on the dashboard. Dates only, never which to-do or what it said. The control plane uses them to see who stopped using The Machine.
- **Dashboard speed:** with those counts, `load` says how fast the dashboard opened (load_speed.py): per local day and kind, the count, median and p90 of two times from the start of the page, until the first drawing of To-dos was on screen and until the whole page was drawn and answers taps. A kind is phone or desktop, the installed app or a browser, warm (drawn from the device's kept copy) or cold (it waited for the Machine), and the Machine's version (its release, else its commit). The page marks both times (`tm-warm` or `tm-cold`, `tm-tap`) and sends them once it is quiet, a few loads in one request (dashboard/shell-speed.js); the Machine keeps only a histogram per day and kind, 8 days. No address, to-do count or user agent. A self-hosted Machine keeps it to itself.
- **Time to the first to-do:** the service keeps when each setup step first happened: each source's first page and whole first import, each first-look pass with its status, reason and to-do count, the first to-do shown on the dashboard, the first to-do you approved, sent, marked done or dismissed, the first to-do whose preparation finished with a result or draft, and the first action the provider confirmed went through (an email accepted, a calendar event made, a confirmed final step), with its kind. Timestamps, counts and codes only, never content. A hosted Machine reports them to its setup page, which shows about how many minutes until the first to-dos.
- A new hosted Machine turns reviews on by itself once mail and a calendar are connected and its model works. Turned off on the setup page, they stay off.

### Your own instructions, USER.md and overlays

`AGENTS.md` (reviews) and `PREPARATION.md` (Do it runs) are neutral templates about *how* the assistant works. Put *who you are* in `USER.md` in your OpenClaw workspace: your name, companies and their accounts, important people, tone of voice for emails, which tools you use and standing preferences. Review and preparation turns get it in their context.

If you want different house rules, edit your checkout's `AGENTS.md`/`PREPARATION.md` (keep `PREPARATION.md` under 30,000 characters; the plugin truncates beyond that, and a test checks it).

#### Drafting USER.md from your messages

You don't have to write it all yourself. `assistant profile` has your agent read your own recent messages once:

- sent email (counting double), and your own Slack, WhatsApp, LinkedIn and X messages;
- without quoted history, media placeholders, reactions, automated mail or more than two copies of one template;
- plus who you work with most and which senders you never answer.

In one isolated turn (`agent:main:assistant-review-profile-<run>`, no messages, no file changes) it drafts your role, languages, your voice per channel (email reads nothing like WhatsApp: length, tone, greeting and sign-off for each), a few phrases that sound like you, what matters and what to leave alone. Confidential matters (deals, fundraising, legal, health, money, family) stay out.

Right after, a second turn reads the first and latest messages with up to 15 of your closest people and, where they show it, notes in the Graph what each is to you ("cofounder", "accountant", "customer at Globex"). The terminal lists them, and you can change them in the dashboard's Graph tab. `assistant roles` runs only that second step.

**Saving it:**

- You see the draft in the terminal. Only on yes does it go into `USER.md`, as its own `## Observed from my messages` section.
- It replaces the empty starter lines it covers and leaves everything you wrote alone. Run it again later and it replaces only that section. Delete the section's marker line once you've edited it, and later runs leave it alone too.
- OpenClaw chat sessions load the first 4,000 characters of `USER.md`, so the draft is written for the room your file has left. What still doesn't fit is left out, least useful first, and listed (`--all` keeps it anyway).

**Without the guided setup** (a hosted Machine, for example) there is no terminal to say yes in. Once reviews are on and `USER.md` still doesn't say how you write, the service starts this draft by itself (up to three tries, six hours apart, while too few of your own messages are in) and adds it as that same marked section, then names your closest people. Edit or delete it like any other; `first_profile: false` in the config turns this off.

## Operations

- **Service:** `assistant service status`, `restart`, `stop`, `start` and `logs` (`-n 200`, `-f`), on Linux (systemd: `systemctl --user status personal-assistant.service`, `journalctl --user -u personal-assistant.service`) and macOS (launchd: `computer.themachine.assistant`, log in `~/Library/Logs/TheMachine`). On Linux, enable lingering (`loginctl enable-linger $USER`) to start at boot.
- **Hosted service memory:** a 4 GB hosted Machine caps the service at 900 MB. OpenClaw commands, Graph rebuilds, and
  Shared Graph collects share one slot per 4 GB of host memory (up to four). Commands the owner is waiting for go
  first. Background work skips a busy round without doing the same work in the server. The Graph worker retries in
  five seconds; Shared Graph tries on its next round. On Linux, these children raise their OOM score when they start
  so the kernel prefers to stop them before the server if the ceiling is reached.
- **Preparation start timing:** each preparation start leaves one `preparation start timing` line in the service log: whether it was a chat message or a full start, the seconds spent putting its message together (`build`) and in the runner's call to the Gateway (`runner`), and the slowest parts of the message by name (`parts=related:2.1,facts:0.8`). Part names and seconds only, never text.
- **Provider interruptions:** `provider_overloaded` and `provider_error` are fixed failure codes for both reviews and preparations. The pinned Gateway can report only `error: "failed"` with the provider failure in its terminal reply; the runner classifies it without retaining the reply. A preparation wait survives service restarts, with one recovering to-do admitted per worker tick within the existing concurrency limit.
- **Slow requests:** a dashboard or API request that takes over 5 seconds leaves a `slow request` line in the service log: its path (no query), action name, wall time, thread CPU time, and time spent getting (`db_wait`) and holding (`db_held`) a database connection. For dashboard requests `owner_check` includes the peer lookup. For status, `status_cache` includes checking or building the snapshot (`status_mark`, `status_wait`, `status_build`), `status_live` is the live data, and `status_view` and `status_response` cover the extra dashboard fields and sending the answer. These phases can overlap with database time. The log never includes message content, arguments or answers.
- **Database upkeep:** the service keeps one idle SQLite connection open between steps, without a transaction. Writer connections still checkpoint passively through SQLite's automatic checkpoint, and upkeep empties the log file (`events.sqlite-wal`) every ten minutes, so deleted text doesn't stay readable there. Stop the service before replacing the database file; the next start opens the replacement after migrations and message protection.
- **Slow database writes:** a write transaction held for over 2 seconds, a background step's or a request's, logs `slow database write` with the calling function, thread name, wall time, and thread CPU time. Timing starts after an explicit write lock is acquired, or after the first implicit write returns. One line per caller per 10 minutes; the next warning includes the number suppressed since the previous one. No SQL, arguments, or record identifiers are logged.
- **Review lock waits:** claiming, finishing, and recording a review failure make one extra attempt to acquire the write lock after a busy timeout. The extra wait is at most 5 seconds. The review transaction and any earlier checks are not replayed.
- **Background database work:** delivery, promises, bounce checks, and routines look for due work before taking the writer lock. They recheck the selected records before changing them. A cursor advance is itself a write and commits with the records from that pass. An idle pass with initialized cursors does not need the writer lock.
- **Browser sign-ins:** the service log shows the known site (or `other`), the step's result, and which kinds of fields are next. A watch logs a change rather than every check. A LinkedIn or X setup logs how it ended, with an error code when it fails. These lines never include addresses, page text, or what the owner typed.
- **Status polls:** a warm dashboard poll serves the last snapshot while a background refresh checks for changes. If an owner action or configuration change made that snapshot stale, the poll checks for a fresh one. A periodic page presence ping does not count as an owner action.
- **Asking for help:** `assistant support-bundle` saves versions, `assistant doctor`, the service status and logs and the Gateway's warnings in one file, with keys, tokens, passwords and addresses taken out. Inside WSL it lands on your Windows Desktop.
- **Plugin:** after editing `openclaw-plugin/`, run `openclaw plugins reload personal-assistant-bridge --wait`; no Gateway restart needed.
- **Run status checks:** while the service runs, the status checks on a running review or preparation go through one long-lived Node helper (`preparation-status-service.mjs`, `machine/run_status.py`) instead of a new Node process per check. It answers with the same receipt as `preparation-run.mjs`, which still does every start and stop. When the helper is gone, hangs or can't reach the Gateway, that check goes through `preparation-run.mjs` as before, and a helper that program contradicts is replaced. A check still gets 30 seconds in all: the helper 10 at most (it answers in about 0.05 s), and a hung one is stopped at once so the program gets the rest. It runs with a small Node heap, which keeps it at about 230 MB, and stops after 2 idle minutes, after 30 minutes, over 250 MB, or when OpenClaw is updated. After 3 failures in a row it rests for 10 minutes; a planned stop is no failure, and one helper failing counts once however many checks it held (`status helper` lines in the service log). `"status_service": false` in config.json turns it off.
- **One collector only:** don't run `assistant.py sync-once` while the service runs. Stop the service before manual syncs or migrations and resume from the existing checkpoints. Never reset a checkpoint to get past throttling.
- **Not set up, not installed:** a source nobody signed in to yet (a new install starts before its first sign-in) shows `<service>:not_set_up`. It's looked at again every 30 seconds and never counts as a failed sync. One whose program isn't where the service looks (`gog`, `gh`, `wacli`, Node.js) shows `<service>:not_installed`, with the command that fixes it on its card. The service's PATH isn't your shell's: `assistant connect <source>` keeps where `gog`, `gh` and `wacli` are in `config.json` (`./install.sh` does for `gog` and `wacli`), also after one moved.
- **Google sign-in expired:** a Gmail or Calendar source whose stored sign-in Google revoked shows `google_signin_expired_run_gog_auth_add` and retries hourly. Press **Reconnect** on its connection (it asks Google for the same access again), or run the command it shows under **Or use a terminal**; the next retry picks it up.
- **Backups:** use the built-in backup (Settings, General, Export, Backup, or `assistant backup setup`; [Configuration](configuration.md#backup)). It takes a nightly restic snapshot and restores with the recovery key alone; it is off until set up. A full export also works, by hand (`assistant export --keys`, [Moving to another computer](#moving-to-another-computer)): `assistant import` restores it on a fresh install, and `tests/test_export_restore.py` proves that on every change. For a copy of the database by hand, use SQLite's backup API (`sqlite3 events.sqlite ".backup copy.sqlite"`); never copy the live file without its WAL. Keep `message-content.key` (next to the database) with it: message contents are encrypted and only that key opens them. With the key in your keyring (`assistant message-key status`), back up the keyring instead, or move the key back with `assistant message-key to-file` first.
- **Rollback:** disable a source by removing its account from `config.json`; disable reviews with `review_worker.enabled: false`; stop delivery with `delivery_enabled: false`; disable the plugin with `openclaw plugins disable personal-assistant-bridge`. Keep the database.

### Retention and local copies

Once a day at a quiet hour (03:00 to 06:00 in your `timezone`, or at the first chance after three days without a run) the service cleans up:

- sync history older than 30 days (per source and day, the number of syncs, failures and signals stays in `sync_daily`;
  which periods each account was read stays in its [coverage spans](intelligence.md#coverage-spans), which have no timer);
- with `keep_experience` off only (it is on by default, and then they stay until you delete what they are about, at
  every security level, Careful too): the tool calls of preparations older than 90 days (not those of a to-do
  that is still open or a run that hasn't ended); what a profile run read, 90 days after it ended; the
  log of what prompts read of memory after 60 days; The Machine's own record of runs (`own_transcript`: runs,
  attempts, inputs and turns) 60 days after a run started. The first pass's verdicts follow the same rule, with
  30 days, at each review ([configuration](configuration.md#top-level-keys)). Deleting what they are about means
  Delete permanently, a Work Fleet removal or an exclusion: each takes the tool calls and run evidence tied to the
  messages it removes, and the rows whose text quotes one of them; other rows stay ([how rows are
  tied](intelligence.md)).
- a run in that record with no ending after two days reads `unknown` from then on, never `running`.
- a connected AI's activity detail and Graph changes' Undo after 90 days; its content-free
  [ledger](ai-connections.md#the-ledger) lines stay.

What is kept for good takes less room as it ages (`compact_experience`, on by default). With message contents
protected, tool calls older than 90 days on a closed to-do are compressed before they are sealed, and the inputs of a
run older than 90 days are packed into one row. Nothing is lost: every reader, delete and export reads both forms. It
runs after the nightly pass, outside 01:30 to 03:30, at most 5,000 tool calls and 2,000 runs a night, in small steps,
and only 7 days after the first night it could. The nightly report has a `compaction` entry. Turned off, each night
undoes it in the same steps; `python3 retention.py expand` undoes it all at once (run it before going back to a
version from before compaction).

What is kept for good holds no secrets: as a tool call or a run's reading is stored, keys, tokens, passwords, one-time
codes and the signature of temporary signed links are replaced (`journal_scrub`, on by default; `journal_scrub.py`).
Rows stored before are left as they are. `assistant journal-scan` counts how many of them hold one of each kind, read-only:
it changes and deletes nothing.

Then it gives the free space back to the disk: once with a `VACUUM` (when no review, preparation or profile run is going on), which also turns on incremental vacuuming, and after that each night with `PRAGMA incremental_vacuum` in small steps. Deletes go in small batches, so the service keeps working. `retention_runs` holds what each run did, and the service log has a `retention` line.

The same run rotates copies of the database next to it: `events.sqlite.bak-*` and similar (`.backup`, `.before-`, dated `.pre-`, and database files with `-before-` or `-pre-` in their name, such as `events-before-port-20261116.sqlite`), and SQLite files in any folder next to it with `backup` in its name (`backups/`, `backups-manual/`, `repair-backups/`, …). An export leaves the same copies out (`machine/export/inventory.py`, `COPY_NAME`).

- A copy made before a change (`before` or `pre` in its name or its folder's: `events-before-release-…`, `events.sqlite.pre-fix-…`, `before-port-…/`): the newest 3 of each database and of `config.json` stay, whatever their age. The others go.
- Every other copy from the last 7 days stays. From 7 to 30 days old, the newest copy of each database per day. Older ones go, with their `-wal` and `-shm`.
- Only database copies and `config.json` copies made before a change are removed, never notes or other files beside them. `work-removal-backups/` keeps its own 7-day rule, and message protection's own copy is left alone.
- A script that makes a copy before it changes something can rotate right after: `python3 retention.py rotate-backups --data-dir ~/.local/share/personal-assistant` (`--dry-run --list` shows what would go). For a folder of its own, pass that folder: its subfolders with `backup` in their name rotate the same way.

The same run clears the work folders of Claude Code and Codex jobs nothing needs any more ([agents.md](agents.md#the-job)).
- `python3 retention.py run` runs the whole nightly pass now.

Every table has a retention class in `machine/export/inventory.py` (`RETENTION`): `keep` (the default: what was seen,
said, decided and done), `regenerable` (indexes and caches built again from kept rows), `operational` (queues,
codes, health and counters) or `ephemeral` (phone notification lines). Only operational and ephemeral rows and
regenerable caches go by a clock; a kept table only after a period you set. A test checks each time limit in the code
against these classes.

### Schema version

The database says which schema it is at: `PRAGMA user_version`, with a `schema_migrations` row per step that brought
it there (when, and what it did). It is set at start-up, after every table is made, and goes up when a release adds,
renames or drops a table (`machine/store/schema_version.py`). A database from a newer release keeps its number after
a rollback; nothing is undone. An export's manifest carries it. Version 1 also drops `network_sent`, a table no code
has used since October 2026, when it is empty. Version 6 adds six side tables with the ids that six columns keep as a
JSON list ([Ids in a list, as rows](intelligence.md#ids-in-a-list-as-rows)) and fills them from the lists at the first
start, in chunks: about 2 seconds for a year of use and 25 for ten on two cores, once. Version 16 points the links of
Salesflare emails and meetings stored before at the account's feed instead of its info page, which is broken on
desktop; the messages themselves don't change and are not reviewed again. Version 24 adds the `signal_receipts`
table to the Signal mirror. The mirror creates it empty; existing messages don't change.

### Moving to another computer

`assistant export` writes one encrypted archive with everything The Machine knows and has done ([docs/moving.md](moving.md) lists it part by part):

- the databases: messages from every source, to-dos with their history and events, drafts and sends with their undo history, decisions, promises, the Graph (people, organizations, projects), memories, learned preferences, skills and agent jobs, copied with SQLite's backup API so the service can keep running;
- the data folder's files: attachments, photos, agent job folders, `config.json` and connectors you built yourself;
- your OpenClaw workspace (`AGENTS.md`, `USER.md`, memory notes), OpenClaw's conversations, scheduled jobs and the photos in chats, the agent jobs' Claude Code and Codex transcripts, and who may talk to your Telegram bot;
- `manifest.json`: every part with its counts and checksums, and what could not come along and why.

**Encryption:** the archive is always a `.tar.gz.enc`, encrypted and authenticated with AES-256-GCM and PBKDF2
([format details](moving.md#archive-encryption)).

- If you don't pick a passphrase, it gets a 36-character export code in nine groups of four. Save it: the import asks for it.
- Keys and tokens only come along with `--keys`, encrypted with a passphrase you pick. Never by default: without them, OpenClaw's sign-in tables are emptied in the copy too. A file counts as a key by its name (`.env` and `.env.local` but not the `.env.example` template, `id_rsa`, `.netrc`, `.aws/credentials`, `.docker/config.json`, `.kube/config`, anything ending in `.key`, `.pem`, `.sealed`, `.p12`, `.pfx`, `.ppk`, `.jks`, `.kdbx` or `.ovpn`, also behind a backup ending like `server.pem.old`), by its folder (`signal-keys/`, `keyring/`, `.ssh/`), or by what it says (a private key, a token with a provider's prefix, an `Authorization: Bearer`, a `NAME_KEY=value` line or YAML `api_key:` whose value has a digit and is no sample like `your_api_key_here`, or a token or password written out; transcripts and logs count only the first forms, so a link's `?token=`, code that names a token or a sample `POSTGRES_PASSWORD=postgres` is not a key), wherever it sits: the data folder, the workspace, OpenClaw's skills and conversations. The export lists each one it left out.
- No unencrypted archive is written. It is packed straight into the encryptor, and the database copies it needs on the way sit in a private folder next to it and are overwritten before they are removed.

**On the other computer**, install The Machine first, then `assistant import the-machine-export-<date>.tar.gz.enc`. It asks for the export code or passphrase. Older OpenSSL-encrypted, `.zip` and `.tar.gz` exports still import.

- What it unpacks sits in a private folder next to the data folder and is overwritten once placed.
- It refuses to overwrite a setup that already has sources unless you pass `--force`, which keeps a copy of the current data folder first (private; a message key kept in memory stays out of it).
- A file you already have there (say `USER.md`) is kept, with the imported one next to it as `.from-export`. A Telegram chats store kept that way is listed to connect again.
- It checks every file against the manifest's checksums before it replaces anything.
- Nothing goes out by itself: sends that were waiting are held (their to-dos show Send again), agent jobs that ran stop with their work kept, and automated follow-ups are paused until you resume them.
- Nothing old comes back as new: a source read again after the move (a new Google sign-in, WhatsApp linked again) keeps what happened before the export as history, never as a to-do.
- With OpenClaw running, its conversations wait next to its databases; stop the OpenClaw Gateway and run `assistant import --finish`.
- It ends with what to connect again: your model, Google (a hosted server's Google access does not move along), and without `--keys` every source's key and the Telegram bot token.
- Your Machine's Network keys (`network-keys.json`, its identity on [The Machine Network](network.md)) move only with `--keys`. Without them the import makes a new identity, and teammates and friends see a key-change notice once.

Restart the service and check with `assistant doctor`.

The hosted version has the same export on its Account page.

### Catch-up and search guarantees

- **Email paragraph spacing:** the history worker checks saved Gmail, Outlook, IMAP and Salesflare email from before the paragraph spacing release. Shared Fleet copies are excluded. It checks the last 30 days first, then older mail in the background. It only rereads messages already saved, on connected accounts between live syncs. If the source no longer returns the message or the words differ, the saved body stays as it is. A spacing correction keeps the original review version and logs only counts.
- **GitHub:** at most five 50-item pages per run, with a frozen `since`/`before` window and a persisted next page. The completed checkpoint advances only after that window drains; events and paging state commit together. New arrivals go into the next window. Previous-page fingerprints are checked before and after a continuation; shifted pages replay that window instead of skipping older items. The five-page work budget remains, with extra read-only anchor checks.
- **Stripe:** at most ten 100-item pages per run. The fixed time window and `starting_after` cursor survive restarts and failed reads. The next window overlaps the completed second (`created[gte]`); event IDs deduplicate replays.
- **X mentions:** at most four pages per read. An unfinished `mention_catchup` retains the bottom cursor and original floor, without advancing the completed post ID. Catch-up resumes at the configured X polling interval, not an increased rate.
- **Coverage:** all three connectors retain incomplete coverage in their checkpoint while more pages wait. A successful bounded read is not a claim of complete catch-up; inspect Sync details.
- **X account switching:** the existing browser lease reserves selection, work and restoration atomically, including primary-account reads and sends. No real-Chrome focus or desktop input. Other jobs wait until cleanup releases the lease. Inventory and public-reply previews/verifications remain shared and never switch accounts.
- **Semantic freshness:** seed/candidate vectors must match their event version, model and dimensions. Changed seeds refresh on demand; stale candidates wait for backfill. Slow old requests cannot overwrite newer vectors, and an in-flight changed/deleted seed is not used. Keyword fallback and account isolation remain.

These are collection/retrieval fixes, not additional approval requirements. Normal owner-authorized work keeps its existing permissions. Regression tests use disposable databases/leases and the actual X reader JavaScript with synthetic responses; no real sends or browser connections.

**Downgrading:** do not run older collectors while `catchup` or `page.mention_catchup` is nonempty: old readers ignore that continuation. Keep the service stopped or hold the affected source until cursor-aware code is restored. Preserve the live database, receipts and owner choices; never reset a checkpoint or restore a backup over newer decisions.

### Browser reply timings

Approved sends use separate workers by channel, with LinkedIn and X sharing one browser lane. On shutdown, the
loopback server closes and idle send workers wake and stop. A send already in progress can finish if it returns
before the service manager's stop deadline. Workers leave the rest of the queue for the next start.

Each chat or email send attempt logs one `chat send job=` line. The job ID matches `action_jobs` and `action_states`. In milliseconds, `queue_ms` measures the wait after queuing, `preflight_ms` the transport's checks, and `lock_wait_ms` SQLite write admission and settlement. For Signal and Telegram, `send_ms` measures putting the message in the mirror's outbox and `mirror_wait_ms` measures waiting for the mirror's result, including pacing and the provider call. For direct sends, `send_ms` includes the provider response; wacli reports its CLI and delegation time together. `total_ms` covers queuing through settlement. The line contains no message text, recipients, credentials, or provider IDs.

The browser helper also logs its own timing. For the bundled LinkedIn reply path, `write_lock_ms` measures the browser lock, `tab_ms` includes finding or opening the reply tab, and `reused_tab=1` identifies warm samples. `evaluate_ms` includes the browser transport; `identity_ms` and `post_ms` measure the two provider calls inside it. Match the records by job ID.

## Known limitations

- **Change prompt and OpenClaw versions.** The native Telegram reply prompt (`openclaw-plugin/change-prompt.ts`) uses the Telegram extension API and a bridge for three client helpers. It resolves them from the installed build's export table, without a version pin or hardcoded content hashes, so it avoids a hardcoded build hash; compatibility still needs checking after updates. CI loads the real transport modules of 2026.11.33 and of the latest release. If a release removes or renames a helper, Change falls back to a plain prompt before sending (replies still work); an uncertain send never triggers that fallback. The Gateway SDK entry points used elsewhere (`plugin-sdk/gateway-runtime`, `system-event-runtime`, `plugin-entry`) are public but experimental; check them when upgrading OpenClaw.
- **Background turns don't share the prompt cache yet.** Each review, preparation, profile, skills or routine run is its own OpenClaw session, and OpenClaw keys OpenAI's prompt cache per session, so the first model call of every run sends its whole stable prefix (system prompt, tools, instructions) uncached. The Gateway `agent` call takes no cache key today, and its session is never used again (it could carry an earlier turn). One-shot turns on the ChatGPT sign-in through the sign-in service already send one key per purpose on each Machine ([credential-broker.md](credential-broker.md)). Upstream: [openclaw#200002](https://github.com/openclaw/openclaw/pull/200002) (an optional `promptCacheKey` on `agent`) and, for Sign in with ChatGPT, [openclaw#192321](https://github.com/openclaw/openclaw/pull/192321). Once both ship, `preparation-run.mjs` passes one fixed key per kind of run on OpenClaw versions that accept it.
- **Telegram, dashboard push or notification email** for delivery (no SMS); the dashboard needs Tailscale (or your own reverse proxy that sets the same identity headers).
- **Gmail and Calendar need `gog`** or a token broker you run, Slack uses Sign in with Slack; Google setup invokes gog OAuth, or uses the configured broker. The app does not run a separate Google token issuer.
- **Not realtime.** Sources poll (five minutes by default; Slack can take hours on a large workspace), and reviews batch signals.
- **Android and WhatsApp are best effort**: notifications cleared during a gap are lost; WhatsApp depends on `wacli` staying synced.
- One owner per app installation. Fleet/Friends connects separate installations; it does not make one local database multi-user.

## Tests

```bash
python3 scripts/test.py
```

The runner returns nonzero if any suite fails and isolates HOME/config from your live installation. The tests are offline: they use temporary databases, a temporary OpenClaw workspace (`tests/test-env.mjs`) and stubs for the Gateway, `openclaw` and `systemctl`. `test_installer.py` runs the installer against a temporary `HOME`. `test_ux_dashboard.mjs` drives the dashboard in Chromium through the `playwright-core` that ships with OpenClaw and `/usr/bin/chromium`; point `PLAYWRIGHT_CORE` and `CHROMIUM_PATH` elsewhere if yours differ. The Node tests that load the plugin need the `openclaw` package (`OPENCLAW_PACKAGE_DIR`). `test_openclaw_compat.mjs` also loads the real SDK and installs the plugin into a disposable OpenClaw home, with no Gateway or messages.

## Update and rollback

`./install.sh` sets up a daily update for an install from git. On Linux, and on Windows inside WSL2 (install.ps1 turns systemd on there and starts the distro at sign-in), `the-machine-update.timer` runs `python3 scripts/release.py update --install` once a night; a night the computer was off or asleep runs once it is back (`Persistent=true`). On macOS the launchd agent `computer.themachine.update` (`~/Library/LaunchAgents/computer.themachine.update.plist`, log in `~/Library/Logs/TheMachine/update.log`) runs the same command at 04:00; launchd runs a night the Mac slept through when it wakes. On macOS the quiet-night bridge step below stops and starts the Gateway with `openclaw gateway stop --force` and `start` (OpenClaw refuses a stop from a non-interactive job without `--force`; the idle checks come first). It takes the newest signed release only, waits for a night when `assistant busy` exits 0, replays the Machine's own commits (merged self-fixes) on top the way hosted Machines do, then runs `./install.sh --non-interactive --unattended`. On a night with no new release it only puts in a bridge that is still waiting (step 6 of the install), unless the last release it moved to never finished installing: then it runs the whole install again, each night, until it goes through. Unattended, a bridge that changed is never swapped into the running Gateway: OpenClaw drains the plugin's work first and gives up when it does not settle within 60 seconds, which used to fail the update unit. Instead it goes in only between 00:00 and 07:00 local time (`ASSISTANT_QUIET_HOURS`, e.g. `0-7`), when `assistant busy` exits 0 and the memory index is quiet: the installer stops the Gateway's systemd unit, installs and enables the bridge while it is down, starts the unit again and checks that it loaded the bridge and lists its models; then the service restarts and the stamp is written. Outside those hours, or with work running, the bridge waits and the rest of the update goes in. A quiet night that tries and fails (the stop, the install, a Gateway that comes back without the bridge or without models, or one this install may not restart) starts the Gateway again with the bridge it had, counts the night in `plugin-waiting` and still ends well, so the unit never fails over it; the next night tries again. After 3 failed nights the owner gets one to-do, **Finish installing the last update**, which its chat can finish and which closes itself once the bridge is in. An update unit from before `--unattended` runs a newer installer with `--non-interactive` only; the installer counts that as unattended too, from its systemd cgroup. `./install.sh` by hand works as before. Own commits that no longer apply, and uncommitted changes that don't fit back on top, are set aside under `refs/machine/parked/` and the update goes on, so a Machine never stays on an old version; each comes back to the owner as a to-do ("Redo a fix the update set aside") with the commit it is kept as. Its **Redo it** starts the usual self-fix run from that commit on the new code, merged only through Merge fix; once merged, its ref under `refs/machine/parked/` is deleted. A file added on the Machine (not in git, ignored ones too) where a release brings a file of its own is moved aside first as `<name>.local-<date>`, never overwritten, and listed in `.git/machine-kept-local`. The log says what was set aside or kept (`journalctl --user -u the-machine-update`). Each run writes how it went to `.git/machine-update` (when it tried, `current`, `busy` or `failed`, the step a failed one stopped at: `fetch`, `verify`, `move`, `install` or `bridge`, when the checkout was last on the newest release, fully installed, and `install_pending` while a moved-to release's install has not gone through; `./install.sh` starts it on a first install and clears `install_pending` once it goes through). About once an hour the service reads it (`machine/update_watch.py`): a run that failed at any step but `fetch`, or a Machine not on the newest release for over 7 days for any reason (timer gone, computer off or asleep every night, work running every night, every run failing), brings the owner one to-do, **The update needs a look**, with the reason in plain words. It stays open through nights that tell nothing new (no network, work running) and closes itself once a run goes in, or when the update is turned off; a later stretch behind brings a new one. The same goes to the error reports as a signature with the step or reason only (`UpdateFailed` "update failed: install", `UpdateBehind` "update behind: missed"), at `scripts/release.py:update`, when they are on; the to-do comes also with them off. Turn it off with `"auto_update": false` in config.json and rerun `./install.sh`; that also stops the to-do. Hosted Machines get no timer: their agent updates them. The steps below are the same by hand.

1. Inspect local changes and the intended source revision. Keep custom connectors and owner overlays; never reset a dirty checkout to update it.
   Take a signed release rather than whatever main is: `python3 scripts/release.py update` moves the checkout to the newest release tag (`release-YYYYMMDD-HHMM`) whose signature checks out against `deploy/release-signers` in the code you already run, and refuses anything else ("Unsigned update refused"). Commits of its own are replayed on the release; any that do not apply are set aside under `refs/machine/parked/` (`git log refs/machine/parked/<commit>` shows one) and come back as to-dos. `python3 scripts/release.py verify [tag]` only checks. Hosted Machines do the same check before every update.
2. Wait until `assistant busy` exits 0 (nothing running: no agent job, send, confirmed step or preparation being worked on; a stopped or snoozed run doesn't count), so the restart cuts nothing off. Save a consistent SQLite backup with the backup API, plus private config/source backups. These are recovery evidence, not a reason to overwrite newer decisions.
3. Run the relevant failure-path tests with `python3 scripts/test.py`, commit the reviewed changes, then install/update through `./install.sh`.
4. Check `assistant doctor`, service health, recent source syncs and review/delivery receipts. For plugin changes use `openclaw plugins reload personal-assistant-bridge --wait`; if busy, wait instead of forcing a restart.
5. To roll back, use a reviewed revert commit and the same installer route. Keep the live database, receipts, checkpoints, prompts and newer owner input. Schema compatibility must be checked per migration; some old code cannot read a newer schema. If a send is admitted or uncertain, reconcile it before replaying anything.

**OpenClaw on a hosted Machine.** The hosting agent checks the pinned checksum, Node.js, a running backup and running turns, stops the app and Chrome, then runs the app's own `python3 -m machine.openclaw_update update` as the owner. It first closes a run an earlier update left open (`openclaw update status` shows `abandonedRun`; `openclaw update repair`), since that blocks every later update; a repair that does not close it fails the update, to try again. Then it keeps a copy of OpenClaw's package (checked to run), databases and config (`~/.local/share/openclaw-before-update`), and refuses to update without it or without the disk room to put it all back, so going back never needs npm. It runs `openclaw update --channel stable --tag <version>` with up to 45 minutes for OpenClaw itself, and always ends on one of two: the new version with a healthy Gateway (after `openclaw doctor --fix` if needed), or the old version back with its copy. `back` does the same going back on its own. It changes nothing until the kept package is staged and checked next to the live one, the Gateway is seen stopped, and each database copy carries today's sign-ins (a refresh token works only once) and passes SQLite's check; anything that fails before the first rename, a full disk too, starts the Gateway from before again. The old config gets today's model providers, their key files and the main model, so Included AI or a provider set up since keeps working. Then it swaps the files on its list in by renaming, keeps the live set aside (one set, the latest, as `<file>.after-update`), and counts it done only when the old version runs healthy on the same main model; otherwise the live set goes back exactly as it was. `doing.json` in that folder says where an update or `back` is, so `settle`, which the agent runs at its next start, finishes one the server was reset in. A release without this command keeps the OpenClaw it runs.

A running service after a reboot is not enough: verify the checkpoint resumed, missed events arrived and no duplicate message/action was made. Do not create real purchases or messages merely to test recovery.

## Releases

Hosted Machines install only signed releases, and self-hosted installs should too. A commit pushed to main reaches no one until it is released. To cut one, the release key holder runs `python3 scripts/release.py cut`: it refuses a commit without a passed full test run on it (main's CI runs every test nightly; a push to main runs only what changed since the last full run), then signs origin/main with the release key, checks the signature against `deploy/release-signers` and pushes the tag. `--commit SHA` cuts an older commit of main that passed. `--full-run` waits for a full run that is going on the commit, or starts one on our CI runner when there is none (about 12 minutes), and cuts when it passes. GitHub sometimes holds a manual run for an hour before it makes the run's jobs; while it does, `--full-run` says so and keeps waiting (up to 3 hours), and the run's `full-run/<sha>` branch stays until that run is done, so a later `--full-run` waits for that same run. The private key is never in this repository or in CI. The hosted service gives each release to its own Machines first and to everyone else a few hours later.

When `desktop/` changed since the latest GitHub release, `cut` also starts the desktop app's build of the new tag (`desktop.yml` on main). It checks the tag's signature, builds, tests and signs the app for Windows, Mac and Linux, and only then puts it on a GitHub release of that tag, marked latest: the downloads at `https://github.com/Salesflare/TheMachine/releases/latest/download/<file>` and what installed apps update from. See [desktop/README.md](../desktop/README.md#releases).

## Disable one feature

| Feature | Supported change |
|---|---|
| One source | Remove its account from `config.json`, restart the service; retain its data/checkpoint |
| Recurring reviews | `review_worker.enabled: false`, restart |
| Proactive notifications | `delivery_enabled: false`, restart; inspect retained queued sends before enabling again |
| Prepare ahead | `prepare_ahead: false`, restart. Use `prepare_ahead_top: 0` to turn off drafts started by rank alone. The log says `draft ahead started why=` (`ranked`, `dashboard`, `caught up`, `waited`, `pressing`, `opened`), `drafts ahead let go why=caught_up` and `draft ahead dropped why=` |
| Entire service | `systemctl --user stop personal-assistant.service` (disable too only if it must stay off at boot) |
| Bridge | `openclaw plugins disable personal-assistant-bridge`; existing runs may still need reconciliation |

Do not edit worker start lines or discard jobs to pause work. There is no documented global preparation-pause setting: stop the service only after inspecting active/admitted work. Source rollback never resets pairing, browser profiles, OAuth or unrelated schedules.

## Verification checklist

- [ ] Health and owner-authenticated dashboard answer on the intended origin.
- [ ] One collector only; systemd unit and user lingering match the intended boot behavior.
- [ ] Account identity, last success, failure/retry and incomplete catch-up agree.
- [ ] Signal page and checkpoint commit together; changed versions remain reviewable.
- [ ] A review saves its actual assessed IDs, not unseen/set-aside content.
- [ ] Genuine owner interaction produces one delivery and persists feedback across restart.
- [ ] Resumed writes inspect retained call details and source receipts before repeating.
- [ ] Export/import is checked on a disposable destination, never by overwriting live data.

### macOS service controls

Stop unloads the app until you start it or log in again. Disable also records launchd’s persistent disabled state. Enable clears that state before loading the app. A try-restart only restarts an app that is already running. These platform commands are regression-tested; native setup and reboot checks remain part of the macOS beta.

## Interrupted encryption and work removal

Sealed metadata is recognized by its encoded envelope, not by the word `mc1_sealed` appearing in an email. Startup also repairs ordinary metadata left in clear text by earlier versions. Attachment replacement writes and syncs a new file, renames it atomically, then scrubs the old unlinked inode; failed replacement keeps the original intact. This is best-effort overwrite, not guaranteed secure erasure on SSDs or snapshots.

Work-account removal saves a private pending-cleanup record before changing configuration. Startup completes that cleanup after interruptions, excluding accounts still configured. Do not clear `work-removal-pending.json` before it settles; it contains private account and credential-path references. The normal seven-day rollback backup remains. Preserve personal sources, shared credentials, message keys and newer owner feedback.

Broker-token rotations replace only the exact login that made the request, never a later reconnect or a removed account. The hosted agent records the exact encrypted mail handoff locally before acknowledging it; retries preserve that receipt across token rotation. These are recovery fixes, not new restrictions or approval requirements.

## Bounded catch-up and delivery receipts

- Docs examines at most 40 changed documents per round. Google page tokens and Word's pending IDs persist until the
  captured window is drained; only then does its completed checkpoint advance. Google incomplete searches are a
  visible sync failure, not claimed as complete. Existing source lookback windows still apply.
- GBrain keeps its captured pending slugs, including pages with no owner notes. Each note and the progress marker
  commit together; a restart continues with the unread pages. Capped discovery falls back to the mapped pages.
- Held notification email stays queued until a receipt. The same captured bundle uses the same delivery ID on retry.
  The control plane keeps a content hash and delivery status for 30 days, not the email body. Known rejections can
  retry; an uncertain provider send is held for reconciliation, never blindly resent. Existing seen/stale rules apply.
  A held push is dropped when no phone is subscribed, or when it still couldn't go 15 minutes after it was due; a
  handoff email that keeps failing is dropped after a day (the dashboard still shows the handoff).
- A paired computer acknowledges a Codex brief only after committing its local ticket and job. Lost responses
  redeliver the same ticket without another launch; pending local jobs are recovered on restart.
- Usage pacing applies to the selected provider, not another connected provider's quota. When no usage is reported
  under the selected provider's name, all reported windows still pace (waiting on the wrong quota is safer than none).
  These changes add no permissions or approval tiers. Error messages use a finite technical vocabulary (the words
  Python, browsers, SQLite and HTTP write errors in, the services a source names, and codes made only of those, like
  `salesflare_invalid_json`) and the other fixed codes in the source, each only as a whole (`imap_no_inbox`,
  `telegram_cache_incomplete`, `telegram_owner_missing`), with unfamiliar words removed. An HTTP status goes as words
  (`salesflare: HTTP unauthorized`, `HTTP rate limited`), since the control plane takes no 3-digit numbers. They live in
  `error_words.py`. The control plane syncs its copy when a release ships and blanks messages outside those lists.

Rollback uses a reviewed source revert, preserving SQLite and receipts. Old notification/catch-up code does not
provide these guarantees; reverting it must not discard pending entries or replay uncertain sends.
