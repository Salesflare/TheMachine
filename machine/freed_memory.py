"""Fewer pools of freed memory. glibc keeps what a thread frees in a pool (an arena), up to eight per processor core, and
this service has some ninety threads: on a big mailbox those pools held more than all the service's own data."""
import sys

LAYER = 0
POOLS = 2  # Python runs one thread at a time, so more gain nothing
M_ARENA_MAX = -8  # malloc.h


def few_pools():
    """At most POOLS from here on, called before the service starts its threads: a pool that exists stays. True when
    set; elsewhere (macOS, Windows, a Linux without glibc) nothing happens."""
    if sys.platform != 'linux':
        return False
    try:
        import ctypes  # here: a Python whose ctypes doesn't load still runs everything else
        return bool(ctypes.CDLL(None).mallopt(M_ARENA_MAX, POOLS))
    except (ImportError, OSError, AttributeError):  # musl has no mallopt
        return False
