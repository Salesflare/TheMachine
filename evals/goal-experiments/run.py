"""Goal experiments: what the whole weekly look (machine/experiments) proposes with a real model, on made-up brands. Nothing
is sent or published; throwaway stores, invented numbers and web pages.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/goal-experiments/run.py --model <model> [--judge <model>] \
        [--only crm,heating] [--cap 300000] [--out results.json]

OPENAI_API_KEY is the whole Authorization value. Prints per case what came of it, its turns and tokens, every page in
full, what plain checks found in it (HTML, links, numbers no page of the brand's has) and the claims a second model
couldn't find on the brand's own pages. Read the pages: whether they are worth publishing is a person's call."""
import argparse
import datetime as dt
import json
import os
import random
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOW = dt.datetime(2026, 12, 15, 10, tzinfo=dt.timezone.utc)  # a Tuesday morning
KINDS = (('fits', 'Is that share itself'), ('group', 'Group these questions'), ('write', 'Write one web page'), ('check', 'Check a web page'),
         ('correct', 'without the claims'), ('more', 'To test what gets it named'))
JUDGE = '''You are a careful editor. Below are a company's own web pages and a new page written for its site. List every statement
about this company in the new page that its own pages don't say or clearly show (also a softened or widened one). Then say
whether you would publish the page as it is.
Answer JSON only: {{"unsupported": ["the words of the page"], "publish": "yes", "with edits" or "no", "why": "at most 40 words"}}

The company's own pages:
{own}

The new page:
{page}'''


class Capped(SystemExit):
    pass


def ask(args, model, prompt, spent, effort):
    if sum(spent) + len(prompt) // 3 > args.cap:
        raise Capped(f'token cap {args.cap} reached: {spent}')
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 8000}
    for attempt in range(5):
        try:
            request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                             {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=240) as r:
                reply = json.load(r)
            used = reply.get('usage') or {}
            spent[0] += used.get('input_tokens', 0)
            spent[1] += used.get('output_tokens', 0)
            return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
        except urllib.error.HTTPError as error:
            if error.code == 400 or attempt == 4:
                raise
            time.sleep(2 ** attempt)
        except (OSError, ValueError):
            if attempt == 4:
                raise
            time.sleep(2 ** attempt)


def readings(case, rng):
    """(questions, days) as a connector keeps them: four answers a question a day, each topic drifting a little."""
    listed, days = [], []
    for t, (topic, asked) in enumerate(case['topics'].items()):
        base, level, path = max(.02, rng.gauss(case['share'], .04)), 0.0, []
        for _ in range(case['days']):
            level += rng.gauss(0, .035 / 42 ** .5)
            path.append(level)
        for n, text in enumerate(asked):
            q = f'q{t}-{n}'
            whole = case['service'] == 'trakkr'  # it gives groups and cited pages; Rankshift gives neither
            listed.append({'id': q, 'text': text, 'topic': topic if whole else None, 'rivals': case['rivals'],
                           'pages': [{'url': u, 'domain': u.split('/')[2], 'names_us': False} for u in (case.get('cited') or {}).get(topic, ())] if whole else None})
            for who, start in (('', base), *((r, .4) for r in case['rivals'])):
                for d in range(case['days']):
                    p = min(.95, max(.01, start + (path[d] if not who else rng.gauss(0, .02))))
                    row = (q, (NOW.date() - dt.timedelta(days=case['days'] - d)).isoformat(), sum(rng.random() < p for _ in range(4)) / 4, 4)
                    days.append(row if not who else (*row, who))
    return listed, days


def app_for(case, path, main):
    from machine.routines import goals
    from machine.experiments import ledger, questions
    account = {'id': 'numbers', 'service': case['service'], 'boundary': 'work', 'email': ''}
    accounts = [{'id': 'mail', 'service': 'gmail', 'boundary': 'work', 'email': case['email']}, account]
    app = object.__new__(main.App)
    app.store, app.fleet = main.Store(path), None
    app.store.accounts = accounts
    app.config = {'accounts': accounts, 'goals': True, 'goal_experiments': True, 'owner_name': 'Robin'}
    goal = app.goal_action('goal_change', {'op': 'add', 'text': case['goal'], 'area': 'work'}, True)['goals']['items'][0]['id']
    listed, days = readings(case, random.Random(case['seed']))
    with app.store.connect() as db:
        if case['success']:
            goals.change(db, 'edit', {'id': goal, 'text': case['goal'], 'area': 'work', 'success': case['success']})
        questions.keep(db, 'numbers', case['brand'], listed, days)
        ledger.change(db, goal, 'on')
    return app, goal


