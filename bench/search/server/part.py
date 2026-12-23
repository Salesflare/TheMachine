"""Search while the first fill is part-way: only the newest share of the messages has a vector. The made-up set has no dates, so
which messages are 'newest' is drawn at random per scenario (5 draws). python part.py TREE SET NAME"""
import json, sys, tempfile
from pathlib import Path
import numpy as np
tree, folder, name = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
sys.path[:0] = [tree, tree + '/evals/meaning-search']
import score
from machine.main import Store
from machine.search import embeddings as e
messages, questions = score.load(folder, 'messages.jsonl'), score.load(folder, 'questions.jsonl')
mine = [(n, q) for n, q in enumerate(questions) if q['split'] == 'heldout' and q['kind'] != 'related']
data = np.load(folder / f'vec-{name}.npz'); docs, asks = score.cut(data['docs'], 256), score.cut(data['asks'], 256)
S = {'url': 'http://127.0.0.1:9', 'model': name, 'dims': 256, 'closeness_ranking': True}
scen = {}
for q in questions:
    for g in q['gold']: scen[g] = q['scenario']
def run(have):
    with tempfile.TemporaryDirectory() as tmp:
        store = Store(Path(tmp) / 'events.sqlite'); score.fill(store, messages)
        with store.connect() as db:
            e.ensure(db); rows = [m for m in messages if m['id'] in have]
            e.save(db, S, [{'id': m['id'], 'version': 1} for m in rows], [list(map(float, docs[m['id'] - 1])) for m in rows])
        out = []
        for n, q in mine:
            hits = e.related(store.connect, S, ['lab'], query=q['text'], query_vector=list(map(float, asks[n])), limit=30)
            while e.BUILDING: pass
            out.append((q['gold'][0] in have, 0 < score.rank([h[0] for h in hits], q) <= 3))
        return out
say = lambda xs: f'{100 * np.mean(xs):.0f}%' if len(xs) else '-'
for share in (0, .25, .5, .75, 1):
    got = []
    for seed in range(1 if share in (0, 1) else 5):
        rng = np.random.default_rng(seed); names = sorted({str(s) for s in scen.values()}); pick = {s for s in names if rng.random() < share}
        have = {m['id'] for m in messages if (str(scen[m['id']]) in pick if m['id'] in scen else rng.random() < share)}
        got += run(have)
    print(f"{share:.0%} has a vector: first 3 all {say([r for _, r in got])}, answer has one {say([r for h, r in got if h])}, answer has none yet {say([r for h, r in got if not h])}", flush=True)
