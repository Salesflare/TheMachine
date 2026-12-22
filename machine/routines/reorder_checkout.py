"""Reorder checkout: prove seller, exact product and variant, quantity and unit price before handing off."""
import re
import unicodedata
import urllib.parse
from decimal import Decimal, InvalidOperation

from connectors import shop

PRODUCT_PATH = re.compile(r'(?:/[a-z]{2}(?:-[a-zA-Z]{2})?)?/products/[\w%-]+/?')
VARIANT_ID = re.compile(r'gid://shopify/ProductVariant/([0-9]+)')
# Shop returns ISO minor units. Don't guess a scale for currencies we don't accept from order mail.
CURRENCY = {'USD', 'CAD', 'EUR', 'GBP', 'AUD', 'NZD', 'CHF', 'SEK', 'NOK', 'DKK', 'PLN', 'CZK', 'MXN', 'BRL',
            'JPY', 'KRW', 'INR', 'SGD', 'HKD', 'ILS', 'RON', 'HUF', 'BGN', 'ZAR'}
WHOLE_UNITS = {'JPY', 'KRW'}
# Where a checkout's continue_url may send the owner: Shopify's own checkout hosts (any path), else the merchant's own
# checkout path on its store domain. Never a product or other page a merchant controls.
CHECKOUT_HOSTS = {'shop.app', 'shop.com', 'checkout.shopify.com', 'pay.shopify.com'}
CHECKOUT_PATH = re.compile(r'/checkouts/[\w/-]+')
# A Shop search query carries product words only: what could be private stops it (query_problem)
# A house number and a capitalized street name with its type ("12 Main Street"), or a street and its number as in much of
# Europe ("Kerkstraat 12", "Rue de Rivoli 8"). Capitals on both, so "2 TB drive" or "road bike" stay product words.
ADDRESS = re.compile(r"\b\d{1,5}[a-z]?,?\s+(?:[A-Z][\w'’.-]*\s+){1,3}(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|"
                     r"Drive|Dr|Way|Court|Ct|Place|Pl|Terrace|Crescent|Highway|Hwy)\b"
                     r"|\b[A-Z][\w'’-]*?(?:straat|laan|weg|plein|gracht|kade|steenweg|strasse|straße|gasse|platz)\s+\d{1,5}[a-z]?\b"
                     r"|\b(?:Rue|Avenue|Via|Calle|Avenida|Chemin)\s+(?:[\w'’-]+\s+){1,4}\d{1,5}\b")
PHONE = re.compile(r'\+?\d[\d ().-]{6,}\d')


def query_problem(query, names=()):
    """Why a Shop search query isn't product words only, or None: an address, a link, a phone number or a long digit
    run (an order, account or card number), or a person's name from the to-do or the owner's own (names: full names).
    Shop sees the query, so nothing that says who the owner or the recipient is, or where they live, goes in it."""
    if re.search(r'https?://|www\.|\S+@\S+', query, re.I):
        return 'links or email addresses'
    if ADDRESS.search(query):
        return 'a street address'
    if re.search(r'\d{7,}', query) or any(sum(c.isdigit() for c in m) >= 7 for m in PHONE.findall(query)):
        return 'a phone, order or account number'
    words = re.findall(r'[a-z]+', unicodedata.normalize('NFKD', query).encode('ascii', 'ignore').decode().casefold())
    for name in names:
        parts = re.findall(r'[a-z]+', unicodedata.normalize('NFKD', str(name or '')).encode('ascii', 'ignore').decode().casefold())
        # a first name alone ("a mug for Emma"), or the whole name anywhere
        if parts and len(parts[0]) > 1 and (parts[0] in words or ' '.join(parts) in ' '.join(words)):
            return 'a person’s name'
    return None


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


def find(receipt, client, names=()):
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
        if query_problem(receipt['title'], names):
            return None  # a personalized name (an engraving, a recipient) never goes to Shop as a search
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


def handoff(receipt, client, names=()):
    """Make a cart and a single merchant checkout, and give its review URL unchanged. No completion call."""
    qty = receipt.get('qty')
    if type(qty) is not int or not 1 <= qty <= 99:
        return None
    match = find(receipt, client, names)
    if not match:
        return None
    variant, merchant = match
    return checkout_url(client, receipt['store'], merchant, variant, qty, lambda amount, currency: price_ok(receipt, amount, currency))


def checkout_ok(url, store, merchant):
    """The owner is sent only to the checkout Shop made: Shopify's checkout hosts, or the checkout path on the
    merchant's own domain (store: the receipt's store, or the seller's site)."""
    parsed = shop.url(url)
    if not parsed:
        return False
    host = domain(parsed.hostname)
    return host in CHECKOUT_HOSTS or (host in {domain(store), domain(merchant)} and bool(CHECKOUT_PATH.fullmatch(parsed.path)))


def checkout_url(client, store, merchant, variant, qty, matches_price):
    """Handoff shared by Reorders and product picks: its continue_url, checked, and nothing else sent to the merchant
    (no address, no payment). No completion call."""
    def matches(document):
        return line_matches(document, qty, variant, matches_price)

    cart = client.write('create_cart', shop=merchant, cart={'line_items': [{'item': {'id': variant}, 'quantity': qty}]})
    if not isinstance(cart.get('id'), str) or not cart['id'] or not matches(cart) or warnings(cart):
        return None
    checkout = client.write('create_checkout', shop=merchant,
                            checkout={'cart_id': cart['id'], 'line_items': [], 'context': {'reviewer': 'human'}})
    url = checkout.get('continue_url')
    if (checkout.get('status') in ('incomplete', 'requires_escalation', 'ready_for_complete')
            and matches(checkout) and checkout_ok(url, store, merchant)):
        return url
