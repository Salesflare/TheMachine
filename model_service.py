"""Every one-shot model turn on OpenClaw (a search answer, Help, and the background passes: summaries, checks, meeting
prep, trips, first pass and the rest) through one long-running helper (model-run-service.mjs), not a new
`openclaw infer model run --gateway` process per turn: that CLI loads OpenClaw each time, about 3 seconds and a Node
load before the turn starts. tests/test_model_service.py fails when a new place starts that CLI for a turn itself.

The helper makes the same Gateway call as the CLI, with the same client and scopes, so the answer, the model and its
fallbacks (the Gateway's), and the usage the Gateway counts stay the same. run() keeps the CLI's contract: the same
reply text and the same errors (help_chat.Unavailable, with the same words), and the Gateway waits at most as long as
the CLI lets it (CLI_GATEWAY_SECONDS). It starts on first use (or warm(), when the search opens) and exits after ten
idle minutes, so it holds no memory while nobody asks.

A turn the helper can't take exactly as the CLI would goes through the CLI (help_chat.openclaw_model_run), once:
a Claude sign-in (Claude Code's print mode), a model or thinking level the CLI rewrites first, an OpenClaw set up with
its own agent list, a helper that can't start, stops or hangs mid-turn, a Gateway it couldn't reach, and a helper
whose OpenClaw was updated or re-set since it loaded."""
from __future__ import annotations

import json
import re
import subprocess
import threading
import uuid
from pathlib import Path

import claude_print
import help_chat
from machine.model_usage import node_bin, node_env

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT / 'model-run-service.mjs'
START_SECONDS = 30  # loading OpenClaw once: about 2 s, more on a busy computer
# `openclaw infer model run --gateway` waits this long for the Gateway's answer, whatever the caller's timeout (its own
# fixed timeoutMs): a turn with more time still ended there, as "can't reach", and so it does here
CLI_GATEWAY_SECONDS = 120
LATE_SECONDS = 5  # after the Gateway's own wait, how long an answer may take to come back before the helper counts as hung
# The thinking levels the CLI passes on as given (its normalizeThinkLevel): any other word it rewrites or refuses first
LEVELS = frozenset({'off', 'minimal', 'low', 'medium', 'high', 'xhigh', 'adaptive', 'max', 'ultra'})
# A provider/model the CLI passes on as given: lowercase (it looks a mixed-case one up in the catalog first), no @profile
REF = re.compile(r'[a-z0-9-]{1,40}/[a-z0-9._:/-]{1,120}')
FALLBACK = frozenset({'gateway', 'invalid', 'stale'})  # the helper's answers that leave the turn to the CLI


class Down(Exception):
    """The helper isn't running, stopped, or can't take this turn: the turn goes through the CLI."""


def gateway_wait(timeout):
    """Seconds the Gateway may take for a turn the caller gives `timeout` seconds: as the CLI waits."""
    return max(1, min(float(timeout), CLI_GATEWAY_SECONDS))


def late(timeout):
    """The error for a turn the Gateway didn't finish in time, in the CLI's words: within the caller's own time the
    CLI was stopped (took too long); with more time than the CLI waits, the CLI gave up on the Gateway (can't reach)."""
    if float(timeout) > CLI_GATEWAY_SECONDS:
        return help_chat.Unavailable(help_chat.t('Help can’t reach your model right now.'))
    return help_chat.Unavailable(help_chat.t('Help took too long to answer. Try again.'))


