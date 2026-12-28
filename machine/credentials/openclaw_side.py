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

The store: OpenClaw keeps auth profiles as one JSON document, {"version": 1, "profiles": {id: credential}}, in one
cell of a SQLite database (CELLS). From OpenClaw 2026.11.10 the shared store (`state/openclaw.sqlite`) is the
`authProfiles.store` row of its `config_machine_state` table (column `value_json`); before that, and for an agent's own
store (`agents/<id>/agent/openclaw-agent.sqlite`), it is the `primary` row of the `auth_profile_store` table. Both are
read. A ChatGPT sign-in is a profile with type "oauth", provider "openai" (or the older "openai-codex"), and access,
refresh, expires (ms), accountId, idToken. From 2026.11.10 the document may also hold `authorizationLifetimes` (an id per
profile that OpenClaw keeps across its own refreshes): kept as it is, as a refresh by OpenClaw keeps it.
tests/test_credential_broker.py OpenClawLayoutTest has the installed OpenClaw write and read this store (fake keys).

Rules kept here:
- write only while OpenClaw is positively stopped (the caller pauses it; write_chatgpt checks `paused()` itself, which
  fails closed); reads are read-only opens, safe while it runs;
- exactly one ChatGPT profile, of type oauth; with more than one, the one openclaw.json's `auth.profiles` names (an
  older sign-in left in the store stays OpenClaw's own); anything else (none, two it does not tell apart, a refresh
  marker OpenClaw left mid-refresh) is refused and nothing changes;
- a write is one SQLite transaction (BEGIN IMMEDIATE ... COMMIT), and a compare-and-swap: it changes the profile only
  while it still holds the refresh token the caller expects, so a newer pair is never overwritten;
- only the token fields change; every other field and profile, and the store's other rows, stay exactly as they were."""
from __future__ import annotations

import contextlib
import json
import os
import shutil
import sqlite3
import subprocess
import time
from pathlib import Path

import models
from machine import openclaw_gateway

PROVIDERS = models.CHATGPT_PROVIDERS
TABLE, ROW = 'auth_profile_store', 'primary'
# (table, key column, value column, time column, key): OpenClaw's SHARED_AUTH_CELL_KEYS (2026.11.10 on), then its
# AGENT_AUTH_CELLS (an agent's own store, and the shared one before 2026.11.10)
CELLS = (('config_machine_state', 'state_key', 'value_json', 'updated_at_ms', 'authProfiles.store'),
         (TABLE, 'store_key', 'store_json', 'updated_at', ROW))
# Each cell's read and write as fixed statements, never assembled from names at run time (OpenClawCellSqlTest checks
# that they name exactly their cell's table and columns)
CELL_SQL = {
    CELLS[0]: ('SELECT value_json FROM config_machine_state WHERE state_key=?',
               'UPDATE config_machine_state SET value_json=?, updated_at_ms=? WHERE state_key=?'),
    CELLS[1]: ('SELECT store_json FROM auth_profile_store WHERE store_key=?',
               'UPDATE auth_profile_store SET store_json=?, updated_at=? WHERE store_key=?'),
}
# A whole store into a copy of OpenClaw's database, also one without the row yet (carry_signins), as fixed statements too
CELL_UPSERT = {
    CELLS[0]: 'INSERT INTO config_machine_state(state_key, value_json, updated_at_ms) VALUES(?,?,?) '
              'ON CONFLICT(state_key) DO UPDATE SET value_json=excluded.value_json, updated_at_ms=excluded.updated_at_ms',
    CELLS[1]: 'INSERT INTO auth_profile_store(store_key, store_json, updated_at) VALUES(?,?,?) '
              'ON CONFLICT(store_key) DO UPDATE SET store_json=excluded.store_json, updated_at=excluded.updated_at',
}
TOKEN_FIELDS = ('access', 'refresh', 'expires', 'accountId', 'idToken')


SQLITE = sqlite3.sqlite_version_info  # the one Python has
SAFE_SQLITE = (3, 51, 2)  # the lowest one tried that keeps OpenClaw's database whole: 3.45.1 (Ubuntu 24.04), also with Ubuntu's fix of 3.45.1-1ubuntu2.13, damaged it


class OpenClawError(RuntimeError):
    """OpenClaw's store can't be read or written safely now; nothing was changed. Never holds a token."""


class Untouched(OpenClawError):
    """The Gateway was not stopped (so it needs no start either): nothing changed."""


class Busy(Untouched):
    """Work runs on OpenClaw now (quiet.busy): it is not paused, nothing changed, and the pause is tried again later."""
    waiting = True


