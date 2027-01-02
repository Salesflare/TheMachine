"""Ready-made routines a new person gets without adding them (flag `routines_by_default`): Birthdays, Subscriptions and
trials, and Discoveries.

Only for people who finished getting started on SINCE or later (whats_new.onboarded), only once there is something for it to
work with (its template's ready), at most one a day, and never where the template ever had a routine here in any state: on,
paused, stopped or only suggested. So a no holds, and each is turned on once.

Such a routine says so in its row (why: {"kind": "default"}), and with it the first to-do it made, which offers Turn off. It
doesn't count toward the most routines someone may have (routines.room), and it isn't a sign that they know routines
(machine/app/try_next.py).

Where one is on, the routines that look for something every week (Connect the dots, What changed?, Discoveries) make at most WEEK_CAP
to-dos a week together."""
import datetime as dt
import json

import i18n
from machine.routines import core as routines
from machine.routines import templates as routine_templates
from machine.store import findings, whats_new

FLAG = 'routines_by_default'
SINCE = '2026-12-28'
KEYS = ('birthdays', 'subscriptions', 'discover')  # the order they come in
APART = dt.timedelta(hours=20)
WEEK_CAP = 4


def left(db, now):
    """The templates still to turn on for this person, [] when they aren't new or one was turned on less than a day ago."""
    start = whats_new.onboarded(db)
    if not start or start[:10] < SINCE:
        return []
    routines.ensure(db)
    last = db.execute("SELECT max(created_at) FROM routines WHERE json_extract(why,'$.kind')='default'").fetchone()[0]
    if last and dt.datetime.fromisoformat(last) + APART > now:
        return []
    return [key for key in KEYS if not routine_templates.ever(db, key)]


def add(db, key, now_local, stamp):
    """Its routine, on, first tomorrow morning; None when there is one after all."""
    if routine_templates.ever(db, key):
        return None
    template = routine_templates.TEMPLATES[key]
    return routines.create(db, template['words'], routine_templates.rule(key), now_local.date() + dt.timedelta(days=1), routine_templates.AT, now_local, stamp,
                           name=i18n.t(template['name']), origin='template:' + key, why={'kind': routines.DEFAULT})


def ours(db, routine_id):
    row = db.execute('SELECT why FROM routines WHERE id=?', (routine_id,)).fetchone()
    return bool(row and row[0]) and json.loads(row[0]).get('kind') == routines.DEFAULT


def first(db, routine_id, suggestion_id):
    """This to-do is the first of a routine that was turned on for them: it offers Turn off."""
    routines.first_todo(db, routine_id, suggestion_id)


def first_todos(db):
    """The to-dos that offer to turn off a routine: one read for a whole list, at most one for each default routine."""
    return {r[0] for r in db.execute("SELECT json_extract(why,'$.todo') FROM routines WHERE state='on' AND json_extract(why,'$.todo') IS NOT NULL").fetchall()}


def turned_on(db, suggestion_id):
    """{'id', 'name'} of the routine this to-do offers to turn off, while it is on; else None."""
    row = db.execute("SELECT id,name FROM routines WHERE state='on' AND json_extract(why,'$.todo')=?", (suggestion_id,)).fetchone()
    return {'id': row['id'], 'name': row['name']} if row else None


def week_left(db, now, everybody=False):
    """How many more to-dos the weekly routines may make this week; None where none was turned on for them. everybody (flag `findings`): for
    everyone, and what the look back and the offers to take work over showed counts in it too (findings.room counts these the other way)."""
    if not everybody and not db.execute("SELECT 1 FROM routines WHERE json_extract(why,'$.kind')='default' LIMIT 1").fetchone():
        return None
    since = (now - dt.timedelta(days=7)).astimezone(dt.timezone.utc).isoformat()
    made = sum(db.execute(sql, (since,)).fetchone()[0] for sql in (
        'SELECT count(*) FROM opportunity_items WHERE created_at>=?', 'SELECT count(*) FROM discover_finds WHERE created_at>=?'))
    if everybody:
        made += findings.shown_since(db, since)
    return max(0, WEEK_CAP - made)
