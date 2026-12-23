"""Which kind of work ran when this service held the most memory since it started: one word and the megabytes, in
memory-peak.json beside the database, for whoever reads how the server is doing. Never a name, an address or content.

Linux keeps the highest point itself (memory.peak: every process of the service and its file cache) but not what ran.
The heavier work says when it begins and ends (mark), and a peak that rose since the last look belongs to what ran in
between: a program of its own before the server's own steps, and of two the one that started last. 'start' is up to the
first look, 'other' is work that has no mark."""
import contextlib
import json
import re
import threading
from pathlib import Path

LAYER = 0  # a leaf
NAME = 'memory-peak.json'
STEP = 10  # MB: a smaller rise is not written down
CHILDREN = ('graph', 'fleet_graph', 'openclaw')  # each a program of its own (openclaw_cli.slot)
_lock, _open = threading.Lock(), []
_peak = _file = None  # the kernel's number, and where to say it: none before start, on a Mac or Windows, or an older Linux
_told = 0


def _look(ran=None):
    global _told
    try:
        mb = int(_peak.read_text()) >> 20
        if mb >= _told + STEP:
            own = [m[0] for m in _open]
            work = ran or ([w for w in own if w in CHILDREN] or own or ['other'])[-1]
            fresh = _file.with_suffix('.new')
            fresh.write_text(json.dumps({'work': work, 'mb': mb}))
            fresh.replace(_file)
            _told = mb
    except (OSError, ValueError):  # a full disk, a kernel that stopped saying it: only a number for support is missing
        pass


def start(database, cgroup=Path('/proc/self/cgroup'), root=Path('/sys/fs/cgroup')):
    """The service starts: an earlier run's answer goes, and the peak so far is the start's."""
    global _peak, _file, _told
    if not database:
        return
    with _lock:
        _peak, _file, _told = None, Path(database).expanduser().with_name(NAME), 0
        with contextlib.suppress(OSError):
            _file.unlink(missing_ok=True)
            own = re.search(r'^0::/(.*)$', cgroup.read_text(), re.M)
            found = root / own.group(1) / 'memory.peak' if own else None
            if found and found.exists():
                _peak = found
                _look('start')


@contextlib.contextmanager
def mark(work):
    """This kind of work runs while the block does. It costs two reads of one small number."""
    if _peak is None:
        yield
        return
    mine = [work]
    with _lock:
        _look()
        _open.append(mine)
    try:
        yield
    finally:
        with _lock:
            _look()
            _open[:] = [m for m in _open if m is not mine]
