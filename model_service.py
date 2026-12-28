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
a Claude sign-in (Claude Code's print mode), a model or thinking level the CLI rewrites first, an OpenClaw whose
agents make the CLI answer on another agent than `main` (main_agent), a helper that can't start or stops before it sent
the turn, a Gateway it couldn't reach, and a helper whose OpenClaw was updated or re-set since it loaded. A turn the
helper already sent to the Gateway never goes again: the model may be answering it still, and a second run would be
paid twice. When its connection drops or the helper stops then, the turn ends as the CLI's would (can't reach).

Prompts reach the helper through one writer thread per helper, never under the lock: a helper that stops reading (its
event loop froze) holds up no other turn. A write that isn't taken within WRITE_SECONDS stops that helper, as one hung."""
from __future__ import annotations

import json
import logging
import queue
import re
import subprocess
import threading
import time
import uuid
from pathlib import Path

from machine.models import claude_print
from machine.help import chat as help_chat
from machine.models import direct as model_direct
from machine.models import key as model_key
from machine import chatgpt_plan, feature_flags, openclaw_off, openclaw_use
from machine.store import model_use
from machine.model_usage import node_bin, node_env

LOG = logging.getLogger('personal-assistant')
ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT / 'helpers' / 'model-run-service.mjs'
START_SECONDS = 30  # loading OpenClaw once: about 2 s, more on a busy computer
# `openclaw infer model run --gateway` waits this long for the Gateway's answer, whatever the caller's timeout (its own
# fixed timeoutMs): a turn with more time still ended there, as "can't reach", and so it does here
CLI_GATEWAY_SECONDS = 120
LATE_SECONDS = 5  # after the Gateway's own wait, how long an answer may take to come back before the turn counts as hung
CANCEL_SECONDS = 3  # how long a helper may take to confirm it stopped a hung turn before it counts as hung itself
# How long a helper may take to read a prompt (megabytes at most) before it counts as hung: one reading stdin takes it in
# well under a second, also on a busy computer
WRITE_SECONDS = 10
CLI_MIN_SECONDS = 1  # less time than this left for the CLI after the helper's try: the turn ends as one out of time
# The thinking levels the CLI passes on as given (its normalizeThinkLevel): any other word it rewrites or refuses first
LEVELS = frozenset({'off', 'minimal', 'low', 'medium', 'high', 'xhigh', 'adaptive', 'max', 'ultra'})
# A provider/model the CLI passes on as given: lowercase (it looks a mixed-case one up in the catalog first), no @profile
REF = re.compile(r'[a-z0-9-]{1,40}/[a-z0-9._:/-]{1,120}')
FALLBACK = frozenset({'gateway', 'invalid', 'stale'})  # the helper's answers that leave the turn to the CLI (never sent)
# An agent id as OpenClaw keeps it as given (its normalizeAgentId: trimmed, lowercased); any other it rewrites first
AGENT = re.compile(r'[a-z0-9][a-z0-9_-]{0,63}')


class Down(Exception):
    """The helper isn't running, stopped, or can't take this turn, and never sent it: the turn goes through the CLI."""


def lost():
    """The error for a turn sent to the Gateway whose answer never came back (the connection or the helper dropped):
    the CLI's for a dropped connection. Its outcome is unknown, so it is not run again."""
    return help_chat.Unavailable(help_chat.t('Help can’t reach your model right now.'))


def counted(usage, said):
    """Add what one answered turn used to the caller's `usage` list (None: nobody asked): {provider, model, input,
    output, cached} as the answering side counted them (input without the cached part, as a review session's messages carry it);
    the keys it didn't say are left out. A CLI turn says none: it adds nothing."""
    if usage is None or not isinstance(said, dict):
        return
    found = {k: said[k] for k in ('provider', 'model') if isinstance(said.get(k), str) and said[k]}
    found.update({k: said[k] for k in ('input', 'output', 'cached') if type(said.get(k)) is int and said[k] >= 0})
    if found:
        usage.append(found)