POLL = 15  # seconds between looks for a quiet moment while a pause waits (Side.pause's `wait`)
# A started Gateway binds its port about 15 s in, and until then an `openclaw` command run meanwhile (the check after a
# move) makes it exit on "offline maintenance" (machine/openclaw_gateway.py). So after a start nothing of OpenClaw's runs
# until the Gateway accepts connections, for up to GATEWAY_READY seconds, and a check that finds it still starting is
# tried again then.
GATEWAY_READY = openclaw_gateway.READY
READY_POLL = openclaw_gateway.POLL
DEFAULT_GATEWAY_PORT = openclaw_gateway.DEFAULT_PORT
STARTING = ('ECONNREFUSED', 'Gateway not reachable', 'unavailable during gateway startup')
gateway_port, accepts, up, state_dir = openclaw_gateway.port, openclaw_gateway.accepts, openclaw_gateway.up, openclaw_gateway.state_dir


def databases(config):
    """Every OpenClaw database that may hold auth profiles, the shared one first."""
    base = state_dir(config)
    shared = (config or {}).get('openclaw_state')
    found = [Path(shared).expanduser() if shared else base / 'state' / 'openclaw.sqlite']
    found += sorted((base / 'agents').glob('*/agent/openclaw-agent.sqlite'))
    return [path for path in found if path.exists()]


def profile_routes(config):
    """Provider and sign-in type counts, without reading credentials or account identities into Python.

    A newly added profile changes this stamp; a token refresh or another turn using it doesn't.
    """
    routes = []
    for path in databases(config)[:16]:
        try:
            with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=0.25)) as db:
                for sql, key in (
                    ("""SELECT json_extract(p.value, '$.provider'), json_extract(p.value, '$.type'), COUNT(*)
                        FROM config_machine_state, json_each(value_json, '$.profiles') p
                        WHERE state_key=? GROUP BY 1, 2""", CELLS[0][-1]),
                    ("""SELECT json_extract(p.value, '$.provider'), json_extract(p.value, '$.type'), COUNT(*)
                        FROM auth_profile_store, json_each(store_json, '$.profiles') p
                        WHERE store_key=? GROUP BY 1, 2""", ROW),
                ):
                    try:
                        routes.extend([str(provider), str(mode), count] for provider, mode, count in db.execute(sql, (key,)))
                    except sqlite3.OperationalError:  # one of the two stores needn't exist
                        continue
        except sqlite3.Error:
            continue
    return sorted(routes)


def stamp(config):
    """Changes when OpenClaw's settings, its key variables, its program or which sign-ins it has do: until then an answer of its about
    those stays true, and nobody has to start it again to ask."""
    def when(path):
        try:
            return path.stat().st_mtime_ns
        except OSError:
            return 0
    program = shutil.which(str((config or {}).get('openclaw') or 'openclaw'))
    return [when(settings_file(config)), when(state_dir(config) / '.env'), when(Path(program).resolve()) if program else 0, profile_routes(config)]


def _stores(db):
    """[(cell, store)]: every auth profile store in this database (CELLS)."""
    found = []
    for cell in CELLS:
        table, row_key = cell[0], cell[4]
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
            continue
        row = db.execute(CELL_SQL[cell][0], (row_key,)).fetchone()
        if not row:
            continue
        store = json.loads(row[0])
        if not isinstance(store, dict) or not isinstance(store.get('profiles'), dict):
            raise OpenClawError('OpenClaw\'s auth store has a shape this does not know')
        found.append((cell, store))
    return found


def settings_file(config):
    """OpenClaw's own settings file, by the same rules for everything that reads it: the one The Machine was told of, else
    OPENCLAW_CONFIG_PATH, else the one in its state folder."""
    return Path((config or {}).get('openclaw_config') or os.environ.get('OPENCLAW_CONFIG_PATH', '').strip() or state_dir(config) / 'openclaw.json').expanduser()


def configured(config):
    """The ChatGPT profile ids openclaw.json's `auth.profiles` names (read for those ids only)."""
    try:
        named = (json.loads(settings_file(config).read_text()).get('auth') or {}).get('profiles') or {}
    except (OSError, ValueError, AttributeError):
        return set()
    return {pid for pid, entry in named.items() if isinstance(entry, dict) and entry.get('provider') in PROVIDERS} \
        if isinstance(named, dict) else set()


