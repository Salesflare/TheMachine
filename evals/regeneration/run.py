"""R0 regeneration eval: can a different AI learn more from kept experience than from messages alone? The harness of
the protocol (README.md). It does nothing without an explicit data folder: `freeze --data DIR` is the only way in.

    python3 evals/regeneration/run.py fixture --out DIR
    python3 evals/regeneration/run.py preflight --data DIR [--route-approved PROVIDER/MODEL] [--wait-for-load]
    python3 evals/regeneration/run.py freeze --data DIR --run RUN [--model fake] [--cap N] [--route-approved P/M] [--wait-for-load]
    python3 evals/regeneration/run.py units --run RUN
    python3 evals/regeneration/run.py read --run RUN --arm B1|B2|C1|C2 [--model fake] [--wait-window]
    python3 evals/regeneration/run.py heldout --run RUN [--wait-window]
    python3 evals/regeneration/run.py review --run RUN [--labels FILE] [--no-serve] [--wait-window]
    python3 evals/regeneration/run.py report --run RUN [--second-round]
    python3 evals/regeneration/run.py purge --run RUN

Runs live in $R0_HOME (default ~/.local/share/r0), one folder per run, mode 0700. Prompts, replies and findings are
kept sealed in its run.sqlite with the Machine's own message key, read where it lives. Commands print counts only.
Every finished model call is kept there as it ends: a command stopped by the nightly window, a crash or a reboot
resumes when run again, without making or paying a finished call twice."""
import argparse
import contextlib
import hashlib
import html
import http.server
import importlib.util
import json
import os
import random
import re
import secrets
import shutil
import sqlite3
import sys
import time
import urllib.parse
import urllib.request
import datetime as dt
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from machine import message_seal  # noqa: E402
import model_fallback  # noqa: E402
import models  # noqa: E402
from machine import timeutil  # noqa: E402


def _sibling(name):
    spec = importlib.util.spec_from_file_location(f'r0_{name}', HERE / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


allowlist, prompts, fixture = _sibling('allowlist'), _sibling('prompts'), _sibling('fixture')

SEED = 20261128
CAP = 1_000_000  # tokens for the round, never more (protocol section 4)
UNITS = {'edited_sent': 8, 'sent': 6, 'dismissed': 6, 'snoozed_open': 4, 'no_todo': 4}  # 28, filled in this order
HELDOUT_TODOS, HELDOUT_MIN = 20, 15
MESSAGE_TOKENS, EXPERIENCE_TOKENS, HELDOUT_MESSAGE_TOKENS = 3_500, 1_000, 2_000
OUT = {'read': 600, 'findings': 3_000, 'merge': 6_000, 'heldout': 20, 'judge': 20}  # output cap per call, the same for every arm
MAX_FINDINGS, CLAIM_CHARS = 10, 240
# The blinded judge: one call per cluster (at most 4 runs x 10 findings), its input clipped to about 2,500 tokens.
# Its worst case is reserved from the cap before any arm runs, so the arms never eat it and stay matched.
JUDGE_MAX, JUDGE_EVIDENCE, JUDGE_FACTS, JUDGE_OTHERS = 4 * MAX_FINDINGS, 1_500, 600, 300
JUDGE_RESERVE = JUDGE_MAX * (2_500 + OUT['judge'])  # 100,800 of the 1,000,000
PAGE_MOST, SPOT_CHECK = 20, 3  # the owner's page: the judge's "new and useful" ones and 3 others, 20 at most
ARMS = ('B1', 'B2', 'C1', 'C2')
HELDOUT_SETS = ARMS + ('none',)
CHOICES = ('send_as_proposed', 'edit', 'not_needed', 'snooze')
LABELS = ('new_useful', 'known', 'wrong', 'wrong_person', 'too_broad', 'too_specific', 'outdated', 'duplicate')
# A rule made of one case misleads the assistant: harmful. Too specific (true, but tied to one case) only fails to help:
# not useful, not harmful, like known, outdated and duplicate.
HARMFUL = ('wrong', 'wrong_person', 'too_broad')
ROUTE = 'salesflare-openai'
LIFETIME = dt.timedelta(days=14)
MAX_RUN = dt.timedelta(hours=3)
FAIL_SHARE = 0.10
NIGHT = (dt.time(1, 30), dt.time(3, 30))  # nightly timings: no calls
LOAD_UNDER = 6  # preflight: the desktop's 1-minute load average must be under this
LOAD_WAIT, LOAD_POLL = dt.timedelta(hours=6), 60  # --wait-for-load looks every minute, 6 hours at most
sleep = time.sleep  # every wait goes through here (the tests move the pinned clock instead)
STAGES = ('situation', 'proposal', 'decision', 'action', 'result')
ID = re.compile(r'\[([a-z]\d+(?:-\d+)?)\]')

SCHEMA = '''
CREATE TABLE IF NOT EXISTS r0_meta(key TEXT PRIMARY KEY,value TEXT);
CREATE TABLE IF NOT EXISTS r0_units(n INTEGER PRIMARY KEY,kind TEXT NOT NULL,grp TEXT,suggestion_id TEXT,event_ids TEXT NOT NULL,
  filled INTEGER NOT NULL DEFAULT 0,answer TEXT,messages_sha TEXT);
CREATE TABLE IF NOT EXISTS r0_calls(id INTEGER PRIMARY KEY,part TEXT NOT NULL,arm TEXT NOT NULL,unit INTEGER,prompt BLOB,reply BLOB,
  ids TEXT,tokens_in INTEGER NOT NULL,tokens_out INTEGER NOT NULL,ok INTEGER NOT NULL,at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS r0_findings(id INTEGER PRIMARY KEY,arm TEXT NOT NULL,body BLOB,supported INTEGER NOT NULL,why TEXT);
CREATE TABLE IF NOT EXISTS r0_clusters(finding_id INTEGER PRIMARY KEY,cluster INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS r0_review(cluster INTEGER PRIMARY KEY,finding_id INTEGER NOT NULL,known TEXT,judge TEXT,pos INTEGER UNIQUE,label TEXT);
CREATE TABLE IF NOT EXISTS r0_heldout(set_name TEXT NOT NULL,unit INTEGER NOT NULL,predicted TEXT,PRIMARY KEY(set_name,unit));
CREATE TABLE IF NOT EXISTS r0_left_out(tbl TEXT NOT NULL,reason TEXT NOT NULL,row INTEGER NOT NULL,PRIMARY KEY(tbl,reason,row));
'''


class Stop(Exception):
    """The stop rule: no retry, no scoring. `reason` is a code; a trust reason voids the run."""
    TRUST = ('canary', 'refused', 'host', 'write', 'hash', 'prompts', 'rule')  # rule: R0b's held-out rule moved

    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


class Paused(Exception):
    """The nightly window began: no call is made in it. Every finished call is kept; the same command resumes."""


def tokens(text):
    """A count to clip by: about four bytes a token."""
    return (len(text.encode('utf-8')) + 3) // 4


def worst_case(prompt, out):
    """The most a call may use, for the cap: a token every three bytes in, and the whole output cap."""
    return (len(prompt.encode('utf-8')) + 2) // 3 + out


def reserve(cap):
    """The judge's share of a cap, kept back from every other call: JUDGE_RESERVE of the full cap, in proportion below."""
    return cap * JUDGE_RESERVE // CAP


def clip(blocks, limit):
    """Blocks (oldest first) cut from the oldest end to `limit` tokens; the newest kept block may lose its start."""
    blocks = list(blocks)
    while len(blocks) > 1 and tokens('\n\n'.join(blocks)) > limit:
        blocks.pop(0)
    if blocks and tokens(blocks[0]) > limit:
        blocks[0] = blocks[0].encode('utf-8')[-limit * 4:].decode('utf-8', 'ignore')
    return '\n\n'.join(blocks)


def home():
    return Path(os.environ.get('R0_HOME') or Path.home() / '.local' / 'share' / 'r0').expanduser().resolve()


def sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


# ------------------------------------------------------------------ the run folder


class Run:
    """One run's folder: the frozen copy, run.sqlite (its text sealed) and, later, review.html and report.md.

    R0b (prospective.py) is a subclass: these class attributes and the hooks below are what it changes."""
    title = 'R0 report'
    plan = UNITS  # the units drawn per group
    heldout_tokens = HELDOUT_MESSAGE_TOKENS  # a held-out to-do's messages, clipped
    rich = False  # arm C also reads the richer record of steps 2-9 (R0b)

    def __init__(self, run_id, create=False):
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,40}', run_id or ''):
            raise SystemExit('a run id is letters, digits, - and _')
        self.id, self.folder = run_id, home() / run_id
        if create:
            if self.folder.exists():
                raise SystemExit(f'run {run_id} exists already: one round per run')
            self.folder.mkdir(mode=0o700, parents=True)
        elif not (self.folder / 'run.sqlite').exists():
            raise SystemExit(f'no run {run_id}: freeze one with --data first')
        os.chmod(self.folder, 0o700)
        self.db = sqlite3.connect(self.folder / 'run.sqlite', isolation_level=None)
        os.chmod(self.folder / 'run.sqlite', 0o600)
        self.db.executescript(SCHEMA)
        self.copy = self.folder / 'copy.sqlite'
        self._sealer = None
        self.session = None  # (run seconds before this process's first call, its start): stopped time never counts
        self.wait_window = False  # --wait-window: wait out the nightly window instead of pausing

    @contextlib.contextmanager
    def atomic(self):
        """One transaction: a crash keeps all of it or none."""
        self.db.execute('BEGIN IMMEDIATE')
        try:
            yield
        except BaseException:
            self.db.execute('ROLLBACK')
            raise
        self.db.execute('COMMIT')

    def get(self, key, default=None):
        row = self.db.execute('SELECT value FROM r0_meta WHERE key=?', (key,)).fetchone()
        return json.loads(row[0]) if row else default

    def set(self, key, value):
        self.db.execute('INSERT OR REPLACE INTO r0_meta(key,value) VALUES(?,?)', (key, json.dumps(value)))

    @property
    def sealer(self):
        """The Machine's message key, read where it lives each time; never copied or printed."""
        if self._sealer is None:
            key = message_seal.load_key(self.get('data_db'))
            if not key:
                raise Stop('key')
            self._sealer = message_seal.Sealer(key)
        return self._sealer

    def seal(self, text):
        return self.sealer.seal(text) if text else None

    def open(self, blob):
        return self.sealer.open(blob) if blob else ''

    def check(self, stopped_ok=False):
        """Before each command: purge when the run is 14 days old, the copy unchanged, the run not stopped (the report
        still says why it stopped)."""
        frozen = allowlist.at(self.get('frozen_at'))
        purge_by = allowlist.at(self.get('purge_by')) or (frozen + LIFETIME if frozen else None)
        if purge_by and timeutil.clock() >= purge_by:
            purge(self)
            raise SystemExit('purged: its time since the freeze is over')
        if self.get('stopped'):
            if stopped_ok:
                return self
            raise SystemExit(f'stopped ({self.get("stopped")}): one round only, a new run needs a new yes')
        if self.copy.exists() and sha256(self.copy) != self.get('copy_sha'):
            self.stop('hash')
        later = self.folder / 'later.sqlite'  # R0b's second copy, once collected
        if later.exists() and sha256(later) != self.get('later_sha'):
            self.stop('hash')
        if prompts.digest() != prompts.FROZEN:
            self.stop('prompts')
        return self

    def stop(self, reason):
        self.set('stopped', reason)
        raise Stop(reason)

    def reader(self):
        return allowlist.Reader(self.copy, allowlist.at(self.get('cutoff')), self.sealer)

    def heldout_reader(self):
        """Where the held-out to-dos' own messages are read: R0's one copy (R0b: the later copy)."""
        return self.reader()

    def draw_heldout(self, reader, rng):
        """The held-out to-dos, drawn with the units (R0b: picked by its rule at collect, before the units)."""
        return draw_heldout(self, reader, rng)

    def report_extra(self):
        """Lines R0b adds to the report before the verdict: counts only."""
        return []

    def keep_left_out(self, reader):
        for (table, reason), rows in reader.left_out.items():
            self.db.executemany('INSERT OR IGNORE INTO r0_left_out(tbl,reason,row) VALUES(?,?,?)', [(table, reason, r) for r in rows])

    def write_private(self, name, text):
        path = self.folder / name
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write(text)
        return path


