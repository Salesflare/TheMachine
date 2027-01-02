"""Who pays for a subscription or contract on the Admin page: one of the owner's own companies, or Personal.

The company it is billed to comes first, then the company the mailbox belongs to, then Personal; the names are the ones the
owner's connections are in (todo_areas), never a list here. What the owner chose for a supplier wins and stays, also for what
that supplier sends later. Someone with one side only sees no groups.

Also what a group's lines come to a year, and what was paid in each month, in the owner's own currency (rates.py)."""
import datetime as dt
import json
from collections import Counter
from decimal import Decimal

from machine import todo_areas
from machine.admin import alike, papers, payments, rates
from machine.admin.checks import SHARED, plain, sums_meet

PERSONAL, WORK = todo_areas.PERSONAL, todo_areas.WORK
VARIES = Decimal('1.5')  # two payments further apart than this are no price that went up
COVERED = 6              # months with a payment the graph needs
STEADY = 4               # payments on the same days that prove two lines one
SAME_DAYS = 3            # two lines of one supplier with the same price, paid within so many days, are one


def _number(day):
    return dt.date.fromisoformat(day[:10]).toordinal()


def of(accounts):
    """[(id, name)]: the owner's companies by name, then Personal; Work without a name when no company is known."""
    firms = [(c['id'], todo_areas.name(c['id'], [a for a in accounts if a.get('boundary') == c['id']])) for c in todo_areas.owner_companies(accounts)]
    sides = {todo_areas.area_of_account(a) for a in accounts}
    return firms + ([(WORK, '')] if not firms and any(s and s != PERSONAL for s in sides) else []) + ([(PERSONAL, '')] if PERSONAL in sides or firms else [])


def _name(db, supplier):
    return 'payer:' + papers.hashed(db, 'k', papers.supplier_key(supplier or ''))


def pin(db, supplier, area=None):
    """What the owner chose for a supplier: 'personal', a company as a hash, or ''. With area: keep it; '' forgets it."""
    if not papers.supplier_key(supplier or ''):
        return ''
    if area is None:
        return papers.state(db, _name(db, supplier)) or ''
    if area:
        papers.state(db, _name(db, supplier), mark(db, area))
    else:
        papers.forget(db, _name(db, supplier))
    return area


def mark(db, area):
    return area if area in (PERSONAL, WORK) else papers.hashed(db, 'a', area)


def side(db, supplier):
    """{'side', 'side_by'} as the owner chose for this supplier, or {}."""
    chosen = pin(db, supplier)
    return {'side': PERSONAL if chosen == PERSONAL else WORK, 'side_by': 'owner'} if chosen else {}


def _is(firm, billed):
    """Whether a name on an invoice is this company: the same name, or that name with more behind it (Acme Europe)."""
    known = {papers.supplier_key(firm['name'])} | {papers.supplier_key(d.partition('.')[0]) for d in firm['domains'] if d not in papers.FREE_MAIL}
    words = str(billed or '').split()
    return bool(known - {''} & {papers.supplier_key(' '.join(words[:n])) for n in range(1, len(words) + 1)})


def called(name, firm, rows):
    """A company's name for a heading: as its invoices write it when all that is known of it is its site."""
    if '.' not in name or not firm:
        return name
    billed = Counter(papers.shown_name(r['billed']) for r in rows if _is(firm, r.get('billed')) and '.' not in r['billed'])
    return billed.most_common(1)[0][0] if billed else todo_areas.name(firm['id'])


class Payers:
    def __init__(self, db, accounts, owner=''):
        self.db, self.firms, self.all = db, todo_areas.owner_companies(accounts), of(accounts)
        self.ids = [i for i, _ in self.all]
        self.where = {a.get('id'): (a.get('boundary') if a.get('boundary') in self.ids and todo_areas.area_of_account(a) != PERSONAL else todo_areas.area_of_account(a)) for a in accounts}
        self.owner = papers.supplier_key(owner)

    def own(self, r):
        """Whether the owner is the one who sent it: an invoice of their own to a customer, or to the same company. From one of
        their companies to another it is a cost of that other one."""
        supplier = r['row'].get('supplier')
        by = [f for f in self.firms if _is(f, supplier)]
        if not by:
            return bool(self.owner and papers.supplier_key(supplier or '') == self.owner)
        return not any(f not in by and _is(f, r.get('billed')) for f in self.firms)

    def group(self, r):
        row = r['row']
        if chosen := r.get('pin') or pin(self.db, row.get('supplier')):
            if found := next((i for i in self.ids if mark(self.db, i) == chosen), None):
                return found
        if row.get('side_by') == 'owner' and row.get('side') == PERSONAL:
            return PERSONAL
        if firm := next((f for f in self.firms if _is(f, r.get('billed'))), None):
            return firm['id']
        if row.get('side') != WORK:
            return PERSONAL
        at = self.where.get(r.get('account'))
        if at in self.ids and at != PERSONAL:
            return at
        return self.firms[0]['id'] if len(self.firms) == 1 else WORK


