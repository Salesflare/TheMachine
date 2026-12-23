"""Two trees' Graphs of one made store with vectors, compared after each step (cold, 100 new mails, a merge):
python3 bench/graph/vectors_same.py STORE WORK_FOLDER OTHER_TREE. (GRAPH_VECTORS=1, GRAPH_SUBJECTS, GRAPH_GAPS as vectors.py.)"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import vectors  # noqa: E402
import versions  # noqa: E402

store, work, other = (Path(a).resolve() for a in sys.argv[1:4])
trees = {'here': HERE, 'other': other / 'bench' / 'graph'}
for name in trees:
    shutil.rmtree(work / name, ignore_errors=True)
    shutil.copytree(store, work / name)
bad = 0
for step, what in enumerate(('cold', 'mail', 'merge')):
    found = {}
    for name, tree in trees.items():
        folder = work / name
        if step:
            versions.python(versions.CHANGE.format(here=str(HERE), folder=str(folder), what=what, step=step))
        vectors.fill(folder / 'events.sqlite')
        subprocess.run([sys.executable, str(tree / 'vectors_once.py'), str(folder)], check=True, capture_output=True)
        found[name] = json.loads(versions.python(versions.OUTPUTS.format(here=str(HERE), folder=str(folder)).strip()))
    a, b = found['here'], found['other']
    differs = {t: (len(set(a[t]) - set(b[t])), len(set(b[t]) - set(a[t]))) for t in b if a.get(t) != b[t]}
    bad += bool(differs)
    count = versions.python(f"import sqlite3; d=sqlite3.connect('{work}/here/events.sqlite'); print(*[d.execute(q).fetchone()[0] for q in ('select count(*) from graph_events where probable=1','select count(*) from graph_unnamed','select count(*) from graph_probable')])")
    print(what, 'equal' if not differs else f'DIFFERS {differs}', '| probable, unnamed, compared:', count.strip(), flush=True)
raise SystemExit(bad)
