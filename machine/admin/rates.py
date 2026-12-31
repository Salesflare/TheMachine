"""One amount out of several currencies: the European Central Bank's daily rates, a public list of about 30 currencies to the euro.
Fetched once a day at most, only while a total on the Admin page has more than one currency (machine/app/admin.py), and kept. The
request says nothing of the person. An old list still counts; what isn't in it stays out of the total."""
import json
import re
import urllib.request
from decimal import Decimal

from machine.admin import papers
from machine.admin.checks import SHARED

URL = 'https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml'
SIZE = 100_000


def fetch(url=URL, timeout=15):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'The-Machine'}), timeout=timeout) as response:
        return response.read(SIZE).decode('utf-8', 'replace')


def parse(text):
    """{currency: how many of it one euro is}, or None when it isn't the list."""
    found = {code: rate for code, rate in re.findall(r"currency=['\"]([A-Z]{3})['\"]\s+rate=['\"](\d+(?:\.\d+)?)['\"]", text) if Decimal(rate) > 0}
    return {'EUR': '1', **found} if len(found) >= 5 else None


def due(db, today, currencies):
    """Whether to fetch now, in a write transaction: written down first, so a failed one waits for tomorrow."""
    if len(currencies) < 2 or papers.state(db, 'rates-day') == today:
        return False
    papers.state(db, 'rates-day', today)
    return True


def keep(db, found):
    papers.state(db, 'rates', json.dumps(found))


def held(db):
    return json.loads(papers.state(db, 'rates') or '{}')


def counts_as(code, own):
    return code if code not in SHARED else own if own in SHARED[code] else 'USD' if code == '$' else code


def turn(amount, code, to, rates):
    """An amount in another currency, or None when one of the two has no rate. A dollar nothing says more of counts as the US one, or as the owner's own."""
    if not code:
        return None  # no currency said: in no total
    code = counts_as(code, to)
    if code == to:
        return Decimal(amount)
    return Decimal(amount) / Decimal(rates[code]) * Decimal(rates[to]) if code in rates and to in rates else None
