"""Automated follow-ups on Graph boards and projects (docs/help/follow-ups.md).

The owner turns them on for a whole board or for one project; a project's own setting overrides its board's (on with
its own settings, or off). One setting holds:

- days to max_days: wait at least `days` without a reply before a follow-up (DEFAULT_DAYS), and at most `max_days`
  (DEFAULT_MAX_DAYS): in between, a follow-up waits for room in the model's usage; at its longest wait it goes ahead
  like other background work.
- min to max: follow up at least `min` times (DEFAULT_MIN) when there's no reply, at most `max` times (DEFAULT_MAX).
  Up to the minimum a follow-up is always drafted (unless a stop condition holds); past it, the preparation judges from
  the thread and the project whether another one is still worth it. It never ends the round on that judgment: it
  still drafts it, with why it would stop (advise); the review leaves that draft unchecked, and the owner sends it,
  skips it or picks Stop follow-ups here (stop_here). Never past the maximum. After the last one (waited `days`, still no reply) it ends: the project gets a quiet "No reply
  after N follow-ups" and, with `stall` (on by default when the board has "Stalled or declined"), moves there.
- stages (boards): which stages get follow-ups. By default every open stage does; the last stage (done, won, live) and
  "Stalled or declined" don't. A stage can have its own minimum wait (Customize).
- channels: which of the owner's connected channels that can send may be used (None: all of them). A follow-up stays
  in the channel of the last message; switch (off by default) moves the next one to the next allowed channel where the
  conversation already is, once a follow-up got no reply.
- auto: Send without asking, an explicit standing approval for that board or project (off by default: every
  follow-up waits for the owner's Send). Careful (the owner's level, or a Careful Work Fleet) always asks.
- workdays: Only on work days (None: by the area, on for Work and off for Personal, workdays_on). The owner's work days
  come from their Work hours (work_week; Monday to Friday when none are set). On a day off nothing is drafted and
  nothing goes out by itself (Send without asking waits, off_day). Waits still count calendar days; what comes due on a
  day off (and the longest wait) moves to the next work day at the start of the owner's hours (next_workday), and is
  drafted there within the usual pacing (BATCH, DRAFTING, PER_DAY, the outbox's SEND_GAP). January 1 is a day off, and so
  is a public holiday on a Google holidays calendar the owner follows (days_off, read by App.follow_up_holidays).

A project is due (schedule) when the owner wrote last, nobody answered for `days`, it had fewer than `max` follow-ups
since their last reply, its stage is on, and it isn't won, lost, Stalled, archived or owned by a teammate (their own
Machine follows up, so two Machines never both do). A waiting point (the owner's last message) is followed up once at
most: follow_up_cards is UNIQUE on (project, that message); the follow-up the owner sends is the next waiting point.
When an open to-do already waits on them in that conversation (waiting_todo: Waiting on others, or back as Still
waiting on), a due follow-up is that to-do's nudge: it comes back with the nudge offered (cards.follow_up_due) and no
follow-up to-do is made beside it. Waiting points older than STALE_DAYS past their date are left alone: turning follow-ups on never chases old threads,
and a round only ends by itself (note, Stalled) after a follow-up that went out from here.

A bounced address (machine/people/bounces.py) gets no follow-up by email. When the person has another working address the follow-up
goes there (the draft's To moves: bounces.steer; "Bounced, now to <address>"). When every To of the owner's last email
in the project bounced with no working address, it moves to another allowed channel where the conversation already is
(as switch does), else the project shows "Email bounced" (state off, reason bounced). A draft whose To bounced after it
was written is held right before it goes ("Not sent: <address> bounced", hold_bounced) and moved to the working address
under a new revision, which waits for the owner's Send again. An open email draft closes with why 'bounced', and a sent
follow-up that bounced is marked the same way (bounced). A delivery report is never a reply.

App.follow_up_step drafts in a low-priority background pass: only while no other preparation waits and the model's
usage has room (model_budget.follow_up_pause, which pauses before every other background work). It makes a to-do
prepared ahead by the normal preparation (the owner's voice, the last exchange, newer messages checked first) and the
draft is checked against earlier follow-ups so the same text never goes twice. A board's follow-ups show as one to-do
("8 follow-ups ready for <board>", reviewed one at a time); a project's own is a normal to-do. Sending goes through the
outbox (confirm_action), so a draft goes out once at most; Send without asking falls back to asking on anything
unusual (an earlier attempt on that to-do, a draft for another channel, no verified recipient, a repeated text).

Several follow-ups in a row (Send all checked, or Send without asking) go out spaced: the outbox (assistant.action_step)
holds the next follow-up from the same mailbox (or the same LinkedIn, WhatsApp... account) for a random SEND_GAP
seconds after the one before. Two mailboxes go side by side; a single follow-up goes at once. The spacing and the batch
are kept here (follow_up_sends, follow_up_pace), so after a restart the rest goes on with the same spacing and nothing
goes twice (a send that was under way is only checked, as for every outbox send). A failed one stays a to-do that asks;
the rest of the batch goes on. The dashboard shows each batch's progress ("Sending 3 of 8...", then "Sent 8"). Stop
sending on that progress cancels the ones not gone yet (never one already going out): their drafts are back in the review,
to send later ("Stopped. 1 sent, 11 kept as drafts.", stop). Kept in the outbox, so it holds after a restart.

Nothing new since the draft (basis, recheck): each draft remembers what it was written against, the thread's latest
message per channel (follow_up_basis). Right before a follow-up goes out (one Send, Send all checked, Send without
asking: all through the outbox, assistant.action_step) the thread is read again from its source: the collected messages,
Gmail's thread or Outlook's conversation read fresh, and the WhatsApp chat (LinkedIn has no cheap read: its collected
messages count). When anything was added after the basis, by anyone (the owner from Gmail or another app, the contact,
a teammate's Machine), the draft is held, not sent: "Not sent: new message in the thread" (follow_up_holds). A reply
ends the round as before; the owner's own send counts as that round, and the next follow-up waits from it (settle, plan).
When the thread can't be read (offline, signed out), it isn't sent either: "Couldn’t check the thread, try again".
A to-do drafted again later (a new signal reopened it, Ask for changes, Redo for this message) is checked against the
thread as it was when that preparation started, and its own earlier sent copy never counts (basis_of, without_own_sends).
The held to-do shows the message that held it (held_message: who, when, a few words), with Read it and Redo for this message.
Every other reply the owner approved (Send, Telegram, by voice, in chat) is checked the same way right before it goes, from
the collected messages only (reply_since): someone else wrote in its conversation, synced after the draft was saved.

Change in the review (App.follow_up_change): the owner says what should change, for all checked drafts or one. Each
goes through the same path as a message in its to-do's chat (a Change note, the preparation's next turn in its own
session), at most DRAFTING at once, but as a full preparation turn, never the chat's short one: the owner's current
style, what was learned, the thread and earlier follow-ups again, and the skills on right now with their SKILL.md
(change_note), so "I added a skill, use it now" works minutes after the skill was added. Only the text changes: the rewritten draft keeps its channel, recipients, sending
account and thread (route, checked when it is saved: change_problem), and it is never sent from there (no send_now). It
comes back ready, still checked, for the owner to read and send (follow_up_changes).

A skill that fits (fitting_skills, skill_note): every follow-up's drafting prompt carries the full instructions of the
owner's skills that are on and fit this follow-up, right after the follow-up rules: its name matches the board's or the
project's, or the owner's draft rules shown for the to-do name it. The skill outranks the follow-up defaults (refer to
the last exchange, short, one easy question), the owner's recent messages and general notes on how the message is built:
what comes first, the offer, the ask and the length follow the skill, also in a follow-up. "Never repeat an earlier
follow-up" means new words, never dropping what the skill says comes first. Without room for the text, the note names
its SKILL.md to read before drafting. The agent's own skill list stays as it was; this only makes sure it is applied.
Every other preparation gets the same (prep_skill_note): skills that fit by the to-do's board, project or title, or that
its draft rules name, in full; and the other skills that are on as a short index (name, when to use it, SKILL.md), so
one for this kind of work (a reply in a known kind of thread, a CRM update) is read and followed, judged by meaning.

Open follow-up to-dos close by themselves (settle) when the person replies, someone else answered or the owner wrote
again, the project is won, lost, Stalled, archived or its stage turned off, or follow-ups were turned off. Snoozing
the to-do holds it; Skip ends that round.

Pause (follow_up_pauses, pause/resume): the owner holds a board's or a project's follow-ups without turning them off,
until a date or until they resume. A board's pause holds every project on it, also one with its own setting. While
paused nothing new is drafted, no follow-up to-do is prepared in the background, nothing is sent without the owner
(Send without asking, and sends queued before the pause, also the rest of a batch) and no round ends. Open follow-up
to-dos stay open: a pause never closes them (a reply still does), and the owner's own word on one (Send, Change) still
counts. The clock stops: a wait counts only the time follow-ups weren't paused (active_after), so after a resume each
project is as far along as when it was paused, never ended or stale because of the pause. What was due already comes
one by one after a resume (spaced: RESUME_GAP apart per board or project for RESUME_WINDOW), not all at once.

Tables (CREATE TABLE IF NOT EXISTS only: added beside the old ones, nothing existing changes, so a backup from before
restores as it was and one made after opens on an older version, which simply doesn't read them)."""
from __future__ import annotations

import datetime as dt
import difflib
import json
import random
import re
import sqlite3

from machine.runs import activity_log
from machine.people import bounces
from machine import grant_history
from machine import mail_senders
from machine import folding, kinds, reactions, services, table_names, todo_states
from machine.store import decision_rows, todo_moves
from machine.owner_error import OwnerError
from machine.text import ellipsis

SCHEMA = '''
CREATE TABLE IF NOT EXISTS follow_up_rules(scope TEXT NOT NULL,ref INTEGER NOT NULL,settings TEXT NOT NULL,updated_at TEXT NOT NULL,
  PRIMARY KEY(scope,ref));
CREATE TABLE IF NOT EXISTS follow_up_cards(suggestion_id TEXT PRIMARY KEY,project_id INTEGER NOT NULL,board_id INTEGER,grouped INTEGER NOT NULL DEFAULT 0,
  n INTEGER NOT NULL,of_max INTEGER NOT NULL,channel TEXT NOT NULL,after_event INTEGER NOT NULL,after_at TEXT NOT NULL,state TEXT NOT NULL DEFAULT 'open',
  auto INTEGER NOT NULL DEFAULT 0,why TEXT,created_at TEXT NOT NULL,closed_at TEXT,UNIQUE(project_id,after_event));
CREATE INDEX IF NOT EXISTS follow_up_cards_project ON follow_up_cards(project_id,state);
CREATE TABLE IF NOT EXISTS follow_up_ends(project_id INTEGER NOT NULL,after_event INTEGER NOT NULL,n INTEGER NOT NULL,moved INTEGER NOT NULL DEFAULT 0,
  judged INTEGER NOT NULL DEFAULT 0,at TEXT NOT NULL,PRIMARY KEY(project_id,after_event));
CREATE TABLE IF NOT EXISTS follow_up_sends(job_id TEXT PRIMARY KEY,batch TEXT NOT NULL,grp TEXT NOT NULL,sender TEXT NOT NULL,queued_at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS follow_up_sends_batch ON follow_up_sends(grp,batch);
CREATE TABLE IF NOT EXISTS follow_up_pace(sender TEXT PRIMARY KEY,next_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS follow_up_days_off(day TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS follow_up_threads(event_id INTEGER PRIMARY KEY,sends TEXT,at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS follow_up_basis(suggestion_id TEXT PRIMARY KEY,basis TEXT NOT NULL,at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS follow_up_holds(job_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,why TEXT NOT NULL,news TEXT,at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS follow_up_changes(decision_id TEXT PRIMARY KEY,suggestion_id TEXT NOT NULL,revision TEXT NOT NULL,route TEXT NOT NULL,at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS follow_up_advice(suggestion_id TEXT PRIMARY KEY,why TEXT NOT NULL,at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS follow_up_pauses(scope TEXT NOT NULL,ref INTEGER NOT NULL,start_at TEXT NOT NULL,end_at TEXT,until TEXT,
  PRIMARY KEY(scope,ref,start_at));
'''
SCOPES = ('board', 'project')
# The channels a follow-up can go out on, in the order "switch channel" moves through them
CHANNELS = ('email', 'linkedin', 'whatsapp', 'slack', 'telegram', 'signal', 'intercom')
CHANNEL_KINDS = {'gmail.message': 'email', 'salesflare.email': 'email', 'ms_graph.message': 'email', 'outlook.message': 'email',
                 'linkedin.message': 'linkedin', 'whatsapp.message': 'whatsapp', 'slack.message': 'slack', 'telegram.message': 'telegram', 'signal.message': 'signal',
                 'intercom.conversation': 'intercom'}
MESSAGE_KINDS = tuple(CHANNEL_KINDS) + ('x.dm',)
READ_CHANNELS = {**CHANNEL_KINDS, 'x.dm': 'x'}  # the messages an AI may read, with their channel (machine.app.ai_access, machine/app/message_reads.py)
# and, for the owner's own chats and runs, those a connected AI isn't given (machine/app/ai_message_search.py readable)
OWN_READ_CHANNELS = {**READ_CHANNELS, 'teams.message': 'teams', 'imessage.message': 'imessage'}
DEFAULT_DAYS = 3
DEFAULT_MAX_DAYS = 7
DEFAULT_MIN = 1
DEFAULT_MAX = 3
DAYS = (1, 60)
MIN = (0, 5)
MAX = (1, 5)
STALE_DAYS = 14         # a waiting point this long past its follow-up date is left alone
BATCH = 3               # new follow-up drafts per pass
DRAFTING = 3            # follow-ups being drafted at once, at most
PER_DAY = 30            # new follow-up drafts a day, at most
REPEAT = 0.85           # a draft this close to an earlier follow-up (difflib ratio) is a repeat
SEND_GAP = (30, 45)      # seconds between two follow-ups from one mailbox, random in between
SEND_TICK = 3            # the outbox looks every few seconds (assistant.action_worker): drawn so the send still lands in SEND_GAP
PROGRESS_KEEP = 300      # "Sent 8" stays this long after a batch's last send
GOING = ('queued', 'sending')  # outbox states of a follow-up still on its way
STOPPED = 'Stopped by you'  # the error of a follow-up the owner stopped before it went (stop): its draft is back to review
OPEN_STATES = ('open',)
RESUME_GAP = 20 * 60     # seconds between two new drafts of a board or project right after its pause ended
RESUME_WINDOW = 24 * 3600  # how long after a resume drafts are spaced that way
PAUSE_RECHECK = 60       # seconds a send held by a pause waits before the outbox looks again
STALLED = 'Stalled or declined'  # graph.STALLED


def ensure(db):
    for statement in SCHEMA.split(';'):
        if statement.strip():
            db.execute(statement)
    bounces.ensure(db)  # a delivery report is never a reply, and a bounced address gets no follow-up by email


def parse(value):
    when = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    return when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)


# ------------------------------------------------------------------ settings

def defaults():
    return {'on': False, 'days': DEFAULT_DAYS, 'max_days': DEFAULT_MAX_DAYS, 'min': DEFAULT_MIN, 'max': DEFAULT_MAX, 'stages': {},
            'channels': None, 'switch': False, 'auto': False, 'stall': None, 'workdays': None}


def _int(value, bounds, what):
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError(what) from None
    if not bounds[0] <= number <= bounds[1]:
        raise ValueError(what)
    return number


