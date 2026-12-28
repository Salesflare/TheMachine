# Sign-in service (credential broker)

The Machine's own sign-in service: the one owner of the model sign-ins on a Machine. It is **off by default**
(`"credential_broker": true` in config.json turns it on) and while it is off nothing changes: OpenClaw keeps its own
sign-ins exactly as before. Code: [machine/credentials/](../machine/credentials/__init__.py).

What it owns:

- the ChatGPT subscription sign-in (OAuth). Its refresh tokens are single-use: each refresh returns a new one and the
  old one stops working, so exactly one refresher may exist;
- API keys.

What it never handles: the Claude sign-in. Claude stays on the owner's own signed-in `claude` CLI; the service only
reports it (signed in, plan, end) from [machine/claude_signin.py](../machine/claude_signin.py).

It needs **SQLite 3.51.2 or newer** in the Python that runs it. Python writing into OpenClaw's database with an older one
(3.45.1, as in Ubuntu 24.04, also with Ubuntu's own fix) damaged that database while OpenClaw's Gateway started and was
killed. With an older one `take-over` is refused before the Gateway is stopped, nothing is ever written there, and a
service that already owns the sign-in leaves renewing it to OpenClaw. `python3 -c "import sqlite3; print(sqlite3.sqlite_version)"`
shows yours.

## Why: how sign-ins get lost today

Read from the hosted fleet's own records (error feed, ops alerts, sign-in commands; counts only):

- Every Machine that finished a ChatGPT sign-in is still signed in, the oldest for about six weeks. Repeated sign-ins
  were all same-day setup retries (two "code expired" sign-in attempts).
- The error feed holds no model sign-in failures at all, and no ops alert is about one. A lost sign-in today is
  invisible until a review fails: a visibility gap in itself.
- Claude sign-ins did lapse (a fixed end day; a failed refresh). Those stay with the `claude` CLI and are handled in
  claude_signin.py; the service only reports them.
- Gateway crashes, a third of them from memory, happen regularly. A crash during a refresh is one of the ways OpenClaw
  loses a ChatGPT sign-in (below).

So the ChatGPT risks are OpenClaw's own refresh rules (2026.11.10, its docs and code):

1. **A transient failure fences the sign-in.** A lost answer, a timeout after the request left, or a 429/5xx after
   it left: OpenClaw stops using the sign-in and asks to sign in again.
2. **A crash mid-refresh leaves its refresh marker**, never released: sign in again.
3. **Refresh only on use**, within 5 minutes of the access token's end or after a `token_expired` answer. A Machine
   that is idle or paused for long does not refresh at all.
4. **No advance alert from OpenClaw.** The Machine tells the owner once when its model check confirms a lapse. It can
   also alert from a confirmed broker revocation, without waiting for a failed model check.

## What the service does about each

- **One refresher.** Every refresh holds the vault's lock (flock) across processes; a `owner` field says who refreshes
  (`openclaw` or `broker`), and only the owner ever does. Tested with four refreshers at once: no token is used twice.
- **Never drops a token on a transient failure.** No network, a timeout, a 429/5xx or an answer it can't read: the same
  refresh token is tried again with backoff (30 s, doubling, at most 30 min, with jitter). If the first try did reach
  OpenAI, the retry gets OpenAI's "already used" and that is a real sign-out, no worse than OpenClaw's fence; if it did
  not, the sign-in survives (OpenClaw would have fenced it).
- **A crash is harmless.** The order is: mark the refresh as started (no secret), ask OpenAI, write OpenAI's answer to
  disk as it came (write-ahead, before anything parses it), then make the new pair from it, write that, serve it and hand
  it on. Every write is atomic (temp file, fsync, rename, folder fsync). A mark left by a crash is resumed with the same
  token at the next start; an answer written ahead but never applied is applied at the next start; a pair written but
  not handed on is caught up at the next start.
- **A full disk loses nothing.** When the vault can't be written, the new pair stays in memory, is served from there and
  handed on to OpenClaw (a second copy), an alert says so (`vault_write_failed`), no other refresh goes out, and at
  every tick it is merged into the vault as it is on disk then, until the vault takes it. A move made meanwhile (a
  hand-back by another process, also one followed by a new take-over: the vault counts finished moves) wins: memory's
  copy is dropped (`unsaved_dropped`), never written over the move.
- **An unknown expiry is no error.** An access token that does not say when it ends (no `exp`) gets OpenAI's
  `expires_in`, else counts as ending in two days, so it is refreshed early.
- **The refresher never stops on an error.** Any error in a tick is said (redacted), alerted (`broker_error`) and tried
  again a minute later. `serve` ends only on SIGTERM (exit 0); a thread that died, or a second `serve` while one already
  answers, is exit 1 with a line saying why, so systemd starts it again and nothing ends quietly.
- **OpenClaw's own refresh is taken, never a sign-out.** Before every refresh, and before reading OpenAI's "already
  used" as a sign-out, the service looks at OpenClaw's store. A pair there it never had, issued later than its own
  (the access token's `iat`, else a later known end), means OpenClaw refreshed itself (the service was stopped, or its
  copy ran out): the service takes that pair and refreshes on from it (`openclaw_refreshed`). An older pair (a store
  restored from a backup) is never taken. A pair whose age can't be told (an opaque token without an end) is tried
  first, before the service's own token, which it may have spent. When OpenAI says the token was already used,
  OpenClaw's store is looked at again first, and only then is the token before it tried, once, before anything counts
  as signed out.
- **Refreshed ahead of time**: half way through the access token's life, at the latest two days before its end, and an
  idle sign-in at least every 7 days, so its refresh token never lapses unused.
- **The server's clock**, from the Date header of each answer, corrects a wrong local clock.
- **Real revocation only from OpenAI's own words** (`invalid_grant`, `invalid_refresh_token`, `refresh_token_reused`, `refresh_token_expired`,
  `refresh_token_invalidated`, `token_revoked`, `access_denied`, a 401): the service stops trying, keeps the old token
  as evidence (never sent again), shows "ChatGPT is signed out. Sign in again in Settings, AI." in its status, and
  raises an alert. Five and twenty failures in a row raise an alert too.