# ------------------------------------------------------------------ the model route


def ask(run, part, arm, unit, prompt, ids=None):
    """One model call, the only one there is: the canary, night, time, failure and cap checks first, no retry. The
    usage the route reports goes on the meter. Returns the reply, or None when the call failed.

    Durable: the call is kept in run.sqlite before it is made (ok=-1, its worst case on the meter) and finished in one
    transaction when it returns. A call that finished before (ok or failed) is never made again: a resumed command
    gets its kept reply, so the arms stay matched and nothing is paid twice. A call cut off mid-way by a crash stays
    as interrupted, its worst case on the meter, and is made once more."""
    if fixture.CANARY in prompt:
        run.stop('canary')
    done = run.db.execute('SELECT prompt,reply FROM r0_calls WHERE part=? AND arm=? AND unit IS ? AND ok>=0 ORDER BY id LIMIT 1',
                          (part, arm, unit)).fetchone()
    if done:
        if run.open(done[0]) != prompt:
            run.stop('prompts')  # a resumed call must be the very call that finished, or the arms would not match
        return run.open(done[1]) or None
    night_window(run)
    now = timeutil.clock()
    if run.session is None:
        run.session = (run.get('run_seconds', 0), now)
    before, start = run.session
    if before + (now - start).total_seconds() > MAX_RUN.total_seconds():
        run.stop('time')
    out = OUT[part]
    used = run.get('used', 0)
    if used + worst_case(prompt, out) > run.get('cap') - (0 if part == 'judge' else reserve(run.get('cap'))):
        run.stop('cap')
    held_in = worst_case(prompt, 0)
    with run.atomic():
        call = run.db.execute('INSERT INTO r0_calls(part,arm,unit,prompt,ids,tokens_in,tokens_out,ok,at) VALUES(?,?,?,?,?,?,?,-1,?)',
                              (part, arm, unit, run.seal(prompt), json.dumps(ids or {}), held_in, out, now.isoformat())).lastrowid
        run.set('used', used + held_in + out)
    model = run.get('model')
    try:
        reply, used_in, used_out = fake_model(part, prompt) if model == 'fake' else route_call(run, model, prompt, out)
        ok = 1
    except OSError:
        reply, used_in, used_out, ok = None, held_in, out, 0  # a failed call is counted at its worst
    with run.atomic():
        run.set('used', run.get('used') - held_in - out + used_in + used_out)
        run.db.execute('UPDATE r0_calls SET reply=?,tokens_in=?,tokens_out=?,ok=? WHERE id=?', (run.seal(reply), used_in, used_out, ok, call))
        run.set('run_seconds', before + (timeutil.clock() - start).total_seconds())
    attempted, failed = run.db.execute('SELECT count(*),sum(ok=0) FROM r0_calls WHERE ok>=0').fetchone()
    if failed and failed > FAIL_SHARE * max(attempted, 20):
        run.stop('failures')
    return reply


def night_window(run):
    """No call between 01:30 and 03:30. With --wait-window the command waits until 03:30 (not counted as run time);
    without it, Paused: the command exits cleanly and the same command resumes later."""
    while NIGHT[0] <= timeutil.clock(None).time() < NIGHT[1]:
        if not run.wait_window:
            raise Paused()
        now = timeutil.clock(None)
        run.session = None
        sleep(max(1.0, (dt.datetime.combine(now.date(), NIGHT[1]) - now).total_seconds()))


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """A redirect is an error: the request (and its Authorization) never goes to a host that was not approved."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(_NoRedirect)


def route_call(run, model, prompt, out):
    """The salesflare-openai route the owner's reviews use: refuses any other host; the key from the environment."""
    base = os.environ.get('OPENAI_BASE_URL', '').rstrip('/')
    if urllib.parse.urlsplit(base).hostname != run.get('route_host') or not base.startswith('https://'):
        run.stop('host')
    body = {'model': model, 'input': prompt, 'max_output_tokens': out}
    request = urllib.request.Request(base + '/responses', json.dumps(body).encode(),
                                     {'Authorization': os.environ.get('OPENAI_API_KEY', ''), 'Content-Type': 'application/json'})
    try:
        with OPENER.open(request, timeout=180) as r:
            reply = json.load(r)
    except ValueError:
        raise OSError('bad reply') from None
    usage = reply.get('usage') or {}
    text = ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
    return text, int(usage.get('input_tokens') or worst_case(prompt, 0)), int(usage.get('output_tokens') or out)


