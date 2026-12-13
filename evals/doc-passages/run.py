"""Passages against the current note retrieval, on the made-up corpus of corpus.py (README.md has the set and the bar).

    python3 evals/doc-passages/run.py [--embeddings http://127.0.0.1:8792] [--split heldout] [--out FILE]

No model call: the measure is what a to-do's preparation would put in front of the model. For each question (a to-do
title) both arms build their notes block in the same room (obsidian.PREP_NOTES_CHARS): the current one as
note_lines does (App.related's documents, each the start of its text, PREP_NOTE_CHARS), the new one from
passages.search (each found part around the asked words, with where it is). Scored: the answer in the block, the
right document among the first PREP_NOTES, the place named (section, page or cell range), the block's size and the
time a search takes. With --embeddings both arms also use meaning: the current one through embeddings.related, the
new one as `near` from the same documents' closeness. A throwaway store; nothing leaves the computer but the
embedding calls to the given local server."""
import argparse
import importlib.util
import json
import statistics
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

import ai_access  # noqa: E402
import doc_pages  # noqa: E402
import embeddings  # noqa: E402
import machine.main as machine_main  # noqa: E402
import passages  # noqa: E402
from machine.app import obsidian  # noqa: E402
from machine.app.graph_actions import related_query  # noqa: E402

spec = importlib.util.spec_from_file_location('doc_passages_corpus', HERE / 'corpus.py')
corpus = importlib.util.module_from_spec(spec)
spec.loader.exec_module(corpus)

ACCOUNT = 'work'
AT = '2026-12-01T10:00:00+00:00'
EXCERPT = 300  # a found part's line around the asked words: four lines fit PREP_NOTES_CHARS, about as long as the current ones


def events_of(docs):
    out = []
    for d in docs:
        if d['kind'] == 'docs.page':
            text = d['text'].replace('\f', '\n\n') if d['form'] == 'pdf' else d['text']
            blocks = (passages.text_blocks(d['text']) if d['form'] == 'pdf' else passages.csv_blocks(d['text']) if d['form'] == 'sheet'
                      else None)
            out.append(doc_pages.page({'id': ACCOUNT}, 'google', d['id'], d['title'], AT, text, f"https://docs.example/{d['id']}", True,
                                      blocks=blocks, form=d['form'] if d['form'] in ('pdf', 'sheet') else None))
        else:
            out.append({'account_id': ACCOUNT, 'source_id': f"{d['kind']}:{d['id']}", 'kind': d['kind'], 'occurred_at': AT,
                        'title': d['title'], 'body': d['text'], 'metadata': {}, 'deleted': False, 'reviewed': True})
    return out


def seed(folder, settings):
    store = machine_main.Store(Path(folder) / 'events.sqlite')
    docs, cases = corpus.build()
    started = time.perf_counter()
    store.commit_page(ACCOUNT, {}, events_of(docs))
    indexed = time.perf_counter() - started
    with store.connect() as db:
        ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        stats = {'documents': len(docs), 'passages': passages.count(db), 'commit_seconds': round(indexed, 2),
                 'passage_bytes': db.execute('SELECT coalesce(sum(length(head)+length(spot)+length(text)+length(hwords)+length(words)),0) FROM doc_passages').fetchone()[0]}
    if settings:  # every document's vector and, for a long one, its later passages' vectors, as the embedding worker makes them
        while embeddings.embed_pending(store.connect, settings, limit=16):
            pass
        while embeddings.passage_pass(store.connect, settings)[1]:
            pass
    by_doc = {}
    for d in docs:
        sid = f"page:{d['id']}" if d['kind'] == 'docs.page' else f"{d['kind']}:{d['id']}"
        by_doc[d['id']] = ids[sid]
    return store, cases, by_doc, stats


def rows_by_id(db, ids):
    if not ids:
        return {}
    marks = ','.join('?' * len(ids))
    out = {}
    for r in db.execute(f'SELECT id,kind,title,body,metadata,occurred_at FROM events WHERE id IN ({marks})', list(ids)):
        r = dict(r)
        r['metadata'] = json.loads(r['metadata']) if isinstance(r['metadata'], str) else (r['metadata'] or {})
        out[r['id']] = r
    return out


