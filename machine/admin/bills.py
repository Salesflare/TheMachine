"""Bills and receipts, apart from what was bought (flag `admin`): a purchase of which only invoices or receipts came, with no thing named, no order and no
parcel (admin_lines 'bill', lines.py). One of a company that has one line under Subscriptions stands in that line; the others are the tab Other bills,
one line per company with what its bills of the past year come to, split by who pays as the subscriptions are (payers.py). Nothing on it is for the owner to keep up. Search and Ask find each of them."""
import datetime as dt
import json
from collections import Counter

from machine.admin import alike, late_files, papers, payers, payments, rates, subs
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


def _one_company(a, b):
    """Whether two names on bills are one company: the same name, one that is written longer on the same site, both the site's own, or one the owner's AI knows
    as the same (names.py). A portal's site alone never says so: it sends the bills of many."""
    if any(alike.same_name(x, y) for x in a['names'] for y in b['names']) or a['firms'] & b['firms']:
        return True
    return any(alike.part_of(x, y) or alike.part_of(y, x) or alike.own_site(s, x) and alike.own_site(s, y) for s in a['sites'] & b['sites'] for x in a['names'] for y in b['names'])


def _companies(units):
    """The bills of one name each ({names, sites, firms, bills}), those of one company together."""
    out = []
    for one in units:
        into = next((c for c in out if _one_company(c, one)), None)
        if not into:
            out.append(one)
            continue
        for k in ('names', 'sites', 'firms'):
            into[k] |= one[k]
        for k in ('bills', 'ids'):
            into[k] += one[k]
    return out


def _follow(found):
    """A company the owner moved to another group (payers.pin) goes there whole: a name of it no bill had before follows the others."""
    moved = [(area, u) for area, units in found.items() for u in units.values() if u['pin']]
    for area, units in found.items():
        for key, unit in list(units.items()):
            if not unit['pin'] and (to := next((a for a, u in moved if a != area and _one_company(u, unit)), None)):
                found[to][key] = units.pop(key)


def _comes_to(bills, own, have):
    """(what these bills come to, in which currency, how many aren't in it): in their own currency when it is one, else in the owner's (rates.py). Those without
    an amount, a currency or a rate aren't in it."""
    codes = {b.get('currency') for b in bills if b.get('total') and b.get('currency')}
    to = codes.pop() if len(codes) == 1 else own
    known = [x for b in bills if b.get('total') and (x := rates.turn(b['total'], b.get('currency'), to, have)) is not None]
    return format(sum(known), '.2f') if known else None, to, len(bills) - len(known)


def _since(today):
    """The first day of the twelve months payers.months has, the running one with them."""
    return f'{int(today[:4]) - 1}-{int(today[5:7]) + 1:02d}-01' if today[5:7] != '12' else f'{today[:4]}-01-01'


