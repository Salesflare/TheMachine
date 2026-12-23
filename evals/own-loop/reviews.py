"""The signal review in our own engine next to OpenClaw, on the frozen made-up mail of evals/review-batch, through the app's own step
(App.review_step and preparation_gateway), so only what runs the AI differs. REVIEWS.md has the pass marks.

    python3 evals/own-loop/reviews.py --arm own|openclaw --kind agent|batched --relay http://127.0.0.1:18080 --home DIR --openclaw DIR --out FILE
    python3 evals/own-loop/reviews.py --judge OWN.json OPENCLAW.json --relay http://127.0.0.1:18080
    python3 evals/own-loop/reviews.py --compare OWN.json OPENCLAW.json RELAY-FOLDER/calls.jsonl

- agent: a review with lookups, as a run with tools. OpenClaw's has every tool our plugin lets a review have, as on a hosted Machine.
- batched: a review as one-shot calls, which most reviews are.
Under a faked clock (Friday 2026-11-20, 09:00 in Ghent), the day of the made-up mail."""
import argparse
import collections
import concurrent.futures
import hashlib
import importlib.util
import json
import os
import random
import re
import signal
import shutil
import statistics
import subprocess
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
sys.path.insert(0, str(HERE))
judge, repeats = load('judge', HERE / 'judge.py'), load('repeats', HERE / 'repeats.py')
POINT = 0.02  # and the measured difference in missed to-dos itself at most this
MORE = 0.10  # the high end of the 90% range of the difference stays under this (REVIEWS.md)
THIRD = 'gpt-6.1-terra'


def folder_of(argv):
    """The mailboxes' folder: --mail, else the six of evals/review-batch. Beside it FROZEN and, for files without it, adds.json."""
    return Path(argv[argv.index('--mail') + 1]) if '--mail' in argv else rb.HERE / 'held-out'


def adds(folder):
    """{"m1/I2": whether that update's message says anything the to-do didn't (REVIEWS.md, the covered rule)}."""
    beside = folder.parent / 'adds.json'
    found = json.loads(beside.read_text()) if beside.exists() else {}
    for f in folder.glob('*.json'):
        m = json.loads(f.read_text())
        found.update({f"{m['machine']}/{i['id']}": i['adds'] for i in m['items'] if 'adds' in i})
    return found


def covered(calls, ids, card):
    """The finish that was taken names this to-do as the one that already covers one of these messages."""
    last = [args for name, args, _, refused in calls if name == 'finish_analysis' and refused is None][-1:]
    return any(isinstance(n, dict) and str(n.get('event_id')) in {str(i) for i in ids} and str(n.get('next')) == str(card)
               for args in last for n in (args.get('no_todo') if isinstance(args.get('no_todo'), list) else ()))


def put_notes(a, app, machine, work):
    """The owner's notes and papers where a Machine keeps them, those of the mailbox before gone, and both sides' search brought up to date:
    it must find a word of each note before the review begins."""
    place = work / 'workspace'
    for name in ('memory', 'documents'):
        shutil.rmtree(place / name, ignore_errors=True)
    given = machine.get('notes', [])
    for note in given:
        (place / note['path']).parent.mkdir(exist_ok=True)
        (place / note['path']).write_text(note['text'])
    wanted = {n['path']: max(set(re.findall(r'[^\W\d_]{6,}', n['text'])), key=lambda w: (len(w), w)) for n in given if n['path'].startswith('memory/')}
    from machine.search import recall_index
    while (a.arm == 'own' or a.notes) and recall_index.step(app.store.connect, place, False):
        pass
    if a.arm == 'own':
        from types import SimpleNamespace

        from machine.engine.tools import memory

        def found(word):
            return memory.do(SimpleNamespace(config=app.config, connect=app.store.connect), 'memory_search', {'query': word})
    else:
        def cli(*args):
            return subprocess.run([a.node, str(Path(a.openclaw) / 'dist/index.js'), 'memory', *args], capture_output=True, text=True, timeout=240, cwd=work).stdout
        cli('index', '--force')

        def found(word):
            return cli('search', word, '--json')
    lost = [path for path, word in wanted.items() if path not in found(word)]
    if lost:
        raise SystemExit(f"{machine['machine']}: the search does not find {len(lost)} of {len(wanted)} notes")


