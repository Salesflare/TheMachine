"""Papers that aren't the owner's (flag `admin`), worked out by plain code from all of them together.

- An accountant's mail is full of other companies' invoices. The reader copies whom each is billed to. A company nothing here knows is the owner's as long as
  there are few: it is often the legal name behind theirs. With MANY such companies, each with bills of several suppliers, they are clients, and what is
  billed to them stands nowhere, but for one that has a SHARE of it all.
- What the owner's own company sent from its own mailbox (an order, an invoice to a customer) is a sale.

A supplier the owner moved to a group themselves (payers.pin) stays. A paper that is set aside keeps `off`: 'other', so it comes back when this no longer holds."""
import json

from machine.admin import papers, payers

MANY = 5
SHARE = 1 / 3
MARK = 'whose'


def look(db, accounts, owner):
    """(the change of the papers it looked at, the ids to set aside, those to bring back), or None when nothing changed since. Outside a write."""
    change = papers.state(db, 'change')
    if papers.state(db, MARK) == change:
        return None
    who, held, billed, by = payers.Payers(db, accounts, owner), [], {}, {}
    for r in db.execute('SELECT id,account_id,said FROM admin_papers WHERE event_id>0'):
        p = json.loads(r['said'])
        if p.get('off') == 'mail':
            continue
        name = papers.supplier_key(p['billed']) if p.get('company') else ''
        if name and (name == who.owner or any(payers._is(f, p['billed']) for f in who.firms)):
            name = ''
        supplier = papers.supplier_key(p.get('supplier') or '')
        sold = p['role'] in ('order', 'invoice', 'receipt') and any(f['id'] == who.where.get(r['account_id']) and payers._is(f, p.get('supplier')) for f in who.firms) and not (
            p.get('billed') and any(payers._is(f, p['billed']) and not payers._is(f, p.get('supplier')) for f in who.firms))
        held.append((r['id'], name, supplier, sold, p.get('off') == 'other'))
        if name:
            billed.setdefault(name, set()).add(supplier)
            by[name] = by.get(name, 0) + 1
    clients = {name for name, suppliers in billed.items() if len(suppliers) > 1}
    theirs = {name for name in by if by[name] < SHARE * sum(by.values())} if len(clients) >= MANY else set()
    pins, out, back = {}, [], []
    for paper, name, supplier, sold, off in held:
        other = sold or name in theirs
        if other and supplier not in pins:
            pins[supplier] = bool(payers.pin(db, supplier))
        other = other and not pins[supplier]
        if other != off:
            (out if other else back).append(paper)
    return change, out, back


def keep(db, change, out, back):
    """In a write transaction, unless something changed since the look. Whether a paper changed."""
    if papers.state(db, 'change') != change:
        return False
    for ids, off in ((out, 'other'), (back, None)):
        if ids:
            papers.note(db, ids, {'off': off})
    papers.state(db, MARK, papers.state(db, 'change'))
    return bool(out or back)
