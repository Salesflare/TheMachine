"""Status checks on running Machine turns, and the starts of Do its (App.preparation_gateway), through one long-running helper
(preparation-status-service.mjs), not a new `node preparation-run.mjs` per check. Each of those loaded OpenClaw again,
about 0.9 CPU-seconds and 175 MB, every 4 to 15 seconds while a review or preparation ran.

The helper answers with the runner's own handle(), so a check makes the same Gateway calls and gets the same receipt.
It starts on the first check and exits after two idle minutes, after half an hour, over 250 MB, or once OpenClaw was
updated. A check gets 30 seconds in all, as before: the helper 10 at most, the program the rest. The
program still runs a check whenever the helper can't answer it (it won't start, stopped mid-check, is on its way out)
and whenever the helper says the Gateway is unavailable: only a fresh process's word counts for that, and a helper
that a fresh process contradicts is stopped. Config `status_service: false` turns the helper off.

A Do it's start goes to the helper too, readied while its message is put together (`warm`), so handing it to the Gateway
no longer waits for a new process that loads OpenClaw. A start never becomes two runs, whatever the helper does: every
try carries the run's one key (its job id), and the Gateway answers a key it has, also one it is still admitting, with
that same run. So a helper that took a start and died, or can't say, leaves it to the program under the same key and
content. Stops, the other kinds' starts and a start with images always go through the program."""
from __future__ import annotations

import json
import subprocess
import threading
import time
import uuid

from machine import openclaw_use
from machine.config import LOG, ROOT
from machine.model_usage import node_bin, node_env

LAYER = 2  # status checks through one helper, over the Node runner (model_usage)

SCRIPT = ROOT / 'helpers' / 'preparation-status-service.mjs'
# A small V8 heap: the helper then levels off at about 230 MB, where the default heap let it grow by about 13 MB per
# 100 checks. Should it still run out, it stops and the program takes the checks.
NODE_FLAGS = ('--max-semi-space-size=1', '--max-old-space-size=160')
BUDGET_SECONDS = 30  # one check, helper and program together: what the program alone had (preparation_gateway)
HELPER_SECONDS = 10  # the helper's share: it answers in about 0.05 s (2 to 3 s when it first loads OpenClaw), so
#                      one that takes this long hangs, and the program still gets 20 s or more
START_SECONDS = 30  # a start through the helper: what the program has for one
FAILS_BEFORE_PAUSE, PAUSE_SECONDS = 3, 600  # a helper that keeps failing is left alone for a while: the program runs
BLAMED_KEPT = 8


class Down(Exception):
    """The helper couldn't take the check. `proc` is the process it concerned (None when none started); `planned` says
    that process said it was leaving ({bye: true}: idle, too old, too big, OpenClaw updated) rather than failed."""

    def __init__(self, proc=None, planned=False):
        super().__init__()
        self.proc, self.planned = proc, planned


class Service:
    """The helper process and its JSON lines: {ready}, then one {id, ...} answer per {id, request}, and {bye} before a
    planned exit. Several checks can be in flight at once."""

    def __init__(self, command, env):
        self.command, self.env = command, env
        self.lock = threading.Lock()
        self.proc = None
        self.ready = threading.Event()
        self.waiting = {}  # id: [Event, reply, process]

    def start(self):
        """The running helper and its ready event, started when it isn't. One whose output ended is gone (read() clears
        self.proc), also while poll() still says it runs: an exited process stays unreaped for a moment."""
        with self.lock:
            if self.proc and self.proc.poll() is None:
                return self.proc, self.ready
            try:
                proc = subprocess.Popen(self.command, env=self.env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                        stderr=subprocess.DEVNULL, text=True, bufsize=1)
            except OSError:
                raise Down() from None
            proc.bye, proc.ended = False, threading.Event()  # it said it leaves; its output ended
            self.proc, self.ready = proc, threading.Event()
            threading.Thread(target=self.read, args=(proc, self.ready), daemon=True, name='run-status-service').start()
            return proc, self.ready

    def read(self, proc, ready):
        for line in proc.stdout:
            try:
                reply = json.loads(line)
            except ValueError:
                continue
            if not isinstance(reply, dict):
                continue
            if reply.get('ready'):
                ready.set()
            elif reply.get('bye'):
                proc.bye = True
            elif (slot := self.waiting.get(reply.get('id'))) is not None:
                slot[1] = reply
                slot[0].set()
        with self.lock:  # it exited: no check goes to it again, and every check still waiting on it wakes
            if self.proc is proc:
                self.proc = None
            for slot in list(self.waiting.values()):
                if slot[1] is None and slot[2] is proc:
                    slot[1] = {'down': True, 'planned': proc.bye}
                    slot[0].set()
        proc.ended.set()
        ready.set()

    def gone(self, proc):
        """Down for a process that exited: planned when it said bye first (all it wrote is read once its output ends,
        which follows its exit within moments)."""
        proc.ended.wait(1)
        return Down(proc, planned=proc.bye)

    def exchange(self, request, deadline):
        """(the reply, or None when none came by `deadline` (time.monotonic()), the process it went to). The start and
        the answer share the time. Raises Down when it couldn't be sent."""
        left = lambda: max(0.0, deadline - time.monotonic())
        proc, ready = self.start()
        if not ready.wait(left()):
            raise Down(proc)
        if proc.poll() is not None:
            raise self.gone(proc)
        rid, slot = uuid.uuid4().hex, [threading.Event(), None, proc]
        try:
            try:
                with self.lock:
                    if self.proc is not proc:  # its output ended meanwhile (read): nobody would answer
                        raise Down(proc, planned=proc.bye)
                    self.waiting[rid] = slot
                    proc.stdin.write(json.dumps({'id': rid, 'request': request}) + '\n')
                    proc.stdin.flush()
            except (OSError, ValueError):
                raise self.gone(proc) from None  # its end of the pipe closes a moment before poll() says it exited
            if not slot[0].wait(left()):
                return None, proc
            return slot[1], proc
        finally:
            self.waiting.pop(rid, None)