def _chatgpt(store, named=frozenset()):
    """(profile id, credential) of the one ChatGPT sign-in, or raises OpenClawError. With more than one, the one
    openclaw.json names (`named`)."""
    found = [(pid, cred) for pid, cred in store['profiles'].items()  # a sign-in, or OpenClaw's marker in its place
             if isinstance(cred, dict) and cred.get('provider') in PROVIDERS and cred.get('type') not in ('api_key', 'token')]
    if not found:
        return None, None
    if len(found) > 1:
        found = [(pid, cred) for pid, cred in found if pid in named]
        if len(found) != 1:
            raise OpenClawError('OpenClaw holds more than one ChatGPT sign-in')
    pid, cred = found[0]
    if cred.get('type') != 'oauth' or not all(isinstance(cred.get(k), str) and cred[k] for k in ('access', 'refresh')):
        raise OpenClawError('OpenClaw\'s ChatGPT sign-in is mid-refresh or incomplete')
    return pid, cred


def no_write():
    """Why this Python must not write into OpenClaw's own database, or None. Python writing to it while its Gateway (newer SQLite) starts and
    is killed damaged it in every try with 3.45.1. Reading is fine, and so is a copy nobody else has open (carry_signins)."""
    if SQLITE < SAFE_SQLITE:
        return f"this computer's SQLite {'.'.join(map(str, SQLITE))} can damage OpenClaw's database; {'.'.join(map(str, SAFE_SQLITE))} or newer is needed"
    return None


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
    `ready` -> whether the Gateway is done starting (tests pass a fake; by default it is asked on its loopback port)."""

    def __init__(self, config, run=subprocess.run, probe=None, quiet=None, sleep=time.sleep, clock=time.monotonic,
                 ready=None):
        self.config, self.run, self._probe, self.quiet, self.force = config or {}, run, probe, quiet, False
        self.sleep, self.clock = sleep, clock
        self.ready = ready or (lambda: up(gateway_port(self.config, self.run)))
        self.forced = None  # why it was busy when the last pause went ahead anyway (pause's `wait` ran out)
        self.started = None  # when resume last started the Gateway (the clock's time): answers waits for it to come up

    # ----------------------------------------------------------------- the store
    def locate(self):
        """(database, cell, profile id) of the ChatGPT sign-in (CELLS), or (None, None, None) when OpenClaw has none."""
        hits, named = [], configured(self.config)
        for path in databases(self.config):
            for cell, store in self._read(path):
                pid, _ = _chatgpt(store, named)
                if pid:
                    hits.append((path, cell, pid))
        if len(hits) > 1:
            raise OpenClawError('OpenClaw holds a ChatGPT sign-in in more than one store')
        return hits[0] if hits else (None, None, None)

    @staticmethod
    def _read(path):
        try:
            with _open(path) as db:
                return _stores(db)
        except (sqlite3.Error, ValueError):
            raise OpenClawError(f'OpenClaw\'s {path.name} could not be read') from None

    def read_chatgpt(self):
        """The ChatGPT sign-in's tokens from OpenClaw's store: {access, refresh, expires, accountId, idToken,
        profile, database}, or None when it has none."""
        path, cell, pid = self.locate()
        if not path:
            return None
        found = _chatgpt(dict(self._read(path)).get(cell) or {'profiles': {}}, configured(self.config))
        if found[0] != pid:
            raise OpenClawError('OpenClaw\'s ChatGPT sign-in changed while reading')
        return {**{k: found[1].get(k) for k in TOKEN_FIELDS}, 'profile': pid, 'database': str(path)}

    def holds(self, tokens):
        """Whether OpenClaw's store has this very pair, so there is nothing to write."""
        found = self.read_chatgpt() or {}
        return bool(found) and all(found[k] == tokens.get(k) for k in ('access', 'refresh'))

    def read_api_keys(self):
        """OpenClaw's inline API keys: [{profile, provider, key}]. A key OpenClaw resolves from a SecretRef is left
        where it is (it has an owner already)."""
        keys = []
        for path in databases(self.config):
            for _, store in self._read(path):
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
        path, cell, pid = self.locate()
        if not path:
            raise OpenClawError('OpenClaw has no ChatGPT sign-in to write into')
        if self.holds(tokens):
            return 'already'
        if why := no_write():
            raise OpenClawError(why)
        try:
            return self._write(path, cell, pid, tokens, expect)
        except sqlite3.Error:
            raise OpenClawError(f'OpenClaw\'s {path.name} could not be written; nothing changed') from None

    def _write(self, path, cell, pid, tokens, expect):
        row_key = cell[4]
        with _open(path, write=True) as db:
            db.execute('BEGIN IMMEDIATE')
            try:
                store = dict(_stores(db)).get(cell) or {'profiles': {}}
                pid_now, cred = _chatgpt(store, configured(self.config))
                if pid_now != pid:
                    raise OpenClawError('OpenClaw\'s ChatGPT sign-in changed while writing')
                if cred['refresh'] == tokens['refresh'] and cred['access'] == tokens['access']:
                    db.execute('ROLLBACK')
                    return 'already'
                if cred['refresh'] not in expect:
                    raise OpenClawError('OpenClaw holds a different ChatGPT sign-in than expected; nothing changed')
                cred.update({k: tokens[k] for k in TOKEN_FIELDS if tokens.get(k) is not None})
                db.execute(CELL_SQL[cell][1],
                           (json.dumps(store, separators=(',', ':')), int(tokens.get('written_at_ms') or 0) or _ms(), row_key))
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
            path, cell, pid = self.locate()
            if path:
                provider = _chatgpt(dict(self._read(path))[cell], configured(self.config))[1].get('provider') or provider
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
        from machine import openclaw_cli
        try:
            return model_check.probe(self.config, model=self.chatgpt_model())
        except openclaw_cli.SlotBusy:  # never started: the move rolls back and is made again, nothing was judged
            return False, 'OpenClaw was busy with another command: not checked yet.'


