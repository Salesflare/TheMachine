"""Where a slow request stands while it waits, for the slow-request line (machine/web/handler.py). A total far over the
request's own computing said that it waited, not on what: a model's answer, the network, another program or which lock.

Once a request has run AFTER seconds, a thread of its own looks every EVERY seconds where it stands: the kind of wait, by
the library it is in, and the innermost function of The Machine's own code. Fixed words from the code only, never what a
function was given. Nothing looks while no request runs that long, and nothing wakes while nobody asks anything."""
import collections
import re
import sys
import threading
import time
from pathlib import Path

LAYER = 0
AFTER, EVERY, REST, SHOWN = 2.0, 0.5, 30, 3  # REST: this long without a request and the thread sleeps until the next; SHOWN: places a line names
OWN = str(Path(__file__).resolve().parent.parent)
KINDS = {'threading': 'lock', 'queue': 'lock', 'subprocess': 'program', 'selectors': 'program', 'socket': 'network', 'ssl': 'network', 'client': 'network'}
PASSED = {'timing', 'message_seal', 'request_waits'}  # what every database read goes through says nothing
_running, _wake, _idle = {}, threading.Event(), [True]


def begin():
    """This thread answers a request from here on."""
    _running[threading.get_ident()] = time.monotonic(), collections.Counter()
    if _idle[0]:
        _idle[0] = False
        if not _start():
            _wake.set()


def end():
    """' stood=lock@status.status_wait:4.5s,…' of the request this thread answered; '' for one nobody looked at."""
    _, places = _running.pop(threading.get_ident(), (0, {}))
    return ' stood=' + ','.join(f'{place}:{n * EVERY:.1f}s' for place, n in places.most_common(SHOWN)) if places else ''


def place(frame):
    """'lock@status.status_wait': the kind of wait and the innermost own function; 'code' when it is in none of the libraries that wait."""
    kind, own = 'code', None
    for _ in range(60):
        if frame is None:
            break
        path = frame.f_code.co_filename
        stem = path.replace('\\', '/').rsplit('/', 1)[-1].removesuffix('.py')
        if path.startswith(OWN) and 'site-packages' not in path:
            if stem not in PASSED:
                own = f'{stem}.{frame.f_code.co_name}'
                break
        elif kind == 'code':
            kind = KINDS.get(stem, kind)
        frame = frame.f_back
    return f"{kind}@{re.sub(r'[^A-Za-z0-9_.]', '', own or 'other')[:60]}"


_thread = []


def _start():
    """Starts the thread that looks, once. Whether it did."""
    if _thread and _thread[0].is_alive():
        return False
    _thread[:] = [threading.Thread(target=_look, name='request-waits', daemon=True)]
    _thread[0].start()
    return True


def _look():
    quiet = time.monotonic()
    while True:
        now = time.monotonic()
        slow = [(ident, places) for ident, (since, places) in list(_running.items()) if now - since >= AFTER]
        if slow:
            frames = sys._current_frames()
            for ident, places in slow:
                if ident in frames:
                    places[place(frames[ident])] += 1
            del frames
        if _running:
            quiet = now
        elif now - quiet > REST:
            _wake.clear()
            _idle[0] = True
            if not _running:  # one that came just now saw it awake
                _wake.wait()
            quiet = time.monotonic()
        time.sleep(EVERY if slow else 1.0)
