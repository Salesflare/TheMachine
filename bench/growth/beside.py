"""What a page waits while something else is calculated on the same Machine, for each way to run that something.

    python3 bench/growth/beside.py page FOLDER [rounds] [patterns|python]   the whole to-do list made again (status_built)
    python3 bench/growth/beside.py reads [rounds]                           2,000 rows read in three ways, made-up table

FOLDER: a copy of a made-up store. The order changes every round, so a busy computer weighs on all ways alike, and the time
a thread waited for a processor (Linux's schedstat) is taken apart. What is left is Python's lock, the disk and the
database's locks. Ways: alone; on a thread of the app, one or two; the same with Python's threads taking turns every 0.5 ms;
in another process; and native code on a thread that lets go of Python's lock (what Rust would do)."""
import hashlib
import os
import random
import sqlite3
import statistics
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
PLAIN = sys.getswitchinterval()
FREE = not getattr(sys, '_is_gil_enabled', lambda: True)()


def python(_=None):
    n = 0
    for i in range(200_000):
        n += i * i
    return n


def native(_=None):
    hashlib.pbkdf2_hmac('sha256', b'made up', b'made up', 40_000)  # some 10 ms without Python's lock


def patterns(app):
    """The look at the owner's activity for routines (routines_step, every six hours)."""
    from machine.routines import patterns as looked
    import zoneinfo
    from operations import data
    with app.store.connect() as db:
        return looked.find(db, data.NOW.date(), zoneinfo.ZoneInfo('Europe/Brussels'))


WORKS = {'python': python, 'patterns': patterns}


def spent():
    return [int(n) / 1e9 for n in Path('/proc/thread-self/schedstat').read_text().split()[:2]]


def timed(call):
    """call() on a thread of its own, as a request is: (seconds, on a processor, waiting for one, the rest)."""
    out = []

    def make():
        began, (cpu, queued) = time.monotonic(), spent()
        call()
        now, after = time.monotonic(), spent()
        out.extend((now - began, after[0] - cpu, after[1] - queued))
    thread = threading.Thread(target=make)
    thread.start()
    thread.join()
    return (*out, max(0, out[0] - out[1] - out[2]))


def compare(page, app, rounds, work, folder=None, each=3):
    ways = {'alone': (0, None), 'on 1 thread': (1, WORKS[work]), 'on 2 threads': (2, WORKS[work]), 'on 1 thread, turns of 0.5 ms': (1, WORKS[work]),
            'native, lets go of the lock, 1': (1, native), 'native, lets go of the lock, 2': (2, native)}
    names, found = [*ways, *(['in 1 other process', 'in 2 other processes'] if folder else [])], {}
    for turn in range(rounds):
        random.Random(turn).shuffle(names)
        for name in names:
            stop, beside, others = threading.Event(), [], []
            sys.setswitchinterval(.0005 if 'turns' in name else PLAIN)
            if 'process' in name:
                others = [subprocess.Popen([sys.executable, __file__, 'work', folder, work], stdout=subprocess.PIPE, text=True) for _ in range(int(name.split()[1]))]
                for other in others:
                    other.stdout.readline()
            else:
                many, call = ways[name]

                def over(call=call, stop=stop):
                    while not stop.is_set():
                        call(app)
                beside = [threading.Thread(target=over, daemon=True) for _ in range(many)]
                for thread in beside:
                    thread.start()
            time.sleep(.2)
            found.setdefault(name, []).extend(timed(page) for _ in range(each))
            stop.set()
            for other in others:
                other.kill()
                other.wait()
            for thread in beside:
                thread.join()
    sys.setswitchinterval(PLAIN)
    print(f'{"ms, middle":34}{"runs":>5}{"in all":>8}{"computes":>9}{"CPU queue":>10}{"lock, disk":>11}{"longest":>9}')
    for name in [*ways, 'in 1 other process', 'in 2 other processes']:
        if name in found:
            middle = [statistics.median(r[n] for r in found[name]) * 1000 for n in range(4)]
            print(f'{name:34}{len(found[name]):>5}{middle[0]:>8.0f}{middle[1]:>9.0f}{middle[2]:>10.0f}{middle[3]:>11.0f}{max(r[0] for r in found[name]) * 1000:>9.0f}', flush=True)


def reads(rounds):
    path = HERE / f'.reads-{os.getpid()}.sqlite'
    db = sqlite3.connect(path, check_same_thread=False)
    db.execute('CREATE TABLE t(id INTEGER PRIMARY KEY, a TEXT, b TEXT)')
    db.executemany('INSERT INTO t(a,b) VALUES(?,?)', [('word ' * 60, 'x' * 300) for _ in range(20_000)])
    db.commit()
    ids = random.Random(1).sample(range(1, 20_001), 2000)
    import json
    listed = json.dumps(ids)
    ways = {'2,000 small reads': lambda: [db.execute('SELECT a,b FROM t WHERE id=?', (i,)).fetchone() for i in ids],
            '1 read of 2,000 rows': lambda: db.execute('SELECT a,b FROM t WHERE id IN (SELECT value FROM json_each(?))', (listed,)).fetchall(),
            '1 read of 1 row holding them all': lambda: json.loads(db.execute('SELECT json_group_array(json_array(a,b)) FROM t WHERE id IN (SELECT value FROM json_each(?))', (listed,)).fetchone()[0])}
    try:
        for name, page in ways.items():
            print('==', name)
            compare(page, None, rounds, 'python')
    finally:
        db.close()
        path.unlink()


def main():
    part, rest = sys.argv[1], sys.argv[2:]
    print('Python', sys.version.split()[0], 'without the lock' if FREE else 'with the lock', 'SQLite', sqlite3.sqlite_version, flush=True)
    if part == 'reads':
        return reads(int(rest[0]) if rest else 5)
    from operations import app_profile
    app = app_profile.app_of(rest[0])
    if part == 'work':
        while True:
            WORKS[rest[1]](app)
    app.status_built(100)
    compare(lambda: app.status_built(100), app, int(rest[1]) if len(rest) > 1 else 5, rest[2] if len(rest) > 2 else 'patterns', rest[0])
    sys.stdout.flush()
    os._exit(0)


if __name__ == '__main__':
    main()
