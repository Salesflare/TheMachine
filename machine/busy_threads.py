"""What the rest of the service did while a request waited, for the slow-request line (machine/web/handler.py): which
threads used the processor, by the fixed word each is started with (never an account, a title or anything read), and how
long the service and the whole computer waited for a processor or the disk.

Python runs one calculation at a time: a to-do list that needs 1.4 s took 18.5 s beside work that nothing named. The
numbers are Linux's own counters. A picture of them is taken when a request comes and the last one is KEEP_S old, some
fifty small reads; the line compares with the one from just before its request. Elsewhere than on Linux: nothing."""
import collections
import os
import re
import threading
import time

LAYER = 0
KEEP_S, KEPT, SHOWN = 5.0, 30, 4  # a new picture this long after the last; how many are kept; how many threads a line names
_pictures, _lock = collections.deque(maxlen=KEPT), threading.Lock()
_steps, _doing = collections.deque(maxlen=200), {}  # a worker's steps that ended (when, thread, part, CPU s), and those going on


def disk_read():
    """Bytes this thread had read from the disk so far; None where that isn't counted."""
    try:
        with open('/proc/thread-self/io', encoding='ascii') as f:
            return next(int(line.split()[1]) for line in f if line.startswith('read_bytes'))
    except (OSError, ValueError, IndexError, StopIteration):
        return None


def _pressure(what):
    """Seconds since the computer started that something on it waited for this (cpu, io)."""
    try:
        with open('/proc/pressure/' + what, encoding='ascii') as f:
            return int(f.readline().rsplit('total=', 1)[1]) / 1e6
    except (OSError, ValueError, IndexError):
        return None


def _picture():
    threads = {}
    try:
        ids = os.listdir('/proc/self/task')
    except OSError:
        ids = []
    for i in ids:
        try:
            with open(f'/proc/self/task/{i}/schedstat', encoding='ascii') as f:
                ran, waited = f.read().split()[:2]
            threads[int(i)] = int(ran) / 1e9, int(waited) / 1e9
        except (OSError, ValueError):
            pass  # it ended meanwhile
    return {'at': time.monotonic(), 'cpu': time.process_time(), 'threads': threads, 'cpu_wait': _pressure('cpu'), 'disk_wait': _pressure('io')}


def look():
    """As a request comes: a new picture when the last one is KEEP_S old."""
    now = time.monotonic()
    if _pictures and now - _pictures[-1]['at'] < KEEP_S or not _lock.acquire(blocking=False):
        return
    try:
        _pictures.append(_picture())
    finally:
        _lock.release()


def began(part):
    _doing[threading.get_native_id()] = part


def ended(part, cpu):
    """A worker's step (timing.StepCpu) is over."""
    here = threading.get_native_id()
    _doing.pop(here, None)
    if cpu >= 0.05:
        _steps.append((time.monotonic(), here, part, cpu))


def _word(name):
    """A thread's name without its number: 'Thread-12 (graph_worker)' is graph_worker."""
    inner = re.fullmatch(r'Thread-\d+ \((\w+)\)', name)
    return re.sub(r'[^a-z_-]', '', (inner[1] if inner else name).lower())[:30].strip('-_') or 'other'


def line(started):
    """' busy=history/mail:9.1,collector:5.2 app_wait=3.0s computer_cpu_wait=4.0s computer_disk_wait=1.0s' for a request that
    started then, by its own thread's line; '' where nothing is counted. The picture is from up to KEEP_S before it.
    ended: threads that are gone by now."""
    before = next((p for p in reversed(list(_pictures)) if p['at'] <= started + 0.1), None) or (_pictures[0] if _pictures else None)
    if not before or not before['threads']:
        return ''
    now, here = _picture(), threading.get_native_id()
    names = {t.native_id: _word(t.name) for t in threading.enumerate()}
    used, waited, step = collections.Counter(), 0.0, {}
    for at, thread, part, cpu in list(_steps):
        if at >= before['at'] and cpu > step.get(thread, ('', 0.0))[1]:
            step[thread] = part, cpu
    total = 0.0
    for thread, (ran, wait) in now['threads'].items():
        was = before['threads'].get(thread, (0.0, 0.0))
        total += ran - was[0]
        waited += max(0.0, wait - was[1])
        if thread != here:
            part = (step.get(thread) or (_doing.get(thread),))[0]
            used[names.get(thread, 'other') + (f'/{part}' if part else '')] += ran - was[0]
    used['ended'] = now['cpu'] - before['cpu'] - total
    busy = ','.join(f'{name}:{cpu:.1f}' for name, cpu in used.most_common(SHOWN) if cpu >= 0.05)
    waits = ''.join(f' {name}={now[key] - before[key]:.1f}s' for name, key in (('computer_cpu_wait', 'cpu_wait'), ('computer_disk_wait', 'disk_wait'))
                    if now[key] is not None and before[key] is not None)
    return f" busy={busy or '-'} app_wait={waited:.1f}s{waits}"
