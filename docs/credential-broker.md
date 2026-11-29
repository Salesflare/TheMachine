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
4. **No alert.** Nothing tells the owner or the fleet's ops line before a review fails.

## What the service does about each

- **One refresher.** Every refresh holds the vault's lock (flock) across processes; a `owner` field says who refreshes
  (`openclaw` or `broker`), and only the owner ever does. Tested with four refreshers at once: no token is used twice.
- **Never drops a token on a transient failure.** No network, a timeout, a 429/5xx or an answer it can't read: the same
  refresh token is tried again with backoff (30 s, doubling, at most 30 min, with jitter). If the first try did reach
  OpenAI, the retry gets OpenAI's "already used" and that is a real sign-out, no worse than OpenClaw's fence; if it did
  not, the sign-in survives (OpenClaw would have fenced it).
- **A crash is harmless.** The order is: mark the refresh as started (no secret), ask OpenAI, write the new pair to disk
  atomically (temp file, fsync, rename, folder fsync), then serve it and hand it on. A mark left by a crash is resumed
  with the same token at the next start; a pair written but not handed on is caught up at the next start.
- **Refreshed ahead of time**: half way through the access token's life, at the latest two days before its end, and an
  idle sign-in at least every 7 days, so its refresh token never lapses unused.
- **The server's clock**, from the Date header of each answer, corrects a wrong local clock.
- **Real revocation only from OpenAI's own words** (`invalid_grant`, `refresh_token_reused`, `refresh_token_expired`,
  `refresh_token_invalidated`, `token_revoked`, `access_denied`, a 401): the service stops trying, keeps the old token
  as evidence (never sent again), shows "ChatGPT is signed out. Sign in again in Settings, AI." in its status, and
  raises an alert. Five and twenty failures in a row raise an alert too.
- **Scope**: the refresh request carries no `scope` (the grant keeps exactly what it was given) and the client id the
  grant was issued to.

## Faster

Credentials come from memory over a local Unix socket, on a connection the caller keeps open. No disk read, no CLI
start and no refresh on the caller's path: the refresh runs on its own thread, ahead of time.

## More secure

- **Sealed at rest**: one JSON document sealed with message_seal (SHAKE256 keystream, BLAKE2b MAC, stdlib only). The key
  is in the OS keyring (Secret Service, never prompting) where there is one, else a 0600 file of the service user. A
  changed file never opens. The vault refuses links, files of another account, and modes other accounts can read.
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

So for the ChatGPT sign-in **the service writes OpenClaw's own auth store** (the `auth_profile_store` table of its
SQLite database), only while OpenClaw's Gateway is paused, as one transaction and a compare-and-swap: the profile
changes only while it still holds the refresh token the service expects, and only its token fields change. OpenClaw
never refreshes on its own: it would only within 5 minutes of the access token's end, and the service hands it a fresh
pair days before that. A rotation waits for the nightly window (`credential_broker_window`, 03:30 to 05:00) so the
pause costs nothing, unless the access token would end within a day.

## Moving over, and back

Both moves are one command each, safe to run again, and rolled back on any failure. In both directions OpenClaw's store
holds a valid pair the whole time, so no failure leaves anyone signed out.

- `python3 -m machine.credentials take-over` (flag on): marks the move, pauses OpenClaw, reads its ChatGPT sign-in and
  API keys, stores them, resumes OpenClaw, checks it answers with one tiny model call (model_check.probe), then makes the
  service the owner. OpenClaw's store is left as it was: its pair stays valid as the copy a move back starts from.
- While the service owns the sign-in, OpenClaw's copy follows every rotation (pause, write, resume), so a move back never
  starts from a used single-use token.
- `python3 -m machine.credentials hand-back` (works with the flag off too, so a move back is always possible): marks the
  move (from then on the service refreshes nothing; a refresh already running finishes first, and its pair is the one
  handed back), pauses OpenClaw, writes the newest pair into its store, reads it back, resumes it, checks it answers,
  then makes OpenClaw the owner and the service forgets the sign-in, so it can never refresh it again.

A crash mid-move leaves the mark: the next run of either command, and every start of the service, rolls it back, and
the command can simply be run again. Each move and its outcome is kept in the vault's events (no secrets).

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

## Rollout

The flag stays off everywhere until each step below has run on one Machine first. Hosted Machines need the cloud repo
to do the following (nothing of it is in this change):

1. **A user unit**, `the-machine-credentials.service`: `python3 -m machine.credentials serve`, `Restart=on-failure`,
   started before `openclaw-gateway.service`. The Gateway's memory crashes must not take the service with them: give
   the Gateway the higher OOM score (`OOMScoreAdjust`), never the service.
2. **Health**: the agent reads the service's `status.json` (no secrets: owner, signed in or not, the "sign in again"
   line, failures, alerts) into the Machine's health, and turns its alerts (`signed_out`, `refresh_failing`,
   `openclaw_behind`, `openclaw_refreshed`) into fleet alerts, so ops sees a sign-out before a review fails.
3. **Turning it on**: the control plane sets `"credential_broker": true`, starts the unit, then runs `take-over` in the
   nightly window, when the Gateway's pause costs nothing, and records the result. A failed take-over changed nothing
   and is tried again the next night. Order: one Machine, then the team's, then a tenth of the fleet, then all.
4. **Turning it off** (any time, also long after a good move): run `hand-back`, then set the flag off, then stop the
   unit. Never the flag off alone: the service would stop while it still owns the sign-in. If that happens anyway,
   OpenClaw's copy is the newest pair and OpenClaw refreshes it itself; at its next start the service sees a pair it
   does not know in OpenClaw's store and gives the sign-in up to OpenClaw (`openclaw_refreshed`), so there are never two
   refreshers.

`hand-back` is one command, safe to run again, verified at its end (OpenClaw answers a model call, and the service is
no longer the owner), and works with the flag off. Its exit code: 0 done (or already done), 1 rolled back with nothing
changed (the service stays the owner and keeps refreshing), 2 not allowed.

Self-hosted Machines: the same unit and commands; with the flag on, `take-over` can run at any quiet time.
