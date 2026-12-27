"""The owner's calendar on the days a to-do is about, for the start of a run, so a draft never offers or accepts a time that is
taken only because the run didn't look. One such line costs far less than the extra round a lookup takes. No day in the
messages: nothing is added, and meeting_notes is there as before. A week they name ("week 2", "next week") is its Monday to Friday.

The same rules as the one-turn reply's day lookup (one_turn_lookup.lookup_day): only the owner's own calendars, only what
takes their time (calendar_busy), titles only of the to-do's own side and only those a connected AI may see there. Only
days known in full are listed. With it, which day "tomorrow" was in a message that is no longer from today: runs count it
from today, whatever the rules say. No table, no model. On, unless `days_ahead` in config.json is false."""
from __future__ import annotations

import datetime as dt
import functools
import json
import re
import zoneinfo

from machine.briefings import titles as meeting_titles
from machine import said_dates
from machine.meetings import calendar_busy
from machine.text import mail_people, unquoted, without_forward

CONFIG = 'days_ahead'
CALENDAR = "The owner's calendar on the days this is about"  # how the block begins when a calendar was read; the lines before it are only dates
MOST = 4      # days; a message about more is about a period, for the run to look at
WEEKS = 2     # named weeks, five days each
AHEAD = 60    # days
TITLE = 50
# whole names only: short forms are other words elsewhere (French "mon", "mar")
WEEKDAY = re.compile(r'(?<!\w)(' + '|'.join(d for d in said_dates.DAYS if len(d) > 4) + r')s?(?!\w)|(?:周|星期|礼拜)([一二三四五六日天])|([月火水木金土日])曜|([월화수목금토일])요일', re.I)
NUMBERED = re.compile(r',?\s{1,3}(?:(?:the|de[nrm]?|le|el|il)\s{1,3})?(\d{1,2})(?!\d|[:.hu]\d|\s?(?:[hu]|uur|uhr|heures|ore|horas|[ap]\.?m|o.clock)\b)', re.I)  # "Friday the 18th", never the hour of "Friday 10 am"

# "week 2" is the calendar week in most of Europe; "next week 3 people come" is no week 3
WEEK = re.compile(r'(?<![\w-])(?:(?P<before>[^\W\d]+)\s{1,3})?(?:week|wk|kw|kalenderwoche|woche|semaine|semana|settimana|недел[яеюи])\.?\s{0,3}(?:(?:nr|no|n°|number|nummer)\.?\s{0,3})?(?P<n>\d{1,2})'
                  r'(?!\w|[.:,/–-]\d|\s{0,3}(?:%|x\b|times|keer|mal\b|fois|veces|volte|vezes))|第\s{0,3}(?P<n2>\d{1,2})\s{0,3}[周週]', re.I)
NOT_BEFORE = set('a an per each every this next last past coming one een elke iedere deze volgende vorige komende afgelopen pro eine einer jede jeder diese dieser nächste nächster letzte letzter kommende '
                 'cette chaque par une cada esta por una questa ogni каждую эту эта этой'.split())
NEXT_WEEK = re.compile(r'(?<!\w)(?:(?:next|volgende|nächste[rn]?|kommende[rn]?|prossima|próxima|proxima)\s+(?:week|woche|settimana|semana)|semaine\s+prochaine|settimana\s+prossima|'
                       r'semana\s+(?:que\s+(?:viene|vem)|próxima|proxima)|следующ(?:ая|ей|ую)\s+недел[яеюи])(?!\w)|下(?:个|個)?(?:周|週|星期|礼拜)|来週|다음\s?주', re.I)

NIGHT = 4  # o'clock: before it, "tomorrow" may be the day that already began
_AFTER = "day after tomorrow|overmorgen|übermorgen|après-demain|après demain|pasado mañana|dopodomani|depois de amanhã|послезавтра"
_NEXT = "tomorrow|morgen(?:vroeg|ochtend|voormiddag|middag|namiddag|avond)?|demain|mañana|domani|amanhã|завтра"
TOMORROW = re.compile(rf'(?<![\w-])(?:(?P<two>{_AFTER})|(?P<one>{_NEXT}))(?![\w-])|(?P<two2>后天|後天|明後日|모레)|(?P<one2>明天|明日|내일)', re.I)
# where the same word is "morning", or can't be told from it: the Dutch and German one, and the Spanish one
MORNING = {'morgen': re.compile(r"(?:^\W*|(?<!\w)(?:goede|goeie|guten?|de|den|het|een|elke|iedere|deze|die|am|jeden|diesen|dieser|eines|heute|gestern|vorige|gisteren|"
                                + '|'.join(d for d in said_dates.DAYS if len(d) > 4) + r')\s+)$', re.I),
           'mañana': re.compile(r'(?<!\w)(?:la|una|esta|cada|toda|media|buena)\s+$', re.I)}

