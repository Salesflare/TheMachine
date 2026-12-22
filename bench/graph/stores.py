"""Made-up stores for the Graph experiment, one folder per kind and size, on the equality harness's own row maker
(tests/graph_equality.py), sealed as a Machine's database is.

    python3 bench/graph/stores.py FOLDER KIND N LIVE

KIND h (one-to-one mail), g (busy groups) or p (many distinct pairs); N history rows (31 to 395 days old); LIVE signals
of the last 29 days. Made once, then copied by the benchmarks (a build changes a store)."""
import json
import os
import sys
import time
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]


def ready(home):
    """The clock and HOME a synthetic store needs, before anything of the app is imported. Returns where NOW and CONFIG
    are: tests/graph_equality.py, or for a store of stream M's (bench/core/data.py: a folder with made.json) its own."""
    os.environ['HOME'] = str(home)
    os.chdir(ROOT)
    if (Path(home) / 'made.json').exists():
        sys.path.insert(0, str(ROOT / 'bench' / 'core'))
        import data
        data.clock()
        size = json.loads((Path(home) / 'made.json').read_text())['size']
        return types.SimpleNamespace(NOW=data.NOW, CONFIG=meaning(data.config(home, size)))
    import graph_equality
    import timeutil
    timeutil.pin(graph_equality.NOW)
    graph_equality.CONFIG = meaning(graph_equality.CONFIG)
    return graph_equality


def meaning(config):
    """GRAPH_VECTORS=1: with search by meaning on (vectors.py makes the vectors)."""
    if os.environ.get('GRAPH_VECTORS') != '1':
        return config
    import vectors
    return {**config, 'embeddings': vectors.SETTINGS}


def database(folder):
    return folder / 'events.sqlite' if (folder / 'made.json').exists() else folder / 'store' / 'events.sqlite'


if __name__ == '__main__':
    folder, kind, n, live = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    folder.mkdir(parents=True, exist_ok=True)
    harness = ready(folder)
    start = time.perf_counter()
    store, _ = harness.make(folder / 'store', kind, n, live=live)
    with store.connect() as db:
        db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
    print(f'{kind} {n}+{live}: {store.path} {store.path.stat().st_size / 1e6:.0f} MB in {time.perf_counter() - start:.0f} s')