def clean(raw, stage_names=()):
    """A setting as stored, from what the dashboard sent. stage_names: the board's stages (a board's setting only)."""
    if not isinstance(raw, dict):
        raise OwnerError('Follow-up settings are missing')
    out = defaults()
    out['on'] = raw.get('on') is True
    days_error = 'Wait 1 to 60 days'  # DAYS
    out['days'] = _int(raw.get('days', DEFAULT_DAYS), DAYS, days_error)
    out['max_days'] = _int(raw.get('max_days', max(out['days'], DEFAULT_MAX_DAYS)), DAYS, days_error)
    if out['max_days'] < out['days']:
        raise OwnerError('The longest wait can’t be shorter than the shortest')
    out['min'] = _int(raw.get('min', DEFAULT_MIN), MIN, 'At least 0 to 5 follow-ups')
    out['max'] = _int(raw.get('max', DEFAULT_MAX), MAX, 'At most 1 to 5 follow-ups')
    if out['max'] < out['min']:
        raise OwnerError('At most can’t be less than at least')
    stages = raw.get('stages') or {}
    if not isinstance(stages, dict):
        raise OwnerError('Stages: on or off per stage')
    known = {n.casefold(): n for n in stage_names}
    for name, value in stages.items():
        if str(name).casefold() not in known or str(name) == STALLED:
            continue  # a stage the board doesn't have (renamed since): dropped
        value = value if isinstance(value, dict) else {'on': bool(value)}
        days = value.get('days')
        out['stages'][known[str(name).casefold()]] = {'on': value.get('on') is not False,
                                                       **({'days': _int(days, DAYS, days_error)} if days not in (None, '') else {})}
    channels = raw.get('channels')
    if channels is not None:
        if not isinstance(channels, list) or any(c not in CHANNELS for c in channels):
            raise OwnerError('Channels: pick from the connected ones')
        out['channels'] = [c for c in CHANNELS if c in channels]
        if not out['channels'] and out['on']:
            raise OwnerError('Pick at least one channel')
    out['switch'] = raw.get('switch') is True
    out['auto'] = raw.get('auto') is True
    out['stall'] = raw['stall'] if isinstance(raw.get('stall'), bool) else None
    out['workdays'] = raw['workdays'] if isinstance(raw.get('workdays'), bool) else None
    return out


# ------------------------------------------------------------------ work days

HOLIDAYS_END = '#holiday@group.v.calendar.google.com'  # en.be#holiday@…, nl.be.official#holiday@…: language, country, kind
PUBLIC = 'Public holiday'    # how the English one describes a day off; Valentine's Day and the like are an "Observance"
HOLIDAY_DAYS = 90            # how far ahead they are read
HOLIDAYS_EVERY = 12 * 3600   # seconds between two reads, and after one that failed:
HOLIDAYS_RETRY = 3600


def holidays_calendar(calendar_id):
    """(the calendar to read, whether every day on it is a public holiday) for one of Google's holidays calendars the owner
    follows, in any language; None for any other calendar. The usual one mixes days off with observances and says which is
    which in its own language, so its English version is read; its "official" version has days off only."""
    whole = str(calendar_id or '')
    language, dot, where = whole[:-len(HOLIDAYS_END)].partition('.')
    if not whole.lower().endswith(HOLIDAYS_END) or not language or not where:
        return None
    return (whole, True) if where.lower().endswith('.official') else ('en.' + where + HOLIDAYS_END, False)


def holidays_in(items, official=False):
    """The dates (ISO) of the public holidays among a holidays calendar's events."""
    out = set()
    for e in items or ():
        first, last = ((e.get(k) or {}).get('date') for k in ('start', 'end'))
        if not first or e.get('status') == 'cancelled' or not (official or str(e.get('description') or '').startswith(PUBLIC)):
            continue
        day = dt.date.fromisoformat(first)
        end = dt.date.fromisoformat(last) if last else day
        out.add(first)
        while (day := day + dt.timedelta(days=1)) < end:
            out.add(day.isoformat())
    return out


def days_off(db):
    """The public holidays ahead, as last read (keep_days_off); none before the first read."""
    try:
        return {r[0] for r in db.execute('SELECT day FROM follow_up_days_off')}
    except sqlite3.OperationalError:  # no follow-ups on this Machine yet
        return set()


def keep_days_off(db, days, whole):
    """whole: every calendar was read, so a day that is gone there goes; else what was known stays too."""
    if whole:
        db.execute('DELETE FROM follow_up_days_off')
    db.executemany('INSERT OR IGNORE INTO follow_up_days_off(day) VALUES(?)', [(d,) for d in sorted(days)])

WORK_DAYS = (1, 2, 3, 4, 5)  # ISO weekdays when the owner set none: Monday to Friday
WORK_START = '08:00'         # the start of the owner's hours when they set none


def work_week(days=None, start=None, zone=None, sides=None, off=()):
    """The owner's work days for follow-ups, from their Work hours (assistant.WORK_HOURS, its time zone): {'days',
    'start' (hour, minute), 'zone', 'sides'}. sides: {account_id: 'work' or 'personal'} (graph.account_side), for the
    area of a project on no board. off: the public holidays (ISO dates) on their holidays calendars (days_off)."""
    picked = sorted({int(d) for d in (days or ()) if str(d).isdigit() and 1 <= int(d) <= 7}) or list(WORK_DAYS)
    match = re.fullmatch(r'\s*([01]?\d|2[0-3]):([0-5]\d)\s*', str(start or '')) or re.fullmatch(r'(\d\d):(\d\d)', WORK_START)
    return {'days': picked, 'start': (int(match[1]), int(match[2])), 'zone': zone or dt.timezone.utc, 'sides': dict(sides or {}),
            'off': frozenset(off)}


def works_on(day, work):
    """Whether this local date is a work day: one of theirs, not January 1 and not a public holiday they follow."""
    return day.isoweekday() in work['days'] and (day.month, day.day) != (1, 1) and day.isoformat() not in work['off']


def area(db, project, sides=None):
    """'work' or 'personal' for a project: one on a board is work (a board is a pipeline kept like a CRM, as
    machine/graph/core.py has it); one on no board is the side of the accounts its messages came from, Personal only when all of
    them are; unknown counts as work."""
    if project['board_id'] is not None:
        return 'work'
    found = {(sides or {}).get(r[0]) for r in db.execute('SELECT DISTINCT e.account_id FROM events e JOIN event_projects ep ON ep.event_id=e.id '
                                                       'WHERE ep.project_id=?', (project['id'],))} - {None}
    return 'personal' if found == {'personal'} else 'work'


def workdays_on(settings, project_area='work'):
    """Only on work days for a setting: the owner's choice, else on for Work and off for Personal."""
    chosen = (settings or {}).get('workdays')
    return chosen if isinstance(chosen, bool) else project_area != 'personal'


def is_workday(when, work):
    return works_on(parse(when).astimezone(work['zone']).date(), work)


def next_workday(when, work):
    """The first moment from `when` on that is on a work day and past the start of the owner's hours (their time zone):
    `when` itself on a work day after the start, else that start on the same or the next work day."""
    when = parse(when)
    local = when.astimezone(work['zone'])
    day = local.date()
    for _ in range(60):
        if works_on(day, work):
            start = dt.datetime.combine(day, dt.time(*work['start']), tzinfo=work['zone'])
            return max(when, start.astimezone(when.tzinfo))
        day += dt.timedelta(days=1)
    return when


def work_for(db, project, settings, work):
    """The work week this project's follow-ups keep to (Only on work days), else None."""
    work = work or work_week()
    return work if workdays_on(settings, area(db, project, work.get('sides'))) else None


def off_day(db, project, settings, now, work):
    """When a follow-up for this project may go out by itself again: the next work day's start on a day off with Only
    on workdays, else None (it may go now)."""
    week = work_for(db, project, settings, work) if project is not None else None
    if week is None or is_workday(now, week):
        return None
    return next_workday(now, week).isoformat()  # before the start of a work day it goes: the outbox keeps the owner's hours (in_hours)


def stalls(settings, board):
    """The project moves to Stalled or declined after the last follow-up: the setting, by default on when the board has
    that stage."""
    if board is None or not board['side']:
        return False
    return settings.get('stall') is not False


def rule(db, scope, ref):
    row = db.execute('SELECT settings FROM follow_up_rules WHERE scope=? AND ref=?', (scope, int(ref))).fetchone()
    if not row:
        return None
    try:
        return {**defaults(), **json.loads(row[0])}
    except ValueError:
        return None


def save(db, scope, ref, raw, now):
    """The owner's setting for a board or a project. A project's 'inherit' takes its own away: its board's applies."""
    if scope not in SCOPES:
        raise OwnerError('Follow-ups are set for a board or a project')
    ref = int(ref or 0)
    table = 'boards' if scope == 'board' else 'projects'
    row = db.execute(f'SELECT * FROM {table} WHERE id=?', (ref,)).fetchone()
    if not row:
        raise OwnerError('That board is gone' if scope == 'board' else 'That project is gone')
    if scope == 'project' and isinstance(raw, dict) and raw.get('inherit') is True:
        db.execute("DELETE FROM follow_up_rules WHERE scope='project' AND ref=?", (ref,))
        grant_history.note(db, 'follow_ups', 'owner', 'follow_ups.save')
        return None
    names = [s['name'] for s in json.loads(row['stages'])] if scope == 'board' else ()
    settings = clean(raw, names)
    if scope == 'project':
        settings['stages'] = {}
    db.execute('INSERT INTO follow_up_rules(scope,ref,settings,updated_at) VALUES(?,?,?,?) ON CONFLICT(scope,ref) DO UPDATE SET '
               'settings=excluded.settings,updated_at=excluded.updated_at', (scope, ref, json.dumps(settings, sort_keys=True), now))
    grant_history.note(db, 'follow_ups', 'owner', 'follow_ups.save')  # a record only (machine/grant_history.py)
    if not settings['on']:
        resume(db, scope, ref, now)  # turned off: a pause doesn't wait to surprise them when it's turned on again
    return settings


def rename_stages(db, board_id, names):
    """A board's renamed stages ({old: new}): its setting per stage goes along, so a stage set off stays off."""
    settings = rule(db, 'board', board_id) if names else None
    if settings and settings.get('stages'):
        new = {k.casefold(): v for k, v in names.items()}
        settings['stages'] = {new.get(k.casefold(), k): v for k, v in settings['stages'].items()}
        db.execute("UPDATE follow_up_rules SET settings=? WHERE scope='board' AND ref=?", (json.dumps(settings, sort_keys=True), int(board_id)))


def any_on(db):
    try:
        return any(json.loads(r[0]).get('on') for r in db.execute('SELECT settings FROM follow_up_rules'))
    except Exception:  # noqa: BLE001 - no table yet, or a damaged row: nothing on
        return False


def board_stages(board):
    """[(name, open)] for a board row: its stages, the last one and Stalled not open (no follow-ups by default)."""
    names = [s['name'] for s in json.loads(board['stages'])]
    out = [(n, i < len(names) - 1) for i, n in enumerate(names)]
    if board['side']:
        out.append((STALLED, False))
    return out


def stage_rule(settings, board, stage):
    """(on, days) for a project in this stage under a board's setting: days its shortest wait."""
    stages = dict(board_stages(board)) if board is not None else {}
    if stage == STALLED:
        return False, settings['days']
    own = (settings.get('stages') or {}).get(stage)
    if own is not None:
        return own.get('on') is not False, int(own.get('days') or settings['days'])
    return stages.get(stage, True), settings['days']


def effective(db, project, boards=None):
    """(settings, source) for a project row: its own setting ('project'), else its board's ('board'), else (None, None)."""
    own = rule(db, 'project', project['id'])
    if own is not None:
        return own, 'project'
    if project['board_id']:
        board = rule(db, 'board', project['board_id'])
        if board is not None:
            return board, 'board'
    return None, None


# ------------------------------------------------------------------ the schedule

def schedule(messages, settings, now, days=None, prior=0, since=None, paused=(), work=None):
    """Where a project's follow-ups stand, from its messages (oldest first, each {'id', 'at', 'mine', 'channel'}).

    Returns {'state', 'next_at', 'latest_at', 'end_at', 'n', 'judge', 'late', 'after', 'after_at', 'channel', 'tail'}:
    state 'due' (past its shortest wait), 'waiting' (not yet), 'replied' (they wrote last, or nothing yet: nothing waits
    on them), 'last' (the maximum went out; waiting for a reply to it until end_at), 'ended' (no reply to the last one),
    'stale' (more than STALE_DAYS past its date: left alone). n is the follow-up this would be (1 for the first), judge
    whether it's past the minimum (worth another one is judged), late whether it reached its longest wait, after the
    owner's last message (the waiting point) and tail the channels of the owner's messages since their reply.

    prior: the owner's earlier unanswered sends in the thread that weren't collected (sent before The Machine read the
    mailbox, earlier_sends), since the first of them when known: they count as sent in this round, and the round
    starts there (round_at, the first unanswered message).

    paused: the times follow-ups were paused for this project (pauses_of, merged): waits count only the time outside
    them, so a pause neither brings a follow-up closer nor ends a round, and a project paused long isn't stale for it.

    work: the work week with Only on work days (work_for), else None. Waits count calendar days; a date that lands on a
    day off (the shortest and the longest wait) moves to the next work day's start, and on a day off nothing is due."""
    days = int(days or settings['days'])
    longest = max(days, int(settings.get('max_days') or days))
    now = parse(now)
    last_theirs = max((i for i, m in enumerate(messages) if not m['mine']), default=-1)
    tail = messages[last_theirs + 1:]
    none = {'next_at': None, 'latest_at': None, 'end_at': None, 'judge': False, 'late': False}
    if not tail:
        return {**none, 'state': 'replied', 'n': 0, 'after': None, 'after_at': None, 'round_at': None, 'prior': 0, 'channel': None, 'tail': []}
    last = tail[-1]
    n = len(tail) + max(0, int(prior or 0))  # the first is the message itself, the rest follow-ups
    round_at = min([parse(tail[0]['at'])] + ([parse(since)] if since and prior else []))
    base = {**none, 'n': n, 'after': last['id'], 'after_at': last['at'], 'round_at': round_at.isoformat(), 'prior': max(0, int(prior or 0)),
            'channel': last.get('channel'), 'tail': [m.get('channel') for m in tail]}
    wait_from = parse(last['at'])
    paused = list(paused or ())
    if n - 1 >= int(settings['max']):
        end_at = active_after(wait_from, dt.timedelta(days=days), paused)
        if now < end_at:
            return {**base, 'state': 'last', 'end_at': end_at.isoformat()}
        if active_between(end_at, now, paused).days > STALE_DAYS:
            return {**base, 'state': 'stale'}
        return {**base, 'state': 'ended', 'end_at': end_at.isoformat()}
    next_at = active_after(wait_from, dt.timedelta(days=days), paused)
    latest_at = active_after(wait_from, dt.timedelta(days=longest), paused)
    if work is not None:
        next_at, latest_at = next_workday(next_at, work), next_workday(latest_at, work)
        if now >= next_at and next_workday(now, work) > now:
            next_at = next_workday(now, work)  # due already, but today is a day off (or before its start): the next work morning
            latest_at = max(latest_at, next_at)
    timing = {'next_at': next_at.isoformat(), 'latest_at': latest_at.isoformat(), 'judge': n > int(settings.get('min') or 0)}
    if now < next_at:
        return {**base, **timing, 'state': 'waiting'}
    if active_between(latest_at, now, paused).days > STALE_DAYS:
        return {**base, 'state': 'stale'}
    return {**base, **timing, 'state': 'due', 'late': now >= latest_at}


def pick_channel(last, tail, settings, sendable, reachable):
    """The channel a follow-up goes on: the last message's, when allowed and connected; with switch on and a follow-up
    already unanswered, the next allowed channel after it where the conversation already is (reachable). None: none
    allowed can send."""
    allowed = settings.get('channels')
    usable = [c for c in CHANNELS if c in sendable and (allowed is None or c in allowed)]
    if not usable:
        return None
    if settings.get('switch') and len(tail) >= 2:
        here = [c for c in usable if c in reachable or c == last]
        if len(here) > 1:
            i = here.index(last) if last in here else -1
            return here[(i + 1) % len(here)]
    if last in usable:
        return last
    return next((c for c in usable if c in reachable), None)


def stop_reason(project, settings, source, board, owned_by_other=False):
    """Why a project gets no follow-ups now, or None: archived, won or lost, Stalled, its stage off, a teammate owns it."""
    if not settings or not settings.get('on'):
        return 'off'
    if project['closed_at']:
        return 'archived'
    if project['outcome']:
        return project['outcome']
    if owned_by_other:
        return 'teammate'
    if project['stage'] == STALLED:
        return 'stalled'
    if source == 'board' and board is not None:
        on, _ = stage_rule(settings, board, project['stage'])
        if not on:
            return 'stage'
    return None


def careful(db):
    """Careful mode: the owner's level is Careful, or a Work Fleet they are in is. Nothing goes without asking then."""
    from machine import security_levels
    try:
        return security_levels.label(db) == 'careful' or bool(security_levels.careful_fleets(db))
    except Exception:  # noqa: BLE001 - unknown counts as careful
        return True


