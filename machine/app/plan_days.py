"""The day an agreed plan (machine/meetings/chat_plans.py) is on, read by code from the messages that agreed it: a second reading beside
the model's, which takes "next week's Friday" for this Friday now and then. Where code can't read a day the model's stands;
where the two differ nothing counts.

The readings are days_ahead's: a date, a weekday, "tomorrow" and a named week, in the languages it knows. Added here: a weekday
alone may be today, "next Friday" may be the coming one or the one after, 14/3 is read both ways round, and "tomorrow" just after
midnight is the day that already began."""
import datetime as dt
import re

from machine import said_dates
from machine.app import days_ahead

_WEEKDAY = days_ahead.WEEKDAY.pattern.split('|(?:周')[0]
# "next Friday": which of two is anyone's guess
NEXT = re.compile(r'(?<!\w)(?:next|volgende|nächste[nrs]?|próxim[oa]|proxim[oa]|prossim[oa]|следующ\w+)\s+' + _WEEKDAY
                  + r'|' + _WEEKDAY + r'\s+(?:prochaine?|prossim[oa]|próxim[oa]|que\s+(?:viene|vem))(?!\w)', re.I)
SLASHED = re.compile(r'(?<![\d./-])(\d{1,2})(?:/(\d{1,2})(?![\d/])|\.(\d{1,2})\.(?!\d))')


def read(text, at):
    """The days a message sent at that moment (in the owner's zone) may mean; empty when code can't tell."""
    sent = at.date()
    found = set(days_ahead.about([(text, at, 0)], sent))
    if at.hour < days_ahead.NIGHT:
        found |= {sent + dt.timedelta(days=n - 1) for _, n in days_ahead.tomorrows(text)}
    for m in NEXT.finditer(text):
        day = said_dates.DAYS[next(g for g in m.groups() if g).lower()]
        coming = sent + dt.timedelta(days=(day - sent.weekday() - 1) % 7 + 1)
        found |= {coming, coming + dt.timedelta(days=7)}
    found |= {sent for d in found if (d - sent).days == 7 and not days_ahead.weeks_in(text, sent)}  # "Friday", said on a Friday
    for m in SLASHED.finditer(text):
        a, b = int(m[1]), int(m[2] or m[3])
        for day, month in ((a, b), (b, a)):
            for year in (sent.year, sent.year + 1):
                try:
                    on = dt.date(year, month, day)
                except ValueError:
                    continue
                if on >= sent:
                    found.add(on)
                    break
    return found


def fits(plan, chat):
    """The plan as code agrees with it, or None when the messages say another day. chat: as chat_plans.checked has it; read
    from the message with the yes back to the first that names a day."""
    at = next(n for n, m in enumerate(chat) if m['id'] == plan['event_id'])
    for m in reversed(chat[:at + 1]):
        if days := read(m['text'], m['at']):
            if dt.date.fromisoformat(plan['day']) not in days:
                return None
            break
    sent = {f"{m['at']:%H:%M}" for m in chat[:at + 1]}
    if plan['time'] in sent and not any(re.search(r'\d', m['text']) for m in chat[:at + 1]):
        return {**plan, 'time': None}  # nobody said a time: the moment the message was sent
    return plan
