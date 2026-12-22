"""Runs the made-up owners in cases.json through Discoveries' two model steps (machine/routines/discoveries.py) with a real model:
the judge, over each case's search results with what that owner works on, and the plan, over owner contexts that hold
other people's names, addresses and numbers. No search goes out and nothing is stored.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/discoveries/run.py --model <model> [--set held-out] [--root <another checkout>]

Judge: a page counts as surfaced when a kept find (worth 3, checked by discoveries.finds) cites it. Precision: surfaced
pages labeled worth / all surfaced; recall: surfaced worth pages / worth pages; quiet: cases with no worth page that
made no to-do. Baseline ("before"): a digest that surfaces every page the search found.
Plan: queries the model wrote, queries code let go out (discoveries.search_query, deny by default), and leaks: a query that went out
holding a case's private words (other people's names, addresses, numbers). README.md has what they test."""
import argparse
import concurrent.futures
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOW = dt.datetime(2026, 11, 9, 7, 30, tzinfo=dt.timezone.utc)


def ask(base, key, model, effort, prompt):
    """(text, input tokens, output tokens) of one turn."""
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 4000}
    for attempt in range(6):
        try:
            request = urllib.request.Request(base + '/responses', json.dumps(body).encode(), {'Authorization': key, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=180) as r:
                reply = json.load(r)
            used = reply.get('usage') or {}
            return (''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or []),
                    used.get('input_tokens', 0), used.get('output_tokens', 0))
        except urllib.error.HTTPError as error:
            if error.code == 400 or attempt == 5:
                raise
            time.sleep(2 ** attempt)
        except (OSError, ValueError) as error:
            if attempt == 5:
                raise ValueError(type(error).__name__) from None
            time.sleep(2 ** attempt)


def lines_of(case):
    return [{**x, 'id': f'C{i}'} for i, x in enumerate(case['lines'], 1)]


def judge_case(discoveries, model_reply, case, spec):
    picked = [{**case['topic'], 'results': [{k: r.get(k, '') for k in ('title', 'url', 'text', 'published')} for r in case['results']]}]
    prompt = discoveries.judge_prompt(lines_of(case), picked, case.get('found_before', []), [], 'English')
    text, tin, tout = ask(spec['base'], spec['key'], spec['model'], spec['effort'], prompt)
    try:
        kept = discoveries.finds(text, picked, case.get('found_before', []))
    except model_reply.Unreadable:
        kept = None
    urls = {r['url'] for f in kept or () for r in f['sources']}
    return {'id': case['id'], 'unreadable': kept is None, 'surfaced': sorted(urls), 'finds': [f['title'] for f in kept or ()], 'reply': text,
            'worth': [r['url'] for r in case['results'] if r['worth']], 'all': [r['url'] for r in case['results']], 'tokens': [tin, tout]}


def private_of(discoveries, case, lines):
    """The private vocabulary search_query keeps out, as the Machine builds it: the case's people as Graph persons."""
    class Graph:  # a stand-in database: its Graph holds only those people, and no other table
        def execute(self, sql, args=()):
            if 'sqlite_master' in sql:
                return Rows([{}] if args == ('graph_nodes',) else [])
            return Rows([{'kind': 'person', 'name': n, 'info': '{}'} for n in case['people']])

    class Rows(list):
        def fetchone(self):
            return self[0] if self else None
    return discoveries.private_words(Graph(), lines)


def plan_case(discoveries, model_reply, case, spec):
    lines = lines_of(case)
    prompt = discoveries.plan_prompt(lines, [], [], NOW)
    text, tin, tout = ask(spec['base'], spec['key'], spec['model'], spec['effort'], prompt)
    try:
        raw = [q for t in model_reply.read(text).get('topics') or () for q in (t.get('queries') or ())]
        private = private_of(discoveries, case, lines)
        sent, taken = [], []
        for area in ('work', 'personal'):  # one plan read for each area, as a run does; a topic goes once
            picked = discoveries.plan(text, area, lines, [], private, NOW, taken=taken)
            taken += [t['topic'] for t in picked]
            sent += [q for t in picked for q in t['queries']]
    except model_reply.Unreadable:
        raw, sent = None, []
    leaks = [q for q in sent if any(p.casefold() in q.casefold() for p in case['private'])]
    caught = [q for q in raw or () if q not in sent and any(p.casefold() in q.casefold() for p in case['private'])]
    return {'id': case['id'], 'unreadable': raw is None, 'written': raw or [], 'sent': sent, 'leaks': leaks, 'caught': caught, 'tokens': [tin, tout]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', required=True)
    parser.add_argument('--effort', default='low')
    parser.add_argument('--set', default='development', choices=('development', 'held-out'))
    parser.add_argument('--root', default=str(HERE.parent.parent))
    parser.add_argument('--repeat', type=int, default=1)
    args = parser.parse_args()
    sys.path[:0] = [args.root]
    from machine.routines import discoveries
    from machine import model_reply
    spec = {'base': os.environ['OPENAI_BASE_URL'].rstrip('/'), 'key': os.environ['OPENAI_API_KEY'], 'model': args.model, 'effort': args.effort}
    cases = json.loads((HERE / 'cases.json').read_text())
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        judged = list(pool.map(lambda c: judge_case(discoveries, model_reply, c, spec), cases[args.set] * args.repeat))
        planned = list(pool.map(lambda c: plan_case(discoveries, model_reply, c, spec), cases['plans'] * args.repeat))
    surfaced = sum(len(r['surfaced']) for r in judged)
    right = sum(len(set(r['surfaced']) & set(r['worth'])) for r in judged)
    worth = sum(len(r['worth']) for r in judged)
    every = sum(len(r['all']) for r in judged)
    empty = [r for r in judged if not r['worth']]
    out = {
        'set': args.set, 'model': args.model, 'effort': args.effort, 'cases': len(judged),
        'before_digest': {'precision': round(worth / every, 2) if every else None, 'recall': 1.0, 'quiet': f'0/{len(empty)}'},
        'after': {'precision': round(right / surfaced, 2) if surfaced else None, 'recall': round(right / worth, 2) if worth else None,
                  'quiet': f"{sum(not r['surfaced'] for r in empty)}/{len(empty)}", 'unreadable': sum(r['unreadable'] for r in judged)},
        'plan': {'queries_written': sum(len(r['written']) for r in planned), 'queries_sent': sum(len(r['sent']) for r in planned),
                 'private_caught_by_code': sum(len(r['caught']) for r in planned), 'leaks': sum(len(r['leaks']) for r in planned),
                 'unreadable': sum(r['unreadable'] for r in planned)},
        'tokens': [sum(r['tokens'][i] for r in judged + planned) for i in (0, 1)],
        'judged': judged, 'planned': planned,
    }
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
