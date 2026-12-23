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

Both ways across the pipe are pickles of plain values only (machine.apart._Plain refuses any class)."""
from __future__ import annotations

import contextlib
import gc
import logging
import pickle
import sqlite3
import sys
import threading
import time

from machine import apart, child_oom
from machine.apart import Busy, Killed, Stopped, _dumps, _loads, _set_state, _state, stopped  # noqa: F401 (Busy, Killed, Stopped: for callers)

LOG = logging.getLogger('personal-assistant')
TIMEOUT = 1800  # seconds: a child that takes longer is stopped (its transaction ends with it), and this build runs in-process


def run(store, config, now, team, kin, history, lock_last, tries=None, saved=None):
    """graph.build's summary from a child process; raises graph.Outdated where the build would or Busy if there is
    no slot; None when the caller should build in-process."""
    from machine.graph import core as graph
    where = apart.readable(store)
    if where is None:
        return None
    out = apart.call('machine.graph.apart', lambda: {
        **where, 'config': config, 'now': now, 'team': set(team or ()), 'kin': kin, 'history': history, 'lock_last': lock_last,
        'state': _state(), 'tries': tries, 'saved': None if saved is None else str(saved)}, 'graph build', 'graph', TIMEOUT)
    if out is None:
        return None
    try:
        found = _loads(out)
    except (pickle.UnpicklingError, EOFError, ValueError, TypeError) as error:
        LOG.warning('graph build in-process reason=%s', type(error).__name__)
        return None
    for line in found.get('slow_writes') or ():
        LOG.warning('%s', line)
    if found.get('outdated'):
        raise graph.Outdated()
    return found.get('built')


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
    from machine.graph import core as graph
    try:
        return {'built': graph.build(db, request['config'], request['now'], request['team'], request['kin'], history=request['history'],
                                     lock_last=request['lock_last'], tries=request.get('tries'), saved=request.get('saved'))}
    except graph.Outdated:
        return {'outdated': True}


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
