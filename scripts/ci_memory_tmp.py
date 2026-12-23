#!/usr/bin/env python3
"""Run a command with its temporary files in memory: python3 scripts/ci_memory_tmp.py <command...> (CI, our own runners).

The tests make thousands of small databases, each flushed to disk at every commit: six shards on one server waited for one
disk while half its processors were free. Six slots share that server's memory, so there are two limits:
- at the start: with less than FREE_MB of memory left, the files go on disk as before (slower, and the log says so);
- while it runs: more than LIMIT_MB of files stops the command with an error that says so, well before the slot's own
  5 GB limit, where the kernel would kill a test without a word. A whole shard uses about 0.2 GB."""
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

LIMIT_MB = int(os.environ.get('CI_MEMORY_TMP_MB') or 1024)
FREE_MB = 4096
PLACE = '/dev/shm'


def free_mb(meminfo='/proc/meminfo'):
    try:
        lines = dict(line.split(':', 1) for line in Path(meminfo).read_text().splitlines())
        return int(lines['MemAvailable'].split()[0]) // 1024
    except (OSError, KeyError, ValueError):
        return 0  # not known: on disk


def used_mb(folder):
    """What the files take, holes left out; a file that goes away meanwhile counts for nothing."""
    total = 0
    for path, _, names in os.walk(folder):
        for name in names:
            try:
                total += os.lstat(os.path.join(path, name)).st_blocks * 512
            except OSError:
                pass
    return total / 2**20


def main(command, place=PLACE, limit=LIMIT_MB, free=free_mb, pause=2.0):
    if not (os.path.isdir(place) and os.access(place, os.W_OK)):
        return subprocess.run(command).returncode
    if (left := free()) < FREE_MB:
        print(f'::notice::Temporary files on disk: {left} MB of memory free on this server, {FREE_MB} MB needed. Slower, nothing else changes.', flush=True)
        return subprocess.run(command).returncode
    folder, peak, over = tempfile.mkdtemp(prefix='tests.', dir=place), 0.0, False
    process = subprocess.Popen(command, env={**os.environ, 'TMPDIR': folder}, start_new_session=True)

    def stop(number, frame):  # a job someone stops: its command goes with it, as without this script
        os.killpg(process.pid, signal.SIGTERM)
    before = {name: signal.signal(name, stop) for name in (signal.SIGTERM, signal.SIGINT)}
    try:
        while True:
            try:
                process.wait(pause)
                break
            except subprocess.TimeoutExpired:
                peak = max(peak, used_mb(folder))
                if peak > limit:
                    over = True
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait()
                    break
    finally:
        for name, handler in before.items():
            signal.signal(name, handler)
        shutil.rmtree(folder, ignore_errors=True)
    if over:
        print(f"::error::The tests' temporary files took {peak:.0f} MB of memory, more than the {limit} MB limit "
              '(scripts/ci_memory_tmp.py), so the tests were stopped. The last files started are in the log above: one of '
              'them writes far more than the others.', flush=True)
        return 1
    print(f'Temporary files in memory: {peak:.0f} MB at most (limit {limit} MB)', flush=True)
    return process.returncode if process.returncode >= 0 else 128 - process.returncode


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
