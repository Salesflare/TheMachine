"""Admin's reader on made-up mail in thirteen languages: does it find what a mail says, are the amounts and days right, and do
the mails of one purchase come together and no others? It runs the app's own prompt, checks and rules (machine/admin) on a
throwaway store; the model is asked with the eval's test key only (evals/fence.py). README.md has the bar and the results.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/admin-papers/run.py --model gpt-6-luna [--dollars 1] [--out results.json]
    python3 evals/admin-papers/run.py --price     # what a run would cost, without a call
    python3 evals/admin-papers/run.py --again results.json   # score kept replies again, without a call

Where the app is and the key may not be (a work server), in halves: --prompts FILE there, then `--ask FILE --out results.json`
where the key is (it loads no part of the app), then --again results.json there. Two calls follow each other: without --first,
--prompts writes the first question (machine/admin/sieve.py), whose kept replies --first then takes in every later step."""
import argparse
import concurrent.futures
import hashlib
import json
import os
import sys
import tempfile
import urllib.request
from collections import defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals')]
PRICES = {'gpt-6-luna': (.10, .50), 'gpt-6.1-terra': (1, 5)}  # dollars per million tokens at list price, in and out
EXACT = ('order', 'invoice', 'customer', 'contract', 'meter')  # compared without spaces and marks
SUMS = ('total', 'currency', 'date', 'expected', 'until', 'next', 'ends', 'new_price', 'new_from', 'return_by', 'return_days', 'warranty_months', 'usage', 'starts', 'term_months', 'notice_months', 'notice_days')
TODAY = '2026-06-20'


def ask(model, prompt):
    body = {'model': model, 'input': prompt, 'max_output_tokens': 12000, 'store': False}
    req = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                 {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=300) as r:
        got = json.load(r)
    text = ''.join(c.get('text', '') for o in got.get('output', ()) if o.get('type') == 'message' for c in o.get('content', ()))
    return text, got.get('usage') or {}


def answers(model, prompts):
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        return [list(x) for x in pool.map(lambda text: ask(model, text), prompts)]


def cost(model, prompts, out):
    """A run in dollars at list price, with so many tokens out per call; about three characters are a token over these languages."""
    return (sum(map(len, prompts)) / 3 * PRICES[model][0] + len(prompts) * out * PRICES[model][1]) / 1e6


def write(a, replies):
    Path(a.out).write_text(json.dumps({'model': a.model, 'replies': replies}, ensure_ascii=False, indent=1), encoding='utf-8')


def flat(p):
    """A paper as the cases write one: its first parcel's fields beside its own."""
    parcel = (p.get('parcels') or [{}])[0]
    return {**p, 'track': parcel.get('number'), **{k: parcel.get(k) for k in ('state', 'code', 'until', 'expected')},
            'serial': next((i['serial'] for i in p.get('items', ()) if i.get('serial')), None), 'items': len(p.get('items', ()))}


