"""Does the search bring what the known requests need? No model: every search that a stored run asked, and one plain search with the request as it was typed.

    python3 evals/pages/recall.py --data <folder> --runs <folder of stored runs> --old <the page_query.py of before>"""
import argparse, glob, importlib.util, json, re, sys
from pathlib import Path
import run_queries

p = argparse.ArgumentParser()
for k in ('--data', '--runs', '--old', '--need', '--sets'): p.add_argument(k)
a = p.parse_args()
sys.path.insert(0, a.need)
import need
cases = need.cases(a.sets)
app, *_ = run_queries.world_app(a.data)
from machine.knowledge import page_query as new
spec = importlib.util.spec_from_file_location('machine.knowledge.page_query_old', a.old); old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
app.routine_trigger_model = lambda *x, **k: '{}'
block = app.config.get('embeddings')
d = new.Desk(app, 'x'); d.find({'from': '2026-12-03', 'until': '2026-12-03'})
wishes = [r[0] for r in d.db.execute("SELECT id FROM message WHERE mine=0 AND has(text,'birthday,verjaardag,jarig,Geburtstag,anniversaire,happy returns,cumple,compleanno,parab')")]
print('wishes', len(wishes), 'closeness', bool(block))
def run(which, finds, second):
    app.config['embeddings'] = block if which is new else None
    desk, back = which.Desk(app, 'x'), {}
    for f in finds:
        try: desk.find(dict(f))
        except which.Off as e: back[str(e)[:40]] = 1
    got = set(desk.messages)
    if second and which is new:
        hit = [i for i in second if i in got]
        if hit: desk.like(hit); got |= set(desk.messages)
    return got
stored = {}
for f in sorted(glob.glob(a.runs + '/*/*.json')):
    x = json.load(open(f))
    if x.get('made'):
        fs = [s for k in x['made']['calls'] if k['name'] == 'find' for s in json.loads(k['given']).get('searches') or [] if isinstance(s, dict)]
        if fs: stored.setdefault(x['say'], []).append((f.split('/')[-2], fs))
tot = {}
def add(kind, ok): t = tot.setdefault(kind, [0, 0]); t[0] += ok; t[1] += 1
for c in cases:
    want = set(wishes if c['need'] == 'wishes' else c['need'])
    plain = [{'what': c['say']}]
    o, n, s = run(old, plain, None), run(new, plain, None), run(new, plain, want)
    add('typed sentence, old', want <= o); add('typed sentence, new', want <= n); add('typed sentence, new + second look', want <= s)
    if c['need'] != 'wishes' and not want <= s: print('PLAIN', c['set'], c['n'], c['say'][:50], 'old lacks', sorted(want - o), 'new', sorted(want - n), 'second', sorted(want - s))
    for name, fs in stored.get(c['say'], []):
        o, n, s = run(old, fs, None), run(new, fs, None), run(new, fs, want)
        add('stored searches, old', want <= o); add('stored searches, new', want <= n); add('stored searches, new + second look', want <= s)
        if not want <= s or not want <= o: print('STORED', c['n'], name, 'old lacks', sorted(want - o)[:9], 'new', sorted(want - n)[:9], 'second', sorted(want - s)[:9])
for k, (x, y) in tot.items(): print(f'{k}: {x} of {y}')
