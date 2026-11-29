"""Status checks on running Machine turns (App.preparation_gateway) through one long-running helper
(preparation-status-service.mjs), not a new `node preparation-run.mjs` per check. Each of those loaded OpenClaw again,
about 0.9 CPU-seconds and 175 MB, every 4 to 15 seconds while a review or preparation ran.

The helper answers with the runner's own handle(), so a check makes the same Gateway calls and gets the same receipt.
It starts on the first check and exits after two idle minutes, after an hour, or once OpenClaw was updated. The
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
START_SECONDS = 20  # loading OpenClaw once: about 2 s, more on a busy computer
WAIT_SECONDS = 30  # as long as the program is given (preparation_gateway)
FAILS_BEFORE_PAUSE, PAUSE_SECONDS = 3, 600  # a helper that keeps failing is left alone for a while: the program runs


class Helper:
    def __init__(self, command, env):
        self.service = model_service.Service(command, env)
        self.lock = threading.Lock()
        self.fails, self.paused_until = 0, 0.0

    def failed(self, why, stop=True):
        """It couldn't answer, or a fresh process contradicted it: stopped (our own child, by its process; the next
        check starts a new one), and after a few failures in a row the program takes every check for a while."""
        proc = self.service.proc
        if stop and proc and proc.poll() is None:
            try:
                proc.kill()
                proc.wait(5)  # gone before the next check, which then starts a new one
                proc.stdin.close()
            except (OSError, ValueError, subprocess.TimeoutExpired):
                pass
        with self.lock:
            self.fails += 1
            paused = self.fails >= FAILS_BEFORE_PAUSE
            if paused:
                self.fails, self.paused_until = 0, time.monotonic() + PAUSE_SECONDS
        LOG.warning('status helper %s%s', why, ' paused=%ss' % PAUSE_SECONDS if paused else '')

    def answer(self, request):
        """The helper's receipt, or None when it didn't take the check."""
        if time.monotonic() < self.paused_until:
            return None
        try:
            reply = self.service.ask({'request': request}, WAIT_SECONDS, START_SECONDS)
        except model_service.Down:  # it couldn't start, never said it was ready, or had just stopped
            self.failed('unavailable', stop=not self.service.ready.is_set())
            return None
        if reply is None:
            return {'status': 'unavailable', 'reason': 'runner_timeout'}
        if reply.get('down'):  # it stopped mid-check (gone already: nothing to stop)
            self.failed('stopped', stop=False)
            return None
        if reply.get('program'):  # on its way out (idle, an hour old, OpenClaw updated): nothing wrong with it
            return None
        receipt = reply.get('receipt')
        if reply.get('failed') or not isinstance(receipt, dict):  # the program would have exited non-zero
            return {'status': 'unavailable', 'reason': 'runner_failed'}
        return receipt

    def check(self, request, program):
        receipt = self.answer(request)
        if receipt is None:
            return program()
        if receipt.get('status') == 'unavailable':
            direct = program()
            if direct.get('status') != 'unavailable':  # a fresh process got through: the helper is stale or stuck
                self.failed('contradicted reason=%s' % receipt.get('reason'))
            return direct
        with self.lock:
            self.fails = 0
        return receipt


_helpers = {}
_helpers_lock = threading.Lock()


def helper(config):
    """The helper for this config's Node and OpenClaw (one per process)."""
    command = (node_bin(config or {}), str(SCRIPT))
    with _helpers_lock:
        if command not in _helpers:
            _helpers[command] = Helper(list(command), node_env(config or {}))
        return _helpers[command]


def check(config, request, program):
    """A call's receipt: a status check through the helper where it can answer, else (and for every start and stop)
    `program()`, the call through preparation-run.mjs."""
    if request.get('action') != 'status' or (config or {}).get('status_service') is False:
        return program()
    return helper(config).check(request, program)
