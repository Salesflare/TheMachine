"""Where a Graph build's time and memory go: today's build, in a process of its own as the graph worker runs it
(graph_apart.py: nothing kept from a build before it), once on a store.

    python3 bench/graph/profile_build.py STORE_FOLDER [--with=onepass] [--functions]

Prints one JSON line: CPU and wall ms per pass, the memory held at the end of each pass (MB), the peak, and the parts
of the setup pass (reading the signals, reading and opening the history rows, parsing them)."""
import json
import resource
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402
if '--no-gc' in sys.argv:  # what Python's own garbage collector costs a build: everything is kept until the end anyway
    import gc
    gc.disable()


def held():
    with open('/proc/self/status') as f:
        return next(int(line.split()[1]) for line in f if line.startswith('VmRSS')) / 1024


def main():
    folder = Path(sys.argv[1]).resolve()
    harness = stores.ready(folder)
    import graph
    import graph_apart
    import message_seal
    from machine.graph import identities, laps
    from machine.store import graph_history
    graph_history.KEEP = False
    for name in [a.removeprefix('--with=') for a in sys.argv if a.startswith('--with=') and a != '--with=today']:  # a version of the experiment
        name, _, kernel = name.partition(':')  # days:rust
        __import__(name).install(*([kernel] if kernel else []))
    path = stores.database(folder)
    cpu, memory, parts = {}, {}, {}

    class Laps(laps.Laps):
        def __init__(self):
            super().__init__()
            self.cpu_at = time.process_time()

        def __call__(self, name, result=None):
            now = time.process_time()
            cpu[name] = round((now - self.cpu_at) * 1000)
            memory[name] = round(held())
            self.cpu_at = now
            return super().__call__(name, result)
    laps.Laps = Laps

    def timed(owner, name, label):
        inner = getattr(owner, name)

        def run(*args, **kwargs):
            at = time.process_time()
            try:
                return inner(*args, **kwargs)
            finally:
                parts[label] = parts.get(label, 0) + (time.process_time() - at) * 1000
        setattr(owner, name, run)
    timed(graph, '_signals', 'signals read')
    timed(identities, 'history_rows', 'history read, opened, parsed')
    db = graph_apart._connect(str(path), message_seal.load_key(path), True)
    before, wall, start = held(), time.perf_counter(), time.process_time()
    if '--functions' in sys.argv:
        import cProfile
        import pstats
        profile = cProfile.Profile()
        found = profile.runcall(graph.build, db, harness.CONFIG, harness.NOW.isoformat(), history=True)
        pstats.Stats(profile, stream=sys.stderr).sort_stats('tottime').print_stats(45)
    else:
        found = graph.build(db, harness.CONFIG, harness.NOW.isoformat(), history=True)
    out = {'store': folder.name, 'gc': '--no-gc' not in sys.argv, 'version': next((a[7:] for a in sys.argv if a.startswith('--with=')), 'today'), 'cpu_ms': round((time.process_time() - start) * 1000), 'wall_ms': round((time.perf_counter() - wall) * 1000),
           'before_mb': round(before), 'peak_mb': round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024),
           'pass_cpu_ms': cpu, 'held_mb': memory, 'parts_cpu_ms': {k: round(v) for k, v in parts.items()},
           'counts': {k: found[k] for k in ('people', 'links', 'signals', 'history', 'same')}}
    out['days'] = dict(getattr(sys.modules.get('days'), 'STATS', None) or {})
    print(json.dumps(out))


if __name__ == '__main__':
    main()