# a time with one of these right behind it
ZONE_CODES = {'ET': 'America/New_York', 'EST': 'America/New_York', 'EDT': 'America/New_York', 'PT': 'America/Los_Angeles', 'PST': 'America/Los_Angeles',
              'PDT': 'America/Los_Angeles', 'GMT': 'UTC', 'UTC': 'UTC', 'CET': 'Europe/Brussels', 'CEST': 'Europe/Brussels', 'JST': 'Asia/Tokyo'}
UNCLEAR_CODES = 'CST|CDT|CT|MST|MDT|MT|IST|BST|WET|WEST|EET|EEST|MSK|SGT|HKT|AEST|AEDT|ACST|AWST|NZST|NZDT'  # mean several zones, or one that isn't here: known to be a zone, not which
_OFFSET = r'\s?(?:\+\s?|[−–-])\d'  # "UTC+2", "GMT -3"; with a space on both sides it is a span ("10:00 GMT - 11:00 GMT")
STRICT = {'EST': -5, 'EDT': -4, 'PST': -8, 'PDT': -7, 'CET': 1, 'CEST': 2}  # hours from UTC; "CEST" in December is meant either way
ZONE_CODE = re.compile(r'\d\s{0,3}(?:[ap]\.?m\.?)?\s{0,3}\(?(' + '|'.join(ZONE_CODES) + '|' + UNCLEAR_CODES + r')\b(?!' + _OFFSET + ')')
OFFSET = re.compile(r'\b(?P<code>UTC|GMT|' + '|'.join(c for c in ZONE_CODES if c not in ('UTC', 'GMT')) + '|' + UNCLEAR_CODES + r')(?=' + _OFFSET + r')\s?(?P<sign>[+−–-])\s?(?P<h>\d+?)(?:(?P<sep>[:.]?)(?P<m>\d\d))?(?!\d)'
                    r'|(?<=\d:\d\d)\s?(?P<z>Z)\b|(?<=\d:\d\d)\s?(?P<sign2>\+)(?P<h2>\d\d):(?P<m2>\d\d)(?!\d)')  # and "15:00Z", "15:00+02:00"
NOT_CITIES = {'Male', 'Easter', 'Midway', 'Wake', 'Christmas', 'Reunion', 'Troll', 'North', 'South', 'West', 'Victoria', 'Center', 'Knox', 'Nelson', 'Faith'}
SENTENCES = re.compile(r'(?<=[a-zà-ÿ)][.!?])\s+|\n+')
ENDS = re.compile(r'[.!?](?=\s)|[。！？\n]')  # and after a time ("at 14:00. See you")
# large cities the time zone database has no name for, and what other languages call those on another clock than most of Europe's
MORE_CITIES = {'America/New_York': 'Boston, Atlanta, Miami, Washington DC, Philadelphia, Nueva York, Nova York, Nova Iorque', 'America/Chicago': 'Dallas, Houston', 'America/Toronto': 'Montréal, Ottawa',
               'America/Los_Angeles': 'San Francisco, Seattle, San Diego, Las Vegas', 'America/Mexico_City': 'Ciudad de México, Mexico-Stad, Mexiko-Stadt', 'America/Sao_Paulo': 'São Paulo, Rio de Janeiro',
               'Europe/London': 'Londen, Londres, Londra, Londyn, Edinburgh, Manchester', 'Europe/Dublin': 'Dublín, Dublino', 'Europe/Lisbon': 'Lisboa, Lissabon, Lisbonne, Lisbona, Lizbona, Porto',
               'Europe/Athens': 'Athene, Athen, Athènes, Atenas, Atene, Ateny', 'Europe/Istanbul': 'Estambul, Stambuł', 'Europe/Bucharest': 'Boekarest, Bukarest, Bucarest', 'Europe/Kyiv': 'Kiev, Kiew',
               'Asia/Kolkata': 'Bangalore, Bengaluru, Mumbai, New Delhi, Chennai', 'Asia/Shanghai': 'Beijing, Peking, Shenzhen', 'Asia/Tokyo': 'Tokio, Osaka', 'Asia/Singapore': 'Singapur, Singapour, Singapura',
               'Asia/Jerusalem': 'Tel Aviv', 'Asia/Dubai': 'Dubái, Dubaï, Abu Dhabi', 'Africa/Johannesburg': 'Cape Town, Kaapstad, Kapstadt', 'Asia/Seoul': 'Seúl, Séoul'}


