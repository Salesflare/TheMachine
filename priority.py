"""Effective priority (docs/help/cards.md): which open to-dos come ahead in the open lists, worked out in code each time
the list is read, from what is already known. No model call of its own and nothing for the owner to set.

The review that makes or updates a to-do adds at most two words, and only when they apply (CardsStore.suggest):

- importance: 'high' (it matters whatever the date: money, a client or deal at stake, family, health, a legal step) or
  'low' (nice to have); left out, it is ordinary;
- shape, how time changes it: 'rising' (waiting makes it worse: an unanswered client, a price that goes up) or
  'fading' (it loses its point: an invitation, a casual catch-up, an offer); left out, it stays as it is (steady).

Neither changes urgency: `urgent` says a notification can't wait (notify.py), and nothing here changes when
or whether anyone is notified.

points() adds up, for an open to-do: its importance, an open promise of the owner's on it (committed: their own
commitment, recorded by a review), a confirmed goal of its own area it helps (goals.helps, on the owner's own dashboard
only), how close its people are (the Graph's weight), a deadline within DUE_DAYS, and its shape against the days since
its last news (still_needed.last_touch with news: a new message, the owner's own decision or draft edit; looking at it
doesn't count): a rising one gains a point every DRIFT_DAYS, a fading one loses one, up to DRIFT_MAX. The open lists
put urgent to-dos first, then what is due by tomorrow, then the to-dos ahead (AHEAD points or more), the rest and
those behind (BEHIND or fewer); newest first within each (notify.open_order).

Older (still_needed.older) leaves out what stays(): important or rising, or committed, unless it fades. A fading one
goes there after a week without news, as any other."""
from __future__ import annotations

import datetime as dt
import json
import re
import sqlite3

import graph
import still_needed
from machine import todo_states

IMPORTANCE = ('high', 'low')  # left out: ordinary
SHAPES = ('rising', 'fading')  # left out: steady
POINTS = {'high': 3, 'low': -2}
COMMITTED = 2  # an open promise of the owner's on it
GOAL = 3  # helps a confirmed goal of its own area (goals.helps): ahead by itself, as before
CLOSE, REGULAR = 3, 1  # the Graph's closeness labels (docs/intelligence.md): +2 and +1
DUE_DAYS = 7  # a deadline within a week (and not due by tomorrow, which comes first anyway): +3
DRIFT_DAYS, DRIFT_MAX = 3, 3
AHEAD, BEHIND = 3, -2
NORMAL = 1  # the tier of a to-do with nothing that moves it (priority on the to-do: 2 ahead, 1, 0 behind)
EMERGENCY_CALL = re.compile(r'\b(?:(?:call(?:ed|ing)?|dial(?:ed|ing)?)\s+(?:the\s+)?(?:112|911|emergency services)'
                            r'|(?:112|911)\s+call)\b', re.I)
SAFETY_RISK = re.compile(r"\b(?:immediate (?:danger|safety risk)|in imminent danger|(?:their|his|her|your) safety is at risk)\b", re.I)


def urgency(card):
    """Immediate danger or an emergency call comes before other urgent to-dos, even on older cards."""
    texts = [(card.get(key) or '').replace('**', '') for key in ('title', 'body')]
    return 2 if any(EMERGENCY_CALL.search(text) or SAFETY_RISK.search(text) for text in texts) else int(bool(card.get('urgent')))


def people_and_reopened(db, cards):
    """The ranking inputs for readers that don't need the dashboard's people chips."""
    back = reopened(db, cards)
    for card in cards:
        card['reopened_at'] = back.get(card['id'])
        try:
            card['weight'] = graph.card_people(db, json.loads(card.get('event_ids') or '[]'), limit=0, unlinked=True)[1]
        except (sqlite3.Error, TypeError, ValueError):
            pass


def clean(importance=None, shape=None):
    """(importance, shape) as the review gives them: one of IMPORTANCE and SHAPES, else None (ordinary, steady)."""
    pick = lambda value, allowed: value if isinstance(value, str) and value in allowed else None
    return pick(importance, IMPORTANCE), pick(shape, SHAPES)


