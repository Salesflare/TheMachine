"""The owner's days ahead for the start of a run: what is in their calendars this week, in their own time, so a draft never
offers or accepts a time that is taken only because the run didn't look. A later day is still read with meeting_notes.

The same rules as the one-turn reply's day lookup (one_turn_lookup.lookup_day): only the owner's own calendars, only what
takes their time (calendar_busy), titles only of the to-do's own side and only those a connected AI may see there. Only
days known in full are listed. No table, no model."""
from __future__ import annotations

import datetime as dt
import json

import meeting_titles
from machine.meetings import calendar_busy

DAYS = 7
CHARS = 1500  # a very full week: fewer days, whole ones
TITLE = 50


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


def block(db, config, current, tz, ids=(), area=None):
    """The lines for the start message, or '' when nothing is planned or known. ids, area: the to-do's own side (lookup_side)."""
    first = dt.datetime.combine(current.astimezone(tz).date(), dt.time(), tz)
    starts = [dt.datetime.combine(first.date() + dt.timedelta(days=n), dt.time(), tz) for n in range(DAYS + 1)]
    known = 0
    while known < DAYS and not calendar_busy.read(db, config, max(starts[known], current), starts[known + 1], current)[1]:
        known += 1
    rows = [r for r in taken(db, config, current, starts[known]) if r[1] > current] if known else []
    if not rows:
        return ''
    titles = meeting_titles.shown(db, {r[2]: r[4] for r in rows if r[3] in ids}, area)
    lines, size = [], 0
    for day, after in zip(starts[:known], starts[1:]):
        parts = []
        for a, b in sorted({(max(a, day), min(b, after)) for a, b, *_ in rows if a < after and b > day}):
            names = [' '.join(str(titles.get(i) or 'taken (private)').split())[:TITLE] for x, y, i, _, _ in rows if (max(x, day), min(y, after)) == (a, b)]
            clock = lambda at: '24:00' if at == after else f'{at.astimezone(tz):%H:%M}'  # noqa: E731
            parts.append(('all day' if (a, b) == (day, after) else f'{clock(a)}-{clock(b)}') + ' ' + ' / '.join(dict.fromkeys(names)))
        line = f'- {day:%a %Y-%m-%d}: ' + ('; '.join(parts) or 'nothing')
        if lines and size + len(line) > CHARS:
            break
        lines.append(line)
        size += len(line)
    return (f'\n\nThe owner\'s calendar for these days, in their own time ({getattr(tz, "key", tz)}); what is not listed is free. For any other day read '
            'meeting_notes.\n' + meeting_titles.mark('\n'.join(lines)))