class Service:
    def __init__(self, command, env):
        self.command, self.env = command, env
        self.lock = threading.Lock()
        self.proc = None
        self.ready = threading.Event()
        self.waiting = {}  # id: [Event, reply, process]

    def start(self):
        """The running helper and its ready event, started when it isn't (or exited when idle). One whose output ended
        is gone (read() clears self.proc), also while poll() still says it runs: an exited process stays unreaped for
        a moment, and on a busy computer a turn sent to it then never got an answer."""
        with self.lock:
            if self.proc and self.proc.poll() is None:
                return self.proc, self.ready
            try:
                proc = subprocess.Popen(self.command, env=self.env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                        stderr=subprocess.DEVNULL, text=True, bufsize=1)
            except OSError:
                raise Down() from None
            self.proc, self.ready = proc, threading.Event()
            threading.Thread(target=self.read, args=(proc, self.ready), daemon=True, name='model-run-service').start()
            return proc, self.ready

    def retire(self, proc):
        """No new turn goes to `proc`: the next one starts a fresh helper. The turns it runs still get their answers."""
        with self.lock:
            if self.proc is proc:
                self.proc = None

    def read(self, proc, ready):
        for line in proc.stdout:
            try:
                reply = json.loads(line)
            except ValueError:
                continue
            if reply.get('ready'):
                ready.set()
                continue
            if reply.get('error') == 'stale':  # its OpenClaw changed: it exits after its turns, and gets none again
                self.retire(proc)
            slot = self.waiting.get(reply.get('id'))
            if slot:
                slot[1] = reply
                slot[0].set()
        with self.lock:  # it exited (idle, or failed): no turn goes to it again, and everyone still waiting on it wakes
            if self.proc is proc:
                self.proc = None
            for slot in list(self.waiting.values()):
                if slot[1] is None and slot[2] is proc:
                    slot[1] = {'down': True}
                    slot[0].set()
        ready.set()

    def warm(self):
        """Start it now (when the search opens), so the first question doesn't wait for OpenClaw to load."""
        try:
            self.start()
        except Down:
            pass

    def run(self, text, model=None, thinking=None, timeout=60):
        """The reply's text. Raises Down when the helper can't take the turn, help_chat.Unavailable when the model
        didn't answer (as the CLI's)."""
        proc, ready = self.start()
        if not ready.wait(START_SECONDS) or proc.poll() is not None:
            raise Down()
        wait = gateway_wait(timeout)
        rid, slot = uuid.uuid4().hex, [threading.Event(), None, proc]
        try:
            line = {'id': rid, 'prompt': text, 'timeout_ms': int(wait * 1000)}
            line.update({k: v for k, v in (('model', model), ('thinking', thinking)) if v})
            try:
                with self.lock:
                    if self.proc is not proc:  # its output ended meanwhile (read): nobody would answer
                        raise Down()
                    self.waiting[rid] = slot
                    proc.stdin.write(json.dumps(line) + '\n')
                    proc.stdin.flush()
            except (OSError, ValueError):
                raise Down() from None
            if not slot[0].wait(wait + LATE_SECONDS):
                # Hung: the Gateway's own wait is over and no answer came. Stopped, so the next turn starts a fresh
                # one; this one ends as a CLI that ran out of time would.
                self.retire(proc)
                proc.kill()
                raise late(timeout)
            reply = slot[1]
        finally:
            self.waiting.pop(rid, None)
        if reply.get('down') or reply.get('error') in FALLBACK:
            raise Down()
        if reply.get('ok') and isinstance(reply.get('text'), str):
            return reply['text']
        if reply.get('error') == 'timeout':
            raise late(timeout)
        raise help_chat.Unavailable(help_chat.t('Help can’t reach your model right now.'))


_services = {}
_services_lock = threading.Lock()


def service(config):
    """The helper for this config's Node and OpenClaw (one per process)."""
    command = (node_bin(config or {}), str(SCRIPT))
    with _services_lock:
        if command not in _services:
            _services[command] = Service(list(command), node_env(config or {}))
        return _services[command]


def warm(config):
    service(config).warm()


def one_agent():
    """Whether OpenClaw answers on its implicit agent `main`, the one the helper's call names: no agent list, no
    explicit ownership and no system agent in openclaw.json. With any of them the CLI picks the agent itself."""
    import onboarding  # read here: it is a large module, and most importers of this one never call the model
    agents = onboarding.openclaw_settings().get('agents')
    if not isinstance(agents, dict):
        return True
    defaults = agents.get('defaults') if isinstance(agents.get('defaults'), dict) else {}
    return 'list' not in agents and 'ownership' not in agents and not defaults.get('systemAgent')


def takes(config, model=None, thinking=None):
    """Whether the helper makes exactly the call the CLI would for this turn (see the module's docstring)."""
    if claude_print.ref(config, model):
        return False
    if model and not REF.fullmatch(model):
        return False
    if thinking and thinking not in LEVELS:
        return False
    return one_agent()


def run(config, text, model=None, thinking=None, timeout=help_chat.TIMEOUT):
    """One model turn, as help_chat.openclaw_model_run (same arguments, same reply and errors), through the helper;
    through the CLI, once, when the helper can't take it. A Claude sign-in goes straight there: the helper's Gateway
    call never takes the Claude CLI route (claude_print.py)."""
    if not takes(config, model, thinking):
        return help_chat.openclaw_model_run(config, text, model, thinking, timeout=timeout)
    try:
        return service(config).run(text, model, thinking, timeout)
    except Down:
        return help_chat.openclaw_model_run(config, text, model, thinking, timeout=timeout)
