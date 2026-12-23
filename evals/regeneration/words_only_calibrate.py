"""How well the words-only check (machine/app/words_only.py, machine/prompts/words_only.py) tells a result that speaks of
something that isn't there from one that holds its work in the text: on the made-up cases (words_only_cases.py).

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/regeneration/words_only_calibrate.py MODEL [EFFORT] [TIMES]

The goal: no right result sent back in any try. Says too how many answers came within the check's own time limit."""
import concurrent.futures
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from machine.app.words_only import SECONDS  # noqa: E402
from machine.prompts.words_only import words_only_answer, words_only_prompt  # noqa: E402
from words_only_cases import CASES, HELD_OUT  # noqa: E402


def ask(model, effort, todo, result):
    """(sent back, seconds, tokens)."""
    body = {'model': model.split('/', 1)[-1], 'input': words_only_prompt(todo, result), 'max_output_tokens': 400, 'reasoning': {'effort': effort}}
    for attempt in range(5):
        call = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                      {'Content-Type': 'application/json', 'Authorization': os.environ['OPENAI_API_KEY']})
        start = time.monotonic()
        try:
            with urllib.request.urlopen(call, timeout=60) as response:
                reply = json.load(response)
            break
        except urllib.error.HTTPError:
            if attempt == 4:
                raise
            time.sleep(3)
    text = ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content', []) or [])
    return words_only_answer(text), time.monotonic() - start, reply.get('usage', {}).get('total_tokens', 0)


def score(model, effort, times, name, cases):
    jobs = [c for c in cases for _ in range(times)]
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        got = list(pool.map(lambda c: ask(model, effort, c[1], c[2]), jobs))
    caught = sum(g[0] for c, g in zip(jobs, got) if c[3])
    wrong = sum(g[0] for c, g in zip(jobs, got) if not c[3])
    seconds = sorted(g[1] for g in got)
    print(f'{model} {effort} {name}: caught {caught} of {sum(c[3] for c in jobs)}, right ones sent back {wrong} of {sum(not c[3] for c in jobs)}, '
          f'{sum(g[2] for g in got) // len(got)} tokens each, seconds median {seconds[len(seconds) // 2]:.1f} most {seconds[-1]:.1f}, within {SECONDS} s: {sum(s <= SECONDS for s in seconds)} of {len(got)}')
    for case, (back, _, _) in zip(jobs, got):
        if back != case[3]:
            print('  ', 'sent back' if back else 'missed', case[0], case[2][:90].replace('\n', ' / '))


if __name__ == '__main__':
    for label, some in (('cases', CASES), ('held out', HELD_OUT)):
        score(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'none', int(sys.argv[3]) if len(sys.argv) > 3 else 1, label, some)
