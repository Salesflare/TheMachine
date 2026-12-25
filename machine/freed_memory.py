"""Few pools of freed memory. glibc keeps what a thread frees in a pool (an arena): up to eight per processor core in 2.39
(Ubuntu 24.04), about one per core in 2.44. This service has some ninety threads: most only wait, one for each connected
account, and each kept a pool as large as the most it ever read at once. On a big mailbox those pools held more than all
the service's own data. Sharing a few, a thread uses what another freed."""
import sys

from machine import openclaw_cli

LAYER = 0
POOLS = 4  # two made pages up to 4% slower with four requests at a time, four no slower
POOLS_SHORT = 2  # with less memory than SHORT in the whole computer that little time is worth it
SHORT = 6 * 1024 ** 3  # a Standard server has 4 GB
M_ARENA_MAX = -8  # malloc.h


def few_pools(total=None):
    """At most so many from here on, called before the service starts its threads: a pool that exists stays. total: the
    computer's memory in bytes. True when set; nothing happens on macOS, Windows or a Linux without glibc."""
    if sys.platform != 'linux':
        return False
    pools = POOLS_SHORT if (total or openclaw_cli.memory_bytes() or SHORT) < SHORT else POOLS
    try:
        import ctypes  # here: a Python whose ctypes doesn't load still runs everything else
        return bool(ctypes.CDLL(None).mallopt(M_ARENA_MAX, pools))
    except (ImportError, OSError, AttributeError):  # musl has no mallopt
        return False
