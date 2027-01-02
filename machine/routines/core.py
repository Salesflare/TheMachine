"""Routines (docs/help/routines.md): work The Machine does on its own, on a rhythm, with its result on the Routines page.

A routine is not a recurring to-do. The border is who does the work each time. The owner does it themselves (pay, call,
water the plants): a recurring to-do (machine/todos/recurring.py) brings it back. The Machine does it (look up, watch, sum up, draft,
like "every Monday at 9, sum up last week's open deals"): a routine, also when the owner still approves what it drafted.
Asked in a chat, the run says which (machine/app/routine_chat.py). Only the rhythm math is shared: a routine's `rule` and `anchor` are machine/todos/recurring.py's (clean_rule, occurrence, next_after, parse), plus a time of
day, `at` ('HH:MM' on the owner's clock). One rhythm is a routine's own, never a recurring to-do's: hourly (HOURLY), each
hour at `at`'s minute, or every n hours counted from `at`'s hour (Second-hand finds: every 3). Its period is that hour ('YYYY-MM-DDTHH:MM') and its next_due a local time, not a date.

Each routine runs once per period: a run's key is (routine, period), so a restart, a retry or a second worker never
makes a second result. A scheduled period is its date (its hour when hourly); Run now is 'now:<stamp>'. Periods
missed while the Machine was off don't stack: only the newest missed one runs. A run reads with the review's read-only tools and ends with one
routine_result (machine/app/routines.py): Ready (a result), Nothing new, or Didn't work. A run that ends without one didn't work.
A run may follow the owner's skills that are on (instructions only, machine/skills/core.py); its result names them (used).

Script steps (the owner's, `steps`): Get data runs a command on the owner's Machine first, and its output (capped,
token-like strings removed) goes to the run as evidence; with no words, that output is the result and no model runs.
Check gets the result on stdin: a nonzero exit means the run didn't work, with what it said. Each run keeps the steps
it ran with. A routine still never sends: a step's output is read, never acted on.

A recipe (machine/routines/recipe.py, `recipe`) is the Machine's own: the reading part a run's turn found to be the same every
run, read in plain code before the next turn ({'steps', 'fails'}). A run keeps what its recipe did (`recipe`: ok, or
what failed). New words drop it; an owner's Get data comes first, and then no recipe runs.

A routine can also come from an old OpenClaw job (machine/routines/routine_imports.py, origin 'openclaw:<job id>'). Such a row starts as
'sorting': one run reads the job, says whether it fits (a routine, a recurring to-do or neither) and, when it is a
routine, runs it once for real. That run is the preview of a 'suggested' routine, which the owner adds with one tap
('on') or turns down ('stopped'). Before that, they can edit it (its words, name and rhythm) and Run again: a test
run of its words now, shown in place of the preview (one per press). A sorted job never comes back: its row stays, 'skipped' when it didn't fit. A week
after it was added, a routine from an OpenClaw job that ran well offers to turn the old job off (old_job).

A test run (period 'test:<stamp>') shows what a routine would give before it is kept: a new one waits as 'trying'
until Add (accept), and Edit's Try it runs new words (the run's `trial`) without changing the routine. A test run is
dry: it reads like any run, but it is never a routine's result, its next run's "last time" or a reason to rename it,
until Add or Save keeps it.

A suggestion can also come from what the owner does on a rhythm (machine/routines/patterns.py, origin 'pattern:<kind>:<key>'): it
is sorted the same way, with `why` (JSON numbers, like {"kind": "ask", "n": 4}) for the line that says what it saw.

A routine can run when something happens instead of on a rhythm (machine/routines/triggers.py, `trigger`): it has no next date,
and each conversation whose new message matches starts one run, period 'event:<conversation>:<first message>', with the
messages it is for (`events`). It looks only at what came in after it was added or resumed (`watch`, the last message id
it looked at). Its Run now is a test against history: a dry test run that lists what would have started it.

One asked for in a chat (origin 'chat', machine/routines/asked.py) is on at once, without a test run: the owner just
asked for exactly this, often after seeing one result. `todo` is the to-do it was asked in, whose result and messages its
runs build on; `until` the last day it runs (then it is paused, its results kept).

Tables (this module owns them): routines, routine_runs."""
import datetime as dt
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import sqlite3
import uuid

from machine.todos import recurring
from machine.routines import changes as routine_changes
from machine.routines import recipe as routine_recipe
from machine.routines import triggers as routine_triggers
from machine.routines import secondhand
from machine.owner_error import OwnerError

STATES = ('on', 'paused', 'stopped')
FIRST = 'first'  # one run that prepares work that comes back, before the owner was asked (takeover_offer.py): on no page, never due
LIVE = ('on', 'paused')  # the owner's routines; 'sorting', 'suggested' and 'skipped' are suggestions (OpenClaw jobs, patterns); 'trying': a new one on trial
OWN = LIVE + ('suggested',)  # what Edit, Change when and Run now (Run again) work on: a suggestion too, before Add
SHORT_MAX = 18  # a suggested routine's name: it fits a phone's row next to its status
MAX_SUGGESTED = 3  # open suggestions at a time: the next job or pattern is sorted once one is answered
OLD_JOB_AFTER = 7  # days a routine from an OpenClaw job runs before it offers to turn the old job off
RUN_STATES = ('running', 'ready', 'nothing', 'failed')
WORKED = ('ready', 'nothing')  # a run that finished well: a result, or nothing new with why
DEFAULT_AT = '08:00'
NAME_MAX = 80
PLACEHOLDER_MAX = 28  # a name made from the words until the first run names it: a card's title line on a phone
OWNER_NAMED = 'owner'  # name_check of a routine the owner named in Edit: no run renames it
INSTRUCTIONS_MAX = 2000
RESULT_MAX = 4000
WHY_MAX = 200
HISTORY = 5  # runs a routine shows
AGAIN = (1, 10, 30, 120)  # minutes before each new try of a run that ended through no fault of its own, the same day only
AGAIN_FOR = {'runtime_lost': 4, 'runtime_error': 4, 'runtime_aborted': 4, 'connection_error': 4, 'provider_error': 4, 'rate_limited': 4, 'usage_limited': 4,
             'secondhand_busy': 4, 'secondhand_browser': 4, 'runtime_timeout': 1}  # {why it ended: new tries at most}; a run that used all its time costs the most
KEEP_RUNS = 60  # runs a routine keeps; older ones go
MAX_ROUTINES = 20  # a short list on purpose: each one costs model time
DEFAULT = 'default'  # why.kind of a routine that was turned on for them (machine/routines/defaults.py)
DATA_MAX = 8000  # characters of Get data's output a run sees
STEP_TIMEOUT = {'get': 60, 'check': 30}  # seconds a step may take unless the owner says, at most STEP_TIMEOUT_MAX
STEP_TIMEOUT_MAX = 600
COMMAND_MAX = 1000
HOURLY = {'unit': 'hour', 'n': 1}  # a routine's own rhythm (Spam cleanup): every hour at at's minute
HOURS_MAX = 12  # every n hours, n at most this (Second-hand finds: every 3)


def ensure(db):
    db.executescript('''
      CREATE TABLE IF NOT EXISTS routines(
        id TEXT PRIMARY KEY,name TEXT NOT NULL,instructions TEXT NOT NULL,rule TEXT NOT NULL,anchor TEXT NOT NULL,
        at TEXT NOT NULL,state TEXT NOT NULL DEFAULT 'on',work INTEGER NOT NULL DEFAULT 0,version INTEGER NOT NULL DEFAULT 1,
        next_due TEXT,created_at TEXT NOT NULL,updated_at TEXT NOT NULL);
      CREATE TABLE IF NOT EXISTS routine_runs(
        id TEXT PRIMARY KEY,routine_id TEXT NOT NULL,period TEXT NOT NULL,version INTEGER NOT NULL,state TEXT NOT NULL,
        result TEXT,why TEXT,error TEXT,started_at TEXT NOT NULL,admitted_at TEXT,finished_at TEXT,UNIQUE(routine_id,period));
      CREATE INDEX IF NOT EXISTS routine_runs_routine ON routine_runs(routine_id,started_at);
      CREATE INDEX IF NOT EXISTS routine_runs_active ON routine_runs(started_at) WHERE state='running';
    ''')
    have = {r[1] for r in db.execute('PRAGMA table_info(routines)')}
    # added after the first release (#916; name_check: Edit; why: patterns; recipe: the Machine's; trigger and watch:
    # a routine that runs when something happens, machine/routines/triggers.py; skill: the one it follows, Run when on a skill;
    # todo: the to-do it was asked in; until: its last day)
    for column in ('origin', 'accepted_at', 'old_job', 'name_check', 'steps', 'why', 'recipe', 'trigger', 'watch', 'skill', 'waiting', 'todo', 'until'):
        if column not in have:
            db.execute(f'ALTER TABLE routines ADD COLUMN {column} TEXT')
    have = {r[1] for r in db.execute('PRAGMA table_info(routine_runs)')}
    # trial: Try it's words; used: skills it followed; steps it ran with, data: Get data's output; recipe: what the recipe
    # did; events: the messages that started a trigger's run; tries: how often it was started again, retry_at: from when it
    # may start again (the owner's time; empty: the owner pressed, at once), None once it runs (again()); draft: what it drafted
    # (its report's own fields), until its to-do is made (keep_draft)
    for column in ('trial', 'used', 'steps', 'data', 'recipe', 'events', 'tries', 'retry_at', 'draft'):
        if column not in have:
            db.execute(f'ALTER TABLE routine_runs ADD COLUMN {column} TEXT')
    routine_changes.ensure(db)  # a lasting change learned from a note on one of its to-dos
    for r in db.execute("SELECT id,name,instructions FROM routines WHERE state!='stopped' AND coalesce(name_check,'')!='owner'").fetchall():  # a long placeholder made before gets short
        short = name_of(r[2])
        if short and r[1] != short and r[1] == _long_name_of(r[2]):
            db.execute('UPDATE routines SET name=? WHERE id=?', (short, r[0]))


