"""Finding Admin's rows for a question (Ask): by the words of what was bought and where, by kind and by days, with the sums
worked out by plain code: each currency apart, and never by the model.

What the question wants comes from Ask's own first turn (`bought`, machine/search/ask.py plan_prompt): {"kind", "words"}.
Each line cites the message it rests on (the invoice when it asks for one), so the answer opens that."""
import datetime as dt
import json
from decimal import Decimal

from machine.admin import papers as admin_papers, payments, subs
from machine.admin.checks import SHARED
from machine.search import passages

KINDS = ('purchase', 'subscription', 'utility', 'parcel', 'warranty', 'document')
ROWS = 8          # rows one answer reads
READ = 600        # rows a question without words reads at most, newest first: a year of a busy buyer
STATES = {'shipped': 'on its way', 'out': 'out for delivery', 'pickup': 'waits at a pickup point', 'delayed': 'delayed', 'problem': 'has a problem',
          'delivered': 'delivered', 'returned': 'sent back'}
PER = {'week': 'a week', 'month': 'a month', 'quarter': 'every three months', 'halfyear': 'every six months', 'year': 'a year'}
HOW = {'stated': 'as the message says', 'worked out': 'worked out by The Machine', 'owner': 'set by the owner'}


def _rows(db, ids):
    want = json.dumps(list(ids))
    out = [{'id': r['id'], 'kind': 'purchase', 'day': r['bought_on'], 'row': json.loads(r['said'])} for r in
           db.execute('SELECT id,bought_on,said FROM admin_buys WHERE id IN (SELECT value FROM json_each(?))', (want,))]
    out += [{'id': r['id'], 'kind': r['kind'], 'day': r['next_on'] or '', 'row': json.loads(r['said'])} for r in
            db.execute('SELECT id,kind,next_on,said FROM admin_contracts WHERE id IN (SELECT value FROM json_each(?))', (want,))]
    return out


def _words(row):
    """What a row is called by, as plain word forms."""
    return {'who': set(passages.stems(' '.join((row.get('supplier') or '', row.get('plan') or '', row.get('utility') or '')))),
            'what': set(passages.stems(' '.join(f"{i['name']} {i.get('is', '')}" for i in row.get('items', ()))))}


def by_words(db, words, among=None, most=None):
    """The rows whose supplier, plan or items have these words, each with how many it has, by the papers' hashed words.
    among: rows -> those that may be seen here, before anything is ranked or cut at `most`."""
    stems = list(dict.fromkeys(w for w in passages.stems(' '.join(words)) if len(w) > 1))[:16]
    if not stems:
        return [], False
    refs = [admin_papers.hashed(db, 'w', w) for w in stems]
    ids = [r[0] for r in db.execute('SELECT DISTINCT u.row_id FROM admin_refs r JOIN admin_papers p ON p.id=r.paper_id JOIN admin_uses u ON u.event_id=p.event_id '
                                    'WHERE r.ref_key IN (SELECT value FROM json_each(?)) LIMIT ?', (json.dumps(refs), -1 if among else (most or READ) + 1))]
    held, capped = _cut(_rows(db, ids), among, most)
    out = []
    for r in held:
        has = _words(r['row'])
        hits = len(set(stems) & has['who']) + len(set(stems) & has['what'])
        if hits:
            out.append({**r, 'hits': hits})
    return out, capped


def _cut(held, among, most=None):
    """(these rows, whether there are more than read): with among only those that may be seen here, the newest `most`."""
    most = most or READ
    if not among:
        return held, len(held) > most
    held = sorted(among(held), key=lambda r: _back(r['day']))
    return held[:most], len(held) > most


def _kind(r, kind):
    if kind == 'parcel':
        return bool(r['row'].get('parcels'))
    if kind == 'warranty':
        return bool(r['row'].get('warranty') or r['row'].get('return'))
    return not kind or r['kind'] == kind and not r['row'].get('only_parcel')


