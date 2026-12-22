"""Made-up stores for the Graph experiment, one folder per kind and size, on the equality harness's own row maker
(tests/graph_equality.py), sealed as a Machine's database is.

    python3 bench/graph/stores.py FOLDER KIND N LIVE

KIND h (one-to-one mail), g (busy groups) or p (many distinct pairs); N history rows (31 to 395 days old); LIVE signals
of the last 29 days. Made once, then copied by the benchmarks (a build changes a store)."""
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]


def ready(home):
    """The clock and HOME a synthetic store needs, before anything of the app is imported."""
    os.environ['HOME'] = str(home)
    os.chdir(ROOT)
    import graph_equality
    import timeutil
    timeutil.pin(graph_equality.NOW)
    return graph_equality


if __name__ == '__main__':
    folder, kind, n, live = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    folder.mkdir(parents=True, exist_ok=True)
    harness = ready(folder)
    start = time.perf_counter()
    store, _ = harness.make(folder / 'store', kind, n, live=live)
    with store.connect() as db:
        db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
    print(f'{kind} {n}+{live}: {store.path} {store.path.stat().st_size / 1e6:.0f} MB in {time.perf_counter() - start:.0f} s')
