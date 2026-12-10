"""Reorder checkout: prove seller, exact product and variant, quantity and unit price before handing off."""
import re
import urllib.parse
from decimal import Decimal, InvalidOperation

from connectors import shop

PRODUCT_PATH = re.compile(r'(?:/[a-z]{2}(?:-[a-zA-Z]{2})?)?/products/[\w%-]+/?')
VARIANT_ID = re.compile(r'gid://shopify/ProductVariant/([0-9]+)')
# Shop returns ISO minor units. Don't guess a scale for currencies we don't accept from order mail.
CURRENCY = {'USD', 'CAD', 'EUR', 'GBP', 'AUD', 'NZD', 'CHF', 'SEK', 'NOK', 'DKK', 'PLN', 'CZK', 'MXN', 'BRL',
            'JPY', 'KRW', 'INR', 'SGD', 'HKD', 'ILS', 'RON', 'HUF', 'BGN', 'ZAR'}
WHOLE_UNITS = {'JPY', 'KRW'}


def text(value):
    return ' '.join(value.casefold().split()) if isinstance(value, str) else ''


def domain(host):
    return str(host or '').lower().removeprefix('www.')


def public_product(value, store):
    """Only send the public product path and numeric variant, never a key, tracking data or order URL from email."""
    parsed = shop.url(value)
    if not parsed or domain(parsed.hostname) != domain(store) or not PRODUCT_PATH.fullmatch(parsed.path):
        return None, None
    variants = urllib.parse.parse_qs(parsed.query).get('variant', [])
    number = variants[0] if len(variants) == 1 and re.fullmatch(r'[0-9]+', variants[0]) else None
    return urllib.parse.urlunsplit(('https', parsed.netloc, parsed.path, f'variant={number}' if number else '', '')), number


def same_store(seller, store):
    site = shop.url(seller.get('url'))
    return domain(store) in {domain(seller.get('domain')), domain(site.hostname) if site else ''}


def labels(options):
    return [text(o.get('label')) for o in shop.rows(options)]


def selection(product, wanted):
    """Shop lists the merchant's option names. Select only a combination fully proven by the receipt."""
    options = list(shop.rows(product.get('options')))
    if not wanted:
        return [] if not options or (len(options) == 1 and labels(options[0].get('values')) == ['default title']) else None
    if len(options) != len(wanted):
        return None
    selected = []
    for option, part in zip(options, wanted):
        matches = [v['label'] for v in shop.rows(option.get('values')) if text(v.get('label')) == part]
        if len(matches) != 1 or not option.get('name'):
            return None
        selected.append({'name': option['name'], 'label': matches[0]})
    return selected


def price_ok(receipt, amount, currency):
    if not isinstance(currency, str) or currency not in CURRENCY or currency != receipt.get('currency') or type(amount) is not int or amount <= 0:
        return False
    try:
        last = Decimal(str(receipt.get('price')))
    except InvalidOperation:
        return False
    unit = Decimal(amount).scaleb(0 if currency in WHOLE_UNITS else -2)
    return last.is_finite() and last * Decimal('0.8') <= unit <= last * Decimal('1.2')


def warnings(document):
    return any(m.get('type') in ('warning', 'error') for m in shop.rows(document.get('messages')))


def find(receipt, client):
    store, currency, title = receipt['store'], receipt.get('currency'), text(receipt.get('title'))
    if not title or currency not in CURRENCY or not shop.url(f'https://{store}/'):
        return None
    link, number = public_product(receipt.get('link'), store)
    if receipt.get('link') and not link:
        return None  # there's a link, but it doesn't prove a public listing at this merchant
    wanted = [text(p) for p in str(receipt.get('variant') or '').split('/') if text(p)]
    if wanted == ['default title']:
        wanted = []
    catalog = {'filters': {'shops': [store]}, 'context': {'currency': currency}}
    if link:
        result = client.call('lookup_catalog', {'catalog': {**catalog, 'ids': [link]}})
    else:
        result = client.call('search_catalog', {'catalog': {**catalog, 'query': receipt['title'], 'pagination': {'limit': 10}}})
        if shop.obj(result.get('pagination')).get('has_next_page'):
            return None  # an unseen result could also match
    products, linked_options = {}, {}
    for product in shop.rows(result.get('products')):
        if text(product.get('title')) != title or not isinstance(product.get('id'), str):
            continue
        for v in shop.rows(product.get('variants')):
            if not same_store(shop.obj(v.get('seller')), store):
                continue
            if link and not any(i.get('id') == link and i.get('match') in ('exact', 'featured')
                                for i in shop.rows(v.get('inputs'))):
                continue
            products[product['id']] = product
            if number and v.get('id') == f'gid://shopify/ProductVariant/{number}':
                linked_options[product['id']] = list(shop.rows(v.get('options')))
    if len(products) != 1 or warnings(result):
        return None
    pid, product = next(iter(products.items()))
    selected = selection(product, wanted)
    if number and not wanted and pid in linked_options:
        selected = linked_options[pid]
    if selected is None and (not number or wanted):
        return None
    result = client.call('get_product', {'catalog': {**catalog, 'id': pid, **({'selected': selected} if selected else {})}})
    product = shop.obj(result.get('product'))
    if warnings(result) or product.get('id') != pid or text(product.get('title')) != title:
        return None
    matches = {}
    for v in shop.rows(product.get('variants')):
        vid = v.get('id')
        match = VARIANT_ID.fullmatch(vid) if isinstance(vid, str) else None
        seller, price = shop.obj(v.get('seller')), shop.obj(v.get('price'))
        if not match or (number and match[1] != number) or not same_store(seller, store):
            continue
        if wanted and labels(v.get('options')) != wanted:
            continue
        if not wanted and not number and (selection(product, []) is None or labels(v.get('options')) not in ([], ['default title'])):
            continue
        if shop.obj(v.get('availability')).get('available') is not True or not price_ok(receipt, price.get('amount'), price.get('currency')):
            continue
        merchant = seller.get('domain')
        target = shop.url(f'https://{merchant}/') if isinstance(merchant, str) else None
        if target and target.path == '/' and not (target.query or target.fragment):
            matches[vid] = merchant
    if len(matches) == 1:
        return next(iter(matches.items()))