def same(field, got, want, bare):
    if field in (*EXACT, 'track', 'code', 'serial'):
        return bare(got) == bare(want)
    return str(got) == str(want)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-6-luna')
    p.add_argument('--dollars', type=float, default=1.0)
    p.add_argument('--cases', default='cases.json')
    p.add_argument('--price', action='store_true')
    p.add_argument('--again')
    p.add_argument('--prompts', help='write the prompts and stop')
    p.add_argument('--ask', help='only ask the prompts of this file')
    p.add_argument('--first', help='the kept replies to the first question (sieve.py); without it, what it would be asked')
    p.add_argument('--out')
    a = p.parse_args()
    if a.ask:
        prompts = json.loads(Path(a.ask).read_text(encoding='utf-8'))
        if cost(a.model, prompts, 12000) > a.dollars:
            sys.exit('over --dollars')
        return write(a, answers(a.model, prompts))
    if not (a.price or a.again or a.prompts or not a.first):
        import fence
        fence.close()
    from machine.admin import papers, rows, sieve
    from machine.admin.checks import SHARED, bare
    from machine.main import Store
    frozen = dict(reversed(line.split('  ', 1)) for line in (HERE / 'FROZEN').read_text().splitlines())
    if hashlib.sha256((HERE / a.cases).read_bytes()).hexdigest() != frozen.get(a.cases):
        sys.exit(f'{a.cases} is not as it was frozen')
    cases = json.loads((HERE / a.cases).read_text(encoding='utf-8'))
    folder = tempfile.TemporaryDirectory()
    store = Store(Path(folder.name) / 'events.sqlite')
    accounts = [{'id': 'home', 'service': 'gmail', 'email': 'alex@home.example', 'boundary': 'personal'}]
    by_event = {}
    for c in cases:
        kind = c.get('kind', 'gmail.message')
        store.commit_page('home', None, [{'account_id': 'home', 'source_id': f"c{c['id']}", 'kind': kind, 'occurred_at': f"{c['on']}T{10 + c['id'] // 60}:{c['id'] % 60:02d}:00+00:00", 'title': c['title'],
                                          'body': c['body'], 'deleted': False, 'metadata': {'from': c['from'], 'labels': ['INBOX'], 'thread_id': f"t{c['id']}"}}], record_sync=False)
        with store.connect() as db:
            by_event[db.execute('SELECT id FROM events WHERE source_id=?', (f"c{c['id']}",)).fetchone()[0]] = c
    stamp = f'{TODAY}T09:00:00+00:00'
    with store.connect() as db:  # the sieve
        db.execute('BEGIN IMMEDIATE')
        for _ in range(3):
            sieve.collect(db, sieve.look(db, '2025-05-16'), stamp)
        plain = {r[0]: r[1] for r in db.execute('SELECT event_id,sure FROM admin_queue')}
        missed = [c['id'] for e, c in by_event.items() if c['want'] and e not in plain]
        none = [e for e, c in by_event.items() if not c['want']]
        print(f"plain rules: {sum(map(bool, plain.values()))} read at once, {sum(not x for x in plain.values())} asked about, {len(cases) - len(plain)} left out; papers left out: {missed}; "
              f"of the {len(none)} that are none: {sum(bool(plain.get(e)) for e in none)} read, {sum(plain.get(e) == 0 for e in none)} asked about")
        first = json.loads(Path(a.first).read_text(encoding='utf-8'))['replies'] if a.first else None
        every = sieve.unsure(db, len(cases), len(cases))
        asked_of = [every[i:i + sieve.ASK_LINES] for i in range(0, len(every), sieve.ASK_LINES)]
        questions = [sieve.question(mails) for mails in asked_of]
        for mails, (reply, _) in zip(asked_of, first or ()):
            if sieve.answered(db, mails, reply, stamp) is None:
                sys.exit('a reply to the first question that is none')
        if first is None:
            print(f"{len(questions)} first questions, about ${cost('gpt-6-luna', questions, 300):.4f} at list price")
            if a.prompts:
                Path(a.prompts).write_text(json.dumps(questions, ensure_ascii=False), encoding='utf-8')
            return
        queued = {r[0] for r in db.execute('SELECT event_id FROM admin_queue WHERE done_at IS NULL')}
        said_no = [c['id'] for e, c in by_event.items() if c['want'] and e in plain and e not in queued]
        asked_in, asked_out = (sum(u.get(k, 0) for _, u in first) for k in ('input_tokens', 'output_tokens'))
        print(f"the first question: papers it said no to: {said_no}; of the {len(none)} that are none it let through {sum(e in queued for e in none)}; tokens: {asked_in} in, {asked_out} out")
        batches = []
        while True:
            mails, _ = papers.pending(db, stamp, papers.areas(accounts))
            if not mails:
                break
            batches.append(mails)
            papers.answered(db, mails, {m['id']: [] for m in mails}, stamp)  # read further down
    prompts = [papers.prompt(m, 'Alex Owner', 'Dutch') for m in batches]
    into, out = PRICES[a.model]
    print(f'{len(batches)} calls, about ${cost(a.model, prompts, 2500):.3f} at list price')
    if a.prompts:
        Path(a.prompts).write_text(json.dumps(prompts, ensure_ascii=False), encoding='utf-8')
    if a.price or a.prompts:
        return
    if not a.again and cost(a.model, prompts, 12000) > a.dollars:
        sys.exit('over --dollars')
    if a.again:
        replies = json.loads(Path(a.again).read_text(encoding='utf-8'))['replies']
    else:
        replies = answers(a.model, prompts)
    found = {}
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        for mails, (text, _) in zip(batches, replies):
            read = papers.parse(text, mails, 'Alex Owner')
            found.update(read or {})
            papers.answered(db, mails, read, stamp)
    while rows.settle(store, accounts, TODAY):
        pass
    with store.connect() as db:
        held = [({p['event'] for p in json.loads(r['said'])['papers']}, json.loads(r['said'])) for t in ('admin_buys', 'admin_contracts') for r in db.execute(f'SELECT said FROM {t}')]

    asked = got = right = given = good = 0
    left_open = []  # a sign several currencies share, kept as written: said to be unclear, so neither right nor wrong
    wrong, by_lang, tally = [], defaultdict(lambda: [0, 0]), {'field': defaultdict(lambda: [0, 0, 0]), 'language': defaultdict(lambda: [0, 0, 0])}
    for e, c in by_event.items():
        ps = [flat(x) for x in found.get(e, ())]
        if not c['want']:
            wrong += [f"{c['id']} {c['lang']}: kept, but it is none: {ps}"] if ps else []
            continue
        asked += 1
        by_lang[c['lang']][1] += 1
        if not ps:
            wrong.append(f"{c['id']} {c['lang']}: nothing found")
            for k in c['want']:
                tally['field'][k][1] += 1
                tally['language'][c['lang']][1] += 1
            continue
        got += 1
        by_lang[c['lang']][0] += 1
        best = max(ps, key=lambda x: sum(same(k, x.get(k), v, bare) for k, v in c['want'].items()))
        for k, v in c['want'].items():
            value = best.get(k)
            if k == 'currency' and value != v and v in SHARED.get(value, ()):
                left_open.append(c['id'])
                continue
            if k in SUMS:
                given += value is not None
                right += value is not None and same(k, value, v, bare)
            good += same(k, value, v, bare)
            at = 0 if same(k, value, v, bare) else 1 if value in (None, 0) else 2
            tally['field'][k][at] += 1
            tally['language'][c['lang']][at] += 1
            if not same(k, value, v, bare):
                wrong.append(f"{c['id']} {c['lang']}: {k} is {v}, read {value}")
    fields = sum(len(c['want']) for c in cases if c['want'])
    row_of = {e: c['row'] for e, c in by_event.items() if c['row']}
    together = {frozenset(x) for events, _ in held for x in combinations(sorted(events & row_of.keys()), 2)}
    want = {frozenset((x, y)) for x, y in combinations(sorted(row_of), 2) if row_of[x] == row_of[y]}
    mixed = [events for events, _ in held if len({row_of.get(e) for e in events}) > 1]
    proof = {e for e, c in by_event.items() if (c['want'] or {}).get('role') == 'receipt' or c.get('paid')}  # paid: an order that says it was paid
    unproven = [r for events, r in held if r.get('paid') and not events & proof]
    usage = [u for _, u in replies]
    spent = [sum(u.get(k, 0) for u in usage) for k in ('input_tokens', 'output_tokens')]
    print(f"papers found: {got}/{asked} = {got / asked:.1%}   (bar 90%); of the {asked - len(missed) - len(said_no)} the reader was given: {got}")
    print(f"amounts, currencies and days right, of those given: {right}/{given} = {right / max(given, 1):.1%}   (bar 97%)")
    print(f"currency left open, with the sign as written: {len(left_open)} {left_open}")
    fields -= len(left_open)
    print(f"all fields as wanted: {good}/{fields} = {good / fields:.1%}")
    print(f"rows that mix two purchases: {len(mixed)} of {len(held)}   (bar 1%)")
    print(f"pairs brought together: {len(together & want)}/{len(want)}")
    print(f"called paid without proof: {len(unproven)}   (bar 0)")
    print(f"tokens: {spent[0]} in, {spent[1]} out, {sum(spent) // max(len(queued), 1)} a mail: ${(spent[0] * into + spent[1] * out) / 1e6:.4f}")
    for events, r in held:
        if r in unproven:
            print('paid without proof:', sorted(by_event[e]['id'] for e in events), r['paid'])
    print('found by language: ' + ', '.join(f'{k} {x}/{y}' for k, (x, y) in sorted(by_lang.items())))
    for name, counts in tally.items():
        print(f'by {name} (right, missing, wrong): ' + ', '.join(f'{k} {x[0]}/{x[1]}/{x[2]}' for k, x in sorted(counts.items())))
    print('\n'.join(wrong))
    for x, y in sorted(map(sorted, want - together)):
        print(f"apart, but one: {by_event[x]['id']} and {by_event[y]['id']}")
    for events in mixed:
        print('mixed:', sorted(by_event[e]['id'] for e in events))
    if a.out and not a.again:
        write(a, replies)


if __name__ == '__main__':
    main()