- **Scope**: the refresh request carries no `scope` (the grant keeps exactly what it was given) and the client id the
  grant was issued to.

## Faster

Credentials come from memory over a local Unix socket, on a connection the caller keeps open. No disk read, no CLI
start and no refresh on the caller's path: the refresh runs on its own thread, ahead of time.

## What it protects against

- **Sealed at rest**: one JSON document sealed with message_seal (SHAKE256 keystream, BLAKE2b MAC, stdlib only). The key
  is in the OS keyring (Secret Service, never prompting) where there is one, else a 0600 file of the service user
  outside the vault's folder (`~/.local/share/the-machine/credential-broker.key`; the vault is under `~/.local/state`).
  A changed file never opens, and no older copy of the vault is kept. The vault refuses links, files of another
  account, and modes other accounts can read. A locked keyring is waited for with a clear status line, never prompted.
- **What that buys**: other accounts on the computer can't read it, and a copy of the vault folder alone (a backup, an
  export, a disk image of that folder) does not open without the key. Exports leave out both the vault and the key
  file. **What it does not**: a process running as the same account can read the key file or ask the keyring as the
  service does. OpenClaw's own store is plain SQLite readable by that same account, so against same-account processes
  the two are alike.
- **Never logged**: refresh errors are codes; every message that could hold a value goes through `redact` (every value
  the service holds, then support.scrub); the socket answers with codes only; status.json holds no value.
- **Callers**: the socket sits in a 0700 folder of the account's private runtime folder, is 0600, and checks the peer is
  the same account (SO_PEERCRED). Each caller has its own token (only its hash is kept) and the credentials it may read.
- **Audit**: every read is a line in `audit.log`: when, which caller, which credential, served or refused. Never a value.

