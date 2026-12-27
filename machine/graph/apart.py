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


def run(store, config, now, team, kin, history, lock_last, tries=None, saved=None, lists=True):
    """graph.build's summary from a child process; raises graph.Outdated where the build would or Busy if there is
    no slot; None when the caller should build in-process. lists: graph.build's."""
    from machine.graph import core as graph
    found = _child(store, {'config': config, 'now': now, 'team': set(team or ()), 'kin': kin, 'history': history, 'lock_last': lock_last,
                           'tries': tries, 'saved': None if saved is None else str(saved), 'lists': lists})
    if found is None:
        return None
    if found.get('outdated'):
        raise graph.TooSlow() if found.get('slow') else graph.Outdated()
    return found.get('built')


def fill(store, config, now, seconds, saved=None, yields=False):
    """What a build reads who is on each message from (machine/graph/fill.py), filled for so many seconds in a child process.
    True when nothing is left, None when no child can run: then a build reads the messages, as before. yields: it ends when a Do it or a review starts (apart.give_way).
    Raises Busy, Stopped."""
    return (_child(store, {'config': config, 'now': now, 'fill': seconds, 'yields': yields,
                           'saved': None if saved is None else str(saved)}) or {}).get('filled')


def check(store, config, now, team, kin, day, how, saved=None, yields=False):
    """The lists held against the messages (how: full or part, machine/graph/fill.py check and check_part; compare, machine/graph/held.py),
    or a build of only some people against one of everyone (changed, fill.check_changed), in a child process:
    {table: rows} that differed, None when they could not be. yields, raises: as fill."""
    return (_child(store, {'config': config, 'now': now, 'team': set(team or ()), 'kin': kin, 'check': day, 'how': how, 'yields': yields,
                           'saved': None if saved is None else str(saved)}) or {}).get('differs')


def _child(store, request):
    """What work() says to this request in a child process, None when none can run or it failed."""
    where = apart.readable(store)
    if where is None:
        return None
    out = apart.call('machine.graph.apart', lambda: {**request, **where, 'state': _state()}, 'graph fill' if 'fill' in request else 'graph check' if 'check' in request else 'graph build', 'graph', TIMEOUT)
    if out is None:
        return None
    try:
        found = _loads(out)
    except (pickle.UnpicklingError, EOFError, ValueError, TypeError) as error:
        LOG.warning('graph build in-process reason=%s', type(error).__name__)
        return None
    for line in found.get('slow_writes') or ():
        LOG.warning('%s', line)
    for line in found.get('errors') or ():
        LOG.error('%s', line)
    return found


def _connect(path, key, protected):
    """A connection as Store.connect makes one (machine/store/core.py), for writing."""
    from machine import message_seal
    from machine.timing import StoreConnection
    db = sqlite3.connect(path, timeout=20, factory=StoreConnection)
    db.row_factory = sqlite3.Row
    db.protected = protected
    if key:
        message_seal.attach(db, message_seal.Sealer(key))
        db.execute('PRAGMA secure_delete=ON')
    db.execute('PRAGMA foreign_keys=ON')
    db.execute('PRAGMA synchronous=NORMAL')  # all it writes is made from the messages: no commit waits for the disk (machine/write_turns.py)
    db.isolation_level = None  # graph.build runs its own transaction
    return db


class SlowWrites(logging.Handler):
    """The child's own "slow database write" lines (machine/timing.py) and errors: it has no log, so the server writes them (_child)."""

    def __init__(self):
        super().__init__()
        self.lines, self.errors = [], []

    def emit(self, record):
        line = record.getMessage()
        if line.startswith('slow database write '):
            self.lines.append(line)
        elif record.levelno >= logging.ERROR:
            self.errors.append(line)


def build(db, request):
    """The child's work: the same build the graph worker runs. {'built': summary} or {'outdated': True} (with 'slow' when the disk was why); or what fill or check asked for."""
    from machine.graph import core as graph, fill, follow, held, setup
    if request.get('fill'):
        return {'filled': fill.some(fill.on(db), setup.owner_config(request['config'], request.get('saved'))[0], request['now'], request['fill'])}
    what = (db, request['config'], request['now'], request['team'], request['kin'])
    if request.get('check'):
        again = lambda lists: graph.build(*what, history=True, lock_last=False, tries=1, saved=request.get('saved'), lists=lists)
        owner = setup.owner_config(request['config'], request.get('saved'))[0]
        both = lambda some=False: held.both(db, owner, *what[2:], some=some)
        if request['how'] == 'compare':
            return {'differs': both()}
        differs = {}
        if request['how'] == 'part':
            differs = fill.check_part(db, owner, request['now'], request['check'])
        elif request['how'] == 'full':
            differs = fill.check(db, both, again, request['check'])
        if differs == {} and follow.following(db):  # the lists are right: is what was built of only some people?
            differs = fill.check_changed(db, lambda: both(some=True), again)
        return {'differs': differs}
    try:
        built = graph.build(*what, history=request['history'], lock_last=request['lock_last'], tries=request.get('tries'), saved=request.get('saved'),
                            lists=request['lists'])
    except graph.Outdated as met:
        return {'outdated': True, **({'slow': True} if isinstance(met, graph.TooSlow) else {})}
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
    return {**found, 'slow_writes': slow.lines, 'errors': slow.errors}


def main():
    started = time.time()
    child_oom.raise_score()
    from machine.store import graph_history
    gc.disable()  # it ends after one build: looking for cycles in millions of rows that all stay finds nothing and takes seconds
    graph_history.KEEP = False  # this process builds once and ends: history streams, nothing kept for a next build
    threading.current_thread().name = 'graph-build'  # in its slow write lines
    request = _loads(sys.stdin.buffer.read())
    _set_state(request['state'])
    if request.get('yields'):
        apart.give_way(request['path'], request['key'], request['protected'], request['config'])
    found = work(request)
    if found.get('built'):
        from machine.graph import resume
        found['built']['code'] = resume.code(started)
    apart.answer(found)


if __name__ == '__main__':
    main()
