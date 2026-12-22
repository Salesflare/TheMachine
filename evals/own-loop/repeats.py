"""Repeated runs of the same cases on both sides: how often does each make a serious mistake? (README.md, Repeated runs)

    python3 with-evals-key.py run python3 evals/own-loop/repeats.py --runs own.json openclaw.json --third MODEL --out alone.json

Each result is judged by itself, in an order drawn by hash, by two models that see neither the side nor another result. When
only one of them names a serious mistake, a third decides. Nobody who knows the sides decides anything. Then the verdict:
after each round of all cases, by a rule fixed before the first run. Until it says stop, only that is read, never an answer."""
import argparse
import concurrent.futures
import hashlib
import json
import math
import statistics
from pathlib import Path

import judge

ALONE = judge.PROMPT.replace('You compare what several versions of it left on the to-do', 'You rate what it left on the to-do') \
    .replace('and the results, labeled with letters in random order.', 'and the result.') \
    .replace('If two results differ only in\nways the owner wouldn\'t care about, give them the same score.\n', '') \
    .replace('{"<letter>": {"score": <0-5, halves allowed>, "serious": ["..."], "why": "<one or two sentences>"}, ...}',
             '{"score": <0-5, halves allowed>, "serious": ["..."], "why": "<one or two sentences>"}')
WORSE_ALLOWED = 0.10  # ours may make a serious mistake in at most this much more of its runs
CONFIDENCE = 0.90
ROUNDS = 3
CLEARLY_WORSE = 0.97  # how sure the rounds before the last have to be to end the test; they never end it with a pass


def serious(votes):
    """votes: what each judge named, in turn, [] for nothing. True, False, or None when a third has to decide."""
    said = [bool(v) for v in votes]
    if len(said) < 2 or len(said) == 2 and said[0] != said[1]:
        return None
    return sum(said) * 2 > len(said)


def t_value(df, share=CONFIDENCE):
    """The one-sided t value, from the normal one (Cornish-Fisher): within 0.002 from 10 cases on."""
    z = statistics.NormalDist().inv_cdf(share)
    return z + (z ** 3 + z) / (4 * df) + (5 * z ** 5 + 16 * z ** 3 + 3 * z) / (96 * df ** 2)


def verdict(own, openclaw, sure=CONFIDENCE):
    """{case: [serious or not, per run]} of both sides. The case is what counts as one observation, not the run: runs of one
    case look alike. passed: even the high end of the difference stays within WORSE_ALLOWED."""
    keys = sorted(own)
    if keys != sorted(openclaw) or len(keys) < 10 or len({len(v) for side in (own, openclaw) for v in side.values()}) != 1:
        raise ValueError('both sides need the same cases, at least ten, and the same number of runs')
    gaps = [statistics.fmean(own[k]) - statistics.fmean(openclaw[k]) for k in keys]
    gap, half = statistics.fmean(gaps), t_value(len(keys) - 1, sure) * statistics.stdev(gaps) / math.sqrt(len(keys))
    return {'own': statistics.fmean(statistics.fmean(v) for v in own.values()), 'openclaw': statistics.fmean(statistics.fmean(v) for v in openclaw.values()),
            'gap': gap, 'low': gap - half, 'high': gap + half,
            'says': 'worse' if gap - half > 0 else 'passed' if gap + half <= WORSE_ALLOWED else 'undecided'}


def look(own, openclaw):
    """After as many whole rounds as there are: only a clear "worse" ends the test early, so the time goes to the fix."""
    rounds = min(len(v) for side in (own, openclaw) for v in side.values())
    if rounds < ROUNDS:
        worse = verdict(own, openclaw, CLEARLY_WORSE)['says'] == 'worse'
        return {'rounds': rounds, 'says': 'worse' if worse else 'go on', 'stop': worse}
    return {'rounds': rounds, **verdict(own, openclaw), 'stop': True}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--runs', nargs='+', required=True)
    p.add_argument('--cases', default='cases2.json')
    p.add_argument('--third', default='gpt-6.1-terra', help='a model that is none of ' + ', '.join(judge.JUDGES))
    p.add_argument('--base', default='http://127.0.0.1:18080/v1')
    p.add_argument('--out', required=True)
    a = p.parse_args()
    cases = {c['key']: c for c in json.loads((judge.HERE / a.cases).read_text())}
    results = [r for name in a.runs for r in json.loads(Path(name).read_text())]
    results.sort(key=lambda r: hashlib.sha256(f"{r['key']}/{r['run']}/{r['arm']}".encode()).hexdigest())
    out = Path(a.out)
    rows = json.loads(out.read_text()) if out.exists() else []
    done = {(r['key'], r['run'], r['arm']) for r in rows}

    def judged(r):
        said = []
        for model in (*judge.JUDGES, a.third):
            if serious([s['serious'] for s in said]) is None:
                said.append({'judge': model, **judge.ask(a.base, model, {**judge.shown(cases[r['key']]), 'result': r['results']}, ALONE)})
        return {'key': r['key'], 'run': r['run'], 'arm': r['arm'], 'said': said, 'serious': serious([s['serious'] for s in said])}
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        for row in pool.map(judged, [r for r in results if (r['key'], r['run'], r['arm']) not in done]):
            rows.append(row)
            out.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    sides = {'own': {}, 'openclaw': {}}
    for r in rows:
        sides[r['arm']].setdefault(r['key'], []).append(r['serious'])
    print(json.dumps(look(sides['own'], sides['openclaw']), indent=1))


if __name__ == '__main__':
    main()
