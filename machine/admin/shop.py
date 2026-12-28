"""What Shop (connectors/shop.py) says of the owner's parcels, beside the mails about them: the state, the carrier, the
tracking number and the shop's own words on when it comes. Read with the import Reorders already does (machine/app/reorder.py),
and once a day while something is on its way (App.admin_shop). Never the address, Shop's links or what was paid.

The fields are those of UCP's order (https://ucp.dev/latest/specification/shopping/order/): label, fulfillment.events[] with
occurred_at, type, carrier and tracking_number, fulfillment.expectations[].description. Shop adds each event's own `status`
and asks to go by that one (https://shop.com/references/transactions.md); its values are read as Shopify's
FulfillmentEventStatus (https://shopify.dev/docs/api/admin-graphql/latest/enums/FulfillmentEventStatus). UCP has no field for
the day a parcel comes: `fulfillable_on` is when it can be sent, so no day is taken from it."""
import datetime as dt
import json
import re

from connectors import shop as shop_mcp
from machine.admin import carriers, papers
from machine.admin.checks import bare, flat
from machine.routines import reorder_checkout

KIND = papers.SHOP_KIND
# A label that was made or an order that was confirmed is no parcel on its way: those and unknown ones say nothing here
STATES = {'carrier_picked_up': 'shipped', 'shipped': 'shipped', 'in_transit': 'shipped', 'out_for_delivery': 'out', 'ready_for_pickup': 'pickup',
          'delayed': 'delayed', 'attempted_delivery': 'problem', 'failed_attempt': 'problem', 'undeliverable': 'problem',
          'delivered': 'delivered', 'returned_to_sender': 'returned'}
NUMBER = re.compile(r'(?=(?:[^\d]{0,39}\d){4})[A-Za-z0-9][A-Za-z0-9 -]{5,38}[A-Za-z0-9]')
PARCEL_DAYS, ORDER_DAYS = 60, 21  # how long a parcel, and an order without one yet, counts as on its way


def _when(value):
    try:
        found = dt.datetime.fromisoformat(value)
        return found.astimezone(dt.timezone.utc).isoformat() if found.tzinfo else None
    except (TypeError, ValueError, OverflowError):
        return None


def _state(event):
    """Shop's own status when it gives one, else UCP's coarser type."""
    word = lambda value: re.sub(r'\W+', '_', value.strip().casefold()) if isinstance(value, str) else ''  # noqa: E731
    return STATES.get(word(event.get('status')) or word(event.get('type')))


def _seller(order):
    """(the shop's name, its site) or None."""
    seller = shop_mcp.obj(order.get('seller'))
    domain = seller.get('domain')
    site = shop_mcp.url(seller.get('url')) or (shop_mcp.url(f'https://{domain}/') if isinstance(domain, str) else None)
    if not site:
        return None
    site = reorder_checkout.domain(site.hostname)
    return flat(seller.get('name'), 60) or site, site


def read(order):
    """The papers of one Shop order: one for each parcel, as of its last event, or one with the shop's words alone."""
    seller, placed = _seller(order), _when(order.get('placed_at'))
    if not seller or not placed:
        return []
    fulfillment = shop_mcp.obj(order.get('fulfillment'))
    label = order.get('label')
    base = {'role': 'parcel', 'about': 'purchase', 'by': 'shop', 'supplier': seller[0], 'site': seller[1], 'date': order['placed_at'][:10],
            **({'order': flat(label.lstrip('# '), 40)} if isinstance(label, str) and re.search(r'\d', label) else {})}
    found = {}
    events = [(at, e) for e in shop_mcp.rows(fulfillment.get('events')) if (at := _when(e.get('occurred_at')))]
    for at, e in sorted(events, key=lambda x: x[0]):
        number, state = e.get('tracking_number'), _state(e)
        number = number.strip() if isinstance(number, str) and NUMBER.fullmatch(number.strip()) else ''
        if not number and not state:
            continue
        one = found.setdefault(bare(number), {'at': at})
        if state:
            one.update(state=state, at=at)
        if number:
            name = flat(e.get('carrier'), 40) if isinstance(e.get('carrier'), str) else ''
            named = carriers.named(name)
            one.update(number=number, **({'carrier': named[0] if len(named) == 1 else name} if name else {}))
    if '' in found and len(found) == 2:  # the event before it had no number yet
        bare_one = found.pop('')
        one = next(iter(found.values()))
        if bare_one.get('state') and (not one.get('state') or bare_one['at'] > one['at']):
            one.update(state=bare_one['state'], at=bare_one['at'])
    words = {flat(x.get('description'), 120) for x in shop_mcp.rows(fulfillment.get('expectations')) if isinstance(x.get('description'), str)} - {''}
    if len(words) == 1 and len(found) <= 1:  # with more of either, nobody can say which parcel they are about
        found = found or {'': {'at': placed}}
        next(iter(found.values()))['says'] = words.pop()
    return [{**base, 'at': one.pop('at'), 'parcels': [one]} for one in found.values()][:papers.PAPERS]


def event(account, order):
    """The least an order needs to be held, for one Reorders has no use for (no price, no known currency)."""
    seller, placed, source = _seller(order), _when(order.get('placed_at')), order.get('id')
    if not seller or not placed or not isinstance(source, str) or not source or not read(order):
        return None
    return {'account_id': account, 'source_id': source, 'kind': KIND, 'occurred_at': order['placed_at'], 'title': seller[0], 'body': '', 'deleted': False,
            'metadata': {'store': seller[1], 'shopify': False, 'label': order.get('label'), 'status': order.get('status'), 'currency': None, 'line_items': []}}


def keep(db, account, orders):
    """The papers of these orders in place of what Shop said before, when it says something else now."""
    papers.ensure(db)
    for order in orders:
        row = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=? AND kind=? AND deleted=0', (account, order.get('id'), KIND)).fetchone()
        found = read(order) if row else []
        if not found:
            continue
        held = [(r['occurred_at'], r['said']) for r in db.execute('SELECT occurred_at,said FROM admin_papers WHERE event_id=? ORDER BY id', (row[0],))]
        if held == [(p['at'], json.dumps({k: v for k, v in p.items() if k != 'at'}, ensure_ascii=False)) for p in found]:
            continue
        for ref in papers.keep(db, {'id': row[0], 'account': account, 'at': found[0]['at'], 'kind': KIND, 'site': found[0]['site']}, found):
            papers.state(db, 'again:' + ref, '1')


def on_its_way(db, today):
    """The day of the oldest Personal purchase that may still have to come, or None: then Shop isn't asked."""
    day = dt.date.fromisoformat(today)
    since, late = ((day - dt.timedelta(days=n)).isoformat() for n in (PARCEL_DAYS, ORDER_DAYS))
    for r in db.execute('SELECT bought_on,said FROM admin_buys WHERE bought_on>=? ORDER BY bought_on', (since,)):
        row = json.loads(r['said'])
        if row.get('side') == 'work' or row.get('canceled') or row.get('unconfirmed'):
            continue
        parcels = row.get('parcels') or []
        if any(i.get('state') not in ('delivered', 'returned') for i in parcels) or not parcels and r['bought_on'] >= late:
            return r['bought_on']
    return None