def current(store, settings, query):
    """note_lines as it is: App.related's documents (meaning and words fused when embeddings are on, else words), each
    a line with the start of its text."""
    if settings:
        found = [(h[0], h[1]) for h in embeddings.related(store.connect, settings, [ACCOUNT], (), query, obsidian.PREP_NOTES * 3)]
    else:
        with store.connect() as db:
            found = [(i, None) for i in embeddings.fts_ids(db, [ACCOUNT], query, obsidian.PREP_NOTES * 3)]
    with store.connect() as db:
        rows = rows_by_id(db, [i for i, _ in found])
    lines, size, docs = [], 0, []
    for i, _ in found:
        r = rows.get(i)
        if not r:
            continue
        v = obsidian.note_view(r, obsidian.PREP_NOTE_CHARS, flat=True)
        line = f"- note {i} · {v['name']} · changed {str(v['changed'])[:10]} · {v['text']}"
        if len(lines) >= obsidian.PREP_NOTES or size + len(line) > obsidian.PREP_NOTES_CHARS:
            break
        lines.append(line)
        docs.append(i)
        size += len(line) + 1
    return lines, docs


def new(store, settings, query):
    """The same block from passages: the best parts (at most two a document), each around the asked words and where it is."""
    near = None
    if settings:
        near = {h[0]: h[1] for h in embeddings.related(store.connect, settings, [ACCOUNT], (), query, obsidian.PREP_NOTES * 3)
                if h[1] is not None}
    with store.connect() as db:
        found = passages.search(db, [ACCOUNT], query, obsidian.PREP_NOTES * 2, near=near)
    def line_of(p):
        where = passages.where(p['ref'])
        mark = lambda text: ai_access.untrusted(text, obsidian.NOTE_KINDS.get(p['kind'], 'obsidian'))  # noqa: E731 - as note_view marks
        return (f"- note {p['event_id']} · {mark(p['title'][:300])}" + (f" · {where}" if where else '')
                + f" · {mark(passages.excerpt(p['text'], query, EXCERPT))}")
    lines = passages.fit(found[:obsidian.PREP_NOTES], obsidian.PREP_NOTES_CHARS, line_of)
    docs = []
    for p in found[:len(lines)]:
        if p['event_id'] not in docs:
            docs.append(p['event_id'])
    return lines, docs, found[:len(lines)]


def placed(case, found, gold):
    """The part that holds the answer names its place: its section, page or the range around its row."""
    for p in found:
        if p['event_id'] != gold or case['answer'] not in ' '.join(p['text'].split()):
            continue
        ref, place = p['ref'], case['place']
        if place is None:
            return True
        if isinstance(place, int) and ref.get('page'):
            return ref['page'] == place
        if isinstance(place, int) and ref.get('range'):
            span = ref['range'].split('!')[-1]
            first, last = (int(''.join(c for c in x if c.isdigit())) for x in span.split(':'))
            return first <= place <= last
        return str(place) in str(ref.get('section') or '')
    return False


def run(args):
    settings = {'url': args.embeddings, 'model': args.model, 'dims': 256} if args.embeddings else None
    with tempfile.TemporaryDirectory() as folder:
        store, cases, by_doc, stats = seed(folder, settings)
        cases = [c for c in cases if args.split in ('all', c['split'])]
        out = {'split': args.split, 'embeddings': bool(settings), 'index': stats, 'cases': len(cases), 'arms': {}}
        for arm in ('current', 'passages'):
            rows, times = [], []
            for c in cases:
                query = related_query(c['query'])
                gold = by_doc[c['doc']]
                started = time.perf_counter()
                if arm == 'current':
                    lines, docs = current(store, settings, query)
                    found = []
                else:
                    lines, docs, found = new(store, settings, query)
                times.append((time.perf_counter() - started) * 1000)
                block = '\n'.join(lines)
                rows.append({'id': c['id'], 'answer': c['answer'] in block, 'doc': gold in docs[:obsidian.PREP_NOTES],
                             'place': placed(c, found, gold) if arm == 'passages' else None, 'chars': len(block)})
            n = len(rows)
            out['arms'][arm] = {
                'answer_in_block': round(sum(r['answer'] for r in rows) / n, 3),
                'doc_in_first_4': round(sum(r['doc'] for r in rows) / n, 3),
                'place_named': round(sum(bool(r['place']) for r in rows) / n, 3) if arm == 'passages' else None,
                'block_chars_mean': round(statistics.mean(r['chars'] for r in rows)),
                'block_tokens_mean': round(statistics.mean(r['chars'] for r in rows) / 4),
                'search_ms_median': round(statistics.median(times), 1), 'search_ms_p95': round(sorted(times)[int(0.95 * (n - 1))], 1),
                'missed': [r['id'] for r in rows if not r['answer']],
            }
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--embeddings', default='')
    parser.add_argument('--model', default='embeddinggemma-300m')
    parser.add_argument('--split', default='heldout', choices=('dev', 'heldout', 'all'))
    parser.add_argument('--out', default='')
    args = parser.parse_args()
    result = run(args)
    text = json.dumps(result, indent=2)
    if args.out:
        Path(args.out).write_text(text + '\n')
    print(text)


if __name__ == '__main__':
    main()
