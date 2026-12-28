"""Who pays for a subscription or contract on the Admin page: one of the owner's own companies, or Personal.

The company it is billed to comes first, then the company the mailbox belongs to, then Personal; the names are the ones the
owner's connections are in (todo_areas), never a list here. What the owner chose for a supplier wins and stays, also for what
that supplier sends later. Someone with one side only sees no groups.

Also which amounts add up to a yearly total: each group has its own, of what surely repeats at a known price."""
import datetime as dt
from decimal import Decimal

from machine import todo_areas
from machine.admin import papers
from machine.admin.checks import SHARED

PERSONAL, WORK = todo_areas.PERSONAL, todo_areas.WORK
VARIES = Decimal('1.5')  # two payments further apart than this are no price that went up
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


class Payers:
    def __init__(self, db, accounts, owner=''):
        self.db, self.firms, self.all = db, todo_areas.owner_companies(accounts), of(accounts)
        self.ids = [i for i, _ in self.all]
        self.where = {a.get('id'): (a.get('boundary') if a.get('boundary') in self.ids and todo_areas.area_of_account(a) != PERSONAL else todo_areas.area_of_account(a)) for a in accounts}
        self.owner = papers.supplier_key(owner)

    def own(self, r):
        """Whether the owner is the one who sent it: an invoice of their own to a customer. From one of their companies to
        another it is a cost."""
        supplier = r['row'].get('supplier')
        by = [f for f in self.firms if _is(f, supplier)]
        if not by:
            return bool(self.owner and papers.supplier_key(supplier or '') == self.owner)
        return not any(f not in by and _is(f, r.get('billed')) for f in self.firms)

    def group(self, r):
        row = r['row']
        if chosen := pin(self.db, row.get('supplier')):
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
    last = [c for c in row.get('charges', ()) if c['currency'] == row.get('currency')][-4:]
    amounts = [Decimal(c['total']) for c in last]
    if len(set(amounts)) < 2 or len(amounts) > 2 and amounts[-1] == amounts[-2]:  # the same again: a first month for less is over
        return False
    return len(set(amounts)) > 2 or max(amounts) > VARIES * max(min(amounts), Decimal('0.01'))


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


def twice(rows):
    """The ids of lines that are another line again: the same supplier, price and period, paid on the same days, and no
    contract numbers that tell them apart. The one with more messages stays."""
    out, seen = set(), {}
    for r in sorted(rows, key=lambda r: (-len(r['row'].get('papers', ())), r['id'])):
        row = r['row']
        key = (papers.supplier_key(row.get('supplier') or ''), row.get('price'), row.get('currency'), row.get('period'))
        if not all(key):
            continue
        days = [_number(c['on']) for c in row.get('charges', ())] or [_number(n['day']) for n in [row.get('next')] if n]
        for other, numbers in seen.setdefault(key, []):
            apart = numbers and row.get('numbers') and any(numbers.get(k) and row['numbers'].get(k) and numbers[k] != row['numbers'][k] for k in numbers)
            if days and not apart and all(any(abs(d - o) <= SAME_DAYS for o in other) for d in days):
                out.add(r['id'])
                break
        else:
            seen[key].append((days, row.get('numbers')))
    return out


def totals(rows, a_year):
    """([[currency, total]], how many are left out because no two bills are the same, how many because their price or period
    isn't sure): a sign that several currencies share is the one dollar the other lines
    name, when there is just one."""
    held = [r['row'] for r in rows]
    named = {r.get('currency') for r in held} - set(SHARED) - {None, ''}
    sums, vary, out = {}, 0, 0
    for row in held:
        if row.get('trial') or row.get('canceled'):
            continue
        if not counted(row, a_year):
            vary, out = (vary + 1, out) if varies(row) else (vary, out + 1)
            continue
        code = row['yearly']['currency']
        if code in SHARED:
            meant = named & set(SHARED[code])
            code = meant.pop() if len(meant) == 1 else code
        sums[code] = sums.get(code, Decimal(0)) + Decimal(row['yearly']['total'])
    return [[c, format(t, '.2f')] for c, t in sorted(sums.items(), key=lambda x: -x[1])], vary, out