# --- words -------------------------------------------------------------------------------------------------------------

_AT = re.compile(r'\b(?:at|om|à|um|a las|alle|às)\s+(\d{1,2})(?:[:.h](\d{2}))?\s*(am|pm|a\.m\.|p\.m\.|h|uur|uhr)?\b'
                 r'|\b(\d{1,2})(?::(\d{2}))?\s*(am|pm)\b', re.I)
_PARTS = {'morning': '08:00', 'noon': '12:00', 'afternoon': '14:00', 'evening': '18:00', 'night': '21:00'}
_PART = re.compile(r'\b(?:in the |every |each )?(morning|noon|afternoon|evening|night)\b', re.I)


def clean_at(value):
    """'HH:MM' on a 24-hour clock, or ValueError."""
    m = re.fullmatch(r'(\d{1,2}):(\d{2})', str(value or '').strip())
    if not m or int(m.group(1)) > 23 or int(m.group(2)) > 59:
        raise OwnerError('Pick a time like 9:00')
    return f'{int(m.group(1)):02d}:{m.group(2)}'


def read_at(text):
    """(the time of day in the words as 'HH:MM' or None, the words without it)."""
    s = str(text or '')
    m = _AT.search(s)
    if m:
        hour = int(m.group(1) or m.group(4))
        minute = int(m.group(2) or m.group(5) or 0)
        half = (m.group(3) or m.group(6) or '').lower().replace('.', '')
        if half == 'pm' and hour < 12:
            hour += 12
        elif half == 'am' and hour == 12:
            hour = 0
        if hour <= 23 and minute <= 59:
            return f'{hour:02d}:{minute:02d}', ' '.join((s[:m.start()] + ' ' + s[m.end():]).split())
    m = _PART.search(s)  # "every morning" also says daily: the words stay for the rhythm (read drops what's left)
    return (_PARTS[m.group(1).lower()] if m else None), s


def read(text, today):
    """A routine in the owner's words ("every Monday at 9 sum up last week's open deals"): {'rule', 'anchor', 'at',
    'instructions'}, or ValueError saying what is missing."""
    words = ' '.join(str(text or '').split())
    if not words:
        raise OwnerError('Say what it should do and when, like every Monday at 9, sum up my open deals')
    at, rest = read_at(words)
    every = read_hours(rest)
    got = {'rule': {'unit': 'hour', 'n': every}, 'anchor': today, 'rest': _HOURS.sub(' ', rest, count=1)} if every else recurring.parse(rest, today)
    if not got:
        raise OwnerError('Say when it should run, like every Monday at 9 or every weekday morning')
    instructions = re.sub(r'^(?:(?:in the|on|at) )?(?:morning|noon|afternoon|evening|night)\b|\b(?:in the |at )?(?:morning|noon|afternoon|evening|night)$',
                          '', got['rest'].strip(' ,.;:-'), flags=re.I).strip(' ,.;:-')
    instructions = instructions[:1].upper() + instructions[1:]
    if len(instructions) < 4:
        raise OwnerError('Say what it should do, like sum up my open deals')
    return {'rule': got['rule'], 'anchor': got['anchor'], 'at': at or DEFAULT_AT, 'instructions': instructions[:INSTRUCTIONS_MAX]}


def _first(instructions):
    return re.split(r'(?<=[.!?])\s', ' '.join(str(instructions or '').split()), maxsplit=1)[0].rstrip('.!?')


def name_of(instructions):
    """A routine's name until its first run gives it one: the start of its first sentence, short enough for a phone's
    row (short_name). The run that names it recognizes it as this placeholder (needs_name)."""
    return short_name(_first(instructions), PLACEHOLDER_MAX)


def _long_name_of(instructions):
    """The placeholder before it was short: the first sentence, at most NAME_MAX characters (names made before)."""
    first = _first(instructions)
    if len(first) > NAME_MAX:
        first = first[:NAME_MAX - 1].rsplit(' ', 1)[0] + '…'
    return first[:1].upper() + first[1:]


def placeholder(row):
    """Its name is still the one made from its words, never one a run or the owner gave it."""
    return row['name'] in (name_of(row['instructions']), _long_name_of(row['instructions']))


# --- dates -------------------------------------------------------------------------------------------------------------

def hourly(rule):
    return isinstance(rule, dict) and rule.get('unit') == 'hour'


def hours(rule):
    """Hours between two runs of an hourly rhythm (1 to HOURS_MAX)."""
    try:
        n = int(rule.get('n') or 1)
    except (TypeError, ValueError, AttributeError):
        n = 1
    return min(max(n, 1), HOURS_MAX)


def clean_rule(rule):
    """recurring.clean_rule, and the routine's own hourly rhythm ('hourly' or HOURLY, or every n hours)."""
    if rule == 'hourly':
        return dict(HOURLY)
    return {'unit': 'hour', 'n': hours(rule)} if hourly(rule) else recurring.clean_rule(rule)


_HOURS = re.compile(r'\b(?:every|each|elke|elk|alle|jede|toutes les|tous les|cada|a cada|ogni)\s+(?:(\d{1,2})\s+)?'
                    r'(?:hours?|uur|uren|stunden?|heures?|horas?|ore|ora)\b|\bhourly\b|\bstündlich\b', re.I)


def read_hours(text):
    """Every n hours in the owner's words ("every 3 hours", "hourly", "elke 2 uur"): n, or None."""
    m = _HOURS.search(str(text or ''))
    if not m:
        return None
    n = int(m.group(1) or 1)
    return n if 1 <= n <= HOURS_MAX else None


def _slot(now_local, at, n=1):
    """The newest slot at or before now: this hour's at-minute, or the last hour's; every n hours, counted from at's
    hour (every 3 hours at 7:30: 7:30, 10:30, 13:30, ...)."""
    slot = now_local.replace(minute=int(at[3:5]), second=0, microsecond=0)
    slot = slot if slot <= now_local else slot - dt.timedelta(hours=1)
    while (slot.hour - int(at[:2])) % n:
        slot -= dt.timedelta(hours=1)
    return slot


def first_due(rule, anchor, at, now_local):
    """The routine's first date: its anchor, or the next date of its rhythm when the anchor's time already passed. An
    hourly one: its next slot, a local time."""
    if hourly(rule):
        return _slot(now_local, at, hours(rule)) + dt.timedelta(hours=hours(rule))
    today = now_local.date()
    if anchor > today or (anchor == today and not _past(now_local, at)):
        return anchor
    day = recurring.next_after(rule, anchor, today - dt.timedelta(days=1))  # its first date from today on
    return recurring.next_after(rule, anchor, today) if day == today and _past(now_local, at) else day


def _past(now_local, at):
    return now_local.strftime('%H:%M') >= at


def due_period(row, now_local):
    """The period a routine runs for now (a date, as 'YYYY-MM-DD'), or None. Missed dates don't stack: the newest one
    that is due runs, once."""
    if row['state'] != 'on' or not row['next_due'] or routine_triggers.of(row):
        return None
    if hourly(json.loads(row['rule'])):  # its newest slot once due: missed hours don't stack either
        if 'T' in row['next_due'] and now_local < dt.datetime.fromisoformat(row['next_due']):
            return None
        return _slot(now_local, row['at'], hours(json.loads(row['rule']))).isoformat(timespec='minutes')
    rule, anchor, due = json.loads(row['rule']), dt.date.fromisoformat(row['anchor']), dt.date.fromisoformat(row['next_due'][:10])  # [:10]: from hourly
    today = now_local.date()
    last = row['until'] or '9999'
    if due > today or (due == today and not _past(now_local, row['at'])) or due.isoformat() > last:
        return None
    newest = due
    while True:
        later = recurring.next_after(rule, anchor, newest)
        if later > today or (later == today and not _past(now_local, row['at'])) or later.isoformat() > last:
            return newest.isoformat()
        newest = later


