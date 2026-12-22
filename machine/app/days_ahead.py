"""The owner's calendar on the days a to-do is about, for the start of a run, so a draft never offers or accepts a time that is
taken only because the run didn't look. One such line costs far less than the extra round a lookup takes. No day in the
messages: nothing is added, and meeting_notes is there as before.

The same rules as the one-turn reply's day lookup (one_turn_lookup.lookup_day): only the owner's own calendars, only what
takes their time (calendar_busy), titles only of the to-do's own side and only those a connected AI may see there. Only
days known in full are listed. No table, no model."""
from __future__ import annotations

import datetime as dt
import json
import re

import meeting_titles
from machine.engine import checks
from machine.meetings import calendar_busy

MOST = 4      # days; a message about more is about a period, for the run to look at
AHEAD = 60    # days
TITLE = 50
# whole names only: short forms are other words elsewhere (French "mon", "mar")
WEEKDAY = re.compile(r'(?<!\w)(' + '|'.join(d for d in checks.DAYS if len(d) > 4) + r')s?(?!\w)|(?:周|星期|礼拜)([一二三四五六日天])|([月火水木金土日])曜|([월화수목금토일])요일', re.I)
NUMBERED = re.compile(r',?\s+(?:the|de[nrm]?|le|el|il)?\s*(\d{1,2})(?!\d|[:.hu]\d)', re.I)  # "Friday the 18th"


def about(messages, today):
    """The days from today that messages, as [(words, the day each was sent)], name: a date, or a weekday counted from that day."""
    found = set()
    for words, sent in messages:
        dated = checks.dates(words, sent)
        found.update(on for _, on, _, _ in dated)
        with_date = [(at, at + len(said)) for at, _, _, said in dated]
        for m in WEEKDAY.finditer(words):
            if not any(a <= m.start() < b for a, b in with_date):
                day = checks.DAYS[m[1].lower()] if m[1] else checks.CJK_DAYS[(m[2] or m[3] or m[4]).replace('天', '日')]
                coming = [sent + dt.timedelta(days=(day - sent.weekday() - 1) % 7 + 1 + 7 * n) for n in range(5)]
                number = NUMBERED.match(words, m.end())
                found.add(next((d for d in coming if number and d.day == int(number[1])), coming[0]))
    days = sorted(d for d in found if today <= d <= today + dt.timedelta(days=AHEAD))
    return days if len(days) <= MOST else []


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


def block(db, config, current, tz, days, ids=(), area=None):
    """The lines for the start message, or '' when none of these days is known. ids, area: the to-do's own side (lookup_side)."""
    lines, midnight = [], lambda day: dt.datetime.combine(day, dt.time(), tz)
    for date in days:
        day, after = midnight(date), midnight(date + dt.timedelta(days=1))
        if calendar_busy.read(db, config, max(day, current), after, current)[1]:
            continue
        rows = taken(db, config, day, after)
        titles = meeting_titles.shown(db, {r[2]: r[4] for r in rows if r[3] in ids}, area)
        clock = lambda at, end=after: '24:00' if at == end else f'{at.astimezone(tz):%H:%M}'  # noqa: E731
        at = {}
        for a, b, i, _, _ in rows:
            at.setdefault((max(a, day), min(b, after)), []).append(' '.join(str(titles.get(i) or 'taken (private)').split())[:TITLE])
        parts = [('all day' if (a, b) == (day, after) else f'{clock(a)}-{clock(b)}') + ' ' + ' / '.join(dict.fromkeys(at[a, b])) for a, b in sorted(at)]
        lines.append(f'- {day:%a %Y-%m-%d}: ' + ('; '.join(parts) or 'nothing planned'))
    if not lines:
        return ''
    return (f'\n\nThe owner\'s calendar on the days this is about, in their own time ({getattr(tz, "key", tz)}), read already; any other day: '
            'meeting_notes.\n' + meeting_titles.mark('\n'.join(lines)))