def search(db, bought, allowed, days=None, among=None):
    """(the rows a question is about, best first; their sums). allowed: the messages that may be read here, a function over
    event ids; a row shows only when every message it rests on may be. among: in its place, rows -> those that may be
    seen, asked before anything is ranked or cut (a connected AI's, ai_purchases.Seen). days: (first, last) day it asks about."""
    kind, words = bought.get('kind'), bought.get('words') or []
    first, last = (str(d) if d else None for d in days or (None, None))
    found, capped = by_words(db, words, among) if words else ([], False)
    if found or words and kind != 'document':  # "my gift cards" names no shop: all of them
        best = max((r['hits'] for r in found), default=0)
        found = [r for r in found if r['hits'] >= max(1, best - 1)]
        found = [r for r in found if _kind(r, kind)] or found  # "my phone contract" bought as a purchase is still the phone
    elif kind in ('subscription', 'utility', 'document'):
        found = _rows(db, [r[0] for r in db.execute('SELECT id FROM admin_contracts WHERE kind=? LIMIT ?', (kind, -1 if among else READ + 1))])
        found, capped = _cut(found, among)
    else:
        ids = db.execute('SELECT id FROM admin_buys WHERE bought_on>=? AND bought_on<=? ORDER BY bought_on DESC LIMIT ?',
                         ('' if kind in ('parcel', 'warranty') else first or '', last or '9999', -1 if among else READ + 1))
        found, capped = _cut(_rows(db, [r[0] for r in ids]), among)
        found = [r for r in found if _kind(r, kind)]
    if kind not in ('subscription', 'utility', 'warranty', 'parcel', 'document') and (first or last):
        found = [r for r in found if r['kind'] != 'purchase' or (first or '') <= r['day'] <= (last or '9999')]
    found = subs.once(db, found)
    # every message a row rests on, also those its own list no longer names
    uses, allowed = {}, (lambda events: events) if among else allowed
    for r in db.execute('SELECT row_id,event_id FROM admin_uses WHERE row_id IN (SELECT value FROM json_each(?))', (json.dumps([r['id'] for r in found]),)):
        uses.setdefault(r['row_id'], set()).add(r['event_id'])
    events = set().union(*uses.values()) if uses else set()
    may = set(allowed(sorted(events))) if events else set()
    found = [r for r in found if uses.get(r['id']) and uses[r['id']] <= may]
    if kind == 'parcel':  # what is still coming first
        found.sort(key=lambda r: (all(i.get('state') in ('delivered', 'returned') for i in r['row'].get('parcels', ())), _back(r['day'])))
    else:
        found.sort(key=lambda r: (-r.get('hits', 0), _back(r['day'])))
    return found, sums(found, (first, last), capped)


def _back(day):
    """Newest first within a sort that goes up."""
    return -(dt.date.fromisoformat(day).toordinal() if day else 0)


def sums(rows, days=(None, None), capped=False):
    """What the rows come to, by currency: purchases as bought, what came back apart, a contract's payments on the days
    asked about (a canceled one's too), and what the running ones cost a year. Never over currencies; a row without an
    amount is counted, and `partial` says there is more than was read."""
    first, last = days
    out = {'spent': {}, 'back': {}, 'yearly': {}, 'billed': {}, 'purchases': 0, 'contracts': 0, 'without': 0, 'partial': capped}

    def add(into, total, currency):
        out[into][currency] = out[into].get(currency, Decimal(0)) + Decimal(total)
    for r in rows:
        row = r['row']
        if r['kind'] == 'purchase':
            if row.get('canceled') or row.get('unconfirmed') or row.get('only_parcel'):
                continue
            out['purchases'] += 1
            if row.get('total') and row.get('currency'):
                add('spent', row['total'], row['currency'])
            else:
                out['without'] += 1
            for back in row.get('refunds', ()):
                if back['currency']:
                    add('back', back['total'], back['currency'])
            continue
        if r['kind'] == 'document':
            continue
        charges = row.get('charges', ())
        if first or last:
            for c in charges:
                on = payments.paid_on(c) if c.get('paid') else c['on']  # said as paid in that time
                if c['currency'] and (first or '') <= on[:10] <= (last or '9999'):
                    add('spent' if c.get('paid') else 'billed', c['total'], c['currency'])
            out['partial'] |= bool(row.get('more') and (first or '') < charges[0]['on'])
        if row.get('canceled') or row.get('quiet'):
            continue
        out['contracts'] += 1
        if row.get('yearly') and row['yearly']['currency']:
            add('yearly', row['yearly']['total'], row['yearly']['currency'])
        else:
            out['without'] += 1
    return out


