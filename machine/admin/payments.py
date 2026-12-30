"""What was paid for a subscription or contract, each payment once and in one month, from the invoices and receipts of its line (rows.py).

An invoice and the payment that follows it are one, also weeks later and without a number they share. Its day is the invoice's: a payment in
November of October's bill is October's, or November would have two."""
import datetime as dt

from machine.admin.checks import bare, sums_meet

LATE = 45     # days between an invoice and its payment at most
CLOSE = 5     # an invoice's own second message, with or without the amount
MONTH = (26, 35)


def _day(value):
    return dt.date.fromisoformat(value[:10])


def paid_on(c):
    return c.get('paid_on') or c['on']


def month(c):
    return c['on'][:7]


def _same(a, b):
    return a['total'] == b['total'] and sums_meet({(a['currency'], 0)}, {(b['currency'], 0)})


def _number(a, b):
    return bool(a.get('number') and b.get('number')) and bare(a['number']) == bare(b['number'])


def _belong(bill, paid, others):
    """Whether a payment weeks after an invoice of that amount is for it. With one price every month the next month's payment looks the same: only when
    that month has a bill of its own."""
    if _number(bill, paid):
        return True
    if not others:
        return not MONTH[0] <= (_day(paid['on']) - _day(bill['on'])).days <= MONTH[1]
    if not any(_same(bill, o) for o in others) and len({o['total'] for o in others}) > 1:
        return True
    return any(month(o) == month(paid) for o in others)


def _months_before(day):
    """The months before this day's that ended at most LATE days ago, the last one first."""
    end = _day(day).replace(day=1) - dt.timedelta(days=1)
    while (_day(day) - end).days <= LATE:
        yield end.isoformat()
        end = end.replace(day=1) - dt.timedelta(days=1)


def settled(charges, notices):
    """The charges, the oldest first, each payment with its invoice. A charge: {'on', 'total', 'currency', 'billed' and 'got' (the days of its invoice and its receipt),
    'number', 'paid'}. notices: [(day, number)] of the invoices that say no amount. Out: 'on' is the invoice's day, 'paid_on' the payment's when that is
    another; 'moved' for a payment of a bill that isn't there, put in the month it was for; 'loose' for one that is in a month with bills of its own."""
    out = [{**c, 'on': c.get('billed') or c['on'], **({'paid_on': c['got']} if c.get('billed') and c.get('got', c['billed']) != c['billed'] else {})} for c in charges]
    out.sort(key=lambda c: c['on'])
    for paid in [c for c in out if c.get('got') and not c.get('billed')]:
        fit = [c for c in out if c.get('billed') and not c.get('got') and _same(c, paid) and 0 <= (_day(paid['on']) - _day(c['on'])).days <= LATE]
        fit = [c for c in fit if _belong(c, paid, [o for o in out if o is not c and o is not paid])]
        if fit:
            bill = next((c for c in fit if _number(c, paid)), fit[0])
            bill.update(got=paid['on'], paid_on=paid['on'], paid=True)
            out = [c for c in out if c is not paid]
    billed = [_day(c['on']) for c in out if c.get('billed')]
    open_ = sorted({n for n in notices if not any(abs((_day(n[0]) - b).days) <= CLOSE for b in billed)})
    alone = lambda: [c for c in out if c.get('got') and not c.get('billed')]  # noqa: E731
    for paid in alone():
        fit = [n for n in open_ if -1 <= (_day(paid['on']) - _day(n[0])).days <= LATE]
        if fit:
            notice = next((n for n in fit if _number({'number': n[1]}, paid)), fit[-1])
            open_.remove(notice)
            paid.update(billed=notice[0], paid_on=paid['on'], on=notice[0])
    for paid in alone():
        others = [o for o in out if o is not paid and month(o) == month(paid)]
        own = any(o.get('billed') for o in others)
        if not own and not any(_same(o, paid) for o in others):
            continue
        full, first = {month(o) for o in out}, min(month(o) for o in out)
        if before := next((end for end in _months_before(paid['on']) if end[:7] not in full and (own or first < end[:7])), None):
            paid.update(paid_on=paid['on'], on=before, moved=True)
        elif own:
            paid['loose'] = True
    out.sort(key=lambda c: c['on'])
    for c, later in zip(out, out[1:]):  # one price twice in a month, the first at its start, and none in the month before: that one's
        end = next(_months_before(c['on']))
        if _day(c['on']).day <= CLOSE and month(later) == month(c) and _same(c, later) and end[:7] > month(out[0]) and not any(month(o) == end[:7] for o in out):
            c.update(paid_on=paid_on(c), on=min(end, paid_on(c)), moved=True)
    return sorted(out, key=lambda c: c['on'])
