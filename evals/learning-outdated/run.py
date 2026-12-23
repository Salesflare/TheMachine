"""Outdated learnings eval: does a learning pass notice a rule or fact that no longer holds, and leave the rest alone?
Made-up cases (cases.json, written apart and frozen before the first run): current rules and facts with the day each
was last said, one batch of signals, and which learnings are outdated (want.outdated) or must stay (want.keep).

Two arms on the same cases, each run twice (identical arms, the noise control):
- baseline: the pass as on main (learning_outdated off): a learning only goes when a new one replaces it.
- change: learning_outdated on: the page says since when each learning holds, the pass may mark one outdated, and the
  mark counts only when learning_loop.outdated_reason bears it out (the code's own gate). Replaces count as in baseline.

The turn is the app's own (learning_loop.prompt with the page as profile_evidence gives it). Counted per case and run:
right (an outdated learning taken out or lowered), missed, and wrong (a learning to keep taken out or lowered). Nothing
is sent anywhere but the model; a token cap stops the run.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-outdated/run.py --model <model> --runs 2 [--out results.json]
"""
import argparse
import concurrent.futures
import hashlib
import importlib.util
import json
import os
import sys
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from machine.learning import loop as learning_loop  # noqa: E402

FROZEN = 'a57ff334d91b3863200617d27e734fb35025b9a7ef81436ab7ed78914708f4ca'  # cases.json as frozen before the first run (4232e7bd…), one word respelled in US English after the runs
CAP = 1_000_000
ARMS = ('baseline', 'change')

_spec = importlib.util.spec_from_file_location('learning_scope_eval', HERE.parent / 'learning-scope' / 'run.py')
scope_eval = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scope_eval)


def day(at):
    return at + 'T09:00:00+00:00'


def evidence(case, outdated):
    """The page as profile_evidence gives it (scoped, the default), rules and facts newest first like the app's."""
    given = scope_eval.evidence({'signals': case['signals']})
    for signal, raw in zip(given['signals'], case['signals']):
        signal['at'] = day(raw['at'])
    given['keys'] = [['decision', f'k{n}', day(s['at'])] for n, s in enumerate(case['signals'], 1)]
    held = (lambda f: {'since': f['since']}) if outdated else (lambda f: {})
    newest = lambda items: sorted(items, key=lambda f: f['since'], reverse=True)
    given['rules'] = [{'id': f['id'], 'text': f['text'], **held(f)} for f in newest(case['rules'])]
    given['facts'] = [{'id': f['id'], 'text': f['text'], **held(f)} for f in newest(case['facts'])]
    if outdated:
        given['outdated'] = True
    return given


def rows(case):
    """{id: the case's learning as the code's gate reads a facts row}: current, said on its since day."""
    return {f['id']: {'id': f['id'], 'kind': kind, 'created_at': day(f['since']), 'confirmed_at': None}
            for kind, items in (('draft', case['rules']), ('fact', case['facts'])) for f in items}


def changes_of(text):
    """The answer as save_draft keeps it (from and replaces as ints), or None when it isn't JSON."""
    start, end = text.find('{'), text.rfind('}')
    try:
        found = json.loads(text[start:end + 1])
    except ValueError:
        return None
    found = found.get('profile', found) if isinstance(found, dict) else None
    out = []
    for c in (found or {}).get('changes') or []:
        if not isinstance(c, dict):
            continue
        c = dict(c)
        c['from'] = [int(n) for n in c['from'][:learning_loop.MAX_SIGNALS] if str(n).isdigit()] if isinstance(c.get('from'), list) else []
        for key in ('replaces', 'target', 'by'):
            c[key] = int(c[key]) if str(c.get(key) or '').isdigit() else None
        out.append(c)
    return out


