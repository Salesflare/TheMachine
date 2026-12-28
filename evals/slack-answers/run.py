"""How long a question in Slack takes, and where the time goes: the tool loop (machine/owner_tools.py) and Ask beside it, on a made-up
Machine of evals/ask-questions, new questions and ones that go on from an earlier answer. Every turn is streamed, so it also says when
the answer's first words were there.

    python3 .../with-evals-key.py run python3 evals/slack-answers/run.py [--only f-] [--runs 1] [--dollars 1] [--out file]"""
import argparse
import concurrent.futures
import json
import os
import re
import sys
import tempfile
import threading
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL, JUDGE = 'gpt-6.2-sol', 'gpt-6.1-terra'
TODOS = ('Send the signed lease to Pia Stone', 'Answer Kim Vale about the discount', 'Book the boat for November 28', 'Order the 14 inch laptop for Leo',
         'Pay the invoice of the pump repair, 120 euros', 'Pick a restaurant for lunch with Kim on Thursday')
FLAGS = ('chat_stretches',)  # on for everyone since
ANSWER = re.compile(r'"answer"\s*:\s*"[^"]')


def streamed(base, prompt, effort, turns, began):
    """One turn as the app's own streamed ones: its text, with when it started, when its first words came and when it ended."""
    at, first, text, usage = time.monotonic(), None, '', {}
    body = {'model': MODEL, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 3000, 'stream': True}
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                     {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
    kind = 'plan' if 'question is true' in prompt else 'loop' if prompt.startswith('You are The Machine, the owner') else 'answer'
    with urllib.request.urlopen(request, timeout=120) as r:
        for line in r:
            if not line.startswith(b'data: {'):
                continue
            event = json.loads(line[6:])
            if event.get('type') == 'response.output_text.delta':
                text += event['delta']
                if first is None and (kind != 'loop' or ANSWER.search(text)):
                    first = time.monotonic()
            elif event.get('type') == 'response.completed':
                usage = event['response'].get('usage') or {}
    price = base.PRICES[MODEL]
    base.SPENT[0] += (usage.get('input_tokens', 0) * price[0] + usage.get('output_tokens', 0) * price[1]) / 1e6
    turns.append({'kind': kind, 'at': round(at - began, 2), 'first': first and round(first - began, 2), 'end': round(time.monotonic() - began, 2),
                  'in': usage.get('input_tokens', 0), 'out': usage.get('output_tokens', 0), 'reply': text})
    return text


def one(base, case, world, folder, args):
    from machine import owner_tools
    from machine.bot import run
    from machine.search import ask as search_ask
    search_ask.limited = lambda now=None: False
    app = base.machine(world, folder, case['lang'], FLAGS)
    turns, tools, call = [], [], app.ai_tool

    def tool(connection, name, given, *more, **kw):
        tools.append(name)
        return call(connection, name, given, *more, **kw)
    app.ai_tool = tool
    began = time.monotonic()
    app.ask_model = lambda config, text: streamed(base, text, 'low', turns, began)
    keys, lines = run.verdict_lines(None, others=False)
    lines = [*lines, 'With is "work", reply with these keys only: no calls and no answer. With is "none", add a few words back as "answer".']
    found = owner_tools.ask(app, 'slack', case['q'], app.bot_turn, before=[run.told(q, a) for q, a in case.get('before', ())], first=(keys, lines), hand=True)
    took, answer, seen = time.monotonic() - began, found.get('answer') or json.dumps(found), list(turns)
    last = [t for t in seen if t['first'] and t['end'] <= took + .05 and t['kind'] != 'plan']
    words = min((t['first'] for t in last if t['end'] == max(x['end'] for x in last)), default=took)
    judged = []
    try:
        grade = json.loads(re.search(r'\{.*\}', base.ask(base.SAID.replace('{q}', case['q']).replace('{fact}', case['fact']).replace('{answer}', answer), args, JUDGE, 'low', judged), re.S)[0])
    except (TypeError, ValueError):
        grade = {'verdict': 'not graded'}
    return {'id': case['id'], 'q': case['q'], 'answer': answer, 'verdict': grade.get('verdict'), 'why': grade.get('why'), 'seconds': round(took, 1), 'words': round(words, 1),
            'loops': sum(t['kind'] == 'loop' for t in seen), 'tools': tools, 'turns': seen}


def main():
    sys.path[:0] = [str(HERE.parents[1]), str(HERE.parent), str(HERE.parent / 'ask-questions')]
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--only', default='')
    p.add_argument('--runs', type=int, default=1)
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--dollars', type=float, default=1.0)
    p.add_argument('--out')
    args = p.parse_args()
    os.environ['TZ'] = 'UTC'
    time.tzset()
    import run as base
    world = base.with_small_talk(json.loads((HERE.parent / 'ask-questions' / 'cases-6.json').read_text(encoding='utf-8')))
    cases = [c for c in json.loads((HERE / 'cases.json').read_text(encoding='utf-8')) if re.search(args.only, c['id'])]
    lock, got = threading.Lock(), []
    with tempfile.TemporaryDirectory() as own:
        for lang in sorted({c['lang'] for c in cases}):
            app = base.machine(world, Path(own), lang, FLAGS)
            for text in TODOS:
                app.new_card({'text': text, 'scope': 'personal'})

        def go(case):
            found = one(base, case, world, Path(own), args)
            with lock:
                got.append(found)
                print(f"{found['verdict']:<8}{found['seconds']:>5} s, first words {found['words']:>5} s, {found['loops']} loop turns  {found['id']}: {found['answer'][:150]!r}"
                      + ('' if found['verdict'] == 'right' else f" => {found['why']}"), flush=True)
        with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
            list(pool.map(go, cases * args.runs))
    for name in ('new', 'follow', 'list'):
        part = [g for g in got if g['id'].startswith(name)]
        if part:
            middle = lambda key: sorted(g[key] for g in part)[len(part) // 2]
            print(f"{name}: right {sum(g['verdict'] == 'right' for g in part)} of {len(part)}, middle {middle('seconds')} s, first words {middle('words')} s")
    print(f'${base.SPENT[0]:.2f}')
    if args.out:
        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
