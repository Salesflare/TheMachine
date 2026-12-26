"""Email files as knowledge, before and after (README.md has the set and the bar).

    python3 evals/attachment-passages/run.py [--split heldout] [--out FILE]

No model call. A throwaway store gets the corpus' emails (a Work Gmail behind a made-up mailbox), then each question
goes through the three shipped paths a model reads from: a to-do's preparation (attachment_passages.prep_lines), Ask
(ask_memory.documents) and a connected AI's search_messages (its files). Before: the same paths with the files not
read (as main has it: a file is only reached when the model opens one email's file by name). After: once the
background steps (attachment_passages.step) read the files. Scored per question: the answer in what the model gets,
the right file and place named, its size (tokens: characters / 4), and next to it what opening the whole file would
cost. Also the reading time per MB, per format and for the whole background run."""
import argparse
import base64
import importlib.util
import json
import statistics
import sys
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from machine.search import attachment_passages as ap  # noqa: E402
import machine.main as machine_main  # noqa: E402
from machine.search import passages  # noqa: E402
from machine import timeutil  # noqa: E402
from machine.app import ask_memory  # noqa: E402

spec = importlib.util.spec_from_file_location('attachment_passages_corpus', HERE / 'corpus.py')
corpus = importlib.util.module_from_spec(spec)
spec.loader.exec_module(corpus)

