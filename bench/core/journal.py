"""What a running service's own log says about time: worker CPU, long write locks, slow requests, slow Graph builds.
Reads the journal on standard input; prints sums and middles only, no line of it.

    journalctl --user -u personal-assistant --since -24h -o cat | python3 bench/core/journal.py"""
import collections
import re
import statistics
import sys

worker, worker_seconds, holds = collections.defaultdict(float), collections.defaultdict(float), collections.defaultdict(list)
requests, builds, passes, fleet = collections.defaultdict(list), [], collections.defaultdict(list), collections.defaultdict(list)
for line in sys.stdin:
    if found := re.search(r'worker cpu worker=(\w+) seconds=(\d+) rounds=\d+ cpu=([\d.]+)s parts=(\S+)', line):
        worker_seconds[found[1]] += float(found[2])
        for part in found[4].split(','):
            name, _, cpu = part.partition(':')
            worker[f'{found[1]} {name}'] += float(cpu)
    elif found := re.search(r'slow database write holder=(\S+) .*held=([\d.]+)s cpu=([\d.]+)s suppressed=(\d+)', line):
        holds[found[1]].append((float(found[2]), float(found[3]), int(found[4])))
    elif found := re.search(r'slow request method=(\w+) path=([^ ?]+)\S* action=(\S+) total=([\d.]+)s cpu=([\d.]+)s db_wait=([\d.]+)s db_held=([\d.]+)s', line):
        what = found[3] if found[3] != '-' else re.sub(r'/[^/]*[0-9][^/]*', '/N', found[2])
        requests[what].append(tuple(float(found[n]) for n in (4, 5, 6, 7)))
    elif found := re.search(r'graph build slow total_ms=(\d+) (.*)', line):
        builds.append(int(found[1]) / 1000)
        for name, ms in re.findall(r'(\w+)=([\d.]+)', found[2]):
            passes[name].append(float(ms) / 1000)
    elif found := re.search(r'fleet round slow part=(\w+) took=([\d.]+)s read=(\d+)MB', line):
        fleet[found[1]].append((float(found[2]), int(found[3])))

for name, seconds in worker_seconds.items():
    total = sum(v for k, v in worker.items() if k.startswith(name + ' '))
    print(f'worker {name}: {total:.0f} s CPU in {seconds / 3600:.1f} h ({100 * total / seconds:.1f}% of a core)')
    for part, cpu in sorted(((k, v) for k, v in worker.items() if k.startswith(name + ' ')), key=lambda i: -i[1])[:8]:
        print(f'    {part}: {cpu:.0f} s')
print('write locks held over 2 s (repeats suppressed):')
for name, found in sorted(holds.items(), key=lambda i: -sum(h for h, _, _ in i[1]))[:12]:
    print(f'    {name}: {len(found)} logged, {sum(s for _, _, s in found)} suppressed, held {sum(h for h, _, _ in found):.0f} s, CPU {sum(c for _, c, _ in found):.0f} s, longest {max(h for h, _, _ in found):.1f} s')
print('requests over 5 s: count, middle total, share of it CPU / opening the database / holding a connection')
for name, found in sorted(requests.items(), key=lambda i: -len(i[1]))[:15]:
    total = sum(f[0] for f in found)
    print(f'    {name}: {len(found)}, {statistics.median(f[0] for f in found):.1f} s, ' + ' / '.join(f'{100 * sum(f[n] for f in found) / total:.0f}%' for n in (1, 2, 3)))
if builds:
    print(f'Graph builds logged as slow: {len(builds)}, middle {statistics.median(builds):.0f} s, {min(builds):.0f} to {max(builds):.0f}, together {sum(builds) / 60:.0f} minutes')
    print('    ' + ', '.join(f'{k} {100 * sum(v) / sum(builds):.0f}%' for k, v in sorted(passes.items(), key=lambda i: -sum(i[1]))[:8]))
for name, found in sorted(fleet.items(), key=lambda i: -sum(f[0] for f in i[1]))[:8]:
    print(f'Fleet part {name}: {len(found)} slow rounds, {sum(f[0] for f in found):.0f} s, {sum(f[1] for f in found) / 1000:.0f} GB read')
