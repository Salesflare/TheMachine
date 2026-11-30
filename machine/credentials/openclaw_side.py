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
- write only while OpenClaw is positively stopped (the caller pauses it; write_chatgpt checks `paused()` itself, which
  fails closed); reads are read-only opens, safe while it runs;
- exactly one ChatGPT profile, of type oauth; anything else (none, two, a refresh marker OpenClaw left mid-refresh)
  is refused and nothing changes;
- a write is one SQLite transaction (BEGIN IMMEDIATE ... COMMIT), and a compare-and-swap: it changes the profile only
  while it still holds the refresh token the caller expects, so a newer pair is never overwritten;
- only the token fields change; every other field and profile, and the store's other rows, stay exactly as they were."""
from __future__ import annotations

import contextlib
import json
import os
import socket
import sqlite3
import subprocess
import time
from pathlib import Path

import models

PROVIDERS = ('openai', 'openai-codex')
TABLE, ROW = 'auth_profile_store', 'primary'
TOKEN_FIELDS = ('access', 'refresh', 'expires', 'accountId', 'idToken')


class OpenClawError(RuntimeError):
    """OpenClaw's store can't be read or written safely now; nothing was changed. Never holds a token."""


class Untouched(OpenClawError):
    """The Gateway was not stopped (so it needs no start either): nothing changed."""


class Busy(Untouched):
    """Work runs on OpenClaw now (quiet.busy): it is not paused, nothing changed, and the pause is tried again later."""
    waiting = True


POLL = 15  # seconds between looks for a quiet moment while a pause waits (Side.pause's `wait`)
# A started Gateway binds its port about 15 s in (2026-11-30 on a desktop: 15.1 s), and until then it holds no lock of its
# own: an `openclaw` command run meanwhile (the check after a move) takes OpenClaw's database for its startup cleanup,
# and the starting Gateway exits on "offline maintenance". So after a start nothing of OpenClaw's runs until the Gateway
# accepts connections, for up to GATEWAY_READY seconds, and a check that finds it still starting is tried again then.
GATEWAY_READY = 90
READY_POLL = 2
DEFAULT_GATEWAY_PORT = 18789
STARTING = ('ECONNREFUSED', 'Gateway not reachable', 'unavailable during gateway startup')


def gateway_port(config):
    """The Gateway's port: OPENCLAW_GATEWAY_PORT, else `gateway.port` in OpenClaw's config (OPENCLAW_CONFIG_PATH, else
    openclaw.json in its state folder; read for that number only), else OpenClaw's default."""
    own = os.environ.get('OPENCLAW_GATEWAY_PORT', '').strip()
    if own.isdigit():
        return int(own)
    path = os.environ.get('OPENCLAW_CONFIG_PATH', '').strip() or state_dir(config) / 'openclaw.json'
    try:
        port = (json.loads(Path(path).expanduser().read_text()).get('gateway') or {}).get('port')
    except (OSError, ValueError, AttributeError):
        port = None
    return port if type(port) is int and 0 < port < 65536 else DEFAULT_GATEWAY_PORT


def accepts(port, timeout=1):
    """Whether something accepts connections on the loopback port now."""
    try:
        with socket.create_connection(('127.0.0.1', port), timeout=timeout):
            return True
    except OSError:
        return False


def state_dir(config):
    """OpenClaw's state folder, found as the rest of the app finds it: from `openclaw_state` in config.json (its shared
    database, <state>/state/openclaw.sqlite), else OPENCLAW_STATE_DIR, else ~/.openclaw (onboarding.openclaw_dir)."""
    shared = (config or {}).get('openclaw_state')
    if shared:
        return Path(shared).expanduser().parent.parent
    own = os.environ.get('OPENCLAW_STATE_DIR', '').strip()
    return Path(own).expanduser() if own else Path.home() / '.openclaw'


