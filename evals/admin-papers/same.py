"""One order, one row (machine/admin/same.py): 44 orders over marketplaces, their sellers, parcel companies and payment services in eight
languages, among 26 pairs that look alike and are two orders. All of them in one mailbox, all names made up. README.md has the bar and results.

    python3 evals/admin-papers/same.py read prompts.json                 # what the reader is asked
    python3 evals/admin-papers/run.py --ask prompts.json --out papers.json         # where the key is
    python3 evals/admin-papers/same.py go papers.json said.json questions.json     # the pairs plain code can't tell, or the score when none is left
    python3 evals/admin-papers/run.py --ask questions.json --out more.json         # its replies go at the end of said.json, and go again

--fresh and --written: the second and third set."""
import hashlib
import json
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals')]
SET, STAMP = 'cases-same.json', '2026-06-20T09:00:00+00:00'
OWNER = {'cases-same.json': 'Alex Owner', 'cases-same-fresh.json': 'Sam Owner', 'cases-same-written.json': 'Robin Owner', 'cases-same-last.json': 'Kim Owner'}  # as the mails greet them
ACCOUNTS = [{'id': 'home', 'service': 'gmail', 'email': 'alex@home.example', 'boundary': 'personal'}]


def mailbox():
    from machine.admin import papers
    from machine.main import Store
    frozen = dict(reversed(line.split('  ', 1)) for line in (HERE / 'FROZEN').read_text().splitlines())
    if hashlib.sha256((HERE / SET).read_bytes()).hexdigest() != frozen[SET]:
        sys.exit(f'{SET} is not as it was frozen')
    cases = json.loads((HERE / SET).read_text(encoding='utf-8'))
    folder = tempfile.TemporaryDirectory()
    store = Store(Path(folder.name) / 'events.sqlite')
    store.commit_page('home', None, [{'account_id': 'home', 'source_id': f"s{c['id']}", 'kind': 'gmail.message', 'occurred_at': f"{c['on']}T{8 + c['id'] // 60:02d}:{c['id'] % 60:02d}:00+00:00", 'title': c['title'],
                                      'body': c['body'], 'deleted': False, 'metadata': {'from': c['from'], "labels": c.get("labels") or ["INBOX"], "thread_id": f"s{c['id']}", **c.get("meta", {})}} for c in cases], record_sync=False)
    with store.connect() as db:
        of = {int(r[1][1:]): r[0] for r in db.execute('SELECT id,source_id FROM events')}
        rows = {r['id']: r for r in db.execute('SELECT id,account_id,kind,occurred_at,title,body,metadata FROM events')}
        mails = [papers.mail(db, rows[of[c['id']]]) for c in cases]
    return folder, store, {of[c['id']]: c for c in cases}, [mails[i:i + papers.MAILS] for i in range(0, len(mails), papers.MAILS)]


def worked_out(store, batches, replies):
    from machine.admin import papers, rows, same, sieve
    given = json.loads(Path(replies).read_text(encoding='utf-8'))['replies']
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        sieve.collect(db, ({}, [(r[0], r[1], 2) for r in db.execute('SELECT id,occurred_at FROM events').fetchall()]), STAMP)
        left = []
        while given:
            if not batches:
                batches, left = [left[i:i + papers.MAILS] for i in range(0, len(left), papers.MAILS)], []
            mails, (text, _) = batches.pop(0), given.pop(0)
            found = papers.parse(text, mails, OWNER[SET]) or {}
            papers.answered(db, mails, found, STAMP)
            left += [m for m in mails if m['id'] not in found]
        if left:
            print(f'{len(left)} mails without an answer: ask them again (read, with the papers file)')
        begun = papers.state(db, 'same-began', '1')
        assert begun
    settle(store, rows, None)
    with store.connect() as db:
        return score(db, store, 'before'), same


def settle(store, rows, same):
    while rows.settle(store, ACCOUNTS, STAMP[:10]) or same and round_(store, same):
        pass


def round_(store, same):
    from machine.admin import papers
    with store.connect() as db:
        marks, found, then = same.look(db, papers.areas(ACCOUNTS))
    if marks:
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            same.note(db, marks, found, then)
    return bool(marks)


BY = {}


