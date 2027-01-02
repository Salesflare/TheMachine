"""The map under an answer (machine/app/answer_places.py) from files of our own: one with the map's pieces (map_file.py) and one with addresses
(address_file.py), in storage of ours, or on this Machine for who keeps them. Only ranges of them are read, by the Machine and never by the page, and
what was read stays on its disk, up to KEPT bytes, the oldest out first.

Who keeps the storage sees which ranges a Machine read: a town or a few blocks of houses, never an address. A link to it has a key in it, so neither a
link nor an address ever goes in a log or an error: those only have what kind of thing went wrong."""
import os
import re
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

from machine.people import address_file, map_file, signature_places

KEPT = 200_000_000   # bytes on disk, a hard limit
A_DAY = 200_000_000  # bytes read over a link in a day (UTC), about forty places never looked at before: what is read costs us
ROOM = 10_000_000    # of them left for a map that is drawn now: no new one starts below it
READ = 'read-today'  # what says how many, beside the ranges
PIECE = 65_536       # read and written at a time, so a range never stands in memory whole
LONGEST = 24_000_000  # bytes of one range: no file of ours has a longer one
AT_ONCE = threading.BoundedSemaphore(2)
SECONDS = 8
AGENT = 'the-machine-map/1'
# What went wrong, for the log: nobody reads it on a page, so it isn't translated
NO_PIECE, NO_RANGES, HALFWAY, NO_MAP, NO_FILE, NO_ANSWER, SAID, ENOUGH = 'no such piece', 'no ranges', 'stopped halfway', 'no map here', 'file can\'t be read', 'no answer', 'status', 'enough read today'


class Away(OSError):
    """The map can't be read now. Its words never say what was asked or where."""


class Kept:
    """Ranges of one file, each kept as a file of its own named by its place."""

    def __init__(self, source, folder, limit=None):
        self.source, self.folder, self.limit = str(source), Path(folder), limit or KEPT
        name = re.sub(r'[^\w.-]', '', self.source.partition('?')[0].rstrip('/').rpartition('/')[2])[-60:]
        if not self.source.startswith('https://'):
            stat = os.stat(self.source)
            name = f'{name}-{stat.st_size:x}-{stat.st_mtime_ns:x}'
        self.name, self.locks, self.lock = name, {}, threading.Lock()

    @property
    def local(self):
        return not self.source.startswith('https://')

    def part(self, offset, length, at, size):
        """size bytes from at, which lie in the range (offset, length): that is what is fetched and kept."""
        if not 0 < length <= LONGEST or not offset <= at <= at + size <= offset + length:
            raise Away(NO_PIECE)
        try:
            with open(self.source if self.local else self.have(offset, length), 'rb') as file:
                file.seek(at if self.local else at - offset)
                return file.read(size)
        except Away:
            raise
        except OSError as error:
            raise Away(NO_FILE, type(error).__name__) from None

    def read(self, offset, length):
        return self.part(offset, length, offset, length)

    def have(self, offset, length):
        path = self.folder / f'{self.name}-{offset:x}-{length:x}'
        with self.lock:
            own = self.locks.setdefault(path.name, threading.Lock())
        try:
            with own:  # the pieces of one view are asked for together, and most lie in the same range
                try:
                    os.utime(path)
                except FileNotFoundError:
                    with AT_ONCE:
                        self.fetch(offset, length, path)
                return path
        finally:
            with self.lock:
                self.locks.pop(path.name, None)

    def fetch(self, offset, length, path):
        self.folder.mkdir(mode=0o700, parents=True, exist_ok=True)
        room(self.folder, self.limit - length)
        if not read_today(self.folder, length):
            raise Away(ENOUGH)
        handle, loose = tempfile.mkstemp(dir=self.folder, prefix='new-')
        try:
            request = urllib.request.Request(self.source, headers={'Range': f'bytes={offset}-{offset + length - 1}', 'User-Agent': AGENT})
            with os.fdopen(handle, 'wb') as file, urllib.request.urlopen(request, timeout=SECONDS) as response:  # noqa: S310 - https, checked above
                if response.status != 206:
                    raise Away(NO_RANGES)
                left = length
                while left and (piece := response.read(min(PIECE, left))):
                    file.write(piece)
                    left -= len(piece)
            if left:
                raise Away(HALFWAY)
            os.replace(loose, path)
        except urllib.error.HTTPError as error:
            raise Away(SAID, error.code) from None
        except Away:
            raise
        except Exception as error:  # noqa: BLE001 - its words have the link
            raise Away(NO_ANSWER, type(error).__name__) from None
        finally:
            if os.path.exists(loose):
                os.unlink(loose)


