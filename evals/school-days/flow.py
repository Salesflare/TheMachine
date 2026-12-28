"""School days as the app reads them (machine/app/school_days.py), from the first pass that names the mails to the days that stand: README.md, "The way the app does it".

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/school-days/flow.py --cap 0.9 --spend <file> --out <file> [--show]

1. The first pass's own prompt over the mails of `days`, `lookalikes` and evals/booking-mail in batches, twice as it is without flags, once naming both.
   Forwards and the mail of `ordinary` (from people) are asked about beside a batch, as many as the app adds to one (school_days.RIDERS).
2. The reader's own prompt over each case's named mails, in the order they came: those of one day in one call, a later one with the days noted so
   far. Lookalikes go up to five in a call, with those of the same family.
3. Plain code's own checks and rules of what stands (machine/knowledge/school_days.py), in the app's own store in a temporary folder."""
import argparse
import collections
import datetime as dt
import hashlib
import json
import random
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent.parent)]
import fence  # noqa: E402
import run  # noqa: E402
SORTER, READER, OWN = 'gpt-6-luna', 'gpt-6.1-terra', ('sam@rivers.example',)


def frozen(path):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() not in (path.parent.parent / 'FROZEN').read_text().split():
        sys.exit(f'{path} differs from FROZEN')
    return json.loads(raw)


class Kept:
    """Every reply in --out, by its prompt: the same question is never paid twice."""

    def __init__(self, path, spend):
        self.path, self.spend = Path(path), spend
        self.said = json.loads(self.path.read_text()) if self.path.exists() else {}

    def __call__(self, text, model, what, again=''):
        key = hashlib.sha256((again + model + text).encode()).hexdigest()
        if key not in self.said:
            self.said[key] = self.spend.call(text, model, what)
            self.path.write_text(json.dumps(self.said, indent=1, ensure_ascii=False))
        return self.said[key]