def may_send_alone(settings, is_careful, draft, channel, earlier_attempt, repeated, known=None):
    """Send without asking applies to this draft: chosen for its board or project, not Careful, exactly the channel
    planned, a verified recipient, nothing tried on it before and not a repeat of an earlier follow-up. An email goes
    only to people already in the project's emails (known: participants): Send without asking follows up a
    conversation, it never reaches someone new. An Intercom reply with files waits for the owner, who sees them first.
    Anything else waits too."""
    return bool(settings and settings.get('auto') and not is_careful and draft and draft.get('kind') == channel
                and not draft.get('to_options') and not earlier_attempt and not repeated
                and not (channel == 'intercom' and draft.get('attachments'))
                and (channel != 'email' or within(draft, known or set())))


def participants(db, project_id):
    """Every address in the project's collected emails (From, To, Cc, Reply-To), lower case."""
    rows = db.execute("SELECT e.metadata FROM events e WHERE e.deleted=0 AND e.kind IN (SELECT value FROM json_each(?)) AND e.id IN (SELECT event_id FROM event_projects "
                      "WHERE project_id=? UNION SELECT event_id FROM graph_events WHERE node_id=? AND probable=0)",
                      (json.dumps([k for k, c in CHANNEL_KINDS.items() if c == 'email']), int(project_id), 'project:' + str(project_id))).fetchall()
    return {address for r in rows for field in ('from', 'to', 'cc', 'reply-to') for _, address in mail_senders.addresses(_meta(r['metadata']).get(field))}


def within(draft, known):
    """Every To, Cc and Bcc of an email draft is one of `known`, and it has a To."""
    got = [address for field in ('to', 'cc', 'bcc') for _, address in mail_senders.addresses(draft.get(field))]
    return bool(mail_senders.addresses(draft.get('to'))) and all(address in known for address in got)


def repeats(text, earlier):
    """The draft says what an earlier follow-up said: the same words, or nearly (REPEAT)."""
    norm = lambda s: re.sub(r'\W+', ' ', str(s or '').casefold()).strip()
    mine = norm(text)
    return bool(mine) and any(mine == norm(e) or difflib.SequenceMatcher(None, mine, norm(e)).ratio() >= REPEAT for e in earlier if norm(e))


# ------------------------------------------------------------------ pausing

def active_after(start, span, paused):
    """When `span` of time outside the pauses (merged, oldest first) has gone by since start."""
    at, left = start, span
    for begin, end in paused:
        if end <= at:
            continue
        if begin >= at + left:
            break
        if begin > at:
            left -= begin - at
        at = end
    return at + left


def active_between(start, end, paused):
    """The time from start to end outside the pauses."""
    total = end - start
    for begin, stop_at in paused:
        lo, hi = max(begin, start), min(stop_at, end)
        if hi > lo:
            total -= hi - lo
    return total


def _pause_rows(db, scope, ref):
    return db.execute('SELECT start_at,end_at,until FROM follow_up_pauses WHERE scope=? AND ref=? ORDER BY start_at', (scope, int(ref))).fetchall()


def _pause_end(row, now):
    """When a pause ended: the owner's Resume, else its date once that passed; None while it holds."""
    if row['end_at']:
        return parse(row['end_at'])
    if row['until'] and parse(row['until']) <= parse(now):
        return parse(row['until'])
    return None


def _scopes(project):
    out = [('project', project['id'])]
    if project['board_id']:
        out.append(('board', project['board_id']))
    return out


def current_pause(db, scope, ref, now):
    """The pause holding this board or project now ({'scope', 'at', 'until'}), or None."""
    for row in reversed(_pause_rows(db, scope, ref)):
        if _pause_end(row, now) is None:
            return {'scope': scope, 'at': row['start_at'], 'until': row['until']}
    return None


def paused(db, project, now):
    """The pause holding a project now: its own, or its board's (which holds every project on it). None: not paused."""
    for scope, ref in _scopes(project):
        found = current_pause(db, scope, ref, now)
        if found:
            return found
    return None


def pauses_of(db, project, now):
    """Every time this project's follow-ups were paused (its own and its board's), merged, oldest first: [(start, end)],
    a pause that still holds ending now (so the time left stays what it was when paused)."""
    now_at = parse(now)
    spans = sorted((parse(r['start_at']), min(_pause_end(r, now) or now_at, now_at)) for scope, ref in _scopes(project) for r in _pause_rows(db, scope, ref))
    out = []
    for begin, end in spans:
        if out and begin <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], end))
        elif end > begin:
            out.append((begin, end))
    return out


def _until(value, now):
    """A pause's date: None (until the owner resumes), a day (YYYY-MM-DD: its start, in the owner's time zone as `now`
    has it) or a moment; always later than now."""
    if value in (None, ''):
        return None
    text = str(value).strip()
    try:
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}', text):
            when = dt.datetime.fromisoformat(text).replace(tzinfo=parse(now).tzinfo)
        else:
            when = parse(text)
    except ValueError:
        raise OwnerError('Pick a date to resume, or none') from None
    if when <= parse(now):
        raise OwnerError('Pick a date in the future')
    if when > parse(now) + dt.timedelta(days=366):
        raise OwnerError('Pause for a year at most')
    return when.isoformat()


def pause(db, scope, ref, until, now):
    """The owner pauses a board's or a project's follow-ups (only where they are on): nothing is drafted, sent or ended
    for it until `until` (None: until they resume). Pausing again changes the date. Open follow-up to-dos stay open."""
    if scope not in SCOPES:
        raise OwnerError('Follow-ups are set for a board or a project')
    ref = int(ref or 0)
    row = db.execute(f"SELECT * FROM {'boards' if scope == 'board' else 'projects'} WHERE id=?", (ref,)).fetchone()
    if not row:
        raise OwnerError('That board is gone' if scope == 'board' else 'That project is gone')
    settings = rule(db, 'board', ref) if scope == 'board' else effective(db, row)[0]
    if not settings or not settings.get('on'):
        raise OwnerError('Follow-ups are off here, so there’s nothing to pause')
    until = _until(until, now)
    held = current_pause(db, scope, ref, now)
    if held:
        db.execute('UPDATE follow_up_pauses SET until=? WHERE scope=? AND ref=? AND start_at=?', (until, scope, ref, held['at']))
    else:
        db.execute('INSERT OR REPLACE INTO follow_up_pauses(scope,ref,start_at,end_at,until) VALUES(?,?,?,NULL,?)', (scope, ref, now, until))
    return current_pause(db, scope, ref, now)


def resume(db, scope, ref, now):
    """The owner resumes: follow-ups go on where they were (the paused time doesn't count), what was due comes spaced."""
    if scope not in SCOPES:
        raise OwnerError('Follow-ups are set for a board or a project')
    held = current_pause(db, scope, int(ref or 0), now)
    if held:
        db.execute('UPDATE follow_up_pauses SET end_at=? WHERE scope=? AND ref=? AND start_at=?', (now, scope, int(ref), held['at']))
    return None


def resumed_at(db, project, now):
    """(scope, ref, when) of this project's latest pause that ended within RESUME_WINDOW, or None."""
    since = parse(now) - dt.timedelta(seconds=RESUME_WINDOW)
    best = None
    for scope, ref in _scopes(project):
        for row in _pause_rows(db, scope, ref):
            end = _pause_end(row, now)
            if end is not None and end >= since and (best is None or end > best[2]):
                best = (scope, ref, end)
    return best


def spaced(db, items, now):
    """The due items that may be drafted now: right after a pause ended (RESUME_WINDOW), one per board or project every
    RESUME_GAP, so what was due during the pause doesn't come all at once."""
    out, taken = [], set()
    for item in items:
        back = resumed_at(db, item['project'], now)
        if back is None:
            out.append(item)
            continue
        key = back[:2]
        if key in taken:
            continue
        column = 'project_id' if key[0] == 'project' else 'board_id'
        since = (parse(now) - dt.timedelta(seconds=RESUME_GAP)).isoformat()
        if db.execute(f'SELECT 1 FROM follow_up_cards WHERE {column}=? AND created_at>?', (key[1], since)).fetchone():
            continue
        taken.add(key)
        out.append(item)
    return out


def paused_ids(db, now):
    """{suggestion_id: pause} of open follow-up to-dos whose project is paused: their background preparation waits."""
    if not db.execute("SELECT 1 FROM follow_up_pauses WHERE end_at IS NULL LIMIT 1").fetchone():
        return {}
    out = {}
    for f in db.execute("SELECT f.suggestion_id,p.* FROM follow_up_cards f JOIN projects p ON p.id=f.project_id WHERE f.state='open'").fetchall():
        held = paused(db, f, now)
        if held:
            out[f['suggestion_id']] = held
    return out


def paused_send(db, job_id, now):
    """When a queued follow-up held by a pause may be looked at again, else None. A pause holds Send without asking and
    every send queued before it began (the rest of a batch too); a Send the owner gives during the pause goes."""
    row = db.execute('SELECT s.queued_at,j.source,p.* FROM follow_up_sends s JOIN action_jobs j ON j.id=s.job_id JOIN follow_up_cards f '
                     'ON f.suggestion_id=j.suggestion_id JOIN projects p ON p.id=f.project_id WHERE s.job_id=?', (job_id,)).fetchone()
    if not row:
        return None
    held = paused(db, row, now)
    if not held or (row['source'] != 'auto_follow_up' and parse(row['queued_at']) >= parse(held['at'])):
        return None
    again = parse(now) + dt.timedelta(seconds=PAUSE_RECHECK)
    return min(again, parse(held['until'])).isoformat() if held['until'] else again.isoformat()


def off_day_send(db, job_id, now, work):
    """When a queued Send without asking may be looked at again on a day off with Only on work days (the next work day's
    start), else None. The owner's own Send goes on any day."""
    row = db.execute('SELECT j.source,p.* FROM action_jobs j JOIN follow_up_cards f ON f.suggestion_id=j.suggestion_id JOIN projects p '
                     'ON p.id=f.project_id WHERE j.id=?', (job_id,)).fetchone()
    if not row or row['source'] != 'auto_follow_up':
        return None
    return off_day(db, row, effective(db, row)[0], now, work)


# ------------------------------------------------------------------ reading a project

def mine_default(event):
    m = event['metadata'] if isinstance(event['metadata'], dict) else json.loads(event['metadata'] or '{}')
    return bool(m.get('from_me')) or 'SENT' in (m.get('labels') or [])


def messages(db, project_id, mine=mine_default):
    """A project's messages, oldest first: {'id', 'at', 'mine', 'channel'}."""
    # Labeled into it (event_projects), or the Graph's own link (graph_events: its threads); never a delivery report
    # (machine/people/bounces.py): a bounce in the thread is no reply
    reports = 'AND e.id NOT IN (SELECT event_id FROM email_bounce_events) ' if db.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='email_bounce_events'").fetchone() else ''
    rows = db.execute(f"SELECT e.id,e.kind,e.occurred_at,e.metadata FROM events e WHERE e.deleted=0 AND e.kind IN (SELECT value FROM json_each(?)) {reports}AND e.id IN ("
                      "SELECT event_id FROM event_projects WHERE project_id=? UNION SELECT event_id FROM graph_events WHERE node_id=? AND probable=0) "
                      'ORDER BY e.occurred_at,e.id', (json.dumps(MESSAGE_KINDS), int(project_id), 'project:' + str(project_id))).fetchall()
    # a reaction is no message in it: it never says who wrote last (machine/reactions.py)
    return [{'id': r['id'], 'at': r['occurred_at'], 'mine': mine(dict(r)), 'channel': CHANNEL_KINDS.get(r['kind'], 'x')} for r in rows
            if not reactions.silent(r['kind'], _meta(r['metadata']))]


# ------------------------------------------------------------------ earlier sends in the thread
# A thread the owner started from another app, before The Machine read this mailbox, only shows its earlier messages
# as quoted history in the latest one. They still count: three unanswered emails are three, not one. The real thread
# (Gmail's thread, Outlook's conversation: metadata only, read once per waiting point by the App, follow_up_threads) is
# preferred; otherwise the quoted headers in the owner's latest email are read, newest first, until the first message
# from someone else.

WROTE = re.compile(r'^(?:On|Le|Op|Am|El|Il|Em|Den|Dnia)\b(?P<rest>.{0,400}?)\s(?:wrote|a\s+écrit|schreef|schrieb|escribió|ha\s+scritto|'
                   r'skrev|escreveu|napisał)\s*:\s*$', re.I)
FROM_LINE = re.compile(r'^\*?(?:From|Von|De|Van|Da|Fra|Från|Od)\s*:\*?\s*(?P<who>\S.*)$', re.I)
SENT_LINE = re.compile(r'^\*?(?:Sent|Date|Gesendet|Datum|Envoyé|Verzonden|Enviado|Enviada|Fecha|Inviato|Data|Sendt|Skickat|Wysłano)\s*:\*?\s*(?P<at>\S.*)$', re.I)
FORWARDED = re.compile(r'^-{2,}\s*(?:Forwarded message|Doorgestuurd bericht|Message transféré|Weitergeleitete Nachricht|Mensaje reenviado|'
                       r'Messaggio inoltrato|Mensagem encaminhada|Videresendt melding)', re.I)
ADDRESS = re.compile(r'(?:(?<![\w.+\'-])[\w.+\'-]+|[\w.+\'-]{1,64})@[\w-]+(?:\.[\w-]+)+')
MONTHS = {1: ('jan', 'ene', 'gen'), 2: ('feb', 'fév', 'fev'), 3: ('mar', 'mär', 'maa', 'mrt'), 4: ('apr', 'avr', 'abr'), 5: ('may', 'mai', 'mei', 'mag'),
          6: ('jun', 'juin', 'giu'), 7: ('jul', 'juil', 'lug'), 8: ('aug', 'aoû', 'aou', 'ago'), 9: ('sep', 'set'), 10: ('oct', 'okt', 'out', 'ott'),
          11: ('nov',), 12: ('dec', 'déc', 'dez', 'dic')}
DAY_MONTH_YEAR = re.compile(r'\b(\d{1,2})\.?\s+(?:de\s+)?([^\W\d_]{3,})\.?,?\s+(?:de\s+)?(\d{4})\b')
MONTH_DAY_YEAR = re.compile(r'\b([^\W\d_]{3,})\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})\b')
ISO_DAY = re.compile(r'\b(\d{4})-(\d{2})-(\d{2})\b')
CLOCK = re.compile(r'\b(\d{1,2})[:.h](\d{2})(?::(\d{2}))?\s*([ap]\.?\s?m\.?)?', re.I)
ZONE = re.compile(r'(?:\s|GMT|UTC)([+-])(\d{2}):?(\d{2})\b')


def _month(word):
    word = word.casefold()
    return next((n for n, stems in MONTHS.items() if any(word.startswith(s) for s in stems)), None)


def quoted_date(text):
    """The date in a quoted header ("Mon, 21 Sep 2026 08:24:10 -0500", "Mon, Sep 21, 2026 at 3:24 PM", "lun. 21 sept.
    2026 à 08:24", "Monday, September 21, 2026 3:24 PM"...), ISO, or None when it can't be read. Without a zone: UTC."""
    text = str(text or '')
    day = None
    for found in DAY_MONTH_YEAR.finditer(text):
        if _month(found[2]):
            day, end = (int(found[3]), _month(found[2]), int(found[1])), found.end()
            break
    if day is None:
        for found in MONTH_DAY_YEAR.finditer(text):
            if _month(found[1]):
                day, end = (int(found[3]), _month(found[1]), int(found[2])), found.end()
                break
    if day is None and (found := ISO_DAY.search(text)):
        day, end = (int(found[1]), int(found[2]), int(found[3])), found.end()
    if day is None:
        return None
    hour = minute = second = 0
    clock = CLOCK.search(text, end)
    if clock:
        hour, minute, second = int(clock[1]), int(clock[2]), int(clock[3] or 0)
        half = (clock[4] or '').casefold().replace('.', '').replace(' ', '')
        hour = (hour % 12) + (12 if half == 'pm' else 0) if half else hour
    zone = dt.timezone.utc
    if (z := ZONE.search(text, end)):
        zone = dt.timezone((1 if z[1] == '+' else -1) * dt.timedelta(hours=int(z[2]), minutes=int(z[3])))
    try:
        return dt.datetime(*day, hour % 24, minute % 60, second % 60, tzinfo=zone).astimezone(dt.timezone.utc).isoformat()
    except ValueError:
        return None


