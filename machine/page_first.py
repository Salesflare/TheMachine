"""Background work lets a page go first.

Python runs one calculation at a time, so a page that needs half a second took seven beside three workers. A worker calls
after_you() where a new piece of its work starts: it waits there while a request of the dashboard is open, and TAIL
seconds after somebody opened a page (the next click comes soon).

Only at such a place: no lock is held there, and nothing read before it is saved after it without looking again. A worker
that waited at any of its queries kept a pressed Do it behind its lock, and could save an answer the owner had just
changed. One call waits OPEN seconds at most, a thread MOST seconds in every WINDOW, so all work gets done. While
something is asked for that needs the workers themselves (Check now), nobody waits (needed)."""
import contextlib
import threading
from time import monotonic, sleep

LAYER = 0
OPEN, TAIL, LOOK = 4.0, 2.0, 0.05  # seconds
MOST, WINDOW = 60.0, 300.0
_asked, _here = {}, threading.local()  # {thread: when its request came}
_last, _needed, _lock = [float('-inf')], [0], threading.Lock()  # when a page was last answered; who needs the workers now


def asked():
    """This thread answers somebody's request from here on."""
    _asked[threading.get_ident()] = monotonic()


def answered(page):
    """It is answered. page: one somebody opened, so the next click may follow (what a page asks by itself is none)."""
    if _asked.pop(threading.get_ident(), None) is not None and page:
        _last[0] = monotonic()


@contextlib.contextmanager
def needed():
    """Somebody waits for what the workers do."""
    with _lock:
        _needed[0] += 1
    try:
        yield
    finally:
        with _lock:
            _needed[0] -= 1


def somebody_waits():
    now = monotonic()
    return not _needed[0] and (now - _last[0] < TAIL or any(now - at < OPEN for at in list(_asked.values())))


def after_you():
    """Waits while somebody waits for a page."""
    began = now = monotonic()
    if threading.get_ident() in _asked:
        return
    if now - getattr(_here, 'since', float('-inf')) > WINDOW:
        _here.since, _here.waited = now, 0.0
    while now - began < OPEN and _here.waited < MOST and somebody_waits():
        sleep(LOOK)
        took, now = monotonic() - now, monotonic()
        _here.waited, _here.total = _here.waited + took, gave() + took


def gave():
    """Seconds this thread has waited here, since it started."""
    return getattr(_here, 'total', 0.0)
