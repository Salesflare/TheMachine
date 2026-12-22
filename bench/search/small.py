"""Reference in plain Python for searching vectors in two steps: two bits per number in memory, 8-bit values in the database.

A vector is stored as its step (f32: largest value / 127) and a signed byte per number. In memory a slot keeps a code of
two bits per number: 64 bytes for 256 numbers, where embeddings.Index keeps 272. The question keeps its full values: per
four numbers (a byte of the code) a table says what each of the 256 possible bytes adds to the score, so a search is a
table lookup per byte and a sum. Codes are kept by column (byte j of every slot next to each other), so C does the work:
one bytes.translate per column, and the columns summed as whole integers, two bytes a slot. The Rust version
(search-core/src/scan.rs, best) reads the same columns and tables and gives the same whole numbers."""
import array
import collections
import functools
import math
import struct
import sys

LEVELS = (-1.5, -0.5, 0.5, 1.5)
MANY = [bytes(sum(((b >> 2 * i) & 3) == level for i in range(4)) for b in range(256)) for level in range(4)]


def pack8(vector):
    step = max(map(abs, vector)) / 127 or 1.0
    return struct.pack('<f', step) + bytes(round(v / step) & 255 for v in vector)


@functools.lru_cache(None)
def level_table(edge):
    """A signed byte to its level: below -edge, below 0, below edge, the rest."""
    return bytes((0 if s < -edge else 1 if s < 0 else 2 if s < edge else 3) for s in (b - 256 if b > 127 else b for b in range(256)))


def code(packed):
    """The two-bit levels of a stored vector, four to a byte, the first in the lowest bits. The middle level is one
    typical value wide (1 / square root of the size), the same for every model and number."""
    n = len(packed) - 4
    edge = min(127, max(1, round(n ** -0.5 / struct.unpack_from('<f', packed)[0])))
    levels, out = packed[4:].translate(level_table(edge)), 0
    for i in range(4):
        out |= int.from_bytes(levels[i::4], 'little') << 2 * i
    return out.to_bytes(n // 4, 'little')


def tables(asked):
    """Per byte of the code, what each of its 256 values adds, as whole numbers 0 to 255 in one scale for all."""
    raw = []
    for at in range(0, len(asked), 4):
        a, b, c, d = ([q * level for level in LEVELS] for q in asked[at:at + 4])
        raw.append([w + x + y + z for z in d for y in c for x in b for w in a])
    span = max(max(r) - min(r) for r in raw) or 1.0
    return [bytes(int((v - low) * 255 / span + 0.5) for v in r) for r in raw for low in (min(r),)]


class Small:
    def __init__(self, width):
        self.width, self.columns, self.added = width, [bytearray() for _ in range(width)], bytearray()

    def add(self, codes):
        self.added += codes

    def settle(self):
        if self.added:
            for j, column in enumerate(self.columns):
                column += self.added[j::self.width]
            self.added = bytearray()

    def best(self, asked, keep):
        """[(score, slot)] of the `keep` highest, highest first, equal ones in slot order."""
        self.settle()
        n = len(self.columns[0])
        if not n or keep <= 0:
            return []
        total, buf = 0, bytearray(2 * n)
        parts = [column.translate(table) for column, table in zip(self.columns, tables(asked))]
        low = int.from_bytes(b'\xff\x00' * n, 'little')
        for at in range(0, len(parts), 2):  # two columns share one turn into a whole number
            buf[::2] = parts[at]
            buf[1::2] = parts[at + 1]
            both = int.from_bytes(buf, 'little')
            total += (both & low) + ((both >> 8) & low)
        sums = array.array('H', total.to_bytes(2 * n, 'little'))  # at most 64 * 255: no slot runs into the next
        if sys.byteorder != 'little':
            sums.byteswap()
        counts, left, cut = collections.Counter(sums), keep, 0
        for score in sorted(counts, reverse=True):
            cut, left = score, left - counts[score]
            if left <= 0:
                break
        return [(-s, slot) for s, slot in sorted((-s, slot) for slot, s in enumerate(sums) if s >= cut)[:keep]]


def dot8(asked, stored):
    """The question (f32) times a stored vector."""
    return math.sumprod(asked, memoryview(stored)[4:].cast('b')) * struct.unpack_from('<f', stored)[0]
