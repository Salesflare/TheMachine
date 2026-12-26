"""The small counters on top of To-dos (dashboard/todos-tally.js): to-dos the owner finished today, this week, and this
week in one click, plus now and then a short celebration on a busy day (dashboard/todos-cheer.js).

All of it comes from the to-dos' own history; nothing new is stored but one random seed. A to-do counts as done by the
owner when it closed with their own Mark done (a decision by the owner), or when a step they approved went out (a send
or a finished step, closed as `sent:<job>`, whose approval was theirs). To-dos that closed by themselves, a teammate's
Done, a connected AI's and Not needed don't count. In one click: it closed with that approved step, and the owner
never asked for changes on it nor edited its draft. Today and this week are the owner's own calendar day and week
(Monday first), in their time zone; the time a to-do closed is its closing decision's.

The celebration: each day has a threshold of 4 to 8 done to-dos and one roll, with a 60% chance (20% the day after a
day that had one). The day's roll and threshold come from a random seed kept on the Machine and the date, so every
device and every reload agrees, and nothing per day needs storing. The status names the threshold and the animation
only on a day whose roll won; the page plays it once, as the count reaches the threshold (todos-tally.js)."""
import datetime as dt
import json
import random
import secrets

from machine import todo_states
from machine.timeutil import clock, local_tz, now

THRESHOLDS = (4, 8)          # the day's celebration comes at a random count between these, both included
CHANCE = 0.6                 # that a day celebrates once its threshold is reached
CHANCE_AFTER = 0.2           # the same the day after a day that celebrated
LOOK_BACK = 7                # days walked back to know whether yesterday celebrated (before that: as if not)
# The animations, each with how often it comes: the plain ones often, a few rarely (dashboard/todos-cheer.js draws them)
VARIANTS = (('confetti', 22), ('mascot', 18), ('streamers', 12), ('sparkles', 12), ('check', 10), ('balloons', 8),
            ('wave', 7), ('fireworks', 5), ('laugh', 4), ('gold', 2))
SEED = 'cheer_seed'          # milestones: detail = {"seed": "<hex>"}


def day_plan(rng, after_one=False):
    """One day's celebration from its own random stream: the threshold, whether it plays once reached, and which
    animation. Always three draws in this order, so the threshold and the animation don't depend on yesterday."""
    threshold = rng.randint(*THRESHOLDS)
    wins = rng.random() < (CHANCE_AFTER if after_one else CHANCE)
    total = sum(w for _, w in VARIANTS)
    pick, variant = rng.random() * total, VARIANTS[-1][0]
    for name, weight in VARIANTS:
        if pick < weight:
            variant = name
            break
        pick -= weight
    return {'at': threshold, 'wins': wins, 'variant': variant}


def day_rng(seed, day):
    return random.Random(f'{seed}:{day.isoformat()}')


def plan(seed, day, counts):
    """The celebration for `day`: {'at', 'variant'} when its roll won, else None. counts: {date: to-dos done by the
    owner} for the days before (missing days count 0). Yesterday celebrated when its roll won and its count reached its
    threshold; that walks back LOOK_BACK days, from a day taken as without one."""
    celebrated = False
    for back in range(LOOK_BACK, 0, -1):
        past = day - dt.timedelta(days=back)
        p = day_plan(day_rng(seed, past), celebrated)
        celebrated = p['wins'] and counts.get(past, 0) >= p['at']
    p = day_plan(day_rng(seed, day), celebrated)
    return {'at': p['at'], 'variant': p['variant']} if p['wins'] else None


def stored_seed(db):
    """The seed made before, or None."""
    row = db.execute('SELECT detail FROM milestones WHERE name=?', (SEED,)).fetchone()
    try:
        return json.loads(row[0] or '{}').get('seed') if row else None
    except (TypeError, ValueError, AttributeError):
        return None


def seed(db):
    """The Machine's own random seed for the daily rolls, made once: at a to-do marked done (Store._decide), in that
    write, so the status that shows the counters only ever reads."""
    value = stored_seed(db)
    if not value:
        value = secrets.token_hex(8)
        db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (SEED, now(), json.dumps({'seed': value})))
    return value


def owner_dones(db, since):
    """[(closed_at, in one click)] of the to-dos the owner finished since `since` (ISO text, UTC)."""
    rows = json.loads(db.execute(  # in one row, as each row lets the background work go first
        "SELECT json_group_array(json_array(d.created_at,d.id,s.id)) FROM suggestions s JOIN decisions d ON d.id=s.closed_decision_id "
        "WHERE s.status=? AND d.created_at>=? AND d.choice='complete' AND (d.actor='owner' OR d.id LIKE 'sent:%' AND EXISTS("
        "SELECT 1 FROM action_jobs j JOIN decisions a ON a.id=j.approval_id WHERE j.id=substr(d.id,6) AND a.actor='owner'))",
        (todo_states.COMPLETED, since)).fetchone()[0])
    have = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='draft_edits'")}
    out = []
    for at, did, sid in rows:
        sent = str(did).startswith('sent:')
        changed = sent and (db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND choice='other' AND actor='owner' LIMIT 1", (sid,)).fetchone()
                            or 'draft_edits' in have and db.execute("SELECT 1 FROM draft_edits WHERE suggestion_id=? AND source!='agent' LIMIT 1", (sid,)).fetchone())
        out.append((at, sent and not changed))
    return out


def view(db, tz=None):
    """The counters and today's celebration for the status."""
    tz = tz or local_tz()
    local = clock(tz)
    today = local.date()
    week_of = today - dt.timedelta(days=today.weekday())
    first = min(week_of, today - dt.timedelta(days=LOOK_BACK))
    since = dt.datetime.combine(first, dt.time(), tz).astimezone(dt.timezone.utc).isoformat()
    counts, week, one_click = {}, 0, 0
    for at, one in owner_dones(db, since):
        try:
            day = dt.datetime.fromisoformat(str(at).replace('Z', '+00:00')).astimezone(tz).date()
        except ValueError:
            continue
        counts[day] = counts.get(day, 0) + 1
        if day >= week_of:
            week += 1
            one_click += one
    return {'day': today.isoformat(), 'week_of': week_of.isoformat(), 'today': counts.get(today, 0), 'week': week,
            'one_click': one_click, 'cheer': plan(key, today, counts) if (key := stored_seed(db)) else None}


class DoneTallyStore:
    """Store method for the counters on top of To-dos."""

    def done_tally(self):
        with self.connect() as db:
            return view(db)
