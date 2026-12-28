"""How fast Admin reads the held mail (machine/app/admin_reading.py), and when that will be done.

On the owner's own ChatGPT plan it goes on call after call, two side by side, within papers.PLAN_TOKENS_DAY, and stops while the
plan's week is above WEEK_USED percent. On Included AI or a key that is paid per use it keeps the slow pace (admin_step)."""
import datetime as dt
import json
import time

from machine import chatgpt_plan
from machine.admin import papers, sieve
from machine.models import budget
from models import background_model, openclaw_model

WEEK_USED = 75     # percent of the plan's week, by the plan's own word: above it this waits
FAST, SLOW = 60, 4  # calls an hour, until the real pace is known
A_CALL = 4000      # tokens a call takes, until ENOUGH of them have said so themselves
ENOUGH = 20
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


def _unlooked(db, since):
    """How many messages of these months weren't looked at yet, counted again only when the look went on."""
    bottom = papers.state(db, 'bottom') or '0'
    at, _, n = papers.state(db, 'unlooked').partition(' ')
    if at != bottom:
        n = db.execute('SELECT count(*) FROM events WHERE id<? AND occurred_at>=? AND deleted=0', (int(bottom), since)).fetchone()[0] if int(bottom) > 1 else 0
        papers.state(db, 'unlooked', f'{bottom} {n}')
    return int(n)


def note(db, stamp, since, fast, rate=None, paused=False):
    """What the page says of the first reading, worked out now (page.reading reads it): the day everything after is read, when the
    rest will be, and whether it waits for the plan. In a write transaction."""
    if not papers._held_left(db):
        return papers.forget(db, 'reading')
    if rate:
        papers.state(db, 'rate', f'{rate:.1f}')
    rate = float(papers.state(db, 'rate') or 0) if fast else 0
    reads = db.execute('SELECT count(*) FROM admin_queue WHERE done_at IS NULL AND sure>0 AND tries<?', (papers.TRIES,)).fetchone()[0]
    back, lines = sieve.open_lines(db)
    calls = -(-reads // papers.MAILS) + -(-lines // sieve.ASK_LINES) + _unlooked(db, since) * AHEAD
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
