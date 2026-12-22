"""Numbers for a page (living_watch.py), straight from the services the owner connected. A service whose rows are written
as reference numbers (machine/kinds.py `figures`: 'summary') says them in lines: "Citation rate: 12.3%", "By AI model:
Claude 26.1%, Gemini 13.0%", "Visibility by day: 2026-11-21 23.9%, 2026-11-22 21.2%". Plain code reads those lines into
page blocks, so a page's numbers are the service's own: the model picks and names them, it never copies them."""
import datetime as dt
import re

from machine import kinds, services

ITEM = re.compile(r'(.+?) \(?(-?\d[\d,]*(?:\.\d+)?)(%?)(?: ([^()]*))?\)?')  # "Oak 12.3%", "oak.example (6,246 answers)"
ONE = re.compile(r'(-?\d[\d,]*(?:\.\d+)?)(%?)(?: .*)?')  # "12.3% (mentioned in 14 of 138 AI answers)", "42.3 of 100"
DAY = re.compile(r'\d{4}-\d{2}-\d{2}')
MOST = 16  # rows in a table of a page


def kinds_of(service):
    return [k for k in kinds.of(service=service) if kinds.KINDS[k]['figures']]


SERVICES = tuple(s for s in services.SERVICES if kinds_of(s))
SUMMARY = frozenset(k for k in kinds.KINDS if kinds.KINDS[k]['figures'] == 'summary')


def lines(body):
    """[(label, [(name, number, unit)], what the numbers count)] of a row's lines; one number on its own has the name None.
    Other lines are skipped."""
    out = []
    for line in str(body or '').splitlines():
        label, _, rest = line.partition(': ')
        one, found, part, counted = ONE.fullmatch(rest), [], '', ''
        if one and ', ' not in rest.split(' (')[0]:
            found = [(None, one[1].replace(',', ''), one[2])]
        else:
            for piece in rest.split(', '):
                part = f'{part}, {piece}' if part else piece  # a name with a comma in it goes on in the next piece
                item = ITEM.fullmatch(part)
                if item:
                    found.append((item[1], item[2].replace(',', ''), item[3]))
                    part, counted = '', item[4] or ''
        if label and found and not part:
            out.append((label.strip()[:80], found, counted))
    return out


def series_of(row):
    return row['account_id'], row['kind'], row['metadata'].get('brand')


def newest(rows):
    """Of a service's reference rows, the newest of each kind and brand (a day's numbers, the 30-day trend)."""
    out = {}
    for row in sorted(rows, key=lambda r: (r['occurred_at'], r['id']), reverse=True):
        out.setdefault(series_of(row), row)
    return list(out.values())


def shown(value, unit):
    return (value if '.' in value else f'{int(value):,}') + unit


def moved(label, value, unit, row, points, history):
    """[how much a number went up (or down, below 0), over how many days], from the service's own series of it, else from
    its oldest day of the last month; None without history of at least three days."""
    first = points.get((label, unit))
    if not first:
        since = (dt.date.fromisoformat(row['occurred_at'][:10]) - dt.timedelta(days=30)).isoformat()
        old = [r for r in history if since <= r['occurred_at'][:10] and series_of(r) == series_of(row)]
        for r in sorted(old, key=lambda r: r['occurred_at']):
            found = next((v[0] for k, v, _ in lines(r['body']) if k == label and v[0][0] is None and v[0][2] == unit), None)
            if found:
                first = (r['occurred_at'][:10], found[1])
                break
    if not first:
        return None
    days = (dt.date.fromisoformat(row['occurred_at'][:10]) - dt.date.fromisoformat(first[0])).days + 1
    change = round(float(value) - float(first[1]), 1)
    return [round(change) if abs(change) >= 10 or change == int(change) else change, days] if days >= 3 else None


def read(rows, history=()):
    """{figure ID: {'title', 'type', 'rows', 'sources', 'columns'?}}, blocks but for their key: the newest numbers (a
    day's, else a period's) with how they moved, then each series, the competitors with the owner's own brand among them
    (`own`: its row), the most cited sources and the other lists. A list two rows give (that day's, the trend's) comes
    once. history: the earlier rows of the same service."""
    out, brands = {}, {}
    for row in rows:
        brands.setdefault((row['account_id'], row['metadata'].get('brand')), []).append(row)
    for (_, brand), group in brands.items():
        now, series, lists, points = [], [], {}, {}
        for row in sorted(group, key=lambda r: ('from' in r['metadata'], r['id'])):
            found = lines(row['body'])
            own = next(((label, *v[0][1:]) for label, v, _ in found if v[0][0] is None), None)
            now += [] if now and 'from' in row['metadata'] else [(label, *v[0][1:], row) for label, v, _ in found if v[0][0] is None]
            for label, values, counted in found:
                if values[0][0] is None:
                    continue
                if all(DAY.fullmatch(name) for name, _, _ in values):
                    unit = values[0][2]
                    points[(label.removesuffix(' by day'), unit)] = values[0][:2]
                    series.append(dict(title=f'{label} ({unit})' if unit else label, type='line',
                                       rows=[[n, v] for n, v, _ in values][-31:], sources=[row['id']]))
                    continue
                group_name, _, measure = label.partition(', ')
                same = own and own[2] == values[0][2] and not counted
                if group_name == 'Competitors' and brand and same:
                    values = sorted([*values, (brand, *own[1:])], key=lambda v: -float(v[1]))
                lists[group_name] = dict(title=group_name, type='table',
                                         columns=['Name', (measure or counted or same and own[0] or 'Value')[:80].capitalize()],
                                         rows=[[n, shown(v, u)] for n, v, u in values][:MOST], sources=[row['id']])
                if group_name == 'Competitors' and brand and same:
                    lists[group_name]['own'] = [n for n, _, _ in values].index(brand)
        first = [dict(title='Latest', type='metrics', rows=[[k, shown(v, u)] for k, v, u, _ in now][:MOST],
                      moved=[moved(k, v, u, r, points, history) for k, v, u, r in now][:MOST],
                      sources=list(dict.fromkeys(r['id'] for _, _, _, r in now)))] if now else []
        order = ['Competitors', 'Most cited sources']
        for figure in [*first, *series, *sorted(lists.values(), key=lambda f: order.index(f['title']) if f['title'] in order else 2)]:
            if len(brands) > 1 and brand:
                figure['title'] = f'{brand}: {figure["title"]}'
            out[f'f{len(out) + 1}'] = figure
    return out


def told(figures):
    """What the model gets of them: enough to pick, name and write about, a series as its ends."""
    return {i: dict(f, rows=[f['rows'][0], f['rows'][-1]], points=len(f['rows'])) if f['type'] == 'line' else f for i, f in figures.items()}
