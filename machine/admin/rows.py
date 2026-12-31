"""Admin's rows: one per purchase (admin_buys) and one per subscription, utility contract, voucher, inspection or certificate (admin_contracts), worked out by
plain code from the papers (machine/admin/papers.py). They can be thrown away and made again: only the papers and the owner's
corrections (admin_said) are kept knowledge.

Which papers are one purchase (buys):
- the same supplier and the same order or invoice number; or the same tracking number;
- without a number: the same supplier, amount and currency within SAME_DAYS days, each a different kind of paper, and only
  when exactly one purchase fits. A shipping notice without a number joins the one purchase of that supplier it can be about.
- never two papers of one shop with different order numbers. When unsure they stay apart: two rows are easier to put right than one
  that mixes two purchases;
- a sender's site says who wrote it, never who sold it: the invoices of two suppliers that one portal sends are never one line, nor
  are those made out to two companies (alike.py);
- of different senders (a marketplace, its seller, a payment service, a parcel company): what same.py found to be one order.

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
from machine.admin import alike, carriers, lines, papers as admin_papers, payers, payments, same
from machine.admin.checks import SHARED, ZERO, bare, flat, meant, months_on, plain, sums_meet

SAME_DAYS = 14       # an order, its invoice and its receipt without a number: this close
AGAIN_DAYS = 3       # the same order told twice, once without its number
SHIP_DAYS = 45       # a shipping notice without a number: this long after its order
REFUND_DAYS = 180    # a refund without a number
TOUCHED = 40         # suppliers and parcels worked out in one round
CLOSE = 4000         # papers worked out together at most, the newest
PAIR_DAYS = 5        # an invoice and its receipt: this close
REMIND_DAYS = 25     # a bill sent again, with the same number and amount
FINAL_DAYS = 45      # a contract's last bill comes this long after its end at most
CHARGES = 160        # payments a contract's row keeps: three years of weekly ones
PUBLISH = 200        # rows one write puts down
MONTHS = {'month': 1, 'quarter': 3, 'halfyear': 6, 'year': 12}
A_YEAR = {'week': 52, 'month': 12, 'quarter': 4, 'halfyear': 2, 'year': 1}
GAPS = (('week', 6, 8), ('month', 26, 35), ('quarter', 85, 97), ('halfyear', 175, 190), ('year', 350, 380))  # days between payments
FIELDS = ('supplier', 'total', 'currency', 'bought_on', 'side', 'items', 'return_by', 'warranty_until', 'serial', 'paid', 'plan', 'period', 'price',
          'next', 'ends', 'notice_by', 'address', 'meter', 'usage', 'choice', 'note', 'mine', 'hide_way', 'hide_back', 'hide_kept', 'hide_subs', 'hide_docs', 'manual', 'arrived', 'waiting', 'files', 'unfile', 'name', 'one')  # what the owner can set
CORRECTIONS = ('set', 'apart', 'with', 'not')


def _day(value):
    return dt.date.fromisoformat(value[:10])


def _papers(db, refs):
    """(the papers these suppliers and parcels are on, and the ones tied to them, oldest first, each with its refs; all the suppliers and
    parcels that are complete with them). What the owner put together is always worked out together, whichever side changed."""
    along = [(r['event_id'], json.loads(r['said']).get('event')) for r in db.execute("SELECT event_id,said FROM admin_said WHERE what_kind='with'")] + [k[:2] for k in same.links(db)]
    while True:
        out, whole = _tied(db, refs)
        events = {p['event'] for p in out}
        other = [b if a in events else a for a, b in along if (a in events) != (b in events)]
        more = {r[0] for r in db.execute("SELECT r.ref_key FROM admin_papers p JOIN admin_refs r ON r.paper_id=p.id WHERE p.event_id IN (SELECT value FROM json_each(?)) AND r.ref_key GLOB '[st]:*'",
                                         (json.dumps(other),))} - set(refs)
        if not more:
            return out, whole
        refs = [*refs, *sorted(more)]


def _tied(db, refs):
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
    for p in out:  # without the site that isn't this supplier's own
        other = p.get('supplier') and p.get('site') and not alike.own_site(p['site'], p['supplier'])
        p['who'] = p['suppliers'] - {admin_papers.hashed(db, 's', p['site'])} if other else p['suppliers']
    return sorted(out, key=lambda p: (p['at'], p['id'])), set(refs) if front else seen


# ------------------------------------------------------------------------------------------------- which belong together

def _costs(p):
    """Whether a paper has an amount above zero."""
    return bool(p.get('total')) and p['total'] != ZERO


def _apart(p):
    """Whether its amount is no payment like the line's others: a yearly bill's, or only what the advances left to pay."""
    return bool(p.get('settlement') or p.get('left'))


def _free(papers):
    """Whether every bill of a line comes to nothing, and nothing says that this will change: known, not missing. One that costs something brings the line back."""
    billed = [p for p in papers if p['role'] in ('order', 'invoice', 'receipt')]
    return bool(billed) and all(p.get('total') == ZERO for p in billed) and not any(p.get('trial') or p.get('new_price') or _costs(p) for p in papers)


class _Group:
    def __init__(self, p):
        self.papers, self.sum, self.sum_of = [p], [], 0  # paid(), and of how many papers
        self.suppliers, self.who = set(p['suppliers']), set(p['who'])
        self.names = {p['supplier']} if p.get('supplier') else set()
        self.payers = {p['billed']} if p.get('company') and not alike.same_name(p['billed'], p.get('supplier')) else set()
        self.own = not p.get('supplier') or alike.own_site(p.get('site'), p['supplier'])
        self.numbers = {k: {bare(p[k])} if p.get(k) else set() for k in ('order', 'invoice', 'contract', 'customer', 'meter')}
        self.tracks = {bare(i['number']) for i in p.get('parcels', ()) if i.get('number')}
        self.roles = {p['role']}
        self.day = _day(p.get('date') or p['at'])
        self.last = _day(p['at'])
        self.sums = {(p['currency'], p['total'])} if _costs(p) else set()
        self.plan = plain(p.get('plan')).casefold()
        self.utility = p.get('utility') or ''
        self.product = admin_papers.supplier_key(p.get('product') or '')
        self.domains = alike.domains(p)
        self.shop = p.get('by') == 'shop'
        self.markets, self.proven, self.several = set(), set(), False  # one order of several senders (same.py)

    def take(self, other):
        self.papers += other.papers
        self.suppliers |= other.suppliers
        self.who |= other.who
        self.names |= other.names
        self.domains |= other.domains
        self.payers |= other.payers
        self.own = self.own or other.own
        for k, v in other.numbers.items():
            self.numbers[k] |= v
        self.tracks |= other.tracks
        self.roles |= other.roles
        self.shop |= other.shop
        self.sums |= other.sums
        self.day, self.last = min(self.day, other.day), max(self.last, other.last)
        self.plan, self.utility, self.product = self.plan or other.plan, self.utility or other.utility, self.product or other.product
        self.markets |= other.markets
        self.proven |= other.proven
        self.several |= other.several

    def said(self):
        """What it is about, as alike.py takes it."""
        return {**{k: _last(self.papers, k) for k in ('supplier', 'plan', 'product')}, 'items': [i for p in self.papers for i in p.get('items', ())]}

    def paid(self):
        """[(day, currency, amount)] of its payments, an invoice and its receipt once."""
        if self.sum_of == len(self.papers):
            return self.sum
        out = []
        for p in sorted(self.papers, key=lambda p: p.get('date') or p['at'][:10]):
            if _costs(p) and p['role'] in ('receipt', 'invoice', 'order') and not _apart(p):
                one = (_day(p.get('date') or p['at']), p['currency'], p['total'])
                if not any(sums_meet({x[1:]}, {one[1:]}) and (one[0] - x[0]).days <= PAIR_DAYS for x in out):
                    out.append(one)
        self.sum, self.sum_of = out, len(self.papers)
        return out

    def two(self, other):
        """One shop's two orders, by the numbers it gave them."""
        ours, theirs = ({(p['site'], bare(p['order'])) for p in g.papers if p.get('order') and p.get('site') and p['site'] not in admin_papers.SHARED_SITES} for g in (self, other))
        shops = {s for s, _ in ours} & {s for s, _ in theirs}
        return any(not {n for x, n in ours if x == s} & {n for x, n in theirs if x == s} for s in shops)

    def related(self, other):
        return not self.suppliers or not other.suppliers or self.one_shop(other)

    def one_shop(self, other):
        """The same supplier, or the site of one of them, which names the seller on a marketplace of its own."""
        return self.one_supplier(other) or bool(self.suppliers & other.suppliers) and (self.own or other.own)

    def one_supplier(self, other):
        return bool(self.who & other.who) or bool(self.suppliers & other.suppliers and self.names and other.names and alike.one_of(self.names, other.names))

    def clash(self, other):
        """Two purchases for sure: each has an order number, and none is the same; or two invoices and no order they share."""
        if self.numbers['order'] & other.numbers['order']:
            return False
        if (self.shop or other.shop) and self.tracks & other.tracks:
            return False  # Shop may write the order's number another way; the parcel's is the carrier's
        return any(self.numbers[k] and other.numbers[k] and not self.numbers[k] & other.numbers[k] for k in ('order', 'invoice'))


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