def _money(amounts):
    """Sums as text: each currency apart, and what only has a sign several currencies share last, never added to one."""
    clear = [f'{currency} {total:.2f}' for currency, total in sorted(amounts.items()) if currency not in SHARED]
    return ' and '.join(clear + [f'apart from that "{sign}" {total:.2f} in messages that do not say which currency "{sign}" is'
                                 for sign, total in sorted(amounts.items()) if sign in SHARED])


def _amount(currency, total):
    if not currency:
        return f'{total} (no currency said)'
    return f'"{currency}" {total} (which currency is not said)' if currency in SHARED else f'{currency} {total}'


def sum_line(found, total):
    """The sums as one line the answer copies; '' for a single row."""
    contracts = [r for r in found if r['kind'] not in ('purchase', 'document')]
    if len(found) < 2 and not (contracts and (total['spent'] or total['billed'])):
        return ''
    parts, least = [], 'at least ' if total['partial'] else ''
    if total['spent']:
        parts.append(f"{total['purchases']} together: {least}{_money(total['spent'])}" if not contracts else f"paid in that time: {least}{_money(total['spent'])}")
    if total['billed']:
        parts.append(f"billed in that time without proof of payment: {least}{_money(total['billed'])}")
    if total['back']:
        parts.append(f"refunded: {_money(total['back'])}")
    if total['yearly']:
        parts.append(f"{total['contracts']} running contracts a year: {least}{_money(total['yearly'])}")
    if parts and total['without']:
        parts.append(f"{total['without']} without a known amount are not in it")
    return '; '.join(parts)


def _known(day):
    return f"{day['day']} ({HOW[day['how']]})" if day.get('day') else ''