def varies(row):
    """Whether what it costs changes from bill to bill (an ad account, a cloud bill): no price, so nothing a year adds up to."""
    if (row.get('yearly') or {}).get('how') == 'settlement':
        return False
    last = [c for c in costs(row) if c['currency'] == row.get('currency')][-4:]
    amounts = [Decimal(c['total']) for c in last]
    if len(set(amounts)) < 2 or len(amounts) > 2 and amounts[-1] == amounts[-2]:  # the same again: a first month for less is over
        return False
    return len(set(amounts)) > 2 or max(amounts) > VARIES * max(min(amounts), Decimal('0.01'))


def by_month(charges):
    """([what was paid in each month], the payment the next one comes a month after) of a company that sends several bills a month, or ([], ''). A month
    with fewer than the one before isn't over yet: left out."""
    months = {}
    for c in charges:
        if not c.get('loose'):  # the payment of another month's bill
            months.setdefault(c['on'][:7], []).append(c)
    of = [months[m] for m in sorted(months)]
    begun = of.pop() if len(of) > 1 and len(of[-1]) < len(of[-2]) else []
    last = of[-4:]
    numbers = [int(m[0]['on'][:4]) * 12 + int(m[0]['on'][5:7]) for m in last]
    several = sum(len(m) > 1 for m in last)
    if several < 2 or 2 * several < len(last) or numbers[-1] - numbers[0] != len(last) - 1 or len({c['currency'] for m in last for c in m}) > 1:
        return [], ''
    return [{'on': m[0]['on'], 'total': format(sum(Decimal(c['total']) for c in m), 'f'), 'currency': m[-1]['currency'], 'event': m[-1]['event']} for m in of[-13:]], of[-1][len(begun)]['on']


def costs(row):
    """What a line's price comes from: its payments, or each month's together when several come in one."""
    return row.get('sums') or [c for c in row.get('charges', ()) if not c.get('loose')]


def _off_beat(row, length):
    """Whether the payments seen are further apart, each time, than the period says: a yearly amount read as monthly."""
    days = sorted({_number(c['on']) for c in row.get('charges', ())})
    gaps = [b - a for a, b in zip(days, days[1:]) if b - a > 5]
    return bool(gaps) and min(gaps) > 1.8 * length


def counted(row, a_year):
    """Whether a line belongs in the yearly total."""
    if not row.get('yearly') or row.get('trial') or row.get('canceled') or varies(row):
        return False
    return row['yearly'].get('how') == 'settlement' or bool(row.get('period')) and not _off_beat(row, 365 / a_year[row['period']])


def beat(row):
    """(the days a line was paid, the same with the ones so close to them)."""
    days = frozenset(_number(on) for on in {payments.paid_on(c) for c in row.get('charges', ())})
    return days, frozenset(d + n for d in days for n in range(-SAME_DAYS, SAME_DAYS + 1))


def together(a, b, *beats):
    """Whether two lines cost the same and were paid on the same days, two at least and nearly all of them: a message can be missing. beats: their beat(), when it is known."""
    (days, _), (_, near) = sorted(beats or (beat(a), beat(b)), key=lambda x: len(x[0]))
    return len(days) > 1 and 4 * len(days & near) >= max(8, 3 * len(days)) and bool(a.get('price')) and a['price'] == b.get('price') and sums_meet({(a['currency'], 0)}, {(b['currency'], 0)})