def _things(g):
    return {plain(i['name']).casefold() for p in g.papers for i in p.get('items', ())}


def _without_number(g, others):
    """The one purchase a paper without an order number belongs to, or None."""
    if g.numbers['order']:
        return None
    near = [h for h in others if h.one_shop(g) and not (h.numbers['invoice'] and g.numbers['invoice'])]
    back = g.roles <= {'refund', 'return', 'canceled'}
    if g.sums:
        # the shop wrote about one order twice, once without its number
        twice = [h for h in near if sums_meet(h.sums, g.sums) and h.roles & g.roles and not back and abs((h.day - g.day).days) <= AGAIN_DAYS and _things(h) & _things(g)]
        if len(twice) == 1:
            return twice[0]
        days = REFUND_DAYS if back else SAME_DAYS
        return _only([h for h in near if sums_meet(h.sums, g.sums) and not h.roles & g.roles and abs((h.day - g.day).days) <= days])
    if g.roles <= {'parcel', 'warranty', 'return', 'canceled', 'refund'}:
        names = _things(g)
        # what came back may be told long after, when it says of what; by the marketplace itself, whose order stands under the seller's name
        sites = {p['site'] for p in g.papers if p.get('site')} - admin_papers.SHARED_SITES if back and names else set()
        near += [h for h in others if h not in near and sites & {p.get('site') for p in h.papers}]
        fit = [h for h in near if 0 <= (g.day - h.day).days <= (REFUND_DAYS if back and names else SHIP_DAYS) and not (g.tracks and h.tracks and 'parcel' in g.roles and not names)]
        if names:
            fit = [h for h in fit if names & _things(h)]
        return _only(fit)
    return None


def _linked(groups, links):
    """The groups that are one order with different senders. What proved a payment on its own goes on doing so."""
    at = {p['event']: g for g in groups for p in g.papers}
    for one, other, market in links:
        a, b = at.get(one), at.get(other)
        if not a or not b:
            continue
        if a is not b and not a.two(b):
            for g in (a, b):
                proves = _proof(g.papers, {})
                g.proven |= {p['id'] for p in g.papers if proves(p)}
            a.take(b)
            a.several = True
            groups = [g for g in groups if g is not b]
            at.update((p['event'], a) for p in b.papers)
        if market:
            at[one].markets.add(market)
    return groups


def _group_buys(papers, apart, along, links=()):
    held = [p for p in papers if p['event'] not in apart]
    groups = _join([_Group(p) for p in held], lambda g: [('order', n) for n in sorted(g.numbers['order'])] + [('invoice', n) for n in sorted(g.numbers['invoice'])])
    groups = _join(groups, lambda g: sorted(g.tracks))
    links = [x for x in links if x[0] not in apart and x[1] not in apart]
    groups = _linked(groups, links)
    settled = sorted(groups, key=lambda g: (not g.numbers['order'], g.day))  # the ones with a number first, for the others to join
    out = []
    for g in settled:
        into = _without_number(g, out)
        if into is None:
            out.append(g)
        else:
            into.take(g)
    out = _linked(out, links)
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


def _one_deal(g, h):
    """One supplier and one payer, whatever it is for."""
    return h.one_supplier(g) and alike.one_of(g.payers, h.payers) and not (g.utility and h.utility and g.utility != h.utility)


def _numbers_differ(g, h):
    return any(g.numbers[k] and h.numbers[k] and not g.numbers[k] & h.numbers[k] for k in ('contract', 'customer', 'meter'))


def _fits(g, h):
    """Whether two papers can be about one contract: nothing they say goes against it."""
    if not _one_deal(g, h) or g.product and h.product and g.product != h.product or _numbers_differ(g, h):
        return False
    one, other = g.domains, h.domains
    if one and other and not one & other:
        return False
    a, b = (_plan_words(x) for x in (g, h))
    if one & other:  # one domain name, worded another way each year
        a, b = ({w for w in x if w not in one | other} for x in (a, b))
        if g.sums & h.sums or _step(min(abs((x.day - y.last).days) for x, y in ((g, h), (h, g)))) == 'year' and _near(g.sums, h.sums):
            return True
    return not (a and b and not a <= b and not b <= a)


def _near(sums, others):
    """Whether amounts can be one price that went up."""
    return any(sums_meet({(c, 0)}, {(k, 0)}) and max(Decimal(a), Decimal(b)) <= payers.VARIES * min(Decimal(a), Decimal(b)) for c, a in sums for k, b in others)


def _plan_words(g):
    """A plan's own words: without the supplier's and the product's, so "Nimbus Pro" and "Pro" are one plan."""
    known = {w for p in g.papers for name in (p.get('supplier'), p.get('product')) for w in plain(name).casefold().split()}
    return set(g.plan.split()) - known


def _group_contracts(papers, apart, along):
    out = []
    order = sorted((_Group(p) for p in papers if p['event'] not in apart),
                   key=lambda g: (g.papers[0].get('by') == 'second', not (g.numbers['contract'] or g.numbers['customer']), not g.plan, g.day))
    for g in order:
        fit = [h for h in out if _fits(g, h)]
        numbered = [h for h in fit if g.numbers['contract'] & h.numbers['contract'] or g.numbers['customer'] & h.numbers['customer']]
        fit = numbered or fit
        if len(fit) > 1:  # two plans at one company: the one that costs this
            fit = [h for h in fit if h.sums & g.sums] or ([h for h in fit if not h.plan and not h.product] if not g.plan and not g.product else [])  # those that say no more share one line
        into = _only(fit)
        if into is None:
            out.append(g)
        else:
            into.take(g)
    return _along(_monthly(_chained(out)) + [_Group(p) for p in papers if p['event'] in apart], along)


def _length(g):
    """What one payment covers, as a message says it or by the day it names for the next; None when nothing does."""
    if said := _last(g.papers, 'period'):
        return said
    p = next((p for p in reversed(g.papers) if p.get('next')), None)
    days = p and (_day(p['next']) - _day(p.get('date') or p['at'])).days
    return _step(days) if days else None


def _step(days):
    return next((name for name, low, high in GAPS if low <= days <= high), None)


def _regular(days, length=None):
    """Whether these days are one period apart each time, of this length when one is known."""
    gaps = {_step((b - a).days) for a, b in zip(days, days[1:])}
    return len(gaps) == 1 and None not in gaps and length in (None, *gaps)


def _chained(groups):
    """One subscription whose payments ended up on two lines, a month's receipt that words the plan another way: the same price, a name
    that can be the same, and payments that go on where the other's stopped. Two paid side by side stay two."""
    out = []
    for g in sorted(groups, key=lambda g: -len(g.paid())):
        mine, fit = g.paid(), []
        for h in out if mine else ():
            if not _one_deal(g, h) or not (theirs := h.paid()) or _numbers_differ(g, h) or not sums_meet({x[1:] for x in mine}, {x[1:] for x in theirs}) or not alike.same_thing(g.said(), h.said()):
                continue
            lengths = {_length(g), _length(h)} - {None}
            away = {_step(min(abs((x[0] - y[0]).days) for y in theirs)) for x in mine}  # each one period from the nearest of the other
            if len(away) == 1 and None not in away and lengths <= away and (lengths or len(theirs) > 1):
                fit.append(h)
        if into := _only(fit):
            into.take(g)
        else:
            out.append(g)
    return out


