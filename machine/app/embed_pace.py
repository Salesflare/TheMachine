"""How fast history gets its vectors for search by meaning (machine/app/history.py history_embed_step): straight on while
nobody needs the computer, slowly while something else does, not at all while pages are slow.

What others use is measured in the short rest after a batch, when the program that makes vectors has nothing to do: the
processors that were busy then, and the time something waited for the disk, are never its own."""
import os
import time

GAP_SECONDS = 30  # between two batches while the computer is busy
LOOK_SECONDS = 0.5  # the rest after each batch, in which the others are measured
ROUND_SECONDS = 10  # of batches in a row, then new messages are looked at first
ASKED_SECONDS = 20  # someone who asked for something this recently is still there
SLOW_SECONDS, SLOW_REST = 2.0, 60  # a request that took this long stops it for so long
BUSY_SHARE = 0.5  # of the processors
DISK_SHARE = 0.3  # of the time something waited for the disk
SMALL_CORES = 4  # a computer with up to so many rests after a batch as long as half the batch took
SAY_SECONDS = 3600
# what an open page asks for by itself: nobody clicked
POLLS = frozenset({'/api/status', '/api/progress', '/api/reviews/live', '/api/notice', '/api/session', '/api/browser-now'})

LAST = {'asked': -1e9, 'slow': -1e9}  # time.monotonic() of the last request by someone, and of the last slow one


def answered(path, seconds):
    """A request to this app was answered (machine/web/handler.py)."""
    if path.rstrip('/') not in POLLS:
        LAST['asked'] = time.monotonic()
    if seconds >= SLOW_SECONDS:
        LAST['slow'] = time.monotonic()


def used():
    """(seconds processors were busy, seconds something waited for the disk) since the computer started; None where that
    isn't counted (not Linux). The disk's is 0 on a Linux without /proc/pressure."""
    try:
        with open('/proc/stat', encoding='ascii') as f:
            stat = f.readline()
    except OSError:
        return None
    try:
        with open('/proc/pressure/io', encoding='ascii') as f:
            disk = f.readline()
    except OSError:
        disk = ''
    return counted(stat, disk)


def counted(stat, disk):
    """used() of the first line of each of the two."""
    try:
        numbers = [int(n) for n in stat.split()[1:9]]
        busy = (sum(numbers) - numbers[3] - numbers[4]) / os.sysconf('SC_CLK_TCK')  # but idle, and idle while the disk works
    except (OSError, ValueError, IndexError, AttributeError):
        return None
    return busy, int(disk.rsplit('total=', 1)[1]) / 1e6 if 'total=' in disk else 0.0


class Pace:
    def __init__(self, cores=None):
        self.cores = cores or os.cpu_count() or 1
        self.ended, self.took, self.before = -1e9, 0.0, None  # of the last batch, and what others had used as it ended
        self.said, self.count, self.rests = time.monotonic(), 0, {}

    def ran(self, began, messages):
        """A batch that began then is over."""
        self.ended, self.before = time.monotonic(), used()
        self.took, self.count = self.ended - began, self.count + messages

    def others(self):
        """Why the computer is busy with something else ('processor', 'disk'), None when it isn't, 'unknown' when it can't be told."""
        now, seconds = used(), time.monotonic() - self.ended
        if now is None or self.before is None or seconds < LOOK_SECONDS / 2:
            return 'unknown'
        if (now[0] - self.before[0]) / seconds > BUSY_SHARE * self.cores:
            return 'processor'
        return 'disk' if (now[1] - self.before[1]) / seconds > DISK_SHARE else None

    def rest(self, needed=None, fast=False):
        """Seconds until the next batch, 0 for now. needed: what the app itself is at (a word), if anything. fast: go on
        where it can't be told how busy the computer is, instead of the pause."""
        now = time.monotonic()
        since = now - self.ended
        if (left := LAST['slow'] + SLOW_REST - now) > 0:
            why = 'slow'
        else:
            why = needed or ('asked' if now - LAST['asked'] < ASKED_SECONDS else self.others())
            if why == 'unknown' and fast:
                why = None
            left = GAP_SECONDS - since if why else self.took / 2 - since if self.cores <= SMALL_CORES else 0
        if left <= 0:
            return 0
        self.rests[why or 'small'] = self.rests.get(why or 'small', 0) + left
        return left

    def line(self):
        """Once an hour with something done: 'messages=1840 minutes=60 rests=asked:210s,processor:95s', else None."""
        if (seconds := time.monotonic() - self.said) < SAY_SECONDS:
            return None
        count, rests = self.count, self.rests
        self.said, self.count, self.rests = time.monotonic(), 0, {}
        if count:
            return f'messages={count} minutes={seconds / 60:.0f} rests=' + (','.join(
                f'{k}:{v:.0f}s' for k, v in sorted(rests.items(), key=lambda r: -r[1])) or '-')
