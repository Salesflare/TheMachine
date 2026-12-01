"""How well the same-item check (machine/app/same_item.py, machine/prompts/same_item.py) tells a removed item said again
from another item of the same note: on the made-up labeled pairs (same_item_pairs.py), counts only.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/regeneration/same_item_calibrate.py MODEL [MODEL...]

The route is R0's and R2's (a Responses API host and its key, from the environment). The goal: no different item
held back, and at least 90% of rewordings caught, on the pairs and on the held-out ones."""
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
from machine.prompts.same_item import same_item_answer, same_item_prompt  # noqa: E402
from same_item_pairs import HELD_OUT, PAIRS  # noqa: E402


def ask(model, kind, removed, new):
    """(index the model named or None, tokens). A server error is tried again, a few times."""
    body = {'model': model, 'input': same_item_prompt(kind, [removed], new), 'max_output_tokens': 400, 'reasoning': {'effort': 'low'}}
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                     {'Content-Type': 'application/json', 'Authorization': os.environ['OPENAI_API_KEY']})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                reply = json.load(response)
            break
        except urllib.error.HTTPError:
            if attempt == 3:
                raise
            time.sleep(3 * (attempt + 1))
    text = ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content', []) or [] if isinstance(c, dict))
    return same_item_answer(text, 1), reply.get('usage', {}).get('total_tokens', 0)


def score(model, pairs):
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        got = list(pool.map(lambda p: ask(model, p[0], p[1], p[2]), pairs))
    same = [g == 0 for (_, _, _, _), (g, _) in zip(pairs, got)]
    caught = sum(1 for p, s in zip(pairs, same) if p[3] and s)
    wrong = sum(1 for p, s in zip(pairs, same) if not p[3] and s)
    positives = sum(1 for p in pairs if p[3])
    return caught, positives, wrong, len(pairs) - positives, sum(t for _, t in got)


def main(models):
    for model in models:
        for name, pairs in (('pairs', PAIRS), ('held out', HELD_OUT)):
            caught, positives, wrong, negatives, tokens = score(model, pairs)
            print(f'{model} {name}: rewordings caught {caught}/{positives}, different held back {wrong}/{negatives}, tokens {tokens}')


if __name__ == '__main__':
    main(sys.argv[1:])
