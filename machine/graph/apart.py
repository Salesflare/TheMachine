"""The graph worker's rebuild (graph.build), in a process of its own. A build takes ten to thirty seconds on a big
mailbox, every half hour and after edits, and ran in the server's own process: all that time each page request
waited its turn for Python, and an api/status that takes a tenth of a second took several. Here a child process opens
the same database (its own connection, the same message key), runs the same build, and hands its summary back; the
server only waits on the pipe, which leaves Python to the requests.

The child shares the OpenClaw command slots, and a busy slot skips this round (Busy).
Nothing changes in what is built: the same code reads and writes the same rows, in the same transactions, and a build
that meets an edit is Outdated here as there. Where a child can't run (the sandbox refuses programs, an install
without its interpreter, a child that fails), the caller builds in-process as before. A child stopped by a signal
(the kernel at the service's memory ceiling, or the service stopping) is not: the same build here would need the same
memory on top of the server's own, so this round is skipped (Stopped) and the worker tries again later. The service
stopping is no error (Stopped.shutdown); a SIGKILL while it runs (Killed: out of memory) is reported as one.

Both ways across the pipe are pickles of plain values only (machine.shared_graph.apart._Plain refuses any class)."""
from __future__ import annotations

import contextlib
import gc
import logging
import pickle
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path

from machine import child_oom, openclaw_cli, peak_work
from machine.shared_graph.apart import Busy, Killed, Stopped, _dumps, _loads, _set_state, _state, stopped  # noqa: F401 (Busy, Killed, Stopped: for callers)

LOG = logging.getLogger('personal-assistant')
TIMEOUT = 1800  # seconds: a child that takes longer is stopped (its transaction ends with it), and this build runs in-process


def run(store, config, now, team, kin, history, lock_last, tries=None, saved=None, check=None):
    """graph.build's summary from a child process; raises graph.Outdated where the build would or Busy if there is
    no slot; None when the caller should build in-process. check: today, to hold the build against one from the messages
    after it, once a day (fill.check): what differed is the summary's 'differs'."""
    from machine.graph import core as graph
    found = _child(store, {'config': config, 'now': now, 'team': set(team or ()), 'kin': kin, 'history': history, 'lock_last': lock_last,
                           'tries': tries, 'saved': None if saved is None else str(saved), 'check': check})
    if found is None:
        return None
    if found.get('outdated'):
        raise graph.Outdated()
    return found.get('built')


def fill(store, config, now, seconds, saved=None):
    """What a build reads who is on each message from (machine/graph/fill.py), filled for so many seconds in a child process.
    True when nothing is left, None when no child can run: then a build reads the messages, as before. Raises Busy, Stopped."""
    return (_child(store, {'config': config, 'now': now, 'fill': seconds, 'saved': None if saved is None else str(saved)}) or {}).get('filled')


def _child(store, request):
    """What work() says to this request in a child process, None when none can run or it failed."""
    path, key = getattr(store, 'path', None), getattr(store, '_seal_key', None)
    if path is None or (getattr(store, 'sealer', None) and not key):
        return None
    with openclaw_cli.slot(wait=False), peak_work.mark('graph'):
        try:
            request = _dumps({**request, 'path': str(path), 'key': key, 'protected': bool(getattr(store, 'protected', False)), 'state': _state()})
        except (pickle.PicklingError, TypeError, RuntimeError, AttributeError) as error:  # a setting changing meanwhile
            LOG.info('graph build in-process reason=%s', type(error).__name__)
            return None
        root = Path(__file__).resolve().parents[2]
        try:
            child = subprocess.Popen([sys.executable, '-m', 'machine.graph.apart'], stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=root)
        except (OSError, ValueError, RuntimeError, PermissionError) as error:  # the sandbox's guard, or no interpreter
            LOG.info('graph build in-process reason=%s', type(error).__name__)
            return None
        try:
            out, err = child.communicate(request, timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            child.kill()
            child.communicate()
            LOG.warning('graph build in-process reason=timeout')
            return None
    if child.returncode < 0:
        LOG.warning('graph build skipped reason=child_stopped code=%s', child.returncode)
        raise stopped(child.returncode)
    if child.returncode != 0:
        # the error's type only (the last line's start): never anything it read
        LOG.warning('graph build in-process reason=child_exit code=%s error=%s', child.returncode,
                    (err or b'').decode('utf-8', 'replace').strip().rsplit('\n', 1)[-1].split(':', 1)[0][:80])
        return None
    try:
        found = _loads(out)
    except (pickle.UnpicklingError, EOFError, ValueError, TypeError) as error:
        LOG.warning('graph build in-process reason=%s', type(error).__name__)
        return None
    for line in found.get('slow_writes') or ():
        LOG.warning('%s', line)
    return found


def _connect(path, key, protected):
    """A connection as Store.connect makes one (machine/store/core.py), for writing."""
    import message_seal
    from machine.timing import StoreConnection
    db = sqlite3.connect(path, timeout=20, factory=StoreConnection)
    db.row_factory = sqlite3.Row
    db.protected = protected
    if key:
        message_seal.attach(db, message_seal.Sealer(key))
        db.execute('PRAGMA secure_delete=ON')
    db.execute('PRAGMA foreign_keys=ON')
    db.isolation_level = None  # graph.build runs its own transaction
    return db


class SlowWrites(logging.Handler):
    """The child's own "slow database write" lines (machine/timing.py): it has no log, so the server writes them (run)."""

    def __init__(self):
        super().__init__()
        self.lines = []

    def emit(self, record):
        line = record.getMessage()
        if line.startswith('slow database write '):
            self.lines.append(line)


def build(db, request):
    """The child's work: the same build the graph worker runs. {'built': summary} or {'outdated': True}."""
    from machine.graph import core as graph, fill, setup
    if request.get('fill'):
        return {'filled': fill.some(fill.on(db), setup.owner_config(request['config'], request.get('saved'))[0], request['now'], request['fill'])}
    what = (db, request['config'], request['now'], request['team'], request['kin'])
    try:
        built = graph.build(*what, history=request['history'], lock_last=request['lock_last'], tries=request.get('tries'), saved=request.get('saved'))
    except graph.Outdated:
        return {'outdated': True}
    if request.get('check'):
        built['differs'] = fill.check(db, lambda: graph.build(*what, history=True, lock_last=False, tries=1, saved=request.get('saved'), lists=False),
                                      built, request['check'])
    return {'built': built}


def work(request):
    """build on a connection of its own, with how long each slow write transaction held the database (SlowWrites)."""
    slow = SlowWrites()
    LOG.addHandler(slow)
    try:
        with contextlib.closing(_connect(request['path'], request['key'], request['protected'])) as db:
            found = build(db, request)
    finally:
        LOG.removeHandler(slow)
    return {**found, 'slow_writes': slow.lines}


def main():
    started = time.time()
    child_oom.raise_score()
    from machine.store import graph_history
    gc.disable()  # it ends after one build: looking for cycles in millions of rows that all stay finds nothing and takes seconds
    graph_history.KEEP = False  # this process builds once and ends: history streams, nothing kept for a next build
    threading.current_thread().name = 'graph-build'  # in its slow write lines
    request = _loads(sys.stdin.buffer.read())
    _set_state(request['state'])
    found = work(request)
    if found.get('built'):
        from machine.graph import resume
        found['built']['code'] = resume.code(started)
    sys.stdout.buffer.write(_dumps(found))
    sys.stdout.buffer.flush()


if __name__ == '__main__':
    main()
