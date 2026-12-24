"""The short check on an answer's new to-dos (machine/prompts/settled.py) on made-up to-dos: which it calls settled.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/nothing-left/check.py [--model gpt-6-luna] [--rounds 8]"""
import argparse
import collections
import concurrent.futures
import importlib.util
import json
import os
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
from machine.prompts.settled import settled_answer, settled_prompt  # noqa: E402

spec = importlib.util.spec_from_file_location('review_batch_run', HERE.parent / 'review-batch/run.py')
base_run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base_run)


def groups(cases, rounds, size=5):
    """Every case once a round, in shuffled lists of 1 to size, as reviews make them."""
    draw, out = random.Random(4), []
    for _ in range(rounds):
        left = cases[:]
        draw.shuffle(left)
        while left:
            n = draw.randint(1, size)
            out.append(left[:n])
            left = left[n:]
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-6-luna')
    p.add_argument('--rounds', type=int, default=8)
    a = p.parse_args()
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']

    def ask(group):
        reply = base_run.post(base, key, {'model': a.model, 'input': settled_prompt(group), 'reasoning': {'effort': 'none'}, 'max_output_tokens': 400})
        return settled_answer(base_run.text_of(reply), len(group)), reply.get('usage') or {}
    for name, cases in json.loads((HERE / 'check.json').read_text()).items():
        lists = groups(cases, a.rounds)
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            got = list(pool.map(ask, lists))
        seen, wrong = collections.Counter(), collections.Counter()
        for group, (settled, _) in zip(lists, got):
            for n, case in enumerate(group):
                seen[case['settled'], n in settled] += 1
                if case['settled'] != (n in settled):
                    wrong[('missed ' if case['settled'] else 'DROPPED ') + case['title']] += 1
        print(f"{name}: needed to-dos dropped {seen[False, True]} of {seen[False, True] + seen[False, False]}, "
              f"settled ones caught {seen[True, True]} of {seen[True, True] + seen[True, False]}, "
              f"tokens a call {sum(u.get('input_tokens', 0) for _, u in got) // len(got)} in, {sum(u.get('output_tokens', 0) for _, u in got) // len(got)} out")
        for line, times in wrong.most_common():
            print('  ', times, line)


if __name__ == '__main__':
    main()
