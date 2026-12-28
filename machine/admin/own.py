"""What the owner adds to a purchase themselves on the Admin page, all of it optional: until when it is under warranty, a serial
number, the warranty document or receipt as a file, that a parcel arrived, and which purchase a stray parcel or warranty belongs to.

Every one is a correction (rows.correct), so it holds however the row is worked out again, wins over what a message says, and goes
with the purchase's last message. A file is kept as the ones added to a chat are (machine/chat_files.py: sealed, in the app's
own folder), under FILES; what no correction names any more goes a day later (sweep)."""
import datetime as dt
import json

from machine import chat_files
from machine.admin import by_hand, papers, rows
from machine.admin.checks import flat

FILES = 'admin:files'
MOST_FILES = 6
NEAR_DAYS = 120   # a stray parcel or warranty is offered the purchases of this long before it
NEAR = 5
WARRANTY_YEARS = 40


def loose(row):
    """A parcel, warranty or the like that no purchase is known of: only then the page offers to put it with one."""
    return bool(row.get('only_parcel') or not row.get('total') and not row.get('number') and not {p['role'] for p in row['papers']} & {'order', 'invoice', 'receipt'})


def _row(db, row_id):
    held = db.execute('SELECT said FROM admin_buys WHERE id=?', (row_id,)).fetchone()
    if not held:
        raise ValueError(row_id)
    return json.loads(held['said'])


def details(db, row_id, args, today):
    """The correction for what the form holds: only what differs from what is there. {} when nothing does."""
    row, said = _row(db, row_id), {}
    day = str(args.get('warranty') or '')
    if day and day != (row.get('warranty') or {}).get('day'):
        if not row['bought_on'] <= dt.date.fromisoformat(day).isoformat() <= f'{int(today[:4]) + WARRANTY_YEARS}-12-31':
            raise ValueError(day)
        said['warranty_until'] = day
    n, serial, items = args.get('n') or 0, flat(str(args.get('serial') or ''), 40), row.get('items', ())
    if serial and isinstance(n, int) and 0 <= n < max(len(items), 1) and serial != (items[n].get('serial') if items else row.get('serial')):
        said['serial'] = {str(n): serial}
    if args.get('file'):
        if len(row.get('files', ())) >= MOST_FILES:
            raise ValueError('files')
        said['files'] = chat_files.keep(db, args.get('draft'), [str(args['file'])], FILES)
    return said


def unfile(db, row_id, file_id, stamp):
    """A file taken off again: a correction too, so Undo brings it back until the day's sweep."""
    if not any(f['id'] == file_id for f in _row(db, row_id).get('files', ())):
        raise ValueError(file_id)
    return rows.correct(db, row_id, 'set', {'unfile': file_id}, stamp)


def sweep(db, config):
    """Once a day: files no purchase has any more, after the purchases added by hand that were taken out."""
    by_hand.sweep(db)
    kept, off = set(), set()
    for r in db.execute("SELECT said FROM admin_said WHERE what_kind='set'"):
        said = json.loads(r['said'])
        kept |= {f['id'] for f in said.get('files') or ()}
        off.add(said.get('unfile'))
    return chat_files.drop(db, config, FILES, kept - off)


def near(db, row_id, areas):
    """[{id, event, supplier, name, more, bought_on, total, currency}]: the purchases a stray parcel or warranty can belong to, the same
    shop's first, then the closest in time."""
    row, out = _row(db, row_id), []
    day = row['bought_on']
    since = (dt.date.fromisoformat(day) - dt.timedelta(days=NEAR_DAYS)).isoformat()

    def area(one):
        held = db.execute('SELECT account_id FROM admin_papers WHERE event_id=? LIMIT 1', (one['papers'][0]['event'],)).fetchone()
        return held and areas.get(held['account_id'], held['account_id'])
    mine, shop = area(row), papers.supplier_key(row.get('supplier') or '')
    for r in db.execute('SELECT id,said FROM admin_buys WHERE bought_on BETWEEN ? AND ? AND id<>? ORDER BY bought_on DESC,id DESC LIMIT 200', (since, day, row_id)):
        one = json.loads(r['said'])
        if loose(one) or one.get('canceled') or area(one) != mine:  # Personal and a company's never meet (rows.py)
            continue
        out.append((papers.supplier_key(one.get('supplier') or '') != shop or not shop, len(out), {'id': r['id'], 'event': one['papers'][0]['event'],
                    **{k: one[k] for k in ('supplier', 'number', 'items', 'bought_on', 'total', 'currency') if one.get(k)}}))
    return [x for _, _, x in sorted(out, key=lambda x: x[:2])[:NEAR]]


def join(db, row_id, other_id, stamp):
    """This stray one and that purchase are the same from now on. The correction's id."""
    row, other = _row(db, row_id), _row(db, other_id)
    if not loose(row) or row_id == other_id:
        raise ValueError(row_id)
    return rows.correct(db, row_id, 'with', {'event': other['papers'][0]['event']}, stamp)
