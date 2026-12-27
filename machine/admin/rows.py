"""Admin's rows: one per purchase (admin_buys) and one per subscription or utility contract (admin_contracts), worked out by
plain code from the papers (machine/admin/papers.py). They can be thrown away and made again: only the papers and the owner's
corrections (admin_said) are kept knowledge.

Which papers are one purchase (buys):
- the same supplier and the same order or invoice number; or the same tracking number;
- without a number: the same supplier, amount and currency within SAME_DAYS days, each a different kind of paper, and only
  when exactly one purchase fits. A shipping notice without a number joins the one purchase of that supplier it can be about.
- never two papers with different order numbers. When unsure they stay apart: two rows are easier to put right than one
  that mixes two purchases.

What a row says: amounts in their own currency, never added up over currencies; paid only with a receipt, never "unpaid"
(an invoice is not a payment, and no receipt proves nothing); a return or warranty day as stated, or worked out from the
paper's own term, and which of the two; a parcel as its last message says it. Work when it is billed to a company, else as
the mailbox it came to (only a hint: `side_by`). The owner's corrections are put on top at the end, so they always win.

settle() works out again only what a new, changed or gone paper touches: the papers of its suppliers and parcels."""
import datetime as dt
import hashlib
import json
from decimal import Decimal

from machine import todo_areas
from machine.admin import papers as admin_papers
from machine.admin.checks import bare, flat, months_on, plain

SAME_DAYS = 14       # an order, its invoice and its receipt without a number: this close
SHIP_DAYS = 45       # a shipping notice without a number: this long after its order
REFUND_DAYS = 180    # a refund without a number
TOUCHED = 40         # suppliers and parcels worked out in one round
CLOSE = 4000         # papers worked out together at most, the newest
CHARGES = 26         # payments a contract's row keeps
MONTHS = {'month': 1, 'quarter': 3, 'halfyear': 6, 'year': 12}
A_YEAR = {'week': 52, 'month': 12, 'quarter': 4, 'halfyear': 2, 'year': 1}
GAPS = (('week', 6, 8), ('month', 26, 35), ('quarter', 85, 97), ('halfyear', 175, 190), ('year', 350, 380))  # days between payments
FIELDS = ('supplier', 'total', 'currency', 'bought_on', 'side', 'items', 'return_by', 'warranty_until', 'serial', 'paid', 'plan', 'period', 'price',
          'next', 'ends', 'notice_by', 'address', 'meter', 'usage', 'choice', 'note')  # what the owner can set
CORRECTIONS = ('set', 'apart', 'with', 'not')


def _day(value):
    return dt.date.fromisoformat(value[:10])


