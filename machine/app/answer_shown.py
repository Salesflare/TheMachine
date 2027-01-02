"""The parts of an answer in Chat that are looked at (machine/app/answer_parts.py, flag `answer_parts`): a chart, messages with the words that
count marked, and what changed in a text. The model only says which messages, which words and which amounts; code checks that they are really there,
and reads and compares the texts again each time they are shown.

What a text said before it was changed shows in the owner's own app only. It goes to no model and to no other app (machine/store/event_versions.py):
there, and in Telegram and Slack, a change has only what it says now."""
import collections
import datetime as dt
import difflib
import itertools
import json
import re
from decimal import Decimal

import i18n
import timeutil
from machine import ai_access, locale_prefs, names, owner_tools, said_dates
from machine.admin import rates
from machine.config import LOG
from machine.store import event_versions, message_view
from machine.text import clamp

POINTS = 62           # bars of a chart, at most: two months of days. No minimum: who asks for a chart of one amount gets it
QUOTE = 200
AHEAD = 2             # months: one named without its year may be this far after its message, as in a budget for the whole year
LAST = (3, 6, 12)     # of a chart's months, the periods to choose from
DATES = {'year': r'(?:19|20)\d\d', 'month': r'\d{4}-\d\d', 'day': r'\d{4}-\d\d-\d\d'}
BESIDE = 90          # characters shown on each side of what is marked or changed
COMPARED = 400_000   # pairs of words (or lines) of one comparison, which takes the square of them
CHANGES = 50
PAIRED, ALIKE = 900, .5  # pairs of lines looked at where some took others' place, and the share of the same words that makes two of them one line
NOTHING = 'nothing found with these words: try others, or ask'  # for the model
LOOKED = 5           # messages looked at for the text that changed
WHOLE = 1200         # characters of the messages an answer rests on that come along with it
WORD = re.compile(r'\s+|[^\W_]+|[\W_]', re.UNICODE)
SIGN = re.compile(r'^\s*[-−–]|[-−–]\s*(?=\d)|^\(')
WHAT_CHANGED = {'name': 'what_changed', 'description': 'What changed in a text, or between two (the older first): by ids, or about: words in it.',
                'inputSchema': {'type': 'object', 'properties': {'ids': {'type': 'array', 'items': {'type': 'integer'}}, 'about': {'type': 'string'}}}}


# ---------------------------------------------------------------- a chart
def amount(text):
    """(the number in a cell, its unit), or None when it isn't one amount."""
    found = re.findall(r"\d+(?:[.,'’\u00a0\u202f ]\d{3})*(?:[.,]\d+)?", text)
    if len(found) != 1:
        return None
    value = number(found[0])
    if value is None:
        return None
    return (-float(value) if SIGN.search(text) else float(value)), unit_of(text.replace(found[0], '', 1))


def number(text):
    """A number as it is written ("3,804.39", "1.250", "1 250,50"), as a Decimal, or None."""
    flat = re.sub(r"['’\u00a0\u202f ]", '', text)
    if re.fullmatch(r'\d{1,3}(?:[.,]\d{3})+', flat):
        flat = re.sub(r'[.,]', '', flat)
    elif ',' in flat and '.' in flat:
        flat = flat.replace(',', '') if flat.rfind('.') > flat.rfind(',') else flat.replace('.', '').replace(',', '.')
    else:
        flat = flat.replace(',', '.')
    try:
        return Decimal(flat)
    except ArithmeticError:
        return None


CODES = {'€': 'eur', '$': 'usd', 'us$': 'usd', '£': 'gbp', '¥': 'jpy', '₹': 'inr', '₩': 'krw', 'r$': 'brl', 'zł': 'pln', 'kč': 'czk', 'ca$': 'cad', 'a$': 'aud'}
CURRENCY = re.compile(r'(?<![A-Za-z])(?:[A-Z]{3}(?![A-Za-z])|(?:US|CA|A|R)?\$|[€£¥₹₩]|zł|Kč)')
WORLD = frozenset('EUR USD GBP CHF JPY CNY INR KRW BRL PLN CZK CAD AUD NZD SEK NOK DKK HUF RON BGN ISK TRY ILS ZAR MXN SGD HKD THB IDR MYR PHP RUB UAH AED SAR ARS CLP COP'.split())


