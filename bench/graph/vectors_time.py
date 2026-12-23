"""Two trees in turns on one made store with vectors: python3 bench/graph/vectors_time.py STORE WORK_FOLDER REPEATS OTHER_TREE
Per round and tree, on a fresh copy: a first build, then one after 100 new mails. Medians (lowest to highest)."""
import json
import os
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

os.environ['GRAPH_VECTORS'] = '1'
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import vectors  # noqa: E402
import versions  # noqa: E402

store, work, repeats, other = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), int(sys.argv[3]), Path(sys.argv[4]).resolve()
found = {}
for n in range(repeats):
    for name, tree in (('before', other / 'bench/graph'), ('after', HERE)):
        folder = work / name
        shutil.rmtree(folder, ignore_errors=True)
        shutil.copytree(store, folder)
        for what in ('first build', 'after 100 mails'):
            if what != 'first build':
                versions.python(versions.CHANGE.format(here=str(HERE), folder=str(folder), what='mail', step=n))
                vectors.fill(folder / 'events.sqlite')
            out = subprocess.run([sys.executable, str(tree / 'vectors_once.py'), str(folder)], check=True, capture_output=True, text=True).stdout
            found.setdefault((what, name), []).append(json.loads(out.strip().splitlines()[-1]))
        shutil.rmtree(folder)
for (what, name), rows in sorted(found.items()):
    show = lambda pick, unit=1000: f'{statistics.median(map(pick, rows)) / unit:.1f} ({min(map(pick, rows)) / unit:.1f}-{max(map(pick, rows)) / unit:.1f})'
    print(f"{what:16} {name:7} n={len(rows)} cpu {show(lambda r: r['cpu_ms'])} s | projects {show(lambda r: r['projects_cpu_ms'])} s | peak {show(lambda r: r['peak_mb'], 1)} MB"
          f" | projects peak {show(lambda r: r['peaks_mb']['projects'], 1)} | before it {show(lambda r: r['peaks_mb']['strength'], 1)}", flush=True)
