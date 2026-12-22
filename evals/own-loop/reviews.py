"""The signal review in our own engine next to OpenClaw, on the frozen made-up mail of evals/review-batch, through the app's own step
(App.review_step and preparation_gateway), so only what runs the AI differs. REVIEWS.md has the pass marks.

    python3 evals/own-loop/reviews.py --arm own|openclaw --kind agent|batched --relay http://127.0.0.1:18080 --home DIR --openclaw DIR --out FILE
    python3 evals/own-loop/reviews.py --compare OWN.json OPENCLAW.json

- agent: a review with lookups, as a run with tools. OpenClaw's has every tool our plugin lets a review have, as on a hosted Machine.
- batched: a review as one-shot calls, which most reviews are.
Under a faked clock (Friday 2026-11-20, 09:00 in Ghent), the day of the made-up mail."""
import argparse
import importlib.util
import json
import os
import random
import signal
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


rb = load('review_batch_run', HERE.parent / 'review-batch/run.py')
SLACK = {'missed': 3, 'wrong': 3, 'promises_missed': 2}  # more than OpenClaw's, over three rounds of the 60 items (REVIEWS.md)


def one(A, run, a, machine, work, service, again):
    with tempfile.TemporaryDirectory(dir=work) as folder:
        app, ids, cards = rb.seed(A, machine, folder, batch=a.kind == 'batched', owner_md=True)
        (work / 'workspace' / 'USER.md').write_text((Path(folder) / 'USER.md').read_text())
        app.config.update(openclaw_workspace=str(work / 'workspace'), own_loop=a.arm == 'own', openclaw_config=str(work / '.openclaw/openclaw.json'), engine=a.engine,
                          openclaw_package_dir=a.openclaw, node=a.node, port=service.port, credentials={'api-token': str(work / 'api-token')}, app_dir=str(run.ROOT))
        app.status_helper = a.arm == 'openclaw'
        (work / 'config.json').write_text(json.dumps(app.config))
        log = rb.Log(app)
        service.app = app
        run.post(a.relay + '/label', {'label': f"{a.arm}:{a.kind}:{machine['machine']}:{again}"})
        begun, said = time.monotonic(), None
        while time.monotonic() - begun < 1500 and said not in ('ok', 'error', 'lost', 'timed_out', 'aborted'):
            said = app.review_step(app.preparation_gateway)
            time.sleep(0.1)
        seconds = time.monotonic() - begun
        with app.store.connect() as db:
            left = db.execute('SELECT count(*) FROM events WHERE analyzed_version<version').fetchone()[0]
            rows = {r['id']: dict(r) for r in db.execute('SELECT * FROM suggestions')}
        got = {'calls': log.calls, 'ids': ids, 'cards': cards, 'seconds': seconds, 'left': left, 'rows': rows}
        seen = rb.outcomes(machine, got)
        items = []
        for item in machine['items']:
            s, want = seen[item['id']], item['outcome']
            right = s['did'] == want and (want in ('todo', 'none') or s['card'] == item.get('card'))
            needs = rb.DIRECTIONS.get(item.get('promise'))
            items.append({'item': item['id'], 'want': want, 'got': s['did'], 'right': right, 'missed': want != 'none' and s['did'] == 'none',
                          'wrong': s['did'] != 'none' and not right, 'promise_missed': bool(needs) and needs not in s['promises'], 'text': s['text']})
        return got, {'machine': machine['machine'], 'round': again, 'arm': a.arm, 'kind': a.kind, 'status': said, 'seconds': round(seconds, 1), 'left': left,
                     'actions': [c[0] for c in log.calls], 'refused': [f'{c[0]}: {c[3]}'[:200] for c in log.calls if c[3]], 'items': items}


def total(rows):
    items = [i for r in rows for i in r['items']]
    scores = [v for r in rows for v in r['useful'].values()]
    return {'reviews': len(rows), 'items': len(items), 'right': sum(i['right'] for i in items), 'missed': sum(i['missed'] for i in items), 'wrong': sum(i['wrong'] for i in items),
            'promises_missed': sum(i['promise_missed'] for i in items), 'useful': round(sum(scores) / max(1, len(scores)), 2), 'left': sum(r['left'] for r in rows),
            'not_ok': sum(r['status'] != 'ok' for r in rows), 'seconds': round(sum(r['seconds'] for r in rows) / max(1, len(rows)), 1)}


