"""What learning from the owner's own messages may cost on Included AI: MONTH_USD a calendar month (UTC) for all of it
together, new messages, older ones and AI chats (history_notes.run), spread over the days.

Each turn is counted as it is answered, at list price, in one value of learning_state (KEY): {'month', 'spent', 'day',
'today'}, so a restart forgets nothing. A day gets what is left of the month over the days left, so a quiet day's part goes to
the days after it. A pass starts while the day has room; the last one may go a little over, which the next days make up for.
None starts with less than PASS_USD left, the most one pass takes, so a month stays under MONTH_USD. What doesn't fit
waits: the cursor stays and the next pass takes the closest people's and the newest messages first (history_notes.wanted).
On an AI of their own nothing is counted or held here."""
import calendar
import datetime as dt
import json
import sqlite3

from machine.learning import loop as learning_loop
from machine.learning.learn_ai_chats import price
import timeutil

KEY = 'learning_budget'  # learning_state
MONTH_USD = 0.50
PASS_USD = 0.04  # a full pass took $0.014 on made-up messages; with private matters read along and every turn used, up to this
THOUGHT = 2  # an answer whose use isn't said: its thinking isn't in its words, so they count this many times


def _now():
    return dt.datetime.fromisoformat(timeutil.now()).astimezone(dt.timezone.utc)


def used(db):
    """(this month's dollars, today's)."""
    try:
        row = db.execute('SELECT value FROM learning_state WHERE key=?', (KEY,)).fetchone()
    except sqlite3.OperationalError:  # no learning ran yet
        return 0.0, 0.0
    kept, day = json.loads(row[0]) if row else {}, f'{_now():%Y-%m-%d}'
    return kept['spent'] if kept.get('month') == day[:7] else 0.0, kept['today'] if kept.get('day') == day else 0.0


def room(db):
    """Whether a pass may start now."""
    spent, today = used(db)
    at = _now()
    days = calendar.monthrange(at.year, at.month)[1] - at.day + 1
    return MONTH_USD - spent >= PASS_USD and today < (MONTH_USD - spent + today) / days


def spend(store, dollars):
    with store.connect() as db:
        learning_loop.ensure(db)
        db.execute('BEGIN IMMEDIATE')
        spent, today = used(db)
        day = f'{_now():%Y-%m-%d}'
        learning_loop.state_set(db, KEY, json.dumps({'month': day[:7], 'spent': spent + dollars, 'day': day, 'today': today + dollars}))


def counted(store, model, ask, usage):
    """ask(prompt, thinking=None) with what each answer cost counted. usage: the list its turns say their use in
    (model_service.counted); one that doesn't is counted from its length, on the high side."""
    def turn(prompt, thinking=None):
        before = len(usage)
        answer = ask(prompt, thinking=thinking) if thinking else ask(prompt)
        said = [u for u in usage[before:] if 'input' in u and 'output' in u]
        spend(store, price(model, (sum(u['input'] + u.get('cached', 0) for u in said), sum(u['output'] for u in said)) if said
                           else (len(str(prompt)) / 4, THOUGHT * len(str(answer)) / 4)))
        return answer
    return turn
