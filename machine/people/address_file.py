"""Finding an address in our own address file (scripts/map_addresses.py), a few small ranges of it at a time: whoever keeps the file sees which
part was read, with some hundred streets in it, and never the address.

The file is sorted lines "key<tab>value" in packed blocks of about 64 KB, pages with the first key of each block, and one top page with the first key
of each page. Keys: a town by any of its names, a postal code (and its first part), and a street by the words that tell it apart and the
square of the earth it is in (CELL). Points are
OpenStreetMap's (ODbL): say © OpenStreetMap where they show.

Nothing here writes an address to a log or into an error."""
import bisect
import json
import math
import re
import struct
import threading
import zlib

from machine.folding import fold, words

LAYER = 0  # text and bytes in, points out
MAGIC = b'TMADDR2\n'
HEAD = len(MAGIC) + 16
NOT_ONE = 'not an address file'
SEP = '\x1f'
UNIT = 1e5         # a point is kept in these parts of a degree: about a meter
CELL = .2          # degrees: streets are kept per square of this size, and looked for in the nine around a point
POSTAL_NEAR, TOWN_NEAR = 6000, 7000  # meters from the middle of the postal code, of the town
OTHER_CODE = 2500  # meters for a street that says another postal code than the one given: next door, never across the city
# What a street is, in its languages: left out of the words that tell it apart, as it is often shortened or left out
TYPES = frozenset('street st road rd avenue ave av lane ln drive dr boulevard blvd bd court ct place pl square sq way highway hwy parkway pkwy terrace '
                  'rue chemin ch impasse imp allee allees quai route rte cours rua r travessa tv largo lg praca pca avenida estrada calle c cl carrer carretera ctra plaza pza paseo '
                  'via viale v le piazza p za piazzale corso vicolo straat str laan weg plein lei steenweg stwg strasse platz ulica ul aleja al plac pl ulitsa prospekt pr '
                  'улица ул проспект пр переулок пер gata gatan vej vagen de la le les l du des d da do das dos del della di den der het the of el los las van and et y e i of ter ten op aan '
                  'sct skt doutor doctor docteur doktor dott saint sankt sint santo sao sta professor prof engenheiro eng ingenieur general gen'.split())
SIDES = {'n': 'north', 's': 'south', 'e': 'east', 'w': 'west', 'ne': 'northeast', 'nw': 'northwest', 'se': 'southeast', 'sw': 'southwest'}
WAYS = {*SIDES.values(), 'upper', 'lower', 'noord', 'zuid', 'oost', 'nord', 'sud', 'ost'}  # "Merrion Square South" is often written without it
SHORT = {'mt': 'mount', 'ft': 'fort'}
SMALL = frozenset('de la le les l du des d da do das dos del della di den der het the of el los las van and et y e i of ter ten op aan'.split())
ENDS = re.compile(r'(?<=\w{3})str$')  # Hauptstr. for Hauptstraße


def street_key(name, country=''):
    """The words that tell a street from the others in its town."""
    found = [SHORT.get(w, ENDS.sub('strasse', w)) for w in words(re.sub(r"['’]", ' ', str(name or '')))]
    if country == 'US':
        found = [SIDES.get(w, w) for w in found]
    return ' '.join([w for w in found if w not in TYPES] or found)


def street_keys(name, country=''):
    """That, and without its side: a street is kept under both."""
    own = street_key(name, country)
    return list(dict.fromkeys([own, ' '.join(w for w in own.split() if w not in WAYS) or own]))


ROAD = re.compile(r'(?:stra(?:ss|ß)e|str|gasse|weg|platz|allee|ufer|straat|laan|plein|kade|gracht|gatan?|vagen|vej|gade|veien)$')


def says_street(name):
    return any(w in TYPES and w not in SMALL or len(w) > 4 and ROAD.search(w) for w in words(name))


def street_names(name):
    """One street with a name in two languages has both on the map: "Rue Haute - Hoogstraat"."""
    return list(dict.fromkeys([name, *(n for n in name.split(' - ') if n.strip())])) if ' - ' in name else [name]


def other_kind(a, b):
    """Whether two names say they are another kind of street ("Merrion Square", "Merrion Road"). A shortened one starts with the same letter."""
    a, b = ({w[0] for w in words(re.sub(r"['’]", ' ', x)) if w in TYPES and w not in SMALL} for x in (a, b))
    return bool(a and b) and not a & b


def town_key(name):
    return ' '.join(words(re.sub(r"['’.-]", ' ', str(name or ''))))


def town_start(name):
    """What a town is mostly called: "Krems" for Krems an der Donau, "Frankfurt" for Frankfurt am Main, '' where there is no such part."""
    head = re.split(r' (?:an|am|a\.|im|in|i\.|bei|ob|upon|on|sur|sous|lès|les|aan|nad|pod) |/| ?\(', str(name or ''), maxsplit=1)[0]
    return town_key(head) if head != name else ''


def postal_key(code):
    return re.sub(r'\W', '', fold(code))


def postal_start(code):
    """Its first part, which stands for a larger area: "D02 AX07", "1016 AB", "1100-053"."""
    return postal_key(re.match(r'\s*(\d{4}(?= ?[A-Za-z]{2}$)|[^\s-]*)', str(code or ''))[1])


def number_key(number):
    return re.sub(r'\s', '', fold(number))