# --- routines ----------------------------------------------------------------------------------------------------------

def room(db):
    """OwnerError when the owner has as many routines as fit; those turned on for them don't count."""
    if db.execute("SELECT count(*) FROM routines WHERE state IN ('on','paused') AND coalesce(json_extract(why,'$.kind'),'')!='default'").fetchone()[0] >= MAX_ROUTINES:
        raise OwnerError('You have 20 routines. Stop one before you add another.')


def short_name(text, most=SHORT_MAX):
    """A name that fits a phone's row: at most SHORT_MAX characters (most), cut at a word."""
    words = ' '.join(str(text or '').split()).strip(' .,:;-')
    if len(words) > most:
        words = words[:most + 1].rsplit(' ', 1)[0] if ' ' in words[:most + 1] else words[:most]
    words = words.strip(' .,:;-&')
    return words[:1].upper() + words[1:]


def clean_steps(steps):
    """The owner's script steps as kept: {'get': {command, cwd, timeout}, 'check': {command, timeout}}, each only when
    it has a command; None for none. A command is one line, split like a shell would (no pipes or variables)."""
    out = {}
    for kind in ('get', 'check'):
        step = (steps or {}).get(kind) if isinstance(steps, dict) else None
        command = ' '.join(str((step or {}).get('command') or '').split())[:COMMAND_MAX] if isinstance(step, dict) else ''
        if not command:
            continue
        try:
            if not shlex.split(command):
                continue
        except ValueError:
            raise OwnerError('That command has an open quote') from None
        timeout = step.get('timeout') or STEP_TIMEOUT[kind]
        try:
            timeout = int(timeout)
        except (TypeError, ValueError):
            raise OwnerError('Say how long it may take in seconds, like 60') from None
        if not 1 <= timeout <= STEP_TIMEOUT_MAX:
            raise OwnerError('A step may take 1 to 600 seconds')
        out[kind] = {'command': command, 'timeout': timeout}
        cwd = ' '.join(str(step.get('cwd') or '').split())[:500]
        if kind == 'get' and cwd:
            out[kind]['cwd'] = cwd
    return out or None


def steps_of(row):
    """A routine's or a run's steps (clean_steps), or {}."""
    try:
        return json.loads(row['steps'] or 'null') or {}
    except (KeyError, IndexError, ValueError):
        return {}


def create(db, instructions, rule, anchor, at, now_local, stamp, name=None, work=False, origin=None, state='on', steps=None, why=None,
           trigger=None, todo=None, until=None):
    """A new routine; trigger (routine_triggers.read): one that runs when something happens, from what comes in next.
    todo: the to-do it was asked in; until: its last day (a date)."""
    if state in ('on', 'trying') and (why or {}).get('kind') != DEFAULT:
        room(db)
    rule, at = clean_rule(routine_triggers.DAILY if trigger else rule), clean_at(at or ('09:00' if trigger else None))
    anchor = anchor if hourly(rule) else recurring.anchor_for(rule, anchor)  # a weekdays routine never starts on a weekend
    steps = clean_steps(steps)
    instructions = _words(instructions, steps)
    rid = uuid.uuid4().hex
    db.execute('INSERT INTO routines(id,name,instructions,rule,anchor,at,state,work,next_due,origin,accepted_at,steps,why,trigger,watch,todo,until,created_at,updated_at) '
               'VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
               (rid, (name or name_of(instructions) or 'Get data')[:NAME_MAX], instructions, json.dumps(rule), anchor.isoformat(), at, state,
                int(bool(work)), first_due(rule, anchor, at, now_local).isoformat() if state == 'on' and not trigger else None, origin,
                stamp if state == 'on' else None, json.dumps(steps) if steps else None,
                json.dumps(why) if why else None, json.dumps(trigger) if trigger else None,
                json.dumps(_from_now(db, {})) if trigger else None, todo, until.isoformat() if until else None, stamp, stamp))
    return rid


def first_todo(db, routine_id, suggestion_id):
    """The first to-do of a routine that was turned on for them (machine/routines/defaults.py), kept once."""
    db.execute("UPDATE routines SET why=json_set(why,'$.todo',?) WHERE id=? AND json_extract(why,'$.kind')='default' AND json_extract(why,'$.todo') IS NULL",
               (suggestion_id, routine_id))


def set_until(db, routine_id, until, now_local, stamp):
    """Its last day (a date), or None for no end."""
    row = get(db, routine_id, OWN)
    if until and until < now_local.date():
        raise OwnerError('That end date has passed')
    db.execute('UPDATE routines SET until=?,updated_at=? WHERE id=?', (until.isoformat() if until else None, stamp, row['id']))


def ended(row, now_local):
    """Its last day is behind it: no date of its rhythm is left up to `until`."""
    if not row['until']:
        return False
    due = row['next_due'][:10] if row['next_due'] and not routine_triggers.of(row) else ''
    return max(due, now_local.date().isoformat()) > row['until']


def end_passed(db, now_local, stamp):
    """Routines past their last day pause, with their results. Returns how many."""
    rows = [r['id'] for r in db.execute("SELECT * FROM routines WHERE state='on' AND until IS NOT NULL").fetchall()
            if ended(r, now_local) and not due_period(r, now_local)]
    for rid in rows:
        db.execute("UPDATE routines SET state='paused',updated_at=? WHERE id=? AND state='on'", (stamp, rid))
    return len(rows)


def ended_since(db, since, today):
    """The names of routines that paused because their last day passed, since `since`: a line in the morning summary."""
    return [r['name'] for r in db.execute("SELECT name FROM routines WHERE state='paused' AND until IS NOT NULL AND until<? AND updated_at>=? ORDER BY updated_at",
                                          (today, since))]


def newest_event(db):
    """The newest message's id: a trigger looks only at what comes in after it (0 with no messages yet)."""
    try:
        return db.execute('SELECT max(id) FROM events').fetchone()[0] or 0
    except sqlite3.OperationalError:  # no events table (a store without sources)
        return 0


def _due(row, now_local):
    """Its next date from now on, or None for a trigger routine (it has none)."""
    if routine_triggers.of(row):
        return None
    return first_due(json.loads(row['rule']), dt.date.fromisoformat(row['anchor']), row['at'], now_local).isoformat()


def _from_now(db, watch):
    """A watch that looks from now on: from the newest message, and with no last look yet, so its first look comes
    right away (machine.app.routines.routines_watch_due) and sets when it looked: what changed before that, while it was paused
    or not there yet, never starts it."""
    return {**watch, 'seen': newest_event(db), 'looked': None, 'replies': {}}


def _watch_from_now(db, row):
    """A trigger routine added or resumed looks only at what comes in from now on (its watch, from the newest message)."""
    if routine_triggers.of(row):
        db.execute('UPDATE routines SET watch=? WHERE id=?', (json.dumps(_from_now(db, routine_triggers.watch_of(row))), row['id']))


def change_trigger(db, routine_id, trigger, stamp):
    """Change when to something that happens (routine_triggers.read): it runs on what comes in from now on, no longer on
    a rhythm. The same trigger again keeps where it was."""
    row = get(db, routine_id, OWN)
    old = routine_triggers.of(row) or {}
    if 'cap' in old and 'cap' not in trigger:  # new words keep the runs a day the owner picked
        trigger = {**trigger, 'cap': old['cap']}
    if old == trigger:
        return
    db.execute('UPDATE routines SET trigger=?,watch=?,rule=?,next_due=NULL,updated_at=? WHERE id=?',
               (json.dumps(trigger), json.dumps(_from_now(db, routine_triggers.watch_of(row))), json.dumps(routine_triggers.DAILY),
                stamp, row['id']))


def set_cap(db, routine_id, cap, stamp):
    """Change when on a trigger routine: the runs it starts a day at most (0: no limit). Raised past what ran today, it
    starts again at once."""
    row = get(db, routine_id, OWN)
    trigger = routine_triggers.of(row)
    if not trigger:
        raise OwnerError('Only a routine that runs when something happens has a daily limit')
    watch = {**routine_triggers.watch_of(row), 'full': '', 'skipped': 0, 'spent': False}
    db.execute('UPDATE routines SET trigger=?,watch=?,updated_at=? WHERE id=?',
               (json.dumps({**trigger, 'cap': routine_triggers.clean_cap(cap)}), json.dumps(watch), stamp, row['id']))


def _words(instructions, steps=None):
    """What a routine does, in one line; none only when Get data's output is the result."""
    instructions = ' '.join(str(instructions or '').split())[:INSTRUCTIONS_MAX]
    if len(instructions) < 4 and not (not instructions and (steps or {}).get('get')):
        raise OwnerError('Say what it should do, like sum up my open deals')
    return instructions