def gateway_wait(timeout):
    """Seconds the Gateway may take for a turn the caller gives `timeout` seconds: as the CLI waits."""
    return max(1, min(float(timeout), CLI_GATEWAY_SECONDS))


def late(timeout):
    """The error for a turn the Gateway didn't finish in time, in the CLI's words: within the caller's own time the
    CLI was stopped (took too long); with more time than the CLI waits, the CLI gave up on the Gateway (can't reach)."""
    if float(timeout) > CLI_GATEWAY_SECONDS:
        return help_chat.Unavailable(help_chat.t('Help can’t reach your model right now.'))
    return help_chat.too_long()


class Service:
    def __init__(self, command, env):
        self.command, self.env = command, env
        self.lock = threading.Lock()
        self.proc = None
        self.ready = threading.Event()
        self.waiting = {}  # id: [Event, reply, process, sent to the Gateway, Event: the helper said anything of it]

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
            proc.outbox = queue.Queue()
            self.proc, self.ready = proc, threading.Event()
            threading.Thread(target=self.read, args=(proc, self.ready), daemon=True, name='model-run-service').start()
            threading.Thread(target=self.pump, args=(proc,), daemon=True, name='model-run-service-in').start()
            return proc, self.ready

    @staticmethod
    def pump(proc):
        """Write each line put in proc.outbox to the helper, in order, and say whether it took it. It blocks only
        itself on a helper that stopped reading, until that helper is stopped."""
        while (item := proc.outbox.get()) is not None:
            line, done = item
            try:
                proc.stdin.write(line)
                proc.stdin.flush()
                done[1] = True
            except (OSError, ValueError):
                pass
            done[0].set()

    @staticmethod
    def put(proc, obj):
        """Queue `obj` for the helper; wait on the result with delivered(). Called under the lock, so turns go in the
        order they were registered; it never blocks."""
        done = [threading.Event(), False]
        proc.outbox.put((json.dumps(obj) + '\n', done))
        return done

    @staticmethod
    def delivered(done, seconds):
        return done[0].wait(seconds) and done[1]

    def stop(self, proc):
        """Stop a hung helper: no turn goes to it again, and read() wakes every turn still on it."""
        self.retire(proc)
        try:
            proc.kill()
        except OSError:
            pass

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
            if slot and reply.get('sent'):  # about to go to the Gateway: from here on it is never run again
                slot[3] = True
                slot[4].set()
            elif slot:
                slot[1] = reply
                slot[0].set()
                slot[4].set()
        with self.lock:  # it exited (idle, or failed): no turn goes to it again, and everyone still waiting on it wakes
            if self.proc is proc:
                self.proc = None
            for slot in list(self.waiting.values()):
                if slot[1] is None and slot[2] is proc:
                    slot[1] = {'down': True, 'sent': slot[3]}
                    slot[0].set()
                    slot[4].set()
        proc.outbox.put(None)  # its writer is done too
        ready.set()

    def warm(self):
        """Start it now (when the search opens), so the first question doesn't wait for OpenClaw to load."""
        try:
            self.start()
        except Down:
            pass

    def cancel(self, proc, rid, slot):
        """Stop the hung turn `rid` on `proc`. A helper that doesn't confirm within CANCEL_SECONDS is hung itself: it
        is stopped, the next turn starts a fresh one, and its other turns end as the CLI's would when its connection
        dropped (those it had sent), or go to the CLI (those it hadn't): none runs twice. True when it was stopped."""
        start = time.monotonic()
        if self.delivered(self.put(proc, {'cancel': rid}), CANCEL_SECONDS) and \
                slot[0].wait(max(0, CANCEL_SECONDS - (time.monotonic() - start))):
            return False
        self.stop(proc)
        return True

    def run(self, text, model=None, thinking=None, timeout=60, usage=None):
        """The reply's text. Raises Down when the helper can't take the turn, help_chat.Unavailable when the model
        didn't answer (as the CLI's). What the turn used goes into `usage` (counted)."""
        start = time.monotonic()
        proc, ready = self.start()
        if not ready.wait(min(START_SECONDS, float(timeout))) or proc.poll() is not None:
            raise Down()
        # The Gateway gets only the time left after the helper's start (at least a second), so it gives up when this
        # turn does: an answer it is paid for never comes after the turn gave up on it
        wait = max(1, min(gateway_wait(timeout), float(timeout) - (time.monotonic() - start)))
        # How long a prompt may take to be taken and said of before the helper counts as frozen: WRITE_SECONDS, at most
        # what is left of the caller's time (a reading helper takes milliseconds), so the CLI still gets the rest
        frozen = min(WRITE_SECONDS, max(CLI_MIN_SECONDS, float(timeout) - (time.monotonic() - start)))
        rid, slot = uuid.uuid4().hex, [threading.Event(), None, proc, False, threading.Event()]
        try:
            line = {'id': rid, 'prompt': text, 'timeout_ms': int(wait * 1000)}
            line.update({k: v for k, v in (('model', model), ('thinking', thinking)) if v})
            with self.lock:
                if self.proc is not proc:  # its output ended meanwhile (read): nobody would answer
                    raise Down()
                self.waiting[rid] = slot
                done = self.put(proc, line)
            sent_at = time.monotonic()
            if not self.delivered(done, frozen):
                # It didn't take the prompt in time (stopped reading) or is gone: stopped, read() wakes every turn on
                # it, this one too. Not sent: the CLI takes it; sent turns end as "can't reach".
                self.stop(proc)
                if not slot[0].wait(CANCEL_SECONDS):
                    slot[1] = {'down': True, 'sent': slot[3]}
            elif not slot[4].wait(max(0, frozen - (time.monotonic() - sent_at))):
                # It has the prompt but said nothing of it: a helper that reads says `sent` (or why not) within
                # milliseconds of reading, with no queue before it, so this one is frozen. Stopped like one that stopped
                # reading; the turn never reached the Gateway, so the CLI takes it with the time left (run()).
                self.stop(proc)
                if not slot[0].wait(CANCEL_SECONDS):
                    slot[1] = {'down': True, 'sent': slot[3]}
            elif not slot[0].wait(max(0, wait + LATE_SECONDS - (time.monotonic() - sent_at))):
                # Hung: the Gateway's own wait is over and no answer came. This turn alone is stopped, and ends as a
                # CLI that ran out of time would; the others on the helper go on. When the helper itself was hung and
                # stopped, a turn it never said it sent (its prompt may sit unread in the pipe: the write returned)
                # never reached the Gateway: the CLI takes it, once. read() has every line it wrote once it wakes.
                if self.cancel(proc, rid, slot) and slot[0].wait(CANCEL_SECONDS) and not slot[3]:
                    raise Down()
                raise late(timeout)
            reply = slot[1]
        finally:
            self.waiting.pop(rid, None)
        if reply.get('down') and reply.get('sent') or reply.get('error') == 'lost':
            raise lost()
        if reply.get('down') or reply.get('error') in FALLBACK:
            raise Down()
        if reply.get('ok') and isinstance(reply.get('text'), str):
            counted(usage, reply.get('usage'))
            return reply['text']
        if reply.get('error') == 'timeout':
            raise late(timeout)
        if reply.get('error') == 'refused':
            raise help_chat.Unavailable(help_chat.t('Help can’t reach your model right now.'), reason='refused')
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