def read(cases, named, ask):
    """What stands after the named mails of cases that share a family."""
    import machine.main as app
    from machine.knowledge import school_days
    from machine.prompts.school_days import school_days_prompt
    family = [cases[0]['family']] if cases[0]['family'] else []
    calls = collections.OrderedDict()
    for m in sorted((m for c in cases for m in c['mails'] if m['id'] in named), key=lambda m: m['sent']):
        calls.setdefault('all' if len(cases) > 1 else m['sent'][:10], []).append(
            {'id': m['id'], 'sent': dt.datetime.fromisoformat(m['sent']), 'sender': m['from'], 'title': m['subject'], 'text': m['body']})
    last = max(m['sent'] for c in cases for m in c['mails'])[:10]
    with tempfile.TemporaryDirectory() as folder:
        store = app.Store(Path(folder) / 'events.sqlite')
        store.commit_page('home', {}, [{'account_id': 'home', 'source_id': str(m['id']), 'kind': 'gmail.message', 'occurred_at': m['sent'].astimezone(dt.timezone.utc).isoformat(), 'title': m['title'],
                                        'body': m['text'], 'metadata': {'from': m['sender'], 'labels': ['INBOX']}, 'deleted': False} for mails in calls.values() for m in mails])
        with store.connect() as db:
            school_days.ensure(db)
            stored = {int(r['source_id']): r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            case_id = {i: n for n, i in stored.items()}

            def standing(day):  # with the mails' numbers in the set, which the kept replies were asked with
                return [{**x, 'event_id': case_id[x['event_id']], 'id': '{}-{}'.format(case_id[int(x['id'].split('-')[0])], x['id'].split('-')[1])} for x in school_days.standing(db, day)]

            def its(day_id):
                return day_id and '{}-{}'.format(stored[int(day_id.split('-')[0])], day_id.split('-')[1])
            for n, mails in enumerate(calls.values()):
                noted = standing(mails[0]['sent'].date().isoformat())
                found = school_days.parse(ask(school_days_prompt(mails, family, noted, 'US English'), READER, 'read'), mails, family, noted)
                if found is None:
                    print('no answer:', cases[0]['id'])
                else:
                    found = {stored[i]: [{**d, 'noted': its(d['noted'])} for d in days] for i, days in found[0].items()}, [its(i) for i in found[1]]
                mails = [{**m, 'id': stored[m['id']]} for m in mails]
                school_days.mark(db, [(m['id'], 'home', m['sent'].isoformat()) for m in mails], school_days.WAIT, str(n))
                school_days.keep(db, mails, found, str(n))
            return standing(last)


def report(cases, got, show, ask, named=None):
    slim = lambda x: {k: x[k] for k in ('start', 'end', 'time', 'kind')}
    totals = collections.defaultdict(lambda: [0, 0, 0, 0])
    needs = collections.Counter()
    for c in cases:
        want = [slim(x) for x in c['dates']]
        right, fine, wrong, missed = run.judge({'dates': want, 'fine': c['fine']}, [slim(x) for x in got[c['id']]])
        for key in ('all', c['lang'], 'family known' if c['family'] else 'nothing known'):
            totals[key] = [x + len(y) for x, y in zip(totals[key], (right, fine, wrong, missed))]
        for x in got[c['id']]:
            told = next((d for d in c['dates'] if slim(d) == slim(x)), None)
            if told:
                needs[('needs something' if told['needs'] else 'needs nothing') + (', said so' if bool(told['needs']) == bool(x['needs']) else ', said otherwise')] += 1
                if show and (bool(told['needs']) != bool(x['needs']) or (told['who'] or '') != (x['who'] or '')):
                    print('   ', c['id'], x['start'], ' who', told['who'], '/', x['who'], ' needs', told['needs'], '/', x['needs'])
        if show and (wrong or missed or fine):
            print(c['id'], ' wrong', wrong, ' missed', missed, ' arguable', fine, ' named', named and [m['id'] in named for m in c['mails']], ' why', c['why'])
    for key, (right, fine, wrong, missed) in totals.items():
        print(f'  {key:14} right {right} of {right + wrong} shown ({right / max(1, right + wrong):.1%}), found {right} of {right + missed} ({right / max(1, right + missed):.1%}), arguable {fine}')
    print('  needs', dict(needs))
    print('spend', json.dumps(ask.spend.kept['dollars']))


def main():
    p = argparse.ArgumentParser()
    for name in ('--spend', '--out'):
        p.add_argument(name, required=True)
    p.add_argument('--cap', type=float, required=True)
    p.add_argument('--days', default='days', help='another set of cases, each of its mails read whether named or not: neighbors, school-a, school-b')
    p.add_argument('--show', action='store_true', help='print every wrong, missed and arguable day')
    a = p.parse_args()
    fence.close()
    from machine.store import first_pass
    from machine.app.school_days import RIDERS
    from machine.text import PREFIX
    if a.days != 'days':
        if a.days in ('school-a', 'school-b'):
            cases = [{**c, 'mails': [{k: c[k] for k in ('sent', 'from', 'subject', 'body')}], 'dates': [{'who': None, 'needs': [], **x} for x in c['dates']]} for c in run.cases_of(a.days)]
        else:
            cases = frozen(HERE / 'school-c' / f'{a.days}.json')
        for i, m in enumerate(m for c in cases for m in c['mails']):
            m['id'] = 7001 + i  # as below: the same question, not paid twice
        ask = Kept(a.out, run.chats().Spend(a.spend, a.cap))
        with ThreadPoolExecutor(3) as pool:
            return report(cases, dict(zip([c['id'] for c in cases], pool.map(lambda c: read([c], {m['id'] for m in c['mails']}, ask), cases))), a.show, ask)
    days, alike = frozen(HERE / 'school-c' / 'days.json'), frozen(HERE / 'school-c' / 'lookalikes.json')
    booking = frozen(HERE.parent / 'booking-mail' / 'cases' / 'cases.json')
    n = 7000
    for c in days + alike:
        for m in c['mails']:
            m['id'] = n = n + 1
    ask = Kept(a.out, run.chats().Spend(a.spend, a.cap))
    mails = [m for c in days + alike for m in c['mails']]
    booked = {8000 + i: c for i, c in enumerate(booking)}
    row = lambda i, m: {'id': i, 'kind': 'gmail.message', 'title': m['subject'], 'body': m['body'], 'metadata': {'from': m['from']}}
    people = {9000 + i: m for i, m in enumerate(frozen(HERE / 'school-c' / 'ordinary.json'))}
    along = [row(m['id'], m) for m in mails if PREFIX.match(m['subject'])]
    rode = {r['id'] for r in along}
    rows = [row(m['id'], m) for m in mails if m['id'] not in rode] + [row(i, c) for i, c in booked.items()]
    random.Random(11).shuffle(rows)
    batches = [rows[i:i + first_pass.BATCH] for i in range(0, len(rows), first_pass.BATCH)]
    room = len(batches) * RIDERS - len(along)  # every call full: the ordinary mail that doesn't fit is left out
    people = dict(sorted(people.items(), key=lambda x: not x[1]['school'])[:max(0, room)])
    along += [row(i, m) for i, m in people.items()]
    random.Random(5).shuffle(along)
    riders = [along[i * RIDERS:(i + 1) * RIDERS] for i in range(len(batches))]
    aside, named, books = {}, set(), set()
    with ThreadPoolExecutor(3) as pool:
        plain = list(pool.map(lambda b: ask(first_pass.prompt(b, OWN), SORTER, 'sort'), batches))
        more = list(pool.map(lambda b: ask(first_pass.prompt(b, OWN), SORTER, 'sort', 'again'), batches))
        both = list(pool.map(lambda x: ask(first_pass.prompt(x[0], OWN, ('booked', 'school'), x[1]), SORTER, 'sort and name'), zip(batches, riders)))
    for arm, replies in (('without', plain), ('again', more), ('both', both)):
        aside[arm] = set()
        for batch, ride, reply in zip(batches, riders, replies):
            ids = [r['id'] for r in batch]
            aside[arm] |= set(first_pass.aside(reply, ids) or ())
            if arm == 'both':
                named |= set(first_pass.named(reply, 'school', ids + [r['id'] for r in ride]))
                books |= set(first_pass.named(reply, 'booked', ids))
    real = {i for i, c in booked.items() if c['booked']}
    print('first pass: set aside', {k: len(v) for k, v in aside.items()}, ' differ: without/again', len(aside['without'] ^ aside['again']), ' without/both', len(aside['without'] ^ aside['both']),
          ' again/both', len(aside['again'] ^ aside['both']), ' booking mail set aside', len(aside['both'] & {i for i, c in booked.items() if c['booked']}), ' school mail with a day set aside',
          sum(m['id'] in aside['both'] for c in days for m in c['mails'] if c['dates']))
    print('  bookings named', len(books & real), 'of', len(real), ' wrongly', len(books - real))
    of = lambda cases: [m['id'] for c in cases for m in c['mails']]
    print('  school named', len(named & set(of(days))), 'of', len(of(days)), ' lookalikes', len(named & set(of(alike))), 'of', len(alike), ' forwards', len(named & rode), 'of', len(rode),
          ' with', RIDERS, 'mails from people in a call')
    said = {i for i, m in people.items() if m['school']}
    print('  from people: school named', len(named & said), 'of', len(said), ' others named', sorted(people[i]['id'] for i in named & set(people) - said), 'of', len(people) - len(said),
          ' not named', sorted(people[i]['id'] for i in said - named))
    print('  cases with a day and no named mail:', [c['id'] for c in days if c['dates'] and not any(m['id'] in named for m in c['mails'])])

    groups = collections.defaultdict(list)
    for c in alike:
        if c['mails'][0]['id'] in named:
            groups[c['family']].append(c)
    fives = [g[i:i + 5] for g in groups.values() for i in range(0, len(g), 5)]
    with ThreadPoolExecutor(3) as pool:
        got = dict(zip([c['id'] for c in days], pool.map(lambda c: read([c], named, ask), days)))
        false = [(x, next(c for c in g for m in c['mails'] if m['id'] == x['event_id'])) for g, out in zip(fives, pool.map(lambda g: read(g, named, ask), fives)) for x in out]
    report(days, got, a.show, ask, named)
    print('days shown from', len(alike), 'lookalikes:', len(false))
    for x, c in false:
        print('   ', c['id'], c['sort'], {k: x[k] for k in ('start', 'end', 'time', 'kind')}, x['what'], x['who'], ' why', c['why'])
    print('spend', json.dumps(ask.spend.kept))


if __name__ == '__main__':
    main()