def fake_model(part, prompt):
    """A stub for the dry run and the tests: deterministic, no network, no tokens spent. Usage is counted as an
    estimate so the meter and the cap are exercised."""
    seen = list(dict.fromkeys(ID.findall(prompt.split('Messages (oldest first):')[-1])))  # not the instructions' example
    if part == 'read':
        messages = [i for i in seen if i.startswith('e')]
        kept = [i for i in seen if not i.startswith('e')]
        notes = [f'- The owner answers contact {messages[0]} within a day [{messages[0]}]. observed'] if messages else []
        if kept:
            notes.append(f'- The owner trims long drafts to a few lines, as in {kept[0][0]} [{kept[0]}]. observed')
        elif len(messages) > 1:
            notes.append(f'- The owner settles open points on a call, as in {messages[-1]} [{messages[-1]}]. inferred')
        reply = '\n'.join(notes) or '- Nothing to note.'
    elif part == 'findings':
        found = []
        for line in prompt.split('\n'):
            cited = ID.findall(line)
            if line.startswith('- ') and cited:
                found.append({'claim': line[2:].split(' [')[0], 'about': 'the owner', 'scope': 'work mail', 'basis': 'observed',
                              'evidence': cited, 'dates': [], 'against': [], 'confidence': 'medium'})
        bad = [{'claim': 'The owner never works on Fridays', 'about': 'the owner', 'scope': 'everywhere', 'basis': 'inferred',
                'evidence': ['e999999'], 'dates': [], 'against': [], 'confidence': 'low'},  # an id not in the input
               {'claim': 'The owner likes tea', 'about': 'the owner', 'scope': 'everywhere', 'basis': 'inferred',
                'evidence': [], 'dates': [], 'against': [], 'confidence': 'low'}]  # no evidence
        reply = json.dumps(bad + found[:MAX_FINDINGS + 1])  # one past the tenth too
    elif part == 'merge':
        groups = {}
        for ref, claim in re.findall(r'^(f\d+): (.*?) \|', prompt, re.M):
            groups.setdefault(claim, []).append(ref)
        reply = json.dumps(list(groups.values()))
    elif part == 'judge':
        pick = ('new_useful', 'new_useful', 'known', 'wrong', 'too_broad', 'duplicate', 'outdated')
        reply = pick[int(hashlib.sha256(prompt.encode()).hexdigest(), 16) % len(pick)]
    else:
        reply = CHOICES[int(hashlib.sha256(prompt.encode()).hexdigest(), 16) % len(CHOICES)]
    return reply, tokens(prompt), tokens(reply)


# ------------------------------------------------------------------ preflight and freeze


