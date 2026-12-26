"""How much of the day's prepared-ahead room a to-do may take (Store.ahead_room): the drafts go to the to-dos the owner
is most likely to use, read from what is already on this Machine, with no model call.

- PER_DAY drafts ahead in 24 hours at most (config prepare_ahead_per_day). Automated follow-ups count apart.
- Pressing work (urgent, or due within cards.PRESSING_DAYS) may take all of it. The last quarter (held) is kept for it.
- Other work takes the rest in proportion to how often the owner tapped Do it (or Send) on drafts ahead made from the
  same kind of signal over WINDOW_DAYS: a kind whose drafts mostly go unused gets few, one they use gets most of the
  room. So the spend follows what gets used, and a busy day's later drafts go to the kinds the owner acts on.
- Until a kind has SEEN such to-dos, it counts as used NEW_SHARE of the time: 10 of the default 24, about the room
  every to-do had before the cap was raised.
- A person asking the owner something directly (need_rank 0 with a question or an ask, todo_likely.words) weighs
  ASKED times more: those drafts were used about twice as often on a real Machine.
- On Included AI (a monthly cost cap on the control plane) per_day is lower: paced from what is left of the month
  (included_room), so drafts ahead never use it up, with the same ranking, reserve and refusal log (reason
  included_budget). The month comes from the control plane (App.included_budget); unknown, none are drafted ahead.
Nothing is kept: each count reads the to-dos and decisions as they are."""
import datetime as dt

from machine.store import ahead_hold, todo_likely
from machine.timeutil import now

PER_DAY = 24      # drafts ahead in 24 hours, the default of prepare_ahead_per_day
NEW_SHARE = 0.55  # a kind with too little history yet: 10 of the default room of 18, as before PER_DAY was raised from 10
WINDOW_DAYS = 30  # the drafts ahead whose use is counted: made in this many days, at least a day ago
SEEN = 5          # drafts ahead of a kind before its own Do it rate counts
ASKED = 1.5       # a direct ask from a person weighs this much more
TOO_NEW_HOURS = 24  # a draft ahead younger than this is left out of the rate: the owner may not have seen it yet
EVIDENCE = 50     # of a to-do's signals read for a direct ask
# Included AI (its month has a cost cap on the control plane): drafts ahead get this share of what is left of the month,
# the rest stays for reviews, Ask, Do it and drafts the owner opens. On the first Machines on it, everything but drafts
# ahead cost $0.14-0.64 a day ($4-19 a month of a $10 cap), so drafts ahead get the smaller part.
INCLUDED_SHARE = 0.4
DRAFT_USD = 0.75  # one draft ahead on the drafts model before this Machine measured its own; on the high side of what was seen
OPEN_USD = 0.01   # one turn on the main model at its largest (one_turn.py: 60,000 characters)
MEASURED = 3      # drafts ahead this month before their own cost per draft counts

BETTER_SHARE = 0.8  # of the month: from there on what the owner asks for runs on the main model again, a tenth of the price


def day_room(config):
    """The day's room from the config: prepare_ahead_per_day, 0 with prepare_ahead off."""
    return int(config.get('prepare_ahead_per_day', PER_DAY)) if config.get('prepare_ahead', True) is not False else 0


def included_room(budget, drafts, pending, idle_days, now_s):
    """Drafts ahead a day on Included AI, paced so they never use up the month: INCLUDED_SHARE of what is left of it,
    spread over the days left, at the drafts' own cost per draft (drafts_used over the drafts ahead it covers, follow-ups
    too, once MEASURED; DRAFT_USD before). So a day's drafts never take more than INCLUDED_SHARE of what is left. Under
    one a day, one every so many days (idle_days: since the last draft ahead started). budget: GET
    /api/included-ai/budget's answer (App.included_budget); drafts: those it covers; pending: those started since, whose
    cost it may not have yet, kept aside from what is left. None (unknown), a month that has reset since, or a cap of 0
    (the control plane lets no call through): none. Nor once the account counts the month as used up (`used_up`)."""
    if not budget or now_s >= budget['resets_at'] or budget.get('used_up'):
        return 0
    per_draft = budget['drafts_used'] / drafts if drafts >= MEASURED and budget['drafts_used'] > 0 else DRAFT_USD
    left = budget['cap'] - budget['used'] - pending * per_draft
    if left <= 0:
        return 0
    days = max(1.0, (budget['resets_at'] - now_s) / 86400)
    paced = left * INCLUDED_SHARE / days / per_draft
    # Under one a day: one every 1/paced days, and only while one fits in the share of what is left
    return int(paced) if paced >= 1 else int(idle_days >= 1 / paced and per_draft <= left * INCLUDED_SHARE)


