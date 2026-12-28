"""A purchase no email tells of, added by the owner: typed, or read from a photo or file of its receipt and checked by them.

It is a paper like the others (admin_papers, role 'receipt', by 'owner'), so it joins the shop's own mail when there is some, but it
rests on no message: its event id is negative, and nothing in `events` has it. The page shows no email for it. Taken out ('not'),
it goes for good at the next day's sweep, with its file.

A receipt's words are read by the same small reader as a mail's, with the same checks (papers.py): what the words don't say stays
empty in the form."""
import datetime as dt
import json

import timeutil
from machine.admin import papers, rows
from machine.admin.checks import SHARED, flat

A_DAY = 20         # receipts read a day
YEARS = 20
ACCOUNT = 'own'    # without any account of that side


def _day(value, today, ahead=0):
    day = dt.date.fromisoformat(str(value))
    if not dt.date.fromisoformat(today) - dt.timedelta(days=366 * YEARS) <= day <= dt.date.fromisoformat(today) + dt.timedelta(days=ahead):
        raise ValueError(value)
    return day.isoformat()


def amount(value):
    """'1234.50' of what was typed: 1.234,50 and 1,234.50 alike; None for nothing."""
    text = ''.join(str(value or '').split())
    if not text:
        return None
    at = max(text.rfind(','), text.rfind('.'))
    if at >= 0 and 1 <= len(text) - at - 1 <= 2:
        text = text[:at].replace(',', '').replace('.', '') + '.' + text[at + 1:]
    else:
        text = text.replace(',', '').replace('.', '')
    if not text.replace('.', '', 1).isdecimal() or not 0 < float(text) < 10 ** 9:
        raise ValueError(value)
    return f'{float(text):.2f}'


def currency(value):
    code = flat(value, 8)
    if not (len(code) == 3 and code.isascii() and code.isupper() and code.isalpha() or code in SHARED):
        raise ValueError(value)
    return code


def mail(text, stamp):
    """A receipt's words as the reader takes a mail; its day may be years ago."""
    return {'id': 1, 'account': ACCOUNT, 'kind': 'own.receipt', 'at': stamp, 'title': 'Receipt', 'name': '', 'copies': [], 'sender': '', 'site': '', 'body': text, 'file': '', 'back': 366 * YEARS}


def best(found):
    """The purchase among what was read of a receipt, or {}."""
    return next((p for p in found if p['about'] == 'purchase' and p['role'] in ('receipt', 'invoice', 'order')), {})


def form(p):
    """What the form is filled with."""
    items = p.get('items', ())
    return {**{k: p[k] for k in ('supplier', 'total', 'currency', 'date') if p.get(k)}, 'name': items[0]['name'] if items else '', 'more': max(0, len(items) - 1)}


def reserve(db, stamp):
    """Whether another receipt may be read today, written down. In a write transaction."""
    n = papers._calls(db, stamp[:10], 'receipts')
    if n >= A_DAY:
        return False
    papers.state(db, 'receipts', f'{stamp[:10]} {n + 1}')
    return True


def _account(accounts, side):
    of = papers.areas(accounts)
    return next((a for a, area in of.items() if area.startswith('work') == (side == 'work')), f'work-{ACCOUNT}' if side == 'work' else ACCOUNT)


def add(db, args, read, accounts, stamp):
    """In a write transaction: the paper of what the form holds, over what was read. (the refs to work out, its event id)."""
    today, side = timeutil.local_day_text(stamp), 'work' if args.get('side') == 'work' else 'personal'
    name, shop = flat(str(args.get('name') or ''), 160), flat(str(args.get('supplier') or ''), 80)
    if not name and not shop:
        raise ValueError('name')
    total = amount(args.get('total'))
    items = [dict(i) for i in read.get('items', ())] or [{}]
    items[0]['name'] = name or items[0].get('name') or shop
    if len(items) == 1:
        items[0].pop('price', None)
    p = {**{k: v for k, v in read.items() if k in ('order', 'invoice', 'customer', 'warranty_until', 'warranty_months', 'warranty_from', 'return_by', 'return_days', 'return_from')},
         'role': 'receipt', 'about': 'purchase', 'by': 'owner', 'site': '', 'supplier': shop, 'items': items, 'date': _day(args.get('day') or today, today)}
    if total:
        p.update(total=total, currency=currency(args.get('currency')))
    event = min(0, db.execute('SELECT coalesce(min(event_id),0) FROM admin_papers').fetchone()[0], int(papers.state(db, 'own-id') or 0)) - 1  # never one that was used before
    papers.state(db, 'own-id', event)
    refs = papers.keep(db, {'id': event, 'account': _account(accounts, side), 'at': f"{p['date']}T12:00:00+00:00", 'kind': 'own.receipt', 'site': '', 'copies': []}, [p])
    for ref in refs:
        papers.state(db, 'again:' + ref, '1')
    return refs, event


