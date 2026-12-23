"""Which statements make things grow: each statement and place once, summed over a sweep's operations, against a smaller store.

    python3 bench/growth/causes.py small.json large.json [how many]"""
import collections
import json
import sys


def causes(path):
    out = collections.defaultdict(lambda: [0, 0, 0, set()])  # work, steps, pages, operations: the dearest state of each operation
    for r in json.load(open(path))['rows']:
        for state in ('first', 'again', 'mail'):
            for text, place, n, steps, scanned, sorts, pages, most in r.get(state, {}).get('top', ()):
                key = (' '.join(text.split()), place)
                if steps + 20 * pages > out[key][0]:
                    out[key][:3] = steps + 20 * pages, steps, pages
                out[key][3].add(f'{r["name"]}{" (first)" if state == "first" else ""}')
    return out


a, b = causes(sys.argv[1]), causes(sys.argv[2])
# the ids differ between the stores, so statements are matched on text and place, else on place alone
by_place = collections.defaultdict(int)
for (text, place), v in a.items():
    by_place[place] = max(by_place[place], v[0])
shown = 0
for (text, place), (work, steps, pages, names) in sorted(b.items(), key=lambda r: -r[1][0]):
    was = a[text, place][0] if (text, place) in a else by_place[place]
    if work > 60_000 and work > 1.5 * was:
        names = sorted({n.replace(' (first)', '') for n in names})
        print(f'{steps / 1000:>8,.0f}k {pages:>9,}p {work / max(was, 1):6.1f}x {place}\n      {text[:230]}\n      in: {", ".join(names)[:170]}')
        shown += 1
        if shown >= int(sys.argv[3] if len(sys.argv) > 3 else 40):
            break
