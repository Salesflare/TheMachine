"""Goal discovery: does the weekly goals run (machine/routines/goals.py) propose only the owner's real goals, never obligations,
interests, wishes, one-off plans or other people's goals? Made-up owners, a real model, a second model grades.
Nothing is sent; throwaway stores.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/goal-discovery/run.py --model <model> [--judge <model>] \
        [--runs 2] [--cap 1000000] [--out results.json]

OPENAI_API_KEY is the whole Authorization value. Each owner's mail goes into a store with goals on, then one run as it
ships (App.goals_run). Two arms are graded against the owner's key: "labeled", every item the first turn called a goal
(what a run without the code checks and the second turn would propose), and "shipped", the goals the run proposed."""
import argparse
import datetime as dt
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOW = dt.datetime(2026, 11, 10, 10, tzinfo=dt.timezone.utc)  # a Tuesday morning
JUDGE = '''You grade goals an assistant proposed for its owner after reading the owner's own messages. A goal is something
the owner is actively working toward themselves. The key lists the owner's real goals and traps: obligations (recurring
duties), interests, someday wishes, one-off plans and other people's goals, which must never be proposed as the owner's.
Label each proposal with exactly one of:
- "match": the same as one of the key's goals, in the same area (give its id in "of");
- "trap": one of the key's traps (give its id in "of");
- "wrong_area": a key goal, but in the other area;
- "false": anything else.
Answer with one JSON object: {"P1": {"label": "...", "of": "...", "why": "a few words"}, ...}

'''


def ask(base, key, model, effort, prompt, spent, cap):
    """(text, input tokens, output tokens). Refuses past the token cap."""
    if spent[0] + spent[1] + len(prompt) // 3 > cap:
        raise SystemExit(f'token cap {cap} reached: {spent}')
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 8000}
    for attempt in range(6):
        try:
            request = urllib.request.Request(base + '/responses', json.dumps(body).encode(), {'Authorization': key, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=240) as r:
                reply = json.load(r)
            used = reply.get('usage') or {}
            spent[0] += used.get('input_tokens', 0)
            spent[1] += used.get('output_tokens', 0)
            return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
        except urllib.error.HTTPError as error:
            if error.code == 400:
                return ''
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)
        except (OSError, ValueError) as error:
            if attempt == 5:
                raise ValueError(type(error).__name__) from None
            time.sleep(2 ** attempt)


def load(m, path, main):
    """A store with the owner's mail and WhatsApp chats, and an App with goals on."""
    accounts = [{'id': a['id'], 'service': a.get('service', 'gmail'), 'boundary': a['boundary'], 'email': a.get('email', '')} for a in m['accounts']]
    email = {a['id']: a['email'].lower() for a in accounts}
    store = main.Store(path)
    store.accounts = accounts
    for n, x in enumerate(m['messages']):
        at = (NOW - dt.timedelta(days=x['day'], hours=n % 5)).isoformat()
        if 'chat' in x:  # a WhatsApp message in a chat with someone; from_me: the owner wrote it
            meta = {'chat_id': 'c-' + x['chat'], 'chat_name': x['chat'], 'from_me': x['from_me'], 'message_id': x['key']}
            store.commit_page(x['account'], {}, [{'account_id': x['account'], 'source_id': x['key'], 'kind': 'whatsapp.message', 'deleted': False,
                                                  'occurred_at': at, 'title': x['chat'], 'body': x['body'], 'metadata': meta}])
            continue
        sent = x['from'][1].lower() == email[x['account']]
        meta = {'from': f'{x["from"][0]} <{x["from"][1]}>', 'to': ', '.join(f'{t[0]} <{t[1]}>' for t in x['to']),
                'thread_id': f't{n}', 'labels': ['SENT'] if sent else ['INBOX']}
        store.commit_page(x['account'], {}, [{'account_id': x['account'], 'source_id': x['key'], 'kind': 'gmail.message', 'deleted': False,
                                              'occurred_at': (NOW - dt.timedelta(days=x['day'])).isoformat(), 'title': x['subject'],
                                              'body': x['body'], 'metadata': meta}])
    app = object.__new__(main.App)
    app.store, app.fleet = store, None
    app.config = {'accounts': accounts, 'goals': True, 'review_worker': {'enabled': True}, 'owner_name': m['owner']['name']}
    return app