ACCOUNT = {'id': 'mail', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@acme.example', 'boundary': 'work:acme'}
CONNECTION = {'id': 'eval', 'area': 'work', 'level': 'read', 'messages': True}


class Mailbox:
    """The corpus' emails behind gog_read, as Gmail answers messages.get and attachments.get."""

    def __init__(self, emails):
        self.messages, self.files = {}, {}
        for e in emails:
            parts = [{'partId': '0', 'mimeType': 'text/plain', 'filename': '', 'body': {'size': len(e['body'])}}]
            for n, (name, mime, data) in enumerate(e['files'], 1):
                key = f"{e['id']}/{n}"
                self.files[key] = data
                parts.append({'partId': str(n), 'mimeType': mime, 'filename': name, 'body': {'size': len(data), 'attachmentId': key}})
            self.messages[e['id']] = {'id': e['id'], 'payload': {'partId': '', 'mimeType': 'multipart/mixed', 'parts': parts}}

    def __call__(self, config, account, service, version, method, params, scope):
        if method == 'gmail.users.getProfile':
            return {'emailAddress': account['email'], 'historyId': '1'}
        if method == 'gmail.users.messages.get':
            return self.messages[params['id']]
        return {'data': base64.urlsafe_b64encode(self.files[params['id']]).decode()}


def seed(folder, emails):
    store = machine_main.Store(Path(folder) / 'events.sqlite')
    app = object.__new__(machine_main.App)
    app.config, app.store = {'accounts': [dict(ACCOUNT)]}, store
    store.commit_page('mail', {}, [{'account_id': 'mail', 'source_id': e['id'], 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                    'title': e['subject'], 'body': e['body'], 'deleted': False, 'reviewed': True,
                                    'metadata': {'from': 'Sam <sam@vendor.example>', 'thread_id': e['id'],
                                                 'attachments': [{'name': n, 'type': m} for n, m, _ in e['files']]}} for e in emails])
    with store.connect() as db:
        ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
    return app, ids


def index(app, emails):
    """Runs the background steps to the end: (seconds, steps, files downloaded)."""
    box = Mailbox(emails)
    reads = []
    counted = lambda *a: reads.append(a[4]) or box(*a)  # noqa: E731
    started, steps = time.perf_counter(), 0
    with patch('machine.sources.reading.gog_read', counted), patch('machine.sources.gmail.gog_read', counted):
        while ap.step(app, seconds=60):
            steps += 1
    return time.perf_counter() - started, steps, reads.count('gmail.users.messages.attachments.get')


def paths(app, ids, question):
    """(path, text the model gets, event ids it names) for the three shipped paths."""
    title = question
    app.store.commit_page('mail', {}, [{'account_id': 'mail', 'source_id': f'q:{title}', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                        'title': title, 'body': '', 'metadata': {}, 'deleted': False, 'reviewed': True}])
    with app.store.connect() as db:
        mail = db.execute('SELECT id FROM events WHERE source_id=?', (f'q:{title}',)).fetchone()[0]
    card = app.store.suggest(f'eval:{title}', title, 'Body', [mail])
    prep = ap.prep_lines(app, card['id'])
    prep_ids = [int(line.split(' ', 3)[2]) for line in prep.split('\n') if line.startswith('- email ')]
    about = {'question': question, 'accounts': ['mail'], 'subjects': [], 'days': None, 'keep': lambda rows: rows}
    block = ask_memory.documents(app, about, ask_memory.MEMORY_CHARS - len(ask_memory.INTRO))
    files, _ = app.ai_email_files(CONNECTION, 'work', question)
    return [('prep', prep, prep_ids), ('ask', str(block), [e['id'] for e in block.entries]),
            ('ai', json.dumps(files, ensure_ascii=False), [f['message'] for f in files])]


def placed(case, text):
    place = case['place']
    if isinstance(place, int) and case['file'].endswith('.pdf'):
        return f'p. {place}' in text
    if case['file'].endswith('.pptx'):
        return f'slide {place}' in text
    if case['file'].endswith('.xlsx'):
        import re
        return any(int(a) <= place <= int(b) for a, b in re.findall(r'Prices!A(\d+):[A-Z]+(\d+)', text))
    return str(place) in text


def score(app, ids, cases):
    out = {}
    for c in cases:
        carriers = {ids[f'm-{c["file"]}'], ids.get(f'fwd-{c["file"]}')}
        for path, text, named in paths(app, ids, c['question']):
            plain = text.replace(' ', ' ')
            out.setdefault(path, []).append({'answer': c['answer'] in plain, 'email': bool(carriers & set(named)),
                                             'place': c['file'] in plain and placed(c, plain), 'chars': len(text)})
    return {path: {'answer': f"{sum(r['answer'] for r in rows)}/{len(rows)}", 'email': f"{sum(r['email'] for r in rows)}/{len(rows)}",
                   'place': f"{sum(r['place'] for r in rows)}/{len(rows)}", 'tokens_mean': round(statistics.mean(r['chars'] for r in rows) / 4)}
            for path, rows in out.items()}


def reading(emails):
    """Reading time per MB for each format, the reader alone (attachment_passages.file_blocks then passages.split)."""
    out = {}
    seen = set()
    for e in emails:
        for name, _, data in e['files']:
            if name in seen:
                continue
            seen.add(name)
            kind = ap.type_of(name)
            started = time.perf_counter()
            for _ in range(3):
                parts = passages.split(ap.file_blocks(name, data))
            seconds = (time.perf_counter() - started) / 3
            row = out.setdefault(kind, {'files': 0, 'bytes': 0, 'seconds': 0.0, 'parts': 0, 'chars': 0})
            row['files'] += 1
            row['bytes'] += len(data)
            row['seconds'] += seconds
            row['parts'] += len(parts)
            row['chars'] += sum(len(p['text']) for p in parts)
    return {k: {'files': v['files'], 'kb': round(v['bytes'] / 1024), 'ms_per_mb': round(v['seconds'] * 1000 / (v['bytes'] / 1_000_000)),
                'parts': v['parts'], 'text_kb': round(v['chars'] / 1024)} for k, v in sorted(out.items())}


def large():
    """Larger files, as a low-powered Machine meets them: the time and peak memory of reading one (its caps stop the
    reader early), per MB of the file."""
    import random
    import tracemalloc
    rng = random.Random(corpus.SEED)
    words = corpus.FILLER
    files = {
        'big.xlsx': corpus.office_fixtures.workbook({'Data': [['Id', 'Name', 'Region', 'Amount', 'Note']] + [
            [i, f'Customer {i}', rng.choice(words), rng.randrange(10, 9999), ' '.join(rng.choice(words) for _ in range(8))] for i in range(40_000)]}),
        'big.pdf': corpus._pdf([[' '.join(rng.choice(words) for _ in range(14)) for _ in range(45)] for _ in range(150)]),
        'big.pptx': corpus.office_fixtures.deck([[f'Slide {s}'] + [' '.join(rng.choice(words) for _ in range(14)) for _ in range(12)] for s in range(150)]),
        'big.docx': corpus.office_fixtures.word([('', ' '.join(rng.choice(words) for _ in range(60))) for _ in range(4000)]),
    }
    out = {}
    for name, data in files.items():
        tracemalloc.start()
        started = time.perf_counter()
        parts = passages.split(ap.file_blocks(name, data))
        seconds = time.perf_counter() - started
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        out[name] = {'mb': round(len(data) / 1_000_000, 2), 'ms': round(seconds * 1000), 'ms_per_mb': round(seconds * 1000 / (len(data) / 1_000_000)),
                     'peak_mb': round(peak / 1_000_000, 1), 'parts': len(parts), 'text_kb': round(sum(len(p['text']) for p in parts) / 1024)}
    return out


def whole_file_tokens(emails, cases):
    """What opening the whole file costs a model (its text, as mail_attachment returns it, up to FILE_CHARS)."""
    sizes = {}
    for e in emails:
        for name, _, data in e['files']:
            sizes[name] = sum(len(b['text']) for b in ap.file_blocks(name, data))
    return round(statistics.mean(sizes[c['file']] for c in cases) / 4)


def run(args):
    emails, cases = corpus.build()
    cases = [c for c in cases if args.split in ('all', c['split'])]
    with tempfile.TemporaryDirectory() as folder:
        app, ids = seed(folder, emails)
        before = score(app, ids, cases)
        seconds, steps, downloads = index(app, emails)
        mb = sum(len(d) for e in emails for _, _, d in e['files']) / 1_000_000
        with app.store.connect() as db:
            held = db.execute('SELECT count(*) FROM attachment_files WHERE held=1').fetchone()[0]
            stored = db.execute('SELECT count(*), coalesce(sum(length(head)+length(spot)+length(text)+length(hwords)+length(words)),0) FROM doc_passages').fetchone()
        after = score(app, ids, cases)
    files = sum(len(e['files']) for e in emails)
    return {'split': args.split, 'questions': len(cases), 'emails': len(emails), 'files': files,
            'before': before, 'after': after, 'whole_file_tokens_mean': whole_file_tokens(emails, cases),
            'indexing': {'mb': round(mb, 2), 'seconds': round(seconds, 2), 'ms_per_mb': round(seconds * 1000 / mb), 'steps': steps,
                         'files_downloaded': downloads, 'files_held': held, 'parts': stored[0], 'index_kb': round(stored[1] / 1024)},
            'reading': reading(emails), 'large': large()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--split', default='heldout', choices=['dev', 'heldout', 'all'])
    parser.add_argument('--out')
    args = parser.parse_args()
    result = run(args)
    text = json.dumps(result, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + '\n')


if __name__ == '__main__':
    main()