def get(db, routine_id, states=LIVE):
    row = db.execute('SELECT * FROM routines WHERE id=?', (str(routine_id or ''),)).fetchone()
    if not row or row['state'] not in states:
        raise OwnerError('That routine is gone')
    return row


def change_when(db, routine_id, rule, anchor, at, now_local, stamp):
    """A new rhythm and time; a routine that ran when something happened runs on it from now on instead."""
    row = get(db, routine_id, OWN)
    rule, at = clean_rule(rule), clean_at(at)
    anchor = anchor if hourly(rule) else recurring.anchor_for(rule, anchor)
    db.execute('UPDATE routines SET rule=?,anchor=?,at=?,next_due=?,trigger=NULL,watch=NULL,updated_at=? WHERE id=?',
               (json.dumps(rule), anchor.isoformat(), at, first_due(rule, anchor, at, now_local).isoformat(), stamp, row['id']))


def clean_name(name):
    """The owner's own name for a routine (Edit): one line, at most NAME_MAX characters."""
    name = ' '.join(str(name or '').split())
    if not name:
        raise OwnerError('Give it a name')
    if len(name) > NAME_MAX:
        raise OwnerError('Keep the name under 80 characters')  # NAME_MAX
    return name


def change_instructions(db, routine_id, instructions, stamp, steps=False, name=None):
    """Edit: what the routine does, in new words, its script steps (False: as they are) and its name (None: as it is).
    Its rhythm and its runs stay; a name made from the old words follows, unless the owner named it. A suggestion
    edits the same way before Add."""
    row = get(db, routine_id, OWN)
    steps = steps_of(row) if steps is False else clean_steps(steps)
    instructions = _words(instructions, steps)
    name = None if name is None else clean_name(name)
    name = None if name == row['name'] else name
    owned = row['name_check'] == OWNER_NAMED or name is not None
    made = not owned and placeholder(row)
    name = name or ((name_of(instructions) or row['name']) if made else row['name'])
    db.execute('UPDATE routines SET name=?,instructions=?,steps=?,waiting=NULL,version=version+1,name_check=?,updated_at=?,recipe=? WHERE id=?',
               (name[:NAME_MAX], instructions, json.dumps(steps) if steps else None, OWNER_NAMED if owned else None if made else '1', stamp,
                row['recipe'] if instructions == row['instructions'] else None, row['id']))  # new words: a new recipe


def needs_name(row):
    """A routine the owner made has the start of its words as a placeholder name until its first run gives it a short
    one (no model call of its own); after Edit, the next run keeps its name unless it no longer fits. One the owner
    named stays."""
    return row['name_check'] != OWNER_NAMED and (row['name_check'] == '1' or placeholder(row))


def rename(db, routine_id, name, stamp):
    """The owner's own name for a new one on trial (Change, like Edit's name): no run renames it. The same name is no
    change."""
    row = get(db, routine_id, LIVE + ('trying',))
    name = clean_name(name)
    if name != row['name']:
        db.execute('UPDATE routines SET name=?,name_check=?,updated_at=? WHERE id=?', (name, OWNER_NAMED, stamp, row['id']))


def retitle(db, routine_id, name, stamp):
    """A name the code made (from a template's setup) follows a change of that setup; it stays the code's own name."""
    db.execute('UPDATE routines SET name=?,updated_at=? WHERE id=?', (clean_name(name), stamp, routine_id))


def named(db, routine_id, name, stamp):
    """A run's short name for its routine (routine_result name), taken only when the routine asked for one."""
    row = db.execute('SELECT * FROM routines WHERE id=?', (routine_id,)).fetchone()
    name = short_name(name)
    if row and needs_name(row) and len(name) >= 2:
        db.execute('UPDATE routines SET name=?,name_check=NULL,updated_at=? WHERE id=?', (name, stamp, routine_id))


def kept(db, routine_id):
    """A routine's words, rhythm and state, for that Undo."""
    row = db.execute('SELECT name,instructions,rule,anchor,at,"trigger",state FROM routines WHERE id=?', (routine_id,)).fetchone()
    if not row:
        raise ValueError('That routine is gone')
    return dict(row)


def put_back(db, routine_id, before, now_local, stamp):
    db.execute('UPDATE routines SET name=:name,instructions=:instructions,rule=:rule,anchor=:anchor,at=:at,"trigger"=:trigger,state=:state,'
               'updated_at=:stamp WHERE id=:id', {**before, 'stamp': stamp, 'id': routine_id})
    row = db.execute('SELECT * FROM routines WHERE id=?', (routine_id,)).fetchone()
    db.execute('UPDATE routines SET next_due=? WHERE id=?', (_due(row, now_local) if row['state'] == 'on' else None, routine_id))


def set_state(db, routine_id, state, now_local, stamp):
    """Pause, resume ('on') or stop. Resuming starts from the next date, never with what was missed while paused."""
    if state not in STATES:
        raise ValueError('Unknown state')
    trying = db.execute("SELECT id FROM routines WHERE id=? AND state='trying'", (str(routine_id or ''),)).fetchone()
    if trying and state == 'stopped':  # Cancel on a new one's test run: it was never kept
        return _drop(db, trying['id'])
    row = get(db, routine_id, LIVE + ('suggested',) if state == 'stopped' else LIVE)  # No thanks on a suggestion stops it
    due = row['next_due']
    if state == 'on' and row['state'] != 'on':
        due = _due(row, now_local)
        _watch_from_now(db, row)  # a trigger never starts on what came in while it was paused
        if ended({**dict(row), 'next_due': due}, now_local):  # resumed after its last day: no end any more
            db.execute('UPDATE routines SET until=NULL WHERE id=?', (row['id'],))
    db.execute('UPDATE routines SET state=?,next_due=?,updated_at=? WHERE id=?', (state, due, stamp, row['id']))


# --- runs --------------------------------------------------------------------------------------------------------------

NEEDS = 'needs:'  # a run's error: the source it lacks, as Connections names it


def waiting_reason(error):
    return 'Waiting for a connection.' if str(error or '').startswith(NEEDS) else {
        'skill_off': 'Waiting for the skill. Turn it on in Learning, Skills.',
        'get_data': 'Waiting for Get data. Check the command and its folder in Advanced: script steps.',
        'check': 'Waiting for Check. Check the command in Advanced: script steps.',
        'secondhand_setup': 'Waiting for a search page. Choose Change search and paste the page address.',
    }.get(error)


def _missing(db, row, error):
    if error == 'skill_off':
        return row['skill'] and not db.execute("SELECT 1 FROM skills WHERE id=? AND status='on'", (row['skill'],)).fetchone()
    if error == 'secondhand_setup':
        return not secondhand.search(db, row['id'])
    step = steps_of(row).get('get' if error == 'get_data' else 'check')
    if not step:
        return False
    cwd = Path(os.path.expanduser(step.get('cwd') or '~'))
    command = shlex.split(step['command'])[0]
    if not cwd.is_dir() or not os.access(cwd, os.X_OK):
        return True
    if os.path.dirname(command):
        return not shutil.which(str(cwd / command))
    return not shutil.which(command)


def refresh_waits(db, lacks=None, stamp=None):
    """Two consecutive real runs of these instructions. Keep one notice per incident across restarts.
    Never change the owner's on/off choice, schedule or trigger cursor. One run is enough for a source that isn't there (lacks: ask_connect.need): that
    gives no notice, and once it is there the run it stopped goes again, once."""
    notices = []
    for row in db.execute("SELECT id,name,skill,steps,version,waiting FROM routines WHERE state='on'").fetchall():
        runs = db.execute("SELECT error,state FROM routine_runs WHERE routine_id=? AND version=? AND state!='running' "
                          "AND period NOT LIKE 'test:%' AND period NOT LIKE 'sort:%' ORDER BY started_at DESC,rowid DESC LIMIT 2",
                          (row['id'], row['version'])).fetchall()
        if runs and str(runs[0]['error'] or '').startswith(NEEDS) or str(row['waiting'] or '').startswith(NEEDS):
            error = runs[0]['error'] if runs and runs[0]['state'] == 'failed' and str(runs[0]['error'] or '').startswith(NEEDS) else None
            waiting = error if error and lacks and lacks(error.removeprefix(NEEDS)) is not None else None
            if waiting != row['waiting']:
                db.execute('UPDATE routines SET waiting=? WHERE id=?', (waiting, row['id']))
            if error and lacks and not waiting and not db.execute("SELECT 1 FROM routine_runs WHERE routine_id=? AND state='running'", (row['id'],)).fetchone():
                last = last_id(db, row['id'])
                if back := begin(db, row['id'], 'now:back:' + last, stamp):  # with the messages that had started it
                    db.execute('UPDATE routine_runs SET events=(SELECT events FROM routine_runs WHERE id=?) WHERE id=?', (last, back))
            continue
        error = runs[0]['error'] if len(runs) == 2 and runs[0] == runs[1] and runs[0]['state'] == 'failed' else None
        waiting = error if waiting_reason(error) and _missing(db, row, error) else None
        if waiting != row['waiting']:
            db.execute('UPDATE routines SET waiting=? WHERE id=?', (waiting, row['id']))
            if waiting:
                notices.append((row['id'], row['name'], waiting))
    return notices


