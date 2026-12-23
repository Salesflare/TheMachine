"""The Shared Graph's reads for a publish (shared_graph.collect), in a process of their own. Collecting reads every
shared thread, about half a gigabyte on a big mailbox, and ran in the server's own process: for its ten seconds and
more every round, each page request waited its turn for Python and took two to ten times as long. Here a child process
reads the same database (its own read-only connection, the same message key), runs the same collect, and hands the
result back; the server only waits on the pipe, which leaves Python to the requests.

The child shares the OpenClaw command slots, and a busy slot skips this round (Busy).
Nothing changes in what is published: the same code reads the same rows. Where a child can't run (the sandbox refuses
programs, an install without its interpreter, a child that fails), collect runs in this process as before. A child
stopped by a signal (the kernel at the service's memory ceiling, or the service stopping) is not: the same reads here
would need the same memory on top of the server's own, so the round is skipped (Stopped) and the next one reads again.

How the child starts, stops and answers: machine/apart.py."""
from __future__ import annotations

import logging
import pickle
import sqlite3
import sys

from machine import apart, child_oom
from machine.apart import reading as _connect, Busy, Killed, Stopped, _dumps, _loads, _set_state, _state, stopped  # noqa: F401 (for callers)

LOG = logging.getLogger('personal-assistant')
TIMEOUT = 900  # seconds: a child that takes longer is stopped, and this round collects in-process as before


def run(store, scope_args, keys, secret, kept, grants, reads=False):
    """[(records, threads, stats, files, held)] for the Fleet's scope and then each grant's (scope.granted(*grant)),
    collected in a child process; raises Busy if there is no slot; None when the caller should collect in-process.
    store: the Store whose database it reads; scope_args: Scope's after db (accounts, internal, mine, personal).
    reads: (that list, the tables it read, the people it looked at), so the next round can tell nothing it reads
    changed, or only the records' scores (machine/shared_graph/since.py)."""
    where = apart.readable(store)
    if where is None:
        return None
    out = apart.call('machine.shared_graph.apart', lambda: {
        **where, 'scope': [sorted(a) if isinstance(a, (set, frozenset)) else a for a in scope_args], 'keys': list(keys),
        'secret': secret, 'kept': set(kept), 'grants': [list(map(sorted, g)) for g in grants], 'state': _state()},
        'shared graph collect', 'fleet_graph', TIMEOUT)
    if out is None:
        return None
    try:
        answer = _loads(out)
        found, read, nodes = answer['found'], sorted(answer['read']), answer['nodes']
    except (pickle.UnpicklingError, EOFError, ValueError, TypeError, KeyError) as error:
        LOG.warning('shared graph collect in-process reason=%s', type(error).__name__)
        return None
    return (found, read, nodes) if reads else found


def collect(db, request, nodes=None):
    """The child's work: the same collect calls graph_publish makes, in one read transaction. nodes: a dict to fill
    with the people they looked at (shared_graph.collect's nodes; the same for each)."""
    from machine.shared_graph import core as shared_graph
    scope = shared_graph.Scope(db, *request['scope'])
    out = []
    for grant in [None, *request['grants']]:
        held, looked = set(), {}
        records, threads, stats, files = shared_graph.collect(db, scope if grant is None else scope.granted(*grant), request['keys'],
                                                              request['secret'], held=held if grant is None else None,
                                                              kept=request['kept'], nodes=looked)
        out.append((records, threads, stats, files, held))
        if nodes is not None:
            nodes.setdefault('top', looked.get('top', []))
    return out


def reading(db, request):
    """(collect, the names of the tables it read (sqlite's authorizer, at each statement's prepare), the people it
    looked at). A fresh connection only: on one that cached a statement before, or with answers kept between calls
    (stamps.Kept), a read could go unseen, so the server's own connection never gives this (then a publish reads every
    round)."""
    read, nodes = set(), {}

    def note(action, table, *_):
        if action == sqlite3.SQLITE_READ and table:
            read.add(table)
        return sqlite3.SQLITE_OK
    db.set_authorizer(note)
    try:
        return collect(db, request, nodes), read, nodes
    finally:
        db.set_authorizer(None)


def main():
    child_oom.raise_score()
    request = _loads(sys.stdin.buffer.read())
    _set_state(request['state'])
    db = _connect(request['path'], request['key'], request['protected'])
    try:
        with db:
            db.execute('BEGIN')  # one snapshot for all of it, as the server's one connection had
            found, read, nodes = reading(db, request)
    finally:
        db.close()
    sys.stdout.buffer.write(_dumps({'found': found, 'read': sorted(read), 'nodes': nodes}))
    sys.stdout.buffer.flush()


if __name__ == '__main__':
    main()