def databases(config):
    """Every OpenClaw database that may hold auth profiles, the shared one first."""
    base = state_dir(config)
    shared = (config or {}).get('openclaw_state')
    found = [Path(shared).expanduser() if shared else base / 'state' / 'openclaw.sqlite']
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
    unless config.json names other commands (`credential_broker_pause`, `credential_broker_resume`, lists).
    `quiet` -> None or why not now (quiet.busy): checked right before every pause, so OpenClaw is never paused while a
    to-do run, a review or a chat turn is under way. `force` skips it (a move the owner asks for with --now).
    A Gateway someone else stopped is left alone: never stopped and never started by this.
    `ready` -> whether the Gateway accepts connections now (tests pass a fake; by default its loopback port)."""

    def __init__(self, config, run=subprocess.run, probe=None, quiet=None, sleep=time.sleep, clock=time.monotonic,
                 ready=None):
        self.config, self.run, self._probe, self.quiet, self.force = config or {}, run, probe, quiet, False
        self.sleep, self.clock = sleep, clock
        self.ready = ready or (lambda: accepts(gateway_port(self.config)))
        self.forced = None  # why it was busy when the last pause went ahead anyway (pause's `wait` ran out)
        self.started = None  # when resume last started the Gateway (the clock's time): answers waits for it to come up

    # ----------------------------------------------------------------- the store
    def locate(self):
        """(database, profile id) of the ChatGPT sign-in, or (None, None) when OpenClaw has none."""
        hits = []
        for path in databases(self.config):
            try:
                with _open(path) as db:
                    store = _profiles(db)
            except (sqlite3.Error, ValueError):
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
        try:
            with _open(path) as db:
                found = _chatgpt(_profiles(db) or {'profiles': {}})
        except (sqlite3.Error, ValueError):
            raise OpenClawError(f'OpenClaw\'s {path.name} could not be read') from None
        if found[0] != pid:
            raise OpenClawError('OpenClaw\'s ChatGPT sign-in changed while reading')
        return {**{k: found[1].get(k) for k in TOKEN_FIELDS}, 'profile': pid, 'database': str(path)}

    def read_api_keys(self):
        """OpenClaw's inline API keys: [{profile, provider, key}]. A key OpenClaw resolves from a SecretRef is left
        where it is (it has an owner already)."""
        keys = []
        for path in databases(self.config):
            try:
                with _open(path) as db:
                    store = _profiles(db) or {'profiles': {}}
            except (sqlite3.Error, ValueError):
                raise OpenClawError(f'OpenClaw\'s {path.name} could not be read') from None
            for pid, cred in store['profiles'].items():
                if isinstance(cred, dict) and cred.get('type') == 'api_key' and isinstance(cred.get('key'), str) and cred['key']:
                    keys.append({'profile': pid, 'provider': str(cred.get('provider') or ''), 'key': cred['key']})
        return keys

    def write_chatgpt(self, tokens, expect_refresh):
        """Put `tokens` (access, refresh, expires ms, accountId, idToken) into OpenClaw's ChatGPT profile, only while
        it still holds one of `expect_refresh` (a token or a tuple of them), or already holds tokens['refresh']: done
        before, nothing to do. Returns 'written' or 'already'. Raises OpenClawError and changes nothing otherwise."""
        expect = (expect_refresh,) if isinstance(expect_refresh, str) else tuple(t for t in expect_refresh or () if t)
        if not all(isinstance(tokens.get(k), str) and tokens[k] for k in ('access', 'refresh')):
            raise OpenClawError('the pair to write is incomplete; nothing changed')
        if not self.paused():  # fail closed: never a write while OpenClaw may be running
            raise OpenClawError('OpenClaw is not paused; nothing changed')
        path, pid = self.locate()
        if not path:
            raise OpenClawError('OpenClaw has no ChatGPT sign-in to write into')
        try:
            return self._write(path, pid, tokens, expect)
        except sqlite3.Error:
            raise OpenClawError(f'OpenClaw\'s {path.name} could not be written; nothing changed') from None

    def _write(self, path, pid, tokens, expect):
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
    def _command(self, key):
        own = self.config.get(key)
        return list(own) if isinstance(own, list) and own else None

    def units(self):
        """The Gateway's systemd user units, found as onboarding.gateway_units finds them (any service with openclaw
        in its name, the gateway ones). Raises OpenClawError when there is none: nothing to pause safely."""
        result = self.run(['systemctl', '--user', 'list-unit-files', '--type=service', '--no-legend', '--plain',
                           '*openclaw*'], capture_output=True, text=True, timeout=30)
        units = [u for u in (result.stdout or '').split() if u.endswith('.service')]
        gateway = [u for u in units if 'gateway' in u] or units[:1]
        if not gateway:
            raise OpenClawError('no OpenClaw Gateway unit found; it can\'t be paused safely')
        return gateway

    def _states(self):
        """Every Gateway unit's state ('active', 'inactive', ...), [] when that can't be told."""
        try:
            command = self._command('credential_broker_is_active') or ['systemctl', '--user', 'is-active', *self.units()]
            result = self.run(command, capture_output=True, text=True, timeout=30)
        except Exception:  # noqa: BLE001 - fail closed
            return []
        return (result.stdout or '').split()

    def _running(self):
        """True when every Gateway unit is active, False when all are stopped (by someone else: left as they are).
        Raises Untouched for anything in between or unknown (starting, stopping, a check that fails)."""
        states = self._states()
        if states and all(state in ('inactive', 'failed') for state in states):
            return False
        if not states or any(state != 'active' for state in states):
            raise Untouched(f'OpenClaw is {"/".join(states) or "in an unknown state"}; left alone')
        return True

    def paused(self):
        """True only when OpenClaw is positively stopped: every Gateway unit says inactive or failed. Anything else (a
        unit still stopping, a check that fails or times out, an answer it does not know) counts as running."""
        states = self._states()
        return bool(states) and all(state in ('inactive', 'failed') for state in states)

    def busy(self):
        """Why OpenClaw must not be paused now, or None. A check that raises counts as busy (fails closed)."""
        if self.quiet is None or self.force:
            return None
        try:
            return self.quiet()
        except Exception:  # noqa: BLE001 - fail closed
            return 'unknown'

    def pause(self, wait=None):
        """OpenClaw stopped for a write. Returns True when this stopped it, False when it was already stopped by someone
        else (left as it is: the caller never starts it). Raises Untouched when it is neither running nor stopped, Busy
        while work runs on it. `wait`: seconds to wait for a quiet moment, then stop anyway (OpenClaw's copy is about to
        end: broker.COPY_FORCE), saying why in `forced`."""
        self.forced = None
        if not self._running():
            return False
        stop = self._command('credential_broker_pause') or ['systemctl', '--user', 'stop', *self.units()]
        end = None if wait is None else self.clock() + wait
        why = self.busy()  # the app's check first, OpenClaw's own last (quiet.busy), then the stop at once
        while why and end is not None and self.clock() < end:
            self.sleep(POLL)
            why = self.busy()
        if why and end is None:
            raise Busy(f'OpenClaw is busy ({why}); not paused')
        # read again: the wait may have been long, and someone else (an update) may have stopped it meanwhile
        if not self._running():
            return False
        self.forced = why
        self.run(stop, capture_output=True, timeout=120)
        if not self.paused():
            raise OpenClawError('OpenClaw did not pause')
        return True

    def resume(self):
        """Starts the Gateway this stopped, then waits until it accepts connections (up to GATEWAY_READY), so nothing
        of OpenClaw's runs while it starts. Raises OpenClawError when the start fails (the caller keeps its mark); one
        that is still not up after the wait is left to answers, whose check then fails and rolls the move back."""
        result = self.run(self._command('credential_broker_resume') or ['systemctl', '--user', 'start', *self.units()],
                          capture_output=True, timeout=120)
        if getattr(result, 'returncode', 0) != 0:
            raise OpenClawError(f'OpenClaw did not start again (exit {result.returncode})')
        self.started = self.clock()
        self.up()

    def up(self):
        """True once the Gateway accepts connections, waiting for it until GATEWAY_READY after the last start."""
        end = (self.started if self.started is not None else self.clock()) + GATEWAY_READY
        while True:
            try:
                if self.ready():
                    return True
            except Exception:  # noqa: BLE001 - a check that fails counts as not up yet
                pass
            if self.clock() >= end:
                return False
            self.sleep(READY_POLL)

    def chatgpt_model(self):
        """The ChatGPT route's model for a check, as 'provider/name': the provider of OpenClaw's ChatGPT profile, and
        the model the app itself runs there (models.py: the background model, else OpenClaw's own ChatGPT model, else
        the small one), so a model retired there is retired here too. `credential_broker_probe_model` overrides it."""
        provider = 'openai'
        try:
            path, pid = self.locate()
            if path:
                with _open(path) as db:
                    provider = _chatgpt(_profiles(db))[1].get('provider') or provider
        except (OpenClawError, sqlite3.Error, ValueError, TypeError):
            pass
        return f'{provider}/{self.config.get("credential_broker_probe_model") or chatgpt_model_name(self.config)}'

    def answers(self):
        """(ok, error): one tiny model call through OpenClaw on the ChatGPT route (model_check.probe on that model,
        never the main model, which may be another provider). Within GATEWAY_READY of a start, a Gateway still starting
        (STARTING: refused, not reachable, "unavailable during gateway startup") is waited for and asked again."""
        while True:
            ok, error = self._answers()
            if ok or not any(mark in str(error or '') for mark in STARTING) or self.started is None \
                    or self.clock() >= self.started + GATEWAY_READY:
                return ok, error
            self.sleep(READY_POLL)
            self.up()

    def _answers(self):
        if self._probe:
            return self._probe()
        import model_check  # the app's own check; loaded here so the broker's import stays small
        return model_check.probe(self.config, model=self.chatgpt_model())


def chatgpt_model_name(config):
    """The model the app runs on the ChatGPT sign-in, from models.py (never a name of this module's own)."""
    picked = models.background_model(config)
    if picked and picked[0] in models.CHATGPT_PROVIDERS:
        return picked[1]
    provider, _, name = (models.openclaw_model(config) or '').partition('/')
    if provider in models.CHATGPT_PROVIDERS and name:
        return name
    return models.SMALL_MODELS['openai']


def _ms():
    return int(time.time() * 1000)


def tokens_for_openclaw(record):
    """A broker record as OpenClaw's profile fields."""
    return {'access': record['access_token'], 'refresh': record['refresh_token'], 'expires': int(record['expires_at']) * 1000,
            'accountId': record.get('account_id'), 'idToken': record.get('id_token')}