def sweep(db):
    """Once a day: the ones the owner took out are gone for good, before their files are (own.sweep)."""
    for r in db.execute("SELECT DISTINCT event_id FROM admin_said WHERE event_id<0 AND what_kind='not'").fetchall():
        for paper in db.execute('SELECT id FROM admin_papers WHERE event_id=?', (r[0],)).fetchall():
            db.execute('DELETE FROM admin_papers WHERE id=?', (paper[0],))
        db.execute('DELETE FROM admin_uses WHERE event_id=?', (r[0],))
        db.execute('DELETE FROM admin_said WHERE event_id=?', (r[0],))
        papers.changed(db)


# ------------------------------------------------------------------------------------------------- a fact put right

FACTS = {'purchase': ('name', 'supplier', 'total', 'day', 'side'), 'document': ('plan', 'supplier', 'total', 'ends', 'side')}
CONTRACT = ('supplier', 'plan', 'total', 'ends', 'side')


def facts(db, row_id, args, today):
    """The correction for what the Correct form holds: only what differs from what is there."""
    held = db.execute("SELECT 'purchase' AS kind,said FROM admin_buys WHERE id=? UNION ALL SELECT kind,said FROM admin_contracts WHERE id=?", (row_id, row_id)).fetchone()
    if not held or row_id.startswith('r:'):
        raise ValueError(row_id)
    kind, row, said = held['kind'], json.loads(held['said']), {}
    may = FACTS.get(kind, CONTRACT)
    for field, size in (('supplier', 80), ('plan', 80)):
        if field in may and (value := flat(str(args.get(field) or ''), size)) and value != row.get(field):
            said[field] = value
    items = row.get('items', ())
    if 'name' in may and len(items) < 2 and (value := flat(str(args.get('name') or ''), 160)) and value != (items[0]['name'] if items else ''):
        said['name'] = value
    price = 'total' if kind == 'purchase' else 'price'
    if (total := amount(args.get('total'))) and (total, currency(args.get('currency'))) != (row.get(price), row.get('currency')):
        said.update({price: total, 'currency': currency(args.get('currency'))})
    field = 'bought_on' if kind == 'purchase' else 'ends'
    if args.get('day') and args['day'] != row.get(field):
        said[field] = _day(args['day'], today, 0 if kind == 'purchase' else 366 * YEARS)
    if args.get('side') in ('work', 'personal') and args['side'] != row.get('side'):
        said['side'] = args['side']
    return said


def found_by(db, row_id, said):
    """A corrected name finds the row in Ask too. In a write transaction."""
    words = ' '.join(str(said.get(k) or '') for k in ('name', 'supplier', 'plan'))
    paper = words.strip() and db.execute('SELECT p.id FROM admin_uses u JOIN admin_papers p ON p.event_id=u.event_id WHERE u.row_id=? ORDER BY p.id LIMIT 1', (row_id,)).fetchone()
    if paper:
        db.executemany('INSERT OR IGNORE INTO admin_refs(ref_key,paper_id) VALUES(?,?)', [(papers.hashed(db, 'w', w), paper[0]) for w in papers.passages.stems(words) if len(w) > 1])


def corrected(db, row_id, args, stamp):
    """Kept as one correction, which wins however the row is worked out again. Its id, or 0 when nothing differs."""
    said = facts(db, row_id, args, timeutil.local_day_text(stamp))
    if not said:
        return 0
    found_by(db, row_id, said)
    return rows.correct(db, row_id, 'set', said, stamp)
