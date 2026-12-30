"""Numbers for a page (machine/knowledge/living_pages.py), straight from the services the owner connected. A service whose rows are written
as reference numbers (machine/kinds.py `figures`: 'summary') says them in lines: "Citation rate: 12.3%", "By AI model:
Claude 26.1%, Gemini 13.0%", "Competitors: Oak 24.1%". Plain code reads those lines into a series per brand and number
and the tables that go with them (`connected`), each time a page is shown, so a page's numbers are the service's own."""
import datetime as dt
import collections
import json
import re

from i18n import t
from machine import kinds, names, services
from machine import connection_state

# A list is read by its label and by how that label's numbers are written, as a name can have digits, commas and brackets of its own:
# in "Oak 365 45.0%, Rule 1, Inc 9.0%" only a number with one decimal, and the sign the line ends with, is a share.
SHARES = ('Competitors', 'By AI model')
COUNTS = ('Most cited sources', 'Top searches', 'Top pages')
SHARE = r'(.{{1,200}}?) (\d[\d,]{{0,20}}\.\d){}(?:, |$)'  # for format(): its own braces are doubled
COUNT = re.compile(r'(.{1,200}?) \((\d[\d,]{0,20}) ([^()]{0,60})\)(?:, |$)')  # "oak.example (6,246 answers)"
ONE = re.compile(r'(-?\d[\d,]*(?:\.\d+)?)(%?)(?: .*)?')  # "12.3% (mentioned in 14 of 138 AI answers)", "42.3 of 100"
WHOLE = 100  # a share or a score above it can't be right: left out
MOST = 16  # rows in a table of a page
LOWER = ('average_rank', 'average_position')  # numbers that are better when lower


def kinds_of(service):
    return [k for k in kinds.of(service=service) if kinds.KINDS[k]['figures']]


SERVICES = tuple(s for s in services.SERVICES if kinds_of(s))
SUMMARY = frozenset(k for k in kinds.KINDS if kinds.KINDS[k]['figures'] == 'summary')
RECORDS = tuple(s for s in SERVICES if not SUMMARY & set(kinds_of(s)))


def lines(body):
    """[(label, [(name, number, unit)], what the numbers count)] of a row's lines; one number on its own has the name None.
    Other lines are skipped, and so is a share above the whole."""
    out = []
    for line in str(body or '').splitlines():
        label, _, rest = line.partition(': ')
        label, counted, shares = label.strip()[:80], '', True
        if label.startswith(SHARES):
            unit = '%' if rest.endswith('%') else ''
            found = [(name, value, unit) for name, value in listed(re.compile(SHARE.format(unit)), rest)]
        elif label.startswith(COUNTS):
            items = listed(COUNT, rest)
            found, shares, counted = [(name, value, '') for name, value, _ in items], False, items[-1][2] if items else ''
        else:
            one = ONE.fullmatch(rest)
            found = [(None, number(one[1]), one[2])] if one and ', ' not in rest.split(' (')[0] else []
            shares = bool(found) and (found[0][2] == '%' or ' of 100' in rest)
        found = [f for f in found if not shares or f[1] <= WHOLE]
        if label and found:
            out.append((label, found, counted))
    return out


def number(text):
    return float(text.replace(',', ''))


def listed(item, rest):
    """[(name, number, ...)] of a list whose items all look like `item`; none when a part of it doesn't."""
    out, at = [], 0
    while at < len(rest):
        found = item.match(rest, at)
        if not found:
            return []
        out.append((found[1], number(found[2]), *found.groups()[2:]))
        at = found.end()
    return out


def called(label):
    """A service's own label for a number, in the page's words and language."""
    return {'Visibility': t('AI visibility'), 'Visibility score': t('AI visibility score'), 'Share of voice': t('Share of voice'), 'Citation rate': t('Citation rate'),
            'Presence': t('Presence'), 'Average rank when mentioned': t('Average rank'), 'Mentions': t('Mentions'), 'Clicks': t('Clicks'), 'Impressions': t('Impressions'), 'Click rate': t('Click rate'),
            'Average position': t('Average position')}.get(label, label)


def slug(label):
    return re.sub('[^a-z0-9]+', '_', label.casefold().removesuffix(' when mentioned')).strip('_')


def shown(value, unit):
    return (f'{value:.1f}' if unit else f'{value:,.0f}' if value == int(value) else f'{value:,.1f}') + unit