def last_id(db, routine_id):
    """The run that ended last, by which the one that goes again is told from any other."""
    return db.execute("SELECT id FROM routine_runs WHERE routine_id=? AND state!='running' AND period NOT LIKE 'test:%' AND period NOT LIKE 'sort:%' ORDER BY started_at DESC,rowid DESC LIMIT 1", (routine_id,)).fetchone()[0]


def running(db):
    """Runs not over yet, oldest first: admitted ones (admitted_at, the Gateway runs their turn) and waiting ones."""
    return db.execute("SELECT r.*,t.name,t.instructions,t.name_check,t.state AS routine_state,t.recipe AS routine_recipe,t.skill AS routine_skill,t.next_due FROM routine_runs r "
                      "JOIN routines t ON t.id=r.routine_id WHERE r.state='running' "
                      "AND (t.waiting IS NULL OR r.admitted_at IS NOT NULL OR r.result IS NOT NULL OR r.why IS NOT NULL "
                      "OR r.period LIKE 'now:%' OR r.period LIKE 'test:%') ORDER BY r.started_at").fetchall()


def begin(db, routine_id, period, stamp, now_local=None):
    """A run for (routine, period), or None when that period has one already (it never runs twice). A scheduled period
    moves the routine's next date past it in the same transaction, never back."""
    row = get(db, routine_id, LIVE + ('sorting', 'trying', FIRST))
    run_id = uuid.uuid4().hex
    made = db.execute('INSERT OR IGNORE INTO routine_runs(id,routine_id,period,version,state,started_at,steps) VALUES(?,?,?,?,?,?,?)',
                      (run_id, row['id'], period, row['version'], 'running', stamp, row['steps'])).rowcount
    if period.startswith(('now:', 'sort:', 'test:', 'event:')):
        pass  # no date of its rhythm
    elif 'T' in period:  # an hourly slot: the next one
        nxt = (dt.datetime.fromisoformat(period) + dt.timedelta(hours=hours(json.loads(row['rule'])))).isoformat()
        db.execute('UPDATE routines SET next_due=? WHERE id=? AND (next_due IS NULL OR next_due<?)', (nxt, row['id'], nxt))
    else:
        after = dt.date.fromisoformat(period)
        nxt = recurring.next_after(json.loads(row['rule']), dt.date.fromisoformat(row['anchor']), after)
        db.execute('UPDATE routines SET next_due=? WHERE id=? AND (next_due IS NULL OR next_due<?)', (nxt.isoformat(), row['id'], nxt.isoformat()))
    return run_id if made else None


def run_now(db, routine_id, stamp):
    """Run now: one at a time per routine. On a suggestion it is Run again: a test run of its words now (dry, shown in
    place of its preview, kept as its first result on Add), one per press."""
    row = get(db, routine_id, OWN)
    if row['state'] == 'suggested' or routine_triggers.of(row):  # a trigger's: a test against history
        return try_words(db, row['id'], row['instructions'], stamp)
    for run in db.execute("SELECT id,retry_at FROM routine_runs WHERE routine_id=? AND state='running'", (row['id'],)).fetchall():
        if not run['retry_at']:
            raise OwnerError('It’s running already')
        db.execute("UPDATE routine_runs SET retry_at='' WHERE id=?", (run['id'],))  # it was to be tried again later: now
        return run['id']
    return begin(db, row['id'], 'now:' + stamp, stamp)


def again(db, run_id, error, now_local, rests=False):
    """A run that ended through no fault of its own (AGAIN_FOR) waits to be tried again, while that is still of use: the same
    day, before its next date. True when it does. It stays the one run of its date (routine_id, period) and gets a new id, so a
    turn that was only thought to be over reports to a run that is no more: one date never has two results.
    `rests`: its AI does, at a limit or without a sign-in: no try is used up, it goes on once that is over (App.routine_held), that day."""
    row = db.execute('SELECT r.*,t.state AS routine_state,t.next_due FROM routine_runs r JOIN routines t ON t.id=r.routine_id WHERE r.id=?', (str(run_id),)).fetchone()
    tries = int(row['tries'] or 0) if row else 0
    if not row or tries >= AGAIN_FOR.get(error, 0) and not rests or row['trial'] is not None or str(row['period']).startswith(('test:', 'sort:')):
        return False
    at = (now_local + dt.timedelta(minutes=AGAIN[min(tries, 2) if rests else tries])).replace(microsecond=0)
    if at.date() != now_local.date() or not of_use(row, at):
        return False
    return bool(db.execute("UPDATE routine_runs SET id=?,tries=?,retry_at=?,error=?,admitted_at=NULL WHERE id=? AND state='running' AND result IS NULL AND why IS NULL",
                           (uuid.uuid4().hex, str(min(tries + 1, len(AGAIN))), at.isoformat(), error, str(run_id))).rowcount)


def of_use(run, at):
    """Whether a run may still be tried again at `at`: its routine is on, that day isn't over, and an hourly one's next slot isn't there."""
    if run['routine_state'] != 'on' and not str(run['period']).startswith('now:'):
        return False
    if run['retry_at'] and run['retry_at'][:10] != at.date().isoformat():
        return False
    return 'T' not in str(run['next_due'] or '') or 'T' not in str(run['period']) or at < dt.datetime.fromisoformat(run['next_due'])


def last_try(run):
    """Whether nothing comes after this try: our own engine leaves it to OpenClaw, where that is there."""
    return int(run['tries'] or 0) >= AGAIN_FOR.get(run['error'], len(AGAIN))


def run_again(db, routine_id, stamp):
    """Run again, on a routine's newest run when it didn't work: the same run (its date, the messages that started it), now."""
    row = get(db, routine_id)
    run = db.execute("SELECT * FROM routine_runs WHERE routine_id=? AND period NOT LIKE 'test:%' ORDER BY started_at DESC LIMIT 1", (row['id'],)).fetchone()
    if not run or run['state'] != 'failed' and not (run['state'] == 'running' and run['retry_at']):
        raise OwnerError('It’s running already' if run and run['state'] == 'running' else 'There’s nothing to run again')
    db.execute("UPDATE routine_runs SET id=?,state='running',tries=NULL,retry_at='',started_at=?,admitted_at=NULL,finished_at=NULL,"
               'result=NULL,why=NULL,error=NULL,data=NULL,recipe=NULL WHERE id=?', (uuid.uuid4().hex, stamp, run['id']))


# --- test runs (dry: shown, never kept until Add or Save) ----------------------------------------------------------------

def is_test(run):
    return str(run['period']).startswith('test:')


def _drop(db, routine_id):
    db.execute('DELETE FROM routine_runs WHERE routine_id=?', (routine_id,))
    db.execute("DELETE FROM routines WHERE id=? AND state='trying'", (routine_id,))


def first_run(db, routine_id, event_ids, stamp):
    """The one run of a routine in state FIRST, with the messages that started it, if any."""
    run_id = begin(db, routine_id, 'event:first:' + stamp, stamp)
    if run_id and event_ids:
        db.execute('UPDATE routine_runs SET events=? WHERE id=?', (json.dumps([int(i) for i in event_ids]), run_id))
    return run_id


def drop_first(db, routine_id):
    """One the owner never said yes to goes, with its run."""
    db.execute('DELETE FROM routine_runs WHERE routine_id IN (SELECT id FROM routines WHERE id=? AND state=?)', (routine_id, FIRST))
    db.execute('DELETE FROM routines WHERE id=? AND state=?', (routine_id, FIRST))


def one_side(db, routine_id):
    """The side a routine for work that comes back keeps to ('work' or 'personal', takeover_offer.py), or None."""
    row = db.execute('SELECT why FROM routines WHERE id=?', (str(routine_id or ''),)).fetchone()
    why = json.loads(row['why'] or 'null') or {} if row else {}
    return why.get('area') if why.get('kind') == 'takeover' else None


def drop_offer(db, routine_id):
    """A suggestion the owner never added leaves with its words."""
    db.execute("DELETE FROM routine_runs WHERE routine_id IN (SELECT id FROM routines WHERE id=? AND accepted_at IS NULL AND state IN ('suggested','stopped'))", (routine_id,))
    db.execute("DELETE FROM routines WHERE id=? AND accepted_at IS NULL AND state IN ('suggested','stopped')", (routine_id,))


