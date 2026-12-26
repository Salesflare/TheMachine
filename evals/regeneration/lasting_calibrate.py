"""How well the question about a lasting wish (machine/app/lasting.py, machine/prompts/lasting.py) tells one from an instruction for
one to-do: on the made-up cases (lasting_cases.py).

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/regeneration/lasting_calibrate.py seen|cases|heldout|others MODEL [EFFORT] [TIMES]

The goal: at least 95% of the wishes for one to-do stopped, and at least 95% of the lasting ones kept."""
import collections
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

from machine.prompts.lasting import lasting_answer, lasting_prompt  # noqa: E402
import lasting_cases  # noqa: E402


def ask(model, effort, case):
    """(answer, seconds, tokens in, tokens out, its words)."""
    body = {'model': model.split('/', 1)[-1], 'input': lasting_prompt(case[1], case[3], case[4]), 'max_output_tokens': 400, 'reasoning': {'effort': effort}}
    for attempt in range(5):
        call = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                      {'Content-Type': 'application/json', 'Authorization': os.environ['OPENAI_API_KEY']})
        start = time.monotonic()
        try:
            with urllib.request.urlopen(call, timeout=60) as response:
                reply = json.load(response)
            break
        except urllib.error.HTTPError as error:
            if error.code == 400:  # refused by a content filter: no answer, as in the app
                return None, 0, 0, 0, json.loads(error.read() or b'{}').get('error', {}).get('code')
            if attempt == 4:
                raise
            time.sleep(3)
    text = ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content', []) or [])
    used = reply.get('usage', {})
    return lasting_answer(text, case[1], case[4]), time.monotonic() - start, used.get('input_tokens', 0), used.get('output_tokens', 0), text


if __name__ == '__main__':
    which, model = sys.argv[1], sys.argv[2]
    effort, times = sys.argv[3] if len(sys.argv) > 3 else 'none', int(sys.argv[4]) if len(sys.argv) > 4 else 1
    jobs = [c for c in {'seen': lasting_cases.SEEN, 'cases': lasting_cases.CASES, 'heldout': lasting_cases.HELD_OUT, 'others': lasting_cases.OTHERS}[which] for _ in range(times)]
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        got = list(pool.map(lambda c: ask(model, effort, c), jobs))
    right = collections.Counter((c[5], g[0] is c[5]) for c, g in zip(jobs, got))
    seconds = sorted(g[1] for g in got)
    print(f'{model} {effort} {which}: for one to-do stopped {right[False, True]} of {right[False, True] + right[False, False]}, lasting kept '
          f'{right[True, True]} of {right[True, True] + right[True, False]}, unclear {sum(g[0] is None for g in got)}, tokens in {sum(g[2] for g in got)} '
          f'out {sum(g[3] for g in got)}, seconds median {seconds[len(seconds) // 2]:.1f} most {seconds[-1]:.1f}')
    for (case, said), n in collections.Counter((c[:4], (g[0], g[4])) for c, g in zip(jobs, got) if g[0] is not c[5]).items():
        print('  ', n, 'said', said, case)
