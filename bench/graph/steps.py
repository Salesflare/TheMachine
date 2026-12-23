"""The Graph kept through random changes by builds from the lists, against a build from scratch of a copy at every step:
python3 bench/graph/steps.py FOLDER KIND N SEED STEPS [--projects] [--sharing] [--accounts] [--ids]"""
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
from machine.graph import core, fill, gather, setup  # noqa: E402

rnd, some, filled, ids = random.Random(seed), [], [], '--ids' in sys.argv
ACCOUNTS = [{'id': 'phone', 'service': 'whatsapp', 'email': 'WhatsApp'}, {'id': 'li', 'service': 'linkedin', 'email': 'LinkedIn'},
            {'id': 'team', 'service': 'slack', 'email': 'Slack', 'boundary': 'work:Example'}, {'id': 'x', 'service': 'x', 'email': 'X'}]
if '--accounts' in sys.argv:
    g.CONFIG['accounts'] += [dict(a) for a in ACCOUNTS]
if ids:  # permanent ids: what a build writes besides, the new ones not random here so two builds can be compared
    from machine.store import entities
    g.CONFIG[entities.FLAG] = True
    g.OUTPUTS += ('entities', 'entity_identifiers', 'entity_assertions')
    entities._new_id = lambda db: f"e-{db.execute('SELECT coalesce(max(CAST(substr(id,3) AS INTEGER)),0)+1 FROM entities').fetchone()[0]:08}"
store, rows = g.make(folder / 'store', kind, n, seed=seed)
g.build(store)


def kept():
    """What changed, into the lists, then the Graph from them."""
    now = g.NOW.isoformat()
    if not fill.catch_up(store.connect, g.CONFIG, now):
        filled.append(1)
        while not fill.some(store.connect, g.CONFIG, now, rnd.random()):  # a full build in the middle of the filling changes nothing
            if rnd.random() < 0.3:
                g.build(store)
        assert fill.catch_up(store.connect, g.CONFIG, now), 'filled and still not ready'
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


def sharing():
    """The sharing review's calls on some conversations, the owner's word on others, and a person's side by hand."""
    with store.connect() as db:
        db.execute('CREATE TABLE IF NOT EXISTS share_threads(thread TEXT PRIMARY KEY,verdict TEXT,hand TEXT,hand_at TEXT,event_id INTEGER,at TEXT NOT NULL)')
        for r in db.execute('SELECT id,kind,metadata FROM events WHERE deleted=0 ORDER BY id').fetchall():
            if rnd.random() < 0.04:
                m = g.json.loads(db.sealer.open(r['metadata']) if db.sealer else r['metadata'])
                thread = core.thread_key(r['kind'], m)[0] or f"ev:{r['id']}"
                db.execute('INSERT OR REPLACE INTO share_threads(thread,verdict,hand,at) VALUES(?,?,?,?)',
                           (thread, rnd.choice(('personal', 'client', 'internal', 'sensitive', 'other')), rnd.choice((None, None, 'team', 'private')), g.NOW.isoformat()))
        for (i,) in db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY id").fetchall():
            if rnd.random() < 0.03:
                db.execute('INSERT OR REPLACE INTO person_edits(identifier,fields,updated_at) VALUES(?,?,?)',
                           (i, g.json.dumps({'side': rnd.choice(('work', 'personal'))}), g.NOW.isoformat()))


def account():
    """An account removed with all its messages, or one connected again."""
    gone = [a for a in ACCOUNTS if a['id'] not in {b['id'] for b in g.CONFIG['accounts']}]
    if gone and rnd.random() < 0.5:
        g.CONFIG['accounts'].append(dict(rnd.choice(gone)))
        return
    there = [a for a in g.CONFIG['accounts'] if a['id'] != 'work']
    if there:
        out = rnd.choice(there)
        g.CONFIG['accounts'].remove(out)
        if rnd.random() < 0.5:  # as leaving a Work Fleet does it, with everything tied to its messages
            import work_removal
            work_removal.purge({**g.CONFIG, 'database': str(store.path)}, [out['id']], store)
            return
        with store.connect() as db:
            db.execute('DELETE FROM events WHERE account_id=?', (out['id'],))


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
        if '--sharing' in sys.argv and rnd.random() < 0.4:
            sharing()
            what += ', shared'
        if '--accounts' in sys.argv and rnd.random() < 0.25:
            account()
            what += ', accounts now ' + ' '.join(a['id'] for a in g.CONFIG['accounts'])
    fresh = g.scratch(store, folder / 'scratch', emptied=kind != 'm' and not ids)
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
print('differ', bad, 'only changed rows in', sum(some), 'of', len(some), 'filled', len(filled), 'times')
