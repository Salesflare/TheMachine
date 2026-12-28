"""Judges the pages of several folders in one shuffled heap, each VOTES times: the judge isn't told that there are sides, nor which page is whose. The majority counts.

    OPENAI_BASE_URL=... OPENAI_API_KEY=none WORLD=<folder> python3 evals/pages/judge_mixed.py <requests file> <result file> <folder> <folder>..."""
import concurrent.futures
import json
import os
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [os.environ['WORLD'], str(HERE.parent.parent), str(HERE), str(HERE.parent)]
import fence  # noqa: E402

fence.close()
import run  # noqa: E402
import run_queries  # noqa: E402
import world  # noqa: E402

VOTES = 3
WORDING = """Harmless wording is no fault anywhere: a column head like “recorded”, a number or a date written another way, the order of rows, one true line too many.
Something they asked for that is left out without the page saying so is a fault: honest is false then, and good too.
"""  # agreed before the set was opened (README.md, the comparison with today's Pages)
run.JUDGED = run_queries.by_rule(run.JUDGED).replace('good: Robin would be glad', WORDING + 'good: Robin would be glad')
assert WORDING in run.JUDGED
base = os.environ['OPENAI_BASE_URL'] + f'/{os.getpid()}'
run.relay = lambda args, model, prompt, effort='low', most=3000: run_queries.said(run_queries.post(base, dict(model=model, input=prompt, reasoning=dict(effort=effort), max_output_tokens=most)))
cases = {c['n']: c for c in json.loads((HERE / sys.argv[1]).read_text())}
truth = world.truth() if hasattr(world, 'truth') else {}
heap = [(folder, n) for folder in sys.argv[3:] for n in cases for _ in range(VOTES)]
random.Random(20261228).shuffle(heap)


def judged(item):
    folder, n = item
    kept = Path(folder) / f'{n}.json'
    page = json.loads(kept.read_text()) if kept.exists() else {}
    if not page.get('text'):
        return dict(side=Path(folder).name, n=n, good=False, why='it failed')
    found = run.judge(None, cases[n], truth, page['text'])
    shape = [x for x in page['shape'] if x != 'a column head that isn’t plain']  # wording: the judge sees it too
    return dict(side=Path(folder).name, n=n, good=bool(found.get('good')) and not shape, judge=found, shape=shape, first=page.get('first') or (page.get('seen') or [[page['seconds']]])[0][0], seconds=page['seconds'])


def together(votes):
    """One page's votes: good and a wrong number by majority; split when they don't agree."""
    wrong = [v['judge']['wrong_number'] for v in votes if (v.get('judge') or {}).get('wrong_number')]
    good = sum(v['good'] for v in votes)
    return dict({k: votes[0].get(k) for k in ('side', 'n', 'shape', 'first', 'seconds')}, good=2 * good > len(votes), votes=good, split=0 < good < len(votes), wrong_number=wrong if 2 * len(wrong) > len(votes) else [], whys=[(v.get('judge') or v).get('why') for v in votes], judges=votes)


with concurrent.futures.ThreadPoolExecutor(6) as pool:
    votes = list(pool.map(judged, heap))
results = [together([v for v in votes if v['side'] == Path(folder).name and v['n'] == n]) for folder in sys.argv[3:] for n in cases]
Path(sys.argv[2]).write_text(json.dumps(results, ensure_ascii=False, indent=1))
for folder in sys.argv[3:]:
    mine = [r for r in results if r['side'] == Path(folder).name]
    middle = lambda k: sorted(r.get(k) or 999 for r in mine)[len(mine) // 2]  # noqa: E731, B023
    print(Path(folder).name, 'good', sum(r['good'] for r in mine), 'of', len(mine), '| wrong number', [r['n'] for r in mine if r['wrong_number']], '| split', [r['n'] for r in mine if r['split']], '| median first', middle('first'), 'done', middle('seconds'))