def try_new(db, instructions, rule, anchor, at, now_local, stamp, steps=None, trigger=None, skill=None):
    """Add on the page: a new routine's test run first (a trigger's: a test against history). It waits as 'trying' (one
    at a time) until Add or Cancel. skill ({id, name}): the skill it follows, which names it too."""
    for old in db.execute("SELECT id FROM routines WHERE state='trying'").fetchall():
        _drop(db, old['id'])
    rid = create(db, instructions, rule, anchor, at, now_local, stamp, state='trying', steps=steps, trigger=trigger)
    if skill:
        db.execute('UPDATE routines SET skill=?,name=?,name_check=? WHERE id=?', (skill['id'], skill['name'][:NAME_MAX], OWNER_NAMED, rid))
    return rid, begin(db, rid, 'test:' + stamp, stamp)


def try_words(db, routine_id, instructions, stamp, steps=False):
    """Try it: a test run of new words (and script steps; False: as they are), one per press. A new one's ('trying')
    change with it; a kept routine's stay as they are, the words and steps go with the run (trial) until Save."""
    row = get(db, routine_id, OWN + ('trying',))
    steps = steps_of(row) if steps is False else clean_steps(steps)
    instructions = _words(instructions, steps)
    kept = json.dumps(steps) if steps else None
    if db.execute("SELECT 1 FROM routine_runs WHERE routine_id=? AND state='running'", (row['id'],)).fetchone():
        raise OwnerError('It’s running already')
    db.execute("DELETE FROM routine_runs WHERE routine_id=? AND period LIKE 'test:%'", (row['id'],))  # only the newest try shows
    if row['state'] == 'trying':  # its name follows its words, unless the owner named it (rename)
        db.execute('UPDATE routines SET name=?,instructions=?,steps=?,updated_at=?,recipe=? WHERE id=?',
                   (row['name'] if row['name_check'] == OWNER_NAMED else (name_of(instructions) or row['name'])[:NAME_MAX], instructions, kept, stamp,
                    row['recipe'] if instructions == row['instructions'] else None, row['id']))
        return begin(db, row['id'], 'test:' + stamp, stamp)
    run_id = uuid.uuid4().hex
    db.execute("INSERT INTO routine_runs(id,routine_id,period,version,state,started_at,trial,steps) VALUES(?,?,?,?,'running',?,?,?)",
               (run_id, row['id'], 'test:' + stamp, row['version'], stamp, instructions, kept))
    return run_id


def on_message(run):
    """A trigger's test run on one past message (try_on), where its other test runs only list what would have started it."""
    return str(run['period']).startswith('test:on:')


def try_on(db, routine_id, event_id, stamp):
    """Try it on a past message: a real run of a trigger routine, shown and never kept, on a message its test against
    history found. That test's list stays, so the next one can be tried too."""
    row = get(db, routine_id, OWN + ('trying',))
    if db.execute("SELECT 1 FROM routine_runs WHERE routine_id=? AND state='running'", (row['id'],)).fetchone():
        raise OwnerError('It’s running already')
    tests = db.execute("SELECT period,events FROM routine_runs WHERE routine_id=? AND period LIKE 'test:%'", (row['id'],)).fetchall()
    if event_id not in [i for t in tests if not on_message(t) for i in run_events(t)]:
        raise OwnerError('Test it against your history first')
    db.execute("DELETE FROM routine_runs WHERE routine_id=? AND period LIKE 'test:on:%'", (row['id'],))
    run_id = uuid.uuid4().hex
    db.execute("INSERT INTO routine_runs(id,routine_id,period,version,state,started_at,trial,steps,events) VALUES(?,?,?,?,'running',?,?,?,?)",
               (run_id, row['id'], 'test:on:' + stamp, row['version'], stamp, row['instructions'], row['steps'], json.dumps([event_id])))
    return run_id


def found(db, run_id, event_ids):
    """The messages a test against history found, newest first: what Try it can run on (try_on)."""
    db.execute('UPDATE routine_runs SET events=? WHERE id=?', (json.dumps(event_ids), str(run_id)))


def _try_next(tests):
    """The message Try it runs on next: the newest its test against history found, then the one after the last tried, or
    the same one when that run failed."""
    found = next((run_events(t) for t in tests if not on_message(t) and t['state'] == 'ready'), [])
    tried = run_events(tests[0]) if tests and on_message(tests[0]) else []
    step = 0 if tests and tests[0]['state'] == 'failed' else 1
    return found[(found.index(tried[0]) + step) % len(found)] if found and tried and tried[0] in found else next(iter(found), None)


def keep_test(db, routine_id, saved=None):
    """Add or Save: a test run of what is kept (saved: the routine's row after Save) becomes its newest result; any
    other test run goes. A trigger's test against history never becomes a result: it ran nothing."""
    row = db.execute('SELECT trigger FROM routines WHERE id=?', (str(routine_id),)).fetchone()
    if row and routine_triggers.of(row):
        db.execute("DELETE FROM routine_runs WHERE routine_id=? AND period LIKE 'test:%'", (str(routine_id),))
        return
    for run in db.execute("SELECT id,trial,steps FROM routine_runs WHERE routine_id=? AND period LIKE 'test:%'", (routine_id,)).fetchall():
        if saved is None or (run['trial'] == saved['instructions'] and steps_of(run) == steps_of(saved)):
            db.execute("UPDATE routine_runs SET period='now:'||substr(period,6),trial=NULL WHERE id=?", (run['id'],))
        else:
            db.execute('DELETE FROM routine_runs WHERE id=?', (run['id'],))


def admitted(db, run_id, stamp):
    db.execute("UPDATE routine_runs SET admitted_at=?,retry_at=NULL WHERE id=? AND state='running'", (stamp, str(run_id)))


def recipe_ran(db, run_id, data, said=None):
    """What a run's recipe read (its turn reads it as data), or what failed (said): the turn then reads for itself."""
    db.execute("UPDATE routine_runs SET data=?,recipe=? WHERE id=? AND state='running'",
               (None if said else str(data)[:routine_recipe.DATA_MAX], json.dumps({'ok': not said, **({'said': said} if said else {})}), str(run_id)))


def recipe_kept(db, routine_id, recipe, stamp):
    """A recipe a run's turn wrote (clean already): kept for the next runs, its failures counted from 0."""
    db.execute('UPDATE routines SET recipe=? WHERE id=?', (json.dumps({**recipe, 'fails': 0, 'made_at': stamp}), str(routine_id)))


def recipe_failed(db, routine_id):
    """A recipe that didn't work this run: after routine_recipe.REPAIR_TRIES runs in a row without a repair, it goes."""
    row = db.execute('SELECT recipe FROM routines WHERE id=?', (str(routine_id),)).fetchone()
    if not row or not row['recipe']:
        return
    kept = json.loads(row['recipe'])
    kept['fails'] = int(kept.get('fails') or 0) + 1
    db.execute('UPDATE routines SET recipe=? WHERE id=?', (None if kept['fails'] >= routine_recipe.REPAIR_TRIES else json.dumps(kept), str(routine_id)))


def got_data(db, run_id, data):
    """Get data's output for a run that is still running: what its turn reads."""
    db.execute("UPDATE routine_runs SET data=? WHERE id=? AND state='running'", (str(data)[:DATA_MAX], str(run_id)))


def hold(db, run_id, text=None, nothing=False, why=None, used=None):
    """A result waiting for its Check: kept on the run, which stays running until the check finishes it."""
    text = str(text or '').strip()
    if not nothing and not text:
        raise ValueError('routine_result needs text (the result), or nothing: true with why')
    done = db.execute("UPDATE routine_runs SET result=?,why=?,used=? WHERE id=? AND state='running' AND result IS NULL AND why IS NULL",
                      (None if nothing else text[:RESULT_MAX], ' '.join(str(why or '').split())[:WHY_MAX] if nothing else None,
                       json.dumps(list(used)) if used else None, str(run_id))).rowcount
    if not done:
        raise ValueError('This routine run is over: end the turn')


def finish(db, run_id, state, stamp, result=None, why=None, error=None, used=None):
    """A run's end. Only a running run finishes, once; False when it wasn't running."""
    if state not in RUN_STATES[1:]:
        raise ValueError('Unknown run state')
    done = db.execute("UPDATE routine_runs SET state=?,result=?,why=?,error=?,used=?,finished_at=? WHERE id=? AND state='running'",
                      (state, (result or '')[:RESULT_MAX] or None, (why or '')[:WHY_MAX] or None, error,
                       json.dumps(list(used)) if used else None, stamp, str(run_id))).rowcount
    if done:
        rid = db.execute('SELECT routine_id FROM routine_runs WHERE id=?', (str(run_id),)).fetchone()[0]
        db.execute('DELETE FROM routine_runs WHERE routine_id=? AND id NOT IN (SELECT id FROM routine_runs WHERE routine_id=? '
                   'ORDER BY started_at DESC LIMIT ?)', (rid, rid, KEEP_RUNS))
    return bool(done)


