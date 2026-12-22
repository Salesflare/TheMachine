"""Fewer pools of freed memory. glibc keeps what a thread frees in a pool (an arena), up to eight per processor core, and
this service has some ninety threads: on a big mailbox those pools held more than all the service's own data. Sharing
two costs a request a little time (threads wait for each other), so only a computer short of memory does it."""
import sys

from machine import openclaw_cli

LAYER = 0
POOLS = 2  # four held more memory and were no faster
SHORT = 6 * 1024 ** 3  # less memory than this in the whole computer: a Standard server has 4 GB
M_ARENA_MAX = -8  # malloc.h


def few_pools(total=None):
    """At most POOLS from here on, called before the service starts its threads: a pool that exists stays. True when
    set; nothing happens on a computer with SHORT memory or more (total: its bytes), nor on macOS, Windows or a Linux
    without glibc."""
    if sys.platform != 'linux' or (total or openclaw_cli.memory_bytes() or SHORT) >= SHORT:
        return False
    try:
        import ctypes  # here: a Python whose ctypes doesn't load still runs everything else
        return bool(ctypes.CDLL(None).mallopt(M_ARENA_MAX, POOLS))
    except (ImportError, OSError, AttributeError):  # musl has no mallopt
        return False