@functools.lru_cache(1)
def _cities():
    """(pattern, {name: zone}): the cities the time zone database itself is named after, as English writes them."""
    names = {z.rsplit('/', 1)[1].replace('_', ' '): z for z in sorted(zoneinfo.available_timezones())
             if z.split('/')[0] in ('Africa', 'America', 'Asia', 'Atlantic', 'Australia', 'Europe', 'Indian', 'Pacific')}
    names = {n: z for n, z in names.items() if n not in NOT_CITIES and len(n) > 3 and not n.isupper()} | {n: z for z, all_names in MORE_CITIES.items() for n in all_names.split(', ')}
    return re.compile(r'(?<![\w-])(' + '|'.join(sorted(map(re.escape, names), key=len, reverse=True)) + r')(?=er\b|(?![\w-]))'), names


def offset(m):
    """The zone an OFFSET match says, or None where it can't be told: more than any zone has, not on UTC or GMT, or maybe the end of a span ("10:00 UTC-11:00")."""
    if m['z']:
        return dt.timezone.utc
    h, minutes, minus = m['h'] or m['h2'], m['m'] or m['m2'] or '00', m['sign'] and m['sign'] != '+'
    if m['m'] and not m['sep'] and len(h) == 1:  # "UTC+530": which digits are the hours is a guess
        return None
    away = dt.timedelta(hours=int(h), minutes=int(minutes)) if len(h) <= 2 else None
    if away is None or m['code'] not in (None, 'UTC', 'GMT') or minutes not in ('00', '15', '30', '45') or away > dt.timedelta(hours=12 if minus else 14) or minus and m['m'] and h[0] != '0':
        return None
    return dt.timezone(-away if minus else away)


def zone_named(words, moment):
    """(name, zone) of the one place, code or offset in a message whose clock differs from the owner's at that moment, None without
    one, (None, None) with several or where the zone it names can't be told."""
    pattern, names = _cities()
    found = {m[1]: names[m[1]] for m in pattern.finditer(words)} | {m[1]: ZONE_CODES.get(m[1]) for m in ZONE_CODE.finditer(words)}
    found = {name: zone and zoneinfo.ZoneInfo(zone) for name, zone in found.items()} | {m[0].strip(): offset(m) for m in OFFSET.finditer(words)}
    if None in found.values() or any(dt.timedelta(hours=STRICT[n]) != moment.replace(tzinfo=found[n]).utcoffset() for n in STRICT.keys() & found.keys()):
        return None, None
    apart = {}
    for name, zone in found.items():
        if moment.replace(tzinfo=zone).utcoffset() != moment.utcoffset():
            apart.setdefault(moment.replace(tzinfo=zone).utcoffset(), (name, zone))
    return next(iter(apart.values())) if len(apart) == 1 else (None, None) if apart else None


def tomorrows(words):
    """[(the word, 1 or 2 days on)] in a message, each once; one that may mean "morning" is left out."""
    out = {}
    for m in TOMORROW.finditer(words):
        doubt = MORNING.get(m[0].lower())
        if not (doubt and doubt.search(words[:m.start()])):
            out.setdefault(m[0].lower(), (m[0], 2 if m['two'] or m['two2'] else 1))
    return list(out.values())


def weeks_in(words, sent):
    """[(where it stands, its Monday, the words)] of the weeks a text names, counted from the day it was sent."""
    out, this = [], sent - dt.timedelta(days=sent.weekday())
    for m in WEEK.finditer(words):
        number = int(m['n'] or m['n2'])
        if not 1 <= number <= 53 or (m['before'] or '').lower() in NOT_BEFORE:
            continue
        for year in (this.isocalendar()[0], this.isocalendar()[0] + 1):  # the first one that isn't over
            try:
                monday = dt.date.fromisocalendar(year, number, 1)
            except ValueError:  # a year without a week 53
                continue
            if monday >= this:
                out.append((m.start(), monday, m[0][len(m['before'] or ''):].strip()))
                break
    out += [(m.start(), this + dt.timedelta(days=7), m[0]) for m in NEXT_WEEK.finditer(words)]
    return sorted(out)


