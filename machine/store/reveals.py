"""A discovery with a little theater (flag `reveals`, dashboard/todos-reveal.js): which open to-dos may have one, and which of their rows.

A receipt: the owner opens a Subscriptions to-do and the robot unrolls it; its rows come by, the total counts up, and it becomes the list. A saving: one
subscription they stopped opening (machine/routines/unused.py), what it costs and what stays over without it, above its own Keep and Cancel.

Plain code, no model and no mail sent. It gives row numbers only: the page adds up the very rows it shows, so no amount can differ from the list. A row counts
when all of this holds, and the page says how many of the list don't:
- it is paid now: no trial, and it has an amount, a currency and a period;
- its amount was seen in the last FRESH days: its mail is that young and, for a yearly one, says that amount (a renewal notice can go with last year's price);
- it is no private matter: the routine's own question to the model said so (`plain`, subscriptions.PRIVATE). Not asked about (a contract from Admin, a list from before the flag): it doesn't count.

It plays once per to-do, before anything was picked on it, and at most A_DAY and A_WEEK. When is kept in one row of milestones (MARK), FRESH days long: after that
the to-do's amounts are too old to play it again. Nothing else is stored, so there is nothing to undo: a tap ends it and the to-do is as it always was."""
import datetime as dt
import json
from decimal import Decimal, InvalidOperation

import timeutil
from machine import todo_states
from machine.learning import private_apart
from machine.owner_error import OwnerError
from machine.routines import subscriptions

FLAG = 'reveals'
MARK = 'reveals'   # milestones: detail = {"<to-do>": when it played}
FRESH = 60         # days an amount counts as known
LEAST = 5          # rows a receipt needs
MOST = 12          # rows it shows; the rest is "and N more", and is in the total
TOTALS = 3         # currencies: each has a total of its own, they are never added up
A_DAY, A_WEEK = 1, 3
# What a year has to cost to be a saving: about $100, rounded up, so no exchange rate is needed
WORTH = {'USD': 100, 'EUR': 100, 'GBP': 100, 'CHF': 100, 'CAD': 150, 'AUD': 170, 'NZD': 190, 'JPY': 18000, 'SEK': 1200, 'NOK': 1250, 'DKK': 800, 'PLN': 450,
         'INR': 10000, 'BRL': 700, 'CZK': 2600}


_at = dt.datetime.fromisoformat


def _year(row):
    """What a row costs in a year, or None: 12 months of it, exactly as the page counts it."""
    try:
        amount = Decimal(str(row.get('amount')))
    except InvalidOperation:
        return None
    times = {'month': 12, 'year': 1}.get(row.get('period'))
    return amount * times if times and amount.is_finite() and amount > 0 and row.get('currency') in WORTH else None


def _counts(row, mails, since):
    """Whether this row's amount is sure enough to stand on a receipt. mails: {event: (its day, its text)}."""
    if _year(row) is None or (row.get('change') or {}).get('kind') == 'trial' or row.get('plain') is not True:
        return False
    day, text = mails.get(row.get('event')) or ('', '')
    return day >= since and (row['period'] == 'month' or any(v == Decimal(str(row['amount'])) and c == row['currency'] for v, c, _ in subscriptions.amounts(text)))


def _shown(db):
    """{to-do: when it played}."""
    found = db.execute('SELECT detail FROM milestones WHERE name=?', (MARK,)).fetchone()
    try:
        held = json.loads(found[0] or '{}') if found else {}
    except ValueError:
        held = {}
    return held if isinstance(held, dict) else {}


def _room(shown, now):
    """Whether one may play: at most A_DAY on the owner's own day and A_WEEK in seven."""
    days = [_at(at).astimezone(now.tzinfo).date() for at in shown.values()]
    return sum(d == now.date() for d in days) < A_DAY and sum(d > now.date() - dt.timedelta(days=7) for d in days) < A_WEEK


def _of(rows, mails, since, unopened):
    """One to-do's: {'kind', 'rows': those shown, 'more': those that only count}, or None. Numbers of rows."""
    counted = [(n, r) for n, r in rows if _counts(r, mails, since)]
    if len(rows) == 1:
        if not unopened or not counted or _year(counted[0][1]) < WORTH[counted[0][1]['currency']]:
            return None
        return {'kind': 'saving', 'rows': [counted[0][0]], 'more': []}
    sums = {}
    for _, r in counted:
        sums[r['currency']] = sums.get(r['currency'], 0) + _year(r)
    if len(counted) < LEAST or len(sums) > TOTALS:
        return None
    # The largest parts of their own total are shown, in the order of the list, so what makes the total is never in "and N more"
    first = {n for n, _ in sorted(counted, key=lambda x: -_year(x[1]) / sums[x[1]['currency']])[:MOST]}
    return {'kind': 'receipt', 'rows': [n for n, _ in counted if n in first], 'more': [n for n, _ in counted if n not in first]}


def ready(db, cards):
    """{to-do: {'kind', 'rows', 'more', 'play'}} of the open Subscriptions to-dos among these. cards: as the status has them."""
    cards = [c for c in cards if c.get('subs') and c['status'] not in todo_states.CLOSED]
    if not cards:
        return {}
    now, out = timeutil.clock(timeutil.local_tz()), {}
    since, shown, private = (now - dt.timedelta(days=FRESH)).date().isoformat(), _shown(db), private_apart.apart(db)
    room = _room(shown, now)
    for card in cards:
        seen = {r['n']: r for r in card['subs']['rows']}
        made = subscriptions.made_with(db, card['id'])
        rows = [(n, made[n]) for n in seen if n < len(made)]
        if card['id'] in private or len(rows) != len(seen):
            continue
        ids = json.dumps([r['event'] for _, r in rows if isinstance(r.get('event'), int)])
        mails = {r['id']: (r['occurred_at'][:10], f"{r['title']}\n{r['body']}") for r in
                 db.execute('SELECT id,title,body,occurred_at FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (ids,))}
        if found := _of(rows, mails, since, card['subs'].get('unopened')):
            out[card['id']] = {**found, 'play': room and card['id'] not in shown and not any(r['choice'] for r in seen.values())}
    return out


class RevealsStore:
    """Store methods for the reveals."""

    def reveals(self, cards):
        with self.connect() as db:
            return ready(db, cards)

    def reveal_seen(self, suggestion_id):
        """It starts to play on the owner's page: not again, on any device."""
        now = timeutil.clock()
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not subscriptions.is_subs(db, suggestion_id):
                raise OwnerError('No such to-do')
            held = {k: at for k, at in _shown(db).items() if _at(at) > now - dt.timedelta(days=FRESH)}
            held.setdefault(suggestion_id, now.isoformat())
            db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (MARK, now.isoformat(), json.dumps(held)))
        return {'seen': True}