def state_of(row, account):
    """(reading, off or ok, since when it can't be read) of one connection, from its checkpoint."""
    if not row or not row['last_success']:
        return 'reading', None
    code = connection_state.of(dict(service=account.get('service'), error=row['error'], last_success=row['last_success'], state=row['state'],
                                    poll_seconds=account.get('poll_seconds')), account)['code']
    return ('off' if code in (connection_state.NEEDS_OWNER, connection_state.SIGNED_OUT) else 'ok'), row['last_success']


def stored(app, db, account, withheld):
    """The rows of a service's reference numbers, oldest first."""
    ids = [r[0] for r in db.execute('SELECT id FROM events WHERE account_id=? AND deleted=0 AND kind IN (SELECT value FROM json_each(?))',
                                    (account['id'], json.dumps(sorted(SUMMARY))))]
    rows = app.store.events([account['id']], event_ids=ids, search_db=db) if ids else []
    return sorted((r for r in rows if not withheld(r)), key=lambda r: (r['occurred_at'], r['id']))


def measured(rows):
    """The rows without the days at the end that only repeat the last one: a service gives a day it hasn't measured yet the numbers of the
    day before. Two days can be the same by chance, three with every number of every brand can't."""
    days = [r for r in rows if 'from' not in r['metadata']]
    at = len(days) - 1
    while at > 0 and days[at]['body'] == days[at - 1]['body']:
        at -= 1
    late = {id(r) for r in days[at + 1:]} if at > 0 and len(days) - at > 2 and ', ' in days[at]['body'] else ()
    return [r for r in rows if id(r) not in late]


def brand_source(service, account, brand, rows, several, asked=None):
    """What one brand of a service has: its numbers by day, next to the competitors', and its tables."""
    rows = measured(rows)
    prefix, metrics, first, cited = f'{service}/{brand}/', {}, None, None
    models, latest = {}, None  # per AI model: its numbers by day, and only the last ones of a service that gives no days
    tops = {}  # a site's top searches and pages (connectors/search_console.py)
    for row in rows:
        day = row['occurred_at'][:10]
        if 'from' in row['metadata']:  # a period's row: only what no day says
            cited = next(((v, c) for label, v, c in lines(row['body']) if label == 'Most cited sources'), None)
            if cited:
                last = (row['metadata']['from'], row['metadata'].get('to') or day)
            tops = {label: values for label, values, _ in lines(row['body']) if label in ('Top searches', 'Top pages')} or tops
            latest = latest or next((v for label, v, _ in lines(row['body']) if label.startswith('By AI model')), None)
            continue
        for label, values, _ in lines(row['body']):
            if values[0][0] is None:
                key = prefix + slug(label)
                first = first or key  # a service says its main number first, and competitors for that one
                m = metrics.setdefault(key, dict(name=called(label), unit=values[0][2], good='down' if slug(label) in LOWER else 'up', series={brand: []}))
                m['series'][brand].append([day, values[0][1]])
            elif label == 'Competitors' and first:
                for name, value, _ in values:
                    metrics[first]['series'].setdefault(name, []).append([day, value])
            elif label.startswith('By AI model'):
                for name, value, _ in values:
                    models.setdefault(name, []).append([day, value])
    if not metrics:
        return None
    tables = {}
    main = metrics[first]
    main['series'] = dict(sorted(main['series'].items(), key=lambda s: (s[0] != brand, -s[1][-1][1])))
    compared = [t('{}, average of the period', main['name']), t('Against the period before')]
    if len(main['series']) > 1:
        tables[prefix + 'brands'] = dict(name=t('Brands in AI answers'), columns=[t('Brand'), *compared], rows=lambda days: against(main, main['series'], days, brand), compares=True)
    if models:
        tables[prefix + 'models'] = dict(name=t('By AI model'), columns=[t('AI model'), *compared], rows=lambda days: against(main, models, days), compares=True, top=8)
    elif latest:
        tables[prefix + 'models'] = dict(name=t('By AI model'), columns=[t('AI model'), main['name']], rows=lambda days: [[n, shown(v, u)] for n, v, u in latest[:MOST]], fixed=True, top=8)
    if cited:
        days = (dt.date.fromisoformat(last[1]) - dt.date.fromisoformat(last[0])).days + 1
        count = t('Answers citing it, last {} days', days) if 'answer' in cited[1] else t('Citations, last {} days', days)
        tables[prefix + 'sources'] = dict(name=t('Most cited sources'), columns=[t('Site'), count], rows=lambda _: [[n, shown(v, u)] for n, v, u in cited[0][:MOST]], fixed=True, top=8)
    for label, slot, name, column in (('Top searches', 'searches', t('Top searches'), t('Searches')), ('Top pages', 'pages', t('Top pages'), t('Page'))):
        if label in tops:
            tables[prefix + slot] = dict(name=name, columns=[column, t('Clicks, last {} days', 28)], rows=lambda _, found=tops[label]: [[n, shown(v, u)] for n, v, u in found[:MOST]], fixed=True, top=8)
    if asked:
        tables[prefix + 'questions'] = dict(name=t('Questions where AI names you least'), columns=[t('Question'), t('Names you, all AI models'), t('Names instead')],
                                            rows=lambda days: weakest(*asked, days), top=3)
    title = names.service_name(service)
    own = main['series'][brand]
    return dict(id=f'{service}/{brand}', service=service, name=f'{title}, {brand}' if several else title, own=brand, metrics=metrics, tables=tables,
                first=own[0][0], last=own[-1][0])