def keep_draft(db, run_id, args):
    """What a run drafted (args: its report), kept on the run until its to-do is made (args None): a run or an app that is killed in
    between loses nothing."""
    kept = args and json.dumps({k: args[k] for k in ('text', 'title', 'draft', 'drafts') if args.get(k)})
    db.execute('UPDATE routine_runs SET draft=? WHERE id=?', (kept, str(run_id)))


def kept_drafts(db):
    """The runs that ended well and whose to-do was not made yet."""
    return [r[0] for r in db.execute("SELECT id FROM routine_runs WHERE draft IS NOT NULL AND state='ready'")]


def report(db, run_id, text=None, nothing=False, why=None, stamp=None, used=None):
    """The run's own result (routine_result): its text, or nothing new with why, and the skills it followed (used,
    names). ValueError when it isn't one."""
    text = str(text or '').strip()
    if not nothing and not text:
        raise ValueError('routine_result needs text (the result), or nothing: true with why')
    if not finish(db, run_id, 'nothing' if nothing else 'ready', stamp, result=None if nothing else text,
                  why=' '.join(str(why or '').split()) if nothing else None, used=used):
        raise ValueError('This routine run is over: end the turn')


def rerule(db, origin, old, at, new, stamp, ids=None):
    """Routines from origin (a template) still on rule old at their time at, on or paused: rule new from now on. One the
    owner set another rhythm or time for keeps it."""
    args = (origin, json.dumps(old), at)
    if ids is None:
        return [r[0] for r in db.execute("SELECT id FROM routines WHERE origin=? AND state IN ('on','paused') AND rule=? AND at=?", args)]
    for rid in ids:
        db.execute("UPDATE routines SET rule=?,updated_at=? WHERE origin=? AND state IN ('on','paused') AND rule=? AND at=? AND id=?",
                   (json.dumps(new), stamp, *args, rid))


def restate(db, run_id, state, text):
    """A run's result said again after the fact (a cleanup run whose to-do came out other than it reported): ready with
    text as its result, or nothing or failed with text as why (failed: its next run reads the same mail again). Only a
    run that ended well."""
    if state not in RUN_STATES[1:]:
        raise ValueError('Unknown run state')
    text = ' '.join(str(text or '').split())
    db.execute("UPDATE routine_runs SET state=?,result=?,why=? WHERE id=? AND state IN ('ready','nothing')",
               (state, text[:RESULT_MAX] if state == 'ready' else None, None if state == 'ready' else text[:WHY_MAX], str(run_id)))


def held(db, run_id):
    """A run whose result waits for its Check (hold), or None."""
    return db.execute("SELECT * FROM routine_runs WHERE id=? AND state='running' AND (result IS NOT NULL OR why IS NOT NULL)",
                      (str(run_id),)).fetchone()


def last_result(db, routine_id):
    """The newest result of a routine, for its next run to build on."""
    row = db.execute("SELECT result,started_at FROM routine_runs WHERE routine_id=? AND state='ready' AND period NOT LIKE 'test:%' "
                     'ORDER BY started_at DESC LIMIT 1',
                     (routine_id,)).fetchone()
    return dict(row) if row else None


def last_run(db, routine_id):
    """When the newest real run that ended well (a result, or nothing new) started, or None before the first one: what
    the next run reads from."""
    row = db.execute("SELECT started_at FROM routine_runs WHERE routine_id=? AND state IN ('ready','nothing') AND period NOT LIKE 'test:%' "
                     'ORDER BY started_at DESC LIMIT 1', (routine_id,)).fetchone()
    return row[0] if row else None


def view(db, states=LIVE, today=None, *, routine_id=None):
    """The Routines page: the owner's routines (or the suggestions), with their rhythm and last runs, newest first
    (today: the owner's day, for a trigger's runs used up)."""
    out = []
    for r in db.execute('SELECT * FROM routines WHERE state IN (SELECT value FROM json_each(?)) AND (? IS NULL OR id=?) ORDER BY created_at',
                        (json.dumps(list(states)), routine_id, routine_id)).fetchall():
        runs = [dict(x) for x in db.execute('SELECT id,period,state,result,why,error,started_at,finished_at,trial,used,steps,events,retry_at FROM routine_runs '
                                            'WHERE routine_id=? ORDER BY started_at DESC LIMIT ?', (r['id'], HISTORY + 2))]
        for x in runs:
            x['used'] = json.loads(x['used']) if x['used'] else []
            x['got'] = bool(steps_of(x).get('get'))  # Get data ran (or runs) for it
            x['steps'] = steps_of(x) if x['trial'] is not None else None
            if x['state'] == 'running':  # a result waiting for its Check shows when the check is done
                x['result'] = x['why'] = None
                if x['retry_at']:  # it didn't work and is tried again: until then it shows as that, with when
                    x['state'] = 'failed'
        tests = [x for x in runs if is_test(x)]
        test = tests[0] if tests else None  # a test run is shown on its own, never as a result
        if test:
            test['next'], test['on'] = _try_next(tests), run_events(test)[0] if on_message(test) else None
        for x in runs:
            x.pop('events')
        runs = [x for x in runs if not is_test(x)][:HISTORY]
        out.append({'id': r['id'], 'name': r['name'], 'instructions': r['instructions'], 'rule': json.loads(r['rule']),
                    'anchor': r['anchor'], 'at': r['at'], 'state': r['state'], 'waiting': r['waiting'] if r['state'] == 'on' else None, 'next_due': r['next_due'] if r['state'] == 'on' and not r['waiting'] else None,
                    'origin': r['origin'], 'accepted_at': r['accepted_at'], 'old_job': r['old_job'], 'runs': runs, 'test': test,
                    'why': json.loads(r['why']) if r['why'] else None,
                    'steps': steps_of(r), 'recipe': _recipe_lines(r), 'trigger': _trigger_view(r, today), 'skill': r['skill'], 'until': r['until'], 'todo': r['todo']})
    return out


def _trigger_view(row, today=None):
    """What a trigger routine's card says about its trigger: what happens, its condition, the words to edit, the areas,
    its runs a day at most (cap, 0: no limit) and, once they are used up today (the owner's day), the messages left
    out since (full)."""
    trigger = routine_triggers.of(row)
    if not trigger:
        return None
    watch = routine_triggers.watch_of(row)
    return {'when': trigger['when'], 'if': trigger.get('if'), 'words': trigger.get('words') or '', 'areas': trigger.get('areas') or [],
            'cap': routine_triggers.cap_of(trigger), 'full': watch.get('skipped', 0) if today and watch.get('full') == today else None,
            'spent': bool(today and watch.get('full') == today and watch.get('spent'))}


# --- runs a trigger starts (machine/routines/triggers.py) ---------------------------------------------------------------------

def fire(db, routine_id, key, event_ids, stamp, day_start, first=None, tokens=0):
    """A conversation's new matches for a trigger routine: 'started' (a run, period 'event:<conversation>:<first
    message>' or `first`, with its messages), 'joined' (they went with a run of that conversation that is still waiting), 'coalesced'
    (that conversation started a run in the last COALESCE_HOURS), 'full' (its runs for the day, routine_triggers.cap_of,
    started since day_start, the owner's midnight: none starts) or 'spent' (its usage budget for the day,
    routine_triggers.TOKENS_DAY, with `tokens` its small model's today)."""
    row = get(db, routine_id, ('on',))
    cap = routine_triggers.cap_of(routine_triggers.of(row))
    ids = [int(i) for i in event_ids][:routine_triggers.RUN_EVENTS]
    mark = 'event:' + routine_triggers.key_hash(key) + ':%'
    since = (dt.datetime.fromisoformat(stamp) - dt.timedelta(hours=routine_triggers.COALESCE_HOURS)).isoformat()
    last = db.execute('SELECT id,state,admitted_at,events FROM routine_runs WHERE routine_id=? AND period LIKE ? AND started_at>=? '
                      'ORDER BY started_at DESC LIMIT 1', (row['id'], mark, since)).fetchone()
    if last and last['state'] == 'running' and not last['admitted_at']:
        have = json.loads(last['events'] or '[]')
        db.execute('UPDATE routine_runs SET events=? WHERE id=?', (json.dumps(list(dict.fromkeys(have + ids))[:routine_triggers.RUN_EVENTS]), last['id']))
        return 'joined'
    if last:
        return 'coalesced'
    today = db.execute("SELECT count(*) FROM routine_runs WHERE routine_id=? AND period LIKE 'event:%' AND started_at>=?",
                       (row['id'], day_start)).fetchone()[0]
    if cap and today >= cap:
        return 'full'
    if tokens + (today + 1) * routine_triggers.RUN_TOKENS > routine_triggers.TOKENS_DAY:
        return 'spent'  # its own usage budget for the day (tokens: its small model's today)
    run_id = begin(db, row['id'], mark[:-1] + (first or str(ids[0])), stamp)
    if not run_id:
        return 'coalesced'  # that message started a run before
    db.execute('UPDATE routine_runs SET events=? WHERE id=?', (json.dumps(ids), run_id))
    return 'started'


