"""The second look at a recorded promise (machine/app/promise_look.py), on made-up ones: the small model, then the better
one where that says drop. See README.md.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/promise-look/run.py"""
import collections
import concurrent.futures
import json
import os
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from machine.app.promise_look import FIRST, THEN  # noqa: E402
from machine.prompts.promise_look import promise_look_answer, promise_look_prompt  # noqa: E402


def ask(case, model, used):
    body = {'model': model, 'input': promise_look_prompt(case['owner'], case['today'], case['messages'], case['promise']),
            'reasoning': {'effort': 'none'}, 'max_output_tokens': 500, 'store': False}
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                     {'Content-Type': 'application/json', 'Authorization': os.environ['OPENAI_API_KEY']})
    with urllib.request.urlopen(request, timeout=90) as reply:
        said = json.load(reply)
    used.update({f'{model} {k}': said['usage'][k] for k in ('input_tokens', 'output_tokens')})
    return promise_look_answer(''.join(c.get('text', '') for o in said['output'] if o['type'] == 'message' for c in o['content']))[0]


def main():
    cases, counts, used = [json.loads(line) for line in (HERE / 'cases.jsonl').read_text().splitlines()], collections.Counter(), collections.Counter()

    def one(case):
        try:
            return case, ask(case, FIRST, used) is False and ask(case, THEN, used) is False
        except OSError as error:
            return case, type(error).__name__
    with concurrent.futures.ThreadPoolExecutor(12) as pool:
        for case, aside in pool.map(one, cases):
            counts[case['want'], aside] += 1
            if aside is True and case['want'] == 'keep':
                print('LOST', case['promise'])
    for (want, aside), n in sorted(counts.items(), key=str):
        print(f"{want:5} {'set aside' if aside is True else 'stays' if aside is False else aside:10} {n}")
    print(dict(used))


if __name__ == '__main__':
    main()