def drafts_since(db, since):
    """Drafts ahead started since then, automated follow-ups too (they run on the drafts model as well). Not one written on
    opening: that is a turn on the main model."""
    return db.execute("SELECT count(*) FROM decisions WHERE choice='prepare_ahead' AND created_at>=? AND id NOT LIKE ?", (since, ahead_hold.OPENED + '%')).fetchone()[0]


def open_room(budget, now_s):
    """Whether Included AI's month has room for a draft written as its to-do opens: one turn on the main model, so its real
    size (OPEN_USD) and not a run's on the drafts model."""
    return bool(budget) and now_s < budget['resets_at'] and not budget.get('used_up') and budget['cap'] - budget['used'] > OPEN_USD


def better_room(budget, now_s):
    """Whether Do it still runs on the drafts model on Included AI (`own_loop_terra`): under BETTER_SHARE of the month, so the
    rest of it lasts on the main model. An unknown month, or one that has reset since, holds nothing back."""
    return not budget or now_s >= budget['resets_at'] or not budget.get('used_up') and budget['used'] < BETTER_SHARE * budget['cap']


def idle_days(db, current):
    """Days since the last draft ahead started; a long time when none did."""
    last = db.execute("SELECT max(created_at) FROM decisions WHERE choice='prepare_ahead' AND id NOT LIKE ?", (ahead_hold.OPENED + '%',)).fetchone()[0]
    return (current - dt.datetime.fromisoformat(last)).total_seconds() / 86400 if last else float('inf')


def held(per_day):
    """The last of the day's room, kept for pressing work."""
    return per_day // 4


def cap(per_day, pressing=False, share=None, asked=False):
    """Drafts ahead started in 24 hours below which this one may start. share: the kind's Do it rate (0-1), None
    while it has too little history."""
    if pressing:
        return per_day
    room = per_day - held(per_day)
    base = room * (NEW_SHARE if share is None else share)
    return min(room, round(base * (ASKED if asked else 1)))


def share(db, kind):
    """Of the drafts ahead made from this kind of signal (the to-do's first one) in WINDOW_DAYS, the part the owner
    used (Do it or Send); None under SEEN of them. One written on opening is no guess of what they would use: left out."""
    if not kind:
        return None
    current = dt.datetime.fromisoformat(now())
    since, until = ((current - dt.timedelta(**k)).isoformat() for k in ({'days': WINDOW_DAYS}, {'hours': TOO_NEW_HOURS}))
    seen, used = db.execute(
        "SELECT count(*),coalesce(sum(EXISTS(SELECT 1 FROM decisions u WHERE u.suggestion_id=s.id AND u.choice IN ('accept','send'))),0) "
        "FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') WHERE e.kind=? AND s.id IN "
        "(SELECT suggestion_id FROM decisions WHERE choice='prepare_ahead' AND created_at>=? AND created_at<? AND id NOT LIKE ?) "
        'AND s.id NOT IN (SELECT suggestion_id FROM follow_up_cards)', (kind, since, until, ahead_hold.OPENED + '%')).fetchone()
    return used / seen if seen >= SEEN else None


def asked(store, db, rows):
    """A person wrote to the owner directly with a question or an ask in one of these signals."""
    own = None
    for row in rows:
        if row['kind'] == 'gmail.message' and own is None:
            own = store.review_own_addresses(db)
        if store.need_rank(row, own or set()) == 0:
            w = todo_likely.words(row)
            if w['question'] or w['ask']:
                return True
    return False


def evidence(db, event_ids):
    """The to-do's signals, its first one first."""
    ids = [int(i) for i in (event_ids or ()) if str(i).isdigit()][:EVIDENCE]
    found = {r['id']: dict(r) for r in db.execute('SELECT id,kind,title,body,metadata FROM events WHERE deleted=0 AND id IN ('
                                                   + ','.join('?' * len(ids)) + ')', ids)} if ids else {}
    return [found[i] for i in ids if i in found]
