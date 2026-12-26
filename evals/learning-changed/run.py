"""Changed or only said differently: does the review turn of the notes from the owner's own messages (history_notes.REVIEW)
end a note on Learning only when a lasting state really changed? Made-up cases (cases.json, frozen before the first run),
half of them real changes and half nuances: the same thing with another emphasis, more or less detail, or worded to fit one
person. Each case is one turn: the newer note and the one on Learning, as the pass lists them, among two notes on other
matters. What the answer ends counts only through the pass's own code (ended_by, against_learned).

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/learning-changed/run.py --model <model> --main old_history_notes.py --runs 3

--main: another history_notes.py (main's) as the baseline arm. Nothing is sent anywhere but the model; a token cap stops the run."""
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
sys.path.insert(0, str(HERE.parent.parent))

from machine.learning import history_notes  # noqa: E402

FROZEN = 'a2b2f0d679b1b490d09b32f5cd6cfb8b77f0e60e60101f4209f9dceb23cc51e1'
CAP = 380_000
OTHERS = [('You take your coffee black.', '2026-02-11'), ('Your van is due for its inspection every March.', '2026-04-02')]

_spec = importlib.util.spec_from_file_location('learning_scope_eval', HERE.parent / 'learning-scope' / 'run.py')
scope_eval = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scope_eval)


def turn(notes, case):
    """(the prompt, the notes as the pass has them) for one case."""
    item = {'kind': 'fact', 'text': case['new'], 'quote': case['quote'], 'area': 'work', 'about': '', 'to': '', 'said': case['quote'], 'event_id': 1, 'at': '2026-11-20T09:00:00+00:00', 'scope': 'area'}
    learned = [{'id': n, 'text': text, 'kind': 'fact', 'side': 'work', 'scope': 'area', 'created_at': day, 'confirmed_at': None, 'current': True, 'quote': '', 'about': '',
                'decision_id': f'history:{day}:{n}'} for n, (text, day) in enumerate([OTHERS[0], (case['old'], '2026-05-14'), OTHERS[1]], 10)]
    (item,), _ = notes.against_learned([item], learned)
    listed = [item, *learned]
    return notes.REVIEW.format(today='December 1, 2026', notes=notes._listed(listed), removed=''), listed


def ended(notes, listed, text):
    """The ids of the notes on Learning this answer sets aside, None when it fails the pass's check."""
    answer = notes._json(text)
    if not notes.review_valid(answer, len(listed)):
        return None
    said = {int(str(n).upper().lstrip('N')) for n in answer['ended']}
    notes.ended_by(listed, 1, {n for n in said if n > 1}, answer.get('by'))
    return set(listed[0].get('replaces') or ()) if 1 not in said else set()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--main')
    p.add_argument('--runs', type=int, default=3)
    p.add_argument('--cap', type=int, default=CAP)
    p.add_argument('--out')
    a = p.parse_args()
    raw = (HERE / 'cases.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != FROZEN:
        raise SystemExit('cases.json changed after it was frozen')
    arms = {'change': history_notes}
    if a.main:
        spec = importlib.util.spec_from_file_location('main_history_notes', a.main)
        arms = {'main': importlib.util.module_from_spec(spec), **arms}
        spec.loader.exec_module(arms['main'])
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    used, lock = [0, 0], threading.Lock()

    def one(job):
        arm, case, run = job
        with lock:
            if sum(used) >= a.cap:
                return {'arm': arm, 'run': run, 'id': case['id'], 'skipped': True}
        prompt, listed = turn(arms[arm], case)
        try:
            text, tin, tout = scope_eval.ask(base, key, a.model, history_notes.REVIEW_THINKING, prompt)
        except ValueError as error:
            return {'arm': arm, 'run': run, 'id': case['id'], 'failed': str(error)}
        with lock:
            used[0] += tin
            used[1] += tout
        gone = ended(arms[arm], listed, text)
        return {'arm': arm, 'run': run, 'id': case['id'], 'want': case['want'], 'gone': None if gone is None else 11 in gone, 'other': bool((gone or set()) - {11})}

    jobs = [(arm, c, r) for r in range(a.runs) for arm in arms for c in json.loads(raw)['cases']]
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        results = list(pool.map(one, jobs))
    print(f"tokens in {used[0]}, out {used[1]}, failed {sum('failed' in r for r in results)}, skipped at the cap {sum('skipped' in r for r in results)}")
    for arm in arms:
        for run in range(a.runs):
            rows = [r for r in results if r['arm'] == arm and r['run'] == run and 'gone' in r]
            changed, nuance = [r for r in rows if r['want'] == 'change'], [r for r in rows if r['want'] == 'nuance']
            print(f"{arm} {run + 1}: changes ended {sum(bool(r['gone']) for r in changed)} of {len(changed)}, nuances wrongly ended {sum(bool(r['gone']) for r in nuance)} of "
                  f"{len(nuance)}, other notes ended {sum(r['other'] for r in rows)}, invalid {sum(r['gone'] is None for r in rows)}; "
                  f"missed {[r['id'] for r in changed if not r['gone']]}, wrong {[r['id'] for r in nuance if r['gone']]}")
    if a.out:
        Path(a.out).write_text(json.dumps(results, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