def committed(db, cards):
    """The ids of the cards with an open promise of the owner's on them: one carded as that to-do, or one recorded from a
    message the to-do came from."""
    ids = [c['id'] for c in cards if c.get('id')]
    if not ids:
        return set()
    out = {r[0] for r in db.execute("SELECT suggestion_id FROM promises WHERE direction='mine' AND status IN ('open','carded') "
                                    'AND suggestion_id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    on_event = {}
    for c in cards:
        try:
            for e in json.loads(c.get('event_ids') or '[]'):
                on_event.setdefault(int(e), set()).add(c['id'])
        except (TypeError, ValueError):
            continue
    if on_event:
        for r in db.execute("SELECT event_id FROM promises WHERE direction='mine' AND status IN ('open','carded') "
                            'AND event_id IN (SELECT value FROM json_each(?))', (json.dumps(list(on_event)),)):
            out |= on_event.get(r[0], set())
    return out


def stays(card, is_committed):
    """Whether it stays out of Older however long nothing new came: important or rising, or committed, unless it fades."""
    if card.get('shape') == 'fading':
        return False
    return card.get('importance') == 'high' or card.get('shape') == 'rising' or bool(is_committed)


def reopened(db, cards):
    """The time an open to-do came back from Snoozed or Done, when it did."""
    return dict(db.execute(f"""SELECT suggestion_id,max(at) FROM todo_moves WHERE (reason='snooze_over'
        OR (reason='new_signal' AND from_status IN {todo_states.sql(todo_states.CLOSED)}))
        AND suggestion_id IN (SELECT value FROM json_each(?)) GROUP BY suggestion_id""",
        (json.dumps([c['id'] for c in cards]),)))


def points(card, is_committed, quiet_days, today):
    """Its effective priority in points (the module's docstring). today: the owner's local date."""
    total = POINTS.get(card.get('importance'), 0) + (COMMITTED if is_committed else 0) + (GOAL if card.get('helps') else 0)
    weight = card.get('weight') or 0
    total += 2 if weight >= CLOSE else 1 if weight >= REGULAR else 0
    try:
        left = (dt.date.fromisoformat(str(card.get('due') or '')[:10]) - today).days
    except ValueError:
        left = None
    if left is not None and 1 < left <= DUE_DAYS:
        total += 3
    drift = min(DRIFT_MAX, max(0, int(quiet_days or 0)) // DRIFT_DAYS)
    total += drift if card.get('shape') == 'rising' else -drift if card.get('shape') == 'fading' else 0
    return total


def tier(total):
    return 2 if total >= AHEAD else 0 if total <= BEHIND else NORMAL


def annotate(db, cards, stamp, tz=dt.timezone.utc):
    """card['priority'] (its tier: 2 ahead, 1, 0 behind) and card['priority_points'] on each open to-do; nothing on a
    closed one. A goal it helps is added after (lift), on the owner's own dashboard only. Returns what it read, for
    still_needed.older right after (known): the cards' messages are read once."""
    current = still_needed._at(stamp)
    rows = [c for c in cards if c.get('id') and c.get('status') not in todo_states.CLOSED]
    if current is None or not rows:
        return None
    today = current.astimezone(tz).date()
    news = still_needed.last_touch(db, rows, tz, news=True)
    mine = committed(db, rows)
    for c in rows:
        if band := urgency(c):
            c['priority_urgent'] = band
        since = news.get(c['id'])
        quiet = (current - since).days if since else 0
        c['priority_points'] = points(c, c['id'] in mine, quiet, today)
        c['priority'] = tier(c['priority_points'])
    return {'news': news, 'mine': mine}


def lift(cards):
    """After goals.helps on the dashboard's own copies: a to-do that helps a goal gains GOAL points and stays out of Older."""
    for c in cards:
        if c.get('helps') and c.get('status') not in todo_states.CLOSED:
            c['priority_points'] = (c.get('priority_points') or 0) + GOAL
            c['priority'] = tier(c['priority_points'])
            c.pop('older', None)
