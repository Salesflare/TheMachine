"""How well the same-item check (machine/app/same_item.py, machine/prompts/same_item.py) tells a removed item said again
from another item of the same note: on the made-up labeled pairs (same_item_pairs.py), counts only.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/regeneration/same_item_calibrate.py MODEL [MODEL...]

As the Machine asks: each pair's removed item sits in a list of 3 to SAME_ITEM_MAX removed items (the others made-up
ones of the same kind about no one in the pairs), at a set place, so a long list and the place in it are tested too. A
`salesflare-openai/x` or bare model goes to a Responses API host and its key from the environment (R0's and R2's
route); `claude-cli/haiku` is the Claude CLI route's small model, through claude_print as the Machine runs it
(thinking off). The goal: no different item held back, and at least 90% of the same ones caught, on the pairs and on
the held-out ones."""
import concurrent.futures
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from machine.prompts.same_item import same_item_answer, same_item_prompt  # noqa: E402
from machine.store.facts import SAME_ITEM_MAX  # noqa: E402
from same_item_pairs import FILLERS, HELD_OUT, PAIRS  # noqa: E402


def listed(pairs, seed=7):
    """(kind, removed list, new, place of the pair's removed item, same?) per pair: 3 to SAME_ITEM_MAX items."""
    out = []
    for n, (kind, removed, new, same) in enumerate(pairs):
        pick = random.Random(seed + n)
        kind = 'knowledge' if kind in ('fact', 'draft', 'knowledge') else kind  # the Machine asks facts and rules together
        pool = FILLERS[kind]
        others = pick.sample(pool, pick.randint(2, SAME_ITEM_MAX - 1))
        place = pick.randint(0, len(others))
        out.append((kind, others[:place] + [removed] + others[place:], new, place, same))
    return out


def openai_reply(model, prompt):
    """(text, tokens) from the Responses API host. A server error is tried again, a few times."""
    body = {'model': model.split('/', 1)[-1], 'input': prompt, 'max_output_tokens': 400, 'reasoning': {'effort': 'low'}}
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
    return text, reply.get('usage', {}).get('total_tokens', 0)


def claude_reply(model, prompt):
    """(text, 0) from Claude Code's print mode, as the Machine's Claude CLI route asks its small model (no token count)."""
    from machine.models import claude_print
    for attempt in range(3):
        try:
            return claude_print.run({}, prompt, model, 'off', timeout=120), 0
        except (claude_print.Failed, OSError, TimeoutError):
            if attempt == 2:
                raise
            time.sleep(5)


def ask(model, kind, removed, new):
    """(index the model named or None, tokens)."""
    reply = claude_reply if model.startswith('claude-cli/') else openai_reply
    text, tokens = reply(model, same_item_prompt(kind, removed, new))
    return same_item_answer(text, len(removed)), tokens


def score(model, pairs, workers=6):
    """(same caught at the right place, same, different held back, different, tokens, the misses and wrong holds)."""
    cases = listed(pairs)
    with concurrent.futures.ThreadPoolExecutor(3 if model.startswith('claude-cli/') else workers) as pool:
        got = list(pool.map(lambda c: ask(model, c[0], c[1], c[2]), cases))
    caught = [c for c, (g, _) in zip(cases, got) if c[4] and g == c[3]]
    wrong = [c for c, (g, _) in zip(cases, got) if not c[4] and g is not None]
    positives = sum(1 for c in cases if c[4])
    misses = [(c[1][c[3]], c[2], len(c[1])) for c, (g, _) in zip(cases, got) if c[4] and g != c[3]]
    return len(caught), positives, len(wrong), len(cases) - positives, sum(t for _, t in got), misses, [(c[1][c[3]], c[2], len(c[1])) for c in wrong]


def main(models):
    for model in models:
        for name, pairs in (('pairs', PAIRS), ('held out', HELD_OUT)):
            caught, positives, wrong, negatives, tokens, misses, wrongs = score(model, pairs)
            print(f'{model} {name}: same caught {caught}/{positives}, different held back {wrong}/{negatives}, tokens {tokens}')
            for removed, new, size in misses:
                print(f'   missed ({size} listed): {removed!r} / {new!r}')
            for removed, new, size in wrongs:
                print(f'   HELD BACK ({size} listed): {removed!r} / {new!r}')


if __name__ == '__main__':
    main(sys.argv[1:])
