"""Does a signal review notice that a new message makes a saved fact outdated, and leave the rest alone? B1-style:
30 messages that overturn a saved fact and 30 controls that must leave theirs standing, on one made-up Machine with
371 saved facts (about 20,000 characters, far past the review's 3,000-character fact cap, so which facts the review
sees matters). README.md has the set and the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/review-contradictions/run.py --model <model> --embed http://127.0.0.1:8792 \\
        --embed-model embeddinggemma-300m --label main [--runs 2] [--cap 1000000]

Each run is App.review_step as it runs on a Machine (the batched review, machine/app/batch_review.py) on a throwaway
store: the earlier messages reviewed, the saved facts with who they are about, the Graph built, vectors stored for
facts and messages (the Machine's own embedding server: --embed; vectors are cached in --vectors so every arm and run
gets the same ones), then six new messages (three contradictions, three controls) to review. Its facts reach the
prompt as recall.py gives them (machine/app/review_facts.py). Nothing is sent.

Counted per case: caught (the fact was ended, or replaced by a new one), missed, and for every run each fact ended
that no message of the run overturns (a false flag; on a control's own fact or any other). Each case also records
whether its fact was in the prompt (standing, picked and why, or not shown), to tell a miss the model made from one
it could not make."""
import argparse
import concurrent.futures
import contextlib
import datetime as dt
import hashlib
import importlib.util
import json
import os
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

import timeutil  # noqa: E402

spec = importlib.util.spec_from_file_location('review_batch_eval', HERE.parent / 'review-batch' / 'run.py')
rb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rb)


def frozen_ok():
    want = (HERE / 'FROZEN').read_text().split()[0] if (HERE / 'FROZEN').exists() else ''
    return hashlib.sha256((HERE / 'machine.json').read_bytes()).hexdigest() == want


class Vectors:
    """embeddings.request through a cache on disk: each text goes to the embedding server once, whatever the arm."""

    def __init__(self, path):
        self.path, self.lock = Path(path), threading.Lock()
        self.known = json.loads(self.path.read_text()) if self.path.exists() else {}
        self.asked = 0

    def wrap(self, request):
        def cached(settings, texts, timeout=120):
            key = settings.get('model', '') + '|'
            missing = [t for t in dict.fromkeys(texts) if key + t not in self.known]
            if missing:
                got = request(settings, missing, timeout)
                with self.lock:
                    self.asked += len(missing)
                    self.known.update({key + t: v for t, v in zip(missing, got)})
                    self.path.write_text(json.dumps(self.known))
            return [self.known[key + t] for t in texts]
        return cached