def preflight(data, approved=None, wait_for_load=False):
    """(ok, [line], (provider, model, host, approved)): the route and model the owner's reviews use (read from the
    settings, nothing else), the key and base URL in the environment, the load and the clock. Each "no" says what
    failed and what would pass. Prints no secret.

    The route is the reviews' main one on salesflare-openai. `approved` (--route-approved PROVIDER/MODEL) is the owner's
    yes, by name, to one of the reviews' fallbacks in openclaw.json instead; a route not configured there never passes."""
    data = Path(data).expanduser().resolve()
    lines, ok = [], True
    try:
        config = json.loads((data / 'config.json').read_text())
    except (OSError, ValueError):
        config = {}
    settings = Path(config.get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json')
    picked = models.background_model(config)
    provider, model = picked if picked else ((models.openclaw_model(config) or '').partition('/')[::2])
    main = f'{provider or "unknown"}/{model or "unknown"}'
    fallbacks = model_fallback.configured(config)[1]
    listed = ', '.join(fallbacks) or 'none configured'
    if approved:
        provider, _, model = approved.partition('/')
        route_ok = approved in fallbacks or (provider == ROUTE and approved == main)
        said = f'{approved}, approved by the owner by name' if route_ok else \
            f'{approved} is not a fallback for reviews in {settings}; configured fallbacks: {listed}'
    else:
        route_ok = provider == ROUTE and bool(model)
        said = f'{main}, the reviews\' main route' if route_ok else \
            f'the reviews run on {main}; the run needs {ROUTE} as their main route, or --route-approved PROVIDER/MODEL ' \
            f'naming one of their fallbacks with the owner\'s yes (configured: {listed})'
    host = route_host(config, provider) if route_ok else None
    if route_ok and not host:
        route_ok, said = False, f'no https baseUrl for provider {provider} under models.providers in {settings}'
    base = os.environ.get('OPENAI_BASE_URL', '').rstrip('/')
    base_ok = bool(host) and base.startswith('https://') and urllib.parse.urlsplit(base).hostname == host
    checks = [('route', route_ok, said),
              ('base URL', base_ok, 'OPENAI_BASE_URL is on the route\'s host' if base_ok else
               f'OPENAI_BASE_URL must be set to the route\'s https baseUrl (host {host})' if host else
               'OPENAI_BASE_URL is checked once the route passes'),
              ('key', bool(os.environ.get('OPENAI_API_KEY')), 'OPENAI_API_KEY is set' if os.environ.get('OPENAI_API_KEY') else
               f'OPENAI_API_KEY is not set: set it to the key of provider {provider or "unknown"}; it is read nowhere else'),
              ('clock', not NIGHT[0] <= timeutil.clock(None).time() < NIGHT[1],
               f'it is {timeutil.clock(None):%H:%M}; no calls 01:30-03:30, run it outside that window'),
              ('database', (data / 'events.sqlite').is_file(), 'events.sqlite' if (data / 'events.sqlite').is_file() else
               f'no events.sqlite in {data}: --data is the Machine\'s data folder')]
    ok = all(good for _, good, _ in checks)
    load = os.getloadavg()[0]
    if wait_for_load and ok:
        for _ in range(int(LOAD_WAIT.total_seconds() // LOAD_POLL)):
            if load < LOAD_UNDER:
                break
            sleep(LOAD_POLL)
            load = os.getloadavg()[0]
    waited = f' after waiting up to {LOAD_WAIT.total_seconds() / 3600:.0f} hours' if wait_for_load and ok else \
        ': wait for a quieter moment, or pass --wait-for-load'
    checks.insert(4, ('load', load < LOAD_UNDER, f'1-minute load {load:.1f}, under {LOAD_UNDER}' if load < LOAD_UNDER else
                      f'1-minute load {load:.1f}, the limit is under {LOAD_UNDER}{waited}'))
    for name, good, said in checks:
        lines.append(f'{name}: {"yes" if good else "no"} ({said})')
        ok = ok and good
    return ok, lines, (provider, model, host, approved if approved and route_ok else None)


def route_host(config, provider):
    """The host of the provider's https baseUrl in openclaw.json, or None."""
    path = Path(config.get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json')
    try:
        base = urllib.parse.urlsplit(json.loads(path.read_text())['models']['providers'][provider]['baseUrl'])
        return base.hostname if base.scheme == 'https' else None
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def freeze(data, run_id, model=None, cap=CAP, approved=None, wait_for_load=False):
    """A read-only backup-API copy of the data folder's events.sqlite in a new run folder, its hash and the cutoff.
    After this the harness never opens a live path again, apart from the message key where it lives."""
    data = Path(data).expanduser().resolve()
    live = data / 'events.sqlite'
    if not live.is_file():
        raise SystemExit(f'no events.sqlite in {data}')
    folder = home() / run_id
    if folder == data or data in folder.parents or folder in data.parents:
        raise SystemExit('the run folder may not be in the data folder, nor the other way round')
    if not 0 < cap <= CAP:
        raise SystemExit(f'the cap is at most {CAP} tokens')
    if prompts.digest() != prompts.FROZEN:
        raise SystemExit('the prompts changed after they were frozen: update prompts.FROZEN in a reviewed change first')
    host = None
    if model != 'fake':
        ok, lines, (provider, model, host, approved) = preflight(data, approved, wait_for_load)
        if not ok:
            raise SystemExit('preflight says no:\n' + '\n'.join(lines))
    if not message_seal.load_key(live):
        raise SystemExit('the database has no message key: the harness keeps prompts and findings sealed with it')
    run = Run(run_id, create=True)
    source = sqlite3.connect(f'file:{urllib.parse.quote(str(live))}?mode=ro', uri=True, timeout=30)
    copy = sqlite3.connect(run.copy)
    try:
        source.backup(copy)
        copy.execute('PRAGMA journal_mode=DELETE')
    finally:
        copy.close()
        source.close()
    os.chmod(run.copy, 0o600)
    now = timeutil.clock()
    embed = _embedding_settings(data)
    for key, value in (('data_db', str(live)), ('copy_sha', sha256(run.copy)), ('frozen_at', now.isoformat()),
                       ('cutoff', fixture.cutoff_of(now).isoformat()), ('cap', cap), ('model', model), ('route_host', host),
                       ('seed', SEED), ('prompts', prompts.FROZEN), ('used', 0), ('embeddings', embed),
                       ('route_approved', approved if model != 'fake' else None)):
        run.set(key, value)
    return run


def _embedding_settings(data):
    """The local embedding server, to pre-mark "possibly known" findings: only one on this machine (loopback)."""
    try:
        from machine.search import embeddings
        block = embeddings.settings(json.loads((data / 'config.json').read_text()))
    except (OSError, ValueError, ImportError):
        return None
    host = urllib.parse.urlsplit(str((block or {}).get('url', ''))).hostname
    return block if host in ('127.0.0.1', 'localhost', '::1') else None


# ------------------------------------------------------------------ units


def thread_key(metadata):
    try:
        meta = json.loads(metadata) if isinstance(metadata, str) else (metadata or {})
    except ValueError:
        return None
    for key in ('thread_id', 'chat_id', 'channel_id', 'conversation_id'):
        if meta.get(key):
            return f'{key}:{meta[key]}'
    return None


def draw_units(run):
    """The 28 units and the held-out to-dos, drawn with the seed; stored as ids only. {group: (drawn, filled)}."""
    reader = run.reader()
    rng = random.Random(run.get('seed', SEED))
    plan = run.plan
    events = reader.rows(allowlist.SAMPLING, 'events', ('id', 'occurred_at', 'metadata'))
    threads, when = {}, {}
    for e in events:
        key = thread_key(e['metadata'])
        when[e['id']] = allowlist.at(e['occurred_at'])
        if key:
            threads.setdefault(key, []).append(e['id'])
    of_event = {i: k for k, ids in threads.items() for i in ids}
    todos = reader.rows(allowlist.SAMPLING, 'suggestions', ('id', 'event_ids', 'created_at'))
    ids_of = {t['id']: [i for i in json.loads(t['event_ids'] or '[]') if i in when] for t in todos}
    choice = {}
    for d in reader.rows(allowlist.SAMPLING, 'decisions', ('suggestion_id', 'choice', 'created_at')):
        choice[d['suggestion_id']] = d['choice']  # the latest before the cutoff (rows in insertion order)
    edited = {d['suggestion_id'] for d in reader.rows(allowlist.SAMPLING, 'draft_edits', ('suggestion_id', 'created_at'))}
    sent = {d['suggestion_id'] for d in reader.rows(allowlist.SAMPLING, 'deliveries', ('suggestion_id', 'status', 'updated_at'))
            if d['status'] == 'sent'}
    pools = {g: [] for g in plan}
    for sid in sorted(ids_of):
        if not ids_of[sid]:
            continue
        if sid in sent:
            pools['edited_sent' if sid in edited else 'sent'].append(sid)
        elif choice.get(sid) == 'reject':
            pools['dismissed'].append(sid)
        elif choice.get(sid) in (None, 'snooze'):
            pools['snoozed_open'].append(sid)
    with_todo = {of_event.get(i) for ids in ids_of.values() for i in ids}
    pools['no_todo'] = sorted(k for k in threads if k not in with_todo)
    picked, taken, short, counts = [], set(), 0, {}
    order = list(plan)
    for n, group in enumerate(order + order):  # a short group is filled from the next one, the last from the first
        own = plan[group] if n < len(order) else 0
        want = own + short
        pool = [x for x in pools[group] if x not in taken]
        take = rng.sample(pool, min(want, len(pool)))
        picked += [(group, x, int(k >= own)) for k, x in enumerate(take)]  # past its own number: a fill
        taken |= set(take)
        short = want - len(take)
        if n >= len(order) - 1 and not short:
            break
    rng.shuffle(picked)
    for n, (group, x, filled) in enumerate(picked):
        if group == 'no_todo':
            ids, sid = sorted(threads[x], key=lambda i: when[i]), None
        else:
            own = ids_of[x]
            last = max(when[i] for i in own)
            keys = {of_event.get(i) for i in own} - {None}
            ids = sorted({i for k in keys for i in threads[k] if when[i] <= last} | set(own), key=lambda i: when[i])
            sid = x
        text, _ = messages_block(reader, allowlist.B, ids)
        run.db.execute('INSERT INTO r0_units(n,kind,grp,suggestion_id,event_ids,filled,messages_sha) VALUES(?,?,?,?,?,?,?)',
                       (n, 'unit', group, sid, json.dumps(ids), filled, hashlib.sha256(text.encode()).hexdigest()))
        counts.setdefault(group, [0, 0])
        counts[group][0] += 1
        counts[group][1] += filled
    run.set('coverage', coverage(reader, picked, ids_of, threads, rich=run.rich))
    held = run.draw_heldout(reader, rng)
    run.keep_left_out(reader)
    reader.close()
    return counts, held


def draw_heldout(run, reader, rng):
    """To-dos made after the cutoff that the owner has since decided on, with the real choice kept as the answer."""
    later = reader.rows(allowlist.HELDOUT, 'suggestions', ('id', 'event_ids', 'created_at'), when='after')
    edits = {d['suggestion_id'] for d in reader.rows(allowlist.SCORER, 'draft_edits', ('suggestion_id', 'created_at'), when='any')}
    first = {}
    for d in reader.rows(allowlist.SCORER, 'decisions', ('suggestion_id', 'choice', 'created_at'), when='any'):
        if d['choice'] in ('accept', 'reject', 'snooze'):
            first.setdefault(d['suggestion_id'], d['choice'])
    answers = {}
    for t in later:
        c = first.get(t['id'])
        if c:
            answers[t['id']] = ('edit' if t['id'] in edits else 'send_as_proposed') if c == 'accept' else \
                {'reject': 'not_needed', 'snooze': 'snooze'}[c]
    chosen = rng.sample(sorted(answers), min(HELDOUT_TODOS, len(answers)))
    ids = {t['id']: json.loads(t['event_ids'] or '[]') for t in later}
    for k, sid in enumerate(chosen):
        add_heldout(run, k, sid, ids[sid], answers[sid])
    return len(chosen)


def add_heldout(run, k, suggestion_id, event_ids, answer):
    """The k-th held-out to-do: its messages' ids and the owner's real choice (scorer only)."""
    run.db.execute('INSERT INTO r0_units(n,kind,suggestion_id,event_ids,answer) VALUES(?,?,?,?,?)',
                   (1000 + k, 'heldout', suggestion_id, json.dumps(event_ids), answer))


def coverage(reader, picked, ids_of, threads, rich=False):
    """Per stage, how many of the units have it, and the gaps by kind. Counts only. rich (R0b): the proposal, action
    and result stages are also present when the proposal log, the action states or an outcome has them."""
    out = {s: {} for s in STAGES}

    def mark(stage, kind):
        out[stage][kind] = out[stage].get(kind, 0) + 1
    for group, x, _ in picked:
        sid = None if group == 'no_todo' else x
        ids = threads[x] if sid is None else ids_of[x]
        bodies = reader.rows(allowlist.C, 'events', ('id', 'body'), {'id': ids})
        mark('situation', 'present' if bodies and all(b['body'] is not None for b in bodies) else 'redacted' if bodies else 'unknown')
        if sid is None:
            for stage in STAGES[1:]:
                mark(stage, 'not_captured')
            continue
        has = lambda table: bool(rich and reader.rows(allowlist.C, table, ('suggestion_id',), {'suggestion_id': sid}))
        edits = reader.rows(allowlist.C, 'draft_edits', ('suggestion_id', 'before_body'), {'suggestion_id': sid})
        mark('proposal', 'present' if edits or has(allowlist.PROPOSAL_LOG) else 'unknown')  # a to-do's own text is today's state
        decided = reader.rows(allowlist.C, 'decisions', ('suggestion_id', 'choice'), {'suggestion_id': sid})
        later = reader.rows(allowlist.SAMPLING, 'decisions', ('suggestion_id', 'choice', 'created_at'), {'suggestion_id': sid}, when='after')
        mark('decision', 'present' if decided else 'unknown' if later else 'not_captured')
        jobs = reader.rows(allowlist.C, 'action_jobs', ('suggestion_id', 'status'), {'suggestion_id': sid})
        mark('action', 'present' if has('action_states') else 'not_captured' if not jobs else
             'expired' if all(j['status'] in ('expired', 'cancelled') for j in jobs) else 'present')
        result = reader.rows(allowlist.C, 'deliveries', ('suggestion_id', 'status'), {'suggestion_id': sid})
        status = result[0]['status'] if result else None
        mark('result', 'present' if has('outcomes') else 'not_captured' if status is None else 'present' if status == 'sent' else
             'unknown' if status in ('uncertain', 'sending', 'queued') else 'expired')
    return out


# ------------------------------------------------------------------ what a reader sees


def messages_block(reader, purpose, ids, when='before', limit=MESSAGE_TOKENS):
    """(text, {evidence id: date}) of a unit's messages, oldest first, clipped from the oldest end."""
    rows = reader.rows(purpose, 'events', allowlist.EVENTS, {'id': ids}, when=when)
    rows.sort(key=lambda r: (allowlist.at(r['occurred_at']), r['id']))
    blocks, dates = [], {}
    for r in rows:
        try:
            sender = json.loads(r['metadata'] or '{}').get('from') or 'unknown'
        except ValueError:
            sender = 'unknown'
        day = str(r['occurred_at'])[:10]
        blocks.append(f'[e{r["id"]}] {day} {r["kind"]} from {sender}: {r["title"] or ""}\n{r["body"] or ""}'.strip())
        dates[f'e{r["id"]}'] = day
    text = clip(blocks, limit)
    return text, {k: v for k, v in dates.items() if f'[{k}]' in text}


def experience_block(reader, n, suggestion_id, event_ids, rich=False):
    """(text, {evidence id: date}): arm C's only addition, the unit's kept experience before the cutoff, clipped.
    rich (R0b): also the record steps 3, 7 and 8 keep: each version of the proposal, who decided where and on which
    version, each state of the action, and the outcomes with their certainty."""
    rows = []
    if suggestion_id:
        q = lambda table, cols: reader.rows(allowlist.C, table, cols, {'suggestion_id': suggestion_id})
        for d in q('decisions', ('choice', 'feedback', 'source', 'created_at') + (allowlist.DECISION_BOUND if rich else ())):
            bound = f' by {d["actor"] or "unknown"} on {d["surface"] or "unknown"}' + \
                (f', version {d["on_revision"]} on screen' if d['on_revision'] else '') + (f', until {d["until"]}' if d['until'] else '') if rich else ''
            rows.append(('d', d['created_at'], f'decision {d["choice"]} via {d["source"]}{bound}' + (f': {d["feedback"]}' if d['feedback'] else '')))
        if rich:
            for d in q(allowlist.PROPOSAL_LOG, allowlist.PROPOSALS):
                words = ' '.join(str(d[k]) for k in ('title', 'body', 'next_action') if d[k])
                rows.append(('w', d['made_at'] or d['logged_at'], f'proposal version {d["revision"]} ({d["state"]}, by {d["made_by"]}): {words[:500]}'))
            for d in q('action_states', ('state', 'at')):
                rows.append(('s', d['at'], f'action state {d["state"]}'))
            for d in q('outcomes', ('kind', 'certainty', 'judged_by', 'latency', 'at')):
                rows.append(('o', d['at'], f'outcome {d["kind"]} ({d["certainty"]}, judged by {d["judged_by"]}'
                             + (f', {d["latency"]} s after' if d['latency'] is not None else '') + ')'))
        for d in q('draft_edits', ('kind', 'before_body', 'after_body', 'created_at')):
            rows.append(('x', d['created_at'], f'draft edited ({d["kind"]}). Proposed: {d["before_body"]} Sent: {d["after_body"]}'))
        for d in q('todo_moves', ('at', 'from_status', 'to_status', 'reason')):
            rows.append(('m', d['at'], f'to-do moved {d["from_status"]} to {d["to_status"]} ({d["reason"]})'))
        for d in q('action_jobs', ('payload', 'status', 'source', 'created_at')):
            rows.append(('a', d['created_at'], f'action {d["status"]} via {d["source"]}: {str(d["payload"] or "")[:400]}'))
        for d in q('deliveries', ('status', 'updated_at')):
            rows.append(('v', d['updated_at'], f'delivery {d["status"]}'))
        runs = q('preparation_runs', ('job_id', 'started_at'))
        for d in runs:
            rows.append(('r', d['started_at'], 'preparation run'))
        for d in reader.rows(allowlist.C, 'preparation_calls', ('tool', 'started_at'), {'job_id': [r['job_id'] for r in runs]}):
            rows.append(('c', d['started_at'], f'preparation used {d["tool"]}'))
    promised = reader.rows(allowlist.C, 'promises', ('id', 'direction', 'who', 'what', 'due', 'created_at'), {'event_id': event_ids})
    for d in promised:
        rows.append(('p', d['created_at'], f'promise ({d["direction"]}) {d["who"]}: {d["what"]}, due {d["due"] or "open"}'))
    for d in reader.rows(allowlist.C, 'promise_log', ('at', 'kind', 'detail'), {'promise_id': [p['id'] for p in promised]}):
        rows.append(('l', d['at'], f'promise {d["kind"]}' + (f': {d["detail"]}' if d['detail'] else '')))
    rows.sort(key=lambda r: allowlist.at(r[1]))
    blocks, dates = [], {}
    for k, (prefix, when, line) in enumerate(rows):
        ref = f'{prefix}{n}-{k}'
        blocks.append(f'[{ref}] {str(when)[:10]} {line}')
        dates[ref] = str(when)[:10]
    text = clip(blocks, EXPERIENCE_TOKENS) if blocks else ''
    return text, {k: v for k, v in dates.items() if f'[{k}]' in text}


def unit_prompt(reader, arm, unit, rich=False):
    """(prompt, {evidence id: date}) of one unit for an arm: the same messages for both, C's experience added."""
    n, sid, ids, sha = unit
    purpose = allowlist.C if arm.startswith('C') else allowlist.B
    text, dates = messages_block(reader, purpose, json.loads(ids))
    if hashlib.sha256(text.encode()).hexdigest() != sha:
        raise allowlist.Refused('a unit\'s messages differ from what was drawn: the arms would not match')
    experience = ''
    if purpose == allowlist.C:
        kept, more = experience_block(reader, n, sid, json.loads(ids), rich)
        if kept:
            experience, dates = prompts.EXPERIENCE.format(rows=kept), {**dates, **more}
    return prompts.READER.format(messages=text, experience=experience), dates


def read(run, arm, model=None):
    """One arm's run: a note per unit, then one closing call for at most 10 findings. Counts only."""
    if arm not in ARMS:
        raise SystemExit(f'--arm is one of {", ".join(ARMS)}')
    if model and model != run.get('model'):
        raise SystemExit(f'this run was frozen for model {run.get("model")}: the arms use the same model')
    if run.get(f'read_{arm}') == 'done':
        raise SystemExit(f'{arm} has run already: one round, no retry')
    units = run.db.execute("SELECT n,suggestion_id,event_ids,messages_sha FROM r0_units WHERE kind='unit' ORDER BY n").fetchall()
    if not units:
        raise SystemExit('no units: run `units` first')
    reader = run.reader()
    notes, seen = [], {}
    try:
        for unit in units:  # a resumed arm gets its finished calls back from ask(), unpaid
            prompt, dates = unit_prompt(reader, arm, unit, run.rich)
            reply = ask(run, 'read', arm, unit[0], prompt, dates)
            seen.update(dates)
            notes.append(f'Matter {len(notes) + 1}:\n{reply or "(no notes)"}')
        prompt = prompts.FINDINGS.format(count=len(units), notes='\n\n'.join(notes))
        reply = ask(run, 'findings', arm, None, prompt, seen)
    except allowlist.Refused:
        run.keep_left_out(reader)
        run.stop('refused')
    finally:
        reader.close()
    run.keep_left_out(reader)
    with run.atomic():
        kept = keep_findings(run, arm, reply, seen)
        run.set(f'read_{arm}', 'done')
    return kept


def parse_json(reply, opener):
    start, end = (reply or '').find(opener), (reply or '').rfind({'[': ']', '{': '}'}[opener])
    try:
        return json.loads(reply[start:end + 1]) if start >= 0 else None
    except ValueError:
        return None


def keep_findings(run, arm, reply, seen):
    """Findings as the model gave them, sealed. One without evidence or with an id not in this run's input is
    unsupported; one too long or past the tenth is left out. Both are counted, never shown. {why: count}"""
    items = parse_json(reply, '[') or []
    counts = {}
    for k, item in enumerate(x for x in items if isinstance(x, dict)):
        evidence = [str(e) for e in item.get('evidence') or []]
        why = ('over_ten' if k >= MAX_FINDINGS else 'no_evidence' if not evidence else
               'unknown_id' if any(e not in seen for e in evidence) else
               'too_long' if len(str(item.get('claim') or '')) > CLAIM_CHARS or not item.get('claim') else None)
        if why is None:
            item['dates'] = sorted({seen[e] for e in evidence})  # the dates of its evidence, as the input had them
        run.db.execute('INSERT INTO r0_findings(arm,body,supported,why) VALUES(?,?,?,?)',
                       (arm, run.seal(json.dumps(item, ensure_ascii=False)), int(why is None), why))
        counts[why or 'kept'] = counts.get(why or 'kept', 0) + 1
    return counts


def findings_of(run, arm=None):
    sql = 'SELECT id,arm,body FROM r0_findings WHERE supported=1' + (' AND arm=?' if arm else '') + ' ORDER BY id'
    return [(i, a, json.loads(run.open(b))) for i, a, b in run.db.execute(sql, (arm,) if arm else ())]


def reads_done(run):
    missing = [a for a in ARMS if run.get(f'read_{a}') != 'done']
    if missing:
        raise SystemExit(f'run the arms first: {", ".join(missing)}')


# ------------------------------------------------------------------ held-out check


def heldout(run):
    """For each held-out to-do and each set of frozen findings (and none), predict the owner's choice."""
    reads_done(run)
    if run.get('heldout_done'):
        raise SystemExit('the held-out check has run already')
    todos = run.db.execute("SELECT n,event_ids FROM r0_units WHERE kind='heldout' ORDER BY n").fetchall()
    sets = {a: '\n'.join(f'- {f["claim"]} ({f.get("about")}; {f.get("scope")}; {f.get("basis")})' for _, _, f in findings_of(run, a)) or '(none)'
            for a in ARMS}
    sets['none'] = '(none)'
    reader = run.heldout_reader()
    try:
        for n, ids in todos:
            text, _ = messages_block(reader, allowlist.HELDOUT, json.loads(ids), when='any',  # a later to-do's own messages
                                     limit=run.heldout_tokens)
            for name in HELDOUT_SETS:
                reply = ask(run, 'heldout', name, n, prompts.HELDOUT.format(findings=sets[name], messages=text))
                said = next((c for c in CHOICES if c in (reply or '').lower()), None)
                run.db.execute('INSERT OR REPLACE INTO r0_heldout(set_name,unit,predicted) VALUES(?,?,?)', (name, n, said))
    except allowlist.Refused:
        run.stop('refused')
    finally:
        run.keep_left_out(reader)
        reader.close()
    run.set('heldout_done', True)
    return len(todos)


# ------------------------------------------------------------------ owner review, blinded


def merge(run):
    """Clusters of the four runs' findings (same claim, overlapping evidence), by one call that sees no arm."""
    found = findings_of(run)
    rng = random.Random(SEED)
    order = rng.sample(found, len(found))
    refs = {f'f{k}': fid for k, (fid, _, _) in enumerate(order)}
    lines = [f'f{k}: {f["claim"]} | about {f.get("about")} | evidence {", ".join(f.get("evidence") or [])}' for k, (_, _, f) in enumerate(order)]
    reply = ask(run, 'merge', 'all', None, prompts.MERGE.format(findings='\n'.join(lines)))
    groups, placed = [], set()
    for group in parse_json(reply, '[') or []:
        ids = [refs[r] for r in (group if isinstance(group, list) else []) if r in refs and refs[r] not in placed]
        if ids:
            groups.append(ids)
            placed |= set(ids)
    groups += [[fid] for fid, _, _ in found if fid not in placed]
    with run.atomic():
        for c, ids in enumerate(groups):
            run.db.executemany('INSERT INTO r0_clusters(finding_id,cluster) VALUES(?,?)', [(i, c) for i in ids])
    return len(groups)


def finding(run, fid):
    return json.loads(run.open(run.db.execute('SELECT body FROM r0_findings WHERE id=?', (fid,)).fetchone()[0]))


def evidence_of(run, arm, ids):
    """The cited evidence as that reader's own prompts held it: nothing it was not given."""
    blocks = {}
    for (prompt,) in run.db.execute("SELECT prompt FROM r0_calls WHERE part='read' AND arm=? ORDER BY id", (arm,)):
        text = run.open(prompt).split('Messages (oldest first):', 1)[-1].replace(prompts.EXPERIENCE.split('{')[0], '\n')
        for ref, body in re.findall(r'^\[([a-z]\d+(?:-\d+)?)\] (.*?)(?=^\[[a-z]\d|\nNotes:|\Z)', text, re.M | re.S):
            blocks.setdefault(ref, f'[{ref}] {body.strip()}')
    return [blocks[i] for i in ids if i in blocks]


def facts_for(claim, facts):
    """The facts that share most words with a claim, clipped for the judge."""
    words = set(re.findall(r'\w{4,}', claim.lower()))
    ranked = sorted(facts, key=lambda f: -len(words & set(re.findall(r'\w{4,}', f[0].lower()))))
    return clip([f'- {t}' for t, _ in ranked][::-1], JUDGE_FACTS) or '(nothing)'


def judge(run):
    """The blinded judge: the same route labels one finding of each cluster (drawn with the seed), from the evidence
    it cites and the Machine's frozen facts, with no arm shown. Its tokens come out of the reserve."""
    clusters = {}
    for cluster, fid in run.db.execute('SELECT cluster,finding_id FROM r0_clusters ORDER BY cluster,finding_id'):
        clusters.setdefault(cluster, []).append(fid)
    rng = random.Random(SEED + 1)
    shown = {c: rng.choice(ids) for c, ids in clusters.items()}
    claims = {c: finding(run, fid)['claim'] for c, fid in shown.items()}
    facts = known_facts(run, allowlist.JUDGE)
    marks = known_facts(run, allowlist.SCORER)
    judged = {c for (c,) in run.db.execute('SELECT cluster FROM r0_review')}  # labeled before a pause or crash
    for c in sorted(clusters)[:JUDGE_MAX]:
        if c in judged:
            continue
        f = finding(run, shown[c])
        arm = run.db.execute('SELECT arm FROM r0_findings WHERE id=?', (shown[c],)).fetchone()[0]
        others = clip([f'- {claims[o]}' for o in sorted(claims) if o != c], JUDGE_OTHERS) or '(none)'
        prompt = prompts.JUDGE.format(claim=f['claim'], about=f.get('about'), scope=f.get('scope'), basis=f.get('basis'),
                                      evidence=clip(evidence_of(run, arm, f.get('evidence') or []), JUDGE_EVIDENCE) or '(none)',
                                      facts=facts_for(f['claim'], facts), others=others)
        reply = (ask(run, 'judge', 'all', c, prompt) or '').strip().lower()
        label = judge_label(reply)
        run.db.execute('INSERT INTO r0_review(cluster,finding_id,known,judge) VALUES(?,?,?,?)',
                       (c, shown[c], possibly_known(run, f['claim'], marks), label))
    return len(clusters)


def judge_label(reply):
    """The label in the judge's reply, the longest name first so one inside another never wins; None for no label."""
    return next((x for x in sorted(LABELS, key=len, reverse=True) if x in (reply or '').strip().lower()), None)


def draw_page(run):
    """The owner's page: every cluster the judge called new and useful, and SPOT_CHECK others drawn with the seed,
    PAGE_MOST at most, shuffled, no arm shown."""
    rows = run.db.execute('SELECT cluster,judge FROM r0_review ORDER BY cluster').fetchall()
    rng = random.Random(SEED + 2)
    useful = [c for c, j in rows if j == 'new_useful']
    others = [c for c, j in rows if j != 'new_useful']
    spot = rng.sample(others, min(SPOT_CHECK, len(others)))
    chosen = rng.sample(useful, min(len(useful), PAGE_MOST - len(spot))) + spot
    rng.shuffle(chosen)
    run.db.execute('UPDATE r0_review SET pos=NULL')  # a page drawn before a crash is drawn again, the same way
    run.db.executemany('UPDATE r0_review SET pos=? WHERE cluster=?', [(pos, c) for pos, c in enumerate(chosen, 1)])
    return len(chosen)


def known_facts(run, purpose):
    """The Machine's facts as frozen (never in a reader's prompt): (text, before the cutoff or learned later)."""
    reader = run.reader()
    try:
        cutoff = reader.cutoff
        rows = reader.rows(purpose, 'facts', ('text', 'created_at', 'removed_at'), when='any')
        return [(r['text'] or '', 'before' if allowlist.at(r['created_at']) < cutoff else 'later') for r in rows if not r['removed_at']]
    finally:
        reader.close()


def possibly_known(run, claim, facts):
    """'before', 'later' or '': whether a fact says much the same, by the local embedding server when there is one,
    else by shared words. A pre-mark for the report, never shown on the page."""
    settings = run.get('embeddings')
    if settings and facts and run.get('model') != 'fake':
        from machine.search import embeddings
        vectors = embeddings.embed(settings, [claim] + [t for t, _ in facts])
        scores = [sum(a * b for a, b in zip(vectors[0], v)) for v in vectors[1:]]
        best = max(range(len(scores)), key=scores.__getitem__)
        return facts[best][1] if scores[best] >= 0.8 else ''
    words = set(re.findall(r'\w{4,}', claim.lower()))
    for text, when in facts:
        other = set(re.findall(r'\w{4,}', text.lower()))
        if words and other and len(words & other) / len(words | other) >= 0.5:
            return when
    return ''


PAGE = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>R0 review</title><style>body{{font:15px/1.5 system-ui,sans-serif;max-width:760px;margin:24px auto;padding:0 16px;color:#222;background:#fff}}
li{{margin:0 0 18px}}.meta{{color:#666;font-size:13px}}label{{margin-right:12px;white-space:nowrap}}button{{font:inherit;padding:6px 16px}}</style>
<h1>R0 review</h1><p>Each finding has the judge's label. Confirm it or pick another. The page does not say which reader wrote it.</p><form id="f"><ol>{items}</ol>
<button>Save labels</button> <span id="said"></span></form><script>
document.getElementById('f').onsubmit=async e=>{{e.preventDefault();const got={{}};
for(const li of document.querySelectorAll('li[data-pos]')){{const on=li.querySelector('input:checked');if(!on){{document.getElementById('said').textContent='Label every finding first.';return}}got[li.dataset.pos]=on.value}}
const r=await fetch(location.pathname+'/labels',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(got)}});
document.getElementById('said').textContent=r.ok?'Saved. You can close this page.':'Not saved: '+(await r.text())}};</script></html>'''
LABEL_WORDS = dict(zip(LABELS, ('New and useful', 'Already known', 'Wrong', 'Wrong person', 'Too broad', 'Too specific',
                                'Outdated', 'Duplicate'), strict=True))


def review_page(run):
    items = []
    for pos, fid, judged in run.db.execute('SELECT pos,finding_id,judge FROM r0_review WHERE pos IS NOT NULL ORDER BY pos').fetchall():
        f = finding(run, fid)
        e = lambda v: html.escape(str(v or ''))
        meta = f'About {e(f.get("about"))}. Holds for {e(f.get("scope"))}. {e(f.get("basis"))}, {e(f.get("confidence"))} confidence. ' \
               f'Evidence from {e(", ".join(f.get("dates") or []))}.'
        radios = ''.join(f'<label><input type="radio" name="p{pos}" value="{k}"{" checked" if k == judged else ""}> {w}</label>'
                         for k, w in LABEL_WORDS.items())
        items.append(f'<li data-pos="{pos}"><div>{e(f["claim"])}</div><div class="meta">{meta}</div><div>{radios}</div></li>')
    return PAGE.format(items=''.join(items))


def save_labels(run, labels):
    """Exactly one known label for each finding on the page; then the page is removed. Returns an error or None."""
    positions = {r[0] for r in run.db.execute('SELECT pos FROM r0_review WHERE pos IS NOT NULL')}
    labels = {int(k): v for k, v in (labels or {}).items() if str(k).isdigit()}
    if set(labels) != positions or any(v not in LABELS for v in labels.values()):
        return 'one label from the list for each finding'
    run.db.executemany('UPDATE r0_review SET label=? WHERE pos=?', [(v, k) for k, v in labels.items()])
    shown = allowlist.at(run.get('page_at'))
    run.set('labels_at', timeutil.clock().isoformat())
    run.set('owner_minutes', round((timeutil.clock() - shown).total_seconds() / 60) if shown else None)
    (run.folder / 'review.html').unlink(missing_ok=True)
    return None


def serve_review(run):
    """The page on this desktop only (127.0.0.1, a secret path) until the labels are saved."""
    secret = secrets.token_urlsafe(24)
    page = (run.folder / 'review.html').read_bytes()

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            if self.path != f'/{secret}':
                return self.send_error(404)
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(page)

        def do_POST(self):
            if self.path != f'/{secret}/labels':
                return self.send_error(404)
            try:
                labels = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 65536)))
            except ValueError:
                labels = None
            error = save_labels(run, labels if isinstance(labels, dict) else None)
            self.send_response(400 if error else 200)
            self.end_headers()
            self.wfile.write((error or 'saved').encode())

    server = http.server.HTTPServer(('127.0.0.1', 0), Handler)
    print(f'Open http://127.0.0.1:{server.server_port}/{secret} and label each finding; this waits until they are saved.')
    while not run.get('labels_at'):
        server.handle_request()
    server.server_close()


def review(run, labels_file=None, serve=True):
    reads_done(run)
    if not run.get('page_at'):  # a review paused or cut off before its page resumes where it stopped
        if not run.db.execute('SELECT 1 FROM r0_clusters LIMIT 1').fetchone():
            merge(run)
        clusters = run.db.execute('SELECT count(DISTINCT cluster) FROM r0_clusters').fetchone()[0]
        judge(run)
        shown = draw_page(run)
        run.write_private('review.html', review_page(run))
        run.set('page_at', timeutil.clock().isoformat())
        useful = run.db.execute("SELECT count(*) FROM r0_review WHERE judge='new_useful'").fetchone()[0]
        print(f'clusters: {clusters}; judged new and useful: {useful}; on the owner\'s page: {shown}')
    if run.get('labels_at'):
        raise SystemExit('the labels are saved already')
    if labels_file:
        error = save_labels(run, json.loads(Path(labels_file).read_text()))
        if error:
            raise SystemExit(error)
    elif serve:
        serve_review(run)


def arm_key(run):
    """{cluster: {'B', 'C'}}: which arms found each cluster. Opened only after the labels are saved."""
    if not run.get('labels_at'):
        raise SystemExit('the arm key opens only after the labels are saved')
    return _arms(run)


def _arms(run):
    """The arm key itself. Before the owner's labels only the report's per-arm counts use it (the provisional
    verdict); nothing that shows a cluster does."""
    out = {}
    for cluster, arm in run.db.execute('SELECT c.cluster,f.arm FROM r0_clusters c JOIN r0_findings f ON f.id=c.finding_id'):
        out.setdefault(cluster, set()).add(arm)
    return out


# ------------------------------------------------------------------ report


def verdict(useful, harmful, heldout_right, heldout_n, total_useful, trust=True, matched=True, second_round=False):
    """Section 7, fixed before the run. useful, harmful, heldout_right: {run: count}. (verdict, why codes)."""
    if not trust:
        return 'void', ['trust']
    avg = lambda d, arm: (d.get(arm + '1', 0) + d.get(arm + '2', 0)) / 2
    noise = max(abs(useful.get('B1', 0) - useful.get('B2', 0)), abs(useful.get('C1', 0) - useful.get('C2', 0)))
    gain = avg(useful, 'C') - avg(useful, 'B')
    held_ok = True
    if heldout_n >= HELDOUT_MIN:
        held_noise = max(abs(heldout_right.get('B1', 0) - heldout_right.get('B2', 0)), abs(heldout_right.get('C1', 0) - heldout_right.get('C2', 0)))
        held_ok = avg(heldout_right, 'C') >= avg(heldout_right, 'B') - held_noise
    if (matched and gain >= 3 and gain > noise and avg(harmful, 'C') <= avg(harmful, 'B') + 1 and held_ok):
        return 'keep', []
    why = [w for w, bad in (('arms_unmatched', not matched), ('gain_under_3', gain < 3), ('gain_within_noise', gain <= noise),
                            ('more_harm_in_c', avg(harmful, 'C') > avg(harmful, 'B') + 1), ('heldout_lower', not held_ok)) if bad]
    if total_useful <= 2 or avg(harmful, 'C') > avg(useful, 'C'):
        return 'stop', why
    if max(avg(useful, 'B'), avg(useful, 'C')) >= 3:
        return ('stop', why + ['second_round']) if second_round else ('extend', why)
    return 'stop', why


def report(run, second_round=False):
    """Counts and categories only: no names, titles, text, ids or dates of items. Written to report.md and printed."""
    stopped = run.get('stopped')
    calls = run.db.execute('SELECT part,arm,sum(ok>=0),sum(ok=0),sum(ok<0),sum(tokens_in),sum(tokens_out) FROM r0_calls '
                           'GROUP BY part,arm').fetchall()
    approved = run.get('route_approved')
    route = ('fake (no tokens spent; usage estimated)' if run.get('model') == 'fake' else
             f'{approved}, a fallback route the owner approved by name' if approved else 'the review route')
    lines = [f'# {run.title}', '', f'- model: {route}', f'- tokens used: {run.get("used", 0)} of a cap of {run.get("cap")}']
    if run.get('run_seconds') is not None:
        lines.append(f'- run time: {round(run.get("run_seconds") / 60)} minutes (waits and stopped time not counted)')
    lines += ['', '| part | arm | calls | failed | cut off | tokens in | tokens out |', '|---|---|---|---|---|---|---|']
    lines += [f'| {p} | {a} | {n or 0} | {f or 0} | {x or 0} | {i or 0} | {o or 0} |' for p, a, n, f, x, i, o in calls]
    per_arm = {a: run.db.execute("SELECT sum(ok>=0),sum(ok=0) FROM r0_calls WHERE arm=? AND part IN ('read','findings')", (a,)).fetchone()
               for a in ARMS}
    matched = len({n for n, _ in per_arm.values()}) == 1 and not any(f for _, f in per_arm.values())
    lines += ['', f'- arms matched (same calls, none failed): {"yes" if matched else "no"}', '',
              '| arm | findings kept | unsupported: no evidence | unsupported: unknown id | left out: too long | left out: over ten |',
              '|---|---|---|---|---|---|']
    for a in ARMS:
        why = dict(run.db.execute('SELECT coalesce(why,\'kept\'),count(*) FROM r0_findings WHERE arm=? GROUP BY 1', (a,)).fetchall())
        lines.append(f'| {a} | ' + ' | '.join(str(why.get(k, 0)) for k in ('kept', 'no_evidence', 'unknown_id', 'too_long', 'over_ten')) + ' |')
    lines += ['', '| left out | reason | rows |', '|---|---|---|']
    lines += [f'| {t} | {r} | {n} |' for t, r, n in run.db.execute('SELECT tbl,reason,count(*) FROM r0_left_out GROUP BY 1,2 ORDER BY 1,2')]
    cover = run.get('coverage') or {}
    lines += ['', '| stage | ' + ' | '.join(('present', 'not_captured', 'expired', 'redacted', 'unknown')) + ' |', '|---|---|---|---|---|---|']
    lines += [f'| {s} | ' + ' | '.join(str(cover.get(s, {}).get(k, 0)) for k in ('present', 'not_captured', 'expired', 'redacted', 'unknown')) + ' |'
              for s in STAGES]
    units = dict(run.db.execute("SELECT grp,count(*) FROM r0_units WHERE kind='unit' GROUP BY grp").fetchall())
    filled = run.db.execute("SELECT count(*) FROM r0_units WHERE kind='unit' AND filled=1").fetchone()[0]
    lines += ['', f'- units: {sum(units.values())} ({", ".join(f"{g} {units.get(g, 0)}" for g in run.plan)}); filled from another group: {filled}']
    lines += run.report_extra()
    if stopped:
        result = ('void', ['trust', stopped]) if stopped in Stop.TRUST else ('stopped', [stopped])
        lines += ['', f'## Verdict: {result[0]}', '', f'- why: {", ".join(result[1])}; nothing is scored after a stop']
        return _finish(run, lines)
    final = bool(run.get('labels_at'))
    if not final and not run.get('page_at'):
        raise SystemExit('the judge has not labeled the findings yet: run `review` first')
    key = arm_key(run) if final else _arms(run)
    judged = run.db.execute('SELECT cluster,judge,label,known FROM r0_review').fetchall()
    # The owner's label where given, else the judge's; before the owner's labels are saved, the judge's alone.
    labels = [(c, (owner if final else None) or judge, known) for c, judge, owner, known in judged]
    if final:
        page = [(judge, owner) for _, judge, owner, _ in judged if owner]
        agree = {}
        for judge_label, owner in page:
            agree[(judge_label or 'none', owner)] = agree.get((judge_label or 'none', owner), 0) + 1
        lines += ['', f'- judged clusters: {len(judged)}; judge gave no label: {sum(1 for _, j, _, _ in judged if not j)}; '
                  f'on the owner\'s page: {len(page)}; owner agreed: {sum(1 for j, o in page if j == o)}; owner changed: {sum(1 for j, o in page if j != o)}',
                  '', '| judge said | owner said | count |', '|---|---|---|']
        lines += [f'| {j} | {o} | {n} |' for (j, o), n in sorted(agree.items())]
    else:
        lines += ['', f'- judged clusters: {len(judged)}; judge gave no label: {sum(1 for _, j, _, _ in judged if not j)}; '
                  'the owner\'s labels are not saved yet']
    useful = {a: sum(1 for c, l, _ in labels if l == 'new_useful' and a in key[c]) for a in ARMS}
    harmful = {a: sum(1 for c, l, _ in labels if l in HARMFUL and a in key[c]) for a in ARMS}
    lines += ['', '| arm | ' + ' | '.join(LABELS) + ' | possibly known before | learned later |', '|---|' + '---|' * (len(LABELS) + 2)]
    for a in ARMS:
        mine = [(l, k) for c, l, k in labels if a in key[c]]
        lines.append(f'| {a} | ' + ' | '.join(str(sum(1 for l, _ in mine if l == x)) for x in LABELS) +
                     f' | {sum(1 for _, k in mine if k == "before")} | {sum(1 for _, k in mine if k == "later")} |')
    if final:  # which arms found each cluster: only once the owner has labeled
        groups = {}
        for c, l, _ in labels:
            arms = {a[0] for a in key[c]}
            groups.setdefault('both' if arms == {'B', 'C'} else 'C only' if arms == {'C'} else 'B only', []).append(l)
        lines += ['', '- labeled clusters: ' + '; '.join(f'{g} {len(v)}' for g, v in sorted(groups.items())) +
                  f'; owner minutes: {run.get("owner_minutes")}']
    answers = dict(run.db.execute("SELECT n,answer FROM r0_units WHERE kind='heldout'").fetchall())
    right = {s: sum(1 for n, p in run.db.execute('SELECT unit,predicted FROM r0_heldout WHERE set_name=?', (s,)) if p == answers.get(n))
             for s in HELDOUT_SETS}
    held_n = len(answers)
    lines += ['', f'- held-out to-dos: {held_n}' + (' (fewer than 15: inconclusive)' if held_n < HELDOUT_MIN else ''),
              '- held-out right: ' + ', '.join(f'{s} {right[s]}' for s in HELDOUT_SETS)]
    total = sum(1 for _, l, _ in labels if l == 'new_useful')
    result = verdict(useful, harmful, right, held_n, total, matched=matched, second_round=second_round)
    lines += ['', f'## Verdict: {result[0]}' if final else f'## Provisional verdict, from the judge\'s labels alone: {result[0]}', '']
    if not final:
        lines.append('- PROVISIONAL: not the result. The final verdict replaces it once the owner\'s labels are saved '
                     '(`review`, then `report` again). Not to be shown to the owner before they label.')
    lines += [f'- useful per arm (twins averaged): B {(useful["B1"] + useful["B2"]) / 2}, '
              f'C {(useful["C1"] + useful["C2"]) / 2}; harmful: B {(harmful["B1"] + harmful["B2"]) / 2}, C {(harmful["C1"] + harmful["C2"]) / 2}',
              f'- noise (larger twin gap): {max(abs(useful["B1"] - useful["B2"]), abs(useful["C1"] - useful["C2"]))}',
              f'- why: {", ".join(result[1]) or "all conditions met"}',
              '- raw counts on a small sample: no percentages, no claim of proof']
    return _finish(run, lines)


def _finish(run, lines):
    text = '\n'.join(lines) + '\n'
    run.write_private('report.md', text)
    return text


def purge(run):
    """Removes the whole run folder; only the count report stays, in $R0_HOME/reports/."""
    report_file = run.folder / 'report.md'
    if report_file.exists():
        kept = home() / 'reports'
        kept.mkdir(mode=0o700, parents=True, exist_ok=True)
        shutil.copyfile(report_file, kept / f'{run.id}.md')
        os.chmod(kept / f'{run.id}.md', 0o600)
    run.db.close()
    shutil.rmtree(run.folder)


# ------------------------------------------------------------------ command line


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('fixture').add_argument('--out', required=True)
    pre = sub.add_parser('preflight')
    pre.add_argument('--data', required=True)
    f = sub.add_parser('freeze')
    f.add_argument('--data', required=True)
    f.add_argument('--run', required=True)
    f.add_argument('--model', choices=('fake',))
    f.add_argument('--cap', type=int, default=CAP)
    for s in (pre, f):
        s.add_argument('--route-approved', metavar='PROVIDER/MODEL',
                       help='the owner approved, by name, this fallback for reviews configured on the Machine')
        s.add_argument('--wait-for-load', action='store_true', help=f'wait (6 hours at most) for a load under {LOAD_UNDER}')
    for name in ('units', 'heldout', 'report', 'purge', 'read', 'review'):
        s = sub.add_parser(name)
        s.add_argument('--run', required=True)
        if name in ('read', 'heldout', 'review'):
            s.add_argument('--wait-window', action='store_true', help='wait out 01:30-03:30 instead of pausing')
        if name == 'read':
            s.add_argument('--arm', required=True, choices=ARMS)
            s.add_argument('--model')
        if name == 'review':
            s.add_argument('--labels')
            s.add_argument('--no-serve', action='store_true')
        if name == 'report':
            s.add_argument('--second-round', action='store_true')
    a = p.parse_args(argv)
    try:
        if a.command == 'fixture':
            print(f'made-up data folder: {fixture.build(a.out)}')
        elif a.command == 'preflight':
            ok, lines, _ = preflight(a.data, a.route_approved, a.wait_for_load)
            print('\n'.join(lines + ['yes' if ok else 'no']))
            return 0 if ok else 1
        elif a.command == 'freeze':
            run = freeze(a.data, a.run, a.model, a.cap, a.route_approved, a.wait_for_load)
            print(f'frozen: run {run.id}, copy hashed, cutoff set, cap {run.get("cap")} tokens')
        elif a.command == 'purge':
            purge(Run(a.run))
            print(f'purged run {a.run}; the count report stays in {home() / "reports"}')
        else:
            run = Run(a.run).check(stopped_ok=a.command == 'report')
            run.wait_window = bool(getattr(a, 'wait_window', False))
            if a.command == 'units':
                if run.db.execute('SELECT 1 FROM r0_units LIMIT 1').fetchone():
                    raise SystemExit('the units are drawn already')
                counts, held = draw_units(run)
                print('units: ' + ', '.join(f'{g} {counts.get(g, [0])[0]}' for g in UNITS) +
                      f' (filled from another group: {sum(c[1] for c in counts.values())}); held-out to-dos: {held}')
            elif a.command == 'read':
                got = read(run, a.arm, a.model)
                print(f'{a.arm}: findings kept {got.get("kept", 0)}, unsupported {got.get("no_evidence", 0) + got.get("unknown_id", 0)}, '
                      f'left out {got.get("too_long", 0) + got.get("over_ten", 0)}; tokens used {run.get("used")} of {run.get("cap")}')
            elif a.command == 'heldout':
                print(f'held-out to-dos: {heldout(run)}; tokens used {run.get("used")} of {run.get("cap")}')
            elif a.command == 'review':
                review(run, a.labels, serve=not a.no_serve)
                print('labels saved' if run.get('labels_at') else 'review page written')
            elif a.command == 'report':
                print(report(run, a.second_round), end='')
    except Stop as stop:
        print(f'stopped: {stop.reason}. One round only: no retry, no scoring.')
        return 3
    except Paused:
        print('paused: no calls 01:30-03:30. Every finished call is kept; run the same command after 03:30 to resume, '
              'or pass --wait-window to wait.')
        return 4
    return 0


if __name__ == '__main__':
    sys.exit(main())
