"""Bills and receipts, apart from what was bought (flag `admin`): a purchase of which only invoices or receipts came, with no thing named, no order and no
parcel (admin_lines 'bill', lines.py). One of a company that has one line under Subscriptions stands in that line; the others are the tab Bills,
one line per company, split by who pays as the subscriptions are (payers.py). Search and Ask find each of them."""
import datetime as dt
import json

from machine.admin import alike, papers, payers, payments, rates, subs
from machine.admin.checks import sums_meet

READ = 1000     # the newest that are looked at
SHOWN = 12      # of one company
NEAR = 15       # days: a bill of the same amount as a payment so close to it is that payment's


def _paid(line, bill, used):
    """Whether a bill is a payment of this line: close to it, or weeks before one that has no invoice yet, each once (used)."""
    if not bill.get('total'):
        return False
    same = [(payments.paid_on(c), c) for c in line['every'] if c['total'] == bill['total'] and sums_meet({(c['currency'], 0)}, {(bill['currency'], 0)})]
    away = lambda on: (dt.date.fromisoformat(on) - dt.date.fromisoformat(bill['at'])).days  # noqa: E731
    if any(abs(away(on)) <= NEAR or abs(away(c['on'])) <= NEAR for on, c in same):
        return True
    late = next((c for on, c in same if not c.get('billed') and 0 < away(on) <= payments.LATE and c['event'] not in used), None)
    if late:
        used.add(late['event'])
    return bool(late)


def _count(group, bill, have):
    if bill.get('total') and (month := next((m for m in (group or {}).get('months', ()) if m[0] == bill['at'][:7]), None)):
        if (more := rates.turn(bill['total'], bill['currency'], group['currency'], have)) is not None:
            month[1] = format(rates.Decimal(month[1]) + more, '.2f')


def section(db, listed, accounts=(), owner=''):
    """{rows: [{id, name, payer, n, bills: [{event, at, total, currency}]}], n, groups: [{id, name, n}]} as subs.section, one row per company, the newest bill first. Those of a company in `listed`
    (subs.section) go into its line there and count in its group's month; the bill of a payment that is listed already is one more email of it."""
    held = subs._keys(db, [{'id': r['id'], 'kind': 'purchase', 'row': json.loads(r['said'])} for r in db.execute(
        "SELECT b.id,b.said FROM admin_lines l JOIN admin_buys b ON b.id=l.row_id WHERE l.section='bill' ORDER BY l.until DESC LIMIT ?", (READ,))])
    who, lines, found = payers.Payers(db, accounts, owner), {}, {}
    for line in listed['rows']:
        for key in {papers.supplier_key(line.get('supplier') or ''), papers.supplier_key(line['name'])} - {''}:
            lines.setdefault((line['payer'], key), []).append(line)
    used, groups, have = set(), {g['id']: g for g in listed['groups']}, rates.held(db)
    for r in held:
        row = r['row']
        row.update(payers.side(db, row.get('supplier')))
        if who.own(r):  # an invoice the owner sent
            continue
        area, key = who.group(r), papers.supplier_key(row.get('supplier') or '')
        bill = {'event': row['papers'][-1]['event'], 'at': row['bought_on'], **{k: row[k] for k in ('total', 'currency') if row.get(k)}}
        line = lines.get((area, key), ())
        if len(line) == 1 and not (bill.get('total') and alike.odd(rates.Decimal(bill['total']), [rates.Decimal(c['total']) for c in line[0]['every'] if c['currency'] == bill['currency']])):
            into = line[0]
            if _paid(into, bill, used):
                into['papers'] = [*into['papers'], {**row['papers'][-1]}]
                continue
            _count(groups.get(area), bill, have)
        else:
            into = found.setdefault(area, {}).setdefault(key, {'id': r['id'], 'name': papers.shown_name(row.get('supplier') or ''), 'n': 0})
            into['n'] += 1
        if len(into.setdefault('bills', [])) < SHOWN:
            into['bills'].append(bill)
    for g in listed['groups']:  # with its bills in, so the line over the graph is what the bars come to
        g.update(payers.spent(g['months']))
    for line in listed['rows']:
        del line['every']  # all its payments, not only the ones it shows: not sent
    order = [*(i for i in who.ids if i in found), *(i for i in found if i not in who.ids)]
    out = [{**c, 'payer': i} for i in order for c in found[i].values()]
    return {'rows': out, 'n': len(out), 'groups': [{'id': i, 'name': groups.get(i, {}).get('name', ''), 'n': len(found[i])} for i in order]}
