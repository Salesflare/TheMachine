#!/usr/bin/env python3
"""Our address file (machine/people/address_file.py) from Photon's dump of OpenStreetMap's addresses, one country or the whole world.

    zstd -dc photon-dump-portugal-1.0-latest.jsonl.zst | scripts/map_addresses.py out.addresses

Dumps: https://download1.graphhopper.com/public/. The data is OpenStreetMap's (ODbL); this script says how the file is made from it, for who wants the
same. It sorts on disk, next to the file it makes."""
import argparse
import gzip
import heapq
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
from machine.people.address_file import HEAD, MAGIC, UNIT, cell, key, number_key, postal_key, postal_start, street_keys, street_names, town_key, town_start  # noqa: E402

BLOCK, PAGE = 64_000, 400  # bytes of lines in a block, blocks on a page


def text(value):
    return value if isinstance(value, str) else ''


def read(raw):
    """The places of a line, without their shape, which is most of it and not needed."""
    if raw.count(b'"place_id"') == 1 and (cut := raw.rfind(b',"geometry":')) > 0:
        try:
            return json.loads(raw[:cut] + b'}]}')['content']
        except ValueError:
            pass
    return json.loads(raw.strip().rstrip(b','))['content']


def lines(source, out, done, mark=''):
    """Each place as lines to sort: key<tab>order<tab>value. done: after each country, which the dump has one after the other."""
    towns, country = {}, None

    def town(cc, name, county):
        return towns.setdefault((cc, town_key(name), town_key(county)), f'{mark}{len(towns):x}')
    for raw in source:
        if b'"Place"' not in raw[:20]:
            continue
        content = read(raw)
        for p in content if isinstance(content, list) else [content]:
            cc, where = text(p.get('country_code')).lower(), p.get('address') or {}
            if not cc or not p.get('centroid'):
                continue
            if cc != country:
                if country:
                    done(country)
                    towns.clear()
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
                called = [v for k, v in names.items() if isinstance(v, str) and (k == 'name' or k.startswith(('name:', 'alt_name', 'short_name', 'official_name')))]
                for name in {town_key(v) for v in called} | {town_start(v) for v in called}:
                    if name:
                        out(key('c', cc, name), f'{1 - min(weight, .999):.4f}', [own, *at])
            street = text(where.get('street')) or (text(names.get('name')) if kind == 'street' else '')
            number = text(p.get('housenumber'))
            if street and (number or kind == 'street'):
                for at_key, called in {k: n for n in street_names(street) for k in street_keys(n, cc.upper()) if k}.items():
                    out(key('s', cc, at_key, cell(lat, lon)), called, [own, code, number_key(number), *at])
            if code:
                out(key('p', cc, code), own, at)
                if (start := postal_start(p['postcode'])) and start != code:
                    out(key('q', cc, start), own, at)
    if country:
        done(country)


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
            line = name + b'\t' + value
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


def sorted_parts(source, folder, mark=''):
    """One sorted, packed file of finished lines per country, in folder. Only what sort keeps meanwhile is on disk too, packed as well."""
    made, sorting = [], None

    def put(name, order, value):
        nonlocal sorting
        if not sorting:
            sorting = subprocess.Popen(['sort', '-S', '300M', '-T', folder, '--compress-program=gzip'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, env={**os.environ, 'LC_ALL': 'C'})
        sorting.stdin.write(name + b'\t' + order.replace('\t', ' ').replace('\n', ' ').encode() + b'\t' + json.dumps(value, separators=(',', ':')).encode() + b'\n')

    def done(country):
        nonlocal sorting
        if not sorting:
            return
        sorting.stdin.close()
        made.append(os.path.join(folder, f'{mark}{len(made)}-{country}.gz'))
        with gzip.open(made[-1], 'wb', compresslevel=1) as out:
            split = (line.rstrip(b'\n').split(b'\t') for line in sorting.stdout)
            for name, group in itertools.groupby(split, key=lambda r: r[0]):
                out.write(name + b'\t' + json.dumps(merged(name[:1], [(r[1].decode(), json.loads(r[2])) for r in group]), ensure_ascii=False, separators=(',', ':')).encode() + b'\n')
        sorting.stdout.close()
        if sorting.wait():
            raise SystemExit('sort failed')
        sorting = None
    lines(source, put, done, mark)
    return made


def together(files):
    """The lines of all parts in order. A country that is in two of them has both its values."""
    rows = heapq.merge(*((tuple(line.rstrip(b'\n').split(b'\t', 1)) for line in f) for f in files), key=lambda r: r[0])
    for name, group in itertools.groupby(rows, key=lambda r: r[0]):
        values = [v for _, v in group]
        yield name, values[0] if len(values) == 1 else json.dumps([x for v in values for x in json.loads(v)], ensure_ascii=False, separators=(',', ':')).encode()


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('out', help='the file, or with --part the folder its parts go in')
    p.add_argument('--part', metavar='NAME', help='only the sorted parts of this dump, for a world made a region at a time')
    p.add_argument('--parts', nargs='+', metavar='FILE', help='put these parts together')
    args = p.parse_args()
    if args.part:
        sorted_parts(sys.stdin.buffer, args.out, args.part + '-')
        return
    with tempfile.TemporaryDirectory(dir=Path(args.out).resolve().parent) as folder:
        files = [gzip.open(p, 'rb') for p in args.parts or sorted_parts(sys.stdin.buffer, folder)]
        pack(together(files), args.out)
    print(f'{args.out}: {Path(args.out).stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