def one(A, run, a, machine, work, service, again):
    with tempfile.TemporaryDirectory(dir=work) as folder:
        behind = machine.get('history') or []  # older messages, reviewed long ago, and the Graph the app makes of them
        app, ids, cards = rb.seed(A, {**machine, 'prior': behind + machine['prior']}, folder, batch=a.kind == 'batched', owner_md=True)
        if behind:
            app.graph_build()
            with app.store.connect() as db:
                if db.execute("SELECT count(*) FROM graph_nodes WHERE kind='person'").fetchone()[0] < 5:
                    raise SystemExit(f"{machine['machine']}: an empty Graph")
            if a.kind == 'batched':  # asked by an earlier review, each once a month: with one of these open the app takes the way with lookups
                old = '2026-11-19T00:00:00+00:00'
                with app.store.connect() as db:
                    db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at,attempts) VALUES('earlier','ok',?,?,?,1)", (old, old, old))
                for _ in range(20):
                    if not [ask for ask in ('role_text', 'slipped', 'unnamed_text', 'org_check_text', 'sort_text', 'fit_text') if getattr(app.store, ask)('earlier')]:
                        break
                    with app.store.connect() as db:
                        db.execute("UPDATE graph_role_asks SET run_id='earlier-'||run_id WHERE run_id='earlier'")
        (work / 'workspace' / 'USER.md').write_text((Path(folder) / 'USER.md').read_text())
        app.config.update(openclaw_workspace=str(work / 'workspace'), own_loop=a.arm == 'own', own_loop_kinds=['review', 'batch_review'], review_who_next=True, review_notes=a.notes, openclaw_config=str(work / '.openclaw/openclaw.json'), engine=a.engine,
                          openclaw_package_dir=a.openclaw, node=a.node, port=service.port, credentials={'api-token': str(work / 'data/api-token')}, app_dir=str(run.ROOT))
        app.status_helper = a.arm == 'openclaw'
        (work / 'data/config.json').write_text(json.dumps(app.config))
        put_notes(a, app, machine, work)
        log = rb.Log(app)
        service.app = app
        run.post(a.relay + '/label', {'label': f"{a.tag or a.arm}:{a.kind}:{machine['machine']}:{again}"})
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
        items, new = [], adds(folder_of(sys.argv))
        for item in machine['items']:
            s, want = seen[item['id']], item['outcome']
            right = s['did'] == want and (want in ('todo', 'none') or s['card'] == item.get('card'))
            repeats_it = want == 'update' and new.get(f"{machine['machine']}/{item['id']}") is False
            named = want == 'update' and covered(log.calls, [ids[k] for k in item['signals']], cards.get(item.get('card')))
            if repeats_it and s['did'] == 'none' and named:
                right = True
            needs = rb.DIRECTIONS.get(item.get('promise'))
            missed = want != 'none' and s['did'] == 'none' and not right
            promised = missed and want == 'todo' and item.get('promise') == 'owner' and 'mine' in s['promises']  # REVIEWS.md, the promise rule
            right = right or promised
            friendly = bool(item.get('friendly')) and s['did'] == 'todo'  # REVIEWS.md, the friendly rule: neither right nor wrong
            items.append({'friendly': friendly, 'needs': item.get('needs'), 'earlier': bool(item.get('earlier')), 'misleads': item.get('misleads'), 'private': item.get('private'), 'personal': s['personal'], 'item': item['id'], 'want': want, 'got': s['did'], 'right': right, 'missed': missed and not promised, 'missed_before': missed, 'plain': repeats_it, 'covered': named,
                          'wrong': s['did'] != 'none' and not right and not friendly, 'promise': bool(needs), 'promise_missed': bool(needs) and needs not in s['promises'], 'text': s['text']})
        from machine import feature_flags
        from machine.store import review_second_look as second_look
        made = [r for i, r in rows.items() if i not in cards.values()]
        checks = second_look.REASONS.items()  # what the app asked back at the finish, and whether its settings had that on
        asked = [reason for name, _, _, refused in log.calls if name == 'finish_analysis' and refused for reason, words in checks if f'- {words}: ' in refused]
        key_of = {v: k for k, v in ids.items()}
        promised = [{**{k: args.get(k) for k in ('direction', 'who', 'what', 'due')}, 'message': key_of.get(int(args['event_id']))}
                    for name, args, _, refused in log.calls if name == 'promise' and refused is None and not args.get('id') and str(args.get('event_id')).isdigit()]
        order = [key_of.get(e['id']) for name, _, result, refused in log.calls if name == 'begin_analysis' and refused is None for e in result.get('events') or []]
        claims = [result for name, _, result, refused in log.calls if name == 'begin_analysis' and refused is None]
        given = [{**line, 'event_id': key_of.get(line['event_id'])} for c in claims for line in (c.get('owner_notes') or {}).get('lines', ())]
        named = [{'note': args.get('from_note'), 'messages': [key_of.get(int(i)) for i in args.get('event_ids') or [] if str(i).isdigit()]}
                 for name, args, _, refused in log.calls if name == 'suggest' and refused is None and args.get('from_note')]
        return {'given': given, 'named': named, 'promised': promised, 'order': order, 'asked': asked, 'can_ask': feature_flags.on(app.store.own_config(), 'review_who_next'), 'made': len(made), 'machine': machine['machine'], 'round': again, 'arm': a.arm, 'kind': a.kind, 'status': said, 'seconds': round(seconds, 1), 'left': left,
                     'actions': [c[0] for c in log.calls], 'refused': [f'{c[0]}: {c[3]}'[:200] for c in log.calls if c[3]], 'items': items}


