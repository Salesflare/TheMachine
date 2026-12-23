"""Search while the first fill is part-way: only the newest share of the messages has a vector. The made-up set has no dates, so
which messages are 'newest' is drawn at random per scenario (5 draws). python part.py TREE SET NAME"""
import json, sys, tempfile
from pathlib import Path
import numpy as np
tree, folder, name = sys.argv[1], Path(sys.argv[2]), sys.argv[3]; SPLIT, CREDITS = sys.argv[4], [float(x) for x in sys.argv[5].split(',')]
sys.path[:0] = [tree, tree + '/evals/meaning-search']
import score
from machine.main import Store
from machine.search import embeddings as e
messages, questions = score.load(folder, 'messages.jsonl'), score.load(folder, 'questions.jsonl')
mine = [(n, q) for n, q in enumerate(questions) if q['split'] == SPLIT and q['kind'] != 'related']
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
def credit(c):
    def joined(rankings, margins, share):
        found = dict.fromkeys(i for r in rankings for i in r); near = c * max(margins.values(), default=0)
        return sorted(found, key=lambda i: -(margins.get(i, near) + e.WORDS_WEIGH * share.get(i, 0)))
    return joined
names = sorted({str(s) for s in scen.values()})
def half(share, seed):
    rng = np.random.default_rng(seed); pick = {s for s in names if rng.random() < share}
    return {m['id'] for m in messages if (str(scen[m['id']]) in pick if m['id'] in scen else rng.random() < share)}
for c in CREDITS:
    e.joined = credit(c)
    for share in (.25, .5, .75, 1):
        got = [r for seed in range(3 if share < 1 else 1) for r in run(half(share, seed))]
        print(f"credit {c}: {share:.0%} has a vector: first 3 all {say([r for _, r in got])}, answer has one {say([r for h, r in got if h])}, answer has none yet {say([r for h, r in got if not h])}", flush=True)
print('CREDIT DONE')
