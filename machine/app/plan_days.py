"""The day an agreed plan (machine/meetings/chat_plans.py) is on, read a second time by code from the messages that agreed it.

The model's day stands unless the words surely say another one (surely): a date with its month, or a weekday in a sentence with a
time. People name days in more ways than code can read ("tuesday week", "martes en ocho", "fri"), so what it can't read, and what it
reads as only likely, never stops a plan. evals/chat-plans has what a stricter reading cost: 7 of 41 plans it had never seen.

Only the two messages the model itself quotes count (the day asked, the yes): an earlier day in the chat may have been turned down in
words code can't read. A weekday alone rules out only the other weekdays, not another week."""
import contextlib
import datetime as dt
import re

from machine import said_dates
from machine.app import days_ahead

SLASHED = re.compile(r'(?<![\d./-])(\d{1,2})(?:/(\d{1,2})(?![\d/])|\.(\d{1,2})\.(?!\d))')  # 14/3, read both ways round
CLOCK = re.compile(r'\d{1,2}\s?[点點時时시]|(?<!\w)(?:at|om|um|à|às|as|a las|alle|в)\s\d{1,2}(?!\d|[/.]\d)', re.I)  # what said_dates.clocks leaves out
SENTENCES = re.compile(r'(?<=[^\W\d][.!?])\s+|[。！？\n]+')


def _slashed(text, sent):
    """The days numbers alone may mean, or none when one of them can't be a date (a half, 24/7)."""
    found = set()
    for m in SLASHED.finditer(text):
        a, b = int(m[1]), int(m[2] or m[3])
        read = set()
        for day, month in ((a, b), (b, a)):
            for year in (sent.year, sent.year + 1):
                with contextlib.suppress(ValueError):
                    if (on := dt.date(year, month, day)) >= sent:
                        read.add(on)
                        break
        if not read:
            return set()
        found |= read
    return found


def weekdays(text):
    return {said_dates.DAYS[m[1].lower()] if m[1] else said_dates.CJK_DAYS[(m[2] or m[3] or m[4]).replace('天', '日')] for m in days_ahead.WEEKDAY.finditer(text)}


def names(text, sent, day):
    """Whether a text sent that day names this day: 2 by its date or weekday, 1 when it only says a time, else 0."""
    if any(on == day for _, on, _, _ in said_dates.dates(text, sent)) or day in _slashed(text, sent) or day.weekday() in weekdays(text):
        return 2
    return int(bool(said_dates.clocks(text) or CLOCK.search(text)))


def surely(text, at):
    """What a sentence sent at that moment (in the owner's zone) surely says, as (days, weekdays): the plan's day must be one of
    the days, or fall on one of the weekdays. Both empty when code can't be sure."""
    sent = at.date()
    dated = said_dates.dates(text, sent)
    if days := {on for _, on, _, _ in dated} | _slashed(text, sent):
        return ({on for on in days if on >= sent}, set()) if any(on >= sent for on in days) else (set(), set())  # one that is past isn't the plan's
    if not (said_dates.clocks(text) or CLOCK.search(text)):
        return set(), set()
    said = weekdays(text)
    weeks = {monday for _, monday, _ in days_ahead.weeks_in(text, sent)}
    if len(weeks) == 1 and said and sent.weekday() < 5:  # at a weekend, "next week" may be either
        return {next(iter(weeks)) + dt.timedelta(days=n) for n in said}, set()
    return set(), said


def fits(plan, chat):
    """The plan, or None when what the model quotes surely says another day. chat: as chat_plans.checked has it."""
    at = next(n for n, m in enumerate(chat) if m['id'] == plan['event_id'])
    day = dt.date.fromisoformat(plan['day'])
    quoted = [(part, m['at']) for m in chat[:at + 1] if m['id'] in (plan['event_id'], plan.get('asked_id')) for part in SENTENCES.split(m['text'])]
    said = [x for part, when in quoted if any(x := surely(part, when))]
    if said and not any(day in days or day.weekday() in weekdays for days, weekdays in said):
        return None
    sent = {f"{m['at']:%H:%M}" for m in chat[:at + 1]}
    if plan['time'] in sent and not any(re.search(r'\d', m['text']) for m in chat[:at + 1]):
        return {**plan, 'time': None}  # nobody said a time: the moment the message was sent
    return plan
