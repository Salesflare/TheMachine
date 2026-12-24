"""Background work gives way while somebody waits for a page.

Python runs one calculation at a time, so a page that needs half a second took seven beside three workers. While a
request of the dashboard is open, and TAIL seconds after a page was asked for (the next click), a background thread that
gives way (gives_way) waits before its next database query: every long step asks the database again and again, so nothing
else has to be cut into pieces for it.

It never waits while it holds the database's write lock, on any connection, nor while it answers a request itself. One
request holds the others back for OPEN seconds at most, as it can be waiting for a lock that a worker holds; and a thread
waits at most MOST seconds in every WINDOW, so all work gets done, a fifth later at worst. Work somebody asked for (a Do it
starting, a sync they pressed) doesn't give way."""
import contextlib
import functools
import threading
from time import monotonic, sleep

LAYER = 0
OPEN, TAIL, LOOK = 4.0, 2.0, 0.05  # seconds
MOST, WINDOW = 60.0, 300.0
_asked, _here = {}, threading.local()  # {thread: when its request came}
_last = [float('-inf')]  # when a page was last answered


def asked():
    """This thread answers somebody's request from here on."""
    _asked[threading.get_ident()] = monotonic()


def answered(page):
    """It is answered. page: one somebody opened, so the next click may follow (the list's own polls are none)."""
    if _asked.pop(threading.get_ident(), None) is not None and page:
        _last[0] = monotonic()


def somebody_waits():
    now = monotonic()
    return now - _last[0] < TAIL or any(now - at < OPEN for at in list(_asked.values()))


@contextlib.contextmanager
def gives_way(on=True):
    """The work in here, on this thread, is nobody's to wait for: it lets a request go first. on=False: this part is."""
    before = getattr(_here, 'on', False)
    _here.on = on
    try:
        yield
    finally:
        _here.on = before


def background(work):
    """For a worker's whole loop: nobody waits for what it does."""
    @functools.wraps(work)
    def run(*args, **kwargs):
        with gives_way():
            return work(*args, **kwargs)
    return run


def gave():
    """Seconds this thread has given way, since it started."""
    return getattr(_here, 'total', 0.0)


def writing(connection, on):
    """This connection took the write lock, or let it go, on this thread."""
    held = _here.__dict__.setdefault('writing', set())
    held.add(id(connection)) if on else held.discard(id(connection))


def before_query():
    """Waits while somebody waits, when this thread gives way and holds no write lock."""
    if not getattr(_here, 'on', False) or not (_asked or monotonic() - _last[0] < TAIL) or getattr(_here, 'writing', None) \
            or threading.get_ident() in _asked:
        return
    now = monotonic()
    if now - getattr(_here, 'since', float('-inf')) > WINDOW:
        _here.since, _here.waited = now, 0.0
    while _here.waited < MOST and somebody_waits():
        sleep(LOOK)
        took, now = monotonic() - now, monotonic()
        _here.waited, _here.total = _here.waited + took, gave() + took
