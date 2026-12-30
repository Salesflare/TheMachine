"""Which purchases stand in the Admin page's three sections (admin_lines), so the page reads only those, however many there
are: 'way' on its way, 'maybe' probably arrived, 'back' can go back. 'bill' a bill, not a thing bought (bills.py), with its own day. 'none' stands in no list, only in search. One line per section a purchase is in, with the last day it
is shown there. Worked out with the row (rows.py) and gone with it (the trigger); no words, only the row's id and a day."""
import datetime as dt
import json
from decimal import Decimal

from machine.admin import papers as admin_papers
from machine.admin.checks import ZERO

KINDS = ('way', 'maybe', 'back')
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS admin_lines(section TEXT NOT NULL,until TEXT NOT NULL,row_id TEXT NOT NULL,PRIMARY KEY(section,until,row_id)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS admin_lines_row ON admin_lines(row_id)',
    'CREATE TRIGGER IF NOT EXISTS admin_line_gone AFTER DELETE ON admin_uses BEGIN DELETE FROM admin_lines WHERE row_id=old.row_id; END',
)
QUIET_DAYS = 30     # a parcel without a day, or delayed, that nobody wrote about for this long isn't shown as on its way
ARRIVED_DAYS = 7    # this long after its day, or after it went out for delivery, with no word of trouble: it probably arrived
MAYBE_DAYS = 30     # so long it stands under Probably arrived, one press from On its way again
PROBLEM_DAYS = 120  # one that went wrong stays until something is said about it, at most this long
OVER = ('delivered', 'returned')
FILL = 500
FILLED = 'lines:5'  # another name after a change to of(): all lines are made again


def on(day, days=0):
    return (dt.date.fromisoformat(day[:10]) + dt.timedelta(days=days)).isoformat()


def _paid_back(row):
    """Whether all of it was refunded."""
    refunds, items = row.get('refunds', ()), row.get('items', ())
    if not row.get('total') and items and all(i.get('price') for i in items):  # an order that names no total
        return len({x['currency'] for x in refunds}) == 1 and sum(Decimal(x['total']) for x in refunds) >= sum(Decimal(i['price']) * Decimal(str(i.get('qty') or 1)) for i in items)
    back = sum(Decimal(x['total']) for x in refunds if x['currency'] == row.get('currency'))
    return bool(back and row.get('total') and back >= Decimal(row['total']))


def coming(row):
    """The parcels of a purchase that aren't there yet."""
    return [] if row.get('canceled') or _paid_back(row) else [i for i in row.get('parcels', ()) if i.get('state') not in OVER]


def _same_day(i, row):
    """Never sent, and there the day it was ordered: a meal, groceries. Done when the day is."""
    return not i.get('state') and i.get('expected') == row['bought_on'][:10]


def _until(i, row, last):
    """The last day a parcel is shown as on its way. After it, it probably arrived; a later message brings it back."""
    at, day, state = (i.get('at') or last)[:10], i.get('expected') or '', i.get('state')
    if state == 'pickup' and i.get('until'):
        return i['until']
    if state == 'problem':
        return on(at, PROBLEM_DAYS)
    if _same_day(i, row):
        return day
    if state == 'pickup' or state == 'delayed' and day <= at or not day and state != 'out':
        return max(on(at, QUIET_DAYS), day)
    return on(max(day, at if state else ''), ARRIVED_DAYS)


def of(row):
    """[(section, the last day it is shown there)]."""
    out, hidden = [], row.get('hide', ())
    if not {'way', 'maybe'} & set(hidden) and (parcels := coming(row)):
        last = max(p['at'] for p in row['papers'])
        until = max(_until(i, row, last) for i in parcels)
        if row.get('waiting'):  # the owner said it isn't there
            until = max(until, on(row['waiting'], QUIET_DAYS))
        out.append(('way', until))
        if row.get('waiting') or not all(_same_day(i, row) for i in parcels):
            out.append(('maybe', on(until, MAYBE_DAYS)))
    gone = row.get('canceled') or _paid_back(row) or any(i.get('state') == 'returned' for i in row.get('parcels', ()))
    if 'back' not in hidden and (back := row.get('return')) and back.get('day') and not gone and _here(row):
        out.append(('back', back['day']))
    if nothing(row):
        out.append(('none', row['bought_on']))
    elif bill(row):
        out.append(('bill', row['bought_on']))
    return out


def _only_bills(row):
    return not any(row.get(k) for k in ('items', 'parcels', 'unconfirmed')) and (row.get('due') or all(p['role'] in ('invoice', 'receipt') for p in row['papers']))


def bill(row):
    """Whether only invoices or receipts came, with no thing named, no order and no parcel. One from someone new stays among the purchases, to be settled there,
    and so does what was bought on one occasion, a stay or a ride (names.py)."""
    return not row.get('bought') and _only_bills(row)


def nothing(row):
    """Whether there is nothing to list: a bill that comes to zero, messages about a company with neither a bill nor an amount, or word of a return or refund that says
    neither how much nor of which order. Never one the owner put right."""
    if row.get('set'):
        return False
    if row.get('total'):
        return row['total'] == ZERO and not row.get('refunds') and _only_bills(row)
    roles = {p.get('role') for p in row['papers']}
    return not row.get('refunds') and (bool(row.get('due')) and not roles & {'order', 'invoice', 'receipt'} or
                                       roles <= {'refund', 'return', 'canceled'} and not row.get('number') and not row.get('numbers'))


def _here(row):
    """Whether it can go back now: it came, it has a name, and nothing says that it is going back or was paid back already."""
    parcels = row.get('parcels', ())
    came = row['return'].get('how') == 'owner' or parcels and all(i.get('state') == 'delivered' for i in parcels)
    return bool(came and row.get('items') and not row.get('refunds') and not row.get('refunded') and not row.get('unconfirmed')
                and not any(p['role'] == 'return' for p in row['papers']))


def write(db, row_id, row):
    db.executemany('INSERT INTO admin_lines(section,until,row_id) VALUES(?,?,?)', [(what, until, row_id) for what, until in of(row)])


def fill(db):
    """Once: the lines of the purchases worked out before there were any, FILL at a time, in a write transaction. True while
    there are more."""
    done = admin_papers.state(db, FILLED)
    if done == 'done':
        return False
    rows = db.execute('SELECT id,said FROM admin_buys WHERE id>? ORDER BY id LIMIT ?', (done, FILL)).fetchall()
    for r in rows:
        db.execute('DELETE FROM admin_lines WHERE row_id=?', (r['id'],))
        write(db, r['id'], json.loads(r['said']))
    admin_papers.state(db, FILLED, rows[-1]['id'] if len(rows) == FILL else 'done')
    return len(rows) == FILL
