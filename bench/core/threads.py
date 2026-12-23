"""CPU by thread, and by child process, of a running service over a while: only /proc counters, nothing of its data.

    python3 bench/core/threads.py PID [SECONDS]

Python 3.14 gives a thread its name in /proc; older ones all read "python3", so run the bench's own numbers there."""
import json
import os
import sys
import time
from pathlib import Path

TICK = os.sysconf('SC_CLK_TCK')


def stat(path):
    text = Path(path).read_text()
    name, rest = text[text.index('(') + 1:text.rindex(')')], text[text.rindex(')') + 2:].split()
    return name, int(rest[1]), (int(rest[11]) + int(rest[12])) / TICK  # name, parent, own CPU seconds


def threads(pid):
    out = {}
    for task in Path(f'/proc/{pid}/task').iterdir():
        try:
            name, _, cpu = stat(task / 'stat')
        except (OSError, ValueError):
            continue
        out[task.name] = (name, cpu)
    return out


def io(pid):
    return {k: int(v) for k, v in (line.split(': ') for line in Path(f'/proc/{pid}/io').read_text().splitlines())}


def cgroup(pid):
    """CPU seconds of the whole unit (ended children too)."""
    path = Path('/sys/fs/cgroup') / Path(f'/proc/{pid}/cgroup').read_text().strip().split('::')[1].lstrip('/')
    found = dict(line.split() for line in (path / 'cpu.stat').read_text().splitlines())
    return int(found['usage_usec']) / 1e6


def members(pid):
    path = Path('/sys/fs/cgroup') / Path(f'/proc/{pid}/cgroup').read_text().strip().split('::')[1].lstrip('/')
    return [n for n in (path / 'cgroup.procs').read_text().split() if n != str(pid)]


def main(pid, seconds):
    before, unit, disk, children = threads(pid), cgroup(pid), io(pid), {}
    started, began = False, time.monotonic()
    while time.monotonic() - began < seconds:
        time.sleep(2)
        for number in members(pid):  # the unit's other processes, as far as a look every 2 seconds sees them
            name = Path('/proc') / number
            try:
                comm, _, cpu = stat(name / 'stat')
                command = (name / 'cmdline').read_bytes().split(b'\0') if number not in children else []
            except (OSError, ValueError):
                continue
            script = next((Path(os.fsdecode(c)).name for c in command[1:4] if c.endswith((b'.py', b'.mjs', b'.js'))), '')
            first, _, what = children.get(number, (0.0 if started else cpu, cpu, comm + (' ' + script if script else '')))
            children[number] = (first, cpu, what)
        started = True
    after, took = threads(pid), time.monotonic() - began
    used = {}
    for key, (name, cpu) in after.items():
        delta = cpu - (before[key][1] if key in before else 0)
        if delta > 0:
            used[name] = used.get(name, 0) + delta
    kids = {}
    for first, last, what in children.values():
        seen = kids.setdefault(what, [0, 0.0])
        seen[0] += 1
        seen[1] += last - first
    now = io(pid)
    whole, own = cgroup(pid) - unit, sum(used.values())
    print(json.dumps({'seconds': round(took), 'unit_cpu': round(whole, 1), 'process_cpu': round(own, 1), 'share_of_a_core': round(whole / took, 3),
                      'threads': {k: round(v, 2) for k, v in sorted(used.items(), key=lambda i: -i[1]) if v >= .05},
                      'children_seen': {k: [n, round(v, 1)] for k, (n, v) in sorted(kids.items(), key=lambda i: -i[1][1])},
                      'read_mb': round((now['rchar'] - disk['rchar']) / 1e6), 'disk_read_mb': round((now['read_bytes'] - disk['read_bytes']) / 1e6),
                      'written_mb': round((now['write_bytes'] - disk['write_bytes']) / 1e6)}, indent=1))


if __name__ == '__main__':
    main(int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 60)
