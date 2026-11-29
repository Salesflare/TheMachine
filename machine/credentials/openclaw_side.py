"""OpenClaw's side of the ChatGPT sign-in: pausing it, and reading and writing its own auth store.

Which mechanism, and why (docs/credential-broker.md, "How OpenClaw gets its credentials"): OpenClaw 2026.11.10 has two
supported ways to take a credential from outside, and neither fits a ChatGPT sign-in:
- SecretRefs (env, file, exec): for static credentials only; OpenClaw rejects a SecretRef on any OAuth profile, because
  refreshes rotate the tokens (its "OAuth SecretRef Policy Guard").
- External auth profiles (`resolveExternalAuthProfiles`): only for a provider the plugin itself owns, not OpenClaw's
  bundled `openai` provider. Using it would mean a provider of our own for the ChatGPT route: a later step.
So the broker writes OpenClaw's auth store, and OpenClaw never refreshes on its own: it refreshes only within five
minutes of the access token's end (or after a `token_expired` answer), and the broker always hands it a fresh pair long
before that (broker.URGENT, refresh.MIN_LEFT).

The store: OpenClaw keeps auth profiles as one JSON document, {"version": 1, "profiles": {id: credential}}, in the
`auth_profile_store` table (row `primary`) of a SQLite database: the shared one (`state/openclaw.sqlite`) once Doctor
moved it there, else the main agent's (`agents/main/agent/openclaw-agent.sqlite`). A ChatGPT sign-in is a profile with
type "oauth", provider "openai" (or the older "openai-codex"), and access, refresh, expires (ms), accountId, idToken.

Rules kept here:
- read and write only while OpenClaw is paused (the caller pauses it; `paused()` checks);
- exactly one ChatGPT profile, of type oauth; anything else (none, two, a refresh marker OpenClaw left mid-refresh)
  is refused and nothing changes;
- a write is one SQLite transaction (BEGIN IMMEDIATE ... COMMIT), and a compare-and-swap: it changes the profile only
  while it still holds the refresh token the caller expects, so a newer pair is never overwritten;
- only the token fields change; every other field and profile, and the store's other rows, stay exactly as they were."""
from __future__ import annotations

import contextlib
import json
import os
import sqlite3
import subprocess
import time
from pathlib import Path

PROVIDERS = ('openai', 'openai-codex')
TABLE, ROW = 'auth_profile_store', 'primary'
TOKEN_FIELDS = ('access', 'refresh', 'expires', 'accountId', 'idToken')
GATEWAY_UNIT = 'openclaw-gateway.service'


class OpenClawError(RuntimeError):
    """OpenClaw's store can't be read or written safely now; nothing was changed. Never holds a token."""


def state_dir(config):
    own = (config or {}).get('openclaw_state_dir') or os.environ.get('OPENCLAW_STATE_DIR')
    return Path(own).expanduser() if own else Path.home() / '.openclaw'


def databases(config):
    """Every OpenClaw database that may hold auth profiles, the shared one first."""
    base = state_dir(config)
    found = [base / 'state' / 'openclaw.sqlite']
    found += sorted((base / 'agents').glob('*/agent/openclaw-agent.sqlite'))
    return [path for path in found if path.exists()]


def _profiles(db):
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (TABLE,)).fetchone():
        return None
    row = db.execute(f'SELECT store_json FROM {TABLE} WHERE store_key=?', (ROW,)).fetchone()
    if not row:
        return None
    store = json.loads(row[0])
    if not isinstance(store, dict) or not isinstance(store.get('profiles'), dict):
        raise OpenClawError('OpenClaw\'s auth store has a shape this does not know')
    return store


def _chatgpt(store):
    """(profile id, credential) of the one ChatGPT sign-in, or raises OpenClawError."""
    found = [(pid, cred) for pid, cred in store['profiles'].items()  # a sign-in, or OpenClaw's marker in its place
             if isinstance(cred, dict) and cred.get('provider') in PROVIDERS and cred.get('type') not in ('api_key', 'token')]
    if not found:
        return None, None
    if len(found) > 1:
        raise OpenClawError('OpenClaw holds more than one ChatGPT sign-in')
    pid, cred = found[0]
    if cred.get('type') != 'oauth' or not all(isinstance(cred.get(k), str) and cred[k] for k in ('access', 'refresh')):
        raise OpenClawError('OpenClaw\'s ChatGPT sign-in is mid-refresh or incomplete')
    return pid, cred


def _open(path, write=False):
    if write:
        return contextlib.closing(sqlite3.connect(str(path), timeout=10, isolation_level=None))
    return contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=10))