## How OpenClaw gets its credentials

OpenClaw 2026.11.10 has two supported ways to take a credential from outside, and neither fits a ChatGPT sign-in:

- **SecretRefs** (env, file, exec) are for static credentials only. OpenClaw refuses a SecretRef on an OAuth profile
  (its "OAuth SecretRef Policy Guard"), because refreshes rotate the tokens. They do fit API keys:
  `python3 -m machine.credentials exec-resolver --token-file PATH` speaks OpenClaw's exec provider protocol and gives
  API keys only (never the ChatGPT sign-in). Pointing OpenClaw's key profiles at it is a later step; until then OpenClaw
  keeps its own copy of each key (static keys have no refresh to collide).
- **External auth profiles** (`resolveExternalAuthProfiles`) work only for a provider the plugin itself owns, not
  OpenClaw's bundled `openai` provider. A provider of our own for the ChatGPT route would make it possible: a later step.

So for the ChatGPT sign-in **the service writes OpenClaw's own auth store** in its SQLite database, found from
`openclaw_state` as onboarding finds it. From OpenClaw 2026.11.10 the shared store is the `authProfiles.store` row of
its `config_machine_state` table; before that, and for an agent's own store, it is the `auth_profile_store` table. Both
are read and written (`CELLS` in machine/credentials/openclaw_side.py). OpenClaw may keep an older ChatGPT sign-in next
to the one in use (a second setup); then the one openclaw.json's `auth.profiles` names moves, the other stays OpenClaw's
own, and two named, or none, means no move. A drift guard has the installed OpenClaw write its store and read back the
service's write (fake keys; it fails in CI, which installs OpenClaw, when the store moves again). The write happens only while OpenClaw's Gateway is positively
stopped (every Gateway unit, found as onboarding finds them, says inactive or failed; a check that fails, times out or
says anything else means no write), as one transaction and a compare-and-swap: the profile
changes only while it still holds the refresh token the service expects, and only its token fields change. OpenClaw
never refreshes on its own: it would only within 5 minutes of the access token's end, and the service hands it a fresh
pair days before that.

## A quiet moment, never during a run

Each pause of OpenClaw is a Gateway stop of a few seconds. It may happen at any time of day, but never while work runs
on OpenClaw: a to-do run, a review or a chat turn would be cut off. Right before every pause the service asks
[quiet.py](../machine/credentials/quiet.py), and a busy answer means no stop at all:

- the app's own work: `assistant busy` (agent jobs, sends, confirmed steps, preparations, background runs), the same check the update
  and port scripts use before a restart;
- a review of new signals that runs (`review_runs`);
- OpenClaw's own turns, read-only from its shared database: a session that changed in the last 5 minutes (the owner's
  chat on Telegram or the dashboard), or a task run not ended that moved in the last 30 minutes.

A check that fails or times out counts as busy, and so does an OpenClaw folder the service can't find
(`OPENCLAW_STATE_DIR` is set in the unit). Leftover rows of a process that died stop counting after 30 minutes (a task
run), two hours (a review) or three hours (the app's sends, steps and preparations, by their last update), so nothing
holds the service back for good. An agent job counts for as long as its worker's heartbeat does (a turn may run six
hours), never by its row's age. The app's check runs first, as it is the slow one; OpenClaw's own is read last, right
before the stop, and the Gateway's state is read again just before it: one someone else stopped meanwhile is left
stopped.

