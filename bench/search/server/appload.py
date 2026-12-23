"""The app's own pages while the first fill runs, at different rests between batches. python appfill.py FOLDER PROGRAM MODEL SECONDS LABEL
Put next to app_profile.py. The fill runs in the app's process, as embedding_worker does."""
import json, os, sys, threading, time
folder, program, model, seconds, label = sys.argv[1:]
import app_profile as ap
from machine.search import embeddings as e
S = {'program': program, 'file': model, 'model': 'g', 'dims': 256}
app = ap.app_of(folder)
with app.store.connect() as db:
    e.ensure(db); accounts = [r[0] for r in db.execute('SELECT DISTINCT account_id FROM events')]
asks = [q['text'] for q in map(json.loads, open('/root/set/questions.jsonl')) if q['kind'] == 'ask' and q['split'] == 'dev']
word = ap.data.Text(7).words[300]
pages = tuple(p + word if p.endswith('q=') else p for p in ap.PAGES)
def builds(stop, count):
    import graph
    while not stop.is_set():
        try: app.graph_build(apart=True, lock_last=False); count[0] += 1
        except graph.Outdated: pass
STAMP = [0]
def imports(stop, count):  # 100 mails every 2 seconds, through the app's own way in
    while not stop.is_set():
        STAMP[0] += 1; ap.mails(app, 100, STAMP[0]); count[0] += 100; stop.wait(2)
WAYS = {'quiet': (None, 0), 'quiet, fill': (None, 1), 'Graph builds': (builds, 0), 'Graph builds, fill': (builds, 1), 'mail import': (imports, 0), 'mail import, fill': (imports, 1)}
out = {}
with ap.serving(app) as ask:
    for p in pages: ask(p)
    e.related(app.store.connect, S, accounts, query=asks[0], timeout=60)
    for again in range(2):
        for way, (beside, rest) in (list(WAYS.items()) if not again else list(WAYS.items())[::-1]):
            stop, done = threading.Event(), [0]
            def fill():
                with e.background():
                    while not stop.is_set():
                        t = time.monotonic(); done[0] += e.embed_pending(app.store.connect, S, 8, history=True)
            t = threading.Thread(target=fill) if rest else None
            if t: t.start()
            count = [0]; b = threading.Thread(target=beside, args=(stop, count)) if beside else None
            if b: b.start()
            began, took, n = time.monotonic(), out.setdefault(way, {'pages': {}, 'done': 0, 'seconds': 0}), 0
            while time.monotonic() - began < float(seconds):
                for p in pages:
                    at = time.monotonic(); code, _ = ask(p); assert code == 200, (p, code)
                    took['pages'].setdefault(p.split('?')[0] if 'q=' not in p else 'words', []).append(time.monotonic() - at)
                at = time.monotonic(); e.related(app.store.connect, S, accounts, query=asks[n % len(asks)], timeout=60); n += 1
                took['pages'].setdefault('meaning', []).append(time.monotonic() - at)
                time.sleep(.5)
            took['seconds'] += time.monotonic() - began
            stop.set()
            if t: t.join()
            if b: b.join()
            took['beside'] = took.get('beside', 0) + count[0]
            took['done'] += done[0]
    for way, x in out.items():
        rate = x['done'] / x['seconds']
        print(json.dumps({'beside': label, 'way': way, 'builds_or_mails': x.get('beside'), 'per_second': round(rate, 2), 'days_per_100k': round(1e5 / rate / 86400, 1) if rate else None,
                          'pages': {p: {k: v for k, v in ap.spread(xs).items() if k in ('n', 'p50', 'p95')} for p, xs in x['pages'].items()}}), flush=True)
    os._exit(0)
