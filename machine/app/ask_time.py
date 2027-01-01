"""The time of a question as a preference (`search_time`; machine/app/search_ask.py), not only as a wall around some days.

- Around a day: "for Christmas" or "for her birthday" names no days, and the message is of the weeks before it. The first turn says which day
  it is (it knows every feast in every language, so there is no list here), or that it is the person's birthday, which the Graph may have.
  What was said at most length in the chats of those weeks goes in too, for a question about no one (`telling`).
- About a day: what is planned for Saturday was sent before it. A message that names the day itself counts as of it (`naming`), in any of The
  Machine's languages (machine/said_dates.py).
- Another time: with some days asked, the few best on the subject from outside them still go in, marked, so a strong match is never lost to a
  wrong guess of the days (search_ask.py)."""
import datetime as dt
import json
import re

from machine import message_seal
import timeutil
from machine import feature_flags, said_dates
from machine.app import ask_people
from machine.graph import core as graph
from machine.search import ask as search_ask, embeddings

FLAG = 'search_time'
BEFORE, AFTER = 21, 2   # days around a feast or birthday that a message about it is mostly from
AHEAD = 60              # days: a birthday this soon is as likely the one meant as the last one
NAMED_DAYS = 3          # most days a question may ask for, for messages that name them to be looked for
NAMED = 6               # of those, at most
YEAR, NAMES_IT = 12, 700  # months a question may ask for, and how much of a message is looked at, for the ones that are about those months but came later
OUTSIDE = 3             # and of the best from another time
LOOKED, TOLD = 1000, 10  # of those weeks' chat messages, the newest whose length is compared, and the longest that go in
# The newest by the index alone, and only those are read: the rows of those weeks are many, and slow from a disk
TELLING = ('SELECT e.id FROM (SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND occurred_at>=:since AND occurred_at<:until '
           'ORDER BY occurred_at DESC LIMIT :looked) n CROSS JOIN events e ON e.id=n.id WHERE e.deleted=0 AND e.kind IN (SELECT value FROM json_each(:kinds)) '
           'ORDER BY length(e.body) DESC LIMIT :limit')
MONTHS = [[name for name, n in said_dates.MONTHS.items() if n == month] for month in range(1, 13)]


def on(config):
    return feature_flags.on(config, FLAG)


def when(day, today):
    """That day, or the same one a year before while its weeks haven't begun: nothing of them can have been said yet ("what did he want for
    Christmas", asked in November)."""
    if day - dt.timedelta(days=BEFORE) <= today:
        return day
    return day.replace(year=day.year - 1) if (day.month, day.day) != (2, 29) else dt.date(day.year - 1, 3, 1)


def around(plan, tz, today, birthday=None):
    """[(from, until)] as UTC text: the weeks before the feast or birthday the question asks for; [] for none. birthday: that person's."""
    day, days = plan.get('day'), []
    if day == 'birthday' and birthday:
        for year in (today.year + 1, today.year, today.year - 1):
            try:
                on_ = dt.date(year, birthday['month'], birthday['day'])
            except ValueError:  # 29 February
                on_ = dt.date(year, 3, 1)
            if on_ <= today + dt.timedelta(days=AHEAD):
                days.append(on_)
                if on_ <= today:
                    break
    elif isinstance(day, dt.date):
        days = [when(day, today)]
    return [search_ask.bounds(d - dt.timedelta(days=BEFORE), d + dt.timedelta(days=AFTER), tz) for d in days]


def inside(at, windows):
    return any(since <= at < until for since, until in windows)


def telling(db, accounts, since, until):
    """Ids of what was said at most length in the chats of those weeks: whoever plans a feast seldom names it, and a plan is no "ok". accounts: those of chats, as mail would take
    the places of what is looked at."""
    asked = {'accounts': json.dumps(list(accounts)), 'kinds': json.dumps(list(ask_people.CHATS)), 'since': since, 'until': until}
    return embeddings.seen_first(db, lambda most: [r[0] for r in db.execute(TELLING, {**asked, 'looked': LOOKED * most // TOLD, 'limit': most})], TOLD)


def about_then(rows, start, end):
    """Messages from another time than the days asked about, those first that name a month of them and came after it began: the bill, the report or the
    overview of a month is sent when it is over. For whole months only, at most YEAR of them; else as they were."""
    if not start or not end or (end + dt.timedelta(days=1)).day != 1 and (end - start).days < 27:
        return rows
    months = {(start.year + (start.month - 1 + n) // 12, (start.month - 1 + n) % 12 + 1) for n in range(min(YEAR, (end.year - start.year) * 12 + end.month - start.month + 1))}

    def then(row):
        said = {said_dates.MONTHS.get(w) for w in re.findall(r'[^\W\d_]+', f"{row['title']} {row['body'][:NAMES_IT]}".casefold())} | {int(n) for n in re.findall(r'(\d{1,2})\s?[月월]', f"{row['title']} {row['body'][:NAMES_IT]}")}
        sent = str(row['occurred_at'])[:10]
        return any(month in said and f'{year}-{month:02}' <= sent[:7] <= f'{year + (month + 2) // 12}-{(month + 2) % 12 + 1:02}' for year, month in months)
    return sorted(rows, key=lambda r: not then(r))


def naming(db, accounts, start, end, only=None):
    """Ids of the messages that name one of these days (at most NAMED_DAYS of them) in their text, best first: found by its words ("24 december",
    "December 24"), then read as a date from the day it was sent, so last year's is not taken for it."""
    if not start or not end or (end - start).days >= NAMED_DAYS or not accounts:
        return []
    wanted = [start + dt.timedelta(days=n) for n in range((end - start).days + 1)]
    words = [w for d in wanted for name in MONTHS[d.month - 1] for w in (f'{d.day} {name}', f'{name} {d.day}')]
    words += [w for d in wanted for w in (f'{d.month}월 {d.day}일', d.isoformat())]
    japanese = [f'{d.month}月{d.day}日' for d in wanted]
    match = message_seal.match(db, [*words, *japanese], ' OR ')
    if not getattr(db, 'protected', False):  # nothing stands between the day and what follows it, so it is only the start of a "word"
        match = ' OR '.join([match, *('"%s" *' % day for day in japanese)])
    found = embeddings.fts_ids(db, accounts, '', NAMED * 5, kinds=list(graph.MESSAGE_KINDS), match=match, newest=True, only_ids=only)
    good = set()
    for r in db.execute('SELECT id,title,body,occurred_at FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(found),)):
        sent = dt.datetime.fromisoformat(str(r['occurred_at']).replace('Z', '+00:00')).astimezone(timeutil.local_tz()).date()
        if any(day in wanted for _, day, _, _ in said_dates.dates(f"{r['title']}\n{r['body']}", sent)):
            good.add(r['id'])
    return [i for i in found if i in good][:NAMED]
