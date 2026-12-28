"""Which purchases stand in the Admin page's three sections (admin_lines), so the page reads only those, however many there
are: 'way' on its way, 'back' can go back, 'kept' under warranty. One line per section a purchase is in, with the last day it
is shown there. Worked out with the row (rows.py) and gone with it (the trigger); no words, only the row's id and a day."""
import datetime as dt
import json
from decimal import Decimal

from machine.admin import papers as admin_papers

KINDS = ('way', 'back', 'kept')
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS admin_lines(section TEXT NOT NULL,until TEXT NOT NULL,row_id TEXT NOT NULL,PRIMARY KEY(section,until,row_id)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS admin_lines_row ON admin_lines(row_id)',
    'CREATE TRIGGER IF NOT EXISTS admin_line_gone AFTER DELETE ON admin_uses BEGIN DELETE FROM admin_lines WHERE row_id=old.row_id; END',
)
QUIET_DAYS = 30     # a parcel without a day, or delayed, that nobody wrote about for this long isn't shown as on its way
ARRIVED_DAYS = 7    # this long after its day, or after it went out for delivery, with no word of trouble: it probably arrived
PROBLEM_DAYS = 120  # one that went wrong stays until something is said about it, at most this long
ARRIVE_DAYS = 14  # a return term that starts at the delivery, with no delivery seen: shown this long past the term
OVER = ('delivered', 'returned')
FILL = 500
FILLED = 'lines:2'  # another name after a change to of(): all lines are made again


def _on(day, days=0):
    return (dt.date.fromisoformat(day[:10]) + dt.timedelta(days=days)).isoformat()


def _paid_back(row):
    """Whether all of it was refunded."""
    back = sum(Decimal(x['total']) for x in row.get('refunds', ()) if x['currency'] == row.get('currency'))
    return bool(back and row.get('total') and back >= Decimal(row['total']))


def coming(row):
    """The parcels of a purchase that aren't there yet."""
    return [] if row.get('canceled') or _paid_back(row) else [i for i in row.get('parcels', ()) if i.get('state') not in OVER]


def _until(i, row, last):
    """The last day a parcel is shown as on its way. After it, it probably arrived; a later message brings it back."""
    at, day, state = (i.get('at') or last)[:10], i.get('expected') or '', i.get('state')
    if state == 'pickup' and i.get('until'):
        return i['until']
    if state == 'problem':
        return _on(at, PROBLEM_DAYS)
    if not state and day and day <= _on(row['bought_on'], 1):
        return day  # never sent, and there the same or the next day: a meal, groceries
    if state == 'pickup' or state == 'delayed' and day <= at or not day and state != 'out':
        return max(_on(at, QUIET_DAYS), day)
    return _on(max(day, at if state else ''), ARRIVED_DAYS)


def of(row):
    """[(section, the last day it is shown there)]."""
    out, hidden = [], row.get('hide', ())
    if 'way' not in hidden and (parcels := coming(row)):
        last = max(p['at'] for p in row['papers'])
        out.append(('way', max(_until(i, row, last) for i in parcels)))
    gone = row.get('canceled') or _paid_back(row) or any(i.get('state') == 'returned' for i in row.get('parcels', ()))
    if 'back' not in hidden and (back := row.get('return')) and not gone:
        out.append(('back', back.get('day') or _on(row['bought_on'], back['return_days'] + ARRIVE_DAYS)))
    if 'kept' not in hidden and (kept := row.get('warranty')) and kept.get('day') and not gone:
        out.append(('kept', kept['day']))
    return out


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