def line(r):
    """A row as one line for the prompt: what the messages say, and which part The Machine worked out."""
    row, out = r['row'], []
    if r['kind'] == 'purchase':
        items = '; '.join(i['name'] + (f" x{i['qty']}" if i.get('qty') else '') + (f" {row.get('currency', '')} {i['price']}" if i.get('price') else '')
                          + (f", serial number {i['serial']}" if i.get('serial') else '') for i in row.get('items', ())[:6])
        out.append(f"{'email of' if row.get('bought_by') == 'mail' else 'bought'} {row['bought_on']}{',' if row.get('bought_by') == 'mail' else ''} at {row.get('supplier') or 'an unknown shop'}" + (f': {items}' if items else ''))
        if row.get('total'):
            out.append(f"total {_amount(row['currency'], row['total'])}")
        if row.get('paid'):
            out.append(f"paid{', email of' if row['paid'].get('by') == 'mail' else ''} {row['paid']['on']}")
        elif row.get('invoices'):
            out.append('invoice there, no proof of payment seen')
        out += [f"refunded {_amount(x['currency'], x['total'])}{', email of' if x.get('by') == 'mail' else ' on'} {x['on']}" for x in row.get('refunds', ())]
        out += ['canceled'] if row.get('canceled') else []
        out += ['not confirmed: ' + ('far more than this company usually costs' if row.get('odd') else 'only an invoice from a sender that sent nothing else')] if row.get('unconfirmed') else []
        for i in row.get('parcels', ())[:4]:
            state = 'went back to the shop, not delivered' if i.get('back') else STATES.get(i.get('state'), 'state not known')
            out.append(' '.join(x for x in ('parcel', i.get('carrier'), i.get('number'), state, f"since {i['at'][:10]}" if i.get('at') else '',
                                            f"expected {i['expected']}" if i.get('expected') and i.get('state') not in ('delivered', 'returned', 'pickup') else '',
                                            f"at {i['place']}" if i.get('place') and i.get('state') == 'pickup' else '',
                                            f"code {i['code']}" if i.get('code') and i.get('state') == 'pickup' else '',
                                            f"until {i['until']}" if i.get('until') and i.get('state') == 'pickup' else '',
                                            f'(the shop says: "{i["says"]}")' if i.get('says') and i.get('state') not in ('delivered', 'returned', 'pickup') else '') if x))
        for what, name in (('return', 'can go back until'), ('warranty', 'warranty until')):
            if row.get(what):
                out.append(f'{name} {_known(row[what])}' if row[what].get('day') else f"{what} term known, but not the day it started")
        if row.get('number'):
            out.append(f"number {row['number']}")
    elif r['kind'] == 'document':
        out.append(f"{row['document']} from {row.get('supplier') or 'an unknown sender'}" + (f", {row['plan']}" if row.get('plan') else ''))
        out += [f"worth {_amount(row['currency'], row['price'])}"] if row.get('price') else []
        out += [f"{'next check due' if row['document'] == 'inspection' else 'counts until'} {row['ends']}"] if row.get('ends') else []
        out += [f"number {row['number']}"] if row.get('number') else []
    else:
        out.append(f"{r['kind']}{' ' + row['utility'] if row.get('utility') else ''} at {row.get('supplier') or 'an unknown supplier'}" + (f", {row['plan']}" if row.get('plan') else ''))
        if row.get('price'):
            out.append(_amount(row['currency'], row['price']) + (f" {PER[row['period']]}" if row.get('period') else ''))
        if row.get('yearly'):
            out.append(f"{_amount(row['yearly']['currency'], row['yearly']['total'])} a year ({'last yearly bill' if row['yearly']['how'] == 'settlement' else 'worked out from the last payment'})")
        if row.get('next'):
            out.append(f"next payment {_known(row['next'])}")
        if row.get('ends'):
            out.append(f"{'trial' if row.get('trial') else 'contract'} {'renews after' if row.get('renews') else 'ends'} {row['ends']}" + (f' ({HOW["worked out"]})' if 'ends' in row.get('worked', ()) else ''))
        if row.get('notice_by'):
            out.append(f"cancel by {row['notice_by']}" + (f' ({HOW["worked out"]})' if 'notice_by' in row.get('worked', ()) else ''))
        if row.get('change'):
            out.append(f"new price {_amount(row['change']['currency'], row['change']['price'])}" + (f" from {row['change']['from']}" if row['change'].get('from') else ''))
        if row.get('usage'):
            u = row['usage']
            out.append(f"used {u['usage']} {u.get('unit', '')}".strip() + (f" from {u['usage_from']} to {u['usage_to']}" if u.get('usage_from') and u.get('usage_to') else ''))
        out += [f"contracted power {row['power']}"] if row.get('power') else []
        out += [f"meter {row['meter']}"] if row.get('meter') else []
        out += ['canceled'] if row.get('canceled') else ['no payment seen lately, it may have ended'] if row.get('quiet') else []
    return ', '.join(out)


def cites(r, bought):
    """The message a line opens: the invoice or the warranty when it asks for that, a parcel's last word, else the first."""
    row = r['row']
    if bought.get('kind') == 'parcel' and row.get('parcels'):
        return next((i['event'] for i in row['parcels'] if i.get('event')), row['papers'][0]['event'])
    if bought.get('kind') == 'warranty':
        known = row.get('warranty') or row.get('return') or {}
        if known.get('event'):
            return known['event']
    roles = ('invoice', 'receipt', 'order', 'contract', 'notice')
    return next((p['event'] for role in roles for p in row['papers'] if p['role'] == role), row['papers'][0]['event'])
