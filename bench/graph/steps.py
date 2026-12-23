"""The Graph kept through random changes by builds from the lists, against a build from scratch of a copy at every step:
python3 bench/graph/steps.py FOLDER KIND N SEED STEPS"""
import os
import random
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
os.chdir(ROOT)
folder, kind, n, seed, steps = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
folder.mkdir(parents=True, exist_ok=True)
os.environ['HOME'] = str(folder)
import graph_equality as g  # noqa: E402
import timeutil  # noqa: E402
timeutil.pin(g.NOW)
from machine.graph import core, gather, setup  # noqa: E402

rnd, some = random.Random(seed), []
store, rows = g.make(folder / 'store', kind, n, seed=seed)
g.build(store)


def kept():
    """What changed, into the lists, then the Graph from them."""
    with store.connect() as db:
        gather.catch_up(db, g.CONFIG, g.NOW.isoformat())
        if db.in_transaction:
            db.execute('COMMIT')
    with store.connect() as db:
        try:
            it = gather.Gathered(db)
            core._build_in(db, g.CONFIG, g.NOW.isoformat(), (), None, False, True, gathered=it)
            some.append(it.some_rows)
        finally:
            setup.end(db, ())


def label():
    """Some signals put on projects, by the owner or a review."""
    with store.connect() as db:
        for name in ('Apollo', 'Borealis', 'Comet'):
            db.execute('INSERT OR IGNORE INTO projects(name,created_at) VALUES(?,?)', (name, g.NOW.isoformat()))
        projects = [r[0] for r in db.execute('SELECT id FROM projects')]
        for (e,) in db.execute('SELECT id FROM events WHERE deleted=0 AND history=0 ORDER BY id').fetchall():
            if rnd.random() < 0.02:
                db.execute("INSERT OR IGNORE INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,'review',?)", (e, rnd.choice(projects), g.NOW.isoformat()))


bad = 0
for step in range(steps + 1):
    what = 'first'
    if step:
        what, change, undo = rnd.choice(g.CASES)
        had = change(store, rows)
        if rnd.random() < 0.4:
            undo(store, had)
            what += ', undone'
        if rnd.random() < 0.3 and '--projects' in sys.argv:
            label()
            what += ', on projects'
    fresh = g.scratch(store, folder / 'scratch', emptied=kind != 'm')
    try:
        kept()
        g.build(fresh)
        found = g.differences(g.outputs(store), g.outputs(fresh))
    except Exception:  # noqa: BLE001
        found = [('error', [' '.join(traceback.format_exc()[-420:].split())], [])]
    if found:
        bad += 1
        print('DIFFERS', step, what)
        for table, have, want in found[:4]:
            print('   ', table, len(have), len(want), *(str(x)[:420] for x in (*have[:2], '| full:', *want[:2])), sep='\n      ')
        if '--pairs' in sys.argv:
            from machine.graph import lists
            with store.connect() as db:
                who = lists.Who(db)
                for (_, have, want) in [f for f in found if f[0] == 'graph_links']:
                    a, b = g.json.loads(want[0])[:2]
                    a, b = who.number(a, make=False), who.number(b, make=False)
                    print('PAIR', a, b, [tuple(r) for r in db.execute('SELECT * FROM graph_pairs WHERE a IN (?,?) AND b IN (?,?)', (a, b, a, b))],
                          [tuple(r) for r in db.execute('SELECT * FROM graph_same')][:3], [tuple(r) for r in db.execute('SELECT event_id,n,role,bits FROM graph_on WHERE event_id IN (SELECT event_id FROM graph_on WHERE n=?) AND n IN (?,?)', (a, a, b))][:8])
        if bad == 3:
            break
    else:
        print('equal', step, what)
print('differ', bad, 'only changed rows in', sum(some), 'of', len(some))