def compare(ours, theirs):
    ours, theirs = (json.loads(Path(f).read_text()) for f in (ours, theirs))
    both = {(r['machine'], r['round']) for r in ours} & {(r['machine'], r['round']) for r in theirs}
    a, b = (total([r for r in rows if (r['machine'], r['round']) in both]) for rows in (ours, theirs))
    share = a['items'] / 180
    for key in a:
        print(f'{key:16} ours {a[key]:>8}   OpenClaw {b[key]:>8}')
    failed = [k for k, more in SLACK.items() if a[k] - b[k] > max(1, more * share)] + ['useful'] * (a['useful'] < b['useful'] - 0.15) + ['left'] * (a['left'] > b['left']) \
        + ['not_ok'] * (a['not_ok'] > b['not_ok']) + ['seconds'] * (a['seconds'] > b['seconds'])
    print('quality and time:', 'passed' if not failed else 'FAILED on ' + ', '.join(failed), '(tokens: the relay\'s calls.jsonl, by label)')


def main():
    if '--compare' in sys.argv:
        return compare(*sys.argv[sys.argv.index('--compare') + 1:][:2])
    run = load('own_loop_run', HERE / 'run.py')  # sets HOME to --home before the app is imported
    p = argparse.ArgumentParser()
    p.add_argument('--arm', choices=('own', 'openclaw'), required=True)
    p.add_argument('--kind', choices=('agent', 'batched'), required=True)
    p.add_argument('--relay', required=True)
    p.add_argument('--home', required=True)
    p.add_argument('--openclaw', required=True)
    p.add_argument('--node', default='/usr/bin/node')
    p.add_argument('--engine', default='')
    p.add_argument('--port', type=int, default=18990)
    p.add_argument('--tools', default='full')
    p.add_argument('--model', default=run.MODEL)
    p.add_argument('--judge', default='gpt-6.1-sol')
    p.add_argument('--rounds', type=int, default=3)
    p.add_argument('--only', default='')
    p.add_argument('--reserve', type=float, default=0, help='what must be left under the relay\'s stop to begin a review')
    p.add_argument('--out', required=True)
    a = p.parse_args()
    if not rb.frozen_ok(rb.HERE / 'held-out'):
        sys.exit('held-out set differs from FROZEN')
    if os.environ.get('FAKETIME'):  # libfaketime 0.9.10 breaks Python's own sleep, not a wait
        time.sleep = lambda seconds: run.threading.Event().wait(seconds) and None
    run.MODEL, work = a.model, Path(a.home)
    (work / 'workspace').mkdir(parents=True, exist_ok=True)
    (work / 'api-token').write_text(run.TOKEN)
    os.environ.update(HOME=str(work), OPENCLAW_WORKSPACE=str(work / 'workspace'), ASSISTANT_CONFIG=str(work / 'config.json'), OPENCLAW_DISABLE_BONJOUR='1')
    run.openclaw_json(a, work)
    service = run.Service()
    (work / 'config.json').write_text(json.dumps({'port': service.port, 'credentials': {'api-token': str(work / 'api-token')}, 'app_dir': str(run.ROOT)}))
    A = rb.load_app()
    proc = run.gateway(a, work)[0] if a.arm == 'openclaw' else None
    out = Path(a.out)
    rows = json.loads(out.read_text()) if out.exists() else []
    done = {(r['machine'], r['round']) for r in rows}
    machines = [json.loads(f.read_text()) for f in sorted((rb.HERE / 'held-out').glob('*.json'))]
    turns = [(n, m) for n in range(a.rounds) for m in machines if not a.only or m['machine'] in a.only.split(',')]
    random.Random(7).shuffle(turns)
    try:
        for again, machine in turns:
            if (machine['machine'], again) in done:
                continue
            left = json.loads(urllib.request.urlopen(a.relay, timeout=20).read())
            if left['stopped'] or left['left'] < a.reserve:
                print('stopped before', machine['machine'], left, flush=True)
                break
            got, row = one(A, run, a, machine, work, service, again)
            run.post(a.relay + '/label', {'label': f"judge:{a.arm}:{a.kind}:{machine['machine']}:{again}"})
            row['useful'] = rb.judge(machine, got, a.relay + '/v1', 'made-up', a.judge, rb.Spend(10**9))
            rows.append(row)
            out.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
            print(machine['machine'], again, row['status'], f"{row['seconds']}s", f"right {sum(i['right'] for i in row['items'])}/{len(row['items'])}", 'left', row['left'], row['actions'], row['refused'], flush=True)
    finally:
        if proc:
            proc.send_signal(signal.SIGTERM)
            proc.wait(30)
    print(total(rows))


if __name__ == '__main__':
    main()
