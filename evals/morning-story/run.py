"""The morning story (machine/app/morning_story.py) on made-up mornings: how many get one, at the first try or after one rewrite, what was
dropped and why, and what it takes. See README.md. Whether what passed is true and reads well is a person's to judge: every story is printed.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/morning-story/run.py [--cases unseen.json] [--rounds 3] [--lang en,nl] [--out file.json]"""
import argparse
import collections
import concurrent.futures
import json
import os
import statistics
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(1, str(HERE.parent))
import fence  # noqa: E402

fence.close()
import i18n  # noqa: E402
from machine.prompts import morning_story as prompts  # noqa: E402

TODAY, LAST = 'Tuesday, December 15 (2026-12-15)', 'Monday, December 14 (2026-12-14)'
WRITER, CHECKER = ('gpt-6.1-terra', 'low'), ('gpt-6-luna', 'none')  # Included AI's own: its proxy sets these efforts
PRICES = {'gpt-6-luna': (.10, .50), 'gpt-6.1-terra': (1, 5)}  # dollars per million tokens at list price, in and out
LETTERS = {'meeting': 'm', 'done': 'd'}


def items(case):
    count, out = collections.Counter(), []
    for item in case['items']:
        letter = LETTERS.get(item['state'], 't')
        count[letter] += 1
        out.append({**item, 'ref': f'{letter}{count[letter]}'})
    return out


def ask(prompt, model, effort, used):
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 6000, 'store': False}
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                     {'Content-Type': 'application/json', 'Authorization': os.environ['OPENAI_API_KEY']})
    with urllib.request.urlopen(request, timeout=120) as reply:
        said = json.load(reply)
    used.append((model, said['usage']['input_tokens'], said['usage']['output_tokens']))
    return ''.join(c.get('text', '') for o in said['output'] if o['type'] == 'message' for c in o['content'])


def words(given):
    return max(45, min(prompts.WORDS, prompts.WORDS_ITEM * len(given)))


def one(case):
    given, used, start = items(case), [], time.monotonic()
    told, ids, went = prompts.tell(given, i18n.written_in(case['lang']), case['lang'], words(given), TODAY, LAST,
                                   lambda p: ask(p, *WRITER, used), lambda p: ask(p, *CHECKER, used))
    return {'lang': case['lang'], 'name': case['name'], 'story': told and prompts.plain(told), 'links': sum(isinstance(p, dict) for para in told or [] for p in para), 'ids': ids, 'went': went,
            'used': used, 'seconds': time.monotonic() - start}


def main():
    options = argparse.ArgumentParser()
    options.add_argument('--rounds', type=int, default=1)
    options.add_argument('--lang', default='')
    options.add_argument('--cases', default='cases.json')
    options.add_argument('--out', default='')
    options = options.parse_args()
    cases = [c for c in json.loads((HERE / options.cases).read_text()) if not options.lang or c['lang'] in options.lang.split(',')]
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        ran = list(pool.map(one, cases * options.rounds))
    for r in ran:
        print(f"\n== {r['lang']} {r['name']} {'tries ' + str(len(r['went'])) if r['story'] else 'NO STORY'}, {r['links']} links, {r['seconds']:.1f} s", *r['went'], sep='\n   ! ')
        print(r['story'] or '')
    cost = sum(PRICES[m][0] * i + PRICES[m][1] * o for r in ran for m, i, o in r['used']) / 1e6
    first = sum(bool(r['story']) and len(r['went']) == 1 for r in ran)
    print(f"\nfirst try {first} of {len(ran)}, in all {sum(bool(r['story']) for r in ran)}; a story: "
          f"{sum(i for r in ran for _, i, _ in r['used']) / len(ran):.0f} tokens read, {sum(o for r in ran for _, _, o in r['used']) / len(ran):.0f} written, "
          f"{statistics.median(r['seconds'] for r in ran):.1f} s (slowest {max(r['seconds'] for r in ran):.1f}); ${cost:.3f} in all")
    if options.out:
        Path(options.out).write_text(json.dumps(ran, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