So the stops are few and short: a rotation goes out early (half way through the access token's life), at the first
quiet moment, and waits 10 minutes between looks while work runs. Only an access token that would end within a day is
renewed while work runs; its copy for OpenClaw then waits for a quiet moment, and `openclaw_behind` alerts after six
hours of waiting. That wait has an end: OpenClaw refreshes its copy itself five minutes before the copy's access token
ends, with a refresh token the service already used, which would sign the owner out. So when OpenClaw's copy ends
within 30 minutes, the run under way gets up to 10 more minutes to finish (a look every 15 seconds), then OpenClaw is
paused anyway for the few seconds the write takes, and ops hears of it (`openclaw_paused_busy`).
`credential_broker_window` (`HH:MM-HH:MM`, empty by default) can still limit renewals to some hours.

A Gateway someone else stopped (the owner, an update) is left as it is: its store is written while it is stopped and
the service never starts it. One that is neither running nor stopped (starting, stopping) is not touched at all. After
its own pause the service starts the Gateway again and checks that the start worked; a failed start is tried three
times, the file that says OpenClaw is paused stays, every tick tries again, and ops hears of it once
(`openclaw_not_started`).

## Moving over, and back

Both moves are one command each, safe to run again, and rolled back on any failure. In both directions OpenClaw's store
holds a valid pair the whole time, so no failure leaves anyone signed out.

- `python3 -m machine.credentials take-over` (flag on): marks the move, pauses OpenClaw, reads its ChatGPT sign-in and
  API keys, stores them, resumes OpenClaw, proves the service's own copy with one tiny model call on the ChatGPT route
  (the Codex responses endpoint, the model the app runs there per models.py, its own access token), checks OpenClaw answers on that route too
  (model_check.probe on the ChatGPT model, never the main model), then makes the service the owner. OpenClaw's store is
  left as it was: its pair stays valid as the copy a move back starts from.
- While the service owns the sign-in, OpenClaw's copy follows every rotation (pause, write, resume), so a move back never
  starts from a used single-use token.
- `python3 -m machine.credentials hand-back` (works with the flag off too, so a move back is always possible): marks the
  move (from then on the service refreshes nothing; a refresh already running finishes first, and its pair is the one
  handed back), pauses OpenClaw, writes the newest pair into its store, reads it back, resumes it, checks it answers,
  then makes OpenClaw the owner and the service forgets the sign-in, so it can never refresh it again.

After every start of the Gateway (a move, a rollback, a copy handed on), nothing of OpenClaw's runs until it accepts
connections on its port (the Gateway unit's `--port`, else `OPENCLAW_GATEWAY_PORT` in that unit's environment or the
app's, else `gateway.port` in openclaw.json, else 18789: [machine/openclaw_gateway.py](../machine/openclaw_gateway.py)), for up to 90
seconds, and a check that finds it still starting (refused, "unavailable during gateway startup") is asked again within
that time. A started Gateway binds its port about 15 seconds in and holds no lock before that: an `openclaw` command run
meanwhile takes OpenClaw's database for its startup cleanup ("sqlite-maintenance"), and the starting Gateway exits on
"offline maintenance". That rolled back the first take-over on a real Machine. The app's own `openclaw` commands keep
out of any Gateway start the same way, whoever started it: the model-status poll skips that round, and a model turn
through the CLI (Help's fallback, the model check) waits for the Gateway, up to 90 seconds within the turn's own time.

Both moves wait for a quiet moment (above): up to 15 minutes by default (`--wait SECONDS`), trying every 15 seconds, and
end with exit 1 and nothing changed if work kept running. `--now` pauses OpenClaw anyway, for the owner who knows nothing
runs.

Any failure of any kind during a move (an unreadable store, a database error, a command that times out, a token it
can't read) rolls it back, and OpenClaw is resumed whatever happened. A crash mid-move leaves the mark, and a file that
says OpenClaw was paused: the next run of either command, every start of the service, and every tick of a running
service when the move's process is gone, roll it back and resume OpenClaw; the command can simply be run again. Each
move and its outcome is kept in the vault's events (no secrets).

## Measurements

On the development desktop under load (8 cores, load 12 to 19), fake tokens and a fake OAuth server with single-use
refresh tokens (the one in tests/test_credential_broker.py).

| | Sign-in service | OpenClaw |
|---|---|---|
| A credential, connection kept open | 0.17 ms median, 3.9 ms p99 | reads its store in-process: 0.14 ms median, 7.8 ms p99 |
| A credential, new connection | 2.4 ms median, 14.5 ms p99 | a CLI call for its auth status: about 10 s |
| A credential while a refresh is running (token endpoint taking 2 s) | 0.20 ms median, 4.8 ms p99, 19 ms worst of 3564 | the model call waits for the refresh (one token round trip, or the fence) |
| Survives 200 refreshes (about three years) with injected faults | 18 of 40 runs; first loss at refresh 59 (median) | 0 of 40 runs; first loss at refresh 19 (median) |
| Memory | 27 MB (Python, socket and refresher) | the Gateway is 204 MB; the service adds 27 MB |

The faults per refresh: no network before sending 4%, a 503 3%, an answer lost after OpenAI rotated 0.5%, a crash
mid-refresh 0.2%. The service loses a sign-in only to the lost answer after rotation, which nobody can save (OpenAI
spent the old token and the new one never arrived); OpenClaw loses it to the 503s and the crashes as well. The rates are
made up to compare the two policies, not measured on the fleet, which has seen no ChatGPT sign-out so far.

## The unit

`install.sh` writes `the-machine-credentials.service` (systemd user unit) on every Machine, hosted ones too, and enables
it: `python3 <checkout>/machine/credentials/__main__.py serve`, `Restart=on-failure`, ordered before
`openclaw-gateway.service`. With the flag off, `serve` ends at once with exit 0, so the unit stays quietly inactive;
with the flag on, install.sh starts it. It names its file by path, so an update restarts it with the rest of the
Machine's units (service.machine_units). A restart never pauses OpenClaw by itself: at its start the service only
resumes a Gateway its own earlier pause left stopped, and takes a pair OpenClaw refreshed meanwhile. A copy that is
behind is handed on at the next quiet moment, like any other. Not on launchd yet.

## Callers

Nothing in the app asks it for the ChatGPT sign-in today. One-shot turns used to, and then called OpenAI with OpenClaw's
request, name and instructions. That is gone: The Machine makes no call under another app's name. Their turns on the ChatGPT
sign-in go OpenClaw's way, or over [our own sign-in](#our-own-sign-in) where the owner has one.

## Our own sign-in

OpenAI's official **Sign in with ChatGPT** for open-source apps lets an app use the person's own ChatGPT plan, under its
own name and with its own tokens. [machine/credentials/own_chatgpt.py](../machine/credentials/own_chatgpt.py) is that
sign-in for The Machine. It stands beside OpenClaw's own ChatGPT sign-in: it never reads, changes or pauses it, and it
needs neither the service above nor a take-over.

- **Paid plans only.** OpenAI lets Go, Plus, Pro and Business use it (learn.chatgpt.com/docs/sign-in-with-chatgpt). Its page lets someone on the free plan
  say yes and then turns the code down (`invalid_grant`, seen on 2026-12-25). So a Machine whose ChatGPT plan is known to be free offers nothing and
  stays as it is; where the plan isn't known, the page says so before the press. Turned down: Settings, Model says why, and the card doesn't come back. The next try
  uses the client id that one got, once, so OpenAI's own page explains it ("You can't continue with this workspace and plan").
- **Offered on every other Machine, never forced.** Nothing changes until the person presses the button and says yes on OpenAI's page.
  `"chatgpt_own_sign_in": false` takes it away on one Machine, `"chatgpt_own_hosted": false` on a hosted one. The hosting
  service can say that to one Machine or to all of them. The tokens stay on that Machine, a hosted one's own server included.
- **Taking over from OpenClaw**: someone whose Machine works on their ChatGPT plan through OpenClaw gets a card at the top of
  To-dos, and the same words in Settings, Model. **Later** hides it for a week, three times; it also comes back when a sign-in stops working.
  OpenClaw stays until the new sign-in has answered a short question, on each model the Machine works with, and may be used for all the work. A model
  the plan doesn't have is named in Settings, Model: choose another there. OpenClaw also stays where family asked this Machine something in the last 90 days: OpenAI's terms leave
  what someone else asks out of this sign-in, so those answers would come without a draft. Then a hosted Machine
  that its hosting service moves (`chatgpt_own_moves`) stops OpenClaw at a quiet moment, as far as nothing else there needs it. If the
  sign-in ends later, OpenClaw comes back by itself and the card says so. Where the owner connected an AI while OpenClaw was off (`ai_settings`), it stays off. Before it stops, one Do it or review must also have finished on the new sign-in;
  until then a to-do or review that got no answer there goes on in OpenClaw. OpenClaw's own sign-in is never touched, so going back is one step.
- **When a sign-in fails**, wherever it does, nothing of it is used and Settings, Model says what happened in one sentence, also after a restart in between. The card on To-dos says it too when a restart cut it off, until they sign in or start again.
  The app keeps the step and a fixed code of the last failure (never an address, a token or anything OpenAI wrote) for its hosting service's alerts. On a computer of your own nothing is stopped for you: once nothing there needs OpenClaw,
  Settings, Model names the command, `assistant openclaw off`.
- **Signing in**: **Sign in with ChatGPT** on that card, the button in Settings, Model, or `python3 -m machine.credentials chatgpt-sign-in`, opens OpenAI's page in the browser of this computer.
  The person signs in there, and accepts OpenAI's terms there, themselves. The first sign-in registers The Machine for
  that account and brings back a client id, used again at every later sign-in. `--another` starts with another account.
  While a sign-in works, a new one is tried with one short question first; if that isn't answered, the one before stays, and only
  a new one that passed ends the one before at OpenAI.
  The answer comes back to `http://127.0.0.1:<port>/auth/callback`, so the browser has to run on the same computer.
  From another device (`away`) it is that device's own `127.0.0.1`: The Machine's desktop app (`desktop/src/chatgpt.rs`) or phone app (`SignInAnswer`) listens there
  from the moment OpenAI's address leaves for the browser, 10 minutes at most, for the one answer with the state of that address, and hands it to the dashboard
  that started it. In a browser without the app the owner pastes the address.
  The hosting service's setup page does the same on a Machine without OpenClaw (`chatgpt-sign-in --background --link --use`): the address pasted there goes to this
  command's own listener on the Machine, and the Machine works with ChatGPT once it answered. That address, with the one-time code, passes through the hosting service to
  the Machine. The code alone is worth nothing: the PKCE verifier it needs never leaves the Machine, the tokens don't either, and nothing of it is logged.
- **Checked** before anything is kept: the attempt's own state and PKCE verifier, and the ID token's signature against
  OpenAI's published keys, its issuer, audience, end and nonce. A sign-in for another account than before is refused.
  Canceled, or signed out, before that is done: nothing is kept. The signature is checked
  by Node.js, which The Machine runs on anyway, so nothing more has to be installed.
- **Two choices**: signing in covers what the person asks for. Work The Machine does by itself (reviews, briefs, drafts
  ahead) needs a second yes (a switch in Settings, `--background` for the command), off until given. Someone who already uses their plan for all of it
  through OpenClaw says yes to both at once: the sentence above the button says so. Each yes is kept with its date and the words they saw.
- **Kept** in the sealed vault only, under a key of its own the service's code doesn't touch. The ID token is not kept.
  No token goes into a log, an error, a status, an address or a command, and none into an export. A hosted
  Machine's nightly backup holds the sealed vault and its key file, and is itself encrypted before it leaves the server.
- **Renewed** in the last ten minutes of an access token's hour, one at a time across processes, with the new pair on
  disk before it is used; an unused sign-in at least every week, since its refresh token ends after 30 days. A network
  error never clears a token. When OpenAI says the sign-in is over, the tokens go and The Machine asks for a new one.
- **When OpenClaw's own sign-in has ended too**, nothing answers: **Needs you** says so, with the sign-in in Settings, and on a hosted Machine
  Included AI in one press. Someone who picked Included AI there before goes on with it by itself until they sign in again (`chatgpt_own_stands_in`).
- **Signing out**: `chatgpt-sign-out` ends it at OpenAI and here. When OpenAI can't be reached it ends here, and says to
  disconnect The Machine in ChatGPT's settings too.

## Health

[health.py](../machine/credentials/health.py) sums the service up in codes, never a value: `kept`, `ready`,
`signed_out`, `failing` (five failed renewals in a row) or `down` (flag on, no answer on the socket), with the owner,
the end time and the last day's alert kinds. The app shows it in Settings, AI (one short line next to "Signed in with
ChatGPT"), puts a signed-out ChatGPT on Needs you, and counts a change into `down` or `failing` in the error feed.
With the flag off there is no line at all.

## Rollout

**The service stays off, its renewals too (decided 2026-12-23).** The sign-in it would take over was given to OpenClaw, which
uses the app id of OpenAI's Codex. Renewing it from here would be The Machine passing itself off as that app. OpenClaw keeps
and renews its own sign-in; The Machine's own is the one below. The code stays for the API keys and the design. The
steps and the list of fixes are kept only in case that changes.

**Fix before turning on** (found 2026-12-22 with the real OpenClaw 2026.11.10 in a sandbox, no real sign-in; a normal
take-over, renewal and hand-back worked there):

- **Scheduled jobs are missed.** `quiet.openclaw_busy` doesn't see a cron job that runs: 2026.11.10 writes its
  `task_runs` row only when the job ends, and `session_state_heads` gets none. The agent's own database
  (`agents/<id>/agent/openclaw-agent.sqlite`, `session_nodes.updated_at`) shows it.
- **One-shot turns are missed.** A turn of `openclaw infer model run` leaves nothing in either table while it runs.
- **Slow stops and starts.** A Gateway with work under way can take its whole stop limit (330 s in its unit) to stop.
  `Side.pause` gives up after 120 s: the move rolls back, OpenClaw is off for the whole stop, and a renewal tries again
  almost at once, so the pauses repeat while stops stay slow. A start that takes longer than `GATEWAY_READY` (90 s)
  rolls the move back too. Both waits should follow the unit's own limits.

1. **The unit** is installed everywhere by install.sh (above), off.
2. **Health for ops**: the app has `sign_in_service_report` (health.py's summary). The cloud repo's agent still has to
   read it into the Machine's health and turn `signed_out`, `failing` and `down`, and the alerts (`signed_out`,
   `refresh_failing`, `openclaw_behind`, `openclaw_refreshed`, `openclaw_paused_busy`, `openclaw_not_started`,
   `vault_write_failed`, `broker_error`), into fleet alerts,
   so ops sees a sign-out before a review fails. The Gateway's memory crashes must not take the service with them:
   give the Gateway the higher OOM score (`OOMScoreAdjust`), never the service.
3. **Turning it on**: set `"credential_broker": true`, start the unit, then run `take-over` (it waits for a quiet
   moment, any time of day) and record the result. A failed take-over changed nothing and can be tried again. Order:
   one Machine, then the team's, then a tenth of the fleet, then all.
4. **Turning it off** (any time, also long after a good move): run `hand-back`, then set the flag off, then stop the
   unit. Never the flag off alone: the service would stop while it still owns the sign-in. If that happens anyway,
   OpenClaw's copy is the newest pair and OpenClaw refreshes it itself; when the service runs again it sees a pair it
   does not know in OpenClaw's store and takes it (`openclaw_refreshed`) before any refresh of its own, so no sign-in
   is lost to the two having refreshed in turn.

`hand-back` is one command, safe to run again, verified at its end (OpenClaw answers a model call, and the service is
no longer the owner), and works with the flag off. Its exit code: 0 done (or already done), 1 rolled back with nothing
changed (the service stays the owner and keeps refreshing), 2 not allowed.

Self-hosted Machines: the same unit and commands.
