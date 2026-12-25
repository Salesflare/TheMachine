"""How often a search finds the message with the answer: by words (what a Machine without embeddings does), by meaning, and
by both. The word search is the app's own (embeddings.fts_ids over a real store); `--check` also runs the app's whole
search (embeddings.related) with the same vectors, with `closeness_ranking` off and on.

    python score.py DIR NAME [NAME ...] [--split heldout|dev|fresh] [--dims 256] [--check] [--floor name=0.4] [--by-lang]

Needs numpy, and vec-NAME.npz from embed_set.py. A look-alike counts as wrong; the second message on the same matter
(`also`) is neither right nor wrong and is left out of the order. Spread: 95% of 2,000 redraws of the scenarios."""
import argparse
import json
import math
import re
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
KEEP, RRF_K = 30, 60
KINDS = ('ask', 'cross', 'words', 'related')


def load(folder, name):
    return [json.loads(line) for line in open(folder / name)]


def word_ranks(folder, messages, questions):
    """The app's keyword ranking per question, kept in DIR/words.json."""
    path = folder / 'words.json'
    if path.exists():
        kept = json.loads(path.read_text())
        if len(kept) == len(questions):
            return kept
    from machine.main import Store
    from machine.search import embeddings
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        store = Store(Path(tmp) / 'events.sqlite')
        fill(store, messages)
        with store.connect() as db:
            for q in questions:
                text = q.get('text') or messages[q['seed'] - 1]['title']
                out.append([i for i in embeddings.fts_ids(db, ['lab'], text, KEEP + 1) if i != q.get('seed')][:KEEP])
    path.write_text(json.dumps(out))
    return out


def fill(store, messages):
    """The set's messages in a store of their own, each under its number in the set."""
    store.commit_page('lab', {}, [{'account_id': 'lab', 'source_id': f"m{m['id']}", 'kind': 'gmail.message', 'occurred_at': '2026-10-01T12:00:00+00:00',
                                   'title': m['title'], 'body': m['body'], 'metadata': {}, 'deleted': False} for m in messages])
    with store.connect() as db:
        if any(r['source_id'] != f"m{r['id']}" for r in db.execute('SELECT id,source_id FROM events')):
            raise SystemExit('a message is not under its number in the set')


def cut(v, dims):
    v = v[:, :dims]
    return v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9)


def fuse(words, meaning, scores, weight=1.0):
    """The app's reciprocal rank fusion, meaning weighing `weight` times words; closeness breaks ties."""
    points = {}
    for n, i in enumerate(meaning, 1):
        points[i] = points.get(i, 0) + weight / (RRF_K + n)
    for n, i in enumerate(words, 1):
        points[i] = points.get(i, 0) + 1 / (RRF_K + n)
    return sorted(points, key=lambda i: (-points[i], -scores.get(i, 0)))


CJK = re.compile('[\u3040-\u30ff\u3400-\u9fff]+')


def terms(text):
    """The words of a text; of a run of Japanese or Chinese, which has no spaces, its pairs of neighboring signs."""
    out = set()
    for word in re.findall(r'\w+', text.casefold()):
        runs = CJK.findall(word)
        if runs:
            out.update(run[i:i + 2] for run in runs for i in range(max(1, len(run) - 1)))
            word = CJK.sub(' ', word)
        out.update(w for w in word.split() if len(w) > 1)
    return out


class Rarity:
    """How much of what was asked a message has, each word weighing by how rare it is among the messages (0 to 1)."""

    def __init__(self, messages):
        self.words = [terms(m['title'] + ' ' + m['body']) for m in messages]
        self.n, self.seen = len(messages), {}
        for words in self.words:
            for w in words:
                self.seen[w] = self.seen.get(w, 0) + 1

    def weigh(self, query, skip=()):
        return {w: math.log(1 + (self.n - self.seen.get(w, 0) + .5) / (self.seen.get(w, 0) + .5)) for w in terms(query) if w not in skip}

    def share(self, weights, i):
        whole = sum(weights.values())
        return sum(v for w, v in weights.items() if w in self.words[i - 1]) / whole if whole else 0.0


def mix(words, meaning, row, weights, rarity, alpha):
    """Closeness plus alpha times the share of the asked words, over what either search found."""
    return sorted(dict.fromkeys([*meaning, *words]), key=lambda i: -(float(row[i - 1]) + alpha * rarity.share(weights, i)))


def rank(order, q):
    order = [i for i in order if i not in q['also']]
    return next((n for n, i in enumerate(order[:10], 1) if i in q['gold']), 0)


