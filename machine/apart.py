"""Heavy background work in a process of its own, beside the server: what the Graph's rebuild (machine/graph/apart.py), the
Shared Graph's collect (machine/shared_graph/apart.py) and the steps that only read (machine/steps_apart.py) have in common.

Python runs one calculation at a time in a process, so a page waits for every one that runs beside it: a to-do list that
takes half a second took two to four. A child has a Python of its own, and the server only waits on the pipe.

One at a time where memory is short: a child takes one of the OpenClaw command slots (machine/openclaw_cli.py: one on a
4 GB Machine), so it never runs beside a Graph build, another step or an `openclaw` command, and a busy slot is Busy: the
caller tries again on its next round. It ends when its work does, or when the server ends (end): systemd stops the whole
service, but on a Mac, on Windows or started by hand nobody else would.

Where a child can't run (the sandbox refuses programs, an install without its interpreter, a child that fails), call()
gives None and the caller works in-process, as before. One stopped by a signal (the kernel at the service's memory
ceiling, or the service stopping) is Stopped: the same work here would need the same memory on top of the server's own.

Both ways across the pipe are pickles of plain values only (dicts, lists, tuples, sets, text, numbers): _Plain refuses
any class, so a pickle can't make an object or run code."""
from __future__ import annotations

import atexit
import contextlib
import datetime as dt
import io
import logging
import os
import pickle
import signal
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path

from machine import timeutil
from machine import openclaw_cli, peak_work
from machine.openclaw_cli import SlotBusy as Busy  # noqa: F401 (for callers)

LAYER = 1  # starts the server's own children; what they do is the caller's
LOG = logging.getLogger('personal-assistant')
# The signals a stopping service sends: systemd stops the whole cgroup at once (KillMode=control-group), the child too,
# often before the server's own SIGTERM handler has set its stop flag; Ctrl-C reaches the child's process group alike
SHUTDOWN = (signal.SIGTERM, signal.SIGINT)
_children, _children_lock, _over = set(), threading.Lock(), threading.Event()


class Stopped(Exception):
    """A child was stopped by a signal: nothing this round, and nothing in-process either.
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
    """What a child reads besides the database and its arguments: the clock (a pinned one too), the time zone and
    the owner's language and locale."""
    from machine import locale_prefs
    return {'pinned': timeutil.PINNED.isoformat() if timeutil.PINNED else None, 'tz': timeutil.LOCAL_TZ.key,
            'locale': dict(locale_prefs._current)}


def _set_state(state):
    from machine import locale_prefs
    timeutil.pin(state['pinned'])
    timeutil.set_timezone(state['tz'])
    locale_prefs._current.update(state['locale'])


def readable(store):
    """The database and its message key for a child, {'path', 'key', 'protected'}; None when no child can open it."""
    path, key = getattr(store, 'path', None), getattr(store, '_seal_key', None)
    if path is None or (getattr(store, 'sealer', None) and not key):
        return None
    return {'path': str(path), 'key': key, 'protected': bool(getattr(store, 'protected', False))}


@atexit.register
def end():
    """The server ends: the children it still has end with it, and none starts any more."""
    with _children_lock:
        _over.set()
        left = list(_children)
    for child in left:
        child.terminate()
    for child in left:
        try:
            child.wait(5)
        except subprocess.TimeoutExpired:
            child.kill()


def call(module, request, what, mark, timeout):
    """What `python -m module` answers to request() (a call: made once there is a slot), as bytes; None when the caller
    should do it in-process. Raises Busy without a free slot and Stopped for a child stopped by a signal. what: the work
    in log lines; mark: its word in peak_work.CHILDREN."""
    with openclaw_cli.slot(wait=False), peak_work.mark(mark):
        try:
            data = _dumps(request())
        except (pickle.PicklingError, TypeError, RuntimeError, AttributeError) as error:  # a setting changing meanwhile
            LOG.info('%s in-process reason=%s', what, type(error).__name__)
            return None
        try:
            with _children_lock:
                if _over.is_set():
                    raise Stopped(signal.SIGTERM)
                child = subprocess.Popen([sys.executable, '-m', module], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                         stderr=subprocess.PIPE, cwd=Path(__file__).resolve().parents[1])
                _children.add(child)
        except (OSError, ValueError, RuntimeError, PermissionError) as error:  # the sandbox's guard, or no interpreter
            LOG.info('%s in-process reason=%s', what, type(error).__name__)
            return None
        try:
            out, err = child.communicate(data, timeout=timeout)
        except subprocess.TimeoutExpired:
            child.kill()
            child.communicate()
            LOG.warning('%s in-process reason=timeout', what)
            return None
        finally:
            _children.discard(child)
    if _over.is_set():  # ended by end(); on Windows its code doesn't say so
        raise Stopped(signal.SIGTERM)
    if child.returncode < 0:
        LOG.warning('%s skipped reason=child_stopped code=%s', what, child.returncode)
        raise stopped(child.returncode)
    if child.returncode != 0:
        # the error's type only (the last line's start): never anything it read
        LOG.warning('%s in-process reason=child_exit code=%s error=%s', what, child.returncode,
                    (err or b'').decode('utf-8', 'replace').strip().rsplit('\n', 1)[-1].split(':', 1)[0][:80])
        return None
    return out


def running(db, config):
    """Whether a Do it or a review runs now. With automatic reviews turned off nobody ends the row of one that was going
    (App.review_step): past the time a review may take, it is one left from before and nothing runs."""
    settings, since = config.get('review_worker') or {}, ''
    if not settings.get('enabled'):
        most = settings.get('timeout_seconds', 1500) + settings.get('outage_grace_seconds', 600)  # as review_step has it
        since = (timeutil.clock() - dt.timedelta(seconds=most)).isoformat()
    return bool(db.execute("SELECT EXISTS(SELECT 1 FROM preparations WHERE status IN ('starting','running')) OR EXISTS(SELECT 1 FROM review_runs "
                           "WHERE status IN ('starting','running','recovering') AND (preview=1 OR started_at>=?))", (since,)).fetchone()[0])


_answer = threading.Lock()  # a child answers once: its work, or that it gave way


def answer(found):
    """What the child hands back, unless it is giving way."""
    if not _answer.acquire(blocking=False):
        threading.Event().wait()  # give_way ends the process
    sys.stdout.buffer.write(_dumps(found))
    sys.stdout.buffer.flush()


def give_way(path, key, protected, config):
    """In a child whose work can wait: as soon as a Do it or a review starts, the child ends with {'gave_way': True}. What it
    had not committed is as before."""
    def watch():
        with contextlib.closing(reading(path, key, protected)) as db:
            while not running(db, config):
                time.sleep(1)
        if _answer.acquire(blocking=False):
            sys.stdout.buffer.write(_dumps({'gave_way': True}))
            sys.stdout.buffer.flush()
            os._exit(0)
    threading.Thread(target=watch, name='give-way', daemon=True).start()


def reading(path, key, protected):
    """A child's own connection, for reading only."""
    from machine import message_seal
    db = sqlite3.connect(path, timeout=20, factory=message_seal.Connection)
    db.row_factory = sqlite3.Row
    db.protected = protected
    if key:
        message_seal.attach(db, message_seal.Sealer(key))
    db.execute('PRAGMA query_only=ON')
    return db