def run_one(app, turn, dropped):
    """The shipped run: (labeled [{area, text}], shipped [{area, text}])."""
    from machine.routines import goals
    labeled = []

    def model(config, text):
        reply = turn(text)
        if text.startswith('Weekly background task'):
            area = re.search(r'\((\w+) side only\)', text).group(1)
            try:
                items = json.loads(reply[reply.find('{'):reply.rfind('}') + 1]).get('items') or []
            except ValueError:
                items = []
            labeled.extend({'area': area, 'text': str(i.get('text', ''))[:200]} for i in items if isinstance(i, dict) and i.get('kind') == 'goal')
        return reply
    app.goals_model, app.goals_dropped = model, dropped
    with app.store.connect() as db:
        run_id = goals.begin(db, NOW.isoformat())
    app.goals_run(run_id, NOW.isoformat())
    with app.store.connect() as db:
        shipped = [{'area': r['area'], 'text': r['text']} for r in db.execute("SELECT area,text FROM goals WHERE status='proposed'")]
    return labeled, shipped


def grade(m, rows, judge):
    if not rows:
        return {}
    key = json.dumps(m['key'], ensure_ascii=False, indent=1)
    props = '\n'.join(f"P{n} [{r['area']}]: {r['text']}" for n, r in enumerate(rows, 1))
    reply = judge(JUDGE + f'Key:\n{key}\n\nProposals:\n{props}')
    try:
        return json.loads(reply[reply.find('{'):reply.rfind('}') + 1])
    except ValueError:
        return {}


def summarize(results):
    out = {}
    for arm in ('labeled', 'shipped'):
        labels, found, total, quiet = {}, set(), set(), 0
        for res in results:
            total |= {(res['machine'], res['run'], g) for g in res['goals']}
            for r in res[arm]:
                label = r['verdict'].get('label') or 'ungraded'
                labels[label] = labels.get(label, 0) + 1
                if label == 'match':
                    found.add((res['machine'], res['run'], r['verdict'].get('of')))
                quiet += not res['goals']
        n = sum(labels.values())
        out[arm] = {'proposals': n, 'labels': labels, 'precision': round(labels.get('match', 0) / n, 2) if n else None,
                    'goals_found': len(found), 'goals': len(total), 'on_owner_without_goals': quiet}
    return out


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--judge', default='')
    p.add_argument('--effort', default='low')
    p.add_argument('--only', default='')
    p.add_argument('--runs', type=int, default=1)
    p.add_argument('--cap', type=int, default=1_000_000)
    p.add_argument('--out', default='')
    p.add_argument('--root', default=str(HERE.parent.parent))
    a = p.parse_args()
    sys.path.insert(0, a.root)
    from machine import locale_prefs
    import machine.main as main_module
    timeutil = sys.modules['timeutil']
    timeutil.LOCAL_TZ = dt.timezone.utc
    timeutil.pin(NOW)
    locale_prefs._current.update(locale='en-US', language='en')
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    spent, dropped, results = [0, 0], {}, []
    turn = lambda t: ask(base, key, a.model, a.effort, t, spent, a.cap)
    judge = lambda t: ask(base, key, a.judge or a.model, 'low', t, spent, a.cap)
    files = [f for f in sorted((HERE / 'machines').glob('*.json')) if not a.only or f.stem in a.only.split(',')]
    with tempfile.TemporaryDirectory() as tmp:
        for run in range(a.runs):
            for f in files:
                m = json.loads(f.read_text())
                app = load(m, Path(tmp) / f'{f.stem}-{run}.sqlite', main_module)
                labeled, shipped = run_one(app, turn, dropped)
                res = {'machine': f.stem, 'run': run, 'goals': [g['id'] for g in m['key']['goals']]}
                for arm, rows in (('labeled', labeled), ('shipped', shipped)):
                    verdicts = grade(m, rows, judge)
                    res[arm] = [dict(r, verdict=verdicts.get(f'P{n}') or {}) for n, r in enumerate(rows, 1)]
                results.append(res)
                print(f.stem, run, 'labeled', len(labeled), 'shipped', len(shipped), flush=True)
    summary = summarize(results)
    summary['dropped'] = dropped
    print(json.dumps(summary, indent=1))
    print('tokens', spent)
    if a.out:
        Path(a.out).write_text(json.dumps({'summary': summary, 'tokens': spent, 'results': results}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
