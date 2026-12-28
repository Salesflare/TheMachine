"""How many heavy children The Machine runs at once, and which go first.

Each `openclaw` command loads all of OpenClaw: up to about 370 MB on Linux (520 without child_oom.SMALL_YOUNG)
including the launcher, main process, and the directory watch and read-only SQLite workers. A hosted 4 GB Machine gives this service a 900 MB memory ceiling. Even one command
alongside a graph rebuild or Shared Graph collect can put the service over that ceiling. On Linux these children raise
their own OOM score so the kernel prefers killing them to killing the server.

OpenClaw commands, graph rebuilds, and Shared Graph collects share SLOTS slots in this process, one per 4 GB of memory
and at most MAX_SLOTS. Two kinds of caller:
- run(): work the owner waits for (Help, dictation, the model picker, a skill install, browser recovery, the AI's
  check, turning the owner's jobs back on) waits its turn, the wait counted against the command's own timeout.
- try_run() and slot(wait=False): background commands and graph children never wait. With no slot free, or while a
  run() call waits for one (the owner goes first), they start nothing, and the worker tries again on its next round.
All raise SlotBusy, a subprocess.TimeoutExpired, when they get no slot: the child never ran, so nothing failed.
Callers treat it as "not checked yet, try again soon", never as a failure, a provider down or a sign-in that ended.

The same while OpenClaw's Gateway starts, as after this computer was: a command then makes it exit (machine/openclaw_gateway.py).
run() waits for it, try_run() starts nothing (_after_its_start).

Claude Code's own print mode (machine/models/claude_print.py) is not an `openclaw` command and never takes a slot: ungated() hands it
plain subprocess.run. tests/test_architecture.py checks that app code uses the gate."""
import contextlib
import logging
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

from machine import child_oom, openclaw_gateway, openclaw_off, openclaw_use, peak_work

LAYER = 0
LOG = logging.getLogger('personal-assistant')

GB4 = 3_900_000_000  # a "4 GB" server reports a little less
MAX_SLOTS = 4
KILLED = (-9, 137)  # stopped by the kernel at the service's memory ceiling: the command, or the process it waits for


closed = False  # this Machine works without OpenClaw (machine/openclaw_off.py): set once, as the app or a command loads its config
gateway = None  # the config by which its Gateway is found, set with it. None (a test, a tool): nobody looks whether it is starting


class SlotBusy(subprocess.TimeoutExpired):
    """No slot came free in time (none at once for background work): the child never started. Try again."""


def memory_bytes():
    """This computer's memory in bytes, or None when it can't be told."""
    try:
        return os.sysconf('SC_PHYS_PAGES') * os.sysconf('SC_PAGE_SIZE')
    except (AttributeError, OSError, ValueError, TypeError):
        return None


def slots(total=None):
    """How many gated children may run at once: one per 4 GB, at least 1, at most MAX_SLOTS."""
    total = memory_bytes() if total is None else total
    if not total:
        return MAX_SLOTS
    return max(1, min(MAX_SLOTS, round(total / GB4)))


SLOTS = slots()
_free = threading.BoundedSemaphore(SLOTS)
_count = threading.Lock()
_waiting = 0  # run() calls waiting for a slot: background work leaves the next free one to them


def waiting():
    """How many run() calls wait for a slot now."""
    return _waiting


def _wait_more(n):
    global _waiting
    with _count:
        _waiting += n


def free():
    """Whether try_run would get a slot now (one is free and no run() call waits): for background work that would
    otherwise prepare something first (a download) only to find the slot taken. A hint: try_run still decides."""
    return not _waiting and _free._value > 0


@contextlib.contextmanager
def slot(timeout=None, wait=True, clock=time.monotonic):
    """Hold one slot while the block runs; yields the seconds left of `timeout` (None: no limit). Raises SlotBusy when
    none came free within `timeout`, or at once with wait=False (also while a waiting caller is first in line)."""
    start, left = clock(), timeout
    if not wait:
        if _waiting or not _free.acquire(blocking=False):
            raise SlotBusy('openclaw', 0)
    else:
        _wait_more(1)  # counted before the first try: a try_run never slips in between
        try:
            if not _free.acquire(blocking=False):  # a free slot: the command gets all its time
                if not _free.acquire(timeout=None if timeout is None else max(float(timeout), 0)):
                    raise SlotBusy('openclaw', timeout)
                left = None if timeout is None else max(float(timeout) - (clock() - start), 0.1)
        finally:
            _wait_more(-1)
    try:
        yield left
    finally:
        _free.release()


def run(args, *, timeout=None, **kwargs):
    """subprocess.run(args, timeout=..., **kwargs) once a slot is free; the wait counts against `timeout`. For work the
    owner waits for."""
    with slot(_after_its_start(args, timeout)) as left:
        return _run(args, timeout=left, **kwargs)


def try_run(args, *, timeout=None, **kwargs):
    """subprocess.run(args, timeout=..., **kwargs) when a slot is free now, else SlotBusy at once. For background work."""
    _after_its_start(args, timeout, wait=False)
    with slot(timeout, wait=False) as left:
        return _run(args, timeout=left, **kwargs)


def _after_its_start(args, timeout, wait=True):
    """The seconds left of `timeout` once no Gateway is starting any more. SlotBusy when it still is."""
    if gateway is None or closed or not is_openclaw(args):
        return timeout
    if not wait:
        if openclaw_gateway.starting(gateway):
            raise SlotBusy('openclaw', 0)
        return timeout
    waited = openclaw_gateway.wait(gateway, openclaw_gateway.READY if timeout is None else min(timeout, openclaw_gateway.READY))
    if waited is None:
        raise SlotBusy('openclaw', timeout)
    return timeout if timeout is None else max(timeout - waited, 0.1)


@peak_work.mark('openclaw')
def _run(args, **kwargs):
    if closed and is_openclaw(args):
        raise openclaw_off.Off(openclaw_off.FLAG)
    if is_openclaw(args):
        openclaw_use.note()
    if sys.platform == 'linux':
        # Exec in the same child so its workers inherit the score. Python preexec_fn can deadlock a threaded server.
        done = subprocess.run([sys.executable, '-IS', child_oom.__file__, *args], **kwargs)
        if done.returncode in KILLED:  # which command, for a support report: its two words or its file, never what it was given
            LOG.warning('openclaw command killed command=%s code=%s', '-'.join(Path(a).name for a in args[1:3]), done.returncode)
        return done
    return subprocess.run(args, **kwargs)


def ungated(call):
    """`call` for a command that is not `openclaw` (Claude Code's print mode): subprocess.run in place of either gate, a
    test's stand-in as it is."""
    return subprocess.run if call in (run, try_run) else call


def busy(error):
    """Whether `error` is a command that never started for want of a slot (SlotBusy)."""
    return isinstance(error, SlotBusy)


def is_openclaw(args):
    """Whether `args` starts an `openclaw` command (the binary by any path)."""
    try:
        return Path(str(args[0])).name.lower() in ('openclaw', 'openclaw.cmd', 'openclaw.exe')
    except (IndexError, TypeError, KeyError):
        return False


def run_any(args, **kwargs):
    """run for an `openclaw` command, subprocess.run for anything else: for helpers that run both."""
    return (run if is_openclaw(args) else subprocess.run)(args, **kwargs)