def score(db, store, when, tell=False):
    held = {}
    for r in db.execute('SELECT u.row_id,u.event_id FROM admin_uses u JOIN admin_buys b ON b.id=u.row_id'):
        held.setdefault(r['row_id'], set()).add(r['event_id'])
    orders = defaultdict(set)
    for e, c in BY.items():
        orders[c['order']].add(e)
    row_of = {e: i for i, es in held.items() for e in es}
    one = [o for o, es in orders.items() if o[0] == 'S' and len({row_of.get(e) for e in es}) == 1 and row_of.get(next(iter(es)))]
    mixed = [sorted({BY[e]['order'] for e in es}) for es in held.values() if len({BY[e]['order'] for e in es}) > 1]
    all_ = [o for o in orders if o[0] == 'S']
    print(f'{when}: {len(one)} of {len(all_)} orders are one row = {len(one) / len(all_):.1%} (bar 95%); rows that mix two orders: {len(mixed)} (bar 0) {mixed}; {len(held)} rows')
    if tell:
        from machine.admin import same
        maybe = same.maybe(db)
        for o in all_:
            if o not in one:
                print(' apart', o, [[BY[e]['title'][:50] for e in es if e in orders[o]] for i, es in held.items() if es & orders[o]], [BY[e]['title'] for e in orders[o] if e not in row_of], 'asks the owner' if any(row_of.get(e) in maybe for e in orders[o]) else '')
        print(' the owner is asked about', len({frozenset(x) for x in maybe.items()}), 'pairs:', sorted({tuple(sorted({BY[e]['order'] for i in x for e in held[i]})) for x in maybe.items()}))
        print(' by language:', dict(sorted(Counter(BY[next(iter(orders[o]))]['lang'] for o in one).items())))
        for o in one:
            r = json.loads(db.execute('SELECT said FROM admin_buys WHERE id=?', (row_of[next(iter(orders[o]))],)).fetchone()[0])
            print('  ', o, '|', r['supplier'], '|', [i['name'] for i in r.get('items', ())], '|', r.get('total'), '|', [p.get('state') for p in r.get('parcels', ())], '|', bool(r.get('paid')), r.get('return'))


def main():
    global SET
    for name in ('fresh', 'written', 'last'):
        if f'--{name}' in sys.argv:
            sys.argv.remove(f'--{name}')
            SET = f'cases-same-{name}.json'
    step, *files = sys.argv[1:]
    from machine.admin import papers, rows, same
    _folder, store, by, batches = mailbox()
    BY.update(by)
    if step == 'read':
        if len(files) > 1:  # only what the first replies left out, as the app does
            given = json.loads(Path(files[1]).read_text(encoding='utf-8'))['replies']
            left = [m for mails, (text, _) in zip(batches, given) for found in [papers.parse(text, mails, OWNER[SET]) or {}] for m in mails if m['id'] not in found]
            batches = [left[i:i + papers.MAILS] for i in range(0, len(left), papers.MAILS)]
        prompts = [papers.prompt(m, OWNER[SET], 'Dutch') for m in batches]
        return Path(files[0]).write_text(json.dumps(prompts, ensure_ascii=False), encoding='utf-8')
    worked_out(store, batches, files[0])
    settle(store, rows, same)
    with store.connect() as db:
        score(db, store, 'plain code')
    said = json.loads(Path(files[1]).read_text(encoding='utf-8')) if Path(files[1]).exists() else []  # a list of replies for each round
    if said:
        print('tokens of the questions:', sum(u.get('input_tokens', 0) + u.get('output_tokens', 0) for r in said for _, u in r))
    for turn in range(9):
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            pairs = same.asking(db, papers.areas(ACCOUNTS), 999)
            parts = [pairs[i:i + same.PAIRS] for i in range(0, len(pairs), same.PAIRS)]
            if not pairs:
                break
            print('asked about', [(BY[a]['order'], BY[b]['order']) for a, b, *_ in pairs])
            if turn >= len(said):
                Path(files[2]).write_text(json.dumps([same.question(p) for p in parts], ensure_ascii=False), encoding='utf-8')
                print('more to ask')
                return
            for a, b, *_ in pairs:
                papers.state(db, same._name(a, b), papers.state(db, same._name(a, b)).replace('ask 0', 'ask 1'))
            for p, (reply, _) in zip(parts, said[turn], strict=True):
                same.answered(db, p, reply)
        settle(store, rows, same)
    with store.connect() as db:
        score(db, store, 'with the question', True)


if __name__ == '__main__':
    main()
