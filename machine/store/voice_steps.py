"""A to-do's last step (kind finish: Submit, Book, Invite…) approved by a yes in Talk: its run waits for Undo first, and the
yes never outlives the to-do it was said on (docs/talk-live.md, "A last step").

The approval and its run are the same as a tap's: an action_jobs row in local_preparation and a queued preparation
(Store.confirm_action). Two things differ, both here, in the caller's transaction:
- approved(): the run may not start before Undo is over. undo() takes the approval back until then, never after.
- drop(): snoozing or closing the to-do ends the yes. Not started: nothing happened, and the step is as it was before.
  Started: its outcome is unknown, so the next yes checks first what already exists. Nobody hears "yes" again later by
  itself: a tapped step carries on after a snooze or a Reopen, one approved by voice doesn't."""
import datetime as dt
import json

from machine.text import encoded

DROPPED = 'The to-do was snoozed or closed before this was confirmed.'


def _before(payload):
    """The step's status before this yes, from how its last try ended: unknown, positively not done, or never tried."""
    return {'uncertain': 'finish_uncertain', 'not_performed': 'needs_input'}.get(((payload.get('finish_result') or {}).get('state')), 'cancelled')


def _run(db, job):
    """The preparation that carries this step out, or None."""
    return db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=? AND action_id=?', (job['suggestion_id'], job['id'])).fetchone()


def _begun(db, job, run):
    return not run or run['status'] != 'queued' or bool(db.execute('SELECT 1 FROM preparation_runs WHERE job_id=? LIMIT 1', (run['job_id'],)).fetchone())


def approved(db, suggestion_id, job_id, action, source, hold, at):
    """The owner said yes to a step (Store.confirm_action): its to-do is no longer prepared ahead, since a run that is may
    never do a last step. One approved by voice starts `hold` seconds later: until then Undo works (action_basis.can_undo_send)."""
    if source in ('telegram', 'dashboard', 'voice'):
        db.execute('UPDATE suggestions SET early=0 WHERE id=?', (suggestion_id,))
    if hold and action['kind'] == 'finish':
        until = (dt.datetime.fromisoformat(at) + dt.timedelta(seconds=hold)).isoformat()
        db.execute('UPDATE action_jobs SET retry_at=? WHERE id=?', (until, job_id))
        db.execute("UPDATE preparations SET retry_at=? WHERE action_id=? AND status='queued'", (until, job_id))


def _back(db, job, run, at):
    """Not begun: the approval and its queued run are gone, and the to-do's finished result stands as it did."""
    db.execute('UPDATE action_jobs SET status=?,retry_at=NULL,updated_at=? WHERE id=?', (_before(json.loads(job['payload'])), at, job['id']))
    db.execute("UPDATE preparations SET status='done',action_id=NULL,retry_at=NULL,updated_at=? WHERE job_id=?", (at, run['job_id']))


def undo(db, job_id, at):
    """Undo within its seconds: whether it was in time."""
    job = db.execute('SELECT * FROM action_jobs WHERE id=?', (job_id,)).fetchone()
    run = _run(db, job)
    if _begun(db, job, run):
        return False
    _back(db, job, run, at)
    return True


def drop(db, suggestion_id, at, started=True):
    """End a voice approval still under way on this to-do; whether there was one. started=False: only one whose run hasn't
    begun (new instructions go into a run that has)."""
    dropped = False
    for job in db.execute("SELECT * FROM action_jobs WHERE suggestion_id=? AND source='voice' AND status IN ('local_preparation','paused')", (suggestion_id,)).fetchall():
        payload = json.loads(job['payload'])
        if payload.get('kind') != 'finish':
            continue
        run = _run(db, job)
        if not _begun(db, job, run):
            _back(db, job, run, at)
        elif started:
            payload['finish_result'] = {'state': 'uncertain', 'body': DROPPED, 'at': at, 'was': job['status']}
            db.execute("UPDATE action_jobs SET status='finish_uncertain',payload=?,retry_at=NULL,updated_at=? WHERE id=?",
                       (encoded(payload), at, job['id']))
        else:
            continue
        dropped = True
    return dropped
