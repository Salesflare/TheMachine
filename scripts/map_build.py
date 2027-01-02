#!/usr/bin/env python3
"""A part of the world map as a file of its own: every tile that touches the given boxes, down to zoom 14, from a PMTiles file on the web or on disk.

    scripts/map_build.py https://build.protomaps.com/20270101.pmtiles out.pmtiles --box -9.25,38.68,-9.08,38.80 [--box ...]

The map is OpenStreetMap's (ODbL), drawn up by Protomaps. Say © OpenStreetMap wherever it shows."""
import argparse
import gzip
import json
import math
import struct
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from machine.people import map_file  # noqa: E402

LEAF = 4096


def reader(source):
    if '://' not in source:
        file = open(source, 'rb')  # noqa: SIM115 - read until the end

        def read(offset, length):
            file.seek(offset)
            return file.read(length)
        return read

    def fetch(offset, length):
        request = urllib.request.Request(source, headers={'Range': f'bytes={offset}-{offset + length - 1}', 'User-Agent': 'the-machine-map/1'})
        with urllib.request.urlopen(request, timeout=60) as response:  # noqa: S310 - the address given
            return response.read()
    return fetch


def number(value):
    out = bytearray()
    while value > 127:
        out.append(value & 127 | 128)
        value >>= 7
    return bytes(out + bytes([value]))


def directory(entries):
    """[(id, run, length, offset)] as it is in the file."""
    out, was = [number(len(entries))], 0
    for tile, *_ in entries:
        out.append(number(tile - was))
        was = tile
    out += [number(e[1]) for e in entries] + [number(e[2]) for e in entries]
    out += [number(0 if i and e[3] == entries[i - 1][3] + entries[i - 1][2] else e[3] + 1) for i, e in enumerate(entries)]
    return gzip.compress(b''.join(out), mtime=0)


def write(path, tiles, about, low, high, box):
    """tiles: [(id, bytes)] in order."""
    data, entries, had, size = [], [], {}, 0
    for tile, body in tiles:
        if body not in had:
            had[body] = size
            data.append(body)
            size += len(body)
        last = entries[-1] if entries else None
        if last and last[0] + last[1] == tile and last[3] == had[body]:
            last[1] += 1
        else:
            entries.append([tile, 1, len(body), had[body]])
    leaves, root, at = [], [], 0
    for i in range(0, len(entries), LEAF):
        leaf = directory(entries[i:i + LEAF])
        leaves.append(leaf)
        root.append((entries[i][0], 0, len(leaf), at))
        at += len(leaf)
    root, about = directory(root), gzip.compress(json.dumps(about).encode(), mtime=0)
    starts = [map_file.HEADER, map_file.HEADER + len(root), map_file.HEADER + len(root) + len(about), map_file.HEADER + len(root) + len(about) + at]
    west, south, east, north = (round(v * 1e7) for v in box)
    head = b'PMTiles\x03' + struct.pack('<11Q', starts[0], len(root), starts[1], len(about), starts[2], at, starts[3], size, sum(e[1] for e in entries), len(entries), len(had)) \
        + bytes([1, 2, 2, 1, low, high]) + struct.pack('<4iB2i', west, south, east, north, low, (west + east) // 2, (south + north) // 2)
    with open(path, 'wb') as out:
        for part in (head, root, about, *leaves, *data):
            out.write(part)


def tile_at(z, lon, lat):
    side = 1 << z
    lat = max(-85.05, min(85.05, lat))
    return min(side - 1, max(0, int((lon + 180) / 360 * side))), min(side - 1, max(0, int((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * side)))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('source')
    p.add_argument('out')
    p.add_argument('--box', action='append', required=True, help='west,south,east,north')
    p.add_argument('--high', type=int, default=14)
    args = p.parse_args()
    read = reader(args.source)
    world, boxes, tiles = map_file.MapFile(read), [tuple(map(float, b.split(','))) for b in args.box], {}
    for z in range(args.high + 1):
        for west, south, east, north in boxes:
            (x0, y0), (x1, y1) = tile_at(z, west, north), tile_at(z, east, south)
            side = min(map_file.SIDE, 1 << z)
            for x in range(x0 - x0 % side, x1 + 1, side):
                for y in range(y0 - y0 % side, y1 + 1, side):
                    at, spans = world.spans(z, x, y)
                    had = [(a, read(a, b - a)) for a, b in spans]
                    tiles.update({map_file.tile_id(z, *k): next(data[start - a:start - a + size] for a, data in had if a <= start < a + len(data)) for k, (start, size) in at.items()})
        print(f'zoom {z}: {len(tiles)} tiles, {sum(map(len, tiles.values())) / 1e6:.1f} MB', flush=True)
    about = json.loads(gzip.decompress(read(world.about_at, world.about_size)))
    write(args.out, sorted(tiles.items()), {k: about[k] for k in ('attribution', 'vector_layers', 'version', 'name') if k in about}, 0, args.high,
          (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)))
    print(f'{args.out}: {Path(args.out).stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