def _in_step(a, b):
    """Whether an amount that changed did so in both, on the same day."""
    first, then = ([(_number(payments.paid_on(c)), c['currency'], c['total']) for c in x.get('charges', ())] for x in (a, b))
    few, many = sorted((first, then), key=len)
    return len({x[2] for x in few}) > 1 and all(any(abs(d - o) <= SAME_DAYS and sums_meet({(c, t)}, {(k, s)}) for o, k, s in many) for d, c, t in few)


def _named_by(a, b):
    """Whether one line says the other's company or product: a brand, and the company behind it."""
    names = [[x[k] for k in ('supplier', 'product') if x.get(k)] for x in (a, b)]
    if any(alike.same_name(x, y) for x in names[0] for y in names[1]):
        return True
    said = [f" {' '.join(plain(x.get(k)).casefold() for k in ('supplier', 'plan', 'through'))} " for x in (a, b)]
    return any(len(n) > 2 and f' {n} ' in text for of, text in zip(names, reversed(said)) for n in (plain(papers.shown_name(x)).casefold() for x in of))


def _collected(a, b):
    """Whether one line has the company's own receipts and the other those of the service that collects for it: the same payments, though each has numbers
    of its own. Without a name they share, STEADY of them, each on the same day."""
    if bool(a.get('collected')) == bool(b.get('collected')):
        return False
    first, then = sorted((beat(x)[0] for x in (a, b)), key=len)
    same = sum(any(abs(d - o) <= 1 for o in then) for d in first)
    return same == len(first) and same >= STEADY and len(first) * 4 >= 3 * len(then) or _named_by(a, b)


def join(row, other):
    """A line takes over what only its other half says (twice): the owner's Keep or Cancel, the newest one, what they put right, and which currency a
    shared sign is."""
    for field in set(other.get('set', ())) - set(row.get('set', ())):
        row.update({k: other[k] for k in (field, *{'price': ('yearly',), 'side': ('side_by',)}.get(field, ())) if k in other})
        row['set'] = [*row.get('set', ()), field]
        if field == 'ends':
            row['worked'] = [x for x in row.get('worked', ()) if x != 'ends']
    if (theirs := other.get('choice')) and theirs['at'] > (row.get('choice') or {}).get('at', ''):
        row['choice'] = theirs
    sign, code = row.get('currency'), other.get('currency')
    if code in SHARED.get(sign, ()):
        row['currency'] = code
        for one in (*row.get('charges', ()), *row.get('sums', ()), *(x for x in (row.get('yearly'), row.get('change')) if x)):
            if one.get('currency') == sign:
                one['currency'] = code


def _as_paid(row):
    """A line with the price of its last payment, whatever the owner put there: that is what its other half has."""
    last = (costs(row) or [None])[-1]
    return {**row, 'price': last['total'], 'currency': last['currency']} if last and {'price', 'currency'} & set(row.get('set', ())) else row


def twice(rows):
    """The ids of the lines that are another line again."""
    return set(doubles(rows))


def doubles(rows):
    """{the id of a line that is another line again: that one's row}: the same supplier, price and period, paid on the same days or, under a name that can be the same,
    with the same next one, and no contract numbers or domain names that tell them apart; or two suppliers paid the same on the
    same days each time, one of which names the other or whose amounts changed together, or that the owner corrected as one line (`one`). The one with more messages stays."""
    out, seen, stay = {}, {}, {}

    def named(a, b):
        """A brand and the company behind it: each has its own numbers and its own words for the plan. Two of one company are told apart by them."""
        if alike.same_name(a.get('supplier'), b.get('supplier')):
            return one(a, b)
        return fits(a, b) and (_named_by(a, b) or _in_step(a, b))

    def fits(a, b):
        ours, theirs = alike.domains(a), alike.domains(b)
        return not (a.get('period') and b.get('period') and a['period'] != b['period']) and not (ours and theirs and not ours & theirs)

    def one(a, b):
        said, told = a.get('numbers') or {}, b.get('numbers') or {}
        if any(said.get(k) and told.get(k) and said[k] != told[k] for k in said) or a.get('period') and b.get('period') and a['period'] != b['period']:
            return False
        if not sums_meet({(a['currency'], a['price'])}, {(b['currency'], b['price'])}) or alike.domains(a) != alike.domains(b):
            return False
        first, then = ([_number(payments.paid_on(c)) for c in x.get('charges', ())] for x in (a, b))
        next_ = [_number(x['next']['day']) for x in (a, b) if x.get('next')]
        close = len(next_) == 2 and abs(next_[0] - next_[1]) <= SAME_DAYS
        if first and then and all(any(abs(d - o) <= SAME_DAYS for o in first) for d in then) or close and not (first and then):
            return a.get('period') == b.get('period') or alike.same_thing(a, b)
        return close and alike.same_thing(a, b)
    for r in sorted(rows, key=lambda r: (-len(r['row'].get('papers', ())), r['id'])):
        row = _as_paid(r['row'])
        key = papers.supplier_key(row.get('supplier') or '')
        if not key or not row.get('price') or not row.get('currency'):
            continue
        mine = beat(row)
        into = next((whole for o, whole in seen.get(key, ()) if one(o, row)), None) or next((whole for o, days, whole in stay.get(row['price'], ()) if together(o, row, days, mine) and (
            row.get('one') and row['one'] == o.get('one') or named(o, row) or fits(o, row) and _collected(o, row))), None)
        if into:
            out[r['id']] = into
        else:
            stay.setdefault(row['price'], []).append((row, mine, r['row']))
            seen.setdefault(key, []).append((row, r['row']))
    return out


