"""The short question about a new to-do and an open one (machine/app/same_ask.py), on made-up pairs. See README.md.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/same-ask/run.py [--rounds 3] [--model gpt-6-luna] [--effort none]"""
import argparse
import collections
import concurrent.futures
import json
import os
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from machine.prompts.same_ask import same_ask_answer, same_ask_prompt  # noqa: E402


def ask(prompt, model, effort):
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 600, 'store': False}
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                     {'Content-Type': 'application/json', 'Authorization': os.environ['OPENAI_API_KEY']})
    with urllib.request.urlopen(request, timeout=60) as reply:
        said = json.load(reply)
    return ''.join(c.get('text', '') for o in said['output'] if o['type'] == 'message' for c in o['content']), said['usage']


def main():
    options = argparse.ArgumentParser()
    options.add_argument('--rounds', type=int, default=1)
    options.add_argument('--model', default='gpt-6-luna')
    options.add_argument('--effort', default='none')
    options = options.parse_args()
    cases, counts, used = json.loads((HERE / 'cases.json').read_text()), collections.Counter(), collections.Counter()

    def one(case):
        try:
            text, usage = ask(same_ask_prompt([tuple(m) for m in case['messages']], case['new'], case['open']), options.model, options.effort)
        except OSError as error:
            return case, None, {'error': type(error).__name__}
        return case, same_ask_answer(text), usage
    with concurrent.futures.ThreadPoolExecutor(12) as pool:
        for case, same, usage in pool.map(one, cases * options.rounds):
            counts[case['want'], {True: 'same', False: 'other', None: 'no answer'}[same]] += 1
            used.update({k: usage.get(k, 0) for k in ('input_tokens', 'output_tokens')})
            if same and case['want'] == 'other':
                print('WRONG', case['new']['title'], '||', case['open']['title'])
    for (want, got), n in sorted(counts.items()):
        print(f'{want:6} judged {got:10} {n}')
    print(dict(used))


if __name__ == '__main__':
    main()
