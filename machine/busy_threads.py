"""What the rest of the service did while a request waited, for the slow-request line (machine/web/handler.py): which
threads used the processor, by the fixed word each is started with (never an account, a title or anything read), and how
long the service and the whole computer waited for a processor or the disk.

Python runs one calculation at a time: a to-do list that needs 1.4 s took 18.5 s beside work that nothing named. The
numbers are Linux's own counters. A picture of them is taken when a request comes and the last one is KEEP_S old, some
fifty small reads; the line compares with the one from just before its request. Elsewhere than on Linux: nothing."""
import collections
import os
import re
import resource
import threading
import time

LAYER = 0
KEEP_S, KEPT, SHOWN = 5.0, 30, 4  # a new picture this long after the last; how many are kept; how many threads a line names
_pictures, _lock = collections.deque(maxlen=KEPT), threading.Lock()
_answers = collections.deque(maxlen=200)  # requests answered (when, thread, which page, CPU s): their threads are gone when a line looks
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
    return {'at': time.monotonic(), 'cpu': time.process_time(), 'threads': threads, 'cpu_wait': _pressure('cpu'), 'disk_wait': _pressure('io'),
            'names': {t.native_id: _word(t.name) for t in threading.enumerate()}}


def look():
    """As a request comes: a new picture when the last one is KEEP_S old."""
    now = time.monotonic()
    if _pictures and now - _pictures[-1]['at'] < KEEP_S or not _lock.acquire(blocking=False):
        return
    try:
        _pictures.append(_picture())
    finally:
        _lock.release()


_parts = threading.local()  # .going: the parts of the work this thread is timing (Parts)


def _used():
    """(clock, CPU s, bytes from the disk, faults that had to be read back in, s it could run and no processor was free) of this thread."""
    faults = resource.getrusage(resource.RUSAGE_THREAD).ru_majflt if hasattr(resource, 'RUSAGE_THREAD') else 0
    try:
        with open('/proc/thread-self/schedstat', encoding='ascii') as f:
            queued = int(f.read().split()[1]) / 1e9
    except (OSError, ValueError, IndexError):
        queued = 0.0
    return time.monotonic(), time.thread_time(), disk_read() or 0, faults, queued


def part(name):
    """This thread's work goes on with this part (a fixed word), when it is timed (Parts)."""
    going = getattr(_parts, 'going', None)
    if going is not None:
        going.next(name)


class Parts:
    """with Parts() as parts: what each part of a thread's work took, for a line about a slow one: whether it computed,
    read from the disk, had its memory brought back from swap or waited is seen in no other number."""

    def __enter__(self):
        self.before, _parts.going = getattr(_parts, 'going', None), self
        self.took, self.name, self.at = {}, 'start', _used()
        self.first = self.at
        return self

    def next(self, name):
        now = _used()
        self.took[self.name] = [a + b - c for a, b, c in zip(self.took.get(self.name, (0,) * len(now)), now, self.at)]
        self.name, self.at = name, now

    def __exit__(self, *error):
        self.next('')
        _parts.going = self.before

    @staticmethod
    def _says(took):
        wall, cpu, read, faults, queued = took
        return f'{wall:.1f}s cpu={cpu:.1f}s read={read / 1e6:.0f}MB faults={faults} no_core={queued:.1f}s'

    def line(self):
        """'seconds=18.4s cpu=2.7s read=829MB faults=0 no_core=0.1s swapped=216MB parts=cards:9.1/0.8/400/0,…': of each part its
        seconds, CPU, MB read and faults, the longest first."""
        try:
            with open('/proc/self/status', encoding='ascii') as f:
                swapped = next(int(row.split()[1]) // 1024 for row in f if row.startswith('VmSwap'))
        except (OSError, ValueError, StopIteration):
            swapped = 0
        longest = sorted(self.took.items(), key=lambda p: -p[1][0])[:6]
        return (f"seconds={self._says([b - a for a, b in zip(self.first, self.at)])} swapped={swapped}MB parts="
                + ','.join(f'{name}:{t[0]:.1f}/{t[1]:.1f}/{t[2] / 1e6:.0f}/{t[3]}' for name, t in longest))


def began(part):
    _doing[threading.get_native_id()] = part


def ended(part, cpu):
    """A worker's step (timing.StepCpu) is over."""
    here = threading.get_native_id()
    _doing.pop(here, None)
    if cpu >= 0.05:
        _steps.append((time.monotonic(), here, part, cpu))


def answered(view, cpu):
    """A request is answered. view: the fixed word of its page, or None."""
    if cpu >= 0.05:
        _answers.append((time.monotonic(), threading.get_native_id(), view or 'other', cpu))


def _gone(before, now, pictures):
    """{word: CPU s} of the threads that are gone by now: a request by its page, another by the last picture it is in."""
    used, requests = collections.Counter(), set()
    for at, thread, view, cpu in list(_answers):
        if at >= before['at'] and thread not in now['threads']:
            requests.add(thread)
            used['request/' + view] += cpu
    last = {}
    for picture in pictures:
        for thread, (ran, _) in picture['threads'].items():
            if picture['at'] >= before['at'] and thread not in now['threads'] and thread not in requests and thread in picture['names']:
                last[thread] = picture['names'][thread], ran - before['threads'].get(thread, (0.0, 0.0))[0]
    for name, ran in last.values():
        used[name] += ran
    return used


def _word(name):
    """A thread's name without its number: 'Thread-12 (graph_worker)' is graph_worker."""
    inner = re.fullmatch(r'Thread-\d+ \((\w+)\)', name)
    return re.sub(r'[^a-z_-]', '', (inner[1] if inner else name).lower())[:30].strip('-_') or 'other'


def line(started):
    """' busy=history/mail:9.1,collector:5.2 app_wait=3.0s computer_cpu_wait=4.0s computer_disk_wait=1.0s' for a request that
    started then, by its own thread's line; '' where nothing is counted. The picture is from up to KEEP_S before it.
    ended: threads that are gone by now, as far as nothing says which (_gone)."""
    pictures = list(_pictures)
    before = next((p for p in reversed(pictures) if p['at'] <= started + 0.1), None) or (_pictures[0] if _pictures else None)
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
    gone = _gone(before, now, pictures)
    used['ended'] = now['cpu'] - before['cpu'] - total - sum(gone.values())
    used.update(gone)
    busy = ','.join(f'{name}:{cpu:.1f}' for name, cpu in used.most_common(SHOWN) if cpu >= 0.05)
    waits = ''.join(f' {name}={now[key] - before[key]:.1f}s' for name, key in (('computer_cpu_wait', 'cpu_wait'), ('computer_disk_wait', 'disk_wait'))
                    if now[key] is not None and before[key] is not None)
    return f" busy={busy or '-'} app_wait={waited:.1f}s{waits}"
