"""How long one small history-like write keeps SQLite's write lock, by disk priority and by synchronous mode, under the load
the disk has anyway. Made-up rows. Time to COMMIT's end without a checkpoint (autocheckpoint off), so it is all lock time.
usage: lockhold.py <folder> <rounds> <gap seconds> [busy]   busy: another process writes and syncs 1 MB all the time"""
import ctypes
import multiprocessing
import os
import platform
import random
import sqlite3
import statistics
import sys
import time

folder, rounds, gap = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
path = os.path.join(folder, 'lockhold.sqlite')
libc = ctypes.CDLL(None, use_errno=True)


def ioprio(idle):
    if libc.syscall({'x86_64': 251, 'aarch64': 30}[platform.machine()], 1, 0, (3 << 13) if idle else 0):
        raise OSError(ctypes.get_errno(), 'ioprio_set')


db = sqlite3.connect(path, isolation_level=None)
db.execute('PRAGMA journal_mode=WAL')
db.execute('PRAGMA wal_autocheckpoint=0')
db.execute('CREATE TABLE IF NOT EXISTS e(id INTEGER PRIMARY KEY,a TEXT UNIQUE,body BLOB)')
base = db.execute('SELECT max(id) FROM e').fetchone()[0] or 0
if base < 20000:
    db.execute('BEGIN')
    db.executemany('INSERT INTO e(a,body) VALUES(?,?)', ((os.urandom(16).hex(), os.urandom(4000)) for _ in range(20000)))
    db.execute('COMMIT')
    db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
modes = [('normal', 'FULL'), ('idle', 'FULL'), ('normal', 'NORMAL'), ('idle', 'NORMAL')]


def busy():
    with open(os.path.join(folder, 'busy.bin'), 'wb') as out:
        while True:
            out.seek(random.randrange(500) * 1_000_000)
            out.write(os.urandom(1_000_000))
            out.flush()
            os.fsync(out.fileno())


if 'busy' in sys.argv:
    multiprocessing.Process(target=busy, daemon=True).start()
held = {m: [] for m in modes}
for n in range(rounds):
    for mode in random.sample(modes, 4):
        ioprio(mode[0] == 'idle')
        db.execute('PRAGMA synchronous=' + mode[1])
        fd = os.open(path, os.O_RDONLY)
        os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED)  # the live database is far larger than its cache: reads reach the disk
        os.close(fd)
        db.execute('PRAGMA shrink_memory')
        began = time.monotonic()
        db.execute('BEGIN IMMEDIATE')
        for _ in range(4):
            db.execute('INSERT INTO e(a,body) VALUES(?,?)', (os.urandom(16).hex(), os.urandom(6000)))
        db.execute('COMMIT')
        held[mode].append(time.monotonic() - began)
        ioprio(False)
        time.sleep(gap)
for mode, rows in held.items():
    rows.sort()
    q = lambda p: rows[min(len(rows) - 1, int(p * len(rows)))]
    print(f'disk={mode[0]:6} synchronous={mode[1]:6} n={len(rows)} p50={statistics.median(rows) * 1000:8.1f} ms p90={q(.9) * 1000:8.1f} p99={q(.99) * 1000:8.1f} max={rows[-1] * 1000:8.1f}')