def home(db):
    """The owner's own currency: the one most of their purchases of the newest thousand are in, else that of the country they live in. A sign that can
    be that one counts as it."""
    lives = papers.own_currency(db)
    for sql in ('SELECT said FROM admin_buys ORDER BY bought_on DESC LIMIT 1000', "SELECT said FROM admin_contracts WHERE kind<>'document' LIMIT 1000"):
        seen = Counter(rates.counts_as(c, lives) for r in db.execute(sql) if (c := json.loads(r[0]).get('currency')))
        if found := next((c for c, _ in seen.most_common() if c not in SHARED), ''):
            return found
    return lives


def _a_year(row, a_year):
    """(what it costs a year, its currency): a bill that changes each time by what the last ones came to on average."""
    if varies(row) and row.get('period') and not _off_beat(row, 365 / a_year[row['period']]):
        last = [Decimal(c['total']) for c in costs(row) if c['currency'] == row['currency']][-a_year[row['period']]:]
        return sum(last) / len(last) * a_year[row['period']], row['currency']
    return (Decimal(row['yearly']['total']), row['yearly']['currency']) if counted(row, a_year) else (None, '')


def cost(row, a_year, to, known):
    """What one line adds to total(), None when it isn't known, False when its currency has no rate."""
    if row.get('trial') or row.get('canceled'):
        return None
    amount, code = _a_year(row, a_year)
    return None if amount is None else False if (here := rates.turn(amount, code, to, known)) is None else here


def total(rows, a_year, to, known):
    """What these lines come to a year in one currency, or None. One whose currency has no rate, or whose price or period isn't
    known, is left out."""
    found = []
    for row in (r['row'] for r in rows):
        if (here := cost(row, a_year, to, known)) not in (None, False):
            found.append(here)
    return format(sum(found), '.2f') if found else None


def spent(bars):
    """{'monthly', 'past'}: what the bars of months() come to, a month over those finished since the first payment, and in all. {} without."""
    paid = [Decimal(v) for _, v in bars]
    whole = paid[next((i for i, v in enumerate(paid) if v), 0):-1]
    return {'monthly': format(sum(whole) / len(whole), '.2f'), 'past': format(sum(paid), '.2f')} if whole else {}


def months(rows, today, to, known):
    """[[month, what was paid in it]] of the last twelve, the running one last, or [] when fewer than COVERED have a payment. An
    invoice and its receipt are one payment (rows.py)."""
    year, month = int(today[:4]), int(today[5:7])
    out = {f'{(year * 12 + month - 1 - n) // 12}-{(year * 12 + month - 1 - n) % 12 + 1:02d}': None for n in range(11, -1, -1)}
    for c in (c for r in rows for c in r['row'].get('charges', ())):
        if c['on'][:7] in out and (here := rates.turn(c['total'], c['currency'], to, known)) is not None:
            out[c['on'][:7]] = (out[c['on'][:7]] or 0) + here
    return [[m, format(v or 0, '.2f')] for m, v in out.items()] if sum(v is not None for v in out.values()) >= COVERED else []