CODED = re.compile(r'(?<![\w.,/-])(?:(?:{0})[ \u00a0]?[-−]?{1}(?![\w%]|[.,/-]\d)|[-−]?{1}[ \u00a0](?:{0})(?!\w))'.format('|'.join(sorted(WORLD)), r'\d{1,3}(?:(?:[.,]\d{3})+|\d*)(?:[.,]\d\d?)?'))


def unit_of(text):
    """What stands beside a number, the same for the same currency however it is written."""
    unit = re.sub(r'[\s()\-−–+.]', '', text).casefold()
    return CODES.get(unit, unit)


def money(cell, currency=None):
    """(Decimal, its currency's code) of a cell that is one amount of money and nothing else, or None. currency: of its column, for a bare number."""
    found = amount(cell)
    code = found and (found[1].upper() or currency)
    if not code or code not in WORLD:
        return None
    value = number(re.search(r"\d+(?:[.,'’\u00a0\u202f ]\d{3})*(?:[.,]\d+)?", cell)[0])
    return (-value if found[0] < 0 else value), code


def money_text(value, code, whole=False):
    """An amount in the owner's own way of writing. whole: without its cents, for a bar."""
    value = value.quantize(Decimal(1), 'ROUND_HALF_UP') if whole and abs(value) >= 10 else value.quantize(Decimal('.01')) if value != value.to_integral() else value
    said = locale_prefs.money_text(abs(value), code)
    return '−' + said if value < 0 else said


def shown_cell(cell, whole=False):
    """A cell as the owner reads it: an amount of money in their own way of writing, a bare number with its thousands apart, and anything else as it is."""
    if found := money(cell):
        return money_text(*found, whole=whole)
    found = amount(cell)
    if not found or found[1] or re.search(r"[^\d\s.,'’()\-−–]", cell):
        return cell
    value = number(re.search(r"\d[\d.,'’\u00a0\u202f ]*", cell)[0].strip())
    if value is None or abs(value) < 1000:
        return cell
    value = value.quantize(Decimal(1), 'ROUND_HALF_UP') if whole else value
    group, point = locale_prefs.MARKS.get(locale_prefs.language(), ',.')
    return ('−' if found[0] < 0 else '') + f'{value:,f}'.translate({ord(','): group, ord('.'): point})


def in_text(text):
    """An answer with each amount that has its currency's code ("USD 1,214.73") in the owner's own way of writing."""
    def own(m):
        found = money(m[0])
        return money_text(*found) if found else m[0]
    return CODED.sub(own, text)


def header(title):
    """(a column's name without its currency, that currency's code or None): each amount says it, so "Paid in USD" is "Paid"."""
    found = CURRENCY.search(title)
    code = found and (CODES.get(found[0].casefold()) or found[0]).upper()
    if not code or code not in WORLD:
        return title, None
    return re.sub(r'\s*[\[(]?\s*(?:\b(?:in|en|em|i|w)\s+)?' + re.escape(found[0]) + r'\s*[\])]?', '', title).strip(' ,:-–') or title, code


def moneyed(cols, rows):
    """(cols, rows) of a table in which every amount of money has its currency, and no column's name repeats it."""
    for j, (title, code) in enumerate(map(header, cols)):
        cells = [r['cells'][j] for r in rows if r['cells'][j]]
        if j and code and cells and all(money(c, code) for c in cells):
            cols = [*cols[:j], title, *cols[j + 1:]]
            rows = [{**r, 'cells': [*r['cells'][:j], _with(r['cells'][j], code), *r['cells'][j + 1:]]} for r in rows]
    return cols, rows


def _with(cell, code):
    return f'{cell} {code}' if cell and not amount(cell)[1] else cell