def _monthly(groups):
    """One account whose bill is another amount each time and that gives every bill a number or a name of its own: payments of one supplier,
    each on a line by itself, that come at one pace, are one line; not when they name other domain names. Three that can be the same thing, or four of any name."""
    out, loose = [], []
    for g in groups:
        (loose if len(g.paid()) == 1 else out).append(g)
    loose.sort(key=lambda g: g.paid()[0])
    while loose:
        first, rest, line, about = loose[0], [], [loose[0]], set(loose[0].domains)
        for g in loose[1:]:
            fits = _one_deal(first, g) and (not about or not g.domains or about & g.domains) and sums_meet({(line[-1].paid()[0][1], 0)}, {(g.paid()[0][1], 0)}) and _regular([x.paid()[0][0] for x in (*line, g)], _length(g) or _length(first))
            (line if fits else rest).append(g)
            about |= g.domains if fits else set()
        if len(line) > STEADY or len(line) == STEADY and all(alike.same_thing(first.said(), g.said()) for g in line):
            for g in line[1:]:
                first.take(g)
            out.append(first)
            loose = rest
        else:
            out.append(first)
            loose = loose[1:]
    return _followed(out)


def _followed(groups):
    """The bill of one more month that stayed apart from a line whose amount changes from bill to bill: it comes one period after another
    of them. One about a domain name joins only a line that has several, or that one."""
    out = list(groups)
    for g in groups:
        if len(mine := g.paid()) != 1:
            continue
        fit = [h for h in out if h is not g and len(theirs := h.paid()) >= STEADY and len({x[2] for x in theirs}) > 1 and _one_deal(h, g)
               and sums_meet({(theirs[-1][1], 0)}, {(mine[0][1], 0)}) and (not g.domains or len(h.domains) > 1 or g.domains & h.domains)
               and _regular(sorted({x[0] for x in (*theirs, *mine)}), _length(g) or _length(h))]
        if into := _only(fit):
            into.take(g)
            out.remove(g)
    return out


def _odd(groups):
    """(the groups, the papers taken from them): a payment far above what its line usually costs isn't counted there without a question."""
    out, apart = [], []
    for g in groups:
        paid = [p for p in g.papers if p.get('total') and p['role'] in ('receipt', 'invoice', 'order') and not _apart(p)]
        far = set()
        for p in paid:
            others = [Decimal(x[2]) for x in g.paid() if x[1] == p['currency']]
            if Decimal(p['total']) in others:
                others.remove(Decimal(p['total']))
            if alike.odd(Decimal(p['total']), others):
                far.add(p['id'])
        if far:
            apart += [{**p, 'odd': 1} for p in g.papers if p['id'] in far]
            g.papers = [p for p in g.papers if p['id'] not in far]
        out.append(g)
    return out, apart


# ------------------------------------------------------------------------------------------------- what a row says

def _last(papers, field, roles=None):
    return next((p[field] for p in reversed(papers) if p.get(field) and (roles is None or p['role'] in roles)), None)


def _first(papers, field, roles=None):
    return next((p[field] for p in papers if p.get(field) and (roles is None or p['role'] in roles)), None)


def _shops(papers):
    """{a supplier's hash: the sites its own papers came from}: orders, invoices and parcels, never a receipt, whose own
    word it would be."""
    out = {}
    for p in papers:
        if p['role'] != 'receipt' and p.get('site') and p['site'] not in admin_papers.FREE_MAIL:
            for ref in p['suppliers']:
                out.setdefault(ref, {}).setdefault(p['site'], p['at'])
    return out


def _proof(papers, shops):
    """Whether a receipt among these papers proves the payment: from the shop's own site, or a payment service. One that
    stands alone is what it says; one from anywhere else never marks a purchase others tell of as paid."""
    others = {p['site'] for p in papers if p['role'] != 'receipt' and p.get('site')} - admin_papers.FREE_MAIL
    alone = all(p['role'] == 'receipt' for p in papers)

    def proves(p):
        if p['role'] != 'receipt':
            return False
        earlier = {site for ref in p['suppliers'] for site, at in shops.get(ref, {}).items() if at <= p['at']}
        return alone or p.get('site') in admin_papers.PAYERS | others | earlier
    return proves


# The country a shop's own site says, for a sign several currencies share. Not .co and the like: shops anywhere use those.
SITES = {'us': 'USD', 'ca': 'CAD', 'au': 'AUD', 'nz': 'NZD', 'sg': 'SGD', 'hk': 'HKD', 'mx': 'MXN', 'tw': 'TWD', 'ar': 'ARS', 'cl': 'CLP', 'jp': 'JPY', 'cn': 'CNY',
         'se': 'SEK', 'no': 'NOK', 'dk': 'DKK', 'is': 'ISK'}


OWN = 'own'  # among the hashes of _clear(): the currency of the owner's own country


def _clear(papers):
    """{a supplier's hash: the currencies its messages name}, without the signs several share."""
    out = {}
    for p in papers:
        if p.get('currency') and p['currency'] not in SHARED:
            for ref in p['suppliers']:
                out.setdefault(ref, set()).add(p['currency'])
    return out


def _which(sign, g, clear):
    """The currency a shared sign stands for at this shop: the one its other messages name, else its site's country where that may say it (checks.meant);
    None when neither does."""
    named = set(SHARED[sign]) & set().union(*(clear.get(ref, ()) for ref in g.suppliers))
    codes = meant(sign, clear.get(OWN))
    return _only(sorted(named or codes & {SITES.get(p['site'].rpartition('.')[2]) for p in g.papers if p.get('site')} or codes & {SITES.get(p['country']) for p in g.papers if p.get('country')}))


def _named_currency(papers, clear):
    """The papers, an amount whose mail names no currency in the one all the others of that company are in. Else it has none: no guess, and in no sum."""
    out = []
    for p in papers:
        if p.get('total') and not p.get('currency'):
            code = _only(sorted(set().union(*(clear.get(ref, ()) for ref in p['who']))))
            p = {**p, 'currency': code or '', **({'currency_by': 'shop'} if code else {})}
        out.append(p)
    return out


def _told(g, clear):
    """A row's papers, oldest first, a shared sign as the currency this shop means by it (`currency_by`), so one message's "$" and
    another's "USD" are the same money."""
    codes = {sign: _which(sign, g, clear) for sign in {p.get('currency') for p in g.papers} & SHARED.keys()}
    return [{**p, 'currency': codes[p['currency']], 'currency_by': 'shop'} if codes.get(p.get('currency')) else p for p in sorted(g.papers, key=lambda p: (p['at'], p['id']))]


def _row_id(db, prefix, g, number, area):
    first = g.papers[0]
    who = admin_papers.supplier_key(_first(g.papers, 'supplier') or '')
    if number:
        return f"{prefix}:{hashlib.sha256(admin_papers.hashed(db, prefix, f'{area}|{who}|{number}').encode()).hexdigest()[:20]}"
    return f"{prefix}:{first['event']}:{first['id']}"


def _side(papers, area):
    if any(p.get('company') for p in papers):
        return {'side': 'work', 'side_by': 'billed'}
    return {'side': 'work' if area.startswith('work') else 'personal', 'side_by': 'mailbox'}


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


SENT = ('shipped', 'out', 'pickup', 'delayed')  # on its way


