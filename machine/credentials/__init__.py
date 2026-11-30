"""The Machine's own sign-in service (credential broker): the one owner of model sign-ins on a Machine.

Off by default: `"credential_broker": true` in config.json turns it on (FLAG). While it is off nothing here runs and
OpenClaw keeps its own sign-ins exactly as before.

What it owns: the ChatGPT subscription sign-in (OAuth, whose refresh tokens are single-use, so exactly one refresher
may exist: this one) and API keys. What it never handles: the Claude sign-in. Claude stays on the owner's own signed-in
`claude` CLI; the broker only reports it (machine/claude_signin.py), never reads or stores it.

Parts (docs/credential-broker.md has the design, the measurements and the rollout):
- vault.py: the encrypted store on disk, its key (the OS keyring where there is one, else a 0600 file), atomic writes,
  the lock that keeps one refresher across processes, and the audit log of reads (who and when, never a value).
- refresh.py: the ChatGPT token refresh: when (ahead of expiry, and for idle sign-ins), how (retry with backoff, never
  dropping a refresh token on a transient failure), and what counts as a real revocation.
- broker.py: the service. Credentials are served from memory over a local socket; every caller has its own token and
  sees only the credentials it was given. A background thread refreshes ahead of time, so no caller waits on one.
- openclaw_side.py: OpenClaw's side: pausing it, and reading and writing its own auth store.
- handover.py: the one-time move from OpenClaw to the broker (`take-over`) and the move back (`hand-back`), each
  idempotent, resumable and rolled back on any failure, so nobody ever has to sign in again.

Run it with `python3 -m machine.credentials <command>` (__main__.py)."""
LAYER = 0  # the sign-in service: a leaf (it imports only top-level helpers)

FLAG = 'credential_broker'
CHATGPT = 'chatgpt'  # the name callers ask for the ChatGPT sign-in by
APP_CALLER = 'app'  # the app's own caller (model_direct.py): the ChatGPT sign-in only
APP_TOKEN = 'app.token'  # its token, 0600 in the vault's folder (never exported: the inventory leaves the folder out)


def enabled(config):
    """Whether this Machine runs the broker: only when config.json says so."""
    return (config or {}).get(FLAG) is True
