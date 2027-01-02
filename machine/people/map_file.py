"""Reading one map file: a PMTiles archive (version 3) of vector tiles, in storage of ours or on disk, a few ranges of it at a time.
https://github.com/protomaps/PMTiles/blob/main/spec/v3/spec.md. Tiles are numbered zoom by zoom along a Hilbert curve, so the 16 tiles of a
block of 4 by 4 (from a multiple of 4) follow each other: one look in a directory, and mostly one range."""
import array
import gzip
import io
import struct
import threading

LAYER = 0  # bytes in, tiles out
HEADER = 127
LEAVES = 6          # directories kept in memory, 2 MB at most each
SIDE = 4            # tiles of a block, each way
GAP = 32_000        # bytes between two tiles that are fetched along rather than asked for apart

SHORT, LARGE, DEEP, NO_TILE, NOT_MAP = 'a directory ends too soon', 'a directory is too large', 'directories too deep', 'no such tile', 'not a map file'  # for the log, in no language but this


class Bad(ValueError):
    """Not a map file that can be read. Its text never has more than what is wrong."""


def first_of(zoom):
    return (4 ** zoom - 1) // 3


def tile_id(z, x, y):
    at, side = first_of(z), 1 << z
    if not (0 <= x < side and 0 <= y < side):
        raise Bad(NO_TILE)
    s = side >> 1
    while s:
        rx, ry = int(bool(x & s)), int(bool(y & s))
        at += s * s * ((3 * rx) ^ ry)
        if not ry:
            if rx:
                x, y = side - 1 - x, side - 1 - y
            x, y = y, x
        s >>= 1
    return at


class Directory:
    """Sorted entries in four flat lists: the first id, how many follow with the same bytes (0: a directory further on), length and offset."""

    def __init__(self, data):
        stream = gzip.GzipFile(fileobj=io.BytesIO(data)) if data[:2] == b'\x1f\x8b' else io.BytesIO(data)
        left = [b'', 0]

        def number():
            value = shift = 0
            while True:
                if left[1] >= len(left[0]):
                    left[0], left[1] = stream.read(65536), 0
                    if not left[0]:
                        raise Bad(SHORT)
                byte = left[0][left[1]]
                left[1] += 1
                value |= (byte & 127) << shift
                if byte < 128:
                    return value
                shift += 7
        count = number()
        if count > 2_000_000:
            raise Bad(LARGE)
        self.ids, self.runs, self.lengths, self.offsets = (array.array('Q', bytes(0)) for _ in range(4))
        at = 0
        for _ in range(count):
            at += number()
            self.ids.append(at)
        for to in (self.runs, self.lengths):
            for _ in range(count):
                to.append(number())
        for i in range(count):
            offset = number()
            self.offsets.append(self.offsets[i - 1] + self.lengths[i - 1] if not offset and i else offset - 1)

    def place(self, tile):
        """The last entry that starts at this tile or before it, or -1."""
        low, high = 0, len(self.ids)
        while low < high:
            middle = (low + high) // 2
            low, high = (middle + 1, high) if self.ids[middle] <= tile else (low, middle)
        return low - 1


class MapFile:
    """read(offset, length) gives those bytes of the file."""

    def __init__(self, read):
        self.read, self.leaves, self.lock = read, {}, threading.Lock()
        head = read(0, HEADER)
        if len(head) < HEADER or head[:7] != b'PMTiles' or head[7] != 3:
            raise Bad(NOT_MAP)
        self.root_at, self.root_size, self.about_at, self.about_size, self.leaves_at, self.leaves_size, self.data_at, self.data_size = struct.unpack('<8Q', head[8:72])
        self.packed, self.low, self.high = head[98], head[100], head[101]
        self.root = Directory(read(self.root_at, self.root_size))

    def leaf(self, offset, length):
        with self.lock:
            if offset in self.leaves:
                self.leaves[offset] = self.leaves.pop(offset)
                return self.leaves[offset]
        made = Directory(self.read(self.leaves_at + offset, length))
        with self.lock:
            self.leaves[offset] = made
            while len(self.leaves) > LEAVES:
                self.leaves.pop(next(iter(self.leaves)))
        return made

    def where(self, tile):
        """(offset, length) of a tile in the file, or None where there is none."""
        here = self.root
        for _ in range(4):
            i = here.place(tile)
            if i < 0:
                return None
            if here.runs[i]:
                return (self.data_at + here.offsets[i], here.lengths[i]) if tile < here.ids[i] + here.runs[i] else None
            here = self.leaf(here.offsets[i], here.lengths[i])
        raise Bad(DEEP)

    def spans(self, z, x, y):
        """({(x, y): (offset, length)}, [[from, until]]) of the 4 by 4 tiles this one is in, and the few ranges they lie in."""
        side = min(SIDE, 1 << z)
        x, y = x - x % side, y - y % side
        at = {(a, b): found for a in range(x, x + side) for b in range(y, y + side) if (found := self.where(tile_id(z, a, b)))}
        spans = []
        for start, size in sorted(set(at.values())):
            if spans and start - spans[-1][1] <= GAP:
                spans[-1][1] = max(spans[-1][1], start + size)
            else:
                spans.append([start, start + size])
        return at, spans