def quoted_headers(body):
    """The quoted messages' headers in an email body, newest first: [{'who', 'address', 'at'}]. Reply lines in any of
    the common forms ("On <date>, <name> wrote:", over up to three lines, in several languages; Outlook's "From: ...
    Sent: ..."), at any quote depth. Stops at a forwarded message: what's below it isn't this conversation."""
    lines = [re.sub(r'^(?:\s*>)+\s?', '', line).strip() for line in str(body or '').splitlines()]
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if FORWARDED.match(line):
            break
        found = None
        for width in (1, 2, 3):
            joined = ' '.join(x for x in lines[i:i + width] if x)
            if (match := WROTE.match(joined)):
                found = (match['rest'], width)
                break
        if found:
            rest, width = found
            address = ADDRESS.findall(rest)
            out.append({'who': rest, 'address': address[-1].casefold() if address else None, 'at': quoted_date(rest)})
            i += width
            continue
        match = FROM_LINE.match(line)
        if match:
            sent = next((SENT_LINE.match(x) for x in lines[i + 1:i + 4] if SENT_LINE.match(x)), None)
            if sent:
                address = ADDRESS.findall(match['who'])
                out.append({'who': match['who'], 'address': address[-1].casefold() if address else None, 'at': quoted_date(sent['at'])})
                i += 2
                continue
        i += 1
    return out


def own_header(header, own):
    """A quoted header is the owner's: their address, or, with no address in it, their full name."""
    if header['address']:
        return header['address'] in own['emails']
    who = ' '.join(re.sub(r'[^\w@.\s-]', ' ', header['who']).split()).casefold()
    return any(name and name in who for name in own['names'])


def quoted_sends(body, own):
    """The owner's earlier sends quoted in their email, newest first ([ISO date or None]): consecutive headers that are
    theirs, until the first quoted message from someone else (they replied there: the count starts again)."""
    out = []
    for header in quoted_headers(body):
        if not own_header(header, own):
            break
        out.append(header['at'])
    return out


def thread_sends(thread, message_id, primary):
    """The owner's earlier sends in a real thread before message_id, newest first ([ISO date]), until a message from
    someone else. thread: Gmail's threads.get answer (format metadata, the From header; an Outlook conversation is
    answered in the same shape). None when the message isn't in it."""
    items = []
    for m in (thread or {}).get('messages') or ():
        labels = m.get('labelIds') or []
        if 'DRAFT' in labels:
            continue
        sender = next((h.get('value') for h in (m.get('payload') or {}).get('headers') or () if str(h.get('name')).casefold() == 'from'), '')
        mine = mail_senders.owner_sent({'labels': labels, 'from': sender}, primary)
        try:
            at = dt.datetime.fromtimestamp(int(m.get('internalDate')) / 1000, dt.timezone.utc).isoformat()
        except (TypeError, ValueError):
            at = None
        items.append((at or '', str(m.get('id')), mine))
    items.sort()
    ids = [x[1] for x in items]
    if str(message_id) not in ids:
        return None
    out = []
    for at, _, mine in reversed(items[:ids.index(str(message_id))]):
        if not mine:
            break
        out.append(at or None)
    return out


def owner(own=None):
    """{'emails', 'names'} from what the App knows about the owner (their addresses, their full name)."""
    own = own or {}
    return {'emails': {str(e).strip().casefold() for e in own.get('emails') or () if e},
            'names': {' '.join(str(n).split()).casefold() for n in own.get('names') or () if n and len(str(n).split()) >= 2}}


def latest_email(db, tail):
    """The owner's latest collected email in the round (index in the tail, event row), or (None, None)."""
    for i in range(len(tail) - 1, -1, -1):
        if tail[i]['channel'] == 'email':
            row = db.execute('SELECT id,source_id,account_id,body,metadata FROM events WHERE id=?', (tail[i]['id'],)).fetchone()
            if row:
                return i, row
    return None, None


def earlier_sends(db, msgs, own=None):
    """(prior, since, counted): how many of the owner's unanswered sends in this round weren't collected, the first
    one's date, and whether that could be counted at all. From the real thread when the App read it
    (follow_up_threads), else the quoted history of their latest email (its body as the store opens it: a sealed body
    that can't be opened here is not counted, so no follow-up is drafted on a guess). The collected ones are never
    counted twice: both list the owner's sends before that email, newest first, and the first `index` of those are the
    collected tail before it; prior is only what's beyond. Nothing to count (no email, nothing of theirs): counted."""
    last_theirs = max((i for i, m in enumerate(msgs) if not m['mine']), default=-1)
    tail = msgs[last_theirs + 1:]
    if not tail:
        return 0, None, True
    index, row = latest_email(db, tail)
    if row is None:
        return 0, None, True
    sends, tried = None, False
    try:
        cached = db.execute('SELECT sends FROM follow_up_threads WHERE event_id=?', (row['id'],)).fetchone()
        tried = cached is not None  # read, or tried and it couldn't be: the quoted history then
        sends = json.loads(cached[0]) if cached and cached[0] else None
    except Exception:  # noqa: BLE001 - no table yet, or a damaged row: the quoted history
        sends = None
    if sends is None and not isinstance(row['body'], str):
        return 0, None, tried  # still sealed (no key on this connection): not readable here
    if sends is None:
        who = owner(own)
        try:
            meta = json.loads(row['metadata'] or '{}') if not isinstance(row['metadata'], dict) else row['metadata']
        except ValueError:
            meta = {}
        who['emails'] |= {a.casefold() for a in ADDRESS.findall(str(meta.get('from') or ''))}  # it's theirs: its From is too
        sends = quoted_sends(row['body'], who)
    prior = max(0, len(sends) - index)
    dated = [s for s in sends[index:] if s]
    return prior, (min(dated) if prior and dated else None), True


# ------------------------------------------------------------------ nothing new since the draft

SEEN = 20               # source ids per channel a basis keeps, to tell a fresh read's known messages from new ones
HELD = 'Not sent: new message in the thread.'
BOUNCED_HELD = 'Not sent: {} bounced.'
UNCHECKED = 'Couldn’t check the thread, try again.'


def _meta(value):
    if isinstance(value, dict):
        return value
    try:
        return json.loads(value or '{}')
    except ValueError:
        return {}


def basis(db, project_id, upto=None):
    """What a draft is written against: the project's latest collected message overall and per channel ({'at', 'id',
    'channels': {channel: {'at', 'id', 'source_id', 'account_id', 'thread_id', 'chat_id', 'seen'}}}). upto: only messages
    until then (a draft from before bases were kept: its waiting point)."""
    rows = db.execute("SELECT e.id,e.kind,e.source_id,e.account_id,e.occurred_at,e.metadata FROM events e WHERE e.deleted=0 AND e.kind IN (SELECT value FROM json_each(?)) "
                      "AND e.id IN (SELECT event_id FROM event_projects WHERE project_id=? UNION SELECT event_id FROM graph_events WHERE node_id=? "
                      'AND probable=0) ORDER BY e.occurred_at,e.id', (json.dumps(MESSAGE_KINDS), int(project_id), 'project:' + str(project_id))).fetchall()
    if upto:
        rows = [r for r in rows if parse(r['occurred_at']) <= parse(upto)]
    out = {'at': None, 'id': None, 'channels': {}}
    for r in rows:
        channel = CHANNEL_KINDS.get(r['kind'], 'x')
        meta = _meta(r['metadata'])
        seen = (out['channels'].get(channel) or {}).get('seen') or []
        out['channels'][channel] = {'at': r['occurred_at'], 'id': r['id'], 'source_id': str(r['source_id'] or ''), 'account_id': r['account_id'],
                                    'thread_id': meta.get('thread_id') or meta.get('threadId') or meta.get('conversation_id'),
                                    'chat_id': meta.get('chat_id') or meta.get('chat'), 'seen': (seen + [str(r['source_id'] or '')])[-SEEN:]}
        out['at'], out['id'] = r['occurred_at'], r['id']
    return out


def remember(db, suggestion_id, found, now):
    """Keep a draft's basis (follow_up_card, when its preparation starts)."""
    db.execute('INSERT OR IGNORE INTO follow_up_basis(suggestion_id,basis,at) VALUES(?,?,?)', (suggestion_id, json.dumps(found), now))


def remember_thread(db, event_id, sends, now):
    """Who sent what in an email's thread, read once per waiting point (None: it couldn't be read)."""
    db.execute('INSERT OR REPLACE INTO follow_up_threads(event_id,sends,at) VALUES(?,?,?)',
               (event_id, None if sends is None else json.dumps(sends), now))


def add_card(db, suggestion_id, project, grouped, item, of_max, now):
    """A follow-up to-do of `project` (its n of `of_max`, on `item`'s channel, after `item`'s waiting point), open."""
    db.execute('INSERT OR IGNORE INTO follow_up_cards(suggestion_id,project_id,board_id,grouped,n,of_max,channel,after_event,after_at,state,created_at) '
               "VALUES(?,?,?,?,?,?,?,?,?,'open',?)", (suggestion_id, project['id'], project['board_id'], int(grouped), item['n'], of_max,
                                                      item['channel'], item['after'], item['after_at'], now))


def sent_alone(db, suggestion_id):
    """The follow-up went by itself (auto-send), not on the owner's Send."""
    db.execute('UPDATE follow_up_cards SET auto=1 WHERE suggestion_id=?', (suggestion_id,))


def basis_of(db, suggestion_id):
    """(card, basis) for a follow-up to-do, or (None, None) when it isn't one. A to-do from before bases were kept
    gets its waiting point's."""
    card = db.execute('SELECT * FROM follow_up_cards WHERE suggestion_id=?', (suggestion_id,)).fetchone()
    if not card:
        return None, None
    row = db.execute('SELECT basis,at FROM follow_up_basis WHERE suggestion_id=?', (suggestion_id,)).fetchone()
    # Drafted again since (a new signal reopened it, Ask for changes, Redo for this message): the new draft was written
    # against the thread as it was when that preparation started, so what came in before then is no news for it.
    redone = _redrafted_at(db, suggestion_id, row['at'] if row else card['after_at'])
    if redone:
        return card, basis(db, card['project_id'], redone)
    try:
        return card, json.loads(row[0])
    except (TypeError, ValueError):
        return card, basis(db, card['project_id'], card['after_at'])


REDRAFT_GAP = dt.timedelta(minutes=1)  # the first draft's preparation is queued with its basis, within moments


def _redrafted_at(db, suggestion_id, since):
    """When the to-do's latest finished preparation started, if that was after its basis was kept: a later draft."""
    try:
        prep = db.execute("SELECT created_at FROM preparations WHERE suggestion_id=? AND status='done'", (suggestion_id,)).fetchone()
    except Exception:  # noqa: BLE001 - no preparations table here: the kept basis
        return None
    if not prep or not prep[0] or not since:
        return None
    try:
        return prep[0] if parse(prep[0]) > parse(since) + REDRAFT_GAP else None
    except (TypeError, ValueError):
        return None


def own_sends(db, suggestion_id):
    """The message ids this to-do's own earlier sends went out as (an earlier revision sent before it was reopened)."""
    return {str(r[0]) for r in db.execute("SELECT message_id FROM action_jobs WHERE suggestion_id=? AND status='sent' AND message_id IS NOT NULL",
                                          (suggestion_id,))}