def weeks(messages, today):
    """{Monday: (the words, that message's id, when it was sent)} of the weeks messages name that aren't over, or {} for more than WEEKS."""
    out = {}
    for words, at, i in messages:
        for _, monday, said in weeks_in(words, at.date()):
            if today <= monday + dt.timedelta(days=4) and monday <= today + dt.timedelta(days=AHEAD):
                out.setdefault(monday, (said, i, at))
    return dict(sorted(out.items())) if len(out) <= WEEKS else {}


def about(messages, today):
    """The days from today that messages, as [(words, when each was sent, its id)], name: a date, or a weekday or "tomorrow"
    counted from the day it was sent. A weekday in a sentence that names one week is that week's."""
    found = set()
    for words, at, _ in messages:
        sent = at.date()
        found.update(sent + dt.timedelta(days=n) for _, n in tomorrows(words) if at.hour >= NIGHT)
        dated = said_dates.dates(words, sent)
        found.update(on for _, on, _, _ in dated)
        with_date = [(at, at + len(said)) for at, _, _, said in dated]
        ends, named = [m.end() for m in ENDS.finditer(words)], weeks_in(words, sent)
        sentence = lambda where: sum(end <= where for end in ends)  # noqa: E731
        for m in WEEKDAY.finditer(words):
            if not any(a <= m.start() < b for a, b in with_date):
                day = said_dates.DAYS[m[1].lower()] if m[1] else said_dates.CJK_DAYS[(m[2] or m[3] or m[4]).replace('天', '日')]
                coming = [sent + dt.timedelta(days=(day - sent.weekday() - 1) % 7 + 1 + 7 * n) for n in range(5)]
                number = NUMBERED.match(words, m.end())
                there = {monday for where, monday, _ in named if sentence(where) == sentence(m.start())}
                usual = next(iter(there)) + dt.timedelta(days=day) if len(there) == 1 else coming[0]
                found.add(next((d for d in coming if number and d.day == int(number[1])), usual))
    days = sorted(d for d in found if today <= d <= today + dt.timedelta(days=AHEAD))
    return days if len(days) <= MOST else []


def times_named(messages, today):
    """{day: {a time of day its messages name for it: (its sentence, that message)}}: of a message about one day all its times, else a sentence's about one day."""
    out = {}
    for words, at, i in messages:
        whole = about([(words, at, i)], today)
        for part in SENTENCES.split(words):
            days = whole if len(whole) == 1 else about([(part, at, i)], today)
            if len(days) == 1:
                out.setdefault(days[0], {}).update({t: (part, words) for t, _ in said_dates.clocks(OFFSET.sub(' ', part))})  # an offset's own digits ("+5:30") are no time
    return {day: dict(sorted(found.items())) for day, found in out.items()}


def meant(messages, today):
    """The line that says which day "tomorrow" is in messages from before today, or ''."""
    lines = []
    for words, at, i in messages:
        if at.date() < today and at.hour >= NIGHT:
            for said, n in tomorrows(words):
                day = at.date() + dt.timedelta(days=n)
                lines.append(f'"{said}" in event {i} (sent {at:%a %Y-%m-%d}) is {day:%a %Y-%m-%d}, ' + ('today' if day == today else 'already past' if day < today else 'still to come'))
    return '\n\nCounted from the day it was sent: ' + '; '.join(lines[-MOST:]) + '.' if lines else ''


def which(named):
    """The line that says which dates a named week has (weeks), or ''."""
    said = [f'"{words}" in event {i} (sent {at:%a %Y-%m-%d}) is {monday:%a %Y-%m-%d} to {monday + dt.timedelta(days=6):%a %Y-%m-%d}' for monday, (words, i, at) in named.items()]
    return '\n\nWeeks by the calendar (Monday first): ' + '; '.join(said) + '.' if said else ''


def sent_words(db, ids, tz):
    """[(what its sender wrote, when in the owner's time, its id)]: without what a mail quotes or sends on, where the days count from another date."""
    out = []
    for r in db.execute('SELECT id,kind,title,body,metadata,occurred_at FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at,id', (json.dumps(ids),)):
        at = calendar_busy.moment(r['occurred_at'])
        if at and r['kind'] != 'calendar.event':
            meta = json.loads(r['metadata'] or '{}')
            out.append((without_forward(unquoted(r['body'], r['title'] or '', mail_people(meta))), at.astimezone(tz), r['id']))
    return out