def parcels(papers):
    """Each parcel as its messages say it, by tracking number: the last word on its state, the last day given for it.
    Delivered stays, unless it went back; a message without a number is about the one parcel there is, or the one still on its way.
    When that can be more than one, it says nothing about any of them; when all have come, it is of a new one. What came before another
    was sent isn't that one. Two in one message without a number are two, and the one due first comes first."""
    out = {}
    for p in papers:
        bares = [i for i in p.get('parcels', ()) if not bare(i.get('number'))]
        for i in p.get('parcels', ()):
            key = bare(i.get('number'))
            parts = sorted((k for k, one in out.items() if k.startswith('part ') and one.get('state') not in lines.OVER), key=lambda k: (out[k].get('expected') or '9999', k))
            before = next(iter(out.values())) if len(out) == 1 else {}
            if before.get('delivered_on', '9') < p['at'][:10] and (not key or '' in out) and (
                    i.get('state') in SENT or not i.get('state') and (i.get('expected') or '') > before['delivered_on'] or key and i.get('state') == 'delivered'):
                out = {f'before {p["at"]}': before}  # that one came: this is the next
            elif not key and len(bares) > 1:
                key = f'part {next(n for n, one in enumerate(bares) if one is i)}'
                if key not in out and '' in out:
                    out[key] = out.pop('')
            elif key and key not in out and parts:
                out[key] = out.pop(parts[0])
            elif not key and parts and '' not in out:
                key = parts[0]
            elif not key:
                open_ = [k for k, one in out.items() if one.get('state') not in ('delivered', 'returned')]
                if '' not in out and len(out) > 1 and (len(open_) > 1 or not open_ and i.get('state') in (None, 'delivered', 'returned')):
                    continue
                key = next(iter(out)) if len(out) == 1 else '' if '' in out or not open_ else open_[0]
            elif '' in out and len(out) == 1:  # the notice before it had no number yet
                out[key] = out.pop('')
            one = out.setdefault(key, {})
            state = i.get('state')
            if state and not (one.get('state') == 'delivered' and state != 'returned') and not (state == 'shipped' and one.get('state') in ('out', 'pickup') and p['at'][:10] <= one['at'][:10]):
                one.update(state=state, at=p['at'], event=p['event'])
                if state == 'delivered':
                    one['delivered_on'] = p['at'][:10]
            for field in ('number', 'carrier', 'link', 'expected', 'code', 'until', 'place', 'says'):
                if i.get(field) and (field != 'carrier' or i.get('link') or not one.get('carrier')):
                    one[field] = i[field]
    return [one for one in out.values() if one]


def _went_back(parts):
    """One that never came and went back to the shop is still to come, until another is sent. In place."""
    for i in parts:
        if i.get('state') == 'returned' and not i.get('delivered_on') and not any(j is not i and (j.get('at') or '') > i['at'] for j in parts):
            i.update(state='problem', back=True)


def _clearest(names):
    """The name to show of one thing its senders word differently: enough words to know it by, not a whole advertisement."""
    return min(names, key=lambda n: (not 2 <= len(n.split()) <= 8, abs(len(n.split()) - 5), names.index(n)))


def _senders(g, papers, called):
    """[the marketplace, the shop that sold it there]: how each is called (called: the senders' own names), or fewer when it was one shop."""
    markets = {p['site'] for p in papers if p['event'] in g.markets and p.get('site')}
    if not markets:
        shops = [p for p in papers if p.get('supplier') and p.get('site') not in admin_papers.PAYERS and not carriers.site_of(p.get('site', ''))]
        return [shops[0]['supplier']] if shops else []
    sellers = [p for p in papers if p.get('supplier') and p.get('site') not in markets | admin_papers.PAYERS and not carriers.site_of(p.get('site', ''))]
    if not sellers:
        return []
    theirs = {admin_papers.supplier_key(p['supplier']) for p in sellers}
    event = next(p['event'] for p in papers if p['event'] in g.markets and p.get('site'))
    market = next((p['supplier'] for p in papers if p.get('site') in markets and p.get('supplier') and admin_papers.supplier_key(p['supplier']) not in theirs), None) or called.get(event)
    names = list({admin_papers.supplier_key(p['supplier']): p['supplier'] for p in reversed(sellers)}.values())[::-1]
    return [market or min(markets), names[0] if len(names) == 1 else f'{names[0]} +{len(names) - 1}']


def _items(papers, several=False):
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
    if several and len(out) == 1:
        out[0]['name'] = _clearest(list(dict.fromkeys(i['name'] for p in papers for i in p.get('items', ()) if len(p['items']) == 1)) or [out[0]['name']])
    return out


def _evidence(papers):
    return [{'event': p['event'], 'role': p['role'], 'at': p['at'][:10], **({'number': p['invoice']} if p.get('invoice') else {})} for p in papers]


def _refunds(papers):
    """What came back, each once: the shop says it when it takes the thing back and again when it pays, and the payment service says it too."""
    out = []
    for p in papers:
        if p['role'] != 'refund' or not p.get('total'):
            continue
        on = p.get('date') or p['at'][:10]
        if not any(x['total'] == p['total'] and x['currency'] == p['currency'] and x['event'] != p['event'] and abs((_day(x['on']) - _day(on)).days) <= SAME_DAYS for x in out):
            out.append({'total': p['total'], 'currency': p['currency'], 'on': on, 'event': p['event'], **({} if p.get('date') else {'by': 'mail'})})
    return out


def _wrote(papers):
    """{a sender's own site: [(message, kind of paper, day)]}."""
    out = {}
    for p in papers:
        if p.get('site') and p['site'] not in admin_papers.SHARED_SITES:
            out.setdefault(p['site'], []).append((p['event'], p['role'], _day(p['at'])))
    return out


def _new_sender(g, wrote):
    """An invoice alone, from someone who never sent another paper: it may not be the owner's, or not even real. A second one within
    SAME_DAYS says nothing: it may be its reminder."""
    if g.roles != {'invoice'}:
        return False
    mine = {p['event'] for p in g.papers}
    return not any(event not in mine and (role != 'invoice' or abs((day - g.day).days) > SAME_DAYS) for site in {p.get('site') for p in g.papers} for event, role, day in wrote.get(site, ()))


