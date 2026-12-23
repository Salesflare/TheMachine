"""The engine (engine/, Rust) as one running program: started at the first run, again when it ended, spoken to in JSON
lines. A run's key goes over the pipe with its start: not on a command line, in the environment, in a log or on disk."""
from __future__ import annotations

import contextlib
import json
import logging
import os
import subprocess
import threading
import time
from pathlib import Path

from machine import openclaw_off
from machine.config import ROOT
from machine.engine import release
from machine.engine.release import PROTOCOL

LOG = logging.getLogger('personal-assistant')
READY = 20  # seconds
DEATHS, WITHIN = 3, 600  # after so many ends in so many seconds it isn't started again until they are that old: work goes OpenClaw's way
# What of this process's environment it gets: how to reach the internet, nothing of ours
PASSED = ('PATH', 'LANG', 'SYSTEMROOT', 'HTTP_PROXY', 'HTTPS_PROXY', 'NO_PROXY', 'http_proxy', 'https_proxy', 'no_proxy')


def program(config):
    """The one a config names, the one the installer put in place for this release, or, when the release names none, one built here."""
    found = (config or {}).get('engine')
    if not found and (config or {}).get('database'):
        found = release.named(release.folder(config))  # not there: nothing starts, and the work goes OpenClaw's way
        if found and openclaw_off.on(config) and not found.exists():  # there is no other way: the one from before works on
            found = release.newest(release.folder(config)) or found
    found = found or ROOT / 'engine' / 'target' / 'release' / ('the-machine-engine' + ('.exe' if os.name == 'nt' else ''))
    return Path(found).expanduser()


_hosts, _hosts_lock = {}, threading.Lock()


def of(config):
    """The one engine of this process, for runs and one-shots alike (one per program, when a config names another)."""
    command = str(program(config))
    with _hosts_lock:
        if command not in _hosts:
            _hosts[command] = Host([command])
        return _hosts[command]



def here():
    """What is on this computer itself (OpenClaw's plugin, a model at home) is never asked through the owner's proxy."""
    known = os.environ.get('no_proxy') or os.environ.get('NO_PROXY') or ''
    return dict.fromkeys(('NO_PROXY', 'no_proxy'), ','.join(filter(None, [known, '127.0.0.1,localhost,::1'])))


class Host:
    """Raises RuntimeError or OSError only while nothing was asked of it: then the work can go another way."""

    def __init__(self, command, env=None, log=subprocess.DEVNULL):
        self.command, self.env, self.log = command, {**{k: os.environ[k] for k in PASSED if k in os.environ}, **here(), **(env or {})}, log
        self.lock, self.proc, self.ready, self.runs, self.deaths = threading.RLock(), None, threading.Event(), {}, []

    def running(self):
        """The program, started when it isn't there."""
        with self.lock:
            if self.proc is None:
                self.deaths = [at for at in self.deaths if time.monotonic() - at < WITHIN]
                if len(self.deaths) >= DEATHS:
                    raise RuntimeError('the engine keeps ending')
                self.ready = threading.Event()
                self.proc = subprocess.Popen(self.command, env=self.env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.log, text=True, encoding='utf-8', bufsize=1)
                self.send({'type': 'hello', 'protocol': PROTOCOL})
                threading.Thread(target=self.read, args=(self.proc, self.ready), name='engine', daemon=True).start()
            proc, ready = self.proc, self.ready
        if not ready.wait(READY):
            proc.kill()
            raise RuntimeError('the engine did not start')
        if self.proc is not proc:
            raise RuntimeError('the engine ended')
        return proc

    def start(self, run, told, hear):
        """`hear` gets every line about this run, in order, the last one its `done`."""
        proc = self.running()
        with self.lock:
            if self.proc is not proc:  # nobody would tell this run
                raise RuntimeError('the engine ended')
            self.runs[run] = hear
            self.send({'type': 'start', 'run': run, **told})

    def send(self, value):
        line = json.dumps(value, ensure_ascii=False)
        with self.lock:
            try:
                self.proc.stdin.write(line + '\n')
                self.proc.stdin.flush()
            except (AttributeError, OSError, ValueError):
                pass  # it ended: read() ends its runs

    def read(self, proc, ready):
        for line in proc.stdout:
            try:
                said = json.loads(line)
            except ValueError:
                continue
            if said.get('type') == 'ready':
                if said.get('protocol') != PROTOCOL:
                    LOG.error('engine speaks protocol %s, not %s', said.get('protocol'), PROTOCOL)
                    proc.kill()
                    break
                ready.set()
                continue
            hear = self.runs.pop(said.get('run'), None) if said.get('type') == 'done' else self.runs.get(said.get('run'))
            if hear:  # a line of a kind the runner doesn't know is passed over there
                self.tell(hear, said)
        with self.lock:  # it ended: its runs are over, and nothing of theirs is allowed any more
            gone, self.runs = self.runs, {}
            if self.proc is proc:
                self.proc = None
                self.deaths.append(time.monotonic())
                LOG.warning('engine ended runs=%d', len(gone))
        ready.set()
        for run, hear in gone.items():
            self.tell(hear, {'type': 'done', 'run': run, 'status': 'lost', 'error': 'runtime_lost'})
        proc.wait()
        with contextlib.suppress(OSError, ValueError):
            proc.stdout.close()
            proc.stdin.close()

    @staticmethod
    def tell(hear, said):
        try:
            hear(said)
        except Exception as error:  # noqa: BLE001 - one run's trouble never deafens the others
            LOG.error('engine line failed kind=%s error=%s', said.get('type'), type(error).__name__)

    def close(self):
        with self.lock:
            proc, self.proc = self.proc, None  # meant: no death
        if proc and proc.poll() is None:
            proc.stdin.close()
            proc.wait(5)