def recent_threads(db, routine_id, stamp):
    """The conversations (routine_triggers.key_hash) that started a run of this routine in the last COALESCE_HOURS: a
    new message in one goes with it, never judged on its own."""
    since = (dt.datetime.fromisoformat(stamp) - dt.timedelta(hours=routine_triggers.COALESCE_HOURS)).isoformat()
    return {r[0].split(':')[1] for r in db.execute("SELECT period FROM routine_runs WHERE routine_id=? AND period LIKE 'event:%' AND started_at>=?",
                                                   (str(routine_id), since))}


def watched(db, routine_id, watch):
    """What a trigger routine looked at, kept: routine_triggers.watch_of's fields."""
    db.execute('UPDATE routines SET watch=? WHERE id=?', (json.dumps(watch), str(routine_id)))


def run_events(run):
    """The ids of the messages that started a trigger's run, or []."""
    try:
        found = json.loads(run['events'] or '[]')
    except (KeyError, IndexError, TypeError, ValueError):
        return []
    return [int(i) for i in found if isinstance(i, int)] if isinstance(found, list) else []


def _recipe_lines(row):
    """The Machine's recipe as the Advanced view shows it, read-only: one line per step, or None."""
    recipe = routine_recipe.of(row)
    return [routine_recipe.describe(s) for s in recipe['steps']] if recipe else None


# --- suggestions: from OpenClaw jobs and from patterns -----------------------------------------------------------------

def sorted_origins(db, skipped=True):
    """Every origin a row was made for, in any state: a job is sorted once. skipped=False: without those that didn't fit."""
    return {r[0] for r in db.execute('SELECT origin FROM routines WHERE origin IS NOT NULL' + ('' if skipped else " AND state!='skipped'"))}


def unskip(db, origin):
    """A job a sorting run left out is forgotten, to be offered after all (its own run made it: RoutinesApp.routines_own_jobs)."""
    db.execute("DELETE FROM routine_runs WHERE routine_id IN (SELECT id FROM routines WHERE origin=? AND state='skipped')", (origin,))
    return db.execute("DELETE FROM routines WHERE origin=? AND state='skipped'", (origin,)).rowcount


def sorting(db):
    """The row being sorted now, or None (one at a time)."""
    return db.execute("SELECT * FROM routines WHERE state='sorting' ORDER BY created_at LIMIT 1").fetchone()


def open_suggestions(db):
    return db.execute("SELECT count(*) FROM routines WHERE state='suggested'").fetchone()[0]


def start_sorting(db, job, now_local, stamp):
    """A 'sorting' row for an OpenClaw job (with its script as Get data, when it has one) and its one run: (routine
    id, run id)."""
    rid = create(db, 'Sort the OpenClaw job ' + job['name'], job['rule'], job['anchor'], job['at'], now_local, stamp,
                 name=short_name(job['name']) or 'OpenClaw job', origin='openclaw:' + job['id'], state='sorting', steps=job.get('steps'))
    return rid, begin(db, rid, 'sort:' + stamp, stamp)


def start_pattern(db, found, now_local, stamp, work=False):
    """A 'sorting' row for a pattern in the owner's activity (routine_patterns.candidates) and its one run. work: the
    pattern is a Work account's (its routine stays on that side)."""
    rid = create(db, 'Sort a pattern: ' + found['name'], found['rule'], found['anchor'], found['at'], now_local, stamp,
                 name=short_name(found['name']) or 'Pattern', origin=found['key'], state='sorting', why=found['why'], work=work)
    return rid, begin(db, rid, 'sort:' + stamp, stamp)


def last_pattern_at(db):
    """When the last pattern was handed to a sorting run (its row's created_at), or None."""
    return db.execute("SELECT max(created_at) FROM routines WHERE origin LIKE 'pattern:%'").fetchone()[0]


def last_pattern_offered_at(db):
    """When a pattern last became something to answer (a suggested routine, or a recurring to-do offer): the end of its
    sorting run, or None. A pattern sorted as nothing doesn't count."""
    return db.execute("SELECT max(r.finished_at) FROM routine_runs r JOIN routines t ON t.id=r.routine_id WHERE t.origin LIKE 'pattern:%' "
                      "AND r.period LIKE 'sort:%' AND r.finished_at IS NOT NULL AND (t.state NOT IN ('sorting','skipped') "
                      'OR EXISTS(SELECT 1 FROM recurring_offers o WHERE o.key=t.origin))').fetchone()[0]


def sort_again(db, row, stamp):
    """The sorting row's run didn't work: once more, then the job is skipped (its failed runs kept). The new run id or None.
    A run that never got its turn (not_started: the AI's sign-in or usage held it) says nothing about the job: it doesn't count."""
    failed = db.execute("SELECT count(*) FROM routine_runs WHERE routine_id=? AND state='failed' AND coalesce(error,'')!='not_started'",
                        (row['id'],)).fetchone()[0]
    if failed >= 2:
        db.execute("UPDATE routines SET state='skipped',updated_at=? WHERE id=?", (stamp, row['id']))
        return None
    return begin(db, row['id'], 'sort:' + stamp, stamp)


def sorted_as(db, run_id, kind, stamp, name=None, instructions=None, text=None, nothing=False, why=None):
    """A sorting run's answer: 'routine' (a suggestion; its result is the preview), 'todo' or 'skip'. The routine's row."""
    run = db.execute("SELECT r.routine_id FROM routine_runs r JOIN routines t ON t.id=r.routine_id WHERE r.id=? AND r.state='running' "
                     "AND t.state='sorting'", (str(run_id),)).fetchone()
    if not run:
        raise ValueError('This routine run is over: end the turn')
    rid = run['routine_id']
    if kind == 'routine':
        name, instructions = short_name(name), ' '.join(str(instructions or '').split())[:INSTRUCTIONS_MAX]
        scripted = not instructions and steps_of(db.execute('SELECT steps FROM routines WHERE id=?', (rid,)).fetchone()).get('get')
        if len(name) < 2 or (len(instructions) < 4 and not scripted):
            raise ValueError('A routine needs name (at most 18 characters) and instructions')
        report(db, run_id, text=text, nothing=nothing, why=why, stamp=stamp)
        db.execute("UPDATE routines SET state='suggested',name=?,instructions=?,updated_at=? WHERE id=?", (name, instructions, stamp, rid))
    else:
        finish(db, run_id, 'nothing', stamp, why=' '.join(str(why or kind).split()))
        db.execute("UPDATE routines SET state='skipped',updated_at=? WHERE id=?", (stamp, rid))
    return db.execute('SELECT * FROM routines WHERE id=?', (rid,)).fetchone()


def accept(db, routine_id, now_local, stamp):
    """Add a suggested routine, or a new one after its test run: it runs on its rhythm from its next date; its preview
    (or test run) stays its first result."""
    row = get(db, routine_id, ('suggested', 'trying', FIRST))
    room(db)
    keep_test(db, row['id'])
    _watch_from_now(db, row)
    db.execute("UPDATE routines SET state='on',next_due=?,accepted_at=?,updated_at=? WHERE id=?", (_due(row, now_local), stamp, stamp, row['id']))


def old_job_due(db, row, now_utc):
    """Whether a routine from an OpenClaw job offers to turn the old job off: added a week ago or more, not answered, and
    its last three runs since then all worked (Ready or Nothing new)."""
    if row['state'] != 'on' or not str(row['origin'] or '').startswith('openclaw:') or row['old_job'] or not row['accepted_at']:
        return False
    if now_utc - dt.datetime.fromisoformat(row['accepted_at']) < dt.timedelta(days=OLD_JOB_AFTER):
        return False
    last = [r[0] for r in db.execute("SELECT state FROM routine_runs WHERE routine_id=? AND started_at>=? AND state!='running' "
                                     'ORDER BY started_at DESC LIMIT 3', (row['id'], row['accepted_at']))]
    return len(last) == 3 and all(s in ('ready', 'nothing') for s in last)


def answer_old_job(db, routine_id, choice, stamp):
    """'off' (the caller turned the job off) or 'kept': asked once either way."""
    if choice not in ('off', 'kept'):
        raise ValueError('Unknown choice')
    row = get(db, routine_id)
    db.execute('UPDATE routines SET old_job=?,updated_at=? WHERE id=?', (choice, stamp, row['id']))
