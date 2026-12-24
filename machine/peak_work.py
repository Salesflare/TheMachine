"""Which kind of work ran when this service held the most memory since it started: one word and the megabytes, in
memory-peak.json beside the database, for whoever reads how the server is doing. Never a name, an address or content.

The number is the service's own memory, what is swapped out and the programs it started included. Not the kernel's own
highest number (memory.peak): that counts the file cache too, which it gives back when needed, so reading a large
database makes it hit the ceiling while the service holds a third of it. The heavier work says when it begins and ends
(mark); only while some runs, a look a second. What rose since the last look belongs to what ran in between: a program
of its own before the server's own steps, and of two the one that started last. 'start' is up to the first look, 'other'
is work that has no mark."""
import contextlib
import json
import re
import threading
import time
from pathlib import Path

LAYER = 0  # a leaf
NAME = 'memory-peak.json'
STEP = 10  # MB: a smaller rise is not written down
LOOK_SECONDS = 1
CHILDREN = ('graph', 'fleet_graph', 'step', 'openclaw')  # each a program of its own (openclaw_cli.slot)
_lock, _open, _busy = threading.Lock(), [], threading.Event()
_group = _file = None  # the service's cgroup, and where to say it: none before start, on a Mac or Windows, or an older Linux
_told = 0


def _held():
    """MB: the service's own pages, those its programs share in memory, and those swapped out."""
    stat = (_group / 'memory.stat').read_text()
    own = sum(int(re.search(rf'^{name} (\d+)$', stat, re.M)[1]) for name in ('anon', 'shmem'))
    with contextlib.suppress(FileNotFoundError):  # no swap counted here
        own += int((_group / 'memory.swap.current').read_text())
    return own >> 20


def _look(ran=None):
    global _told
    try:
        mb = _held()
        if mb >= _told + STEP:
            own = [m[0] for m in _open]
            work = ran or ([w for w in own if w in CHILDREN] or own or ['other'])[-1]
            fresh = _file.with_suffix('.new')
            fresh.write_text(json.dumps({'work': work, 'mb': mb}))
            fresh.replace(_file)
            _told = mb
    except (OSError, ValueError, TypeError):  # a full disk, a kernel that stopped saying it: only a number for support is missing
        pass


def _watch(group):
    while _group is group:
        _busy.wait()
        time.sleep(LOOK_SECONDS)
        with _lock:
            if _open and _group is group:
                _look()


def start(database, cgroup=Path('/proc/self/cgroup'), root=Path('/sys/fs/cgroup')):
    """The service starts: an earlier run's answer goes, and the peak so far is the start's."""
    global _group, _file, _told
    if not database:
        return
    with _lock:
        _group, _file, _told = None, Path(database).expanduser().with_name(NAME), 0
        with contextlib.suppress(OSError):
            _file.unlink(missing_ok=True)
            own = re.search(r'^0::/(.*)$', cgroup.read_text(), re.M)
            found = root / own.group(1) if own else None
            if found and (found / 'memory.stat').exists():
                _group = found
                _look('start')
                if not _open:
                    _busy.clear()
                threading.Thread(target=_watch, args=(found,), name='peak-work', daemon=True).start()


def stop():
    """The service stops: the thread that looks ends within its second."""
    global _group
    with _lock:
        _group = None
        _busy.set()


def programs():
    """Which programs of the service's own run now (CHILDREN), as far as this computer lets it note them."""
    with _lock:
        return sorted({m[0] for m in _open} & set(CHILDREN))


@contextlib.contextmanager
def mark(work):
    """This kind of work runs while the block does. It costs two short reads, and one a second."""
    if _group is None:
        yield
        return
    mine = [work]
    with _lock:
        _look()
        _open.append(mine)
        _busy.set()
    try:
        yield
    finally:
        with _lock:
            _look()
            _open[:] = [m for m in _open if m is not mine]
            if not _open and _group:  # after a stop it stays set: the thread wakes and ends
                _busy.clear()