def _papers(db, refs):
    """The papers these suppliers and parcels are on, and the ones tied to them, oldest first, each with its refs."""
    found, seen, front = {}, set(refs), list(refs)
    while front and len(found) < CLOSE:
        new = [r[0] for r in db.execute('SELECT DISTINCT paper_id FROM admin_refs WHERE ref_key IN (SELECT value FROM json_each(?)) ORDER BY paper_id DESC LIMIT ?',
                                        (json.dumps(front), CLOSE)) if r[0] not in found][:CLOSE - len(found)]
        found.update({i: set() for i in new})
        front = []
        for r in db.execute("SELECT paper_id,ref_key FROM admin_refs WHERE paper_id IN (SELECT value FROM json_each(?)) AND ref_key GLOB '[st]:*'", (json.dumps(new),)):
            found[r['paper_id']].add(r['ref_key'])
            if r['ref_key'] not in seen:
                seen.add(r['ref_key'])
                front.append(r['ref_key'])
    out = [{**json.loads(r['said']), 'id': r['id'], 'event': r['event_id'], 'account': r['account_id'], 'at': r['occurred_at'],
            'suppliers': {x for x in found[r['id']] if x[0] == 's'}} for r in
           db.execute('SELECT id,event_id,account_id,occurred_at,said FROM admin_papers WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(found)),))]
    return sorted(out, key=lambda p: (p['at'], p['id']))


# ------------------------------------------------------------------------------------------------- which belong together

class _Group:
    def __init__(self, p):
        self.papers = [p]
        self.suppliers = set(p['suppliers'])
        self.numbers = {k: {bare(p[k])} if p.get(k) else set() for k in ('order', 'invoice', 'contract', 'customer')}
        self.tracks = {bare(i['number']) for i in p.get('parcels', ()) if i.get('number')}
        self.roles = {p['role']}
        self.day = _day(p.get('date') or p['at'])
        self.last = _day(p['at'])
        self.sums = {(p['currency'], p['total'])} if p.get('total') else set()
        self.plan = plain(p.get('plan')).casefold()
        self.utility = p.get('utility') or ''

    def take(self, other):
        self.papers += other.papers
        self.suppliers |= other.suppliers
        for k, v in other.numbers.items():
            self.numbers[k] |= v
        self.tracks |= other.tracks
        self.roles |= other.roles
        self.sums |= other.sums
        self.day, self.last = min(self.day, other.day), max(self.last, other.last)
        self.plan, self.utility = self.plan or other.plan, self.utility or other.utility

    def related(self, other):
        return bool(self.suppliers & other.suppliers) or not self.suppliers or not other.suppliers

    def clash(self, other):
        """Two purchases for sure: each has an order number, and none is the same."""
        mine, theirs = self.numbers['order'], other.numbers['order']
        return bool(mine and theirs and not mine & theirs)


def _join(groups, key):
    """Each group put into the first earlier one that shares one of its numbers, by an index, so a shop with a thousand
    papers stays quick; again until nothing joins (an invoice that came last can tie an order and a receipt)."""
    while True:
        index, out = {}, []
        for g in groups:
            into = next((h for k in key(g) for h in index.get(k, ()) if h.related(g) and not h.clash(g)), None)
            keys = key(g)
            if into is None:
                out.append(g)
            else:
                into.take(g)
            for k in keys:
                held = index.setdefault(k, [])
                if (into or g) not in held:
                    held.append(into or g)
        if len(out) == len(groups):
            return out
        groups = out


def _only(found):
    return found[0] if len(found) == 1 else None


def _without_number(g, others):
    """The one purchase a paper without an order number belongs to, or None."""
    if g.numbers['order']:
        return None
    near = [h for h in others if h.suppliers & g.suppliers and not (h.numbers['invoice'] and g.numbers['invoice'])]
    back = g.roles <= {'refund', 'return', 'canceled'}
    if g.sums:
        days = REFUND_DAYS if back else SAME_DAYS
        return _only([h for h in near if h.sums & g.sums and not h.roles & g.roles and abs((h.day - g.day).days) <= days])
    if g.roles <= {'parcel', 'warranty', 'return', 'canceled'}:
        names = {plain(i['name']).casefold() for p in g.papers for i in p.get('items', ())}
        fit = [h for h in near if 0 <= (g.day - h.day).days <= SHIP_DAYS and not (g.tracks and h.tracks and 'parcel' in g.roles and not names)]
        if names:
            fit = [h for h in fit if names & {plain(i['name']).casefold() for p in h.papers for i in p.get('items', ())}]
        return _only(fit)
    return None


def _group_buys(papers, apart, along):
    held = [p for p in papers if p['event'] not in apart]
    groups = _join([_Group(p) for p in held], lambda g: [('order', n) for n in sorted(g.numbers['order'])] + [('invoice', n) for n in sorted(g.numbers['invoice'])])
    groups = _join(groups, lambda g: sorted(g.tracks))
    settled = sorted(groups, key=lambda g: (not g.numbers['order'], g.day))  # the ones with a number first, for the others to join
    out = []
    for g in settled:
        into = _without_number(g, out)
        if into is None:
            out.append(g)
        else:
            into.take(g)
    out += [_Group(p) for p in papers if p['event'] in apart]
    return _along(out, along)


def _along(groups, along):
    """The rows the owner put together."""
    for one, other in along:
        a = next((g for g in groups if any(p['event'] == one for p in g.papers)), None)
        b = next((g for g in groups if any(p['event'] == other for p in g.papers)), None)
        if a and b and a is not b:
            a.take(b)
            groups.remove(b)
    return groups


def _fits(g, h):
    """Whether two papers can be about one contract: nothing they say goes against it."""
    if not h.suppliers & g.suppliers or g.utility and h.utility and g.utility != h.utility:
        return False
    if any(g.numbers[k] and h.numbers[k] and not g.numbers[k] & h.numbers[k] for k in ('contract', 'customer')):
        return False
    return not (g.plan and h.plan and g.plan not in h.plan and h.plan not in g.plan)


def _group_contracts(papers, apart, along):
    out = []
    order = sorted((_Group(p) for p in papers if p['event'] not in apart),
                   key=lambda g: (not (g.numbers['contract'] or g.numbers['customer']), not g.plan, g.day))
    for g in order:
        fit = [h for h in out if _fits(g, h)]
        numbered = [h for h in fit if g.numbers['contract'] & h.numbers['contract'] or g.numbers['customer'] & h.numbers['customer']]
        fit = numbered or fit
        if len(fit) > 1:  # two plans at one company: the one that costs this
            fit = [h for h in fit if h.sums & g.sums]
        into = _only(fit)
        if into is None:
            out.append(g)
        else:
            into.take(g)
    return _along(out + [_Group(p) for p in papers if p['event'] in apart], along)


# ------------------------------------------------------------------------------------------------- what a row says

def _last(papers, field, roles=None):
    return next((p[field] for p in reversed(papers) if p.get(field) and (roles is None or p['role'] in roles)), None)


def _first(papers, field, roles=None):
    return next((p[field] for p in papers if p.get(field) and (roles is None or p['role'] in roles)), None)


def _row_id(db, prefix, g, number):
    first = g.papers[0]
    who = admin_papers.supplier_key(_first(g.papers, 'supplier') or '')
    if number:
        return f"{prefix}:{hashlib.sha256(admin_papers.hashed(db, prefix, f'{who}|{number}').encode()).hexdigest()[:20]}"
    return f"{prefix}:{first['event']}:{first['id']}"


def _side(papers, side_of):
    if any(p.get('company') for p in papers):
        return {'side': 'work', 'side_by': 'billed'}
    return {'side': side_of(papers[0]['account']), 'side_by': 'mailbox'}


def _until(papers, what, term, bought, delivered):
    """A last day: stated by the newest paper that has one, else worked out from a paper's own term."""
    field = 'return_by' if what == 'return' else 'warranty_until'
    p = next((p for p in reversed(papers) if p.get(field)), None)
    if p:
        return {'day': p[field], 'how': 'stated', 'event': p['event']}
    p = next((p for p in reversed(papers) if p.get(term)), None)
    if not p:
        return None
    start = delivered if p[f'{what}_from'] == 'delivery' else bought
    out = {'how': 'worked out', term: p[term], 'from': p[f'{what}_from'], 'event': p['event']}
    if start:  # not delivered yet, as far as the messages say: no day
        out['day'] = (_day(start) + dt.timedelta(days=p[term]) if what == 'return' else months_on(_day(start), p[term])).isoformat()
    return out


def parcels(papers):
    """Each parcel as its messages say it, by tracking number: the last word on its state, the last day given for it.
    Delivered stays, unless it went back; a message without a number is about the one parcel there is."""
    out = {}
    for p in papers:
        for i in p.get('parcels', ()):
            key = bare(i.get('number'))
            if not key:
                key = next(iter(out)) if len(out) == 1 else ''
            elif '' in out and len(out) == 1:  # the notice before it had no number yet
                out[key] = out.pop('')
            one = out.setdefault(key, {})
            state = i.get('state')
            if state and not (one.get('state') == 'delivered' and state != 'returned'):
                one.update(state=state, at=p['at'], event=p['event'])
                if state == 'delivered':
                    one['delivered_on'] = p['at'][:10]
            for field in ('number', 'carrier', 'link', 'expected', 'code', 'until', 'place'):
                if i.get(field) and (field != 'carrier' or i.get('link') or not one.get('carrier')):
                    one[field] = i[field]
    return [one for one in out.values() if one]


def _items(papers):
    """The items as the fullest paper lists them, with the serial numbers and plain words any paper has."""
    best = max(papers, key=lambda p: (len(p.get('items', ())), any(i.get('price') for i in p.get('items', ()))))
    out = [dict(i) for i in best.get('items', ())]
    for p in papers:
        for i in p.get('items', ()):
            mine = next((o for o in out if plain(o['name']).casefold() == plain(i['name']).casefold()), None)
            if mine is None and len(out) == 1 and len(p['items']) == 1:
                mine = out[0]
            for field in ('is', 'serial', 'price') if mine else ():
                if i.get(field) and not mine.get(field):
                    mine[field] = i[field]
    return out


def _evidence(papers):
    return [{'event': p['event'], 'role': p['role'], 'at': p['at'][:10], **({'number': p['invoice']} if p.get('invoice') else {})} for p in papers]


def _buy(db, g, side_of):
    papers = sorted(g.papers, key=lambda p: (p['at'], p['id']))
    number = _first(papers, 'order') or _first(papers, 'invoice')
    main = next((p for role in ('order', 'invoice', 'receipt') for p in papers if p['role'] == role and p.get('total')), None)
    proof = next((p for p in papers if p['role'] == 'receipt'), None)
    bought = _first(papers, 'date', ('order',)) or _first(papers, 'date', ('receipt', 'invoice')) or papers[0]['at'][:10]
    parts = parcels(papers)
    delivered = max((i['delivered_on'] for i in parts if i.get('delivered_on')), default=None)
    supplier = _first(papers, 'supplier')
    row = {'supplier': supplier or '', 'number': number, 'bought_on': bought, 'items': _items(papers), 'parcels': parts,
           'total': main and main['total'], 'currency': main and main['currency'],
           'paid': proof and {'on': proof.get('date') or proof['at'][:10], 'event': proof['event']},
           'invoices': [{'event': p['event'], 'number': p.get('invoice')} for p in papers if p.get('invoice') or p['role'] == 'invoice'],
           'refunds': [{'total': p['total'], 'currency': p['currency'], 'on': p.get('date') or p['at'][:10], 'event': p['event']}
                       for p in papers if p['role'] == 'refund' and p.get('total')],
           'canceled': any(p['role'] == 'canceled' for p in papers), 'return': _until(papers, 'return', 'return_days', bought, delivered),
           'warranty': _until(papers, 'warranty', 'warranty_months', bought, delivered), **_side(papers, side_of), 'papers': _evidence(papers),
           # an invoice alone, from someone who never sent another paper: it may not be the owner's, or not even real
           'unconfirmed': g.roles == {'invoice'}, 'only_parcel': not (supplier and (main or number or _items(papers)))}
    return _row_id(db, 'b', g, number and bare(number)), {k: v for k, v in row.items() if v not in (None, [], False)}


def _period(papers, charges):
    stated = _last(papers, 'period')
    if stated:
        return stated, 'stated'
    days = sorted({_day(c['on']) for c in charges})
    gaps = [(b - a).days for a, b in zip(days, days[1:])][-3:]
    found = {next((name for name, low, high in GAPS if low <= gap <= high), None) for gap in gaps}
    return (found.pop(), 'worked out') if len(found) == 1 and None not in found else (None, None)


def _after(day, period):
    return _day(day) + dt.timedelta(days=7) if period == 'week' else months_on(_day(day), MONTHS[period])


def _yearly(papers, charges, period):
    """What a year costs: a yearly settlement when there is one, else what the last payment comes to over a year."""
    bill = next((p for p in reversed(papers) if p.get('settlement') and p.get('total') and p.get('usage_from') and p.get('usage_to')
                 and 350 <= (_day(p['usage_to']) - _day(p['usage_from'])).days <= 380), None)
    if bill:
        return {'total': bill['total'], 'currency': bill['currency'], 'how': 'settlement', 'event': bill['event']}
    last = charges[-1] if charges else None
    if not last or not period:
        return None
    return {'total': format(Decimal(last['total']) * A_YEAR[period], 'f'), 'currency': last['currency'], 'how': 'worked out', 'event': last['event']}


def _contract(db, g, side_of, today):
    papers = sorted(g.papers, key=lambda p: (p['at'], p['id']))
    kind = 'utility' if any(p['about'] == 'utility' for p in papers) else 'subscription'
    charges = {}
    for p in papers:  # an invoice and its receipt are one payment
        if p.get('total') and p['role'] in ('receipt', 'invoice', 'order') and not p.get('settlement'):
            on = p.get('date') or p['at'][:10]
            key = next((k for k, c in charges.items() if c['total'] == p['total'] and c['currency'] == p['currency'] and abs((_day(c['on']) - _day(on)).days) <= 5
                        and (c['role'] != p['role'] or c['number'] and c['number'] == p.get('invoice'))), p['id'])
            charges[key] = {'on': on, 'total': p['total'], 'currency': p['currency'], 'event': p['event'], 'role': p['role'], 'number': p.get('invoice'),
                            'paid': p['role'] == 'receipt' or charges.get(key, {}).get('paid', False)}
    charges = sorted(charges.values(), key=lambda c: c['on'])
    charges = [{k: v for k, v in c.items() if k not in ('role', 'number') and v} for c in charges]
    period, how = _period(papers, charges)
    stated = _last(papers, 'next')
    following = {'day': stated, 'how': 'stated'} if stated and stated >= today else None
    if not following and period and charges:
        following = {'day': _after(charges[-1]['on'], period).isoformat(), 'how': 'worked out'}
    over = bool(following and following['how'] == 'worked out' and _after(following['day'], period).isoformat() < today)  # a payment that never came
    ends, ending = _last(papers, 'ends'), next((p for p in reversed(papers) if p.get('ends')), {})
    last = charges[-1] if charges else {}
    measured = next((p for p in reversed(papers) if p.get('usage')), None)
    row = {'supplier': _last(papers, 'supplier') or '', 'plan': _last(papers, 'plan'), 'utility': _last(papers, 'utility'), 'numbers':
           {k: _last(papers, k) for k in ('contract', 'customer') if _last(papers, k)}, 'price': last.get('total') or _last(papers, 'total'),
           'currency': last.get('currency') or _last(papers, 'currency'), 'period': period, 'period_by': how, 'next': None if over else following, 'charges': charges[-CHARGES:],
           'ends': ends, 'trial': bool(ending.get('trial')), 'notice_by': _last(papers, 'notice_by'), 'canceled': papers[-1]['role'] == 'canceled', 'quiet': over,
           'address': _last(papers, 'address'), 'meter': _last(papers, 'meter'),
           'usage': measured and {k: measured[k] for k in ('usage', 'unit', 'usage_from', 'usage_to') if measured.get(k)},
           'yearly': _yearly(papers, charges, period), **_side(papers, side_of), 'papers': _evidence(papers[-60:])}
    change = next((p for p in reversed(papers) if p.get('new_price')), None)
    if change and (not change.get('new_from') or change['new_from'] >= today):
        row['change'] = {'price': change['new_price'], 'currency': change['currency'], 'from': change.get('new_from'), 'event': change['event']}
    number = row['numbers'].get('contract') or row['numbers'].get('customer')
    tail = f"{bare(number)}|{g.utility}|{'' if row['numbers'].get('contract') else plain(row['plan']).casefold()}" if number else None
    return _row_id(db, 'c', g, tail), kind, {k: v for k, v in row.items() if v not in (None, [], {}, False)}


# ------------------------------------------------------------------------------------------------- the owner's word

def correct(db, row_id, kind, said, stamp):
    """Keep what the owner put right on a row, tied to one of its messages, so it holds however the row is worked out
    again. kind: 'set' {field: value}, 'apart' {'event'}: that message is about something else, 'with' {'event'}: the row
    with that message is the same one, 'not' {}: nothing they bought. Returns whether the row was there."""
    if kind not in CORRECTIONS:
        raise ValueError(kind)
    if kind == 'set':
        said = {k: v for k, v in (said or {}).items() if k in FIELDS}
        if not said:
            raise ValueError(kind)
    events = [r[0] for r in db.execute('SELECT event_id FROM admin_uses WHERE row_id=? ORDER BY event_id', (row_id,))]
    if not events:
        return False
    if kind == 'apart' and said.get('event') not in events or kind == 'with' and not isinstance((said or {}).get('event'), int):
        raise ValueError(kind)
    event = said['event'] if kind == 'apart' else events[0]
    db.execute('INSERT INTO admin_said(row_id,event_id,what_kind,said,created_at) VALUES(?,?,?,?,?)',
               (row_id, event, kind, json.dumps(said or {}, ensure_ascii=False), stamp))
    marks = [event, *([said['event']] if kind == 'with' else [])]
    for r in db.execute("SELECT DISTINCT r.ref_key FROM admin_papers p JOIN admin_refs r ON r.paper_id=p.id WHERE p.event_id IN (SELECT value FROM json_each(?)) "
                        "AND r.ref_key GLOB '[st]:*'", (json.dumps(marks),)).fetchall():
        admin_papers.state(db, 'again:' + r[0], '1')
    return True


def _said(db, papers):
    return [dict(r) | {'said': json.loads(r['said'])} for r in db.execute(
        'SELECT id,row_id,event_id,what_kind,said FROM admin_said WHERE event_id IN (SELECT value FROM json_each(?)) ORDER BY id', (json.dumps(sorted({p['event'] for p in papers})),))]


def _put_right(db, rows, said):
    """The owner's corrections on the rows worked out: by the row's id, else by the message they were made on."""
    for c in said:
        if c['what_kind'] not in ('set', 'not'):
            continue
        at = next((r for r in rows if r['id'] == c['row_id']), None) or next((r for r in rows if c['event_id'] in r['events']), None)
        if at is None:
            continue
        if at['id'] != c['row_id']:
            db.execute('UPDATE admin_said SET row_id=? WHERE id=?', (at['id'], c['id']))
        if c['what_kind'] == 'not':
            at['gone'] = True
            continue
        row = at['row']
        for field, value in c['said'].items():
            if field == 'side':
                row.update(side=value, side_by='owner')
            elif field in ('return_by', 'warranty_until'):
                row['return' if field == 'return_by' else 'warranty'] = {'day': value, 'how': 'owner'}
            elif field == 'next':
                row['next'] = {'day': value, 'how': 'owner'}
            elif field == 'serial':  # {item's place: number}
                for n, serial in value.items() if isinstance(value, dict) else ():
                    if str(n).isdigit() and int(n) < len(row.get('items', ())):
                        row['items'][int(n)]['serial'] = flat(serial, 40)
            elif field == 'paid':
                row['paid'] = {'on': flat(value, 10), 'how': 'owner'} if value else None
            else:
                row[field] = value
        row['set'] = sorted({*row.get('set', ()), *c['said']})
    return rows


# ------------------------------------------------------------------------------------------------- written

def passed(db, today):
    """Mark the contracts whose next payment day passed, to be worked out again (settle)."""
    db.execute("INSERT OR IGNORE INTO admin_state(name,value) SELECT DISTINCT 'again:'||r.ref_key,'' FROM admin_contracts c JOIN admin_uses u ON u.row_id=c.id "
               "JOIN admin_papers p ON p.event_id=u.event_id JOIN admin_refs r ON r.paper_id=p.id WHERE c.next_on<? AND r.ref_key GLOB 's:*'", (today,))


def settle(db, accounts, today, limit=TOUCHED):
    """Work out again what new, changed and gone papers touch ('again:' in admin_state), in a write transaction. Returns
    how many rows it wrote; none waiting: 0."""
    names = [r[0] for r in db.execute("SELECT name FROM admin_state WHERE name>='again:' AND name<'again;' ORDER BY name LIMIT ?", (limit,))]
    if not names:
        return 0
    papers = _papers(db, [n[len('again:'):] for n in names])
    db.execute('DELETE FROM admin_state WHERE name IN (SELECT value FROM json_each(?))', (json.dumps(names),))
    by_id = {a['id']: a for a in accounts}
    side_of = lambda account: 'personal' if account not in by_id or todo_areas.area_of_account(by_id[account]) == todo_areas.PERSONAL else 'work'
    said = _said(db, papers)
    apart = {c['event_id'] for c in said if c['what_kind'] == 'apart'}
    along = [(c['event_id'], c['said'].get('event')) for c in said if c['what_kind'] == 'with']
    rows = []
    for g in _group_buys([p for p in papers if p['about'] == 'purchase'], apart, along):
        row_id, row = _buy(db, g, side_of)
        rows.append({'id': row_id, 'kind': 'purchase', 'row': row, 'events': {p['event'] for p in g.papers}})
    for g in _group_contracts([p for p in papers if p['about'] != 'purchase'], apart, along):
        row_id, kind, row = _contract(db, g, side_of, today)
        rows.append({'id': row_id, 'kind': kind, 'row': row, 'events': {p['event'] for p in g.papers}})
    seen = set()
    for r in rows:  # two rows never share an id (one number on two contracts of a supplier)
        while r['id'] in seen:
            r['id'] += '+'
        seen.add(r['id'])
    rows = _put_right(db, rows, said)
    events = json.dumps(sorted({p['event'] for p in papers}))
    for (old,) in db.execute('SELECT DISTINCT row_id FROM admin_uses WHERE event_id IN (SELECT value FROM json_each(?))', (events,)).fetchall():
        db.execute('DELETE FROM admin_buys WHERE id=?', (old,))
        db.execute('DELETE FROM admin_contracts WHERE id=?', (old,))
        db.execute('DELETE FROM admin_uses WHERE row_id=?', (old,))
    for r in rows:
        text, row = json.dumps(r['row'], ensure_ascii=False), r['row']
        if not r.get('gone') and r['kind'] == 'purchase':
            db.execute('INSERT OR REPLACE INTO admin_buys(id,bought_on,said) VALUES(?,?,?)', (r['id'], row['bought_on'], text))
        elif not r.get('gone'):
            db.execute('INSERT OR REPLACE INTO admin_contracts(id,kind,next_on,ends_on,said) VALUES(?,?,?,?,?)',
                       (r['id'], r['kind'], (row.get('next') or {}).get('day'), row.get('ends'), text))
        # what it rests on stays noted for one the owner took out too, so it isn't made again and goes with its messages
        db.executemany('INSERT OR IGNORE INTO admin_uses(event_id,row_id) VALUES(?,?)', [(e, r['id']) for e in sorted(r['events'])])
    return len(rows)
