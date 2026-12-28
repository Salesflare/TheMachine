"""Does a parcel leave On its way when it came, and only then (machine/admin/lines.py, same.py)? 28 made-up orders in 12 languages, read on
2026-06-20: 12 that came, 6 of them with no message that says so, 10 that are really open, 6 that never are a parcel. README.md has the results.

    python3 evals/admin-papers/came.py read prompts.json
    python3 evals/admin-papers/run.py --ask prompts.json --out papers.json    # where the key is
    python3 evals/admin-papers/came.py go papers.json"""
import json
import sys
from pathlib import Path

import same as one

SET, TODAY = 'cases-came.json', '2026-06-20'


def main():
    one.SET = SET
    one.OWNER[SET] = 'Robin Owner'
    one.score = lambda *_: None  # its own is of orders with several senders
    step, file, *more = sys.argv[1:]
    from machine.admin import lines, papers, rows, same
    folder, store, by, batches = one.mailbox()
    one.BY.update(by)
    if step == 'read':
        if more:
            given = json.loads(Path(more[0]).read_text(encoding='utf-8'))['replies']
            left = [m for mails, (text, _) in zip(batches, given) for found in [papers.parse(text, mails, one.OWNER[SET]) or {}] for m in mails if m['id'] not in found]
            batches = [left[i:i + papers.MAILS] for i in range(0, len(left), papers.MAILS)]
        return Path(file).write_text(json.dumps([papers.prompt(m, one.OWNER[SET], 'Dutch') for m in batches], ensure_ascii=False), encoding='utf-8')
    one.worked_out(store, batches, file)
    one.settle(store, rows, same)
    with store.connect() as db:
        shown = {r[0] for r in db.execute("SELECT row_id FROM admin_lines WHERE section='way' AND until>=?", (TODAY,))}
        of = {}
        for r in db.execute('SELECT u.row_id,u.event_id,b.said FROM admin_uses u JOIN admin_buys b ON b.id=u.row_id'):
            of.setdefault(by[r['event_id']]['order'], {})[r['row_id']] = json.loads(r['said'])
    right = {'came': 0, 'open': 0, 'never': 0}
    every = {c['order']: c for c in by.values()}
    for order, c in sorted(every.items()):
        on = bool(shown & set(of.get(order, ())))
        ok = on == (c['truth'] == 'open')
        right[c['truth']] += ok
        if not ok:
            print(' wrong', order, c['lang'], c['truth'], '|', c['why'], '|', [[(i.get('state'), i.get('expected'), i.get('carrier')) for i in r.get('parcels', ())] for r in of.get(order, {}).values()])
    total = {t: sum(c['truth'] == t for c in every.values()) for t in right}
    print(f"came and gone from On its way: {right['came']}/{total['came']}; open and still there: {right['open']}/{total['open']} (bar: all); never a parcel and not there: {right['never']}/{total['never']}")


if __name__ == '__main__':
    main()