def key(what, country, *rest):
    return SEP.join((what, country.lower(), *rest)).encode()


def cell(lat, lon, up=0, right=0):
    return f'{math.floor(lat / CELL) + up},{math.floor(lon / CELL) + right}'


class AddressFile:
    """read(offset, length) gives those bytes of the file."""

    def __init__(self, read):
        self.read, self.pages, self.blocks, self.lock = read, {}, {}, threading.Lock()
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

    def _block(self, place):
        """The lines of one block; the last few are kept, as the squares around a point mostly lie together."""
        with self.lock:
            if place in self.blocks:
                return self.blocks[place]
        made = self._lines(*place)
        with self.lock:
            while len(self.blocks) >= 4:
                self.blocks.pop(next(iter(self.blocks)))
            self.blocks[place] = made
        return made

    def near(self, wanted, at):
        """What stands under this key in the squares around a point."""
        return [x for up in (-1, 0, 1) for right in (-1, 0, 1) for x in self.get(key(*wanted, cell(*at, up, right))) or ()]

    def get(self, wanted):
        """What stands under this key, or None."""
        keys, places = self.top
        for deep in range(2):
            i = bisect.bisect_right(keys, wanted) - 1
            if i < 0:
                return None
            if not deep:
                keys, places = self._page(places[i])
        for line in self._block(places[i]):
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


def meters(a, b):
    return 111195 * math.hypot(a[0] - b[0], (a[1] - b[1]) * math.cos(math.radians(a[0])))


def scattered(points, gap=1500):
    """Whether these lie in more than one group: one long street has no such gap."""
    group, rest = [points[0]], points[1:]
    while near := [p for p in rest if any(meters(p, g) <= gap for g in group)]:
        group += near
        rest = [p for p in rest if p not in near]
    return bool(rest)


def anchors(book, country, postal, city):
    """[(town, [latitude, longitude], whether the postal code says so)], the surest first."""
    towns, code = {}, postal_key(postal)
    names = dict.fromkeys(n for n in (town_key(city), *(town_key(c) for c in city.split('/')), re.sub(r' \w?\d{1,2}\w{0,2}$', '', town_key(city))) if n)  # "Dublin 4", "Paris 16e"
    ways = [[('p', code)], [('p', postal_start(postal))], [('q', postal_start(postal))]] if code else []  # "02467-1460" stands under "02467"
    for way in (*ways, *([('c', n)] for n in names)):
        what, given = way[0]
        if what != 'c' and towns:
            continue
        for town, *at in (given and book.get(key(what, country, given)) or ()):
            towns.setdefault(town, []).append((what, point(at)))
        if what == 'c' and any(w == 'c' for found in towns.values() for w, _ in found):
            break
    if names and all(w == 'q' for found in towns.values() for w, _ in found):
        return []  # no such town, and only the first part of the code: that is a whole area
    # one that has both the postal code and the name comes first, then the largest with that name (they are in that order)
    order = sorted(towns, key=lambda t: (-len({w for w, _ in towns[t]}), list(towns).index(t)))
    return [(t, towns[t][0][1], towns[t][0][0] != 'c') for t in order]


def find(book, country, *, postal='', city='', street='', number=''):
    """{'at': [latitude, longitude]}, with 'near': 'door' (one a few numbers away), 'street' (its middle) or 'town' where it isn't the address itself, or None.
    The street is looked for near the town or postal code and not only in that town: what a map calls the town is often a part of it ("Dublin 4")."""
    towns = anchors(book, country, postal, city)
    if not towns:
        return None
    full, code = words(street), postal_key(postal)
    for named, (town, middle, sure) in [(n, t) for t in towns[:3] for n in street_keys(street, country) if n]:
        found = []
        for name, its, postcode, lat, lon, there in book.near(('s', country, named), middle):
            away = meters(middle, point((lat, lon)))
            same = bool(code and postcode) and (postcode.startswith(code) or code.startswith(postcode))
            if code and postcode and not same and towns[0][2] and meters(towns[0][1], point((lat, lon))) > OTHER_CODE:
                continue
            if (same or its == town or away <= (POSTAL_NEAR if sure else TOWN_NEAR)) and not other_kind(street, name):
                hit = numbers(number, there) if number else None
                if town != towns[0][0] and not sure and not (hit and hit[1]):
                    continue  # a smaller town with that name counts only with the very number
                found.append(((sum(w in words(name) for w in full), same, its == town, bool(hit and hit[1]), bool(hit), -away), name, hit, [lat, lon]))
        if found and not sure and scattered([point(f[2][0] if f[2] else f[3]) for f in found if f[0][:-1] == max(found, key=lambda x: x[0])[0][:-1]]):
            break  # several streets of that name, and nothing says which: no pin is better than a wrong one
        if found:
            _, name, hit, middle = best = max(found, key=lambda x: x[0])
            if number and not (hit and hit[1]):  # the same street goes on under the next postal code
                best = min((f for f in found if f[1] == name and f[2] and f[2][1] and meters(point(f[3]), point(middle)) < 1500), key=lambda f: -f[0][-1], default=best)
            hit = best[2]
            return {'at': point(hit[0]), **({} if hit[1] else {'near': 'door'})} if hit else {'at': point(middle), 'near': 'street'}
    return {'at': towns[0][1], 'near': 'town'}