class Side:
    """OpenClaw on this Machine. `run` runs commands (tests pass a fake); pause/resume use the Gateway's own unit
    unless config.json names other commands (`credential_broker_pause`, `credential_broker_resume`, lists)."""

    def __init__(self, config, run=subprocess.run, probe=None):
        self.config, self.run, self._probe = config or {}, run, probe

    # ----------------------------------------------------------------- the store
    def locate(self):
        """(database, profile id) of the ChatGPT sign-in, or (None, None) when OpenClaw has none."""
        hits = []
        for path in databases(self.config):
            try:
                with _open(path) as db:
                    store = _profiles(db)
            except sqlite3.Error:
                raise OpenClawError(f'OpenClaw\'s {path.name} could not be read') from None
            if store:
                pid, _ = _chatgpt(store)
                if pid:
                    hits.append((path, pid))
        if len(hits) > 1:
            raise OpenClawError('OpenClaw holds a ChatGPT sign-in in more than one store')
        return hits[0] if hits else (None, None)

    def read_chatgpt(self):
        """The ChatGPT sign-in's tokens from OpenClaw's store: {access, refresh, expires, accountId, idToken,
        profile, database}, or None when it has none."""
        path, pid = self.locate()
        if not path:
            return None
        with _open(path) as db:
            _, cred = _chatgpt(_profiles(db))
        return {**{k: cred.get(k) for k in TOKEN_FIELDS}, 'profile': pid, 'database': str(path)}

    def read_api_keys(self):
        """OpenClaw's inline API keys: [{profile, provider, key}]. A key OpenClaw resolves from a SecretRef is left
        where it is (it has an owner already)."""
        keys = []
        for path in databases(self.config):
            with _open(path) as db:
                store = _profiles(db) or {'profiles': {}}
            for pid, cred in store['profiles'].items():
                if isinstance(cred, dict) and cred.get('type') == 'api_key' and isinstance(cred.get('key'), str) and cred['key']:
                    keys.append({'profile': pid, 'provider': str(cred.get('provider') or ''), 'key': cred['key']})
        return keys

    def write_chatgpt(self, tokens, expect_refresh):
        """Put `tokens` (access, refresh, expires ms, accountId, idToken) into OpenClaw's ChatGPT profile, only while
        it still holds one of `expect_refresh` (a token or a tuple of them), or already holds tokens['refresh']: done
        before, nothing to do. Returns 'written' or 'already'. Raises OpenClawError and changes nothing otherwise."""
        expect = (expect_refresh,) if isinstance(expect_refresh, str) else tuple(t for t in expect_refresh if t)
        path, pid = self.locate()
        if not path:
            raise OpenClawError('OpenClaw has no ChatGPT sign-in to write into')
        with _open(path, write=True) as db:
            db.execute('BEGIN IMMEDIATE')
            try:
                store = _profiles(db)
                pid_now, cred = _chatgpt(store)
                if pid_now != pid:
                    raise OpenClawError('OpenClaw\'s ChatGPT sign-in changed while writing')
                if cred['refresh'] == tokens['refresh'] and cred['access'] == tokens['access']:
                    db.execute('ROLLBACK')
                    return 'already'
                if cred['refresh'] not in expect:
                    raise OpenClawError('OpenClaw holds a different ChatGPT sign-in than expected; nothing changed')
                cred.update({k: tokens[k] for k in TOKEN_FIELDS if tokens.get(k) is not None})
                db.execute(f'UPDATE {TABLE} SET store_json=?, updated_at=? WHERE store_key=?',
                           (json.dumps(store, separators=(',', ':')), int(tokens.get('written_at_ms') or 0) or _ms(), ROW))
                db.execute('COMMIT')
            except BaseException:
                with contextlib.suppress(sqlite3.Error):
                    db.execute('ROLLBACK')
                raise
        return 'written'

    # ----------------------------------------------------------------- the Gateway
    def _command(self, name, default):
        own = self.config.get(f'credential_broker_{name}')
        return list(own) if isinstance(own, list) and own else default

    def paused(self):
        result = self.run(self._command('is_active', ['systemctl', '--user', 'is-active', GATEWAY_UNIT]),
                          capture_output=True, text=True, timeout=30)
        return (result.stdout or '').strip() not in ('active', 'activating', 'reloading')

    def pause(self):
        self.run(self._command('pause', ['systemctl', '--user', 'stop', GATEWAY_UNIT]), capture_output=True, timeout=120)
        if not self.paused():
            raise OpenClawError('OpenClaw did not pause')

    def resume(self):
        self.run(self._command('resume', ['systemctl', '--user', 'start', GATEWAY_UNIT]), capture_output=True, timeout=120)

    def answers(self):
        """(ok, error): one tiny model call through OpenClaw (model_check.probe, the check every sign-in gets)."""
        if self._probe:
            return self._probe()
        import model_check  # the app's own check; loaded here so the broker's import stays small
        return model_check.probe(self.config)


def _ms():
    return int(time.time() * 1000)


def tokens_for_openclaw(record):
    """A broker record as OpenClaw's profile fields."""
    return {'access': record['access_token'], 'refresh': record['refresh_token'], 'expires': int(record['expires_at']) * 1000,
            'accountId': record.get('account_id'), 'idToken': record.get('id_token')}
