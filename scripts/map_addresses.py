#!/usr/bin/env python3
"""Our address file (machine/people/address_file.py) from Photon's dump of OpenStreetMap's addresses, one country or the whole world.

    zstd -dc photon-dump-portugal-1.0-latest.jsonl.zst | scripts/map_addresses.py out.addresses

Dumps: https://download1.graphhopper.com/public/. The data is OpenStreetMap's (ODbL); this script says how the file is made from it, for who wants the
same. It sorts on disk, next to the file it makes."""
import argparse
import gzip
import itertools
import json
import os
import statistics
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from machine.people.address_file import HEAD, MAGIC, UNIT, cell, key, number_key, postal_key, postal_start, street_key, town_key  # noqa: E402

BLOCK, PAGE = 64_000, 400  # bytes of lines in a block, blocks on a page


def text(value):
    return value if isinstance(value, str) else ''


def lines(source, out):
    """Each place as lines to sort: key<tab>order<tab>value."""
    towns, country = {}, None

    def town(cc, name, county):
        return towns.setdefault((cc, town_key(name), town_key(county)), f'{len(towns):x}')
    for raw in source:
        if b'"Place"' not in raw[:20]:
            continue
        content = json.loads(raw.strip().rstrip(b','))['content']
        for p in content if isinstance(content, list) else [content]:
            cc, where = text(p.get('country_code')).lower(), p.get('address') or {}
            if not cc or not p.get('centroid'):
                continue
            if cc != country:
                country = cc
                print(cc, flush=True)
            lon, lat = p['centroid'][:2]
            at = [round(lat * UNIT), round(lon * UNIT)]
            kind, names = p.get('address_type'), p.get('name') or {}
            county = text(where.get('county')) or text(where.get('state'))
            city = text(where.get('city')) or (text(names.get('name')) if kind in ('city', 'district', 'locality') else '') or text(where.get('district')) or text(where.get('locality')) or county
            if not city:
                continue
            own = town(cc, city, county)
            code = postal_key(p.get('postcode') or '')
            if kind in ('city', 'district', 'locality') and p.get('osm_key') in ('place', 'boundary'):
                weight = p.get('importance') or 0
                for name in {town_key(v) for k, v in names.items() if isinstance(v, str) and (k == 'name' or k.startswith(('name:', 'alt_name', 'short_name', 'official_name')))}:
                    if name:
                        out(key('c', cc, name), f'{1 - min(weight, .999):.4f}', [own, *at])
            street = text(where.get('street')) or (text(names.get('name')) if kind == 'street' else '')
            if street and (at_key := street_key(street, cc.upper())):
                number = text(p.get('housenumber'))
                if number or kind == 'street':
                    out(key('s', cc, at_key, cell(lat, lon)), street, [own, code, number_key(number), *at])
            if code:
                out(key('p', cc, code), own, at)
                if (start := postal_start(p['postcode'])) and start != code:
                    out(key('q', cc, start), own, at)


def merged(what, rows):
    """The value of a key, from [(order, value)] in order."""
    if what == b'c':
        out = {}
        for _, (town, lat, lon) in rows:
            out.setdefault(town, [town, lat, lon])
        return list(out.values())[:12]
    if what in (b'p', b'q'):
        out = []
        for town, group in itertools.groupby(rows, key=lambda r: r[0]):
            points = [p for _, p in group]
            out.append((len(points), [town, *(int(statistics.median(x)) for x in zip(*points))]))
        return [v for _, v in sorted(out, key=lambda x: -x[0])][:6]
    out = []
    for (street, town, code), group in itertools.groupby(rows, key=lambda r: (r[0], *r[1][:2])):
        points, there = [], {}
        for _, (_, _, number, lat, lon) in group:
            points.append((lat, lon))
            for one in number.replace(',', ';').split(';') if number else ():
                there.setdefault(one, [lat, lon])
        out.append([street, town, code, *(int(statistics.median(x)) for x in zip(*points)), there])
    return out


def pack(rows, path):
    """Sorted (key, value) lines as the file."""
    with open(path, 'wb') as out:
        out.write(bytes(HEAD))
        blocks, held, size, first = [], [], 0, None

        def put(data):
            at = out.tell()
            packed = gzip.compress(data, mtime=0)
            out.write(packed)
            return at, len(packed)
        for name, value in rows:
            line = name + b'\t' + json.dumps(value, ensure_ascii=False, separators=(',', ':')).encode()
            if held and size + len(line) > BLOCK:
                blocks.append((first, *put(b'\n'.join(held))))
                held, size = [], 0
            first = first if held else name
            held.append(line)
            size += len(line)
        if held:
            blocks.append((first, *put(b'\n'.join(held))))
        page = lambda some: b'\n'.join(b'%s\t%d\t%d' % b for b in some)  # noqa: E731
        pages = [(blocks[i][0], *put(page(blocks[i:i + PAGE]))) for i in range(0, len(blocks), PAGE)]
        top = put(page(pages))
        out.seek(0)
        out.write(MAGIC + struct.pack('<QQ', *top))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('out')
    args = p.parse_args()
    with tempfile.TemporaryDirectory(dir=Path(args.out).resolve().parent) as folder:
        loose = os.path.join(folder, 'loose')
        with open(loose, 'wb') as file:
            def put(name, order, value):
                file.write(name + b'\t' + order.replace('\t', ' ').replace('\n', ' ').encode() + b'\t' + json.dumps(value, separators=(',', ':')).encode() + b'\n')
            lines(sys.stdin.buffer, put)
        subprocess.run(['sort', '-S', '300M', '-T', folder, '-o', loose, loose], check=True, env={**os.environ, 'LC_ALL': 'C'})

        def rows():
            with open(loose, 'rb') as file:
                split = (line.rstrip(b'\n').split(b'\t') for line in file)
                for name, group in itertools.groupby(split, key=lambda r: r[0]):
                    yield name, merged(name[:1], [(r[1].decode(), json.loads(r[2])) for r in group])
        pack(rows(), args.out)
    print(f'{args.out}: {Path(args.out).stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
