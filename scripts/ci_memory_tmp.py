#!/usr/bin/env python3
"""Run a command with its temporary files in memory: python3 scripts/ci_memory_tmp.py <command...> (CI, our own runners).

The tests make thousands of small databases, each flushed to disk at every commit: six shards on one server waited for one
disk while half its processors were free. Six slots share that server's memory, so there are limits:
- at the start: with less than FREE_MB of memory left, the files go on disk as before (slower, and the log says so);
- while it runs: more than LIMIT_MB of files stops the command with an error that says so. A whole shard uses about 0.1 GB;
- while it runs: programs and files together within SPARE_MB of the slot's own limit (5 GB) stop it too, with the biggest
  programs and their test files. At the limit itself the kernel kills one and systemd ends the slot: GitHub then only says
  that the runner lost communication, and the log is gone. scripts/test.py starts no new file long before that."""
import math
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
SPARE_MB = 256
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


def slot_group(proc='/proc/self/cgroup', groups='/sys/fs/cgroup'):
    own = next(line[3:] for line in Path(proc).read_text().splitlines() if line.startswith('0::'))
    return Path(groups) / own.strip('/')


def slot_mb(group=slot_group):
    """(MB in use, MB allowed) of the slot this runs in, or None without a limit of its own. In use is what the kernel
    can't take back: programs and files in memory, not its copies of files on disk (those fill every slot up to its limit)."""
    try:
        group = group()
        most = int((group / 'memory.max').read_text())  # 'max': no limit
        stat = dict(line.split() for line in (group / 'memory.stat').read_text().splitlines())
        used = int((group / 'memory.current').read_text()) - int(stat['file']) + int(stat['shmem'])
        return max(used, 0) / 2**20, most / 2**20
    except (OSError, KeyError, ValueError, StopIteration):
        return None


def programs(group=slot_group):
    """{pid: (MB, name, the test file that started it)} of every program in the slot (scripts/test.py puts the file's name in
    their environment; one that got a clean environment has it through its parents)."""
    found = {}
    for pid in (group() / 'cgroup.procs').read_text().split():
        try:
            status = dict(line.split(':', 1) for line in Path('/proc', pid, 'status').read_text().splitlines() if ':' in line)
            env = Path('/proc', pid, 'environ').read_bytes().split(b'\0')
            test = next((e.split(b'=', 1)[1].decode() for e in env if e.startswith(b'THE_MACHINE_IMPACT_TEST=')), '')
            found[pid] = int(status['RssAnon'].split()[0]) // 1024, status['Name'].strip(), test, status['PPid'].strip()
        except (OSError, KeyError, ValueError):
            pass  # gone meanwhile

    def of(pid):
        while pid in found:
            if found[pid][2]:
                return found[pid][2]
            pid = found[pid][3]
        return ''
    return {pid: (mb, name, of(pid)) for pid, (mb, name, _, _) in found.items()}


def biggest(count=6, group=slot_group):
    """The programs in the slot that hold the most memory, each with the test file that started it."""
    most = sorted(programs(group).values(), key=lambda one: -one[0])[:count]
    return ', '.join(f'{name}{" of " + test if test else ""} {mb} MB' for mb, name, test in most)


def main(command, place=PLACE, limit=LIMIT_MB, free=free_mb, pause=2.0, slot=slot_mb):
    if not (os.path.isdir(place) and os.access(place, os.W_OK)):
        return subprocess.run(command).returncode
    if (left := free()) < FREE_MB:
        print(f'::notice::Temporary files on disk: {left} MB of memory free on this server, {FREE_MB} MB needed. Slower, nothing else changes.', flush=True)
        return subprocess.run(command).returncode
    folder, peak, over, most, full = tempfile.mkdtemp(prefix='tests.', dir=place), 0.0, False, 0.0, ''
    process = subprocess.Popen(command, env={**os.environ, 'TMPDIR': folder}, start_new_session=True)

    def stop(number, frame):  # a job someone stops: its command goes with it, as without this script
        os.killpg(process.pid, signal.SIGTERM)
    before = {name: signal.signal(name, stop) for name in (signal.SIGTERM, signal.SIGINT)}
    try:
        turn = 0
        while True:
            try:
                process.wait(pause / 8)  # a program can take hundreds of MB in a second
                break
            except subprocess.TimeoutExpired:
                turn += 1
                used, allowed = slot() or (0, 0)
                most = max(most, used)
                if allowed and used > allowed - SPARE_MB:
                    full = f'{used:.0f} of the {allowed:.0f} MB this slot may use. The biggest: {biggest()}'
                if turn % 8 == 0:
                    peak = max(peak, used_mb(folder))
                over = peak > limit
                if full or over:
                    os.killpg(process.pid, signal.SIGKILL)
                    process.wait()
                    break
    finally:
        for name, handler in before.items():
            signal.signal(name, handler)
        shutil.rmtree(folder, ignore_errors=True)
    if full:
        print(f'::error::The tests took {full}. They were stopped here, before the kernel would end the whole slot without a '
              'word (scripts/ci_memory_tmp.py).', flush=True)
        return 1
    if over:
        print(f"::error::The tests' temporary files took {math.ceil(peak)} MB of memory, more than the {limit} MB limit "
              '(scripts/ci_memory_tmp.py), so the tests were stopped. The last files started are in the log above: one of '
              'them writes far more than the others.', flush=True)
        return 1
    print(f'Temporary files in memory: {peak:.0f} MB at most (limit {limit} MB)' + (f'; with the programs {most:.0f} MB' if most else ''), flush=True)
    return process.returncode if process.returncode >= 0 else 128 - process.returncode


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
