"""Of the first five messages a search lists, how many are about what was asked, and is the right one still there?

    python first5.py DIR NAME [--split dev|heldout] [--sweep]

Needs numpy, and vec-NAME.npz from embed_set.py. A message of the question's own story counts as about it: the one with the
answer, the second on the same matter, and the look-alikes (the same subject, another fact). `gone` asks the same with that
story taken out: nothing is about it then, so every row shown is wrong. `words` are a few words as people type them."""
import argparse
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE))
from score import cut, fill, load  # noqa: E402


def candidates(folder, name, split):
    """For each question and each way to search: [(id, closeness, share of the asked words, weak by its words)], in the app's own order."""
    from machine.main import Store
    from machine.search import embeddings
    messages, questions = load(folder, 'messages.jsonl'), load(folder, 'questions.jsonl')
    data = np.load(folder / f'vec-{name}.npz')
    docs, asks = cut(data['docs'], 256), cut(data['asks'], 256)
    settings = {'url': 'http://127.0.0.1:9', 'model': name, 'dims': 256, 'closeness_ranking': True}
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        store = Store(Path(tmp) / 'events.sqlite')
        fill(store, messages)
        with store.connect() as db:
            embeddings.ensure(db)
            embeddings.save(db, settings, [{'id': m['id'], 'version': 1} for m in messages], [list(map(float, v)) for v in docs])
        for n, q in enumerate(questions):
            if q['split'] != split or q['kind'] == 'related':
                continue
            with store.connect() as db:
                words = embeddings.fts_ids(db, ['lab'], q['text'], 40)
                meaning = [h[0] for h in embeddings.related(store.connect, settings, ['lab'], query=q['text'], query_vector=list(map(float, asks[n])), limit=40)]
                plain = [h[0] for h in embeddings.related(store.connect, {**settings, 'closeness_ranking': False}, ['lab'], query=q['text'], query_vector=list(map(float, asks[n])), limit=40)]
                every = {*words, *meaning, *plain}
                share = embeddings.words_share(db, q['text'], every)
                far = embeddings.weak(db, q['text'], [{**messages[i - 1], 'metadata': {}} for i in every])
            row = docs @ asks[n]
            out.append({'kind': q['kind'], 'lang': q['lang'], 'gold': q['gold'], 'story': [*q['gold'], *q['also'], *q['near']],
                        'few': embeddings.few_words(q['text']),
                        **{way: [(i, float(row[i - 1]), round(share.get(i, 0), 4), i in far) for i in ids] for way, ids in (('words', words), ('fused', plain), ('meaning', meaning))}})
    return out


def measure(got, way, keep):
    """{kind: (right one in the first five, rows shown, share of them about it, rows shown when nothing is about it)}"""
    out = {}
    for kind in ('ask', 'cross', 'words'):
        part, right, shown, about, gone = [q for q in got if q['kind'] == kind], 0, 0, 0, 0
        for q in part:
            top = [x for x in q[way] if keep(x, q)][:5]
            right += any(x[0] in q['gold'] for x in top)
            shown += len(top)
            about += sum(x[0] in q['story'] for x in top)
            gone += len([x for x in q[way] if x[0] not in q['story'] and keep(x, q)][:5])
        out[kind] = (right / len(part), shown / len(part), about / max(1, shown), gone / len(part))
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument('folder', type=Path)
    p.add_argument('name')
    p.add_argument('--split', default='dev')
    p.add_argument('--sweep', action='store_true')
    a = p.parse_args()
    kept = a.folder / f'first5-{a.name}-{a.split}.json'
    if not kept.exists():
        kept.write_text(json.dumps(candidates(a.folder, a.name, a.split)))
    got = json.loads(kept.read_text())
    from machine.search import embeddings
    strong = lambda x: not x[3] or way != 'words' and x[1] >= embeddings.ABOUT_CLOSE
    rules = {'as it was': lambda x, q: True, 'now, a few words': lambda x, q: strong(x) or not q['few'], 'now, never weak': lambda x, q: strong(x)}
    if a.sweep:
        for s in (.2, .3, .4, .5, .6):
            rules[f'share {s}'] = lambda x, q, s=s: x[2] >= s
            for c in (.45, .5, .55, .6):
                rules[f'share {s} or closeness {c}'] = lambda x, q, s=s, c=c: x[2] >= s or x[1] >= c
        for j in (.1, .15, .2, .25, .3):
            rules[f'joined {j}'] = lambda x, q, j=j: x[1] - .4 + .3 * x[2] >= j
    print(f'{len(got)} questions, {a.split}. For each: right one in the first five, rows shown, share about it | rows shown when nothing is about it')
    print('a few words, not a sentence:', ', '.join(f"{k} {sum(q['few'] for q in got if q['kind'] == k)}" for k in ('ask', 'cross', 'words')))
    for way in ('words', 'fused', 'meaning'):
        for name, keep in rules.items():
            if way == 'words' and ('closeness' in name or 'joined' in name):
                continue
            print(f'{way:8}{name:32}' + '   '.join(f'{k} {100 * r:3.0f}% {s:.1f} {100 * b:3.0f}% | {g:.1f}' for k, (r, s, b, g) in measure(got, way, keep).items()))


if __name__ == '__main__':
    main()