def table(ranks, questions, scenarios, rng):
    """{kind: (first, first 3, first 10, mean reciprocal rank, low and high of first 3)}"""
    out = {}
    for kind in (*KINDS, 'typed'):  # typed: what a person types or asks (ask, cross and words)
        at = [n for n, q in enumerate(questions) if q['kind'] == kind or kind == 'typed' and q['kind'] != 'related']
        r = np.array([ranks[n] for n in at])
        if not len(r):
            continue
        hit = (r > 0) & (r <= 3)
        groups = {}
        for h, n in zip(hit, at):
            groups.setdefault(scenarios[n], []).append(h)
        means = np.array([np.mean(g) for g in groups.values()])
        draws = means[rng.integers(0, len(means), (2000, len(means)))].mean(1)
        out[kind] = (np.mean(r == 1), np.mean(hit), np.mean(r > 0), np.mean(np.where(r > 0, 1 / np.maximum(r, 1), 0)), *np.percentile(draws, [2.5, 97.5]))
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument('folder', type=Path); p.add_argument('names', nargs='+'); p.add_argument('--split', default='dev'); p.add_argument('--dims', type=int, default=256)
    p.add_argument('--weights', default='1'); p.add_argument('--mix', default=''); p.add_argument('--by-lang', action='store_true'); p.add_argument('--check', action='store_true'); p.add_argument('--only', default='')
    a = p.parse_args()
    messages, questions = load(a.folder, 'messages.jsonl'), load(a.folder, 'questions.jsonl')
    words = word_ranks(a.folder, messages, questions)
    mine = [n for n, q in enumerate(questions) if a.split in ('all', q['split']) and (not a.only or q['lang'] in a.only.split(','))]
    asked, scenarios = [questions[n] for n in mine], [questions[n]['scenario'] for n in mine]
    print(f"{len(messages)} messages, {len(asked)} questions in {len(set(scenarios))} scenarios, split {a.split}, {a.dims} numbers a vector")
    print(f"{'':34}" + ''.join(f'{k:>27}' for k in (*KINDS, 'typed')) + '\n' + f"{'first / first 3 / first 10, %':34}")

    def line(name, orders):
        ranks = [rank(o, q) for o, q in zip(orders, asked)]
        t = table(ranks, asked, scenarios, np.random.default_rng(1))
        print(f'{name:34}' + ''.join(f'{100 * v[0]:7.0f}{100 * v[1]:5.0f}{100 * v[2]:5.0f} ({100 * v[4]:.0f}-{100 * v[5]:.0f})'.rjust(27) for v in t.values()), flush=True)
        if a.by_lang:
            for lang in sorted({q['lang'] for q in asked}):
                part = [r for r, q in zip(ranks, asked) if q['lang'] == lang and q['kind'] != 'related']
                print(f"{'':6}{lang}  first 3: {100 * np.mean([0 < r <= 3 for r in part]):.0f}%  ({len(part)})")
        return ranks
    from machine.search import embeddings
    rarity = Rarity(messages) if a.mix else None
    line('words only (hosted today)', [words[n] for n in mine])
    if a.mix:  # the same words, only put in another order
        none = np.zeros(len(messages))
        line('words only, by rarity', [mix(words[n], [], none, rarity.weigh(q.get('text') or messages[q['seed'] - 1]['title'], embeddings.QUESTION_WORDS), rarity, 1) for n, q in zip(mine, asked)])
    for name in a.names:
        data = np.load(a.folder / f'vec-{name}.npz')
        docs = cut(data['docs'], a.dims)
        probes = cut(np.array([data['docs'][q['seed'] - 1] if q['kind'] == 'related' else data['asks'][n] for n, q in zip(mine, asked)]), a.dims)
        sims = probes @ docs.T
        for row, q in zip(sims, asked):
            if q['kind'] == 'related':
                row[q['seed'] - 1] = -1
        top = np.argsort(-sims, axis=1)[:, :KEEP]
        meaning = [[int(i) + 1 for i in t] for t in top]
        close = [{int(i) + 1: float(row[i]) for i in t} for t, row in zip(top, sims)]
        line(f'{name}: meaning only', meaning)
        for w in map(float, a.weights.split(',')):
            line(f'{name}: words + meaning x{w:g}', [fuse(words[n], m, c, w) if q['kind'] != 'related' else m for n, m, c, q in zip(mine, meaning, close, asked)])
        for alpha in map(float, filter(None, a.mix.split(','))):
            line(f'{name}: closeness + {alpha:g} x words', [mix(words[n], m, row, rarity.weigh(q['text'], embeddings.QUESTION_WORDS), rarity, alpha) if q['kind'] != 'related' else m
                                                            for n, m, row, q in zip(mine, meaning, sims, asked)])
        gold = [row[q['gold'][0] - 1] for row, q in zip(sims, asked) if q['kind'] in ('ask', 'cross')]
        rest = [np.sort(row)[-200] for row, q in zip(sims, asked) if q['kind'] in ('ask', 'cross')]
        print(f"{'':6}closeness of a question to its answer: 5% {np.percentile(gold, 5):.2f}, median {np.median(gold):.2f}; to the 200th closest message: median {np.median(rest):.2f}")
        if a.check:
            check(messages, asked, docs, probes, line, name)


def check(messages, asked, docs, probes, line, name):
    """The same through the app's own search (embeddings.related)."""
    from machine.main import Store
    from machine.search import embeddings
    settings = {'url': 'http://127.0.0.1:9', 'model': name, 'dims': docs.shape[1]}
    ways = (('as it is', settings), ('closeness_ranking', {**settings, 'closeness_ranking': True}))
    with tempfile.TemporaryDirectory() as tmp:
        store = Store(Path(tmp) / 'events.sqlite')
        fill(store, messages)
        with store.connect() as db:
            embeddings.ensure(db)
            embeddings.save(db, settings, [{'id': m['id'], 'version': 1} for m in messages], [list(map(float, v)) for v in docs])
        for way, block in ways:
            found = []
            for q, v in zip(asked, probes):
                if q['kind'] == 'related':
                    found.append([h[0] for h in embeddings.related(store.connect, block, ['lab'], event_ids=[q['seed']], limit=11)])
                else:
                    found.append([h[0] for h in embeddings.related(store.connect, block, ['lab'], query=q['text'], query_vector=list(map(float, v)), limit=11)])
            line(f'{name}: the app, {way}', found)


if __name__ == '__main__':
    main()
