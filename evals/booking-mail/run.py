"""Does the first pass name the booking mail, and does it still sort the same (machine/store/first_pass.py KEYS)? See README.md.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/booking-mail/run.py --model gpt-6-luna --cap 0.1 --spend <file> --out <file>

without, again: the prompt as it is without trip_line, twice; with: naming the bookings too. Every reply is kept in --out."""
import argparse
import hashlib
import importlib.util
import json
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent.parent)]
import fence  # noqa: E402
ARMS = {'without': False, 'again': False, 'with': True}


def module(path):
    spec = importlib.util.spec_from_file_location(path.parent.name.replace('-', '_') + '_eval', path)
    found = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(found)
    return found


def main():
    p = argparse.ArgumentParser()
    for name in ('--model', '--spend', '--out'):
        p.add_argument(name, required=True)
    p.add_argument('--cap', type=float, required=True)
    a = p.parse_args()
    fence.close()
    from machine.meetings import bookings
    from machine.store import first_pass
    school = module(HERE.parent / 'school-days' / 'run.py')
    raw = (HERE / 'cases' / 'cases.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() not in (HERE / 'FROZEN').read_text().split():
        sys.exit('the set differs from FROZEN')
    mails = json.loads(raw) + [{**c, 'booked': None} for name in ('school-a', 'school-b') for c in school.cases_of(name)]
    random.Random(7).shuffle(mails)
    rows = [{'id': 5000 + n, 'kind': 'gmail.message', 'title': c['subject'], 'body': c['body'], 'metadata': {'from': c['from']}} for n, c in enumerate(mails)]
    by_id = {r['id']: c for r, c in zip(rows, mails)}
    path, spend = Path(a.out), school.chats().Spend(a.spend, a.cap)
    kept = json.loads(path.read_text()) if path.exists() else {}

    def ask(job):
        arm, at = job
        return f'{arm} {at}', spend.call(first_pass.prompt(rows[at:at + first_pass.BATCH], ('sam@rivers.example',), ['booked'] if ARMS[arm] else ()), a.model, arm)
    with ThreadPoolExecutor(3) as pool:
        for key, text in pool.map(ask, [(arm, at) for arm in ARMS for at in range(0, len(rows), first_pass.BATCH) if f'{arm} {at}' not in kept]):
            kept[key] = text
            path.write_text(json.dumps(kept, indent=1, ensure_ascii=False))
    aside, named = {}, set()
    for arm in ARMS:
        aside[arm] = set()
        for at in range(0, len(rows), first_pass.BATCH):
            ids = [r['id'] for r in rows[at:at + first_pass.BATCH]]
            found = first_pass.aside(kept[f'{arm} {at}'], ids)
            if found is None:
                print('no answer:', arm, at)
            aside[arm] |= set(found or ())
            if ARMS[arm]:
                named |= set(first_pass.named(kept[f'{arm} {at}'], 'booked', ids))
    print('set aside', {k: len(v) for k, v in aside.items()}, ' differ: without/again', len(aside['without'] ^ aside['again']),
          ' without/with', len(aside['without'] ^ aside['with']), ' again/with', len(aside['again'] ^ aside['with']))
    words = {i for i, c in by_id.items() if bookings.looks_booked(c['subject'], c['from'], c['body'])}
    for lang in ('ru', 'ja', 'ko', 'zh-CN', 'zh-TW'):
        yes = {i for i, c in by_id.items() if c['booked'] and c['lang'] == lang}
        print(f'  {lang:6} of {len(yes)}: by words {len(yes & words)}, named {len(yes & named)}, either {len(yes & (words | named))}')
    print('named wrongly:', sorted(by_id[i]['id'] for i in named if not by_id[i]['booked']), 'of', sum(not c['booked'] for c in by_id.values()))
    print('not named:', sorted(by_id[i]['id'] for i in by_id if by_id[i]['booked'] and i not in named),
          ' booking mail set aside:', {k: sum(bool(by_id[i]['booked']) for i in v) for k, v in aside.items()})
    print('spend', json.dumps(spend.kept))


if __name__ == '__main__':
    main()