def turned(app, cells, to):
    """(these cells with each amount of money in this currency, None), or (None, why not). By the European Central Bank's list of the day (machine/admin/rates.py)."""
    found = {c: m for c in cells if (m := money(c))}
    if not found:
        return None, 'there are no amounts of money in it'
    if all(code == to for _, code in found.values()):
        return cells, None
    with app.store.connect() as db:
        known = rates.held(db)
    if not known:
        try:
            known = rates.parse(rates.fetch(timeout=5)) or {}
        except OSError as error:
            LOG.warning('answer parts: no exchange rates error=%s', type(error).__name__)
        if known:
            with app.store.connect() as db:
                rates.keep(db, known)
    made = {c: rates.turn(value, code, to, known) for c, (value, code) in found.items()}
    if None in made.values():
        return None, 'there is no exchange rate for it here now: say so'
    return [f"{made[c].quantize(Decimal('.01'))} {to}" if c in made else c for c in cells], None


def chart(rows):
    """Why these rows, checked as a table's, are no chart, or None."""
    if len(rows) > POINTS:
        return f'a chart has at most {POINTS} amounts: add them up by week, month or year, and say so'
    said = [amount(r['cells'][1]) for r in rows]
    if None in said:
        return f'"{rows[said.index(None)]["cells"][1]}" is not one amount'
    if len({unit for _, unit in said}) > 1:
        return ('the amounts of a chart all have the same unit. Of different currencies: give "currency", the code of the one they use themselves, and say that they are converted'
                if all(money(r['cells'][1]) for r in rows) else 'the amounts of a chart all have the same unit: leave the others out, and say which in the answer')
    return None


def mixed_up(app, rows):
    """Why an amount is at the wrong bar, or None: the message it rests on doesn't say it, and another bar's does. One that none of them says may be in an attachment."""
    from machine.app.answer_parts import numbers, same
    with app.store.connect() as db:
        said = {i: [way for _, ways in numbers(r['body'] or '') for way in ways] for i in {r['ref']['event'] for r in rows if r['ref'].get('event')}
                if (r := db.execute('SELECT body FROM events WHERE id=? AND deleted=0', (i,)).fetchone())}
    for r in rows:
        own, found = r['ref'].get('event'), numbers(r['cells'][1])
        says = lambda i: any(same(text, way, other) for text, ways in found for way in ways for other in said[i])  # noqa: E731, B023
        if own in said and not says(own) and any(says(i) for i in said if i != own):
            return f'{r["cells"][1]} is not in message {own}, which "{r["cells"][0]}" rests on: give each its own amount and message'
    return None