def agent_id(settings):
    """The agent `openclaw infer model run` answers on without --agent, picked from openclaw.json's `agents` as
    OpenClaw (2026.11.10) picks it (resolveAgentOperationAgentId): the roster is `entries` (id: settings) when that key
    is there, else `list`; with explicit ownership the system agent when it is on the roster; otherwise the one entry
    marked default; else the only entry; with no roster at all, `main`. None when the CLI would refuse (no single
    agent, or one not on the roster), or when anything here isn't plain enough to be sure: the CLI then decides."""
    if not isinstance(settings, dict):
        return 'main'
    agents = settings.get('agents')
    if any(str(key).startswith('$') for key in (*settings, *(agents if isinstance(agents, dict) else ()))):
        return None  # an $include or similar: OpenClaw reads more than this file shows
    if not isinstance(agents, dict):
        return 'main'
    kind = next((key for key in ('entries', 'list') if key in agents), None)
    value = agents.get(kind)
    if kind == 'entries':
        entries = [{**entry, 'id': key} for key, entry in value.items() if isinstance(entry, dict)] if isinstance(value, dict) else []
    elif kind == 'list':
        entries = [entry for entry in value if isinstance(entry, dict)] if isinstance(value, list) else []
    else:
        entries = []
    ids = []
    for entry in entries:
        given = entry.get('id')
        if not isinstance(given, str) or not AGENT.fullmatch(given.strip().lower()):
            return None
        ids.append(given.strip().lower())
    if kind is None:
        ids = ['main']
    sole = (ids[0] if len(ids) == 1 else None) if entries else ('main' if kind is None else None)
    if agents.get('ownership') == 'explicit':
        defaults = agents.get('defaults') if isinstance(agents.get('defaults'), dict) else {}
        system = defaults.get('systemAgent') if isinstance(defaults.get('systemAgent'), dict) else {}
        named = system.get('agentId')
        if named is not None and (not isinstance(named, str) or named.strip() and not AGENT.fullmatch(named.strip().lower())):
            return None
        named = named.strip().lower() if named and named.strip() else None
        chosen = named if named in ids else sole
    else:
        marked = [i for i, entry in zip(ids, entries) if entry.get('default') is True]
        chosen = marked[0] if len(marked) == 1 else sole
    return chosen if chosen in ids else None


