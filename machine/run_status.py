"""Status checks on running Machine turns (App.preparation_gateway) through one long-running helper
(preparation-status-service.mjs), not a new `node preparation-run.mjs` per check. Each of those loaded OpenClaw again,
about 0.9 CPU-seconds and 175 MB, every 4 to 15 seconds while a review or preparation ran.

The helper answers with the runner's own handle(), so a check makes the same Gateway calls and gets the same receipt.
It starts on the first check and exits after two idle minutes, after half an hour, over 250 MB, or once OpenClaw was
updated. A check gets 30 seconds in all, as before: the helper 10 at most, the program the rest. The
program still runs a check whenever the helper can't answer it (it won't start, stopped mid-check, is on its way out)
and whenever the helper says the Gateway is unavailable: only a fresh process's word counts for that, and a helper
that a fresh process contradicts is stopped. Starts and stops always go through the program. Config
`status_service: false` turns the helper off."""
from __future__ import annotations

import subprocess
import threading
import time

import model_service
from machine.config import LOG, ROOT
from machine.model_usage import node_bin, node_env

LAYER = 2  # status checks through one helper, over the Node runner (model_usage)

SCRIPT = ROOT / 'preparation-status-service.mjs'
# A small V8 heap: the helper then stays at about 120 to 180 MB, the size of one preparation-run.mjs, where the default
# heap let it grow by about 13 MB per 100 checks. Should it still run out, it stops and the program takes the checks.
NODE_FLAGS = ('--max-semi-space-size=1', '--max-old-space-size=160')
BUDGET_SECONDS = 30  # one check, helper and program together: what the program alone had (preparation_gateway)
HELPER_SECONDS = 10  # the helper's share: it answers in about 0.05 s (2 to 3 s when it first loads OpenClaw), so
#                      one that takes this long hangs, and the program still gets 20 s or more
FAILS_BEFORE_PAUSE, PAUSE_SECONDS = 3, 600  # a helper that keeps failing is left alone for a while: the program runs
BLAMED_KEPT = 8


class Helper:
    def __init__(self, command, env):
        self.service = model_service.Service(command, env)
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
            reply, proc = self.service.exchange({'request': request}, None, None, deadline=deadline)
        except model_service.Down as down:  # it couldn't start, never said it was ready, or had just stopped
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
    """A call's receipt: a status check through the helper where it can answer, else (and for every start and stop)
    `program(timeout)`, the call through preparation-run.mjs."""
    if request.get('action') != 'status' or (config or {}).get('status_service') is False:
        return program()
    return helper(config).check(request, program)