def lines(app, shown, side, current, tz):
    """Both for a run's start, from the messages it is shown (event ids), or ''. side: lookup_side."""
    if app.config.get(CONFIG, True) is not True or not shown:
        return ''
    with app.store.connect() as db:
        messages, today = sent_words(db, shown, tz), current.astimezone(tz).date()
        named = weeks(messages, today)
        days = {monday + dt.timedelta(days=n) for monday in named for n in range(5)}
        days = sorted({d for d in days if d >= today} | set(about(messages, today)))
        return meant(messages, today) + which(named) + block(db, app.config, current, tz, days, side, times_named(messages, today))


def taken(db, config, start, end):
    """[(from, until, event id, account id, title)] of what takes the owner's time between two moments, by its start."""
    out = []
    for r in db.execute("SELECT id,account_id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 "
                        'AND +account_id IN (SELECT value FROM json_each(?)) AND occurred_at<? AND occurred_at>=? '
                        "AND CAST(json_extract(metadata,'$.end_at') AS TEXT)>? ORDER BY occurred_at,id",
                        (json.dumps(calendar_busy.calendars(config)), *(at.astimezone(dt.timezone.utc).isoformat()
                                                                       for at in (end, start - calendar_busy.LONGEST, start)))):
        meta = json.loads(r['metadata'] or '{}')
        a, b = calendar_busy.moment(r['occurred_at']), calendar_busy.moment(meta.get('end_at'))
        if a and b and a < b and calendar_busy.mine(meta) and calendar_busy.blocks(meta):
            out.append((a, b, r['id'], r['account_id'], r['title']))
    return out


def block(db, config, current, tz, days, side=None, asked=None):
    """The lines for the start message, or '' when none of these days is known. side: the to-do's own (lookup_side). asked:
    {day: times} the messages name (times_named): whether each is taken is worked out here, since runs get that wrong."""
    until = lambda moment, at, clock: (f'taken until {clock(max(b for a, b in at if a <= moment < b))}' if any(a <= moment < b for a, b in at) else  # noqa: E731
                                       'open' + (f' until {clock(min(a for a, _ in at if a > moment))}' if any(a > moment for a, _ in at) else ''))
    lines, midnight = [], lambda day: dt.datetime.combine(day, dt.time(), tz)
    for date in days:
        day, after = midnight(date), midnight(date + dt.timedelta(days=1))
        if calendar_busy.read(db, config, max(day, current), after, current)[1]:
            continue
        rows = taken(db, config, day, after)
        titles = meeting_titles.on_side(db, {r[2]: (r[3], r[4]) for r in rows}, side)
        clock = lambda at, end=after: '24:00' if at == end else f'{at.astimezone(tz):%H:%M}'  # noqa: E731
        at = {}
        for a, b, i, _, _ in rows:
            at.setdefault((max(a, day), min(b, after)), []).append(' '.join(titles[i].split())[:TITLE])
        parts = [('all day' if (a, b) == (day, after) else f'{clock(a)}-{clock(b)}') + ' ' + ' / '.join(dict.fromkeys(at[a, b])) for a, b in sorted(at)]
        named = (asked or {}).get(date, {})
        if not at and not named and date == current.astimezone(tz).date():
            continue  # an empty today says nothing a draft needs, and runs told it to the other person
        for said in list(named)[:MOST]:
            moment = dt.datetime.combine(date, said, tz)
            sentence, message = named[said]
            there = zone_named(sentence, moment)
            if there or zone_named(message, moment):  # runs forget to count, or take it for the owner's; a place further off can be just a signature
                if there and there[0]:
                    here = moment.replace(tzinfo=there[1]).astimezone(tz)
                    parts.append(f'{said:%H:%M}, if that is {there[0]} time, is {here:%H:%M} for the owner' + (f' on {here:%a %Y-%m-%d}' if here.date() != date else ', ' + until(here, at, clock)))
                continue
            in_it = [b for a, b in at if a <= moment < b]
            if len(named) == 1 and at:
                parts.append(f'so {said:%H:%M} is ' + until(moment, at, clock))
            elif in_it and moment not in {a for a, _ in at}:  # one of several can be where a span ends: only what is true either way
                parts.append(f'so {said:%H:%M} is taken until {clock(max(in_it))}')
        lines.append(f'- {day:%a %Y-%m-%d}: ' + '; '.join(([] if at else ['nothing planned']) + parts))
    if not lines:
        return ''
    return (f'\n\n{CALENDAR}, in their own time ({getattr(tz, "key", tz)}), read already; any other day: '
            'meeting_notes.\n' + meeting_titles.mark('\n'.join(lines)))