class Helper:
    def __init__(self, command, env):
        self.service = Service(command, env)
        self.lock = threading.Lock()
        self.fails, self.paused_until = 0, 0.0
        self.blamed = []  # the last processes counted as a failure: one event each, however many checks it failed

    def failed(self, why, proc, stop=True):
        """`proc` couldn't answer, or a fresh process contradicted it: stopped (our own child, by its process; the next
        check starts a new one), and after a few failures in a row the program takes every check for a while. One
        process counts once: the other checks it had in hand when it hung, stopped or was stopped add nothing."""
        with self.lock:
            if proc is not None and any(p is proc for p in self.blamed):
                return
            if proc is not None:
                self.blamed = [*self.blamed, proc][-BLAMED_KEPT:]
            self.fails += 1
            paused = self.fails >= FAILS_BEFORE_PAUSE
            if paused:
                self.fails, self.paused_until = 0, time.monotonic() + PAUSE_SECONDS
        if stop and proc is not None and proc.poll() is None:
            try:
                proc.kill()
                proc.wait(5)  # gone before the next check, which then starts a new one
                proc.stdin.close()
            except (OSError, ValueError, subprocess.TimeoutExpired):
                pass
        LOG.warning('status helper %s%s', why, ' paused=%ss' % PAUSE_SECONDS if paused else '')

    def answer(self, request, deadline):
        """(the helper's receipt or None when it didn't take the check, the process it went to)."""
        if time.monotonic() < self.paused_until:
            return None, None
        try:
            reply, proc = self.service.exchange(request, deadline)
        except Down as down:  # it couldn't start, never said it was ready, or had just stopped
            if not down.planned:  # one that left on its own (idle, too old, too big) did nothing wrong
                self.failed('unavailable', down.proc)
            return None, down.proc
        if reply is None:  # it hangs: stopped now, so the program gets the rest of the time
            self.failed('hung', proc)
            return None, proc
        if reply.get('down'):  # it stopped mid-check (gone already: nothing to stop)
            if not reply.get('planned'):
                self.failed('stopped', proc, stop=False)
            return None, proc
        if reply.get('program'):  # on its way out (idle, too old or too big, OpenClaw updated): nothing wrong with it
            return None, proc
        receipt = reply.get('receipt')
        if reply.get('failed') or not isinstance(receipt, dict):  # the program would have exited non-zero
            return {'status': 'unavailable', 'reason': 'runner_failed'}, proc
        return receipt, proc

    def check(self, request, program):
        """The receipt within one BUDGET_SECONDS: the helper's, else program(seconds left)."""
        began = time.monotonic()
        openclaw_use.note()
        receipt, proc = self.answer(request, began + HELPER_SECONDS)
        left = lambda: max(1.0, began + BUDGET_SECONDS - time.monotonic())
        if receipt is None:
            return program(left())
        if receipt.get('status') == 'unavailable':
            direct = program(left())
            if direct.get('status') != 'unavailable':  # a fresh process got through: the helper is stale or stuck
                self.failed('contradicted reason=%s' % receipt.get('reason'), proc)
            return direct
        with self.lock:
            self.fails = 0
        return receipt

    def start(self, request, program):
        """The receipt of a Do it's start: the helper's, else the program's under the same key (the module's note)."""
        deadline = time.monotonic() + START_SECONDS
        receipt, proc = self.answer(request, deadline)
        if receipt is None:
            if time.monotonic() >= deadline:  # no time left for the program: tried again in a minute, as after a slow one
                return {'status': 'unavailable', 'reason': 'runner_timeout'}
            return program()
        if receipt.get('status') == 'unavailable' and receipt.get('reason') != 'timeout':  # a busy Gateway is resent (prep_starts.resend)
            direct = program()
            if direct.get('status') != 'unavailable':
                self.failed('contradicted reason=%s' % receipt.get('reason'), proc)
            return direct
        return receipt

    def warm(self):
        """The helper started now if it isn't running, without waiting for it."""
        if time.monotonic() >= self.paused_until:
            try:
                self.service.start()
            except Down:  # the start itself finds out, and goes through the program
                pass


_helpers = {}
_helpers_lock = threading.Lock()


def helper(config):
    """The helper for this config's Node and OpenClaw (one per process)."""
    command = (node_bin(config or {}), *NODE_FLAGS, str(SCRIPT))
    with _helpers_lock:
        if command not in _helpers:
            _helpers[command] = Helper(list(command), node_env(config or {}))
        return _helpers[command]


def check(config, request, program):
    """A call's receipt: a status check or a Do it's start through the helper where it can answer, else `program(timeout)`,
    the call through preparation-run.mjs."""
    action = request.get('action')
    if (config or {}).get('status_service') is False:
        return program()
    if action == 'status':
        return helper(config).check(request, program)
    if action == 'start' and request.get('kind', 'preparation') == 'preparation' and not request.get('attachments'):
        return helper(config).start(request, program)
    return program()


def warm(config):
    """A start is being put together: the helper that will send it gets ready meanwhile."""
    if (config or {}).get('status_service') is not False:
        helper(config).warm()