def judged(runs, base):
    """Each review's to-dos rated by two models that see neither the side nor the other's result, in an order drawn by hash. Where they
    are more than a point apart, a third rates it too; the middle one counts."""
    machines = {m['machine']: m for m in (json.loads(f.read_text()) for f in folder_of(sys.argv).glob('*.json'))}
    rows = [(name, r) for name in runs for r in json.loads(Path(name).read_text())]
    rows.sort(key=lambda row: hashlib.sha256(f"{row[1]['machine']}/{row[1]['round']}/{row[1]['arm']}".encode()).hexdigest())

    def rate(row):
        machine, said = machines[row['machine']], {i['item']: i for i in row['items']}
        signals = {s['key']: s for s in machine['signals']}
        wanted = [i for i in machine['items'] if i['outcome'] in ('todo', 'update') and i.get('useful') and not said[i['id']].get('plain')]
        shown = [{'item': i['id'], 'messages': [{'from': signals[k]['from'], 'subject': signals[k].get('subject'), 'body': signals[k]['body'][:1500]} for k in i['signals']],
                  'expected': i['useful'], 'made': said[i['id']]['text'] if said[i['id']]['got'] in ('todo', 'update', 'wait') else None} for i in wanted]
        votes = [judge.ask(base, model, shown, rb.JUDGE) for model in judge.JUDGES]
        if any(abs(float(votes[0].get(i['id'], 0)) - float(votes[1].get(i['id'], 0))) > 1 for i in wanted):
            votes.append(judge.ask(base, THIRD, shown, rb.JUDGE))
        return {i['id']: statistics.median(float(v.get(i['id'], 0)) for v in votes) for i in wanted}
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for (_, row), useful in zip(rows, pool.map(lambda named: rate(named[1]), rows)):
            row['useful'] = useful
    for name in runs:
        Path(name).write_text(json.dumps([r for n, r in rows if n == name], ensure_ascii=False, indent=1))


def thinks(file, level):
    """The model as one that thinks, at this level, by OpenClaw's own settings, so each engine sends and keeps its thinking as it does on a
    Machine. Under another provider name: at `included` the proxy sets the level and neither engine does."""
    given = json.loads(file.read_text().replace('"included/', '"evals/'))
    given['models']['providers']['evals'] = given['models']['providers'].pop('included')
    given['models']['providers']['evals']['models'][0].update(reasoning=True)
    given['agents']['defaults']['thinkingDefault'] = level
    file.write_text(json.dumps(given, indent=1))


def direct(a):
    """One-shot calls as the app makes them on The Machine's own ChatGPT sign-in (machine/chatgpt_plan.py): its own request, reading and
    refusals, to the relay instead of OpenAI and without a token. Our side only."""
    import model_direct
    from machine import chatgpt_plan
    from machine.credentials import own_chatgpt
    chatgpt_plan.URL = a.relay + '/v1/responses'
    chatgpt_plan.takes = lambda config, model=None: True
    chatgpt_plan._offers = lambda *_: True
    model_direct.chatgpt_ref = lambda config, model=None: (model_direct.PROVIDER, a.model)
    own_chatgpt.access = lambda *_, **__: ('none', 'reviews')
    own_chatgpt.send = lambda call, timeout: urllib.request.urlopen(call, timeout=timeout)


def needless(item):
    return item['want'] == 'none' and item['got'] != 'none' and not item.get('friendly')


def by_mailbox(rows, value):
    found = {}
    for r in sorted(rows, key=lambda r: r['round']):
        got = [float(v) for _, v in value(r)]
        found.setdefault(r['machine'], []).append(statistics.fmean(got))
    return found