def _buy(db, g, area, shops, clear, called, wrote):
    papers = _told(g, clear)
    number = _first(papers, 'order') or _first(papers, 'invoice')
    main = next((p for role in ('order', 'invoice', 'receipt') for p in papers if p['role'] == role and p.get('total')), None)
    if main and main['role'] == 'invoice' and len({p['invoice'] for p in papers if p['role'] == 'invoice' and p.get('invoice')}) > 1 and len({p['total'] for p in papers if p['role'] == 'invoice' and p.get('total')}) > 1:
        main = next((p for p in papers if p['role'] == 'receipt' and p.get('total')), None)  # invoices of parts: none of them is what the order cost
    proves = _proof(papers, shops)
    proof = next((p for p in papers if p['id'] in g.proven or proves(p)), None)
    stated = _first(papers, 'date', ('order',)) or _first(papers, 'date', ('receipt', 'invoice')) or next((p['date'] for p in papers if p.get('by') == 'shop'), None)
    bought = stated or papers[0]['at'][:10]
    parts = parcels(papers)
    delivered = max((i['delivered_on'] for i in parts if i.get('delivered_on')), default=None)
    if back := max((p['at'][:10] for p in papers if p['role'] == 'return'), default=None):
        for i in parts:  # it goes back, so it came, though nothing says when
            if i.get('state') in ('shipped', 'out', 'pickup', 'delayed') and i['at'][:10] < back:
                i.update(state='delivered', by='return')
    supplier, senders = _first(papers, 'supplier'), _senders(g, papers, called) if g.several or g.markets else []
    # what the marketplace itself says of returns and warranty counts before what its seller does
    terms = sorted(papers, key=lambda p: p['event'] in g.markets) if g.markets else papers
    numbers = [n for n in dict.fromkeys(p['order'] for p in papers if p.get('order')) if bare(n) != bare(number)] if g.several else []
    due = all(p.get('due') for p in papers)
    items = [] if due else _items(papers, g.several)
    if not items and not due:  # a mail that names it as a plan; the shop's own name is no thing
        shop = {admin_papers.supplier_key(p.get('supplier') or '') for p in papers}
        items = [{'name': x} for x in (_last(papers, 'plan'), _last(papers, 'product')) if x and admin_papers.supplier_key(x) not in shop][:1]
    row = {'supplier': ' · '.join(senders) or supplier or '', 'senders': senders if len(senders) > 1 else None, 'number': number, 'numbers': numbers, 'bought_on': bought, 'bought_by': None if stated else 'mail', 'items': items, 'parcels': parts,
           'total': main and main['total'], 'currency': main and main['currency'], 'currency_by': main and main.get('currency_by'),
           'paid': proof and {'on': proof.get('date') or proof['at'][:10], 'event': proof['event'], **({} if proof.get('date') else {'by': 'mail'})},
           'invoices': [{'event': p['event'], 'number': p.get('invoice')} for p in papers if p.get('invoice') or p['role'] == 'invoice'],
           'refunds': _refunds(papers), 'refunded': any(p['role'] == 'refund' for p in papers), 'bought': any(p.get('bought') for p in papers),
           'canceled': any(p['role'] == 'canceled' for p in papers), 'return': _until(terms, 'return', 'return_days', bought, delivered),
           'warranty': _until(terms, 'warranty', 'warranty_months', bought, delivered), **_side(papers, area), 'papers': _evidence(papers),
           'due': due, 'unconfirmed': not due and _new_sender(g, wrote), 'odd': any(p.get('odd') for p in papers), 'only_parcel': not due and not (supplier and (main or number or _items(papers) or g.roles & {'order', 'invoice', 'receipt'}))}
    if row['odd']:
        row['unconfirmed'] = True
    elif row['unconfirmed']:
        row.update(named=any(p.get('named') for p in papers), of=[p['id'] for p in papers])
    elif lines.bill(row):  # asked too whether it is a cost at all, and what it is (names.py); its company's other names (bills.py)
        row.update(named=any(p.get('named') or p.get('bill') for p in papers), of=[p['id'] for p in papers], firm=_last(papers, 'firm') or _last(papers, 'product'),
                   sites=sorted({p['site'] for p in papers if p.get('site')} - admin_papers.SHARED_SITES))
    if lines.bill(row):
        row.update(payers.side(db, row['supplier']))
    if not back and not row['refunds'] and not row['canceled'] and not row['only_parcel']:
        _went_back(parts)
    return _row_id(db, 'b', g, number and bare(number), area), {k: v for k, v in row.items() if v not in (None, [], False)}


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