def line_matches(document, qty, variant, matches_price):
    lines = list(shop.rows(document.get('line_items')))
    if len(lines) != 1 or type(lines[0].get('quantity')) is not int or lines[0]['quantity'] != qty:
        return False
    item = shop.obj(lines[0].get('item'))
    return item.get('id') == variant and matches_price(item.get('price'), document.get('currency'))


def with_address(client, merchant, checkout, country=None):
    """Use only Shop's preferred address and send it back only to this checkout. Never select a card."""
    fulfillment = shop.obj(checkout.get('fulfillment'))
    methods = [m for m in shop.rows(fulfillment.get('methods')) if m.get('type') == 'shipping']
    if (checkout.get('status') != 'incomplete' or len(methods) != 1 or methods[0].get('selected_destination_id')
            or not isinstance(checkout.get('id'), str) or not shop.access(client.grant)):
        return checkout
    account = client.call('get_account', {})
    preferred = account.get('preferred_address_id')
    address = next((a for a in shop.rows(account.get('addresses')) if preferred and a.get('id') == preferred), None)
    if not address or (country and address.get('address_country') != country):
        return checkout
    method = methods[0]
    method['destinations'] = [a for a in shop.rows(method.get('destinations')) if a.get('id') != preferred] + [address]
    method['selected_destination_id'] = preferred
    # Round-trip the merchant's document; the buyer will choose a payment method in Shop Pay.
    document = {k: v for k, v in checkout.items() if k not in ('next', 'signals', 'attribution')}
    return client.write('update_checkout', shop=merchant, id=checkout['id'], checkout=document)


def handoff(receipt, client):
    """Make a cart and a single merchant checkout, and give its review URL unchanged. No completion call."""
    qty = receipt.get('qty')
    if type(qty) is not int or not 1 <= qty <= 99:
        return None
    match = find(receipt, client)
    if not match:
        return None
    variant, merchant = match
    return checkout_url(client, receipt['store'], merchant, variant, qty, lambda amount, currency: price_ok(receipt, amount, currency))


def checkout_url(client, store, merchant, variant, qty, matches_price, country=None):
    """Handoff shared by Reorders and product picks. No completion call."""
    def matches(document):
        return line_matches(document, qty, variant, matches_price)

    cart = client.write('create_cart', shop=merchant, cart={'line_items': [{'item': {'id': variant}, 'quantity': qty}]})
    if not isinstance(cart.get('id'), str) or not cart['id'] or not matches(cart) or warnings(cart):
        return None
    checkout = client.write('create_checkout', shop=merchant,
                            checkout={'cart_id': cart['id'], 'line_items': [], 'context': {'reviewer': 'human'}})
    if not matches(checkout):
        return None
    try:
        checkout = with_address(client, merchant, checkout, country)
    except shop.ShopError:
        # The original checkout is still safe to review on the merchant's site.
        pass
    url = checkout.get('continue_url')
    parsed = shop.url(url)
    if (checkout.get('status') in ('incomplete', 'requires_escalation', 'ready_for_complete')
            and matches(checkout) and parsed
            and domain(parsed.hostname) in {domain(store), domain(merchant), 'shop.app', 'shop.com',
                                           'checkout.shopify.com', 'pay.shopify.com'}):
        return url
