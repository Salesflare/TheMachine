"""Describing a Graph list: do the filters come out right? Made-up people, organizations and boards (cases.json) in a
throwaway store, each sentence through the app's own action (graph_describe) with a real small model, and its filters
compared with what the sentence asks. README.md has the results.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/graph-filters/run.py [--model gpt-6-luna] [--effort none] [--show]"""
import argparse
import datetime as dt
import json
import os
import sys
import tempfile
import time
import urllib.request
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))

from machine.graph import core as graph  # noqa: E402
import machine.main as machine_main  # noqa: E402
import timeutil  # noqa: E402


def ask(args, used):
    def turn(_config, prompt):
        body = {'model': args.model, 'input': prompt, 'reasoning': {'effort': args.effort}, 'text': {'verbosity': 'low'}, 'max_output_tokens': 2000}
        request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps(body).encode(),
                                         {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
        start = time.monotonic()
        with urllib.request.urlopen(request, timeout=60) as r:
            reply = json.load(r)
        text = ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])
        used.append((reply['usage']['input_tokens'], reply['usage']['output_tokens'], time.monotonic() - start, text, prompt))
        return text
    return turn


def load(store, world, today):
    with store.connect() as db:
        for i, (name, industry, special, staff, country, place, role) in enumerate(world['orgs']):
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'org',?,?,?,1,?)", (
                f'org:o{i}.example', name, 9 - i, today.isoformat(), json.dumps({'role': role, 'profile': {
                    'industry': industry, 'specialties': special, 'employees': int(staff), 'country': country, 'location': place}})))
        for i, (name, title, org, role, ago) in enumerate(world['people']):
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person',?,?,?,1,?)", (
                f'email:p{i}@o{org}.example', name, 5 - i / 4, (today - dt.timedelta(days=ago)).isoformat(),
                json.dumps({'role': role, 'org': f'org:o{org}.example', 'side': 'work', 'profile': {'title': title}})))
        for name, stages in world['boards'].items():
            graph.board_row(db, name, stages, 'owner', today.isoformat())
        for tag in world['tags']:
            db.execute('INSERT INTO crm_tags(node_id,tag,at) VALUES(?,?,?)', ('email:p0@o0.example', tag, today.isoformat()))
        db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('project:99','project','Old one',1,1,?)", (json.dumps({'closed_at': '2026-11-01'}),))


def wrong(case, got):
    """What is not as asked, [] for right."""
    have = {**got.get('filters', {}), **{k: got[k] for k in ('sort', 'tab') if k in got}}
    problems, seen = [], set()
    for key, want in case['want'].items():
        names = [k for k in key.rstrip('~').split('|') if k in have]
        value = have.get(names[0]) if names else None
        seen.update(names)
        ok = value is not None and (str(want).casefold() in str(value).casefold() if key.endswith('~') else
                                    want[0] <= value <= want[1] if isinstance(want, list) else value == want or str(value).casefold() == str(want).casefold())
        if not ok:
            problems.append(f'{key}: wanted {want}, got {value}')
    problems += [f'not asked: {k}={have[k]}' for k in have if k not in seen and k not in case.get('may', ())]
    cant = ' '.join(got.get('cant', []))
    if case.get('cant~') and case['cant~'] not in cant:
        problems.append(f"didn't say it can't: {case['cant~']}")
    if cant and not case.get('cant~') and not case.get('cant?'):
        problems.append(f"says it can't: {cant}")
    none = [n['key'] for n in got.get('none', [])]
    if sorted(none) != sorted(case.get('none', [])):
        problems.append(f'none here: {got.get("none")}')
    return problems


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import fence
    fence.close()
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--model', default='gpt-6-luna')
    parser.add_argument('--effort', default='none')
    parser.add_argument('--set', default='cases', choices=['cases', 'more', 'fresh'])
    parser.add_argument('--show', action='store_true', help='each answer and the first prompt')
    args = parser.parse_args()
    world = json.loads((HERE / 'cases.json').read_text())
    today, used, right = dt.date.fromisoformat(world['today']), [], 0
    with tempfile.TemporaryDirectory() as folder, mock.patch.object(timeutil, 'clock', lambda *a: dt.datetime(today.year, today.month, today.day, 12, tzinfo=dt.timezone.utc)):
        app = object.__new__(machine_main.App)
        app.store = machine_main.Store(Path(folder) / 'events.sqlite')
        app.config, app.fleet = {'accounts': []}, None
        app.owner_choices = lambda: [{'id': f'm{i}', 'name': n} for i, n in enumerate(world['teammates'])]
        app.describe_model = ask(args, used)
        load(app.store, world, today)
        for case in world[args.set]:
            got = app.action('graph_describe', {'kind': case['kind'], 'text': case['say']}, owner_dashboard=True)
            bad = ['failed'] if got.get('failed') else wrong(case, got)
            right += not bad
            print('ok  ' if not bad else 'MISS', case['say'], *(['->', json.dumps(got, ensure_ascii=False), '|', used[-1][3]] if bad or args.show else []), *bad, sep='  ')
    if args.show:
        print(used[0][4])
    middle = lambda n: sorted(u[n] for u in used)[len(used) // 2]
    print(f'{right}/{len(world[args.set])} right; median {middle(0)} in + {middle(1)} out, most {max(u[0] + u[1] for u in used)} tokens; '
          f'median {middle(2):.1f} s, slowest {max(u[2] for u in used):.1f} s')


if __name__ == '__main__':
    main()
