"""Which For you drafts should be ready next, from the to-dos and their evidence, without a model call."""
import datetime as dt
import hashlib
import json

from machine.graph import core as graph
from machine.briefings import prep as meeting_prep
from machine import notify
from machine.todos import priority
from machine.routines import reading_digest
from machine.runs import run_record
from machine.todos import still_needed
from machine import todo_states
from machine.cards import looks_done, waits_on_others
from machine.store import ahead_hold
from machine.timeutil import local_tz

TOP = 3
DAILY = 6  # extra drafts at most, within (not in addition to) the existing daily room
OPEN_SECONDS = 900  # fill down the list for a short time after opening the dashboard
CHECK_SECONDS = 60
PREFIX = ahead_hold.DECISION + 'rank:'


def busy(db, concurrency):
    """A ranked draft may go ahead of other queued drafts, but only one may wait and none starts over a running draft."""
    active = db.execute("""SELECT s.early FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id
        WHERE p.status IN ('starting','running')""").fetchall()
    return len(active) >= concurrency or any(r[0] for r in active) or db.execute(
        "SELECT 1 FROM preparations WHERE status='queued' AND decision_id LIKE ? LIMIT 1", (PREFIX + '%',)).fetchone()


def ranked(rows, db, current, lift=None):
    """Ordinary For you to-dos, using the same effective priority and order as the open list. `lift(db, rows)` adds
    the goals' points (machine.app.goals.goals_lift), never their text."""
    tz = local_tz()
    stamp = current.isoformat()
    for row in rows:
        row['weight'] = graph.card_people(db, json.loads(row['event_ids'] or '[]'), limit=0, card=row)[1]
    reopened = priority.reopened(db, rows)
    for row in rows:
        row['reopened_at'] = reopened.get(row['id'])
    known = priority.annotate(db, rows, stamp, tz)
    still_needed.older(db, rows, stamp, tz, known)
    still_needed.annotate(db, rows, stamp, tz)
    if lift:
        lift(db, rows)
    tomorrow = (current.astimezone(tz).date() + dt.timedelta(days=1)).isoformat()
    return notify.open_order([r for r in rows if (not r.get('older') or (r.get('due') or 'z') <= tomorrow)
                              and not (r.get('still_needed') or {}).get('folded')], current.astimezone(tz))


def candidates(db, current, lift=None):
    """One ordinary to-do per slot. Ready and preparing to-dos still occupy their ranks."""
    rows = [dict(r) for r in db.execute(f"""SELECT s.id,s.title,s.body,s.awaiting,s.status,s.event_ids,s.created_at,s.importance,s.shape,s.urgent,s.due,s.due_at,
        s.expires_at,s.outcome,s.handled_hint,s.dedupe_key
        FROM suggestions s WHERE s.status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)}
        AND s.event_ids NOT IN ('[]','') AND s.owner_step=0 AND s.handled_hint IS NULL
        AND (s.expires_at IS NULL OR s.expires_at>?)
        AND NOT EXISTS(SELECT 1 FROM ahead_holds WHERE suggestion_id=s.id)
        AND NOT EXISTS(SELECT 1 FROM first_look_ahead WHERE suggestion_id=s.id)
        AND NOT EXISTS(SELECT 1 FROM follow_up_cards WHERE suggestion_id=s.id)
        AND NOT EXISTS(SELECT 1 FROM skill_clusters WHERE suggestion_id=s.id)
        AND NOT EXISTS(SELECT 1 FROM json_each(s.event_ids) j JOIN events e ON e.id=j.value
                       WHERE e.kind='gateway.alert')""", (current.isoformat(),))
        if not looks_done(dict(r)) and not waits_on_others(dict(r)) and not meeting_prep.is_briefing(r['dedupe_key'])
        and not reading_digest.is_digest(db, r['id'])]
    return ranked(rows, db, current, lift)


def decision(db, sid, event_ids, prefix=PREFIX):
    """A ranked run only on live evidence it hasn't already tried. Earlier runs use their recorded input versions;
    if an older run has no versions, leave its result in place. No new table or guessed version for old results."""
    card = db.execute(f"""SELECT s.status,s.event_ids,s.next_action,p.status prep_status,p.job_id,p.updated_at,p.decision_id
        FROM suggestions s LEFT JOIN preparations p ON p.suggestion_id=s.id WHERE s.id=?
        AND s.status IN {todo_states.sql(todo_states.WAITING_ON_OWNER)} AND s.handled_hint IS NULL AND s.owner_step=0
        AND NOT EXISTS(SELECT 1 FROM ahead_holds WHERE suggestion_id=s.id)
        AND NOT EXISTS(SELECT 1 FROM action_jobs WHERE suggestion_id=s.id AND status NOT IN ('cancelled','undone'))
        AND NOT EXISTS(SELECT 1 FROM preparation_runs WHERE suggestion_id=s.id AND finished_at IS NULL)""", (sid,)).fetchone()
    if not card or card['event_ids'] != event_ids or card['prep_status'] in ('queued', 'starting', 'running'):
        return
    versions = dict(db.execute('SELECT id,cast(version AS TEXT) FROM events WHERE deleted=0 '
                               'AND id IN (SELECT value FROM json_each(?))', (event_ids,)))
    if not versions:
        return
    basis = hashlib.sha256(json.dumps(sorted(versions.items())).encode()).hexdigest()
    key = f'{prefix}{sid}:{basis}'
    if db.execute('SELECT 1 FROM decisions WHERE id=?', (key,)).fetchone():
        return
    if card['job_id']:
        if db.execute("SELECT 1 FROM draft_edits WHERE suggestion_id=? AND source!='agent' AND created_at>=? LIMIT 1",
                      (sid, card['updated_at'])).fetchone():
            return
        prior = {r['event_id']: r['version'] for r in run_record.input_rows(db, card['job_id'])
                 if r['kind'] == 'event' and r['how'] == 'todo'}
        if prior and all(prior.get(e) == v for e, v in versions.items()):
            return
        if not prior and not str(card['decision_id'] or '').startswith(PREFIX):
            return
    elif card['status'] != todo_states.PENDING or card['next_action']:
        return
    return key


def spent(db, since):
    return db.execute("SELECT count(*) FROM decisions WHERE choice='prepare_ahead' AND created_at>=? AND id LIKE ?",
                      (since, PREFIX + '%')).fetchone()[0]