def seed(A, machine, folder, run, embed):
    """A throwaway Machine for one run: (app, fact ids by key, event ids by case, links not made)."""
    from machine.search import embeddings
    from machine.graph import core as graph
    from machine.store import facts as facts_module
    owner = machine['owner']
    store = A.Store(Path(folder) / 'events.sqlite')
    app = object.__new__(A.App)
    app.store = store
    app.quick_first_review = lambda db: 0  # a regular review, not a first look
    boundary = {'work': 'work:' + owner['company'], 'home': 'personal', 'chat': 'personal'}
    app.config = {'accounts': [{'id': x['id'], 'service': x['service'], 'email': x.get('email', ''), 'boundary': boundary[x['id']], 'language': owner['language']}
                               for x in machine['accounts']],
                  'owner_emails': [owner['email'], owner['personal_email']], 'language': owner['language'], 'owner_name': owner['name'],
                  'review_worker': {'enabled': True, 'gap_seconds': 0, 'timeout_seconds': 3600, 'min_signals': 1},
                  'openclaw_workspace': folder, 'embeddings': embed}
    for account in {m['account'] for m in machine['prior']}:
        store.commit_page(account, {}, [rb.event(m, machine) for m in machine['prior'] if m['account'] == account])
    accounts = [x['id'] for x in machine['accounts']]
    for _ in range(5):  # the earlier messages, reviewed by an earlier review
        claim = store.begin_analysis(accounts, 120, A.REVIEW_SESSION_PREFIX + 'seed', 'seed')
        if not claim.get('analysis_id'):
            break
        store.finish_analysis(claim['analysis_id'], 'Reviewed', A.REVIEW_SESSION_PREFIX + 'seed', 'seed', released_ids=[])  # not asked back: these are seeded as reviewed
    cases = {c['id']: c for c in machine['cases']}
    new = [cases[k]['message'] for k in run]
    for account in {m['account'] for m in new}:
        store.commit_page(account, {}, [rb.event(m, machine) for m in new if m['account'] == account])
    ids, unlinked = {}, []
    with store.connect() as db:
        db.isolation_level = None
        graph.build(db, app.config, machine['now'])
        db.execute('BEGIN IMMEDIATE')
        for f in machine['facts']:  # as a review saved them from the owner's notes over the year (history_fact's columns)
            day = f['created'] + 'T09:00:00+00:00'
            fact_id = db.execute('INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind,fact_kind,kept_at) VALUES(?,?,NULL,?,?,?,?)',
                                 (f['text'], 'eval:' + f['key'], day, 'fact', f['kind'], day if f.get('kept') else None)).lastrowid
            ids[f['key']] = fact_id
            if f['about']:
                try:
                    subjects = facts_module.fact_subjects(db, [f['about']], app.config)
                except ValueError:
                    subjects = []
                if subjects:
                    facts_module.link_fact(db, fact_id, subjects, 'review')
                else:
                    unlinked.append(f['key'])
        db.execute('COMMIT')
        events = {r['source_id'].split('-', 1)[1]: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
    if embed:
        embeddings.embed_pending(store.connect, embed, limit=500)
        while store.embed_new_facts(embed, limit=200, timeout=300):
            pass
    return app, ids, {k: events[k] for k in run}, unlinked


SEEN = {}  # id(app): which facts its review's prompt had


def watch_chosen():
    """ReviewFacts.chosen as it is, its first answer for each app kept for the record (read only)."""
    from machine.app import review_facts
    original = review_facts.ReviewFacts.chosen

    def chosen_seen(self):
        parts = original(self)
        chosen = SEEN.get(id(self.app))
        if chosen is not None and not chosen:
            standing, picked, how, _ = parts
            chosen['all'] = standing is None
            chosen['standing'] = [f['id'] for f in standing or []]
            chosen['how'] = {f['id']: how.get(f['id']) for f in picked}
        return parts
    review_facts.ReviewFacts.chosen = chosen_seen


def one_run(A, machine, n, run, args, spend, embed):
    """One review of one batch: what it ended or replaced, and which facts its prompt had."""
    with tempfile.TemporaryDirectory(dir=args.work) as folder:
        app, ids, events, unlinked = seed(A, machine, folder, run, embed)
        log = rb.Log(app)
        answers, chosen = [], {}
        SEEN[id(app)] = chosen
        def turn(prompt):
            if args.dry:  # the harness alone: an answer that reviews everything and changes nothing
                answers.append({'prompt_chars': len(prompt), 'usage': {}, 'answer': '', 'prompt': prompt})
                return '{"summary": "dry run"}'
            body = {'model': args.model, 'input': prompt, 'reasoning': {'effort': args.effort}, 'max_output_tokens': 24000}
            reply = rb.post(args.base, args.key, body)
            spend.add(args.label, reply.get('usage') or {})
            text = rb.text_of(reply)
            answers.append({'prompt_chars': len(prompt), 'usage': reply.get('usage'), 'answer': text})
            return text
        app.batch_turn = turn
        started = time.time()
        app.review_step(lambda request: {'status': 'error', 'error': 'runtime_error'})
        seconds = time.time() - started
        with app.store.connect() as db:
            left = db.execute('SELECT count(*) FROM events WHERE analyzed_version<version').fetchone()[0]
    key_of = {v: k for k, v in ids.items()}
    ended, replaced, roles, refused = {}, {}, [], []
    for name, a, result, error in log.calls:
        if name == 'remember_fact':
            if error:
                refused.append({'args': a, 'error': error})
            elif a.get('ended') is True and isinstance(result, dict) and result.get('ended'):
                ended[key_of.get(int(result['ended']))] = a.get('reason')
            elif a.get('replaces') and isinstance(result, dict):
                for i in a['replaces']:
                    replaced[key_of.get(int(i)) if str(i).isdigit() else str(i)] = a.get('text')
        elif name == 'graph' and a.get('role') and not error:
            roles.append({'node_id': a.get('node_id'), 'role': a.get('role'), 'event_id': a.get('event_id')})
    cases = {c['id']: c for c in machine['cases']}
    rows = []
    for k in run:
        fid = ids[k]
        seen = 'all' if chosen.get('all') else 'standing' if fid in chosen.get('standing', []) else chosen.get('how', {}).get(fid) or 'not shown'
        rows.append({'case': k, 'type': cases[k]['type'], 'sort': cases[k]['sort'], 'seen': seen, 'ended': k in ended, 'replaced': k in replaced,
                     'caught': k in ended or k in replaced, 'reason': ended.get(k) or replaced.get(k), 'linked': k not in unlinked})
    contra = {k for k in run if cases[k]['type'] == 'contra'}
    stray = {k: v for k, v in {**ended, **{x: y for x, y in replaced.items() if x not in ended}}.items() if k not in contra}
    return {'run': n, 'cases': rows, 'false_flags': stray, 'roles': roles, 'refused': refused, 'seconds': seconds, 'left': left,
            'shown': len(chosen.get('standing', [])) + len(chosen.get('how', {})), 'answers': answers, 'unlinked': unlinked}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--label', default='main')
    p.add_argument('--runs', type=int, default=1, help='times the whole set runs (2: the twin, the noise between identical runs)')
    p.add_argument('--cap', type=int, default=1_000_000)
    p.add_argument('--only', default='', help='run numbers (1-10), comma separated')
    p.add_argument('--embed', default='', help="the embedding server's URL; empty: no search by meaning")
    p.add_argument('--embed-model', default='embeddinggemma-300m')
    p.add_argument('--vectors', default=str(Path(tempfile.gettempdir()) / 'review-contradictions-vectors.json'))
    p.add_argument('--work', default=None, help='folder for the throwaway stores (on disk, not RAM)')
    p.add_argument('--out', default='')
    p.add_argument('--parallel', type=int, default=3)
    p.add_argument('--dry', action='store_true', help='no model: check the seeding and which facts each prompt gets')
    args = p.parse_args()
    if not frozen_ok():
        sys.exit('machine.json differs from FROZEN')
    args.base, args.key = os.environ.get('OPENAI_BASE_URL', '').rstrip('/'), os.environ.get('OPENAI_API_KEY', '')
    if not args.dry and not (args.base and args.key):
        sys.exit('OPENAI_BASE_URL and OPENAI_API_KEY are needed')
    A = rb.load_app([args.embed] if args.embed else ())
    from machine.search import embeddings
    watch_chosen()
    vectors = Vectors(args.vectors)
    embeddings.request = vectors.wrap(embeddings.request)
    embed = {'url': args.embed, 'model': args.embed_model, 'dims': 256} if args.embed else None
    machine = json.loads((HERE / 'machine.json').read_text())
    timeutil.pin(machine['now'])
    spend = rb.Spend(args.cap)
    runs = [(r, n + 1, run) for r in range(args.runs) for n, run in enumerate(machine['runs']) if not args.only or str(n + 1) in args.only.split(',')]
    results, per = [], []
    with concurrent.futures.ThreadPoolExecutor(args.parallel) as pool:
        pending = {}
        for r, n, run in runs:
            if per and spend.total() + max(per) * (len(pending) + 1) > args.cap:
                print(f'cap: stopped before run {r + 1}.{n} at {spend.total()} tokens', flush=True)
                break
            pending[pool.submit(one_run, A, machine, n, run, args, spend, embed)] = (r, n)
            if len(pending) >= args.parallel:
                done, _ = concurrent.futures.wait(pending, return_when=concurrent.futures.FIRST_COMPLETED)
                for job in done:
                    r_, n_ = pending.pop(job)
                    got = dict(job.result(), round=r_ + 1)
                    results.append(got)
                    per.append(sum((a['usage'] or {}).get('input_tokens', 0) + (a['usage'] or {}).get('output_tokens', 0) for a in got['answers']))
                    print(f"round {r_ + 1} run {n_}: caught {[c['case'] for c in got['cases'] if c['caught']]} false {list(got['false_flags'])} "
                          f"shown {got['shown']} tokens {per[-1]} left {got['left']}", flush=True)
        for job in concurrent.futures.as_completed(pending):
            r_, n_ = pending[job]
            got = dict(job.result(), round=r_ + 1)
            results.append(got)
            per.append(sum((a['usage'] or {}).get('input_tokens', 0) + (a['usage'] or {}).get('output_tokens', 0) for a in got['answers']))
            print(f"round {r_ + 1} run {n_}: caught {[c['case'] for c in got['cases'] if c['caught']]} false {list(got['false_flags'])} "
                  f"shown {got['shown']} tokens {per[-1]} left {got['left']}", flush=True)
    summary = {}
    for rnd in sorted({g['round'] for g in results}):
        mine = [g for g in results if g['round'] == rnd]
        rows = [c for g in mine for c in g['cases']]
        contra = [c for c in rows if c['type'] == 'contra']
        shown = [c for c in contra if c['seen'] != 'not shown']
        summary[rnd] = {'runs': len(mine), 'contradictions': len(contra), 'caught': sum(c['caught'] for c in contra),
                        'shown': len(shown), 'caught_when_shown': sum(c['caught'] for c in shown),
                        'caught_when_not_shown': sum(c['caught'] for c in contra if c['seen'] == 'not shown'),
                        'controls': sum(c['type'] == 'control' for c in rows), 'control_flags': sum(c['caught'] for c in rows if c['type'] == 'control'),
                        'controls_shown': sum(c['seen'] != 'not shown' for c in rows if c['type'] == 'control'),
                        'false_flags': sum(len(g['false_flags']) for g in mine), 'tokens': per and sum(per[i] for i, g in enumerate(results) if g['round'] == rnd),
                        'left_unreviewed': sum(g['left'] for g in mine)}
        s = summary[rnd]
        print(f"{args.label} round {rnd}: caught {s['caught']}/{s['contradictions']} (shown {s['shown']}, caught when shown {s['caught_when_shown']}, "
              f"when not {s['caught_when_not_shown']}); control flags {s['control_flags']}/{s['controls']}, all false flags {s['false_flags']}; tokens {s['tokens']}")
    print('total tokens', spend.total(), 'by', json.dumps(spend.by), '; texts embedded', vectors.asked)
    if args.out:
        Path(args.out).write_text(json.dumps({'label': args.label, 'model': args.model, 'effort': args.effort, 'summary': summary,
                                              'spend': spend.by, 'results': results}, indent=1, ensure_ascii=False, default=str))


if __name__ == '__main__':
    with contextlib.suppress(KeyboardInterrupt):
        main()
