"""Finding an address in our own address file (scripts/map_addresses.py), a few small ranges of it at a time: whoever keeps the file sees which
part was read, with some hundred streets in it, and never the address.

The file is sorted lines "key<tab>value" in packed blocks of about 64 KB, pages with the first key of each block, and one top page with the first key
of each page. Keys: a town by any of its names, a postal code, and a street in a town by the words that tell it apart. Points are
OpenStreetMap's (ODbL): say © OpenStreetMap where they show.

Nothing here writes an address to a log or into an error."""
import bisect
import json
import re
import struct
import threading
import zlib

from machine.folding import fold, words

LAYER = 0  # text and bytes in, points out
MAGIC = b'TMADDR1\n'
HEAD = len(MAGIC) + 16
NOT_ONE = 'not an address file'
SEP = '\x1f'
UNIT = 1e5         # a point is kept in these parts of a degree: about a meter
# What a street is, in its languages: left out of the words that tell it apart, as it is often shortened or left out
TYPES = frozenset('street st road rd avenue ave av lane ln drive dr boulevard blvd bd court ct place pl square sq way highway hwy parkway pkwy terrace '
                  'rue chemin ch impasse imp allee allees quai route rte cours rua r travessa tv largo lg praca pca avenida estrada calle c cl carrer carretera ctra plaza pza paseo '
                  'via viale v le piazza p za piazzale corso vicolo straat str laan weg plein lei steenweg stwg strasse platz ulica ul aleja al plac pl ulitsa prospekt pr '
                  'улица ул проспект пр переулок пер gata gatan vej vagen de la le les l du des d da do das dos del della di den der het the of el los las van and et y e i of ter ten op aan'.split())
SIDES = {'n': 'north', 's': 'south', 'e': 'east', 'w': 'west', 'ne': 'northeast', 'nw': 'northwest', 'se': 'southeast', 'sw': 'southwest'}
ENDS = re.compile(r'(?<=\w{3})str$')  # Hauptstr. for Hauptstraße


def street_key(name, country=''):
    """The words that tell a street from the others in its town."""
    found = [ENDS.sub('strasse', w) for w in words(re.sub(r"['’]", ' ', str(name or '')))]
    if country == 'US':
        found = [SIDES.get(w, w) for w in found]
    return ' '.join([w for w in found if w not in TYPES] or found)


def town_key(name):
    return ' '.join(words(re.sub(r"['’.-]", ' ', str(name or ''))))


def postal_key(code):
    return re.sub(r'\W', '', fold(code))


def number_key(number):
    return re.sub(r'\s', '', fold(number))


def key(what, country, *rest):
    return SEP.join((what, country.lower(), *rest)).encode()


class AddressFile:
    """read(offset, length) gives those bytes of the file."""

    def __init__(self, read):
        self.read, self.pages, self.lock = read, {}, threading.Lock()
        head = read(0, HEAD)
        if head[:len(MAGIC)] != MAGIC:
            raise ValueError(NOT_ONE)
        self.top = self._index(*struct.unpack('<QQ', head[len(MAGIC):HEAD]))

    def _lines(self, offset, length):
        return zlib.decompress(self.read(offset, length), 31).split(b'\n')

    def _index(self, offset, length):
        rows = [line.split(b'\t') for line in self._lines(offset, length) if line]
        return [r[0] for r in rows], [(int(r[1]), int(r[2])) for r in rows]

    def _page(self, place):
        with self.lock:
            if place in self.pages:
                return self.pages[place]
        made = self._index(*place)
        with self.lock:
            if len(self.pages) >= 8:
                self.pages.pop(next(iter(self.pages)))
            self.pages[place] = made
        return made

    def get(self, wanted):
        """What stands under this key, or None."""
        keys, places = self.top
        for deep in range(2):
            i = bisect.bisect_right(keys, wanted) - 1
            if i < 0:
                return None
            if not deep:
                keys, places = self._page(places[i])
        for line in self._lines(*places[i]):
            if line.startswith(wanted + b'\t'):
                return json.loads(line[len(wanted) + 1:])
        return None


def point(pair):
    return [pair[0] / UNIT, pair[1] / UNIT]


def numbers(wanted, there):
    """(the point of this number, whether it is that number itself), else of the nearest one on the same side of the street, or None."""
    own = number_key(wanted)
    for way in (own, re.match(r'\d*', own)[0], *re.split(r'[-/–]', own)[:1]):
        if way in there:
            return there[way], True
    first = re.match(r'\d+', own)
    near = [(abs(int(m[0]) - int(first[0])), int(m[0]) % 2 != int(first[0]) % 2, n) for n in there if (m := re.match(r'\d+', n))] if first else []
    close = min(near, key=lambda x: (x[0] + 6 * x[1], x[2]), default=None)
    return (there[close[2]], False) if close and close[0] <= 20 else None


def find(book, country, *, postal='', city='', street='', number=''):
    """{'at': [latitude, longitude]}, with 'near': 'door' (one a few numbers away), 'street' (its middle) or 'town' where it isn't the address itself, or None."""
    towns = {}
    for what, given in (('p', postal_key(postal)), ('c', town_key(city))):
        for town, *at in (given and book.get(key(what, country, given)) or ()):
            towns.setdefault(town, []).append((what, at))
    if not towns:
        return None
    # one that has both the postal code and the name comes first, then the largest with that name (they are in that order)
    order = sorted(towns, key=lambda t: (-len({w for w, _ in towns[t]}), list(towns).index(t)))
    if street_key(street, country):
        for town in order[:3]:
            found = book.get(key('s', country, town, street_key(street, country))) or ()
            full = words(street)
            best = None
            for name, lat, lon, there in found:
                hit = numbers(number, there) if number else None
                rank = (bool(hit and hit[1]), sum(w in words(name) for w in full), bool(hit), len(there))
                if best is None or rank > best[0]:
                    best = rank, hit, [lat, lon]
            if best:
                hit = best[1]
                return {'at': point(hit[0]), **({} if hit[1] else {'near': 'door'})} if hit else {'at': point(best[2]), 'near': 'street'}
    return {'at': point(towns[order[0]][0][1]), 'near': 'town'}
