"""One press, one job: a run that saves a new private doc with something left after it, the app that makes that doc by itself
(Store.make_new_docs), and the run after it (settle_doc_write). In between, the to-do stays at work."""
import datetime as dt

from machine import notify_again, todo_states
from machine.runs import preparation_state
from machine.store import todo_moves
import next_actions
from timeutil import now


def goes_on(store, suggestion_id, revisions):
    """With something left after the doc, the to-do stays at work while the app makes it: the run after it waits for it
    (preparation_state.STEP_FIRST), and the one notice comes with that run's result. Not when a step waits for the
    owner's OK, the doc is the last of it, or nobody pressed: that result shows now."""
    if not revisions:
        return
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        row = db.execute('SELECT status,early,next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        job = db.execute('SELECT id,status FROM action_jobs WHERE suggestion_id=? AND revision=?', (suggestion_id, revisions[-1])).fetchone()
        if not row or row['status'] != todo_states.PREPARED or row['early'] or not job or job['status'] not in ('queued', 'sending'):
            return
        done = {r[0] for r in db.execute("SELECT revision FROM action_jobs WHERE suggestion_id=? AND status IN ('sent','done')", (suggestion_id,))}
        steps = [a for a in next_actions.visible_actions(row['next_action']) if a['kind'] in next_actions.APPROVE_KINDS + next_actions.FINISH_KINDS]
        if any(a['revision'] not in done.union(revisions) or a['revision'] == revisions[-1] and a.get('last') is True for a in steps):
            return
        todo_moves.transition(db, suggestion_id, todo_states.ACCEPTED, 'doc_then_next')
        store.queue_preparation(db, suggestion_id, preparation_state.AFTER + job['id'])
        db.execute("UPDATE deliveries SET reminder=0,status=CASE WHEN message_id IS NULL AND last_notified_at IS NULL THEN status ELSE 'sent' END "
                   "WHERE suggestion_id=? AND status='queued'", (suggestion_id,))


def ended(store):
    """A follow-up whose step came to nothing, or takes longer than STEP_MINUTES: the to-do shows the result it has, with
    what became of the step, and its notice goes now."""
    late = (dt.datetime.fromisoformat(now()) - dt.timedelta(minutes=preparation_state.STEP_MINUTES)).isoformat()
    waiting = (f"SELECT p.suggestion_id FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id WHERE {preparation_state.STEP_FIRST} "
               "AND s.status='accepted' AND NOT EXISTS(SELECT 1 FROM action_jobs j WHERE j.id=substr(p.decision_id,7) "
               "AND j.status IN ('queued','sending') AND j.created_at>?)")
    with store.connect() as db:
        found = [r[0] for r in db.execute(waiting, (late,))]
    for sid in found:
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not db.execute(waiting + ' AND s.id=?', (late, sid)).fetchone():
                continue
            db.execute("UPDATE preparations SET status='done',updated_at=?,error=NULL,reason=NULL WHERE suggestion_id=?", (now(), sid))
            todo_moves.transition(db, sid, todo_states.PREPARED, 'doc_not_made')
            db.execute("UPDATE deliveries SET status='queued',reminder=1,error=NULL WHERE suggestion_id=? AND " + notify_again.AGAIN, (sid,))