def without_own_sends(db, suggestion_id, news):
    """News minus this to-do's own sent copies: its own earlier send is never a new message in the thread for it."""
    sent = own_sends(db, suggestion_id)
    if not sent or not news:
        return news
    ids = [n['id'] for n in news if isinstance(n.get('id'), int)]
    sources = {r[0]: str(r[1] or '') for r in db.execute(
        'SELECT id,source_id FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))} if ids else {}
    return [n for n in news if str(n.get('id')) not in sent and sources.get(n.get('id')) not in sent]


def collected_since(db, project_id, found, mine=mine_default):
    """The project's collected messages added after the basis, oldest first ({'id', 'at', 'mine', 'channel'})."""
    known = {c.get('id') for c in (found.get('channels') or {}).values()} | {found.get('id')}
    since = parse(found['at']) if found.get('at') else None
    return [m for m in messages(db, project_id, mine) if m['id'] not in known and (since is None or parse(m['at']) > since)]


def thread_since(thread, channel_basis, primary):
    """The messages in a freshly read email thread (Gmail's threads.get, format metadata; an Outlook conversation in
    the same shape) added after the basis: [{'id', 'at', 'mine'}]. Drafts and delivery reports don't count."""
    seen = set(channel_basis.get('seen') or ()) | {str(channel_basis.get('source_id') or '')}
    since = parse(channel_basis['at']) if channel_basis.get('at') else None
    out = []
    for m in (thread or {}).get('messages') or ():
        labels = m.get('labelIds') or []
        if 'DRAFT' in labels or str(m.get('id')) in seen:
            continue
        try:
            at = dt.datetime.fromtimestamp(int(m.get('internalDate')) / 1000, dt.timezone.utc)
        except (TypeError, ValueError):
            at = None
        if since is not None and at is not None and at <= since:
            continue
        sender = next((h.get('value') for h in (m.get('payload') or {}).get('headers') or () if str(h.get('name')).casefold() == 'from'), '')
        if bounces.system_sender(sender):
            continue  # a delivery report is no message in the thread: a bounce is checked on its own (hold_bounced)
        out.append({'id': str(m.get('id')), 'at': at.isoformat() if at else None, 'from': str(sender or '')[:200],
                    'mine': mail_senders.owner_sent({'labels': labels, 'from': sender}, primary)})
    return out


def chat_since(rows, channel_basis):
    """The messages in a freshly read chat (wacli messages list: MsgID, Timestamp, FromMe) added after the basis."""
    seen = {str(s) for s in channel_basis.get('seen') or ()} | {str(channel_basis.get('source_id') or '')}
    since = parse(channel_basis['at']) if channel_basis.get('at') else None
    out = []
    for r in rows or ():
        msg_id = str(r.get('MsgID') or '')
        if str(r.get('ReactionToID') or '').strip() or str(r.get('ReactionEmoji') or '').strip():
            continue  # a reaction is no reply (machine/reactions.py)
        if not msg_id or any(msg_id == s or s.endswith(':' + msg_id) for s in seen if s):
            continue
        try:
            at = parse(r.get('Timestamp'))
        except (TypeError, ValueError):
            continue
        if since is not None and at <= since:
            continue
        out.append({'id': msg_id, 'at': at.isoformat(), 'mine': r.get('FromMe') is True})
    return out


def news_kind(news):
    """'reply' when someone else wrote since the basis, 'own' when only the owner did, None when nothing is new."""
    if not news:
        return None
    return 'reply' if any(not n.get('mine') for n in news) else 'own'


def hold(db, job_id, suggestion_id, why, news, now, line=None):
    """A follow-up is held before it goes (nothing sent): why 'changed' (a new message in the thread), 'unchecked'
    (the thread couldn't be read) or 'bounced' (its To bounced since the draft). The outbox job waits, blocked, with
    the line the to-do shows; a new Send checks again."""
    line = line or (HELD if why == 'changed' else UNCHECKED)
    if db.execute("UPDATE action_jobs SET status='blocked',error=?,retry_at=NULL,updated_at=? WHERE id=? AND status='queued'", (line, now, job_id)).rowcount:
        activity_log.note_block(db, job_id, line, now)  # Activity keeps the hold as history (machine/runs/activity_log.py)
    note_hold(db, job_id, suggestion_id, why, news, now)
    return line


def note_hold(db, job_id, suggestion_id, why, news, now):
    """What held it: the to-do shows the message (held_message), and a new Send isn't held for it again (reply_basis)."""
    db.execute('INSERT OR REPLACE INTO follow_up_holds(job_id,suggestion_id,why,news,at) VALUES(?,?,?,?,?)',
               (job_id, suggestion_id, why, json.dumps(news) if news is not None else None, now))


SNIPPET = 160  # characters of the new message the held to-do shows


def _sender(value):
    """'Name <address>' as Name, else the address."""
    text = str(value or '').strip()
    name = re.sub(r'\s*<[^>]*>\s*$', '', text).strip().strip('"').strip()
    return name or (ADDRESS.findall(text) or [text])[-1]


def held_message(db, job_id):
    """The new message that held this send ('changed'), for the to-do to show: {'event_id', 'from', 'at', 'snippet'},
    the newest one someone else wrote (else the newest), or None. event_id is None while it isn't collected yet."""
    try:
        row = db.execute("SELECT news FROM follow_up_holds WHERE job_id=? AND why='changed'", (job_id,)).fetchone()
        news = json.loads(row[0]) if row and row[0] else []
    except Exception:  # noqa: BLE001 - no holds table, or a damaged row: nothing to show
        return None
    news = [n for n in news if isinstance(n, dict)]
    if not news:
        return None
    pool = [n for n in news if not n.get('mine')] or news
    pick = max(pool, key=lambda n: (str(n.get('at') or ''), isinstance(n.get('id'), int)))
    key = pick.get('id')
    event = None
    if isinstance(key, int):
        event = db.execute('SELECT id,occurred_at,body,metadata FROM events WHERE id=? AND deleted=0', (key,)).fetchone()
    elif key:
        # by its whole id first: only one stored under a longer id ("<chat>:<id>") needs every message looked at
        event = db.execute('SELECT id,occurred_at,body,metadata FROM events WHERE deleted=0 AND account_id IN (SELECT value FROM json_each(?)) AND source_id=? '
                           'ORDER BY id DESC LIMIT 1', (table_names.accounts(db), str(key))).fetchone()
        longer = db.execute("SELECT id,occurred_at,body,metadata FROM events WHERE deleted=0 AND id>? AND source_id LIKE ? "
                            'ORDER BY id DESC LIMIT 1', (event['id'] if event else 0, '%:' + str(key))).fetchone()
        event = longer or event
    if event is None and isinstance(key, int):
        return None
    meta = _meta(event['metadata']) if event is not None else {}
    who = meta.get('from') or meta.get('sender_display') or meta.get('sender') or pick.get('from') or ''
    body = event['body'] if event is not None and isinstance(event['body'], str) else ''
    snippet = ' '.join(body.split())
    if len(snippet) > SNIPPET:
        snippet = ellipsis(snippet[:SNIPPET].rsplit(' ', 1)[0])
    return {'event_id': event['id'] if event is not None else None, 'from': _sender(who), 'mine': bool(pick.get('mine')),
            'at': (event['occurred_at'] if event is not None else None) or pick.get('at'), 'snippet': snippet}


def unhold(db, job_id):
    """The thread was checked again before the send and nothing changed: the job is no longer held."""
    db.execute('DELETE FROM follow_up_holds WHERE job_id=?', (job_id,))


# ------------------------------------------------------------------ any reply the owner approved: nothing new since its draft
# The same hold for every reply the owner sends, not only follow-ups: a message from someone else in the conversation
# it goes into, synced after its draft was saved, holds it before it goes ('changed', the line and held_message above).
# Collected messages only, no model and no live read. The owner's own messages and automated senders don't count, nor a
# message the owner wrote after. A Send after the hold goes unless something newer came since. The to-do stays open.

REPLY_CHATS = services.of(flag='own_number')  # a reply goes into its chat (chat_id)
REPLY_THREADS = ('linkedin', 'x', 'intercom')            # a reply goes into its conversation (conversation_id)
# The messages of a reply's conversation since a moment, by what names that conversation: {field: the query}. The + keeps
# SQLite on that name's own index: by account and time it reads a month of the account
REPLY_ROWS = {
    'channel_id': 'SELECT * FROM events WHERE deleted=0 AND +account_id=? AND +occurred_at>=? AND kind IN (SELECT value FROM json_each(?)) '
                  "AND json_extract(metadata,'$.channel_id')=? ORDER BY occurred_at,id",
    'user_id': 'SELECT * FROM events WHERE deleted=0 AND +account_id=? AND +occurred_at>=? AND kind IN (SELECT value FROM json_each(?)) '
               "AND json_extract(metadata,'$.user_id')=? ORDER BY occurred_at,id",
    'chat_id': 'SELECT * FROM events WHERE deleted=0 AND +account_id=? AND +occurred_at>=? AND kind IN (SELECT value FROM json_each(?)) '
               "AND json_extract(metadata,'$.chat_id')=? ORDER BY occurred_at,id",
    'conversation_id': 'SELECT * FROM events WHERE deleted=0 AND +account_id=? AND +occurred_at>=? AND kind IN (SELECT value FROM json_each(?)) '
                       "AND json_extract(metadata,'$.conversation_id')=? ORDER BY occurred_at,id",
    'mail_thread': 'SELECT * FROM events WHERE deleted=0 AND +account_id=? AND +occurred_at>=? AND kind IN (SELECT value FROM json_each(?)) '
                   "AND (json_extract(metadata,'$.thread_id')=?4 OR json_extract(metadata,'$.conversation_id')=?4) ORDER BY occurred_at,id",
}
REPLY_WINDOW = dt.timedelta(days=30)  # a conversation's messages this long before the draft are read for it


def reply_basis(db, job):
    """When the reply's draft was saved (draft_saves), or a Send held it since: what was synced before then was in
    front of the owner. None when neither is known."""
    saved = db.execute('SELECT saved_at FROM draft_saves WHERE suggestion_id=? AND revision=?', (job['suggestion_id'], job['revision'])).fetchone()
    held = db.execute("SELECT at FROM follow_up_holds WHERE job_id=? AND why='changed'", (job['id'],)).fetchone()
    times = [t for t in (saved[0] if saved else None, held[0] if held else None) if t]
    return max(times, key=parse) if times else None


def _top_level(meta):
    return str(meta.get('thread_ts') or meta.get('message_ts') or '') == str(meta.get('message_ts') or '')


def reply_rows(db, action, since):
    """The collected messages of the conversation a reply goes into, from REPLY_WINDOW before `since`: an email's
    thread, a Slack thread (or a direct message's own lines, not its threads), a chat. None when it has none known (a
    new email, a Slack message by address)."""
    kind, account = action.get('kind'), action.get('account_id')
    start = (parse(since) - REPLY_WINDOW).isoformat()

    sources = kinds.of(send=kind) if kind else ()  # the event kinds a reply of this kind answers (machine/kinds.py)
    if not sources:
        return None

    def where(field, value):
        return db.execute(REPLY_ROWS[field], (account, start, json.dumps(sources), value)).fetchall()

    if kind == 'email' and action.get('thread_id'):
        thread = str(action['thread_id'])
        return where('mail_thread', thread)
    if kind == 'slack' and (action.get('thread') or {}).get('channel_id'):
        thread = action['thread']
        return [r for r in where('channel_id', thread['channel_id'])
                if str(_meta(r['metadata']).get('thread_ts') or '') == str(thread['ts'])]
    if kind == 'slack' and action.get('user_id'):  # their direct message: its own lines, a busy DM's threads aside
        dms = {m.get('channel_id') for r in where('user_id', action['user_id'])
               for m in [_meta(r['metadata'])] if m.get('conversation_type') == 'dm' and m.get('channel_id')}
        return [r for channel in sorted(dms) for r in where('channel_id', channel)
                if _top_level(_meta(r['metadata']))]
    if kind in REPLY_CHATS and action.get('chat_id'):
        return where('chat_id', str(action['chat_id']))
    if kind in REPLY_THREADS and action.get('conversation_id'):
        return where('conversation_id', str(action['conversation_id']))
    return None


def automated(meta):
    """A message a program sent: bulk or auto-submitted mail, a no-reply or delivery address, a Slack bot. Or a reaction
    (machine/reactions.py): an emoji on a message is no reply, never says who wrote last."""
    address = (ADDRESS.findall(str(meta.get('from') or '')) or [''])[-1]
    return bool(reactions.silent(None, meta) or mail_senders.automated(meta) or (address and (bounces.system_sender(address) or mail_senders.bulk(address)
                                                              or mail_senders.relay(address)))
                or meta.get('bot_id') or meta.get('subtype') == 'bot_message')


def reply_since(db, job, action, mine=mine_default, primary=()):
    """What holds a reply the owner approved, right before it goes: the messages from someone else in its
    conversation synced after its basis (reply_basis), unless the owner wrote there after them. [{'id', 'at', 'mine',
    'from'}], [] when nothing is new or there is nothing to check against."""
    since = reply_basis(db, job)
    rows = reply_rows(db, action, since) if since else None
    if not rows:
        return []
    known = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()
    try:
        known = set(json.loads(known[0] or '[]')) if known else set()
    except (TypeError, ValueError):
        known = set()
    def own(r):
        return mine(dict(r)) or r['kind'] == 'gmail.message' and mail_senders.owner_sent(_meta(r['metadata']), primary)

    after = parse(since)
    news = [r for r in rows if r['id'] not in known and not dict(r).get('history') and parse(r['ingested_at']) > after
            and not own(r) and not automated(_meta(r['metadata']))]
    if not news:
        return []
    last = max(parse(r['occurred_at']) for r in news)
    if any(parse(r['occurred_at']) > last and own(r) for r in rows):
        return []  # the owner answered it already, from anywhere
    return [{'id': r['id'], 'at': r['occurred_at'], 'mine': False, 'from': str(_meta(r['metadata']).get('from') or '')[:200]} for r in news]


def hold_bounced(db, job, next_action, addresses, now):
    """A follow-up whose To bounced after it was drafted, held right before it went: "Not sent: <address> bounced". When
    the person has a working address the draft moves there under a new revision ("Bounced, now to <address>"), which
    waits for the owner's Send again (an earlier attempt means it never goes alone: may_send_alone). Returns the line."""
    import next_actions
    line = hold(db, job['id'], job['suggestion_id'], 'bounced', addresses, now, BOUNCED_HELD.format(addresses[0]))
    action = next_actions.selected(next_action, job['revision'])
    new = bounces.retarget(db, action, route=bounces.follow_up_route(db, job['suggestion_id']))
    if new:
        current = json.loads(next_action) if isinstance(next_action, str) else next_action
        if current.get('kind') == 'menu':
            current = {**current, 'actions': [new if a.get('revision') == job['revision'] else a for a in current['actions']]}
        else:
            current = new
        db.execute('UPDATE suggestions SET next_action=? WHERE id=?', (next_actions.canonical(current), job['suggestion_id']))
    return line


def owned_by_other(db, project_id):
    """A teammate owns the project (record_owners), so their Machine follows it up, not this one."""
    try:
        row = db.execute('SELECT owner FROM record_owners WHERE node_id=?', ('project:' + str(project_id),)).fetchone()
    except Exception:  # noqa: BLE001 - no owners table: the owner here
        return False
    return bool(row and row[0] and row[0] != 'me')


def email_bounced(db, msgs):
    """The project's email can't reach them: every To of the owner's latest email in it bounced and didn't work since
    (bounces.flags), and none of them has another working address. Then no follow-up goes by email: another allowed
    channel where the conversation is, or none."""
    ours = [x for x in msgs if x['mine'] and x['channel'] == 'email']
    if not ours:
        return False
    row = db.execute('SELECT metadata FROM events WHERE id=?', (ours[-1]['id'],)).fetchone()
    if not row:
        return False
    to = bounces.addresses_in(_meta(row['metadata']).get('to'))
    # With a working address for any of them, email goes on there (the draft's To moves: bounces.steer)
    return bool(to) and set(bounces.flags(db, to)) >= set(to) and not any(bounces.working(db, a) for a in to)


def bounced(db, event_id, address, now):
    """A follow-up that went out to this address and bounced: marked on the project's list ("Follow-up 2 bounced"), with
    "Email bounced" in its to-do's history. The project's next one then skips email (email_bounced). Returns the to-dos."""
    report = db.execute('SELECT at,original_id,thread_id FROM email_bounce_events WHERE event_id=? AND address=?', (event_id, address)).fetchone()
    if not report:
        return []
    at = parse(report['at'])
    rows = db.execute("SELECT f.suggestion_id,j.rfc_message_id,j.payload FROM follow_up_cards f JOIN action_jobs j ON j.suggestion_id=f.suggestion_id "
                      "WHERE f.state='sent' AND f.why IS NULL AND j.status='sent' AND j.updated_at>=? AND j.updated_at<=?",
                      ((at - dt.timedelta(days=7)).isoformat(), (at + dt.timedelta(minutes=5)).isoformat())).fetchall()
    marked = []
    for r in rows:
        payload = _meta(r['payload'])
        if payload.get('kind') != 'email' or address not in {str(a).lower() for a in payload.get('to') or ()}:
            continue
        same = (report['original_id'] and r['rfc_message_id'] == report['original_id']) or (
            report['thread_id'] and payload.get('thread_id') == report['thread_id'])
        if not same:
            continue
        db.execute("UPDATE follow_up_cards SET why='bounced' WHERE suggestion_id=?", (r['suggestion_id'],))
        decision_rows.write(db, 'follow-up-bounced:' + r['suggestion_id'], r['suggestion_id'], 'bounced', WHY['bounced'], 'assistant', now, who=decision_rows.BY_RULE, ignore=True)
        marked.append(r['suggestion_id'])
    return marked


def open_card(db, project_id):
    return db.execute("SELECT f.*,s.status FROM follow_up_cards f JOIN suggestions s ON s.id=f.suggestion_id WHERE f.project_id=? AND f.state='open' "
                      'ORDER BY f.created_at DESC LIMIT 1', (project_id,)).fetchone()


def waiting_todo(db, after_event, unique=False):
    """An open to-do that already waits on them in this waiting point's conversation: the message itself, or another one
    of its email thread, is on it, and it is Waiting on others (or back as Still waiting on). A follow-up there is that
    to-do's own nudge, never a second to-do beside it. Its id, newest first, or None. A freeform reply needs an
    unambiguous match (unique), so two waits on the same conversation leave both alone."""
    row = db.execute("SELECT account_id,kind,json_extract(metadata,'$.thread_id') thread FROM events WHERE id=? AND deleted=0", (after_event,)).fetchone()
    if not row:
        return None
    found = db.execute(
        "SELECT DISTINCT s.id FROM ref_suggestion_events j JOIN suggestions s ON s.id=j.suggestion_id WHERE s.handled_hint IS NULL "
        "AND ((s.status='prepared' AND json_extract(s.outcome,'$.state')='waiting') OR (s.status='pending' AND json_extract(s.outcome,'$.state')='still_waiting')) "
        "AND (j.ref=? OR (? IS NOT NULL AND j.ref IN (SELECT id FROM events WHERE account_id=? AND kind=? AND deleted=0 AND json_extract(metadata,'$.thread_id')=?))) "
        "AND s.id NOT IN (SELECT suggestion_id FROM follow_up_cards WHERE state='open') ORDER BY s.created_at DESC LIMIT ?",
        (after_event, row['thread'], row['account_id'], row['kind'], row['thread'], 2 if unique else 1)).fetchall()
    return found[0][0] if len(found) == 1 else None


def plan(db, now, sendable, mine=mine_default, own=None, work=None, only=None):
    """Every project follow-ups are on for, with where it stands: [{'project', 'board', 'settings', 'source', 'state',
    'next_at', 'n', 'after', 'after_at', 'channel', 'reason', 'pause'}]. state as schedule's, or 'off' with a reason, 'open'
    when a follow-up to-do is out for it already, or 'paused' (pause: the pause that holds it) instead of due, waiting or
    a round's end. own: the owner's {'emails', 'names'}, to read quoted history
    (earlier_sends). work: the owner's work week (work_week), for Only on work days. only: just this project's (its
    page), as each project's is worked out on its own."""
    if not any_on(db):
        return []
    boards = {b['id']: b for b in db.execute('SELECT * FROM boards').fetchall()}
    on_boards = {r[0] for r in db.execute("SELECT ref FROM follow_up_rules WHERE scope='board'")}
    own_rules = {r[0] for r in db.execute("SELECT ref FROM follow_up_rules WHERE scope='project'")}
    ids = sorted(own_rules | {r[0] for r in db.execute('SELECT id FROM projects WHERE board_id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(on_boards)),))}
                 if on_boards else own_rules)
    if only is not None:
        ids = [pid for pid in ids if pid == only]
    out = []
    for pid in ids:
        p = db.execute('SELECT * FROM projects WHERE id=?', (pid,)).fetchone()
        if not p:
            continue
        settings, source = effective(db, p)
        board = boards.get(p['board_id'])
        item = {'project': p, 'board': board, 'settings': settings, 'source': source}
        reason = stop_reason(p, settings, source, board, owned_by_other(db, pid))
        if reason:
            out.append({**item, 'state': 'off', 'reason': reason, 'next_at': None})
            continue
        days = stage_rule(settings, board, p['stage'])[1] if source == 'board' and board is not None else settings['days']
        msgs = messages(db, pid, mine)
        prior, since, counted = earlier_sends(db, msgs, own)
        held = paused(db, p, now)
        if held:
            item['pause'] = held
        found = {**schedule(msgs, settings, now, days, prior, since, pauses_of(db, p, now), work_for(db, p, settings, work)), 'counted': counted}
        if found['state'] in ('due', 'waiting') and found['after'] is not None:
            done = db.execute('SELECT state FROM follow_up_cards WHERE project_id=? AND after_event=?', (pid, found['after'])).fetchone()
            if done:  # this waiting point was followed up already (or skipped): the next one is the follow-up itself
                found = {**found, 'state': 'open' if done['state'] == 'open' else 'handled', 'next_at': None}
                if done['state'] == 'stopped' and db.execute("SELECT 1 FROM follow_up_cards WHERE project_id=? AND after_event=? AND why='bounced'",
                                                             (pid, found['after'])).fetchone():
                    found = {**found, 'state': 'off'}  # its draft stopped when the address bounced
                    item['reason'] = 'bounced'
        if found['state'] in ('last', 'ended', 'due', 'waiting', 'open', 'handled') and found['after'] is not None:
            ended = db.execute('SELECT n,moved,judged,at FROM follow_up_ends WHERE project_id=? AND after_event=?', (pid, found['after'])).fetchone()
            if ended:
                found = {**found, 'state': 'stopped', 'next_at': None, 'end': dict(ended)}
        if found['state'] == 'due' and found['after'] is not None:
            waits = waiting_todo(db, found['after'])
            if waits:  # an open to-do waits on them in this conversation: the follow-up is its nudge (App.follow_up_step brings it back)
                found = {**found, 'state': 'open', 'next_at': None, 'waits': waits}
        if found['state'] == 'ended':
            # Only a round that went out from here ends by itself: a follow-up sent since their last reply
            theirs = max((m['at'] for m in msgs if not m['mine']), default='')
            ours = db.execute("SELECT 1 FROM follow_up_cards WHERE project_id=? AND state='sent' AND after_at>=?", (pid, theirs)).fetchone()
            # ...or one the thread itself shows: the owner's earlier sends already reached the maximum
            found = {**found, 'state': 'end' if ours or found.get('prior') else 'done'}
        elif found['state'] == 'last':
            found = {**found, 'state': 'done'}
        reachable = {m['channel'] for m in msgs}
        # Their address bounced: no follow-up by email. Another allowed channel where the conversation already is (as
        # pick_channel moves off a channel that can't send), else it stops: "Email bounced".
        blocked = found['state'] in ('due', 'waiting') and email_bounced(db, msgs)
        if blocked:
            channel = pick_channel(found['channel'], found['tail'], settings, set(sendable) - {'email'}, reachable - {'email'})
            if not channel:
                found = {**found, 'state': 'off', 'next_at': None}
                item['reason'] = 'bounced'
        else:
            channel = pick_channel(found['channel'], found['tail'], settings, sendable, reachable) if found['state'] == 'due' else found['channel']
        if found['state'] == 'due' and not channel:
            found = {**found, 'state': 'off', 'next_at': None}
            item['reason'] = 'channel'
        if held and found['state'] in ('due', 'waiting', 'end'):
            found = {**found, 'state': 'paused', 'next_at': None}  # nothing drafted or ended while paused; the clock stands still
        out.append({**item, **found, 'channel': channel, 'messages': len(msgs)})
    return out


def end(db, item, now, judged=False):
    """A round ends without a reply: the project gets the quiet note (follow_up_ends, "No reply after N follow-ups",
    or "Follow-ups stopped" when none went out) and, once one went out, when the setting says so and the board has the stage, moves to Stalled or declined (unless the owner moved it
    by hand since the waiting point). Once per waiting point. Returns the note's {n, moved}."""
    p, board = item['project'], item['board']
    n = max(0, int(item['n']) - 1)  # the follow-ups that went out: the first message of the round isn't one
    moved = False
    # Stopped before any went out (Stop follow-ups here on the first one): "Follow-ups stopped", and it stays where it is
    if n and stalls(item['settings'] or {}, board) and p['stage'] != STALLED and not (
            p['stage_by'] == 'owner' and p['stage_at'] and parse(p['stage_at']) > parse(item['after_at'])):
        reason = f'No reply after {n} follow-ups' if n != 1 else 'No reply after 1 follow-up'
        db.execute('INSERT INTO project_moves(project_id,board_id,stage,reason,event_id,source,at,created_at) VALUES(?,?,?,?,?,?,?,?)',
                   (p['id'], p['board_id'], STALLED, reason, item['after'], 'follow_up', now, now))
        db.execute("UPDATE projects SET stage=?,stage_reason=?,stage_event_id=?,stage_by='review',stage_at=? WHERE id=?",
                   (STALLED, reason, item['after'], now, p['id']))
        moved = True
    db.execute('INSERT OR IGNORE INTO follow_up_ends(project_id,after_event,n,moved,judged,at) VALUES(?,?,?,?,?,?)',
               (p['id'], item['after'], n, int(moved), int(judged), now))
    return {'n': n, 'moved': moved}


def due(db, now, sendable, mine=mine_default, own=None, work=None):
    return [x for x in plan(db, now, sendable, mine, own, work) if x['state'] == 'due']


# ------------------------------------------------------------------ what the dashboard shows

def setting_view(settings, source=None):
    return {**(settings or defaults()), **({'source': source} if source else {})}


def panel(db, scope, ref, sendable, now, sides=None):
    """The settings panel: the setting, the board's stages (on by default or not), the channels that can send, Careful,
    and whether Only on work days is on when the owner didn't choose (workdays: by the area)."""
    ref = int(ref or 0)
    if scope == 'board':
        board = db.execute('SELECT * FROM boards WHERE id=?', (ref,)).fetchone()
        if not board:
            raise OwnerError('That board is gone')
        own = rule(db, 'board', ref)
        view = {'scope': 'board', 'id': ref, 'name': board['name'], 'settings': setting_view(own), 'stalled': bool(board['side']),
                'stages': [{'name': n, 'open': o} for n, o in board_stages(board) if n != STALLED], 'pause': current_pause(db, 'board', ref, now),
                'workdays_default': True}  # a board is Work
    elif scope == 'project':
        p = db.execute('SELECT * FROM projects WHERE id=?', (ref,)).fetchone()
        if not p:
            raise OwnerError('That project is gone')
        own = rule(db, 'project', ref)
        board = db.execute('SELECT * FROM boards WHERE id=?', (p['board_id'],)).fetchone() if p['board_id'] else None
        board_rule = rule(db, 'board', board['id']) if board else None
        view = {'scope': 'project', 'id': ref, 'name': p['name'], 'settings': setting_view(own or board_rule), 'own': own is not None,
                'stalled': bool(board and board['side']),
                'board': {'id': board['id'], 'name': board['name'], 'on': bool(board_rule and board_rule.get('on'))} if board else None,
                'pause': paused(db, p, now),  # scope 'board': its board's pause holds it (resumed on the board)
                'workdays_default': area(db, p, sides) != 'personal'}
    else:
        raise OwnerError('Follow-ups are set for a board or a project')
    view.update(channels=[c for c in CHANNELS if c in sendable], careful=careful(db))
    return view


def views(db, now, sendable, mine=mine_default, own=None, work=None, only=None):
    """{'boards': {board_id: {'on', 'next_at', 'pause'}}, 'projects': {project_id: {'on', 'state', 'next_at', 'n', 'max', 'own',
    'end', 'pause'}}}: next_at the next follow-up's date (due or waiting), end the quiet note when a round ended without a
    reply, pause the pause that holds it (current_pause, paused) or None. only: one project's (then a board's next_at
    counts that project only)."""
    out = {'boards': {}, 'projects': {}}
    try:
        for r in db.execute("SELECT ref,settings FROM follow_up_rules WHERE scope='board'"):
            on = bool(json.loads(r[1]).get('on'))
            out['boards'][r[0]] = {'on': on, 'next_at': None, 'pause': current_pause(db, 'board', r[0], now) if on else None}
        items = plan(db, now, sendable, mine, own, work, only)
    except Exception:  # noqa: BLE001 - the board shows without it
        return out
    for x in items:
        p = x['project']
        state = x['state']
        due_at = x.get('next_at') if state in ('due', 'waiting') else None
        out['projects'][p['id']] = {'on': state != 'off', 'state': state, 'reason': x.get('reason'), 'next_at': due_at, 'n': x.get('n'),
                                    'max': (x['settings'] or {}).get('max'), 'own': x['source'] == 'project', 'end': x.get('end'),
                                    'pause': x.get('pause')}
        b = out['boards'].get(p['board_id'])
        if b and b['on'] and x['source'] == 'board' and due_at:
            b['next_at'] = min(filter(None, [b['next_at'], due_at]))
    return out


def activity(db, project_id, limit=6):
    """A project's follow-ups, newest first: what went out (by itself or after the owner's Send), skipped or stopped.
    A skipped one that can still come back (can_bring_back) carries its to-do's id as back."""
    rows = db.execute('SELECT suggestion_id,n,of_max,channel,state,auto,why,created_at,closed_at FROM follow_up_cards WHERE project_id=? '
                      'ORDER BY created_at DESC LIMIT ?', (int(project_id), limit)).fetchall()
    return [{**{k: r[k] for k in r.keys() if k != 'suggestion_id'}, **({'back': r['suggestion_id']} if can_bring_back(db, r['suggestion_id']) else {})}
            for r in rows]


SKIP_BACK = 'Bring back'  # the decision's note when a skipped follow-up comes back


def _comes_back(db, suggestion_id):
    """The follow-up card that the owner's word can open again, or None: skipped, stopped by the owner or judged (never
    a hard fact: a reply, someone else's follow-up, the project won, lost or archived), while it is the project's latest
    follow-up and nothing else for the project is open."""
    row = db.execute("SELECT f.*,s.status,s.closed_from,s.next_action FROM follow_up_cards f JOIN suggestions s ON s.id=f.suggestion_id "
                     "WHERE f.suggestion_id=? AND (f.state='skipped' OR f.state='stopped' AND f.why IN ('owner','judged'))", (suggestion_id,)).fetchone()
    if not row or db.execute("SELECT 1 FROM follow_up_cards WHERE project_id=? AND suggestion_id<>? AND (state='open' OR created_at>?)",
                             (row['project_id'], suggestion_id, row['created_at'])).fetchone():
        return None
    if row['state'] == 'stopped' and db.execute('SELECT 1 FROM follow_up_ends e JOIN projects p ON p.id=e.project_id WHERE e.project_id=? '
                                                'AND e.after_event=? AND e.moved=1 AND p.stage=?', (row['project_id'], row['after_event'], STALLED)).fetchone():
        return None  # the round's end moved it to Stalled or declined, and it's still there: the owner moves it back first
    return row


def can_bring_back(db, suggestion_id):
    """Bring back: a closed follow-up (_comes_back) whose draft is still there (closed ready, not while it was written)."""
    row = _comes_back(db, suggestion_id)
    return bool(row and row['status'] == 'rejected' and row['closed_from'] == 'prepared' and row['next_action'])


def reopen(db, suggestion_id):
    """The owner's word opens a closed follow-up again (Bring back, a message in its chat, Undo, Reopen): its waiting
    point is open, and a round the owner or a judgment ended is no longer over. True when it was opened."""
    row = _comes_back(db, suggestion_id)
    if not row:
        return False
    db.execute("UPDATE follow_up_cards SET state='open',why=NULL,closed_at=NULL WHERE suggestion_id=?", (suggestion_id,))
    if row['state'] == 'stopped':
        db.execute('DELETE FROM follow_up_ends WHERE project_id=? AND after_event=?', (row['project_id'], row['after_event']))
    db.execute("UPDATE deliveries SET status='grouped' WHERE suggestion_id=? AND status='cancelled' AND message_id IS NULL AND ?",
               (suggestion_id, int(bool(row['grouped']))))
    return True


def bring_back(db, suggestion_id, decision_id, now):
    """A skipped follow-up back in the review: its to-do ready again with the same draft, the waiting point open. The
    thread is still checked right before it goes, and a reply since closes it as usual (settle)."""
    if not can_bring_back(db, suggestion_id):
        raise OwnerError('This follow-up can’t come back anymore.')
    reopen(db, suggestion_id)
    db.execute('UPDATE suggestions SET undo_until=NULL,closed_decision_id=NULL,feedback_until=NULL WHERE id=?', (suggestion_id,))
    todo_moves.transition(db, suggestion_id, todo_states.PREPARED, 'follow_up_back', at=now)
    decision_rows.write(db, decision_id, suggestion_id, 'reopen', SKIP_BACK, 'dashboard', now, who=decision_rows.AS_NAMED)
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
    return {'id': suggestion_id, 'status': 'prepared'}


# ------------------------------------------------------------------ the owner decides when to stop

def _outcome(text):
    try:
        found = json.loads(text) if isinstance(text, str) else text
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def _address_questions(db, room):
    """Existing drafts or questions that need an address choice a delivery report has now resolved."""
    import next_actions
    if room <= 0:
        return []
    found = []
    for r in db.execute("SELECT f.suggestion_id,f.project_id,f.after_event,f.after_at,f.state,s.next_action,s.outcome "
                        "FROM follow_up_cards f JOIN suggestions s ON s.id=f.suggestion_id "
                        "WHERE f.state='open' AND f.channel='email' AND s.status='prepared' "
                        "AND (s.next_action IS NOT NULL OR (json_valid(s.outcome) AND json_extract(s.outcome,'$.state')='needs_you')) "
                        "AND NOT EXISTS(SELECT 1 FROM action_jobs j WHERE j.suggestion_id=s.id) "
                        "AND NOT EXISTS(SELECT 1 FROM todo_moves m WHERE m.suggestion_id=s.id AND m.reason='follow_up_address') "
                        "AND NOT EXISTS(SELECT 1 FROM scheduled_sends ss WHERE ss.suggestion_id=s.id AND ss.state='waiting')"):
        drafts = next_actions.actions(r['next_action'])
        options = drafts[0].get('to_options') if len(drafts) == 1 else None
        if not (options or not drafts and _outcome(r['outcome']).get('state') == 'needs_you'):
            continue
        route = bounces.follow_up_route(db, r['suggestion_id'])
        if route and (not options or {str(a).lower() for a in options} <= route['bad'] | {route['to']}):
            found.append(r)
            if len(found) >= room:
                break
    return found


def rewrite_judged(db, now, mine=mine_default):
    """Follow-ups an earlier version closed on its own judgment (follow_up_ends.judged, the to-do stopped 'judged'), or
    whose preparation still said follow_up:'stop' without a draft, or saved no draft and no reason: open again, to be drafted on this pass, unless the
    project had a reply since or the round's end moved it. Returns the to-dos to prepare again."""
    out = []
    rows = db.execute("SELECT f.suggestion_id,f.project_id,f.after_event,f.after_at,f.state FROM follow_up_cards f JOIN follow_up_ends e "
                      "ON e.project_id=f.project_id AND e.after_event=f.after_event WHERE f.state='stopped' AND f.why='judged' AND e.judged=1 AND e.moved=0").fetchall()
    # outcome keeps only `state` in the clear when messages are sealed (message_seal.DERIVED_JSON): follow_up is read from the row
    rows += [r for r in db.execute("SELECT f.suggestion_id,f.project_id,f.after_event,f.after_at,f.state,s.outcome FROM follow_up_cards f "
                                   "JOIN suggestions s ON s.id=f.suggestion_id WHERE f.state='open' AND s.status='prepared' AND json_valid(s.outcome) "
                                   "AND json_extract(s.outcome,'$.state')='already_done'").fetchall() if _outcome(r['outcome']).get('follow_up') == 'stop']
    # An open one whose preparation saved no draft and no reason the owner can act on (it said it was waiting, done, ...):
    # the review showed it with nothing to send. Drafted on this pass too.
    rows += db.execute("SELECT f.suggestion_id,f.project_id,f.after_event,f.after_at,f.state FROM follow_up_cards f JOIN suggestions s ON s.id=f.suggestion_id "
                       "WHERE f.state='open' AND s.status='prepared' AND s.next_action IS NULL AND (s.outcome IS NULL OR NOT json_valid(s.outcome) "
                       "OR coalesce(json_extract(s.outcome,'$.state'),'') NOT IN ('already_done','needs_you'))").fetchall()
    # Closed as "Someone already followed up" with no newer message in the project or its own conversation: an earlier
    # version closed it on its preparation's word alone (settle). Open again unless the round went on without it.
    rows += [{**dict(r), 'state': 'unhandled'} for r in db.execute(
        "SELECT f.suggestion_id,f.project_id,f.after_event,f.after_at,f.created_at FROM follow_up_cards f JOIN suggestions s ON s.id=f.suggestion_id "
        f"WHERE f.state='stopped' AND f.why='handled' AND s.status='{todo_states.REJECTED}' AND NOT EXISTS(SELECT 1 FROM follow_up_cards g "
        "WHERE g.project_id=f.project_id AND g.suggestion_id<>f.suggestion_id AND (g.state='open' OR g.created_at>f.created_at))").fetchall()
        if not thread_news(db, r['suggestion_id'], mine)]
    room = DRAFTING - db.execute("SELECT count(*) FROM preparations p JOIN follow_up_cards f ON f.suggestion_id=p.suggestion_id "
                                 "WHERE p.status IN ('queued','starting','running')").fetchone()[0]
    address_questions = _address_questions(db, room - len(rows))
    rows += address_questions
    for r in rows:
        sid = r['suggestion_id']
        project = db.execute('SELECT * FROM projects WHERE id=?', (r['project_id'],)).fetchone()
        if project and paused(db, project, now):
            continue  # paused: drafted after the resume
        later = [m for m in messages(db, r['project_id'], mine) if parse(m['at']) > parse(r['after_at']) and m['id'] != r['after_event']]
        if any(not m['mine'] for m in later) or r['state'] == 'unhandled' and later:
            continue  # they answered since (or, for one closed as handled, anyone wrote): nothing to follow up
        if r['state'] == 'stopped' and not reopen(db, sid):
            continue
        if r['state'] == 'unhandled':
            db.execute("UPDATE follow_up_cards SET state='open',why=NULL,closed_at=NULL WHERE suggestion_id=?", (sid,))
            db.execute('UPDATE suggestions SET undo_until=NULL,closed_decision_id=NULL,feedback_until=NULL WHERE id=?', (sid,))
        if r in address_questions:
            db.execute('UPDATE suggestions SET next_action=NULL WHERE id=?', (sid,))
        db.execute('UPDATE suggestions SET early=1,outcome=NULL WHERE id=?', (sid,))
        todo_moves.transition(db, sid, todo_states.ACCEPTED,
                              'follow_up_address' if r in address_questions else 'follow_up_redraft', at=now)
        db.execute("UPDATE deliveries SET status='grouped' WHERE suggestion_id=? AND status='cancelled' AND message_id IS NULL "
                   "AND EXISTS(SELECT 1 FROM follow_up_cards WHERE suggestion_id=? AND grouped=1)", (sid, sid))
        db.execute("UPDATE deliveries SET status='queued' WHERE suggestion_id=? AND status='cancelled' AND message_id IS NULL", (sid,))
        out.append(sid)
    return out


ADVICE_MAX = 160  # characters of why The Machine would stop here


def advise(db, suggestion_id, why, now):
    """Past the minimum, the preparation thinks another follow-up isn't worth it: it still writes the draft and says why
    (the review shows "The Machine would stop here: <why>" and leaves it unchecked). None clears it (a draft written on
    the owner's word, "keep trying")."""
    if why:
        db.execute('INSERT OR REPLACE INTO follow_up_advice(suggestion_id,why,at) VALUES(?,?,?)', (suggestion_id, ' '.join(str(why).split())[:ADVICE_MAX], now))
    else:
        db.execute('DELETE FROM follow_up_advice WHERE suggestion_id=?', (suggestion_id,))


def stop_here(db, suggestion_id, decision_id, now):
    """Stop follow-ups here, the owner's pick in the review: this round ends like one with no reply (the project's quiet
    note, Stalled or declined when that is on), and the to-do closes, sending nothing. Bring back undoes it."""
    f = db.execute("SELECT * FROM follow_up_cards WHERE suggestion_id=? AND state='open'", (suggestion_id,)).fetchone()
    if not f:
        raise OwnerError('This follow-up isn’t open anymore.')
    p = db.execute('SELECT * FROM projects WHERE id=?', (f['project_id'],)).fetchone()
    if p:
        settings = effective(db, p)[0]
        board = db.execute('SELECT * FROM boards WHERE id=?', (p['board_id'],)).fetchone() if p['board_id'] else None
        end(db, {'project': p, 'board': board, 'settings': settings, 'n': f['n'], 'after': f['after_event'], 'after_at': f['after_at']}, now)
    close(db, suggestion_id, 'owner', now, source='dashboard', decision_id=decision_id)
    return {'id': suggestion_id, 'state': 'stopped'}


# ------------------------------------------------------------------ open follow-up to-dos

WHY = {
    'replied': 'They replied, so this follow-up isn’t needed.',
    'handled': 'Someone already followed up, so this one isn’t needed.',
    'archived': 'The project was archived, so follow-ups stopped.',
    'won': 'The project was won, so follow-ups stopped.',
    'lost': 'The project was lost, so follow-ups stopped.',
    'stalled': 'The project moved to Stalled or declined, so follow-ups stopped.',
    'stage': 'Follow-ups are off for this stage now.',
    'off': 'Follow-ups were turned off.',
    'teammate': 'A teammate owns this project now; their Machine follows it up.',
    'judged': 'Another follow-up isn’t worth it now, so follow-ups stopped.',
    'bounced': 'Email bounced, so follow-ups stopped.',
    'owner': 'Follow-ups stopped here.',
}


def close(db, suggestion_id, why, now, state='stopped', source='assistant', decision_id=None):
    """Close an open follow-up to-do (WHY says why in the to-do's history): by itself on a hard fact, or as the owner
    said (Stop follow-ups here)."""
    db.execute("UPDATE follow_up_cards SET state=?,why=?,closed_at=? WHERE suggestion_id=? AND state='open'", (state, why, now, suggestion_id))
    # The owner's own close keeps where it was (closed_from: its draft can come back, can_bring_back)
    db.execute("UPDATE suggestions SET closed_from=CASE WHEN ? THEN status ELSE closed_from END,early=0 "
               f"WHERE id=? AND status NOT IN {todo_states.sql(todo_states.CLOSED)}", (int(source == 'dashboard'), suggestion_id))
    if todo_moves.transition(db, suggestion_id, todo_states.REJECTED, 'follow_up_' + why, only=todo_states.OPEN, at=now):
        decision_rows.write(db, decision_id or 'follow-up-' + why + ':' + suggestion_id, suggestion_id, 'reject', WHY.get(why, why), source, now, who=decision_rows.AS_NAMED)
        db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','starting','running','blocked')",
                   (now, suggestion_id))
        db.execute("UPDATE deliveries SET status='cancelled',reminder=0,needs_edit=CASE WHEN message_id IS NULL THEN needs_edit ELSE 1 END,updated_at=? "
                   'WHERE suggestion_id=?', (now, suggestion_id))


def thread_news(db, suggestion_id, mine=mine_default):
    """Messages newer than a follow-up's evidence in its own conversations (the email thread or chat the to-do is
    about; machine/store/newer_messages.py), oldest first: [{'id', 'mine'}]. Only these show that someone
    followed it up already or answered."""
    from machine.store.newer_messages import newer_activity  # the app's own check, so both judge one conversation alike
    from machine.store.evidence_moments import Moments
    row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    try:
        ids = [i for i in json.loads(row[0] or '[]') if isinstance(i, int)] if row else []
    except ValueError:
        ids = []
    moments = Moments(db, ids)
    found = [x['id'] for x in newer_activity(db, ids, limit=50, after=moments.everywhere or '', moments=moments)]
    rows = {r['id']: r for r in db.execute('SELECT id,kind,occurred_at,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                           (json.dumps(found),))}
    return [{'id': i, 'mine': mine(dict(rows[i]))} for i in found if i in rows]


def settle(db, now, mine=mine_default):
    """Open follow-up to-dos: mark the ones the owner closed (sent, skipped), leave the ones a review took over as normal
    to-dos, and close the rest when a stop condition holds. A pause is none: paused ones stay open. Returns
    [(suggestion_id, why)] closed by itself."""
    closed = []
    stopped(db, now)
    for f in db.execute("SELECT f.*,s.status,s.created_at card_at FROM follow_up_cards f JOIN suggestions s ON s.id=f.suggestion_id "
                        "WHERE f.state='open'").fetchall():
        sid = f['suggestion_id']
        jobs = [r[0] for r in db.execute('SELECT status FROM action_jobs WHERE suggestion_id=?', (sid,))]
        if 'sent' in jobs:
            db.execute("UPDATE follow_up_cards SET state='sent',closed_at=? WHERE suggestion_id=?", (now, sid))
            continue
        if f['status'] in todo_states.CLOSED:
            db.execute("UPDATE follow_up_cards SET state='skipped',closed_at=? WHERE suggestion_id=?", (now, sid))
            continue
        if any(s in ('queued', 'sending', 'uncertain') for s in jobs) or db.execute(
                "SELECT 1 FROM scheduled_sends WHERE suggestion_id=? AND state='waiting'", (sid,)).fetchone():
            continue  # on its way, or scheduled (machine/store/send_later.py): the outbox settles it
        if db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND choice='update' AND created_at>=?", (sid, f['card_at'])).fetchone():
            # A review brought new news onto it: a normal to-do now, with its own notification
            db.execute("UPDATE follow_up_cards SET state='detached',why='update',closed_at=? WHERE suggestion_id=?", (now, sid))
            db.execute("UPDATE deliveries SET status='queued' WHERE suggestion_id=? AND status='grouped'", (sid,))
            continue
        p = db.execute('SELECT * FROM projects WHERE id=?', (f['project_id'],)).fetchone()
        if not p:
            close(db, sid, 'archived', now)
            closed.append((sid, 'archived'))
            continue
        settings, source = effective(db, p)
        board = db.execute('SELECT * FROM boards WHERE id=?', (p['board_id'],)).fetchone() if p['board_id'] else None
        why = stop_reason(p, settings, source, board, owned_by_other(db, p['id']))
        if not why:
            msgs = messages(db, p['id'], mine)
            later = [m for m in msgs if parse(m['at']) > parse(f['after_at']) and m['id'] != f['after_event']]
            why = 'replied' if any(not m['mine'] for m in later) else 'handled' if later else None
            if not why and f['channel'] == 'email' and email_bounced(db, msgs):
                why = 'bounced'  # their address bounced: this email draft can't reach them
        if not why:
            outcome = db.execute('SELECT outcome FROM suggestions WHERE id=?', (sid,)).fetchone()
            try:
                outcome = json.loads(outcome[0] or '{}') if outcome else {}
            except ValueError:
                outcome = {}
            # The preparation found it handled: closed only when its own conversation shows a newer message (theirs: a
            # reply; the owner's or a teammate's: someone followed up). Never on the model's word alone, and never
            # because of another project or another follow-up of the batch: without that message it stays open and
            # says why, and the owner decides (as with advise)
            if outcome.get('state') == 'already_done' and outcome.get('follow_up') != 'stop':
                news = thread_news(db, sid, mine)
                why = ('replied' if any(not m['mine'] for m in news) else 'handled') if news else None
        if why:
            close(db, sid, why, now)
            closed.append((sid, why))
    return closed


def earlier_texts(db, project_id, limit=6):
    """What earlier follow-ups on this project said (sent ones, newest first), so a new one never repeats them."""
    out = []
    for r in db.execute("SELECT j.payload FROM follow_up_cards f JOIN action_jobs j ON j.suggestion_id=f.suggestion_id "
                        "WHERE f.project_id=? AND j.status='sent' ORDER BY j.updated_at DESC LIMIT ?", (int(project_id), limit)):
        try:
            out.append(str(json.loads(r[0]).get('body') or ''))
        except ValueError:
            continue
    return [t for t in out if t]


def short_name(name, board):
    """A project's name without its board's in front: on the board "Editorial listing exchanges", the project
    "Editorial listing exchanges: Acme" is "Acme", also when that front was cut short to fit ("Editorial listing
    exchang: Acme"). Any other name stays as it is."""
    name, board = str(name or ''), ' '.join(str(board or '').split())
    head, sep, rest = name.partition(': ')
    head = ' '.join(head.split())
    if sep and rest.strip() and board and len(head) >= min(len(board), 8) and board.lower().startswith(head.lower()):
        return rest.strip()
    return name


def cards_view(db, ids):
    """{suggestion_id: {...}} for the to-do list: which follow-up a to-do is, and the board it groups under."""
    if not ids:
        return {}
    given = (json.dumps(list(ids)),)
    try:
        rows = db.execute('SELECT f.*,p.name project,b.name board FROM follow_up_cards f LEFT JOIN projects p ON p.id=f.project_id '
                          "LEFT JOIN boards b ON b.id=f.board_id WHERE f.suggestion_id IN (SELECT value FROM json_each(?)) AND f.state IN ('open','sent','skipped','stopped')",
                          given).fetchall()
        advice = {r[0]: r[1] for r in db.execute('SELECT suggestion_id,why FROM follow_up_advice WHERE suggestion_id IN (SELECT value FROM json_each(?))', given)}
    except Exception:  # noqa: BLE001 - no table yet
        return {}
    return {r['suggestion_id']: {'project': r['project'], 'name': short_name(r['project'], r['board']), 'project_id': 'project:' + str(r['project_id']), 'board': r['board'],
                                 'group': ('board:' + str(r['board_id'])) if r['grouped'] and r['board_id'] else None,
                                 'n': r['n'], 'max': r['of_max'], 'channel': r['channel'], 'auto': bool(r['auto']), 'state': r['state'],
                                 **({'bounced': True} if r['why'] == 'bounced' else {}),
                                 **({'back': True} if r['state'] in ('skipped', 'stopped') and can_bring_back(db, r['suggestion_id']) else {}),
                                 **({'advice': advice[r['suggestion_id']]} if r['suggestion_id'] in advice else {})}
            for r in rows}


def drafted_today(db, now):
    since = (parse(now) - dt.timedelta(days=1)).isoformat()
    return db.execute('SELECT count(*) FROM follow_up_cards WHERE created_at>=?', (since,)).fetchone()[0]


def late_ids(db, now):
    """Open follow-ups that reached their longest wait: they go ahead like other background work."""
    out = set()
    for f in db.execute("SELECT f.suggestion_id,f.project_id,f.after_at FROM follow_up_cards f WHERE f.state='open'").fetchall():
        p = db.execute('SELECT * FROM projects WHERE id=?', (f['project_id'],)).fetchone()
        settings = (effective(db, p)[0] if p else None) or defaults()
        if parse(now) >= parse(f['after_at']) + dt.timedelta(days=max(int(settings['days']), int(settings.get('max_days') or 0))):
            out.add(f['suggestion_id'])
    return out


def sendable(accounts):
    """The channels the owner's connected accounts can send on (one from a Fleet grant reads only)."""
    import next_actions
    from machine.shared_accounts import received  # noqa: PLC0415
    out = set()
    for a in accounts:
        if received(a):
            continue
        service = a.get('service', 'gmail')
        if service in ('gmail', 'outlook', 'imap') and next_actions.mail_account(a):
            out.add('email')
        elif service == 'intercom' and next_actions.intercom_replies_on(a):
            out.add('intercom')
        elif service in ('linkedin', 'whatsapp', 'slack', 'telegram', 'signal'):
            out.add(service)
    return out


def covered(db):
    """Event ids on projects that automated follow-ups look after, so "Possibly slipped" doesn't offer a second nudge."""
    if not any_on(db):
        return set()
    out = set()
    for p in db.execute('SELECT * FROM projects WHERE closed_at IS NULL').fetchall():
        settings, _ = effective(db, p)
        if settings and settings.get('on'):
            out |= {m['id'] for m in messages(db, p['id'], lambda e: True)}
    return out


# ------------------------------------------------------------------ sending several in a row

def sender(action):
    """Which account a follow-up goes out from, for the spacing: the email's From address, or the channel's account."""
    if action.get('kind') == 'email':
        return 'email:' + str(action.get('from') or '').strip().lower()
    return str(action.get('kind') or '') + ':' + str(action.get('account_id') or '')


def gap(draw=random.uniform):
    """Seconds until the next follow-up from the same account may go: random in SEND_GAP, less the outbox's tick."""
    return draw(SEND_GAP[0], SEND_GAP[1] - SEND_TICK)


def queued(db, suggestion_id, job_id, action, now):
    """An outbox send of a follow-up was queued (confirm_action): it joins the batch of its board (or of the projects'
    own follow-ups) that is still on its way, or starts a new one. Not a follow-up: nothing."""
    f = db.execute('SELECT board_id,grouped FROM follow_up_cards WHERE suggestion_id=?', (suggestion_id,)).fetchone()
    if not f:
        return None
    grp = 'board:' + str(f['board_id']) if f['grouped'] and f['board_id'] else 'own'
    going = db.execute('SELECT s.batch FROM follow_up_sends s JOIN action_jobs j ON j.id=s.job_id WHERE s.grp=? AND s.job_id<>? '
                       'AND j.status IN (SELECT value FROM json_each(?)) ORDER BY s.queued_at DESC LIMIT 1', (grp, job_id, json.dumps(GOING))).fetchone()
    batch = going[0] if going else grp + '@' + now
    db.execute('INSERT OR REPLACE INTO follow_up_sends(job_id,batch,grp,sender,queued_at) VALUES(?,?,?,?,?)', (job_id, batch, grp, sender(action), now))
    return batch


def held_until(db, job_id, now):
    """When a queued follow-up may go: None now, else the time the one before from the same account asked it to wait."""
    row = db.execute('SELECT p.next_at FROM follow_up_sends s JOIN follow_up_pace p ON p.sender=s.sender WHERE s.job_id=?', (job_id,)).fetchone()
    return row[0] if row and parse(row[0]) > parse(now) else None


def going_out(db, job_id, now, draw=random.uniform):
    """A follow-up is admitted to send (in the outbox's transaction): the next one from its account waits a gap."""
    row = db.execute('SELECT sender FROM follow_up_sends WHERE job_id=?', (job_id,)).fetchone()
    if not row:
        return None
    next_at = (parse(now) + dt.timedelta(seconds=gap(draw))).isoformat()
    db.execute('INSERT INTO follow_up_pace(sender,next_at) VALUES(?,?) ON CONFLICT(sender) DO UPDATE SET next_at=excluded.next_at', (row[0], next_at))
    return next_at


def progress(db, now):
    """The latest batch per board (and of the projects' own follow-ups) while it goes, and PROGRESS_KEEP after: [{group,
    board, batch, total, done, sent, going, held, held_new, stopped, done_at}] (batch: its id, so a finished one can be dismissed, or
    stopped while it goes): held the ones not sent because the thread changed (held_new) or couldn't be checked; stopped the
    ones Stop sending kept as drafts (stop); done_at, while it goes, about when the last one goes (done_around). Batches of one
    aren't shown: that to-do says how its send went."""
    out = []
    try:
        groups = [r[0] for r in db.execute('SELECT DISTINCT grp FROM follow_up_sends')]
    except Exception:  # noqa: BLE001 - no table yet
        return out
    since = (parse(now) - dt.timedelta(seconds=PROGRESS_KEEP)).isoformat()
    for grp in groups:
        batch = db.execute('SELECT batch FROM follow_up_sends WHERE grp=? ORDER BY queued_at DESC,rowid DESC LIMIT 1', (grp,)).fetchone()[0]
        jobs = db.execute('SELECT j.id,j.status,j.error,j.updated_at,s.sender,h.why held FROM follow_up_sends s JOIN action_jobs j ON j.id=s.job_id '
                          "LEFT JOIN follow_up_holds h ON h.job_id=s.job_id AND j.status='blocked' WHERE s.batch=?", (batch,)).fetchall()
        if len(jobs) < 2:
            continue
        going = sum(j['status'] in GOING for j in jobs)
        if not going and max(j['updated_at'] for j in jobs) < since:
            continue
        board = db.execute('SELECT name FROM boards WHERE id=?', (int(grp.split(':')[1]),)).fetchone() if grp.startswith('board:') else None
        out.append({'group': grp if grp.startswith('board:') else None, 'board': board[0] if board else None, 'batch': batch, 'total': len(jobs),
                    'done': len(jobs) - going, 'sent': sum(j['status'] == 'sent' for j in jobs), 'going': going > 0,
                    'held': sum(j['held'] is not None for j in jobs), 'held_new': sum(j['held'] == 'changed' for j in jobs),
                    'stopped': sum(j['status'] in ('cancelled', 'blocked') and j['error'] == STOPPED for j in jobs),
                    'done_at': done_around(db, jobs, now) if going else None,
                    **({'paused': True} if going and any(j['status'] == 'queued' and paused_send(db, j['id'], now) for j in jobs) else {})})
    return out


def stop(db, batch, now):
    """Stop sending: every follow-up of the batch that hasn't gone yet (queued, also one waiting its gap) is canceled,
    and its draft is back in the review, ready to send later (the to-do stays prepared; a new Send queues it again).
    One already going out (sending) is never touched. {'stopped': n, 'sent': n}: what the progress then says."""
    jobs = [r[0] for r in db.execute('SELECT job_id FROM follow_up_sends WHERE batch=?', (str(batch or ''),))]
    if not jobs:
        raise OwnerError('Nothing left to stop.')
    given = json.dumps(jobs)
    db.execute("UPDATE action_jobs SET status='cancelled',error=?,retry_at=NULL,updated_at=? WHERE id IN (SELECT value FROM json_each(?)) AND status='queued'", (STOPPED, now, given))
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id IN (SELECT suggestion_id FROM action_jobs WHERE id IN (SELECT value FROM json_each(?)))', (given,))
    stopped(db, now)
    rows = [r[0] for r in db.execute('SELECT status FROM action_jobs WHERE id IN (SELECT value FROM json_each(?)) AND (error=? OR status=?)', (given, STOPPED, 'sent'))]
    return {'stopped': rows.count('cancelled'), 'sent': rows.count('sent')}


def stopped(db, now):
    """Follow-ups stopped by hand in the outbox (blocked, STOPPED) are the same as a Stop: canceled, the draft back to
    review, not a send that failed."""
    db.execute("UPDATE action_jobs SET status='cancelled',retry_at=NULL,updated_at=? WHERE status='blocked' AND error=? "
               'AND id IN (SELECT job_id FROM follow_up_sends)', (now, STOPPED))


def done_around(db, jobs, now):
    """About when a batch's last follow-up goes: per account, its first queued one when the spacing lets it (follow_up_pace,
    else now), then one every average gap; the latest of the accounts. ISO."""
    start, out = parse(now), parse(now)
    mean = (SEND_GAP[0] + SEND_GAP[1]) / 2
    for who in {j['sender'] for j in jobs if j['status'] == 'queued'}:
        left = sum(j['sender'] == who and j['status'] == 'queued' for j in jobs)
        row = db.execute('SELECT next_at FROM follow_up_pace WHERE sender=?', (who,)).fetchone()
        first = max(start, parse(row[0])) if row else start
        out = max(out, first + dt.timedelta(seconds=mean * (left - 1)))
    return out.replace(microsecond=0).isoformat()


# ------------------------------------------------------------------ Change in the review

CHANGE_NOTE = ('This message came from the follow-up review\'s Change: rewrite only the text of this to-do\'s follow-up draft as it asks. '
               'Keep the draft\'s kind, recipients, sending account and thread exactly as they are, and save it without send_now: the owner reads it and sends it.')
CHANGE_MAX = 2000  # characters of the owner's instruction


def change_note(skills_on):
    """The rewrite rules for a Change, and the owner's skills that are on right now ({name, description, path}): a skill
    added after this session began isn't in its skill list yet, so the turn names each one with its SKILL.md to read."""
    if not skills_on:
        return CHANGE_NOTE
    listed = '\n'.join(f"- {k['name']}: {' '.join(str(k.get('description') or '').split())[:200]} ({k['path']})" for k in skills_on[:30])
    return (CHANGE_NOTE + ' Write it like a new draft, with the owner\'s style and everything above. The owner\'s skills that are on now '
            '(also ones added since this session began) are below: when the owner\'s words point to one ("use the skill", its name or what '
            'it is for), or one is clearly for this kind of follow-up, read its SKILL.md now and follow it in the rewrite.\n' + listed)
SKILL_FITS = 2  # fitting skills in one follow-up's prompt, at most
# Words that say nothing about what a skill or board is for
FILLER = {'a', 'an', 'and', 'the', 'of', 'for', 'to', 'in', 'on', 'with', 'my', 'our', 'your', 'its', 'by', 'at', 'from'}


def name_words(text):
    """The words of a name that say what it is about: lowercase, no filler, plurals alike (listings, listing)."""
    out = set()
    for word in folding.words(str(text or '').replace('_', ' ')):
        if word in FILLER or len(word) < 2:
            continue
        out.add(word[:-1] if len(word) > 3 and word.endswith('s') and not word.endswith('ss') else word)
    return out


def fitting_skills(skills_on, names, rules='', title=''):
    """The owner's skills that are on ({name, slug, description, body}) that fit a follow-up, each with why, best
    first, at most SKILL_FITS. A skill fits when its name and one of names (the board's, the project's) match: every
    word of the shorter one is in the other, two words at least ("Partner listings" fits the board "Partner listing
    deals"), when the owner's draft rules for this to-do name it ("use the partner-listings skill"), or when every word
    of its name (two at least) is in the to-do's title ("CRM updates" fits "Update the CRM for Acme")."""
    said = ' ' + ' '.join(re.sub(r'[^a-z0-9]+', ' ', str(rules or '').lower()).split()) + ' '
    targets = [w for w in (name_words(n) for n in names if n) if len(w) >= 2]
    titled = name_words(title)
    out = []
    for k in skills_on:
        own = name_words(k.get('name')) if len(name_words(k.get('name'))) >= 2 else name_words(str(k.get('slug') or '').replace('-', ' '))
        spoken = {' '.join(re.sub(r'[^a-z0-9]+', ' ', str(x or '').lower()).split()) for x in (k.get('name'), k.get('slug'))}
        if len(own) >= 2 and any(own <= t or t <= own for t in targets):
            out.append({**k, 'why': 'its name matches this board or project'})
        elif any(len(x.split()) >= 2 and ' ' + x + ' ' in said for x in spoken):  # one word is too common to be a mention
            out.append({**k, 'why': "the owner's draft rules for this to-do name it"})
        elif len(own) >= 2 and own <= titled:
            out.append({**k, 'why': "its name matches this to-do's title"})
    return out[:SKILL_FITS]


def skill_note(fitting, room=None):
    """The fitting skills for a follow-up's drafting prompt, ranked above the follow-up defaults and the owner's recent
    messages: their full instructions while there is room (characters), else their SKILL.md to read first. '' for none."""
    if not fitting:
        return ''
    head = ('\n\nA skill of the owner fits this follow-up. It is the owner\'s own way of doing this work, so for this draft it outranks '
            'the follow-up defaults above (refer to the last exchange, keep it short, one easy question), the owner\'s recent messages and '
            'general notes on how a message is built. Follow its rules for the structure of this follow-up too: what comes first (for '
            'example what is in it for them before the ask), the offer, the ask, the call to action, length, greeting and sign-off. Where the '
            'skill says how follow-ups differ, do that; the defaults only fill in what the skill leaves open. To say something new, change '
            'the words or add a new reason, never drop what the skill says comes first or must be in the message. A "Guidance only" line in '
            'a skill is about permissions: it never allows sending, and this Machine\'s approvals still apply.')
    full = head + ''.join(f"\n\nSkill {k['name']} ({k['why']}; also in {k['path']}):\n<<<\n{str(k.get('body') or '').strip()}\n>>>" for k in fitting)
    if room is None or len(full) <= room:
        return full
    return head + ''.join(f"\n- Skill {k['name']} ({k['why']}): read {k['path']} now, before drafting, and follow it." for k in fitting)


SKILL_INDEX = 30  # other skills that are on, listed by name in a preparation's prompt, at most


OTHER_SKILLS = '\n\nThe owner\'s other skills that are on.'  # starts the index of the ones that don't fit by name


def prep_skill_note(fitting, others=(), room=None, work='this to-do', doing='preparing'):
    """The owner's skills for a preparation that isn't a follow-up (or a routine's run: work, doing): the ones that fit
    (fitting_skills) in full while there is room, else their SKILL.md to read first; then the other skills that are on
    ({name, description, path}) as a short index, so one for this kind of work is read and followed, judged by what it
    is for. '' for none."""
    others = list(others)[:SKILL_INDEX]
    if not fitting and not others:
        return ''
    head = (f'\n\nThe owner\'s skills are their own way of doing a kind of work. Apply the one that fits {work} without being asked: '
            'its steps, sources, structure and rules outrank general defaults and the owner\'s recent messages. A "Guidance only" line in a '
            'skill is about permissions: it never allows sending, and this Machine\'s approvals still apply.')
    full = ''.join(f"\n\nSkill {k['name']} ({k['why']}; also in {k['path']}):\n<<<\n{str(k.get('body') or '').strip()}\n>>>" for k in fitting)
    short = ''.join(f"\n- Skill {k['name']} ({k['why']}): read {k['path']} now, before {doing}, and follow it." for k in fitting)
    index = (OTHER_SKILLS + ' If one is for this kind of work (judged by what it is for, not shared words), '
             f'read its SKILL.md before {doing} and follow it; if none is, ignore this list. Each is {others[0]["path"].rsplit("/", 2)[0]}/<its folder, in brackets>/SKILL.md:\n'
             + '\n'.join(f"- {k['name']}: {' '.join(str(k.get('description') or '').split())[:160]} ({k['path'].rsplit('/', 2)[-2]})" for k in others)) if others else ''
    for text in (head + full + index, head + short + index, head + short if fitting else ''):
        if text and (room is None or len(text) <= room):
            return text
    return ''


# What a rewrite keeps: the channel, who gets it, from which account, and the thread or chat it goes in
ROUTE = ('kind', 'account_id', 'from', 'to', 'cc', 'bcc', 'to_email', 'thread_id', 'conversation_id', 'chat_id', 'user_id', 'handle', 'profile')


def _route_value(value):
    if isinstance(value, list):
        return sorted(str(v).strip().lower() for v in value)
    return str(value).strip().lower() if isinstance(value, str) else value


def route(action):
    """Where a draft goes (ROUTE), comparable between two drafts."""
    return {k: _route_value(action[k]) for k in ROUTE if isinstance(action, dict) and action.get(k) not in (None, '', [])}


def changing(db, suggestion_id, decision_id, revision, action, now):
    """Remember a Change from the review: the draft it rewrites and where that draft goes."""
    db.execute('INSERT OR REPLACE INTO follow_up_changes(decision_id,suggestion_id,revision,route,at) VALUES(?,?,?,?,?)',
               (decision_id, suggestion_id, revision, json.dumps(route(action)), now))


def change_of(db, suggestion_id, job_id):
    """The review's Change this preparation works on, or None."""
    if not job_id:
        return None
    try:
        return db.execute('SELECT c.* FROM follow_up_changes c JOIN preparations p ON p.decision_id=c.decision_id '
                          'WHERE p.suggestion_id=? AND p.job_id=? AND c.suggestion_id=?', (suggestion_id, job_id, suggestion_id)).fetchone()
    except Exception:  # noqa: BLE001 - no table yet
        return None


def change_problem(change, drafts, send_now):
    """Why a rewrite from the review's Change can't be saved as it is, or None: it is never sent from there, and the
    draft keeps where it goes (ROUTE). drafts: the result's message drafts."""
    if not change:
        return None
    if send_now:
        return 'A Change from the follow-up review is never sent from here: save the draft without send_now, for the owner to read and send'
    before = json.loads(change['route'])
    for draft in drafts:
        after = route(draft)
        moved = [k for k in before if after.get(k) != before[k]]
        if moved:
            return ('Only the text changes in a Change from the follow-up review: keep the draft\'s ' + ', '.join(moved)
                    + ' as it was and save it again')
    return None
