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

The request and the answer cross the pipe as pickles of plain values only (dicts, lists, tuples, sets, text, numbers):
_Plain refuses any class, so a pickle can't make an object or run code."""
from __future__ import annotations

import io
import logging
import pickle
import signal
import sqlite3
import subprocess
import sys
from pathlib import Path
import timeutil
from machine import child_oom, openclaw_cli, peak_work
from machine.openclaw_cli import SlotBusy as Busy  # noqa: F401 (for callers)

LOG = logging.getLogger('personal-assistant')
TIMEOUT = 900  # seconds: a child that takes longer is stopped, and this round collects in-process as before
# The signals a stopping service sends: systemd stops the whole cgroup at once (KillMode=control-group), the child too,
# often before the server's own SIGTERM handler has set its stop flag; Ctrl-C reaches the child's process group alike
SHUTDOWN = (signal.SIGTERM, signal.SIGINT)


class Stopped(Exception):
    """A child (this one or machine.graph.apart's) was stopped by a signal: nothing this round, and nothing in-process either.
    signal: its number; shutdown: one the service's own stop sends, so no error of ours."""

    def __init__(self, signal=None):
        super().__init__()
        self.signal = signal

    @property
    def shutdown(self):
        return self.signal in SHUTDOWN


class Killed(Stopped):
    """Stopped by SIGKILL while the service runs on: the kernel's or systemd-oomd's out-of-memory kill, a memory signal."""


def stopped(returncode):
    """The Stopped for a child's negative returncode (-N: signal N)."""
    return (Killed if -returncode == getattr(signal, 'SIGKILL', 9) else Stopped)(-returncode)


class _Plain(pickle.Unpickler):
    def find_class(self, module, name):
        raise pickle.UnpicklingError(module, name)  # never shown: run() logs only the error's type


def _loads(data):
    return _Plain(io.BytesIO(data)).load()


def _dumps(value):
    return pickle.dumps(value, protocol=pickle.HIGHEST_PROTOCOL)


def _state():
    """What collect reads besides the database and its arguments: the clock (a pinned one too), the time zone and
    the owner's language and locale."""
    import locale_prefs
    return {'pinned': timeutil.PINNED.isoformat() if timeutil.PINNED else None, 'tz': timeutil.LOCAL_TZ.key,
            'locale': dict(locale_prefs._current)}


def _set_state(state):
    import locale_prefs
    timeutil.pin(state['pinned'])
    timeutil.set_timezone(state['tz'])
    locale_prefs._current.update(state['locale'])


def run(store, scope_args, keys, secret, kept, grants, reads=False):
    """[(records, threads, stats, files, held)] for the Fleet's scope and then each grant's (scope.granted(*grant)),
    collected in a child process; raises Busy if there is no slot; None when the caller should collect in-process.
    store: the Store whose database it reads; scope_args: Scope's after db (accounts, internal, mine, personal).
    reads: (that list, the tables it read, the people it looked at), so the next round can tell nothing it reads
    changed, or only the records' scores (machine/shared_graph/since.py)."""
    path, key = getattr(store, 'path', None), getattr(store, '_seal_key', None)
    if path is None or (getattr(store, 'sealer', None) and not key):
        return None
    with openclaw_cli.slot(wait=False), peak_work.mark('fleet_graph'):
        request = _dumps({'path': str(path), 'key': key, 'protected': bool(getattr(store, 'protected', False)),
                          'scope': [sorted(a) if isinstance(a, (set, frozenset)) else a for a in scope_args], 'keys': list(keys),
                          'secret': secret, 'kept': set(kept), 'grants': [list(map(sorted, g)) for g in grants], 'state': _state()})
        root = Path(__file__).resolve().parents[2]
        try:
            child = subprocess.Popen([sys.executable, '-m', 'machine.shared_graph.apart'], stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=root)
        except (OSError, ValueError, RuntimeError, PermissionError) as error:  # the sandbox's guard, or no interpreter
            LOG.info('shared graph collect in-process reason=%s', type(error).__name__)
            return None
        try:
            out, err = child.communicate(request, timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            child.kill()
            child.communicate()
            LOG.warning('shared graph collect in-process reason=timeout')
            return None
    if child.returncode < 0:
        LOG.warning('shared graph collect skipped reason=child_stopped code=%s', child.returncode)
        raise stopped(child.returncode)
    if child.returncode != 0:
        # the error's type only (the last line's start): never anything it read
        LOG.warning('shared graph collect in-process reason=child_exit code=%s error=%s', child.returncode,
                    (err or b'').decode('utf-8', 'replace').strip().rsplit('\n', 1)[-1].split(':', 1)[0][:80])
        return None
    try:
        answer = _loads(out)
        found, read, nodes = answer['found'], sorted(answer['read']), answer['nodes']
    except (pickle.UnpicklingError, EOFError, ValueError, TypeError, KeyError) as error:
        LOG.warning('shared graph collect in-process reason=%s', type(error).__name__)
        return None
    return (found, read, nodes) if reads else found


def _connect(path, key, protected):
    import message_seal
    db = sqlite3.connect(path, timeout=20, factory=message_seal.Connection)
    db.row_factory = sqlite3.Row
    db.protected = protected
    if key:
        message_seal.attach(db, message_seal.Sealer(key))
    db.execute('PRAGMA query_only=ON')  # this process only reads
    return db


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