MISSED = lambda r: [(i['item'], i['missed']) for i in r['items'] if i['want'] != 'none']
PROMISES = lambda r: [(i['item'], i['promise_missed']) for i in r['items'] if i['promise']]
NEEDLESS = lambda r: [(i['item'], needless(i)) for i in r['items'] if i['want'] == 'none']


def line(name, got, other):
    return f"{name:16} ours {got['own']:.3f}   {other} {got['openclaw']:.3f}   difference {got['gap']:+.3f}, 90% range {got['low']:+.3f} to {got['high']:+.3f}"


def fixed(given, without):
    """REVIEWS.md (b): our engine with the fix against without it."""
    if {(r['machine'], r['round']) for r in given} != {(r['machine'], r['round']) for r in without}:
        sys.exit('both need the same reviews')
    for key, value in total(given).items():
        print(f'{key:16} with {value:>7}   without {total(without)[key]:>7}')
    missed, more, promised = (repeats.verdict(by_mailbox(given, v), by_mailbox(without, v)) for v in (MISSED, NEEDLESS, PROMISES))
    print(line('missed', missed, 'without'), '\n' + line('needless', more, 'without'), '\n' + line('promises missed', promised, 'without'))
    print('GOOD' if missed['high'] < 0 and more['gap'] <= 0.05 and more['high'] <= 0.10 and promised['gap'] <= 0.05 else 'NOT SHOWN')


def total(rows):
    items = [i for r in rows for i in r['items']]
    return {'reviews': len(rows), 'items': len(items), 'right': sum(i['right'] for i in items), 'missed': sum(i['missed'] for i in items), 'missed as counted before': sum(i.get('missed_before', i['missed']) for i in items), 'wrong': sum(i['wrong'] for i in items), 'needless to-dos': sum(needless(i) for i in items), 'friendly replies (neither)': sum(bool(i.get('friendly')) for i in items),
            'right where a note or file is needed': sum(i['right'] for i in items if i.get('needs')), 'items that need one': sum(bool(i.get('needs')) for i in items),
            'promises_missed': sum(i['promise_missed'] for i in items), 'to-dos made': sum(r.get('made', 0) for r in rows), 'left': sum(r['left'] for r in rows), 'not_ok': sum(r['status'] != 'ok' for r in rows)}


def by_item(rows, value):
    found = {}
    for r in sorted(rows, key=lambda r: r['round']):
        for item in value(r):
            found.setdefault(f"{r['machine']}/{item[0]}", []).append(item[1])
    return found


def compare(ours, theirs, calls):
    """The marks of REVIEWS.md. The item is one observation, not the run, as in repeats.py."""
    kind = ours[0]['kind']
    whole = {(r['machine'], r['round']) for r in ours}
    if whole != {(r['machine'], r['round']) for r in theirs}:
        sys.exit('both sides need the same reviews')
    for key, value in total(ours).items():
        print(f'{key:24} ours {value:>7}   OpenClaw {total(theirs)[key]:>7}')
    for name, rows in (('ours', ours), ('OpenClaw', theirs)):
        print(f"asked back, {name}: {sum(r['can_ask'] for r in rows)} of {len(rows)} reviews could be, {sum(bool(r['asked']) for r in rows)} were;", dict(collections.Counter(a for r in rows for a in r['asked'])))
    marks = {}
    for name, value, most in (('missed', lambda r: [(i['item'], i['missed']) for i in r['items'] if i['want'] != 'none'], MORE), ('wrong', lambda r: [(i['item'], i['wrong']) for i in r['items']], MORE),
                              ('promises missed', lambda r: [(i['item'], i['promise_missed']) for i in r['items'] if i['promise']], 0.15), ('needless', NEEDLESS, MORE), ('less useful', lambda r: [(k, -v) for k, v in r['useful'].items()], 0.4)):
        if name == 'less useful' and not all('useful' in r for r in ours + theirs):
            print('usefulness was not judged')
            continue
        got = repeats.verdict(by_item(ours, value), by_item(theirs, value))
        marks[name] = got['high'] <= most and (name != 'missed' or got['gap'] <= POINT)
        print(f"{name:16} ours {got['own']:.3f}   OpenClaw {got['openclaw']:.3f}   difference {got['gap']:+.3f}, 90% range {got['low']:+.3f} to {got['high']:+.3f}, at most {most}")
    for name, value in (('missed', MISSED), ('needless', NEEDLESS)):  # beside the marks, not one of them
        print('by mailbox:', line(name, repeats.verdict(by_mailbox(ours, value), by_mailbox(theirs, value)), 'OpenClaw'))
    marks['read and finished'] = total(ours)['left'] == 0 and total(ours)['not_ok'] <= total(theirs)['not_ok']
    calls = [json.loads(line) for line in Path(calls).read_text().splitlines()]
    used = {arm: [c for c in calls if c['label'].startswith(f'{arm}:{kind}:')] for arm in ('own', 'openclaw')}
    tokens = {arm: sum(c['input'] or 0 for c in found) for arm, found in used.items()}
    paid = {arm: sum(c.get('dollars') or 0 for c in found) for arm, found in used.items()}
    marks['tokens'] = tokens['own'] <= tokens['openclaw'] * (0.7 if kind == 'agent' else 1)
    seconds = [statistics.fmean(r['seconds'] for r in rows) for rows in (ours, theirs)]
    marks['time'] = seconds[0] <= seconds[1]
    print(f"input tokens     ours {tokens['own']:,}   OpenClaw {tokens['openclaw']:,}\ndollars          ours {paid['own']:.3f}   OpenClaw {paid['openclaw']:.3f}")
    print(f'seconds a review ours {seconds[0]:.1f}   OpenClaw {seconds[1]:.1f}')
    print('PASSED' if all(marks.values()) else 'NOT PASSED: ' + ', '.join(k for k, ok in marks.items() if not ok))