SWEEP = threading.Lock()


def room(folder, limit):
    """Takes the oldest out until what is kept is at most limit bytes."""
    with SWEEP:
        there = []
        for entry in os.scandir(folder):
            if entry.name == READ:
                continue
            try:
                stat = entry.stat()
            except FileNotFoundError:
                continue
            there.append((stat.st_mtime_ns, stat.st_size, entry.path))
        over = sum(size for _, size, _ in there) - max(0, limit)
        for _, size, path in sorted(there):
            if over <= 0:
                break
            try:
                os.unlink(path)
            except FileNotFoundError:
                pass
            over -= size


def read_today(folder, more, count=True):
    """Whether these bytes more still fit in today. Then they count, also when the reading fails; count: False only looks."""
    with SWEEP:
        path, today = Path(folder) / READ, time.strftime('%Y-%m-%d', time.gmtime())
        try:
            day, _, so_far = path.read_text(encoding='ascii').partition(' ')
            had = int(so_far) if day == today else 0
        except (OSError, ValueError):
            had = 0
        if had + more > A_DAY:
            return False
        if count:
            path.write_text(f'{today} {had + more}', encoding='ascii')
        return True


class Map:
    """sources: {'tiles': a link or a path, 'addresses': the same}."""

    def __init__(self, sources, folder, limit=None):
        self.files = {what: Kept(sources[what], folder, limit) for what in ('tiles', 'addresses') if sources.get(what)}
        self.opened, self.lock = {}, threading.Lock()

    def open(self, what):
        with self.lock:
            if what not in self.files:
                raise Away(NO_MAP)
            if what not in self.opened:
                try:
                    self.opened[what] = (map_file.MapFile if what == 'tiles' else address_file.AddressFile)(self.files[what].read)
                except ValueError:
                    raise Away(NO_FILE) from None
            return self.opened[what]

    @property
    def name(self):
        """Another file is another name, so a browser never mixes the two. None once enough was read today: a list, never half a map."""
        tiles = self.files.get('tiles')
        return tiles.name if tiles and (tiles.local or read_today(tiles.folder, ROOM, count=False)) else ''

    def tile(self, z, x, y):
        """A piece of the map, packed with gzip as it is in the file, or None for an empty one."""
        world = self.open('tiles')
        if not world.low <= z <= world.high:
            return None
        try:
            at, spans = world.spans(z, x, y)
        except ValueError:
            raise Away(NO_PIECE) from None
        if (x, y) not in at:
            return None
        start, size = at[x, y]
        begin, end = next(s for s in spans if s[0] <= start < s[1])
        return self.files['tiles'].part(begin, end - begin, start, size)

    def place(self, text, near=()):
        """{'at': [latitude, longitude]} of an address as it was written, with 'near' where only its street or town was found, or None.
        near: the countries it may be in when it doesn't say, the likeliest first."""
        book, best = self.open('addresses'), None
        for given in readings(text, near):
            if best and not given['city']:
                continue  # its town was found: the same street elsewhere in that postal area isn't it
            if found := address_file.find(book, **given):
                if 'near' not in found:
                    return found
                best = min(best or found, found, key=lambda f: NEAR.index(f['near']))  # the first of the nearest
        return best