def main_agent():
    """Whether the CLI answers on agent `main`, the one the helper's call names (agent_id on openclaw.json)."""
    import onboarding  # read here: it is a large module, and most importers of this one never call the model
    return agent_id(onboarding.openclaw_settings()) == 'main'


def takes(config, model=None, thinking=None):
    """Whether the helper makes exactly the call the CLI would for this turn (see the module's docstring)."""
    if claude_print.ref(config, model):
        return False
    if model and not REF.fullmatch(model):
        return False
    if thinking and thinking not in LEVELS:
        return False
    return main_agent()


# What a one-shot is for on Included AI's count, by its `purpose` (openclaw-plugin/purpose.ts has the words); any other that names itself: other
WORK = {'batch_review': 'review', 'first_pass': 'review', 'settled': 'review', 'same_ask': 'review', 'promise_look': 'review', 'plan_look': 'review', 'school_days': 'review', 'draft_check': 'do_it', 'one_turn_change': 'change', 'routine_trigger': 'routine'}


failed_at = 0.0  # when a turn last ended without an answer (monotonic): the app then asks whether Included AI's month is used up


def run(config, text, model=None, thinking=None, timeout=help_chat.TIMEOUT, usage=None, purpose=None, on_text=None, asked=False, work=None):
    """One model turn (_turn), with one line in the service log of what it was for (`purpose`), which way it went and what
    it used: counts and fixed words, never a text. work: its word on Included AI's count, when `purpose` can't say (WORK). A dash is a count nobody said (the CLI's and Claude Code's turns)."""
    global failed_at
    start, used, way, status = time.monotonic(), [], [], 'error'
    try:
        answer = _turn(config, text, model, thinking, timeout, used, purpose, on_text, asked, way, work or (WORK.get(purpose, 'other') if purpose else None))
        status = 'ok'
        return answer
    finally:
        if status != 'ok':
            failed_at = time.monotonic()
        said = used[-1] if used else {}
        LOG.info('one-shot purpose=%s status=%s way=%s model=%s/%s input=%s cached=%s output=%s seconds=%.1f', purpose or 'unnamed', status,
                 way[-1] if way else '-', *(said.get(k, '-') for k in ('provider', 'model', 'input', 'cached', 'output')), time.monotonic() - start)
        model_use.one_shot(config, purpose, way[-1] if way else '', status == 'ok', said, time.monotonic() - start)
        if usage is not None:
            usage.extend(used)