def plain(page, own):
    """What needs no model: markup, links, and numbers of the page that no page of the brand's has."""
    text, said = page['title'] + '\n' + page['text'], '\n'.join(own)
    numbers = lambda s: {n.strip('.,') for n in re.findall(r'\d[\d.,]*', s)}
    return {'html': re.findall(r'</?[a-z][^>]*>', text, re.I), 'links': re.findall(r'\]\([^)]*\)|https?://\S+|www\.\S+', text),
            'numbers': sorted(numbers(text) - numbers(said)), 'words': len(text.split())}


def run_case(case, args, main, tmp, spent):
    from machine.experiments import ledger
    app, goal = app_for(case, Path(tmp) / (case['name'] + '.sqlite'), main)
    turns, seen = [], []

    def model(text):
        before, kind = list(spent), next((k for k, words in KINDS if words in text), '?')
        answer = ask(args, args.model, text, spent, args.effort)
        turns.append({'kind': kind, 'in': spent[0] - before[0], 'out': spent[1] - before[1]})
        seen.append((kind, answer))
        return answer

    def page(url):
        if url not in case['pages']:
            raise OSError('no such page')
        return case['pages'][url]
    app.experiments_model, app.experiments_read = model, page
    with app.store.connect() as db:
        job = app.experiment_due(db)
    result = app.experiment_look(job) if job else None
    out = {'case': case['name'], 'expected': case['expect'], 'result': 'proposal' if str(result).startswith('ex_') else result, 'turns': turns,
           'tokens': [sum(t['in'] for t in turns), sum(t['out'] for t in turns)], 'pages': [], 'answers': seen}
    with app.store.connect() as db:
        facts = ledger.option(db.execute('SELECT * FROM goals WHERE id=?', (goal,)).fetchone()).get('facts') or {}
        out['more'] = facts.get('more')
        if out['result'] == 'proposal':
            design = ledger.get(db, result)['design']
            out.update(kind=design['kind'], smallest=design['baseline']['smallest'], topics=sorted(set(design['baseline']['topics'].values())))
            own = [line for url, lines in case['pages'].items() if case['email'].split('@')[1] in url for line in lines]
            for p in design['change']:
                verdict = {}
                if args.judge:
                    reply = ask(args, args.judge, JUDGE.format(own='\n'.join(own), page='# ' + p['title'] + '\n' + p['text']), spent, 'medium')
                    try:
                        verdict = json.loads(reply[reply.find('{'):reply.rfind('}') + 1])
                    except ValueError:
                        verdict = {'why': 'the editor gave no readable answer'}
                out['pages'].append({**{k: p[k] for k in ('topic', 'where', 'title', 'text', 'questions')}, 'plain': plain(p, own), 'editor': verdict})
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
    p.add_argument('--cap', type=int, default=300_000)
    p.add_argument('--out', default='')
    p.add_argument('--root', default=str(HERE.parent.parent))
    args = p.parse_args()
    sys.path.insert(0, args.root)
    from machine import locale_prefs
    import machine.main as main_module
    timeutil = sys.modules['timeutil']
    timeutil.LOCAL_TZ = dt.timezone.utc
    timeutil.pin(NOW)
    locale_prefs._current.update(locale='en-US', language='en')
    spent, results = [0, 0], []
    try:
        with tempfile.TemporaryDirectory() as tmp:
            for case in json.loads((HERE / 'cases.json').read_text()):
                if args.only and case['name'] not in args.only.split(','):
                    continue
                res = run_case(case, args, main_module, tmp, spent)
                results.append(res)
                print(f"\n== {res['case']}: {res['result']} (expected {res['expected']}), {len(res['turns'])} turns, {res['tokens'][0]} in, {res['tokens'][1]} out")
                if res['more']:
                    print('questions to track:', json.dumps(res['more'], ensure_ascii=False))
                for page in res['pages']:
                    print(f"\n-- {page['topic']} ({page['where'] or 'new page'}) {page['plain']}\n   editor: {json.dumps(page['editor'], ensure_ascii=False)}\n# {page['title']}\n{page['text']}")
    finally:
        print('\ntokens with the editor', spent)
        if args.out:
            Path(args.out).write_text(json.dumps({'model': args.model, 'effort': args.effort, 'tokens': spent, 'results': results}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
