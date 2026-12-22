"""The engine (engine/, Rust) as one running program: started at the first run, again when it ended, spoken to in JSON
lines. A run's key goes over the pipe with its start: not on a command line, in the environment, in a log or on disk."""
from __future__ import annotations

import json
import logging
import os
import subprocess
import threading
from pathlib import Path

from machine.config import ROOT
from machine.engine import release
from machine.engine.release import PROTOCOL

LOG = logging.getLogger('personal-assistant')
READY = 20  # seconds
# What of this process's environment it gets: how to reach the internet, nothing of ours
PASSED = ('PATH', 'LANG', 'SYSTEMROOT', 'HTTP_PROXY', 'HTTPS_PROXY', 'NO_PROXY', 'http_proxy', 'https_proxy', 'no_proxy')


def program(config):
    """The one a config names, the one the installer put in place for this release, or one built here."""
    found = (config or {}).get('engine')
    if not found and (config or {}).get('database'):
        installed = release.named(release.folder(config))
        found = installed if installed and installed.exists() else None
    found = found or ROOT / 'engine' / 'target' / 'release' / ('the-machine-engine' + ('.exe' if os.name == 'nt' else ''))
    return Path(found).expanduser()


class Host:
    def __init__(self, command, env=None, log=subprocess.DEVNULL):
        self.command, self.env, self.log = command, {**{k: os.environ[k] for k in PASSED if k in os.environ}, **(env or {})}, log
        self.lock, self.proc, self.ready, self.runs = threading.RLock(), None, threading.Event(), {}

    def running(self):
        """The program, started when it isn't there."""
        with self.lock:
            if self.proc is None or self.proc.poll() is not None:
                self.ready = threading.Event()
                self.proc = subprocess.Popen(self.command, env=self.env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.log, text=True, encoding='utf-8', bufsize=1)
                self.send({'type': 'hello', 'protocol': PROTOCOL})
                threading.Thread(target=self.read, args=(self.proc, self.ready), name='engine', daemon=True).start()
            proc, ready = self.proc, self.ready
        if not ready.wait(READY):
            raise RuntimeError('the engine did not start')
        return proc

    def start(self, run, told, hear):
        """`hear` gets every line about this run, in order, the last one its `done`."""
        self.running()
        with self.lock:
            self.runs[run] = hear
        self.send({'type': 'start', 'run': run, **told})

    def send(self, value):
        line = json.dumps(value, ensure_ascii=False)
        with self.lock:
            try:
                self.proc.stdin.write(line + '\n')
                self.proc.stdin.flush()
            except (OSError, ValueError):
                pass  # it ended: read() ends its runs

    def read(self, proc, ready):
        for line in proc.stdout:
            said = json.loads(line)
            if said['type'] == 'ready':
                if said.get('protocol') != PROTOCOL:
                    LOG.error('engine speaks protocol %s, not %s', said.get('protocol'), PROTOCOL)
                    proc.kill()
                    break
                ready.set()
                continue
            hear = self.runs.get(said.get('run'))
            if said['type'] == 'done':
                self.runs.pop(said.get('run'), None)
            if hear:  # a line of a kind the runner doesn't know is passed over there
                try:
                    hear(said)
                except Exception as error:  # noqa: BLE001 - one run's trouble never deafens the others
                    LOG.error('engine line failed kind=%s error=%s', said['type'], type(error).__name__)
        with self.lock:  # it ended: its runs are over, and nothing of theirs is allowed any more
            gone, self.runs = self.runs, {}
        for run, hear in gone.items():
            hear({'type': 'done', 'run': run, 'status': 'lost', 'error': 'runtime_lost'})

    def close(self):
        with self.lock:
            if self.proc and self.proc.poll() is None:
                self.proc.stdin.close()
                self.proc.wait(5)