def _turn(config, text, model, thinking, timeout, usage, purpose, on_text, asked, way, work=None):
    """One model turn, as help_chat.openclaw_model_run (same arguments, same reply and errors), through the helper;
    through the CLI, once, when the helper can't take it. A Claude sign-in goes straight there: the helper's Gateway
    call never takes the Claude CLI route (machine/models/claude_print.py). With `direct_key_calls` a turn on Included AI or an API
    key goes straight to it first (machine/models/key.py), and this way only when that one did not send it; with `own_loop` so does one
    on any provider our own engine knows (machine/engine/kinds/once.py). With The Machine's own ChatGPT sign-in, a turn on a ChatGPT
    model asks OpenAI itself before any of these (machine/chatgpt_plan.py); `asked` says the owner asked for this very turn
    and waits for it: without it the turn counts as the Machine's own work, which needs the owner's second yes. A caller that passes
    a list as `usage` gets what an answered turn used added to it (counted): the helper's turns
    and those that go straight say it, a CLI turn doesn't. `purpose` (a fixed name: batch_review, first_pass, ...) gives a turn that goes
    straight its Machine's prompt cache key for that purpose (model_direct.cache_key); the helper's and the CLI's turns keep
    OpenClaw's own, a new session each: the Gateway's `agent` call takes no cache key apart from its session, and a
    session used again could carry its earlier turns into the next. `on_text` gets the text so far while it is written, on
    the turns that go straight to the provider only: the other ways answer at once. `way` gets the name of each way tried."""
    left = []  # why each way before the last one didn't take it, for the log
    if chatgpt_plan.takes(config, model):  # the owner's plan over The Machine's own sign-in
        way.append('plan')
        start = time.monotonic()
        try:
            return chatgpt_plan.run(config, text, model, thinking, timeout, usage, purpose, on_text, asked)
        except model_direct.Down as down:
            left.append(f'plan:{down}')
            timeout = float(timeout) - (time.monotonic() - start)
            if timeout < CLI_MIN_SECONDS:
                raise late(timeout) from None
    if feature_flags.on(config, 'own_loop'):  # our own engine (machine/engine), loaded only with the flag
        from machine.engine.kinds import once
        if once.takes(config, model, purpose):
            way.append('engine')
            start = time.monotonic()
            try:
                return once.run(config, text, model, thinking, timeout=timeout, usage=usage, purpose=purpose, on_text=on_text, work=work)
            except model_direct.Down as down:
                left.append(f'engine:{down}')
                timeout = float(timeout) - (time.monotonic() - start)
                if timeout < CLI_MIN_SECONDS:
                    raise late(timeout) from None
    if model_key.takes(config, model):  # Included AI or an API key, straight to the provider
        way.append('key')
        start = time.monotonic()
        try:
            return model_key.run(config, text, model, thinking, timeout=timeout, usage=usage, on_text=on_text, work=work)
        except model_direct.Down as down:
            left.append(f'key:{down}')
            timeout = float(timeout) - (time.monotonic() - start)
            if timeout < CLI_MIN_SECONDS:
                raise late(timeout) from None
    if openclaw_off.on(config) or not takes(config, model, thinking):  # off: Claude Code's own mode, or nothing
        way.append('cli')
        if openclaw_off.on(config) and not claude_print.ref(config, model):
            LOG.warning('one-shot refused: OpenClaw is off and no other way takes it purpose=%s thinking=%s left=%s', purpose or 'unnamed', thinking or '-', ','.join(left) or '-')
        return help_chat.openclaw_model_run(config, text, model, thinking, timeout=timeout)
    way.append('gateway')
    openclaw_use.note()
    start = time.monotonic()
    try:
        return service(config).run(text, model, thinking, timeout, usage=usage)
    except Down:
        # The CLI gets only the time left of the caller's: the helper's try counts (a frozen one took seconds to tell)
        left = float(timeout) - (time.monotonic() - start)
        if left < CLI_MIN_SECONDS:
            raise late(timeout) from None
        way.append('cli')
        return help_chat.openclaw_model_run(config, text, model, thinking, timeout=left)
