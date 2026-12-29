"""Does Admin's list hold only what belongs there, under the name people use (machine/admin/names.py, rows.py)? 55 made-up mails about 36 things in 16
languages: plans billed by an app store or a payment service, one product under several legal names, one that stopped, loose invoices and
top-ups, mail that isn't what it says, vouchers to spend and ones that aren't, and purchases with and without a named thing.
Written by who wrote the rules. README.md has the results.

    python3 evals/admin-papers/sorted.py read prompts.json                 # then run.py --ask prompts.json --out papers.json, where the key is
    python3 evals/admin-papers/sorted.py names papers.json names.json [names-1.json ...]   # the next question about the lines; ask it the same way
    python3 evals/admin-papers/sorted.py go papers.json [names-1.json ...]"""
import json
import sys
from pathlib import Path

import same as one

SET, TODAY = 'cases-sorted.json', '2026-06-20'


def main():
    one.SET, one.OWNER[SET], one.score = SET, '', lambda *_: None
    step, file, *more = sys.argv[1:]
    from machine.admin import papers, payers, rows, same, subs
    from machine.admin import page
    folder, store, by, batches = one.mailbox()
    one.BY.update(by)
    if step == 'read':
        return Path(file).write_text(json.dumps([papers.prompt(m, '', 'English') for m in batches], ensure_ascii=False), encoding='utf-8')
    one.worked_out(store, batches, file)
    one.settle(store, rows, same)
    out = more.pop(0) if step == 'names' else None
    tidy(store, papers)
    one.settle(store, rows, same)
    for reply in more:
        from machine.admin import names
        text, _ = json.loads(Path(reply).read_text(encoding='utf-8'))['replies'][0]
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            lines, given, _gone = names.asking(db)
            names.answered(db, lines, given, text)
        one.settle(store, rows, same)
    if out:
        from machine.admin import names
        with store.connect() as db:
            lines, given, _gone = names.asking(db)
        print(len(lines), 'lines')
        return Path(out).write_text(json.dumps([names.question(lines, given)] if lines else [], ensure_ascii=False), encoding='utf-8')
    score(store, by, subs, page)


def tidy(store, papers):
    if hasattr(papers, 'aside'):  # not in the version before
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            papers.note(db, papers.aside(db)[0], {'off': 'mail'})


def score(store, by, subs, page):
    from machine.admin import documents
    with store.connect() as db:
        uses = {}
        for r in db.execute('SELECT row_id,event_id FROM admin_uses'):
            uses.setdefault(r['row_id'], set()).add(by[r['event_id']]['line'])
        listed = {r['id']: r for r in subs.section(db, TODAY, 99, one.ACCOUNTS)['rows']}
        docs = {r['id']: r for r in documents.section(db, TODAY, 99)['rows']}
        buys = {r['id']: json.loads(r['said']) for r in db.execute('SELECT id,said FROM admin_buys')}
    truth, good, kinds = {c['line']: c for c in by.values()}, {}, {}
    for line, c in truth.items():
        mine = {i for i, of in uses.items() if line in of}
        s, d, b = mine & set(listed), mine & set(docs), mine & set(buys)
        want = c['truth']
        shown = [listed[i]['name'] for i in s] + [docs[i]['name'] for i in d] + [' '.join(x['name'] for x in buys[i].get('items', ())) or '-' for i in b]
        right = {'subs': len(s) == 1 and not b, 'gone': not s, 'all': not s and not d and len(b) == 1, 'fake': not (s or d or b), 'voucher': len(d) == 1 and not s,
                 'none': not (s or d), 'named': len(b) == 1 and any(n.casefold() in shown[0].casefold() for n in c['name']), 'nameless': len(b) == 1 and shown == ['-']}[want]
        called = want not in ('subs',) or right and any(shown[0].casefold() == n.casefold() or n in shown[0] and want == 'subs' and line in ('A4', 'A5') for n in c['name'])
        kinds.setdefault(want, []).append((right, called))
        if not right or not called:
            print(f" {line} {c['lang']} {want}:", f'{len(s)} subscriptions, {len(d)} documents, {len(b)} purchases', shown)
    for want, got in kinds.items():
        print(want, f'{sum(r for r, _ in got)} of {len(got)} right' + (f', {sum(c for _, c in got)} with the right name' if want == 'subs' else ''))
    print('lines on the list', len(listed), '| all right', sum(r and c for g in kinds.values() for r, c in g), 'of', len(truth))


if __name__ == '__main__':
    main()
