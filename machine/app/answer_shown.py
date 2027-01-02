"""The parts of an answer in Chat that are looked at (machine/app/answer_parts.py, flag `answer_parts`): a chart, messages with the words that
count marked, and what changed in a text. The model only says which messages, which words and which amounts; code checks that they are really there,
and reads and compares the texts again each time they are shown.

What a text said before it was changed shows in the owner's own app only. It goes to no model and to no other app (machine/store/event_versions.py):
there, and in Telegram and Slack, a change has only what it says now."""
import collections
import datetime as dt
import difflib
import json
import re

import i18n
import timeutil
from machine import ai_access, locale_prefs, names, owner_tools
from machine.store import event_versions, message_view
from machine.text import clamp

POINTS = (3, 24)
QUOTE = 200
LAST = (3, 6, 12)     # of a chart's months, the periods to choose from
DATES = {'year': r'(?:19|20)\d\d', 'month': r'\d{4}-\d\d', 'day': r'\d{4}-\d\d-\d\d'}
BESIDE = 90          # characters shown on each side of what is marked or changed
COMPARED = 400_000   # pairs of words (or lines) of one comparison, which takes the square of them
CHANGES = 50
WORD = re.compile(r'\s+|[^\W_]+|[\W_]', re.UNICODE)
SIGN = re.compile(r'^\s*[-−–]|[-−–]\s*(?=\d)|^\(')
WHAT_CHANGED = {'name': 'what_changed', 'description': 'What changed in a document, note or message, or between two (the older first).',
                'inputSchema': {'type': 'object', 'properties': {'ids': {'type': 'array', 'items': {'type': 'integer'}}}, 'required': ['ids']}}


# ---------------------------------------------------------------- a chart
def amount(text):
    """(the number in a cell, its unit), or None when it isn't one amount."""
    found = re.findall(r"\d+(?:[.,'’\u00a0\u202f ]\d{3})*(?:[.,]\d+)?", text)
    if len(found) != 1:
        return None
    flat = re.sub(r"['’\u00a0\u202f ]", '', found[0])
    if re.fullmatch(r'\d{1,3}(?:[.,]\d{3})+', flat):
        flat = re.sub(r'[.,]', '', flat)
    elif ',' in flat and '.' in flat:
        flat = flat.replace(',', '') if flat.rfind('.') > flat.rfind(',') else flat.replace('.', '').replace(',', '.')
    else:
        flat = flat.replace(',', '.')
    try:
        value = float(flat)
    except ValueError:
        return None
    return (-value if SIGN.search(text) else value), re.sub(r'[\s()\-−–+.]', '', text.replace(found[0], '', 1)).casefold()


def chart(rows):
    """Why these rows, checked as a table's, are no chart, or None."""
    if not POINTS[0] <= len(rows) <= POINTS[1]:
        return f'a chart has {POINTS[0]} to {POINTS[1]} amounts: say fewer in the answer'
    said = [amount(r['cells'][1]) for r in rows]
    if None in said:
        return f'"{rows[said.index(None)]["cells"][1]}" is not one amount'
    if len({unit for _, unit in said}) > 1:
        return 'the amounts of a chart all have the same unit'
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


def dated(rows):
    """(the rows, oldest first, what one of them stands for): 'year', 'month', 'week' or 'day' when each is called by its date, else as they are."""
    texts = [r['cells'][0] for r in rows]
    unit = next((unit for unit, shape in DATES.items() if all(re.fullmatch(shape, t) for t in texts)), None)
    try:
        days = [day_of(t) for t in texts]
    except ValueError:
        unit = None
    if not unit or len(set(texts)) < len(texts):
        return rows, None
    days.sort()
    if unit == 'day' and all((b - a).days % 7 == 0 for a, b in zip(days, days[1:])):
        unit = 'week'
    return sorted(rows, key=lambda r: r['cells'][0]), unit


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
        r['value'] = amount(r['cells'][0])[0]
        if any(abs(abs(r['value']) - x) < .005 for x in said):
            r['said'] = True
        if years(part) and (year := day_of(dates[r['n']]).year) != was:
            r['year'] = was = year
    total, show = len(part['rows']), part['show']
    if not part.get('unit') or total <= LAST[0]:
        return {'years': years(part)}
    words = {'year': (i18n.t('{} years', total), lambda n: i18n.t('Last {} years', n)), 'month': (i18n.t('{} months', total), lambda n: i18n.t('Last {} months', n)),
             'week': (i18n.t('{} weeks', total), lambda n: i18n.t('Last {} weeks', n)), 'day': (i18n.t('{} days', total), lambda n: i18n.t('Last {} days', n))}[part['unit']]
    spans = [[total - n + 1, words[1](n)] for n in LAST if n < total] + [[1, words[0]]]
    now = show[0] if show == list(range(show[0], total + 1)) and show[0] in [n for n, _ in spans] else 0
    if not now:
        spans.insert(0, [0, i18n.t('{} to {}', rows[0]['name'], rows[-1]['name'])])
    return {'years': years(part), 'spans': spans, 'span': now, 'last': total}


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
    return [line for raw in (text or '').splitlines() if (line := ' '.join(raw.split()))]


def matched(a, b):
    """The steps from a to b (difflib's opcodes), or None when comparing them would take too long."""
    if sum(n * b.count(x) for x, n in collections.Counter(a).items()) > COMPARED:
        return None
    return difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()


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
        pairs = zip(a[i:j], b[k:m]) if j - i == m - k else [('\n'.join(a[i:j]), '\n'.join(b[k:m]))]
        out += [short(words(x, y)) for x, y in pairs if x != y]
    return out


def what_changed(app, args):
    """The tool: how many changes there are, and the lines as they are now. What was there before is for the owner's eyes only."""
    ids = args.get('ids') if isinstance(args.get('ids'), list) else []
    of = pair(app, ids)
    if isinstance(of, str):
        return {'error': of}
    found = compared(app, of)
    if found is None:
        return {'error': 'These texts are too long to compare, or one is gone.'}
    return {'changes': len(found), 'now': [ai_access.untrusted(clamp(now_text(x) or '(only taken out)', 400), 'messages') for x in found[:20]],
            'note': 'What it said before shows to them in the part. You don\'t have it, so never say what it was.' if of[0][0] == of[1][0] else None}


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
