"""How fast Admin reads the held mail (machine/app/admin_reading.py), and when that will be done.

On the owner's own ChatGPT plan it goes on call after call, two side by side, within papers.PLAN_TOKENS_DAY, and stops while the
plan's week is above WEEK_USED percent. On Included AI the same, one call at a time, and only while less than MONTH_USED of its month is
used. On a key that is paid per use or the Claude program it keeps the slow pace (admin_step).

It begins after the first look (begins). A hosted Machine that is no longer new begins at a moment of its own within SPREAD_HOURS, so an update doesn't
set them all off at once, and rests while the servers have their nightly work (night)."""
import datetime as dt
import json
import random
import time
import zoneinfo

from machine import chatgpt_plan
from machine.admin import papers, sieve
from machine.models import budget
from models import background_model, included, openclaw_model

WEEK_USED = 75     # percent of the plan's week, by the plan's own word: above it this waits
MONTH_USED = .5    # of Included AI's month: above it this waits, so what a person asks for never does because of it
SPREAD_HOURS = 12
LOOK_HOURS = 24    # a first look that hasn't ended by then is no longer waited for
NIGHT = (90, 210)  # minutes of the day, by the servers' own clock (NIGHT_ZONE): updates and backups
NIGHT_ZONE = 'Europe/Brussels'
FAST, SLOW = 60, 4  # calls an hour, until the real pace is known
A_CALL = 4000      # tokens a call takes, until ENOUGH of them have said so themselves
ENOUGH = 20
# every account there are messages of, one seek each
ACCOUNTS = ('WITH RECURSIVE a(id) AS (SELECT min(account_id) FROM events UNION ALL SELECT (SELECT min(account_id) FROM events WHERE account_id>a.id) FROM a WHERE a.id IS NOT NULL) '
            'SELECT id FROM a WHERE id IS NOT NULL')
AHEAD = 0.005      # calls a message takes that wasn't looked at yet, both kinds together


def own_plan(config, usage):
    """Whether background work runs on the owner's own ChatGPT plan: The Machine's own sign-in, or a sign-in that reports usage windows
    (a key that is paid per use has none)."""
    model = '/'.join(background_model(config) or ()) or openclaw_model(config)
    if budget.provider_of(model) != 'openai':
        return False
    return bool(chatgpt_plan.takes(config, model)) or any(p.get('windows') for p in budget.for_model(usage, model, exact=True))


def week_full(config, usage, now_s=None):
    """Whether the plan's week is used too far for this: {'window', 'until'}, or None, also when nothing is known of it."""
    now_s = time.time() if now_s is None else now_s
    model = '/'.join(background_model(config) or ()) or openclaw_model(config)
    for entry in budget.for_model(usage, model, exact=True) or ():
        for w in entry.get('windows') or ():
            used, reset = w.get('used'), w.get('reset')
            if budget.window_kind(w.get('label')) == 'week' and isinstance(used, (int, float)) and used > WEEK_USED and not (reset and reset <= now_s):
                return {'window': 'week', 'until': reset}
    return None


def month_full(config, budget, now_s=None):
    """Whether Included AI's month (ahead_hold.included_budget) is used too far for this: {'window', 'until'}, or None."""
    if not included(config) or not budget or budget['resets_at'] <= (time.time() if now_s is None else now_s) or budget['used'] <= MONTH_USED * budget['cap']:
        return None
    return {'window': 'month', 'until': budget['resets_at']}


def night(config, stamp):
    """Whether a hosted Machine rests now: its server has its own work."""
    if not (config or {}).get('manage_url'):
        return False
    at = dt.datetime.fromisoformat(stamp).astimezone(zoneinfo.ZoneInfo(NIGHT_ZONE))
    return NIGHT[0] <= at.hour * 60 + at.minute < NIGHT[1]


def begins(db, config, stamp, over):
    """The moment the first reading may begin, noted the first time this is asked; None once it has begun. over: the first look ended."""
    if papers.state(db, 'top'):
        return None
    asked, _, at = papers.state(db, 'begins').partition(' ')
    if not asked:
        asked, at = stamp, '' if not over else papers.later(stamp, random.uniform(0, SPREAD_HOURS)) if (config or {}).get('manage_url') else stamp  # nosec B311 - spreads the load, no secret
        papers.state(db, 'begins', f'{asked} {at}')
    if not at:  # a new Machine: right after its first look
        return stamp if over else papers.later(asked, LOOK_HOURS)
    return at


def _unlooked(db, since, bottom):
    """'<where the look stood> <how many messages of these months were below it>'. Counted from an index alone, and again only when
    the look has come half way: in between its share is near enough for a day and an hour."""
    held = papers.state(db, 'unlooked')
    at = int(held.partition(' ')[0] or 0)
    if bottom <= 1 or bottom <= at <= bottom * 2:
        return held
    n = 0
    for (account,) in db.execute(ACCOUNTS):
        n += db.execute('SELECT count(*) FROM events INDEXED BY events_account_time WHERE account_id=? AND occurred_at>=? AND id<?', (account, since, bottom)).fetchone()[0]
    return f'{bottom} {n}'


def look(db, since):
    """What note() goes by, or None when all is read. Outside a write: over a large mailbox that isn't in memory yet these take long."""
    if not papers._held_left(db):
        return None
    bottom = int(papers.state(db, 'bottom') or 0)
    reads = db.execute('SELECT count(*) FROM admin_queue WHERE done_at IS NULL AND sure>0 AND tries<?', (papers.TRIES,)).fetchone()[0]
    counted = _unlooked(db, since, bottom)
    at, _, n = counted.partition(' ')
    return {'reads': reads, 'open': sieve.open_lines(db), 'counted': counted, 'left': int(n) * bottom / int(at) if n and bottom > 1 else 0}


def note(db, stamp, seen, fast, rate=None, paused=False):
    """What the page says of the first reading, worked out now (page.reading reads it): the day everything after is read, when the
    rest will be, and whether it waits for the plan. seen: look(). In a write transaction."""
    if not seen:
        return papers.forget(db, 'reading')
    if rate:
        papers.state(db, 'rate', f'{rate:.1f}')
    rate = float(papers.state(db, 'rate') or 0) if fast else 0
    papers.state(db, 'unlooked', seen['counted'])
    back, lines = seen['open']
    if not back and not lines and seen['left'] < 1:  # what is left waits for its own file, a day at most: nothing is being read
        return papers.state(db, 'reading', 'null')
    calls = -(-seen['reads'] // papers.MAILS) + -(-lines // sieve.ASK_LINES) + seen['left'] * AHEAD
    hours = calls / max(rate or (FAST if fast else SLOW), 1)
    day = papers.PLAN_TOKENS_DAY if fast else papers.HELD_TOKENS_DAY
    done, used = map(int, (papers.state(db, 'all') or '0 0').split())
    each = used / done if done >= ENOUGH else A_CALL
    over = calls * each - max(0, day - papers._calls(db, stamp[:10], 'tokens'))
    at = dt.datetime.fromisoformat(stamp)
    if over > 0:  # it goes on after the day's tokens: they are counted by the day of the stamps
        midnight = dt.datetime.combine(at.date() + dt.timedelta(days=1), dt.time(), at.tzinfo)
        at = midnight + dt.timedelta(days=over // day)
        hours = min(hours, over % day / each / max(rate or (FAST if fast else SLOW), 1))
    papers.state(db, 'reading', json.dumps({**({'to': back[:10]} if back else {}), 'by': (at + dt.timedelta(hours=hours)).isoformat(timespec='minutes'), **({'waits': True} if paused else {})}))
