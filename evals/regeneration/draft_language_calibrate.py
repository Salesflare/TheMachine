"""How well the small model tells a note that sets a language from one that only describes someone's messages (machine/app/draft_language.py,
machine/prompts/draft_language.py): on the made-up cases (draft_language_cases.py), each asked twice as the app does.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/regeneration/draft_language_calibrate.py MODEL [EFFORT] [TIMES]

The goal: no rule missed in any try. A description taken for a rule only leaves things as they were."""
import concurrent.futures
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from draft_language_cases import CASES, HELD_OUT, TOGETHER  # noqa: E402
from machine.app.draft_language import SECONDS, TRIES  # noqa: E402
from machine.prompts.draft_language import draft_language_answer, draft_language_prompt  # noqa: E402


def ask(model, effort, notes):
    """(a rule or not, seconds)."""
    body = {'model': model.split('/', 1)[-1], 'input': draft_language_prompt(notes), 'max_output_tokens': 200, 'reasoning': {'effort': effort}, 'store': False}
    call = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                  {'Content-Type': 'application/json', 'Authorization': os.environ.get('OPENAI_API_KEY', '')})
    start = time.monotonic()
    with urllib.request.urlopen(call, timeout=60) as response:
        reply = json.load(response)
    return draft_language_answer(''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content', []) or [])), time.monotonic() - start


def score(model, effort, times, name, cases):
    jobs = [c for c in cases for _ in range(times * TRIES)]
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        got = list(pool.map(lambda c: ask(model, effort, c[1]), jobs))
    pairs = [(jobs[i], [g[0] for g in got[i:i + TRIES]]) for i in range(0, len(jobs), TRIES)]
    missed = [c[0] for c, said in pairs if c[2] and True not in said]
    extra = [c[0] for c, said in pairs if not c[2] and True in said]
    seconds = sorted(g[1] for g in got)
    print(f'{model} {effort} {name}: rules missed {len(missed)} of {sum(c[2] for c, _ in pairs)} {missed}, descriptions taken for one {len(extra)} of '
          f'{sum(not c[2] for c, _ in pairs)} {extra}, seconds median {seconds[len(seconds) // 2]:.1f}, within {SECONDS} s: {sum(s <= SECONDS for s in seconds)} of {len(got)}')


if __name__ == '__main__':
    for label, some in (('cases', CASES), ('held out', HELD_OUT), ('rules together', TOGETHER)):
        score(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'none', int(sys.argv[3]) if len(sys.argv) > 3 else 1, label, some)