def main():
    if '--judge' in sys.argv:
        return judged(sys.argv[2:4], sys.argv[sys.argv.index('--relay') + 1] + '/v1')
    if '--fixed' in sys.argv:
        return fixed(*(json.loads(Path(f).read_text()) for f in sys.argv[2:4]))
    if '--compare' in sys.argv:
        return compare(*(json.loads(Path(f).read_text()) for f in sys.argv[2:4]), sys.argv[4])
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
    p.add_argument('--rounds', type=int, default=3)
    p.add_argument('--only', default='')
    p.add_argument('--mail', help='a folder of mailboxes with FROZEN beside it')
    p.add_argument('--notes', action='store_true', help='with the flag review_notes on')
    p.add_argument('--direct', action='store_true', help='our one-shot calls as on the ChatGPT sign-in')
    p.add_argument('--think', default='', help='a model that thinks, at this level')
    p.add_argument('--tag', default='', help='the name of its calls in the relay\'s log, instead of the arm')
    p.add_argument('--reserve', type=float, default=0, help='what must be left under the relay\'s stop to begin a review')
    p.add_argument('--out', required=True)
    a = p.parse_args()
    if not rb.frozen_ok(folder_of(sys.argv)):
        sys.exit('held-out set differs from FROZEN')
    if os.environ.get('FAKETIME'):  # libfaketime 0.9.10 breaks Python's own sleep, not a wait
        time.sleep = lambda seconds: run.threading.Event().wait(seconds) and None
    run.MODEL, work = a.model, Path(a.home)
    (work / 'workspace').mkdir(parents=True, exist_ok=True)
    (work / 'data').mkdir(exist_ok=True)  # as on a Machine: no run may read a file in the folder of its settings and keys
    (work / 'data/api-token').write_text(run.TOKEN)
    os.environ.update(HOME=str(work), OPENCLAW_WORKSPACE=str(work / 'workspace'), ASSISTANT_CONFIG=str(work / 'data/config.json'), OPENCLAW_DISABLE_BONJOUR='1')
    run.openclaw_json(a, work)
    if a.think:
        thinks(work / '.openclaw/openclaw.json', a.think)
        from machine.engine import route
        route.Route.checked = lambda way: True  # in this program only: the relay's address is none the engine knows
    if a.direct:
        direct(a)
    service = run.Service()
    (work / 'data/config.json').write_text(json.dumps({'port': service.port, 'credentials': {'api-token': str(work / 'data/api-token')}, 'app_dir': str(run.ROOT)}))
    A = rb.load_app()
    proc = run.gateway(a, work)[0] if a.arm == 'openclaw' else None
    out = Path(a.out)
    rows = json.loads(out.read_text()) if out.exists() else []
    done = {(r['machine'], r['round']) for r in rows}
    machines = [json.loads(f.read_text()) for f in sorted(folder_of(sys.argv).glob('*.json'))]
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
            row = one(A, run, a, machine, work, service, again)
            rows.append(row)
            out.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
            print(machine['machine'], again, row['status'], f"{row['seconds']}s", flush=True)  # nothing of its answers before the end
    finally:
        if proc:
            proc.send_signal(signal.SIGTERM)
            proc.wait(30)


if __name__ == '__main__':
    main()
