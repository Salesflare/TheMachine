"""One build of a store by one version, in a process of its own: python3 bench/graph/build_once.py STORE_DB VERSION [NOW]
(VERSION: today, or a module of this folder with install()). Prints the summary's counts and what it took."""
import json
import resource
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402


def main():
    path, version = Path(sys.argv[1]).resolve(), sys.argv[2]
    harness = stores.ready(path.parent)
    now = sys.argv[3] if len(sys.argv) > 3 else harness.NOW.isoformat()
    import graph
    import graph_apart
    import message_seal
    from machine.store import graph_history
    graph_history.KEEP = False
    if version != 'today':
        name, _, kernel = version.partition(':')  # days:rust
        module = __import__(name)
        module.install(*([kernel] if kernel else []))
    db = graph_apart._connect(str(path), message_seal.load_key(path), True)
    start, wall = time.process_time(), time.perf_counter()
    found = graph.build(db, harness.CONFIG, now, history=True)
    print(json.dumps({'version': version, 'cpu_ms': round((time.process_time() - start) * 1000), 'wall_ms': round((time.perf_counter() - wall) * 1000),
                      'peak_mb': round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024), 'passes_ms': found['passes_ms'],
                      **{k: found[k] for k in ('people', 'links', 'signals', 'history')}, **(getattr(sys.modules.get('days'), 'STATS', None) or {})}))


if __name__ == '__main__':
    main()
