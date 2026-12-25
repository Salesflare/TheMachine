"""Two judges read each to-do's two results blind, in an order drawn per case, run and judge (evals/own-loop/judge.py's page).

    python3 evals/start-lookups/judge.py --before before.json --after after.json --base http://127.0.0.1:18096/v1 --out judged.json"""
import argparse
import importlib.util
import itertools
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('own_loop_judge', HERE.parent / 'own-loop/judge.py')
oj = importlib.util.module_from_spec(spec)
spec.loader.exec_module(oj)


def main():
    p = argparse.ArgumentParser()
    for name in ('before', 'after', 'base', 'out'):
        p.add_argument('--' + name, required=True)
    p.add_argument('--other-notes', action='store_true', help='the round with OTHER_NOTES=1: the judges see those notes too')
    p.add_argument('--cases', default='cases.json')
    a = p.parse_args()
    other = json.loads((HERE / 'other-notes.json').read_text()) if a.other_notes else {}
    cases = {c['key']: c for c in json.loads((HERE / a.cases).read_text())}
    sides = {side: {(r['key'], r['run']): r['results'] for r in json.loads(Path(name).read_text())} for side, name in (('before', a.before), ('after', a.after))}
    rows = []
    for key, judge in itertools.product(sorted(set(sides['before']) & set(sides['after'])), oj.JUDGES):
        case, order = cases[key[0]], ['before', 'after']
        random.Random(f'{key}/{judge}').shuffle(order)
        more = {'the owner\'s notes': {**other, **(case.get('notes') or {})}, 'the owner\'s skill': case.get('skill')}
        found = oj.ask(a.base, judge, {**oj.shown(case), **{k: v for k, v in more.items() if v}, 'results': {letter: sides[side][key] for letter, side in zip('AB', order)}})
        rows.append({'key': key, 'judge': judge, **{side: found[letter] for letter, side in zip('AB', order)}})
        Path(a.out).write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    for side in ('before', 'after'):
        print(side, 'mean', round(sum(r[side]['score'] for r in rows) / len(rows), 2), 'serious', sum(bool(r[side]['serious']) for r in rows))
    print('better', sum(r['after']['score'] > r['before']['score'] for r in rows), 'worse', sum(r['after']['score'] < r['before']['score'] for r in rows), 'same', sum(r['after']['score'] == r['before']['score'] for r in rows))
    for r in rows:
        if r['after']['score'] < r['before']['score'] or r['after']['serious'] or r['before']['serious']:
            print(r['key'], r['judge'], r['before']['score'], r['after']['score'], '| before:', r['before']['serious'], '| after:', r['after']['serious'], r['after']['why'])


if __name__ == '__main__':
    main()
