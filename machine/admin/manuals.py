"""The manual of something bought (flag `admin`): looked up on the web only when the owner asks for it on the Admin page, then
kept with the purchase as a correction is (admin_said 'manual'), so it goes with its messages.

One web search with the thing's own name, on the search briefings use (machine/app/meeting_prep.py). Nothing else goes out: no
shop, order, day or price. Only a page on the maker's own site counts: the site is named after a word of the thing's name
(voltaro.com for "Voltaro P9"), and the page names its model. A look-alike site, a shop or a collection of manuals never does.
Without a sure one the page says so."""
import datetime as dt
import json
import re
import unicodedata
import urllib.parse

from machine.admin import papers, rows
from machine.admin.checks import plain
from machine.sources import enrichment

DAY = 10         # searches a day at most
WORDS = 8        # of the name that go in the query
CHARS = 90       # and of the query itself
AGAIN_DAYS = 30  # one not found can be asked again after this long
TRIED = 3        # pages opened at most to see that they are there
# what a manual or a maker's support page calls itself, in the address or the title; one that doesn't is shown as the maker's page
GUIDE = re.compile(r'(?i)manual|support|download|guide|instruc|handleiding|gebruiks|anleitung|handbuch|notice|mode.?d.?emploi|istruzioni|bruksanv|brugsanv|kaytto|instrukcj|navod|說明|说明|説明|설명')


def query(item):
    """The words searched: the thing's name with 'manual', or '' for one with nothing a maker's site could be known by."""
    text = ''.join(c if unicodedata.category(c)[0] in 'LN' or c in " .-+'’&/" else ' ' for c in str(item.get('name') or ''))
    words = text.split()[:WORDS]
    while words and len(' '.join(words)) > CHARS:
        words.pop()
    return ' '.join([*words, 'manual']) if makers(' '.join(words)) and models(' '.join(words)) else ''


def _bare(text):
    text = unicodedata.normalize('NFKD', plain(text).casefold())
    return re.sub(r'[\W_]+', '', ''.join(c for c in text if not unicodedata.combining(c)))


def models(name):
    """The parts of a name that say which one it is: those with a digit ('P9', 'WH-1000XM5')."""
    return {b for w in str(name or '').split() if any(c.isdigit() for c in w) and len(b := _bare(w)) >= 2 and not re.fullmatch(r'\d+(?:[.,]\d+)?(?:x|cm|mm|m|gb|tb|l|ml|g|kg|w|v|inch)?', w.casefold())
            or w.isdigit() and len(w) >= 3 and (b := w)}


def makers(name):
    """What a maker's site may be called: each word of the name without digits, and two in a row as one."""
    words = [_bare(w) if not any(c.isdigit() for c in w) else '' for w in str(name or '').split()]
    pairs = [a + b for a, b in zip(words, words[1:]) if a and b]
    return {w for w in [*words, *pairs] if len(w) >= 2}


def ours(item, url):
    """Whether an address is on the maker's own site: its name is one of the words of the thing's name, and not of what kind of
    thing it is (phone.com is nobody's maker)."""
    try:
        parts = urllib.parse.urlsplit(str(url or ''))
        host = (parts.hostname or '').lower()
    except ValueError:
        return False
    if parts.scheme != 'https' or parts.port not in (None, 443) or '@' in parts.netloc or not host or enrichment.shared_host(host):
        return False
    label = enrichment.registrable(host).split('.')[0]
    return label.isascii() and not label.startswith('xn--') and label in makers(item.get('name')) - makers(str(item.get('is') or '').replace(',', ' '))


def best(item, found):
    """The results that are surely about this thing on its maker's site, the best first: [{'url', 'title', 'page'}]. page: True for
    one that doesn't say it is a manual or a support page."""
    model, sure = models(item.get('name')), []
    for r in found or ():
        url = str(r.get('url') or '')
        if len(url) > 300 or not ours(item, url):
            continue
        title, path = ' '.join(str(r.get('title') or '').split()), urllib.parse.unquote(urllib.parse.urlsplit(url).path)
        if model and all(m in _bare(f'{title} {path}') for m in model):
            pdf = path.lower().endswith('.pdf')
            sure.append((0 if pdf else 1 if GUIDE.search(f'{title} {path}') else 2, {'url': url, 'title': title[:120]}))
    return [{**s, **({'page': True} if rank == 2 else {})} for rank, s in sorted(sure, key=lambda s: s[0])]


def there(item, url, peek=enrichment.page_there):
    """Whether the page opens, and is still the maker's own after its redirects: a search can name one that isn't there."""
    end = peek(url)
    return bool(end) and ours(item, end) and (end == url or len(urllib.parse.urlsplit(end).path) > 1)


def item_of(db, row_id, n):
    """The nth thing of a purchase, or None."""
    held = db.execute('SELECT said FROM admin_buys WHERE id=?', (row_id,)).fetchone()
    items = json.loads(held['said']).get('items', []) if held else []
    return items[n] if isinstance(n, int) and 0 <= n < len(items) else None


def reserve(db, stamp):
    """One of the day's searches, in a write transaction; False when they are used up."""
    day, _, n = papers.state(db, 'manuals').partition(' ')
    n = int(n or 0) if day == stamp[:10] else 0
    if n >= DAY:
        return False
    papers.state(db, 'manuals', f'{stamp[:10]} {n + 1}')
    return True


def keep(db, row_id, item, found, stamp):
    """In a write transaction: what was found for this thing, or that nothing was ({'none': day}), kept by the thing's name so it
    never lands on another. Returns the refs to work out again."""
    said = {'name': item['name'], **(found or {'none': stamp[:10]})}
    kept = rows.correct(db, row_id, 'set', {'manual': said}, stamp)
    return rows.refs(db, kept) if kept else []


def asks(item, stamp):
    """Whether Find the manual is there for this thing: it has a model and a maker to go by, and wasn't looked up lately."""
    held = item.get('manual') or {}
    return bool(query(item)) and not held.get('url') and (not held.get('none') or (dt.date.fromisoformat(stamp[:10]) - dt.date.fromisoformat(held['none'])).days >= AGAIN_DAYS)


def askable(db, row_id, stamp):
    """The places of a purchase's things that can be asked for."""
    held = db.execute('SELECT said FROM admin_buys WHERE id=?', (row_id,)).fetchone()
    return [n for n, item in enumerate(json.loads(held['said']).get('items', ()) if held else ()) if asks(item, stamp)]
