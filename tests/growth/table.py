"""Compares sweeps of stores of several sizes (sweep.py) and says what grows with what is stored.

    python3 tests/growth/table.py small.json large.json [huge.json] [--state again|first|mail] [--all] [--sql NAME]

flat: at most 1.5 times the work, or hardly any at the largest size. grows: the work follows the store."""
import json
import sys

args = [a for a in sys.argv[1:] if not a.startswith('--')]
value = lambda flag, other: sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else other
state, sql = value('--state', 'worst'), value('--sql', '')
files = [a for a in args if a.endswith('.json')]
runs = [{(r['kind'], r['name']): r for r in json.load(open(f))['rows']} for f in files]
LITTLE = 60_000  # steps: a few milliseconds


def cost(row):
    """The state looked at; `worst`: the dearer of nothing changed and one new mail (the first time is a start's)."""
    if state != 'worst':
        return row.get(state)
    kept = [row[s] for s in ('again', 'mail') if s in row] or [row['first']]
    return max(kept, key=lambda r: r['steps'] + 20 * r['pages'])


if sql:
    for f, run in zip(files, runs):
        for key, row in run.items():
            if sql in ': '.join(key):
                got = cost(row)
                print('==', f, key, {k: got[k] for k in ('s', 'cpu', 'runs', 'steps', 'scanned', 'pages')})
                for text, place, n, steps, scanned, sorts, pages, most in got['top'][:9]:
                    print(f'  {steps:>11,} steps {pages:>8,} p {scanned:>9,} scanned x{n} {place} | {" ".join(text.split())[:260]}')
    raise SystemExit

rows = []
for key in runs[-1]:
    got = [cost(run[key]) if key in run else None for run in runs]
    if any(g is None for g in got):
        continue
    work = [g['steps'] + 20 * g['pages'] for g in got]  # a page is some 20 steps' worth of time, warm
    times = work[-1] / max(work[0], 1)
    grows = times > 1.5 and work[-1] > LITTLE
    rows.append((grows, work[-1], key, got, times))
rows.sort(key=lambda r: (not r[0], -r[1]))
print(f'{"":44}' + ''.join(f'{f.split("/")[-1][:-5]:>32}' for f in files) + '   times')
for grows, _, key, got, times in rows:
    if grows or '--all' in sys.argv:
        print(f'{key[0]:7} {key[1][:35]:36}' + ''.join(f'{g["steps"] / 1000:>10,.0f}k {g["pages"]:>8,}p {g["cpu"] * 1000:>7,.0f}ms' for g in got)
              + f' {times:6.1f}x {"GROWS" if grows else "flat"} {got[-1]["error"][:40]}')
print(sum(r[0] for r in rows), 'grow,', sum(not r[0] for r in rows), 'flat')
