"""Once an hour in the service log: what the service holds in memory, and how much of that nothing uses (docs/operations.md).

    app memory resident=410MB swapped=540MB used=520MB freed=130MB mapped=210MB index=72MB threads=101

resident and swapped: the service's own pages, in memory and swapped out. used, freed and mapped are glibc's: what the
service asked it for and still holds, what it gave back that glibc keeps for later, and large blocks of their own.
freed also counts pages glibc already returned to the system: read a gain from resident and swapped.
Python's small objects and the threads' stacks are outside these three: they
are the rest of resident and swapped. index: the vectors search keeps.
A `-` can't be told on this system. Numbers only, no database read."""
import re
import sys
import threading
import time

from machine.config import LOG
from machine.search import embeddings

LAYER = 3  # over search, for the size of its index
EVERY = 3600  # seconds
_NUMBERS = ('arena', 'ordblks', 'smblks', 'hblks', 'hblkhd', 'usmblks', 'fsmblks', 'uordblks', 'fordblks', 'keepcost')


def _pages():
    """(in memory, swapped out) in bytes, of the service's own pages; None each where there is no /proc."""
    try:
        with open('/proc/self/status', encoding='ascii', errors='replace') as f:
            found = dict(re.findall(r'^(RssAnon|VmSwap):\s+(\d+) kB$', f.read(), re.M))
    except OSError:
        found = {}
    return tuple(int(found[name]) * 1024 if name in found else None for name in ('RssAnon', 'VmSwap'))


def _heap():
    """(used, freed, mapped) in bytes, over all of glibc's pools; None each on another system or a glibc before 2.33.
    It takes some milliseconds: each pool is held while its free pieces are counted."""
    if sys.platform != 'linux':
        return None, None, None
    try:
        import ctypes  # here: a Python whose ctypes doesn't load still runs everything else

        class Heap(ctypes.Structure):  # struct mallinfo2, malloc.h
            _fields_ = [(name, ctypes.c_size_t) for name in _NUMBERS]
        ask = ctypes.CDLL(None).mallinfo2
        ask.restype = Heap
        said = ask()
        return said.uordblks, said.fordblks, said.hblkhd
    except (OSError, AttributeError, ImportError):
        return None, None, None


def line():
    numbers = zip(('resident', 'swapped', 'used', 'freed', 'mapped', 'index'), (*_pages(), *_heap(), embeddings.indexes_held()))
    return ' '.join(f'{name}=' + ('-' if n is None else f'{n >> 20}MB') for name, n in numbers) + f' threads={threading.active_count()}'


class Hourly:
    """The line, when an hour went by since the last one (the first at once)."""

    def __init__(self):
        self.last = None

    def step(self):
        at = time.monotonic()
        if self.last is None or at - self.last >= EVERY:
            self.last = at
            try:
                LOG.info('app memory %s', line())
            except Exception as error:  # noqa: BLE001 - only a number for support is missing; the upkeep goes on
                LOG.info('app memory error=%s', type(error).__name__)