def chatgpt_model_name(config):
    """The model the app runs on the ChatGPT sign-in, from models.py (never a name of this module's own)."""
    picked = models.background_model(config)
    if picked and picked[0] in models.CHATGPT_PROVIDERS:
        return picked[1]
    provider, _, name = (models.openclaw_model(config) or '').partition('/')
    if provider in models.CHATGPT_PROVIDERS and name:
        return name
    return models.SMALL_MODELS['openai']


# OpenClaw's shared store: the state database's row from 2026.11.33 (2026.11.10 on some Machines), before that the main
# agent's own `primary` row; OpenClaw's doctor moves the second to the first, and refuses to when both are there
SHARED = (('state/openclaw.sqlite', CELLS[0]), ('agents/main/agent/openclaw-agent.sqlite', CELLS[1]))


def _shared(databases):
    """(relative path, cell, store) of the shared auth store among {relative path: database}, or None."""
    for rel, cell in SHARED:
        if rel in databases:
            with _open(databases[rel]) as db:
                found = next((store for each, store in _stores(db) if each == cell), None)
            if found is not None:
                return rel, cell, found
    return None


def carry_signins(live, copies):
    """Today's sign-ins (live: {relative path: OpenClaw database}) into copies of those databases from before an
    OpenClaw update that go back in their place (machine/openclaw_update.py): a refresh token works once, so the
    copies' are used up after a refresh, and the owner would have to sign in again. The shared store goes whole into
    the row the copy keeps it in, wherever today's version keeps it (never a second row: OpenClaw's next update refuses
    to migrate then); a copy with none gets it in the place from before the move. Each other agent's own store goes
    where the copy has it. Raises OpenClawError when the copy has no place for it: the caller then keeps the current
    databases. How many stores it carried."""
    shared = _shared(live)
    carried = 0
    if shared:
        found = _shared(copies)
        rel, cell = found[:2] if found else SHARED[1]
        if rel not in copies:
            raise OpenClawError('the copy from before the update has no auth store to keep the sign-ins in')
        with _open(copies[rel], write=True) as db:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (cell[0],)).fetchone():
                raise OpenClawError(f'the copy from before the update has no {cell[0]} to keep the sign-ins in')
            db.execute(CELL_UPSERT[cell], (cell[4], json.dumps(shared[2], separators=(',', ':')), _ms()))
        carried = 1
    for rel in sorted(set(live) & set(copies) - {each for each, cell in SHARED}):
        with _open(live[rel]) as db:
            stores = _stores(db)
        with _open(copies[rel], write=True) as db:
            for cell, store in stores:
                if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (cell[0],)).fetchone():
                    carried += db.execute(CELL_SQL[cell][1], (json.dumps(store, separators=(',', ':')), _ms(), cell[4])).rowcount
    return carried

def _ms():
    return int(time.time() * 1000)


def tokens_for_openclaw(record):
    """A broker record as OpenClaw's profile fields."""
    return {'access': record['access_token'], 'refresh': record['refresh_token'], 'expires': int(record['expires_at']) * 1000,
            'accountId': record.get('account_id'), 'idToken': record.get('id_token')}
