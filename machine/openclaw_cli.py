"""How many `openclaw` commands The Machine runs at once.

Each `openclaw` command loads all of OpenClaw: a launcher of about 65 MB and a process that grows to 300 to 500 MB
before it answers (a model status, a usage reading, a probe turn, a search). A hosted 4 GB Machine gives The Machine a
ceiling of 900 MB for everything it runs (the hosting agent's memory guard). Right after a start every cache is empty,
so its workers asked OpenClaw several things at once: three such commands next to the app went over the ceiling, the
kernel stopped one and systemd restarted The Machine (2026-11-30, about a minute after each update's restart).

run() is subprocess.run for an `openclaw` command, with a slot: at most SLOTS run at once in this process, one per 4 GB
of memory, at most MAX_SLOTS. Waiting for a slot counts against the command's own timeout: one that got no slot in time
raises subprocess.TimeoutExpired, as one that took too long, which its caller already handles. tests/test_openclaw_cli.py
fails when app code starts an `openclaw` command another way."""
import contextlib
import os
import subprocess
import threading
import time
from pathlib import Path

LAYER = 0  # a leaf: only the standard library

GB4 = 3_900_000_000  # a "4 GB" server reports a little less
MAX_SLOTS = 4


def memory_bytes():
    """This computer's memory in bytes, or None when it can't be told."""
    try:
        return os.sysconf('SC_PHYS_PAGES') * os.sysconf('SC_PAGE_SIZE')
    except (AttributeError, OSError, ValueError, TypeError):
        return None


def slots(total=None):
    """How many `openclaw` commands may run at once: one per 4 GB, at least 1, at most MAX_SLOTS."""
    total = memory_bytes() if total is None else total
    if not total:
        return MAX_SLOTS
    return max(1, min(MAX_SLOTS, round(total / GB4)))


SLOTS = slots()
_free = threading.BoundedSemaphore(SLOTS)


@contextlib.contextmanager
def slot(timeout=None, clock=time.monotonic):
    """Hold one slot while the block runs; yields the seconds left of `timeout` (None: no limit). Raises
    subprocess.TimeoutExpired when none came free within `timeout`."""
    start, left = clock(), timeout
    if not _free.acquire(blocking=False):  # a free slot: the command gets all its time
        if not _free.acquire(timeout=None if timeout is None else max(float(timeout), 0)):
            raise subprocess.TimeoutExpired('openclaw', timeout)
        left = None if timeout is None else max(float(timeout) - (clock() - start), 0.1)
    try:
        yield left
    finally:
        _free.release()


def run(args, *, timeout=None, **kwargs):
    """subprocess.run(args, timeout=..., **kwargs) once a slot is free; the wait counts against `timeout`."""
    with slot(timeout) as left:
        return subprocess.run(args, timeout=left, **kwargs)


def is_openclaw(args):
    """Whether `args` starts an `openclaw` command (the binary by any path)."""
    try:
        return Path(str(args[0])).name.lower() in ('openclaw', 'openclaw.cmd', 'openclaw.exe')
    except (IndexError, TypeError, KeyError):
        return False


def run_any(args, **kwargs):
    """run for an `openclaw` command, subprocess.run for anything else: for helpers that run both."""
    return (run if is_openclaw(args) else subprocess.run)(args, **kwargs)