NEAR = ('door', 'street', 'town')
CODE = re.compile(r'\b(?:[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}|[A-Z]\d[\dW] ?[A-Z\d]{4}|[A-Z]\d[A-Z] ?\d[A-Z]\d|(?:[A-Z]{1,2}-)?(?:\d{4} ?[A-Z]{2}|\d{4}-\d{3}|\d{5}(?:-\d{4})?|\d{3}[ -]\d{2,4}|\d{4}))\b')
PARTS = {'republic of ireland': 'IE', 'northern ireland': 'GB', 'england': 'GB', 'scotland': 'GB', 'wales': 'GB'}
HOUSE = r'(?P<street>\D.*?) (?P<number>\d+ ?\w?(?:[-/]\w+)?)|(?P<number2>\d+ ?\w?(?:[-/]\w+)?) (?P<street2>\D.*)'
NUMBER = re.compile(r'(?:n|no|nr|num)?[ .º°]{0,3}(\d{1,5}[a-z]?)', re.I)


def readings(text, near=()):
    """The ways an address can be taken apart, the surest first."""
    lines = [line.strip() for line in str(text or '').splitlines() if line.strip()] or ['']
    for form in (lines, [', '.join(lines)]):
        for got in signature_places.find(form, near)[:1]:
            yield {k: got.get(v, '') for k, v in (('country', 'country'), ('postal', 'postal'), ('city', 'city'), ('street', 'street'), ('number', 'number'))}
    pieces = [p for line in lines for part in line.split(',') for p in re.split(r'(?<!\d) [-–] | [-–] (?!\d)', ' '.join(part.split())) if p.strip()]
    pieces, land, code = [re.sub(r'(\d) [-–] (\d)', r'\1-\2', p) for p in pieces], None, ''
    for i in range(len(pieces) - 1, -1, -1):  # the country, mostly last: "Cork, Ireland, T12 ND89", "A91 E6KC Ireland"
        words = pieces[i].split(' ')
        for k in range(0 if i else 1, len(words)):
            name = ' '.join(words[k:])
            if land := PARTS.get(name.casefold().strip('.')) or signature_places.country_named(name):
                pieces[i:i + 1] = [' '.join(words[:k])] if k else []
                break
        if land:
            break
    for i in range(len(pieces) - 1, 0 if len(pieces) > 1 else -1, -1):  # "1100-053 Lisboa", "Boston MA 02118", "London E1 6TE": a code stands with the town or after it
        if m := CODE.search(pieces[i]):
            code, pieces[i:i + 1] = m[0], [p for p in (pieces[i][:m.start()].strip(), pieces[i][m.end():].strip()) if p]  # "28, rue Serpente 75006 Paris"
            break
    whole = []
    for piece in pieces:  # "Rua Nova, 5": the number on its own belongs to the street before it
        if whole and (m := NUMBER.fullmatch(piece)):
            whole[-1] += '' if re.fullmatch(HOUSE, whole[-1]) else ' ' + m[1]  # "Grieskai 4, 6, 8" is at 4
        elif whole and NUMBER.fullmatch(whole[-1]):
            whole[-1] += ' ' + piece
        elif piece:
            whole.append(piece)
    named = lambda s: bool(re.search(r'\d', s)) or address_file.says_street(s)  # noqa: E731
    for country in ([land] if land else list(near)[:3]):
        ways = [(whole[i], whole[j]) for i in range(len(whole) - 1, -1, -1) for j in range(i - 1, max(-1, i - 4), -1) if named(whole[j]) or not j]  # a town, with a street before it: "Rua Nova 5, Lisboa"
        for piece in whole[:2]:  # "771 Commonwealth Avenue Boston": the town right after the street
            ways += [(piece[m.end():].strip(), piece[:m.end()].strip()) for m in [*re.finditer(r'\w+', piece)][1:-1] if address_file.says_street(m[0]) and address_file.town_key(m[0]) not in address_file.SMALL]
        ways += [(m['street'], whole[0])] if len(whole) == 1 and (m := re.fullmatch(HOUSE, whole[0])) and m['street'] else []  # a village without street names: "Dorf 46"
        ways.sort(key=lambda w: not named(w[1]))
        for city, street in [*ways, *([('', s) for s in whole[:2] if named(s)] if code else []), *((town, '') for town in whole[::-1]), *([('', '')] if code else [])]:
            m = re.fullmatch(HOUSE, street)
            yield {'country': country, 'postal': code, 'city': city, 'street': (m['street'] or m['street2']) if m else street, 'number': (m['number'] or m['number2']) if m else ''}
