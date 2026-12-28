"""Does a parcel leave On its way when it came, and only then (machine/admin/lines.py, same.py)? 28 made-up orders in 12 languages, read on
2026-06-20: 12 that came, 6 of them with no message that says so, 10 that are really open, 6 that never are a parcel. With --blind: 66 orders in 22 languages, by someone who
knew neither the rules nor the code. README.md has the results.

    python3 evals/admin-papers/came.py read prompts.json
    python3 evals/admin-papers/run.py --ask prompts.json --out papers.json    # where the key is
    python3 evals/admin-papers/came.py go papers.json"""
import json
import sys
from pathlib import Path

import same as one

TODAY = '2026-06-20'


def main():
    global SET
    SET = 'cases-came-blind.json' if '--blind' in sys.argv else 'cases-came-blind2.json' if '--blind2' in sys.argv else 'cases-came.json'
    one.SET = SET
    one.OWNER[SET] = 'Robin Owner' if SET == 'cases-came.json' else ''  # the blind set greets another buyer in each language
    one.score = lambda *_: None  # its own is of orders with several senders
    step, file, *more = [a for a in sys.argv[1:] if not a.startswith('--')]
    from machine.admin import page, papers, rows, same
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
        way, maybe = ({r['id'] for r in page.section(db, kind, TODAY)['rows']} for kind in ('way', 'maybe'))
        of = {}
        for r in db.execute('SELECT u.row_id,u.event_id,b.said FROM admin_uses u JOIN admin_buys b ON b.id=u.row_id'):
            of.setdefault(by[r['event_id']]['order'], {})[r['row_id']] = json.loads(r['said'])
    every, counts = {c['order']: c for c in by.values()}, {}
    for order, c in sorted(every.items()):
        held = of.get(order, {})
        states = {i.get('state') for r in held.values() for i in r.get('parcels', ())}
        is_ = 'way' if way & set(held) else 'maybe' if maybe & set(held) else 'arrived' if 'delivered' in states else 'nowhere'
        counts[c['truth'], is_] = counts.get((c['truth'], is_), 0) + 1
        if is_ != {'open': 'way', 'came': 'arrived', 'never': 'nowhere'}[c['truth']]:
            print(f" {c['truth']} -> {is_}", order, c['lang'], '|', c['why'], '|', [[(i.get('state'), i.get('expected'), (i.get('at') or '')[:10], i.get('by')) for i in r.get('parcels', ())] for r in held.values()])
    for truth in ('came', 'open', 'never'):
        print(truth, sum(n for (t, _), n in counts.items() if t == truth), {is_: counts.get((truth, is_), 0) for is_ in ('way', 'maybe', 'arrived', 'nowhere')})
    bad = counts.get(('open', 'arrived'), 0) + counts.get(('open', 'nowhere'), 0)
    print('open, but marked as arrived or gone (bar: 0):', bad)

if __name__ == '__main__':
    main()