def weakest(listed, readings, days):
    """The questions a service asks AI, the ones whose answers name the brand least first: [question, share of its answers over
    the days, the competitors they name]."""
    first = (dt.date.fromisoformat(max(day for _, day, _ in readings)) - dt.timedelta(days=days - 1)).isoformat()
    shares = collections.defaultdict(list)
    for question, day, share in readings:
        if day >= first:
            shares[question].append(100 * share)
    found = [(sum(shares[q['id']]) / len(shares[q['id']]), q) for q in listed if q['id'] in shares]
    return [[q['text'], shown(share, '%'), ', '.join(q['rivals'][:3])] for share, q in sorted(found, key=lambda f: (f[0], f[1]['text']))][:MOST]


def against(metric, series, days, own=None):
    """[name, its average over the days, how that moved from as many days before], the best first. own: the brand whose moves are good or bad;
    without one all of them are."""
    from machine.knowledge import page_shape
    newest, rows = max(s[-1][0] for s in series.values()), []
    for name, points in series.items():
        now, before, fair = page_shape.averages(points, newest, days)
        if now is not None:
            good = metric['good'] if own in (None, name) else ''
            rows.append((now, name, [before, now, days, metric['unit'], good] if fair else t('Too few days to compare')))
    return [[name, shown(now, metric['unit']), moved] for now, name, moved in sorted(rows, key=lambda r: r[0], reverse=metric['good'] == 'up')][:MOST]


def connected(app, db, withheld, wanted=None):
    """What there is for a page: {'services': the brands with numbers, 'reading': {service: name} whose first read isn't in yet,
    'records': {service: what it has}, 'not_connected': {service: {'name', 'what'}}}. wanted: the sources a page uses (living_pages.used): only
    their numbers are read."""
    named = None if wanted is None else {i.partition('/')[0] for i in wanted}
    out, reading, there, brands = {}, {}, set(), []
    for account in app.config.get('accounts') or []:
        service = names.account_service(account)
        if service not in SERVICES:
            continue
        there.add(service)
        if service in RECORDS:
            continue
        row = db.execute('SELECT last_success,error,state FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
        state, since = state_of(row, account)
        groups = {}
        for r in stored(app, db, account, withheld) if named is None or service in named else ():
            groups.setdefault(r['metadata'].get('brand') or '', []).append(r)
        brands += [(service, account, brand, rows, state, since) for brand, rows in groups.items() if brand]
        if state == 'reading' and not groups:
            reading[service] = names.service_name(service)
    for service, account, brand, rows, state, since in brands:
        found = brand_source(service, account, brand, rows, sum(b[0] == service for b in brands) > 1, app.page_questions(db, account, brand))
        if found:
            out.setdefault(found['id'], dict(found, state=state, updated=since, since=since))
    offered = {s: dict(name=names.service_name(s), what=services.SWITCHES[s][0]) for s in SERVICES
               if s != 'search_console' or not app.config.get('manage_url') or app.config.get('search_console_broker')}  # hosted: nothing to connect it with (onboarding.catalog)
    have = {offered[s]['what'] for s in there if s in offered}
    return dict(services=out, reading=reading, records={s: offered[s]['what'] for s in RECORDS if s in there and s in offered},
                not_connected={s: v for s, v in offered.items() if s not in there},
                same={s for s, v in offered.items() if s not in there and v['what'] in have})  # what another one gives already