def _files(db, events):
    """Which of these messages have a file."""
    return {r[0] for r in db.execute('SELECT DISTINCT event_id FROM attachment_files WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(list(events)),))}


def _all(db, limit):
    return subs._keys(db, [{'id': r['id'], 'kind': 'purchase', 'row': json.loads(r['said'])} for r in db.execute(
        "SELECT b.id,b.said FROM admin_lines l JOIN admin_buys b ON b.id=l.row_id WHERE l.section='bill' ORDER BY l.until DESC LIMIT ?", (limit,))])


def _unit(db, found, area, key, r):
    """The bills of one name, with this one's name, site and firm in it."""
    row, name = r['row'], papers.shown_name(r['row'].get('supplier') or '')
    unit = found.setdefault(area, {}).setdefault(key, {'ids': [r['id']], 'pin': payers.pin(db, row.get('supplier')), 'names': set(), 'sites': set(), 'firms': set(), 'bills': [], 'said': Counter()})
    unit['names'].add(name)
    unit['said'][name] += 1
    unit['sites'] |= set(row.get('sites', ()))
    unit['firms'] |= {papers.supplier_key(row['firm'])} - {''} if row.get('firm') else set()
    return unit


def who_pays(db, accounts=(), owner=''):
    """({the id of a subscription, contract or bill: who pays}, {the name of a company the owner moved: who pays}), as the page has it, worked out from all of
    them. Whoever may see only some of their messages asks here first: what moves a company can be on one they don't see."""
    who, found = payers.Payers(db, accounts, owner), {}
    out, every = subs.who_pays(db, who), _all(db, -1)
    for r in every:
        r['row'].update(payers.side(db, r['row'].get('supplier')))
        r['name'] = papers.supplier_key(r['row'].get('supplier') or '')
        r['unit'] = _unit(db, found, who.group(r), r['name'], r)
    before = {id(u): area for area, units in found.items() for u in units.values()}
    _follow(found)
    after = {id(u): area for area, units in found.items() for u in units.values()}
    out.update({r['id']: after[id(r['unit'])] for r in every})
    return out, {r['name']: out[r['id']] for r in every if r['name'] and (r['unit']['pin'] or before[id(r['unit'])] != out[r['id']])}


def section(db, listed, accounts=(), owner='', today='9999-12-31', seen=None, of=None):
    """{rows: [{id, of, name, payer, n, total, currency, missing, bills: [{event, at, total, currency}]}], n, groups: [{id, name, n, past, currency, missing}]} as subs.section, one row
    per company with a bill in the past year: what those come to and how many they are, and its newest ones, older ones too. Those of a company in `listed` (subs.section) go into its line there and count in its group's month;
    the bill of a payment that is listed already is one more email of it. A message with no amount, number or file is no bill, only word of one. seen, of: as in subs.section;
    with them no company is left out, and a line has all its bills in `all_bills`, each with the day it was paid when a proof is there."""
    held = _all(db, READ if of is None else -1)
    who, lines, found = payers.Payers(db, accounts, owner), {}, {}
    for line in listed['rows']:
        for key in {papers.supplier_key(line.get('supplier') or ''), papers.supplier_key(line['name'])} - {''}:
            lines.setdefault((line['payer'], key), []).append(line)
    used, groups, have, own, since = set(), {g['id']: g for g in listed['groups']}, rates.held(db), payers.home(db), _since(today)
    filed, late = _files(db, [p['event'] for r in held if not r['row'].get('total') for p in r['row']['papers']]), late_files.waiting(db)
    for r in held:
        row = r['row']
        row.update(payers.side(db, row.get('supplier')))
        if who.own(r) or seen is not None and not seen(r):  # an invoice the owner sent
            continue
        events = {p['event'] for p in row['papers']}
        if not row.get('total') and not row.get('number') and not events & filed and not row.get('set'):
            continue
        area, key = (of or {}).get(r['id']) or who.group(r), papers.supplier_key(row.get('supplier') or '')
        bill = {'event': row['papers'][-1]['event'], 'at': row['bought_on'], **{k: row[k] for k in ('total', 'currency') if row.get(k)}, **({'waits': True} if not row.get('total') and events & late else {}),
                **({'paid': row['paid']['on']} if of is not None and row.get('paid') else {})}
        line = lines.get((area, key), ())
        if len(line) == 1 and not (bill.get('total') and alike.odd(rates.Decimal(bill['total']), [rates.Decimal(c['total']) for c in line[0]['every'] if c['currency'] == bill.get('currency')])):
            into = line[0]
            if _paid(into, bill, used):
                into['papers'] = [*into['papers'], {**row['papers'][-1]}]
                continue
            _count(groups.get(area), bill, have)
            if of is not None:
                into.setdefault('all_bills', []).append(bill)
            if len(into.setdefault('bills', [])) < SHOWN:
                into['bills'].append(bill)
        else:
            _unit(db, found, area, key, r)['bills'].append(bill)
    for g in listed['groups']:  # with its bills in, so the line over the graph is what the bars come to
        g.update(payers.spent(g['months']))
    for line in listed['rows']:
        del line['every']  # all its payments, not only the ones it shows: not sent
    _follow(found)
    order, rows, heads = [*(i for i in who.ids if i in found), *(i for i in found if i not in who.ids)], [], []
    for area in order:
        several = _companies(list(found[area].values()))
        for c in several:
            c['bills'].sort(key=lambda b: b['at'], reverse=True)
            c['year'] = [b for b in c['bills'] if b['at'] >= since]
        several = sorted((c for c in several if c['year'] or of is not None), key=lambda c: c['bills'][0]['at'], reverse=True)
        for c in several:
            total, code, missing = _comes_to(c['year'], own, have)
            rows.append({'id': c['ids'][0], 'payer': area, 'name': max(c['said'], key=lambda n: (c['said'][n], -len(n))), 'n': len(c['year']), 'bills': c['bills'][:SHOWN],
                         **({'total': total, 'currency': code} if total else {}), **({'missing': missing} if missing else {}), **({'of': c['ids'][1:]} if c['ids'][1:] else {}),
                         **({'all_bills': c['bills']} if of is not None else {})})
        past, _, missing = _comes_to([*(b for c in several for b in c['year']), {'total': '0', 'currency': own}] if own else [], own, have)
        if several:
            heads.append({'id': area, 'name': groups.get(area, {}).get('name', ''), 'n': len(several), **({'past': past, 'currency': own} if past and float(past) else {}), **({'missing': missing} if missing else {})})
    return {'rows': rows, 'n': len(rows), 'groups': heads}