def taken(case, given, changes, gate):
    """{id: how} of the case's learnings this answer takes out or lowers: replaced (a new learning that replaces it and
    is placed, as apply does), and with gate on the outdated marks the code bears out. raw: every mark it gave."""
    ids = {f['id']: kind for kind, items in (('draft', case['rules']), ('fact', case['facts'])) for f in items}
    out, raw = {}, sorted({c['target'] for c in changes if c.get('kind') == 'outdated' and c.get('target') in ids})
    for c in [c for c in changes if c.get('kind') in ('draft', 'fact')][:learning_loop.MAX_CHANGES]:
        if ids.get(c.get('replaces')) == c['kind'] and learning_loop.scope_of(c, given) is not None:
            out.setdefault(c['replaces'], 'replaced')
    if gate:
        learned = rows(case)
        for c in [c for c in changes if c.get('kind') == 'outdated'][:learning_loop.OUTDATED_MAX]:
            reason = learning_loop.outdated_reason(learned.get(c['target']), learned.get(c['by']), c, given['keys'])
            if reason:
                out.setdefault(c['target'], reason)
    return out, raw


def score(case, got):
    want, keep = set(case['want']['outdated']), set(case['want']['keep'])
    return {'right': len(want & set(got)), 'missed': len(want - set(got)), 'wrong': len(keep & set(got))}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--runs', type=int, default=2)
    p.add_argument('--cap', type=int, default=CAP)
    p.add_argument('--out')
    a = p.parse_args()
    raw_cases = (HERE / 'cases.json').read_bytes()
    if hashlib.sha256(raw_cases).hexdigest() != FROZEN:
        raise SystemExit('cases.json changed after it was frozen')
    cases = json.loads(raw_cases)['cases']
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    used, lock = [0], threading.Lock()

    def one(job):
        case, arm, run = job
        with lock:
            if used[0] >= a.cap:
                return {'id': case['id'], 'arm': arm, 'run': run, 'skipped': 'cap'}
        given = evidence(case, arm == 'change')
        prompt = (learning_loop.prompt('eval', given) + '\n\nWhat assistant_signals profile_evidence page 1 returned:\n'
                  + json.dumps(learning_loop.page(given), ensure_ascii=False)
                  + '\n\nThere are no tools here: instead of calling save_profile, reply with only its args.profile as JSON.')
        try:
            text, tin, tout = scope_eval.ask(base, key, a.model, a.effort, prompt)
        except ValueError as error:
            return {'id': case['id'], 'arm': arm, 'run': run, 'failed': str(error)}
        with lock:
            used[0] += tin + tout
        changes = changes_of(text)
        got, raw = taken(case, given, changes or [], arm == 'change')
        return {'id': case['id'], 'kind': case['kind'], 'arm': arm, 'run': run, 'got': {str(k): v for k, v in got.items()}, 'raw_marks': raw,
                'learned': sum(1 for c in changes or [] if c.get('kind') in ('draft', 'fact', 'voice')), 'unparsed': changes is None,
                **score(case, got), 'tokens': [tin, tout]}

    jobs = [(c, arm, r) for r in range(a.runs) for arm in ARMS for c in cases]
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        results = list(pool.map(one, jobs))
    done = [r for r in results if 'right' in r]
    print(f'cases {len(cases)}, turns {len(done)} of {len(jobs)}, failed {sum(1 for r in results if "failed" in r)}, '
          f'skipped at the cap {sum(1 for r in results if "skipped" in r)}, tokens {used[0]}')
    for arm in ARMS:
        for run in range(a.runs):
            rows = [r for r in done if r['arm'] == arm and r['run'] == run]
            total = {k: sum(r[k] for r in rows) for k in ('right', 'missed', 'wrong', 'learned')}
            by_kind = {k: sum(r['right'] for r in rows if r['kind'] == k) for k in ('behavior', 'newer')}
            wrong_kind = {k: sum(r['wrong'] for r in rows if r['kind'] == k) for k in ('behavior', 'newer', 'control')}
            how = {}
            for r in rows:
                for v in r['got'].values():
                    how[v] = how.get(v, 0) + 1
            marks = sum(len(r['raw_marks']) for r in rows)
            print(f'{arm} {run + 1}: right {total["right"]} (behavior {by_kind["behavior"]}, newer {by_kind["newer"]}), missed {total["missed"]}, '
                  f'wrong {total["wrong"]} (on controls {wrong_kind["control"]}), new learnings {total["learned"]}, how {how}, marks given {marks}, '
                  f'unparsed {sum(1 for r in rows if r["unparsed"])}')
    if a.out:
        Path(a.out).write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding='utf-8')


if __name__ == '__main__':
    main()