def by_month(app, rows):
    """Rows called by the names of months, in any language, called YYYY-MM: the last one is the month nearest to its message, and each before it the one
    before. As they are when that can't be told: something else among them, a message from another time, or one that speaks of other years."""
    said = [said_dates.month_alone(r['cells'][0]) for r in rows]
    if None in said:
        return rows
    with app.store.connect() as db:
        on = {i: db.execute('SELECT occurred_at,title,body FROM events WHERE id=? AND deleted=0', (i,)).fetchone() for i in {r['ref'].get('event') for r in rows} if i}
    at = [dt.datetime.fromisoformat(on[i]['occurred_at'].replace('Z', '+00:00')).astimezone(timeutil.local_tz()) if on.get(i := r['ref'].get('event')) else None for r in rows]
    if None in at:
        return rows
    sent = [x.year * 12 + x.month - 1 for x in at]
    fits = [x[::order] for order in (1, -1) if (x := _months(said[::order], sent[::order]))]  # the newest may have been named first
    if not fits:
        return rows
    months = min(fits, key=lambda x: abs(x[-1] - x[0]))
    told = {int(y) for x in on.values() if x for y in re.findall(r'\b20\d\d\b', f"{x['title']} {x['body']}")}
    if None in [year for year, _ in said] and told - {m // 12 for m in months}:
        return rows
    return [{**r, 'cells': [f'{m // 12}-{m % 12 + 1:02}', *r['cells'][1:]]} for r, m in zip(rows, months)]


def _months(said, sent):
    """These months, oldest first, each counted from year 0, or None when they don't go up, or are of another time than their messages."""
    out = []
    for (year, month), when in zip(said[::-1], sent[::-1]):
        limit = out[-1] - 1 if out else when + AHEAD
        at = year * 12 + month - 1 if year else limit - (limit - (month - 1)) % 12
        if at > limit and out or not year and not -AHEAD <= when - at < 24:
            return None
        out.append(at)
    return out[::-1]


def dated(rows):
    """(the rows, oldest first, what one of them stands for), or as they are."""
    unit = unit_in(rows)
    return (sorted(rows, key=lambda r: r['cells'][0]), unit) if unit else (rows, None)


def unit_in(rows):
    """'year', 'month', 'week' or 'day' when each row is called by its own date, else None."""
    texts = [r['cells'][0] for r in rows]
    unit = next((unit for unit, shape in DATES.items() if all(re.fullmatch(shape, t) for t in texts)), None)
    try:
        days = [day_of(t) for t in texts]
    except ValueError:
        unit = None
    if not unit or len(set(texts)) < len(texts):
        return None
    days.sort()
    if unit == 'day' and len(days) > 1 and all((b - a).days % 7 == 0 for a, b in zip(days, days[1:])):
        unit = 'week'
    return unit


def day_of(text):
    """The first day of a year, a month or a day as it is written in a part (YYYY, YYYY-MM, YYYY-MM-DD)."""
    return dt.date.fromisoformat((text + '-01-01')[:10])


def date_name(day, unit, year):
    """What a bar is called, in the owner's language."""
    if unit == 'year':
        return str(day.year)
    if unit != 'month':
        return locale_prefs.day_text(day, weekday=False, year=year)
    lang = locale_prefs.language()
    month = locale_prefs.NAMES[lang][1][day.month - 1] if lang in locale_prefs.NAMES else f'{day:%b}'
    return month if not year else f'{day.year}年{month}' if lang in ('zh-CN', 'ja') else f'{day.year}년 {month}' if lang == 'ko' else f'{month} {day.year}'


def years(part):
    """Whether a chart has to say which year: it has more than one, or one that isn't this year."""
    return part.get('unit') in ('month', 'week', 'day') and {day_of(r['cells'][0]).year for r in part['rows']} != {timeutil.clock().year}


def chart_names(part, out):
    """The names of the bars in rows as a table's (answer_parts._table_texts): with the year where that isn't clear."""
    if part.get('unit'):
        year = years(part)
        for r in part['rows']:
            if not out[r['n']].get('gone'):
                day = day_of(r['cells'][0])
                out[r['n']].update(name=date_name(day, part['unit'], year), short=date_name(day, part['unit'], False))
    return out


def chart_view(part, rows, said):
    """What the page needs to draw it: each bar's height, which amounts the answer names (said: its numbers), where a year begins, and the periods to choose from."""
    dates, was = {r['n']: r['cells'][0] for r in part['rows']}, None
    for r in rows:
        if r.get('gone'):
            continue
        cell = r['cells'][0]
        r['value'], r['cells'] = amount(cell)[0], [shown_cell(cell, whole=True)]
        if (exact := shown_cell(cell)) != r['cells'][0]:
            r['exact'] = exact
        if any(abs(abs(r['value']) - x) < (.5 if abs(r['value']) >= 100 and x == int(x) else .005) for x in said):
            r['said'] = True
        if years(part) and (year := day_of(dates[r['n']]).year) != was:
            r['year'] = was = year
    total, show = len(part['rows']), part['show']
    if not part.get('unit') or total <= LAST[0] or not rows:
        return {'years': years(part)}
    words = {'year': (i18n.t('{} years', total), lambda n: i18n.t('Last {} years', n)), 'month': (i18n.t('{} months', total), lambda n: i18n.t('Last {} months', n)),
             'week': (i18n.t('{} weeks', total), lambda n: i18n.t('Last {} weeks', n)), 'day': (i18n.t('{} days', total), lambda n: i18n.t('Last {} days', n))}[part['unit']]
    spans = [[total - n + 1, words[1](n)] for n in LAST if n < total] + [[1, words[0]]]
    now = show[0] if show == list(range(show[0], total + 1)) and show[0] in [n for n, _ in spans] else 0
    if not now:
        spans.insert(0, [0, i18n.t('{} to {}', rows[0]['name'], rows[-1]['name'])])
    return {'years': years(part), 'spans': spans, 'span': now, 'last': total}


def about(part):
    """What has to be known beside a chart or a table: amounts that were converted, and what isn't in it."""
    return '. '.join(x for x in (i18n.t('In {}, at today’s exchange rate', part['converted']) if part.get('converted') else '',
                                 i18n.t('Without an amount, so not in it: {}', ', '.join(part['without'][:3]) + (' …' if len(part['without']) > 3 else '')) if part.get('without') else '') if x)


# ---------------------------------------------------------------- messages with marked words
def readable(app, ids):
    """{id: the message, note or document} of those the owner's chat may read, under the rules of the tools that gave them."""
    ids = [int(i) for i in ids if str(i).isdigit()][:CHANGES]
    connection = owner_tools.connection('chat')
    found = {r['id']: r for r in app.ai_messages(connection, event_ids=ids)[0]} if ids else {}
    left = [i for i in ids if i not in found]
    return {**found, **({r['id']: r for r in app.ai_notes(connection, event_ids=left)} if left else {})}


def plain(text):
    return re.sub(r'\s+', ' ', re.sub(r'[“”„«»]', '"', re.sub(r'[’‘]', "'", text or '')))


def place(body, quote):
    """Where these words are in a text with its spaces made one: (from, until), or None."""
    at = plain(body).casefold().find(plain(quote).strip().casefold()) if quote.strip() else -1
    return (at, at + len(plain(quote).strip())) if at >= 0 and len(plain(body).casefold()) == len(plain(body)) else None


def around(text, a, b):
    """[what is before, the words, what is after], cut at a sentence or a word."""
    before, after = text[:a], text[b:]
    if len(before) > BESIDE:
        start = before[-BESIDE:]
        cut = [m.end() for m in re.finditer(r'[.!?。！？]\s*', start)]
        before = start[cut[0]:] if cut and cut[0] < BESIDE - 10 else '… ' + start.partition(' ')[2]
    if len(after) > BESIDE:
        end = after[:BESIDE]
        cut = [m.end() for m in re.finditer(r'[.!?。！？](?=\s|$)|[。！？]', end)]
        after = end[:cut[-1]] if cut else (end.rpartition(' ')[0] or end) + ' …'
    return [before, text[a:b], after]


def messages(app, rows, known):
    """(the rows, None), or (None, what is wrong)."""
    ids = [str(r.get('id') or r.get('from') or '').removeprefix('event:') for r in rows]
    if missing := [i for i in ids if known.get(i) != 'event']:
        return None, f'no message with the id "{missing[0]}" in the results'
    there, out = readable(app, ids), []
    for i, r in zip(ids, rows):
        quote = clamp(ai_access.unmarked(str(r.get('quote') or '')).strip().strip('"“”'), QUOTE)
        if int(i) not in there:
            return None, f'message {i} can\'t be read'
        if not place(there[int(i)]['body'], quote):
            return None, f'"{quote[:60]}" is not in message {i}: quote a few words of it exactly as they are written, in their own language'
        out.append({'ref': {'event': int(i)}, 'quote': quote})
    return out, None


def message_texts(app, part, own):
    """{n: its row}: who wrote it and when, and the words with what is around them, as the message is now."""
    out, rows = {}, {r['n']: r for r in part['rows']}
    with app.store.connect() as db:
        there = {r['id']: dict(r) for n in rows.values() for r in db.execute('SELECT id,kind,title,body,occurred_at,metadata FROM events WHERE id=? AND deleted=0', (n['ref']['event'],))}
    for n, r in rows.items():
        event = there.get(r['ref']['event'])
        at = event and place(event['body'], r['quote'])
        out[n] = {**named(event), 'event': event['id'], 'quote': around(plain(event['body']), *at)} if at else {'name': i18n.t('No longer there'), 'line': '', 'gone': True}
    return out


def named(event):
    """Who or what, and when and where."""
    meta = json.loads(event['metadata'] or '{}') if isinstance(event['metadata'], str) else event['metadata'] or {}
    who = message_view.sender_name(event['kind'], meta)
    at = dt.datetime.fromisoformat(str(event['occurred_at']).replace('Z', '+00:00')).astimezone(timeutil.local_tz())
    day = locale_prefs.day_text(at, weekday=False, year=at.year != timeutil.clock().year)
    where = names.service_name(str(event['kind']).split('.')[0], '')
    return {'name': who or event['title'] or where, 'line': ' · '.join(x for x in (day, where) if x)}


# ---------------------------------------------------------------- what changed
def reading(db, event, version):
    """What an event said at this version, or None when that isn't there any more."""
    now = db.execute('SELECT body,version FROM events WHERE id=? AND deleted=0', (event,)).fetchone()
    if not now:
        return None
    if now['version'] == version:
        return now['body']
    was = db.execute("SELECT body FROM event_versions WHERE event_id=? AND version=? AND state='kept' AND deleted=0", (event, version)).fetchone()
    return was['body'] if was else None


def pair(app, ids):
    """((event, version) before, the same after), the readings these ids are about, or what is wrong, in words."""
    there = readable(app, ids)
    if not ids or len(there) != len(set(map(str, ids))) or len(ids) > 2:
        return 'ids are one or two ids that the results gave'
    with app.store.connect() as db:
        current = {i: db.execute('SELECT version,body FROM events WHERE id=?', (i,)).fetchone() for i in there}
        if len(ids) == 2:
            a, b = (int(i) for i in ids)
            return (a, current[a]['version']), (b, current[b]['version'])
        event = int(ids[0])
        for r in reversed(event_versions.readings(db, event)[:-1]):  # the newest one that says something else
            if r['state'] == 'kept' and not r['deleted'] and lines_of(r['body']) != lines_of(current[event]['body']):
                return (event, r['version']), (event, current[event]['version'])
    return 'There is no earlier reading of it: The Machine only has it as it is now.'


def lines_of(text):
    """Its lines, and of a line its sentences: each change then has a row of its own."""
    return [line for raw in (text or '').splitlines() for part in re.split(r'(?<=[.!?])\s+(?=[^\W\d_a-zà-ÿ])|(?<=[。！？])', raw) if (line := ' '.join(part.split()))]


def matched(a, b):
    """The steps from a to b (difflib's opcodes), or None when comparing them would take too long."""
    if sum(n * b.count(x) for x, n in collections.Counter(a).items()) > COMPARED:
        return None
    return difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()


def paired(a, b):
    """[(what was there, what is there now)] of lines that took each other's place: those that are alike together, in their order, and the rest
    beside what stands at its place, or alone ('' on the other side)."""
    if len(a) * len(b) > PAIRED:
        return [('\n'.join(a), '\n'.join(b))]
    alike = [[_share(x, y) for y in b] for x in a]
    best = [[(0, None)] * (len(b) + 1) for _ in range(len(a) + 1)]  # the most that the lines from here on have in common, and the step to it
    for i in range(len(a) - 1, -1, -1):
        for k in range(len(b) - 1, -1, -1):
            best[i][k] = max((best[i + 1][k][0], 1), (best[i][k + 1][0], 2), (best[i + 1][k + 1][0] + alike[i][k], 3) if alike[i][k] >= ALIKE else (-1, 0))
    out, i, k, left, new = [], 0, 0, [], []

    def rest():
        out.extend(itertools.zip_longest(left, new, fillvalue=''))
        left.clear()
        new.clear()
    while i < len(a) and k < len(b):
        step = best[i][k][1]
        if step == 3:
            rest()
            out.append((a[i], b[k]))
        elif step == 1:
            left.append(a[i])
        else:
            new.append(b[k])
        i, k = i + (step != 2), k + (step != 1)
    left.extend(a[i:])
    new.extend(b[k:])
    rest()
    return out


def _share(x, y):
    """How much of two texts is the same words, 0 to 1."""
    both = difflib.SequenceMatcher(None, *(re.findall(r'[\u3040-\u30ff\u4e00-\u9fff]|\w+', t.casefold()) for t in (x, y)), autojunk=False)
    return both.ratio() if len(x) + len(y) < 2 * WHOLE else both.quick_ratio()  # of whole documents the words alone, without their order


def words(was, now):
    """One changed stretch: [[how, text]], how is '' (the same), '-' or '+'. Whole when hardly a word is the same."""
    a, b = WORD.findall(was), WORD.findall(now)
    steps = matched(a, b) if was and now else None
    same = sum(len(''.join(a[i:j]).strip()) for tag, i, j, _, _ in steps or () if tag == 'equal')
    if not steps or same * 2 < min(len(was), len(now)):
        return [[how, text] for how, text in (('-', was), ('+', now)) if text]
    out = []
    for n, (tag, i, j, k, m) in enumerate(steps):
        if tag == 'equal' and not ''.join(a[i:j]).strip() and 0 < n < len(steps) - 1:  # a space between two changed words is changed with them
            tag = 'replace'
        for how, text in ((('', ''.join(a[i:j])),) if tag == 'equal' else (('-', ''.join(a[i:j])), ('+', ''.join(b[k:m])))):
            if not text:
                continue
            last = next((x for x in reversed(out[-2:]) if x[0] == how), None) if how else None
            if last and '' not in [x[0] for x in out[out.index(last):]]:
                last[1] += text
            else:
                out.append([how, text])
    return out


def short(marks):
    """The same with long stretches that didn't change cut down to what is beside a change, and long changes cut off."""
    out = []
    for n, (how, text) in enumerate(marks):
        if how:
            text = clamp(text, 4 * BESIDE)
        elif len(text) > 2 * BESIDE:
            start = text[:BESIDE].rpartition(' ')[0] if n else ''
            end = text[-BESIDE:].partition(' ')[2] if n < len(marks) - 1 else ''
            text = f'{start} … {end}'
        out.append([how, text])
    return out


def compared(app, of):
    """The changes between two readings, oldest line first: [[[how, text]]]; None when one of them is gone or they are too long to compare."""
    with app.store.connect() as db:
        was, now = (reading(db, *x) for x in of)
    if was is None or now is None:
        return None
    a, b = lines_of(was), lines_of(now)
    steps = matched(a, b)
    if steps is None:
        return None
    out = []
    for tag, i, j, k, m in steps:
        if tag == 'equal':
            continue
        out += [short(words(x, y)) for x, y in paired(a[i:j], b[k:m])]
    return out


def what_changed(app, args):
    """The tool: how many changes there are, and the lines as they are now. What was there before is for the owner's eyes only."""
    ids = args.get('ids') if isinstance(args.get('ids'), list) else []
    if not ids and str(args.get('about') or '').strip():
        ids = looked_up(app, str(args['about']).strip()[:200])
        if isinstance(ids, dict):
            return ids
    of = pair(app, ids)
    if isinstance(of, str):
        return {'error': of}
    found = compared(app, of)
    if found is None:
        return {'error': 'These texts are too long to compare, or one is gone.'}
    there = readable(app, ids)
    return {'ids': ids, 'of': [ai_access.untrusted(there[int(i)]['title'] or '', 'messages') for i in ids if int(i) in there], 'changes': len(found), 'now': [ai_access.untrusted(clamp(now_text(x) or '(only taken out)', 400), 'messages') for x in found[:20]],
            'note': 'What it said before shows to them in the part. You don\'t have it, so never say what it was.' if of[0][0] == of[1][0] else None}


def looked_up(app, about):
    """[the ids of what changed] for these words, where that is clear: the best match has an earlier reading, or there is one other that says much the
    same. Else {what was found}, to choose from."""
    found = owner_tools.call(app, 'chat', 'search_messages', {'query': about, 'limit': LOOKED}, {'search_messages'})
    ids = [m['id'] for m in found.get('messages') or () if type(m.get('id')) is int]
    there = readable(app, ids)
    ids = [i for i in ids if i in there]
    if not ids:
        return {'error': found.get('error') or NOTHING}
    first, other = ids[0], [i for i in ids[1:] if _share(there[i]['body'], there[ids[0]]['body']) >= ALIKE]
    if earlier(app, first) and not other:
        return [first]
    if len(other) == 1 and not earlier(app, first) and not earlier(app, other[0]):
        return sorted([first, other[0]], key=lambda i: (there[i]['occurred_at'], i))
    return {'found': [{'id': i, 'title': ai_access.untrusted(there[i]['title'] or '', 'messages'), 'at': there[i]['occurred_at'], 'earlier': earlier(app, i)} for i in ids],
            'note': 'Call again with ids: one that has an earlier reading, or two to compare. None that fits: there is nothing to compare it with.'}


def earlier(app, event):
    """Whether what it said before is still there to compare with."""
    return not isinstance(pair(app, [event]), str)


def with_words(app, found):
    """What Ask gave, and with it what the turn would open next: what the messages it rests on (or the closest) say, where that is short, and whether there is an
    earlier reading of them."""
    key = 'sources' if found.get('sources') else 'closest'
    ids = [s['id'] for s in found.get(key) or () if s.get('read') == 'read_thread']
    if not ids:
        return found
    there, room = readable(app, ids), WHOLE // len(ids)
    more = {i: {**({'words': ai_access.untrusted(r['body'].strip(), 'messages')} if 0 < len(r['body'].strip()) <= room else {}), **({'earlier': True} if earlier(app, i) else {})} for i, r in there.items()}
    out = {**found, key: [{**s, **more.get(s['id'], {})} if s.get('read') == 'read_thread' else s for s in found[key]]}
    return {**out, 'note': 'earlier: what it said before is there too, what_changed compares them.'} if any(s.get('earlier') for s in out[key]) else out


def now_text(marks):
    return ''.join(text for how, text in marks if how != '-').strip()


def differences(app, rows):
    """(the part's own keys, None), or (None, what is wrong)."""
    of = pair(app, [r.get('id') or r.get('from') for r in rows])
    if isinstance(of, str):
        return None, of
    found = compared(app, of)
    if not found:
        return None, 'nothing differs between them: say so in the answer' if found == [] else 'these texts are too long to compare'
    return {'of': [list(x) for x in of], 'rows': [{'ref': {'event': of[1][0]}} for _ in found[:CHANGES]]}, None


def difference_texts(app, part, own):
    """{n: its row}. own: in the owner's own app, with what was there before."""
    found = compared(app, part['of'])
    out = {}
    for r in part['rows']:
        marks = found[r['n'] - 1] if found and len(found) >= r['n'] else None
        if not marks:
            out[r['n']] = {'name': i18n.t('No longer there'), 'line': '', 'gone': True}
        elif own:
            out[r['n']] = {'name': '', 'line': '', 'marks': marks}
        else:
            out[r['n']] = {'name': now_text(marks) or i18n.t('Only taken out'), 'line': ''}
    return out


def of_text(app, part):
    """What is compared, under the title."""
    (a, _), (b, _) = part['of']
    with app.store.connect() as db:
        rows = {r['id']: dict(r) for r in db.execute('SELECT id,kind,title,occurred_at,metadata FROM events WHERE id IN (?,?) AND deleted=0', (a, b))}
        if a == b:
            seen = db.execute('SELECT seen_at FROM event_versions WHERE event_id=? AND version=?', (a, part['of'][0][1])).fetchone()
            at = dt.datetime.fromisoformat(seen[0].replace('Z', '+00:00')).astimezone(timeutil.local_tz()) if seen and seen[0] else None
            return i18n.t('Since {}', locale_prefs.day_text(at, weekday=False, year=at.year != timeutil.clock().year)) if at else ''
    return i18n.t('{} and {}', *(clamp((rows.get(i) or {}).get('title') or named(rows[i])['name'], 60) if i in rows else i18n.t('No longer there') for i in (a, b)))
