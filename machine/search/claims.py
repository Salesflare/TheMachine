"""Whether an answer says only what it was given (machine/search/loop.py). By code, sentence by sentence: every name, day, number and link
in it stands in the lines it cites, and who is said to be at a meeting is on its invitation. A sentence that doesn't pass is left out: an
answer that lacks something is better than one that places somebody where they weren't.

No words of any language are read: names are compared as written, days and numbers by their digits."""
import datetime as dt
import re

from machine.message_seal import folded

NUMBER = re.compile(r'\d+(?:[.,:]\d+)*')
LINK = re.compile(r'https?://[^\s<>)\]]+|\bwww\.[^\s<>)\]]+')
WORD = re.compile(r'[^\W\d_]+')
NEAR = 21  # days: "Thursday" in a message is this close to when it was sent; further off, the day's number has to be there


def _words(text):
    return set(WORD.findall(folded(str(text or ''))))


def _numbers(text):
    """Each number by its digits: "4.500,00", "4500" and "4,500" are one, and "09:40" also is 9 and 40."""
    out = set()
    for m in NUMBER.findall(str(text or '')):
        parts = re.split(r'[.,:]', m)
        whole = parts[:-1] if len(parts) > 1 and re.search(r'[.,]\d\d$', m) and set(parts[-1]) == {'0'} else parts
        out |= {''.join(whole).lstrip('0') or '0', ''.join(parts).lstrip('0') or '0', *(p.lstrip('0') or '0' for p in parts)}
    return out


def guests_of(meta, declined=False):
    """Who is invited to a meeting and didn't say no; declined: those who did. Never a room."""
    return [a for a in meta.get('attendees') or () if isinstance(a, dict) and not a.get('resource') and (a.get('responseStatus') == 'declined') is declined]


def source(row, line=''):
    """What a message can hold an answer to: {'text', 'dates', 'guests'} (guests: who is invited and didn't say no, None when it is no meeting)."""
    meta = row['metadata'] if isinstance(row.get('metadata'), dict) else {}
    guests = [a for a in meta.get('attendees') or () if isinstance(a, dict)]
    who = [str(meta.get(k) or '') for k in ('sender_display', 'from', 'to', 'cc', 'sender_name', 'chat_name', 'channel_name', 'location')]
    who += [f"{a.get('displayName') or ''} {a.get('email') or ''}" for a in guests]
    times = [v.get('dateTime') or v.get('date') if isinstance(v, dict) else v for v in (meta.get('start'), meta.get('end'), meta.get('end_at'), row.get('occurred_at'))]
    return {'text': '\n'.join([line, str(row.get('title') or ''), str(row.get('body') or ''), *who, *(str(t or '')[:16] for t in times)]),
            'dates': {d for t in times if (d := _date(t))},
            'guests': [str(a.get('displayName') or a.get('email') or '') for a in guests_of(meta)] if row.get('kind') == 'calendar.event' else None}


def _date(value):
    try:
        return dt.date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def named(name, texts, records):
    """Whether a name stands in these texts: in full, or as they call that person there (a part of the name) when a record here has it in full."""
    asked, there = _words(name), set().union(*map(_words, texts)) if texts else set()
    if not asked or asked <= there or any(folded(name) in folded(t) for t in texts):  # as it stands too: not every script has spaces
        return True
    return any(asked <= _words(r) for r in records) and bool(asked & there)


def day_fits(day, texts, dates):
    """Whether a day can come from these lines: one of their own dates, its number in the text, or close after one was sent."""
    if day in dates or any(0 <= (day - d).days <= NEAR or 0 <= (d - day).days <= 7 for d in dates):
        return True
    return str(day.day) in set().union(set(), *map(_numbers, texts))


def wrong(sentence, given, known, records, question=''):
    """Why a sentence can't stand, or None. sentence: {'text', 'from', 'names', 'days', 'meeting', 'there'}. given: {id: {'text', 'dates',
    'guests'}} of every line it was given. known: the names in those lines. records: the names of the records looked at."""
    cited = [given[i] for i in sentence['from'] if i in given]
    if not cited:
        return 'source'
    texts = [c['text'] for c in cited]
    said = sentence['text']
    plain = folded(said)
    seen = [n for n in known if len(n) > 3 and ' ' in n and folded(n) in plain]
    for name in dict.fromkeys([*sentence.get('names', ()), *seen]):
        if not named(name, [*texts, question], records):
            return 'name'
    days = [d for v in sentence.get('days', ()) if (d := _date(v))]
    dates = {d for c in cited for d in c['dates']}
    if not all(day_fits(d, texts, dates) for d in days):
        return 'day'
    if any(link not in ' '.join([*texts, question]) for link in LINK.findall(said)):
        return 'link'
    have = set().union(_numbers(question), *map(_numbers, texts), {str(x) for d in (*dates, *days) for x in (d.day, d.month, d.year)}, map(str, range(1, len(cited) + 1)))
    for m in NUMBER.findall(LINK.sub('', said)):
        if m.strip('0.,:') and re.sub(r'\D', '', m).lstrip('0') not in have and not {p.lstrip('0') or '0' for p in re.split(r'[.,:]', m)} <= have:
            return 'number'
    if sentence.get('there'):
        guests = (given.get(sentence.get('meeting')) or {}).get('guests')
        if guests is None or not all(any(_words(n) <= _words(g) or _words(g) <= _words(n) for g in guests) for n in sentence['there']):
            return 'meeting'
    return None