def stopped(last, period, today):
    """Whether a payment has been away for one period and a half."""
    return _after_end(last, 365 * 3 // (2 * A_YEAR[period])) < today


def _after_end(day, days):
    return (_day(day) + dt.timedelta(days=days)).isoformat()


def _yearly(papers, charges, period):
    """What a year costs: a yearly settlement when there is one, else what the last payment comes to over a year."""
    bill = next((p for p in reversed(papers) if p.get('settlement') and not p.get('left') and p.get('total') and p.get('usage_from') and p.get('usage_to')
                 and 350 <= (_day(p['usage_to']) - _day(p['usage_from'])).days <= 380), None)
    if bill:
        return {'total': bill['total'], 'currency': bill['currency'], 'how': 'settlement', 'event': bill['event']}
    last = charges[-1] if charges else None
    if not last or not period:
        return None
    return {'total': format(Decimal(last['total']) * A_YEAR[period], 'f'), 'currency': last['currency'], 'how': 'worked out', 'event': last['event']}


def _contract(db, g, area, shops, clear, today):
    # what the second look found (second.py) only adds: what another message says stays first, whatever its day
    by_day = _told(g, clear)
    papers = sorted(by_day, key=lambda p: p.get('by') != 'second')
    proves = _proof(papers, shops)
    kind = 'utility' if any(p['about'] == 'utility' for p in papers) else 'subscription'
    charges = {}

    def one(c, p):
        """Whether a paper is about this payment: an invoice and its receipt are, and so are the supplier's receipt and the payment service's. On
        one day only two of one kind from one sender, each with a number of its own, are two."""
        if abs((_day(c['on']) - _day(p.get('date') or p['at'])).days) <= 1:
            return c['role'] != p['role'] or c['site'] != p.get('site') or not (c['number'] and p.get('invoice')) or bare(c['number']) == bare(p['invoice'])
        if (c['site'] in admin_papers.PAYERS) != (p.get('site') in admin_papers.PAYERS):
            return True  # each has a number of its own
        return bare(c['number']) == bare(p['invoice']) if c['number'] and p.get('invoice') else c['role'] != p['role'] or bool(c['number'] or p.get('invoice'))

    def again(c, p, days):
        """Whether a paper is about this payment, so many days from it: close by, or its reminder or copy, with the same number."""
        return days <= PAIR_DAYS and one(c, p) or days <= REMIND_DAYS and c['role'] == p['role'] and bool(c['number'] and p.get('invoice')) and bare(c['number']) == bare(p['invoice'])
    for p in papers:
        if _costs(p) and p['role'] in ('receipt', 'invoice', 'order') and not _apart(p):
            on = p.get('date') or p['at'][:10]
            key = next((k for k, c in charges.items() if c['total'] == p['total'] and sums_meet({(c['currency'], 0)}, {(p['currency'], 0)}) and again(c, p, abs((_day(c['on']) - _day(on)).days))), p['id'])
            held = charges.get(key, {})
            charges[key] = {**{k: held[k] for k in ('billed', 'got') if k in held}, **({'billed': min(on, held.get('billed', on))} if p['role'] == 'invoice' else {'got': on} if p['role'] == 'receipt' else {}),
                            'on': on, 'total': p['total'], 'currency': held['currency'] if held and (not p['currency'] or p['currency'] in SHARED) else p['currency'], 'event': p['event'], 'role': p['role'], 'site': p.get('site'), 'number': p.get('invoice') or held.get('number'),
                            'paid': proves(p) or held.get('paid', False)}
    charges = payments.settled(charges.values(), [(p.get('date') or p['at'][:10], p.get('invoice') or '') for p in papers if p['role'] == 'invoice' and not p.get('total')])
    collected = bool(charges) and all(p.get('site') in admin_papers.PAYERS for p in papers if p.get('total'))
    charges = [{k: v for k, v in c.items() if k not in ('role', 'site', 'number', 'got') and v} for c in charges]
    period, how = _period(papers, charges)
    sums, coming = payers.by_month(charges) if period in (None, 'month') else ([], '')
    if sums and not period:
        period, how = 'month', 'worked out'
    until = _runs(papers, period, today)
    if until['ends'] and charges and papers[-1]['role'] != 'canceled':  # paid for after that day: the trial became a plan, or the contract went on
        tried = any(p.get('trial') and p.get('ends') == until['ends'] for p in papers)
        if charges[-1]['on'] >= _after_end(until['ends'], 0 if tried else FINAL_DAYS):
            until = {**until, 'ends': None, 'worked': [w for w in until['worked'] if w != 'ends']}
    stated = _last(papers, 'next')
    following = {'day': stated, 'how': 'stated'} if stated and stated >= today else None
    if not following and period and charges:
        following = {'day': max(_after(coming or charges[-1]['on'], period).isoformat(), charges[-1]['on']), 'how': 'worked out'}
    over = bool(following and following['how'] == 'worked out' and stopped(charges[-1]['on'], period, today))  # a payment that never came
    ending = next((p for p in reversed(papers) if p.get('ends')), {})
    last = (sums or [c for c in charges if not c.get('loose')] or [{}])[-1]
    once = {} if last else next((p for p in reversed(papers) if _costs(p) and not p.get('left')), None) or next((p for p in reversed(papers) if _costs(p)), {})
    measured = next((p for p in reversed(papers) if p.get('usage')), None)
    row = {'supplier': _last(papers, 'supplier') or '', 'product': _last(papers, 'product'), 'through': _last(papers, 'through'), 'named': any(p.get('named') for p in papers), 'of': [p['id'] for p in by_day],
           'plan': _last(papers, 'plan'), 'domain': _only(sorted(g.domains)), 'several': len(g.domains) > 1, 'utility': _last(papers, 'utility'), 'numbers':
           {k: _last(papers, k) for k in ('contract', 'customer') if _last(papers, k)}, 'price': last.get('total') or once.get('total') or _last(papers, 'total'),
           'currency': last.get('currency') or once.get('currency') or next((p.get('currency') for p in reversed(papers) if p.get('total')), None), 'sums': sums, 'collected': collected, 'period': period, 'period_by': how, 'next': None if over else following, 'charges': charges[-CHARGES:], 'more': len(charges) > CHARGES,
           **until, 'trial': bool(ending.get('trial')) and until['ends'] == ending['ends'], 'canceled': papers[-1]['role'] == 'canceled', 'quiet': over,
           'address': _last(papers, 'address'), 'meter': _last(papers, 'meter'), 'power': _last(papers, 'power'),
           'usage': measured and {k: measured[k] for k in ('usage', 'unit', 'usage_from', 'usage_to') if measured.get(k)},
           'yearly': _yearly(papers, sums or [c for c in charges if not c.get('loose')], period), **(payers.side(db, _last(papers, 'supplier')) or _side(papers, area)), 'papers': _evidence(by_day[-60:]), 'added': papers[-1].get('by') == 'second'}
    change = next((p for p in reversed(papers) if p.get('new_price')), None)
    if _apart(once):  # not what it costs each month or quarter: that is the amount the bill sets for what comes, when it does
        row['period'] = row['period_by'] = None
        if change:
            row.update(price=change['new_price'], currency=change['currency'], period=period if period in ('week', 'month', 'quarter', 'halfyear') else 'month', period_by='stated')
    elif change and (not change.get('new_from') or change['new_from'] >= today):
        row['change'] = {'price': change['new_price'], 'currency': change['currency'], 'from': change.get('new_from'), 'event': change['event']}
    number = row['numbers'].get('contract') or row['numbers'].get('customer')
    tail = f"{bare(number)}|{bare(row.get('meter')) if not row['numbers'].get('contract') else ''}|{g.utility}|{'' if row['numbers'].get('contract') else plain(row['plan']).casefold()}" if number else None
    return _row_id(db, 'c', g, tail, area), kind, {k: v for k, v in row.items() if v not in (None, [], {}, False)}


def _misnamed(g):
    """The papers of a line that were named (names.py) while they were on a line of another company."""
    called = {p['supplier'] for p in g.papers if p.get('supplier')}
    return {p['id'] for p in g.papers if called and p.get('asked') and not any(alike.same_name(p['asked'], n) for n in called)}


TELLS = ('period', 'next', 'renews', 'trial', 'ends', 'term_months', 'term_days', 'notice_by', 'notice_months', 'notice_days', 'new_price', 'settlement', 'advance', 'usage', 'meter', 'contract')
OF_CONTRACT = {'choice', 'plan', 'period', 'price', 'next', 'ends', 'notice_by', 'hide_subs'}  # what the owner says only of one
STEADY = 3  # payments at a regular pace that prove it repeats, whatever they come to; two do when they are the same amount


def _repeats(papers, row):
    """Whether something proves that it is paid again and again: a message says so, or the payments come at a regular pace. Else it was
    bought once, however the reader called it."""
    if any(p.get('bill') for p in papers) or all(p.get('site') in admin_papers.PAYERS and alike.own_site(p['site'], p.get('supplier')) for p in papers):
        return False  # paid by law, or what a payment service kept of the payments it handled (names.py): a bill
    charges = row.get('charges', ())
    if _pace(charges) and (len(charges) >= STEADY or charges[-1]['total'] == charges[-2]['total']):
        return True
    return not any(p.get('once') for p in papers) and any(p.get(k) for p in papers for k in TELLS)


OFTEN = 6  # messages a year of one that is paid each month


def _keeps(g, r, bills):
    """What keeps a line under Subscriptions, none when it is a bill that comes now and then, not something to keep or cancel: nothing says that it is a plan, ends
    or goes on. Without an amount also when the company's others are bills, and one a month that never says what it costs stays. With an amount only a yearly one of
    which there are just invoices, two at least, that name nothing but the company. In plain words, for why.py."""
    row = r['row']
    if r['kind'] == 'utility' or not row.get('named'):  # looked at first (names.py): it may be a fake
        return ['utility' if r['kind'] == 'utility' else 'not named yet']
    if not row.get('price') and any(alike.same_name(row.get('supplier'), n) for n in bills):
        return []
    newest = _day(g.papers[-1]['at'])
    holds = {'contract papers only': g.roles == {'contract'}, 'plan': row.get('plan')}
    if row.get('price'):
        holds |= {'not yearly': row.get('period') != 'year', 'more than invoices': g.roles != {'invoice'}, 'under two charges': len(row.get('charges', ())) < 2, 'domains': g.domains,
                  'product': row.get('product') and not any(alike.part_of(row['product'], p.get('supplier')) for p in g.papers), 'items': any(p.get('items') for p in g.papers)}
    else:
        holds['comes often'] = row.get('period') in ('week', 'month') or sum((newest - _day(p['at'])).days < 365 for p in g.papers) >= OFTEN
    said = [k for k in TELLS if k != 'period' and (k != 'contract' or row.get('price')) and any(p.get(k) for p in g.papers)]
    return [*(k for k, held in holds.items() if held), *('says ' + k for k in said)]


def _pace(charges):
    return _period([], charges)[0] if len(charges) > 1 else None


def _runs(papers, period, today):
    """{'ends', 'notice_by', 'renews', 'notice', 'worked'}: the end and the last day to cancel as a message says them, else worked out from its terms (`worked`
    names those). One that goes on by itself has the end of the term it is in now; past a minimum term there is no end left."""
    p = next((p for p in reversed(papers) if p.get('ends') or p.get('term_months') and _last(papers, 'starts')), None)
    ends, stated = p and p.get('ends'), _last(papers, 'notice_by')
    renews = any(x.get('renews') for x in papers)
    notice = next(({k: x[f'notice_{k}'] for k in ('months', 'days') if x.get(f'notice_{k}')} for x in reversed(papers) if x.get('notice_months') or x.get('notice_days')), None)
    worked = []
    if p and not ends:
        ends = (months_on(_day(p.get('starts') or _last(papers, 'starts')), p['term_months']) - dt.timedelta(days=1)).isoformat()
        worked = ['ends']
    again = _last(papers, 'term_months') or (12 if period == 'year' else None)
    if ends and ends < today and renews and again:
        first, n = _day(ends) + dt.timedelta(days=1), 0  # by the day after, so the last day of a month stays that
        while ends < today:
            n += again
            ends = (months_on(first, n) - dt.timedelta(days=1)).isoformat()
        worked = ['ends']
    if worked and ends < today:
        ends = None
    if notice and ends and (not stated or stated < today):
        day = months_on(_day(ends) + dt.timedelta(days=1), -notice['months']) - dt.timedelta(days=1) if notice.get('months') else _day(ends) - dt.timedelta(days=notice['days'])
        if day.isoformat() >= today:
            stated, worked = day.isoformat(), [*worked, 'notice_by']
    return {'ends': ends, 'notice_by': stated, 'renews': renews, 'notice': notice, 'worked': worked}


def _group_documents(papers, apart, along):
    """One per voucher, inspection or certificate: by its number, else from the same sender with the same last day."""
    out = []
    for p in papers:
        g = _Group(p)
        into = None if p['event'] in apart else next((h for h in out if h.suppliers & g.suppliers and h.papers[0]['document'] == p['document'] and h.papers[0]['event'] not in apart and (
            h.numbers['contract'] & g.numbers['contract'] or not (h.numbers['contract'] and g.numbers['contract']) and p.get('ends') and p['ends'] == _last(h.papers, 'ends'))), None)
        if into is None:
            out.append(g)
        else:
            into.take(g)
    return _along(out, along)


def _document(db, g, area):
    papers = sorted(g.papers, key=lambda p: (p['at'], p['id']))
    number, worth = _last(papers, 'contract'), next((p for p in reversed(papers) if p.get('total')), {})
    row = {'document': papers[0]['document'], 'named': any(p.get('named') for p in papers), 'of': [p['id'] for p in papers], 'supplier': _last(papers, 'supplier') or '', 'plan': _last(papers, 'plan'), 'number': number, 'ends': _last(papers, 'ends'),
           'price': worth.get('total'), 'currency': worth.get('currency'), 'canceled': papers[-1]['role'] == 'canceled', **_side(papers, area), 'papers': _evidence(papers[-60:])}
    return _row_id(db, 'd', g, number and f"{row['document']}|{bare(number)}", area), {k: v for k, v in row.items() if v not in (None, [], {}, False)}


# ------------------------------------------------------------------------------------------------- the owner's word

def correct(db, row_id, kind, said, stamp):
    """Keep what the owner put right on a row, tied to one of its messages, so it holds however the row is worked out
    again. kind: 'set' {field: value}, 'apart' {'event'}: that message is about something else, 'with' {'event'}: the row
    with that message is the same one, 'not' {}: nothing they bought. Returns the correction's id (take_back), or 0 when the row is gone."""
    if kind not in CORRECTIONS:
        raise ValueError(kind)
    if kind == 'set':
        said = {k: v for k, v in (said or {}).items() if k in FIELDS}
        if not said:
            raise ValueError(kind)
    events = [r[0] for r in db.execute('SELECT event_id FROM admin_uses WHERE row_id=? ORDER BY event_id', (row_id,))]
    if not events:
        return 0
    if kind == 'apart' and said.get('event') not in events or kind == 'with' and not isinstance((said or {}).get('event'), int):
        raise ValueError(kind)
    event = said['event'] if kind == 'apart' else events[0]
    kept = db.execute('INSERT INTO admin_said(row_id,event_id,what_kind,said,created_at) VALUES(?,?,?,?,?)',
                      (row_id, event, kind, json.dumps(said or {}, ensure_ascii=False), stamp)).lastrowid
    _mark(db, [event, *([said['event']] if kind == 'with' else [])])
    return kept


def _mark(db, events):
    """The suppliers and parcels of these messages are to be worked out again (settle); their refs."""
    found = [r[0] for r in db.execute("SELECT DISTINCT r.ref_key FROM admin_papers p JOIN admin_refs r ON r.paper_id=p.id WHERE p.event_id IN (SELECT value FROM json_each(?)) "
                                      "AND r.ref_key GLOB '[st]:*'", (json.dumps(events),)).fetchall()]
    for ref in found:
        admin_papers.state(db, 'again:' + ref, '1')
    admin_papers.changed(db)
    return found


def take_back(db, said_id):
    """Undo of a correction: what the messages say stands again. Returns the refs to work out again (settle), [] when it is no more."""
    held = db.execute('SELECT event_id,what_kind,said FROM admin_said WHERE id=?', (said_id,)).fetchone()
    if not held:
        return []
    db.execute('DELETE FROM admin_said WHERE id=?', (said_id,))
    return _mark(db, [held['event_id'], *([json.loads(held['said'])['event']] if held['what_kind'] == 'with' else [])])  # both sides stand apart again


def refs(db, said_id):
    """What a correction just kept has worked out again."""
    return _mark(db, [db.execute('SELECT event_id FROM admin_said WHERE id=?', (said_id,)).fetchone()[0]])


def _said(db, papers):
    return [dict(r) | {'said': json.loads(r['said'])} for r in db.execute(
        'SELECT id,row_id,event_id,what_kind,said,created_at FROM admin_said WHERE event_id IN (SELECT value FROM json_each(?)) ORDER BY id', (json.dumps(sorted({p['event'] for p in papers})),))]


def _arrived(row, day, said):
    """The owner's word on what was coming when they gave it; one sent, or in trouble, after that isn't there yet."""
    for i in row.get('parcels', ()):
        if i.get('state') not in lines.OVER and (i.get('at') or '') <= said:
            i.update(state='delivered', delivered_on=day, by='owner')
    for what, term in (('return', 'return_days'), ('warranty', 'warranty_months')):
        k = row.get(what)
        if k and not k.get('day') and k.get(term):
            k['day'] = (_day(day) + dt.timedelta(days=k[term]) if what == 'return' else months_on(_day(day), k[term])).isoformat()


def _put_right(rows, said):
    """The owner's corrections on the rows worked out: by the row's id, else by the message they were made on. Returns
    the corrections to tie to another row's id: [(row id, correction's id)]."""
    moved = []
    for c in said:
        if c['what_kind'] not in ('set', 'not'):
            continue
        at = next((r for r in rows if r['id'] == c['row_id']), None) or next((r for r in rows if c['event_id'] in r['events']), None)
        if at is None:
            continue
        if at['id'] != c['row_id']:
            moved.append((at['id'], c['id']))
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
                    if not row.get('items'):
                        row['serial'] = flat(serial, 40)
                    elif str(n).isdigit() and int(n) < len(row['items']):
                        row['items'][int(n)]['serial'] = flat(serial, 40)
            elif field == 'mine':  # an invoice from a new sender the owner says is theirs
                row.pop('unconfirmed', None)
            elif field == 'manual':  # found for one of its things (manuals.py)
                for item in row.get('items', ()):
                    if isinstance(value, dict) and item['name'] == value.get('name'):
                        item['manual'] = {k: v for k, v in value.items() if k != 'name'}
            elif field == 'arrived':  # the parcels that were still coming; a term from the delivery has its day now
                _arrived(row, value, c['created_at'])
            elif field == 'waiting':  # not there yet, said on that day (lines.py)
                row['waiting'] = value
            elif field == 'files':  # the owner's own (own.py)
                row['files'] = [*row.get('files', ()), *value]
            elif field == 'unfile':
                row['files'] = [f for f in row.get('files', ()) if f['id'] != value]
            elif field == 'name':
                row['items'] = [{**(row.get('items') or [{}])[0], 'name': value}, *row.get('items', ())[1:]]
            elif field == 'ends' and at['kind'] != 'purchase':
                row.update(ends=value, worked=[x for x in row.get('worked', ()) if x != 'ends'])
            elif field == 'price':
                row['price'] = value
                if (row.get('yearly') or {}).get('how') == 'worked out' and row.get('period'):
                    row['yearly'] = {'total': format(Decimal(value) * A_YEAR[row['period']], 'f'), 'currency': c['said'].get('currency') or row['currency'], 'how': 'worked out'}
            elif field == 'choice':  # Keep or Cancel (subs.py)
                row['choice'] = value
            elif field.startswith('hide_'):  # taken off one section of the page (lines.py)
                row['hide'] = sorted({*row.get('hide', ()), field[5:]})
            elif field == 'paid':
                row['paid'] = {'on': flat(value, 10), 'how': 'owner'} if value else None
            else:
                row[field] = value
        if known := {f for f in c['said'] if f not in ('mine', 'choice', 'manual', 'arrived', 'waiting', 'files', 'unfile', 'one') and not f.startswith('hide_')}:
            row['set'] = sorted({*row.get('set', ()), *known})
    return moved


# ------------------------------------------------------------------------------------------------- written

def passed(db, today):
    """Mark the contracts whose next payment day passed, to be worked out again (settle)."""
    db.execute("INSERT OR IGNORE INTO admin_state(name,value) SELECT DISTINCT 'again:'||r.ref_key,'' FROM admin_contracts c JOIN admin_uses u ON u.row_id=c.id "
               "JOIN admin_papers p ON p.event_id=u.event_id JOIN admin_refs r ON r.paper_id=p.id WHERE c.next_on<? AND r.ref_key GLOB 's:*'", (today,))


WAITING = ("SELECT s.name FROM admin_state s WHERE s.name>='again:' AND s.name<'again;' ORDER BY EXISTS(SELECT 1 FROM admin_refs r JOIN admin_papers p ON p.id=r.paper_id "
           "JOIN admin_uses u ON u.event_id=p.event_id JOIN admin_contracts c ON c.id=u.row_id WHERE r.ref_key=substr(s.name,7) AND c.kind<>'document') DESC,s.name LIMIT ?")


def settle(store, accounts, today, limit=TOUCHED, names=None):
    """Work out again what new, changed and gone papers touch ('again:' in admin_state). The working out holds no write
    lock; only the rows that came out different are written, PUBLISH at a time, and only while nothing changed since it
    was read. names: only these of them. Those of subscriptions come first, and every supplier and parcel that is whole with the papers
    read is done with them: a portal ties many together, and they are never worked out twice. Returns how many it did; none waiting,
    or something changed meanwhile: 0."""
    with store.connect() as db:
        change = admin_papers.state(db, 'change')
        names = [r[0] for r in (db.execute(WAITING, (limit,)) if names is None else
                                db.execute('SELECT name FROM admin_state WHERE name IN (SELECT value FROM json_each(?))', (json.dumps(names),)))]
        if not names:
            return 0
        rows, moved, events, whole, wrong = _worked_out(db, [n[len('again:'):] for n in names], admin_papers.areas(accounts), today)
        writes, stale = _differences(db, rows, events)
    names = sorted({*names, *('again:' + ref for ref in whole)})
    while True:
        part, writes = writes[:PUBLISH], writes[PUBLISH:]
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if admin_papers.state(db, 'change') != change:
                return 0  # the next round works it out from what is there now
            for r in part:
                _write(db, r)
            if not writes:
                for old in stale:
                    db.execute('DELETE FROM admin_uses WHERE row_id=?', (old,))  # its row goes with them (admin_use_gone)
                db.executemany('UPDATE admin_said SET row_id=? WHERE id=?', moved)
                db.execute('DELETE FROM admin_state WHERE name IN (SELECT value FROM json_each(?))', (json.dumps(names),))
                if wrong:  # and asked again (names.py)
                    admin_papers.unname(db, wrong)
                if not left(db):
                    admin_papers.forget(db, admin_papers.SORTING)
                return len(names)


def left(db):
    """Whether something still waits to be worked out."""
    return bool(db.execute("SELECT 1 FROM admin_state WHERE name>='again:' AND name<'again;' LIMIT 1").fetchone())


def _worked_out(db, refs, areas, today, looked=None):
    """(the rows of the papers these touch, the corrections that found their row under another id, the messages read, the refs that are whole, the
    papers whose name was given to another company's line). looked: a list that gets each line with its papers and what keeps it (why.py)."""
    found, whole = _papers(db, refs)
    every = [p for p in found if not p.get('off')]  # what turned out to be spam, or no voucher
    said, rows = _said(db, found), []
    apart, links = {c['event_id'] for c in said if c['what_kind'] == 'apart'}, same.links(db)
    along = [(c['event_id'], c['said'].get('event')) for c in said if c['what_kind'] == 'with']
    called = same.called(db, [m for *_, m in links if m], {p['event'] for p in every})
    parts, wrong = {}, set()
    for p in every:
        parts.setdefault(areas.get(p['account'], p['account']), []).append(p)
    for area, papers in sorted(parts.items()):  # Personal and a company's, or two companies', never meet
        shops, clear, wrote = _shops(papers), {**_clear(papers), OWN: admin_papers.own_currency(db)}, _wrote(papers)
        papers, free = _named_currency(papers, clear), []
        groups, once = _odd(_group_contracts([p for p in papers if p['about'] not in ('purchase', 'document')], apart, along))
        law = {p['supplier'] for p in papers if p.get('bill') and p.get('supplier')}
        lines_ = []
        for g in groups:
            wrong |= _misnamed(g)
            row_id, kind, row = _contract(db, g, area, shops, clear, today)
            events = {p['event'] for p in g.papers}
            owned = any(c['what_kind'] == 'set' and c['event_id'] in events and OF_CONTRACT & c['said'].keys() for c in said)
            if not owned and kind != 'utility' and _free(g.papers):
                free += [{**p, 'due': 1} for p in g.papers]
            elif owned or _repeats(g.papers, row):
                lines_.append((g, owned, {'id': row_id, 'kind': kind, 'row': row, 'events': events}))
            elif any(p.get('bill') for p in g.papers):  # a bill, whatever plan or next day it names
                once += [{**p, 'due': 1} for p in g.papers]
            else:
                once += [p for p in g.papers if p['role'] in ('order', 'invoice', 'receipt', 'refund', 'canceled')]
        law |= {p['supplier'] for p in once if p.get('supplier') and p['role'] in ('invoice', 'receipt')} - {r['row'].get('supplier') for _, _, r in lines_ if r['row'].get('price')}
        for g, owned, r in lines_:
            kept = ['set by the owner'] if owned else _keeps(g, r, law)
            if looked is not None:
                looked.append((r, g, kept))
            if not kept:
                once += [{**p, 'due': 1} for p in g.papers]
            else:
                rows.append(r)
        for g in _group_buys([*(p for p in papers if p['about'] == 'purchase'), *once, *free], apart, along, links):
            row_id, row = _buy(db, g, area, shops, clear, called, wrote)
            rows.append({'id': row_id, 'kind': 'purchase', 'row': row, 'events': {p['event'] for p in g.papers}})
        for g in _group_documents([p for p in papers if p['about'] == 'document'], apart, along):
            row_id, row = _document(db, g, area)
            rows.append({'id': row_id, 'kind': 'document', 'row': row, 'events': {p['event'] for p in g.papers}})
    seen = set()
    for r in rows:  # two rows never share an id (one number on two contracts of a supplier)
        while r['id'] in seen:
            r['id'] += '+'
        seen.add(r['id'])
    moved = _put_right(rows, said)
    return rows, moved, {p['event'] for p in found}, whole, wrong


def _differences(db, rows, events):
    """(the rows to write, the ids of those that are no more), against what is there."""
    old = {}  # but those the Subscriptions routine brought ('r:', subs.py): no paper makes them again
    for r in db.execute("SELECT row_id,event_id FROM admin_uses WHERE row_id NOT GLOB 'r:*' AND row_id IN (SELECT row_id FROM admin_uses WHERE event_id IN (SELECT value FROM json_each(?)))", (json.dumps(sorted(events)),)):
        old.setdefault(r['row_id'], set()).add(r['event_id'])
    ids = json.dumps(sorted(old))
    held = {r['id']: r['said'] for r in db.execute('SELECT id,said FROM admin_buys WHERE id IN (SELECT value FROM json_each(?))', (ids,))}
    held.update((r['id'], r['said']) for r in db.execute('SELECT id,said FROM admin_contracts WHERE id IN (SELECT value FROM json_each(?))', (ids,)))
    writes = []
    for r in rows:
        r['text'] = None if r.get('gone') else json.dumps(r['row'], ensure_ascii=False)
        if old.get(r['id']) != r['events'] or held.get(r['id']) != r['text']:
            writes.append(r)
    return writes, sorted(old.keys() - {r['id'] for r in rows})


def _look_on(row):
    """The day a contract has to be worked out again (passed): its next payment, or an end that moves on or falls away then."""
    moves = row.get('ends') if row.get('renews') or 'ends' in row.get('worked', ()) else None
    return min(filter(None, ((row.get('next') or {}).get('day'), moves)), default=None)


def _write(db, r):
    row = r['row']
    db.execute('DELETE FROM admin_uses WHERE row_id=?', (r['id'],))  # its row goes with them
    if not r.get('gone') and r['kind'] == 'purchase':
        db.execute('INSERT INTO admin_buys(id,bought_on,said) VALUES(?,?,?)', (r['id'], row['bought_on'], r['text']))
        lines.write(db, r['id'], row)
        admin_papers.state(db, 'same-look:' + r['id'], '')
    elif not r.get('gone'):
        db.execute('INSERT INTO admin_contracts(id,kind,next_on,ends_on,said) VALUES(?,?,?,?,?)',
                   (r['id'], r['kind'], _look_on(row), row.get('ends'), r['text']))
    if not r.get('gone') and row.get('of') and not row.get('named'):
        admin_papers.mark(db, 'name-look', [r['id']])
    # what it rests on stays noted for one the owner took out too, so it isn't made again and goes with its messages
    db.executemany('INSERT INTO admin_uses(event_id,row_id) VALUES(?,?)', [(e, r['id']) for e in sorted(r['events'])])
