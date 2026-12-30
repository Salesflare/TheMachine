"""Outcomes (2026-11-11): what result counts as done for a to-do, and why a send alone isn't it.

A sent ask, a reply or an accepted handoff is the owner's part; the result is often someone else's (the contract signed,
the quote in, the listing live). A to-do can carry that result in one plain line, its done when (suggestions.done_when,
sealed), like a project's success condition (machine/projects/success.py):

- who sets it: a review (suggest done_when), the to-do's run (save done_when, also from what the owner said in its chat;
  '' clears it), a promise of someone else's that became a to-do (what they promised), and a project's blocker to-do
  (the project's condition, which it follows when that changes: follow_project). The run's word stands over a review's;
  a review fills one nobody set, or revises its own (or a promise's or project's) when newer messages change the goal
  and it suggests with card_id (status shows each open to-do's done_when).
- after the owner's part went out (settle_sent, a delegated reply in settle_awaiting, a teammate's Machine accepting a
  handoff), a to-do with a done when isn't done: it waits under Waiting on others (outcome 'waiting', as the review's
  waiting_on, machine.cards.waits_on_others) with the time to chase them (until).
- a step can be the result itself (a booking canceled, an event put in the calendar): the run says so, on the save of the
  confirmed step it did or on the change it wrote for the owner's OK (done_when_met, result_reached). The to-do is then
  Done when the step went through. Without that word it waits, as a complaint filed waits for its refund.
- what closes it: a signal that shows the result. The review reads the to-do's done when with the reply
  (answers_your_card) and calls looks_handled; a project's proof does the same for its blocker to-do. A to-do waiting on
  its result then closes by itself, with Undo for a day (result_seen); one the owner hasn't done their part on only
  looks done, as before.
- what brings it back: nothing by the time to chase (return_waiting): an open to-do again, "Still waiting on", with a
  nudge offered as a chat tap. No new model turn: a nudge is drafted only when the owner asks for it. When a public
  page will show the result, its page is read first (done_checks.py): shown, it closes like a result in a message. A
  new done when drops the check that went with the old one.

No table of its own: two columns on suggestions."""
import hashlib
import json
import re
import uuid

from machine import change_log
import i18n
import next_actions
import timeutil
from machine.text import encoded
from machine import todo_states
from machine.store import decision_rows, todo_moves

MAX = 140  # one short line, like a project's condition
HANDLED = 'handled:'    # a close because a message showed the result (result_seen)
VERIFIED = 'verified:'  # a close because its page showed it (done_checks.py)
MET = 'done_when_met'  # on a step: the done when it reaches itself, in the words it was judged on (result_reached)
REACH = ('calendar', 'doc_write', 'linear', 'drive')  # the changes the app makes on the owner's OK and sees go through
BY = ('review', 'run', 'promise', 'project')  # who set it; the run's (and the owner's through it) word stands


def clean(text):
    """One tidy line of at most MAX characters, '' for none; ValueError when it is longer."""
    text = re.sub(r'\s+', ' ', str(text or '')).strip()
    if len(text) > MAX:
        raise ValueError(f'done_when is one short line (up to {MAX} characters) saying what result counts as done, like "Sam signed the order form"')
    return text


def set_done_when(db, suggestion_id, text, by):
    """Save a to-do's done when. A review (or a promise or project) only fills one that is empty or set the same way
    before; the run's stands until the run changes it. '' from the run clears it. True when it changed."""
    text = clean(text)
    row = db.execute('SELECT done_when,done_when_by FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        return False
    if by != 'run' and (not text or (row['done_when'] and row['done_when_by'] == 'run')):
        return False
    if (row['done_when'] or '') == text:
        return False
    change_log.change(db, 'suggestions', (suggestion_id,), {'done_when': text or None}, timeutil.stamp(), by)  # kept first (machine/change_log.py)
    db.execute('UPDATE suggestions SET done_when=?,done_when_by=?,done_check=NULL,result_check=NULL WHERE id=?', (text or None, by if text else None, suggestion_id))
    _follow_waiting(db, suggestion_id, row['done_when'], text)
    return True


def _follow_waiting(db, suggestion_id, before, after):
    """A to-do waiting for its result says what it waits on; when that line was its old done when (wait_for_result
    with no one named), it follows the new one. A line someone wrote (a name, the run's or the owner's words) stays."""
    row = db.execute('SELECT outcome FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    found = _outcome(row) if row else {}
    if not before or not after or found.get('state') not in ('waiting', 'still_waiting'):
        return
    if ' '.join(str(found.get('waiting_on') or '').split()) == ' '.join(before.split())[:200]:
        db.execute('UPDATE suggestions SET outcome=? WHERE id=?', (encoded({**found, 'waiting_on': after[:200]}), suggestion_id))


def _outcome(row):
    try:
        found = json.loads(row['outcome'] or 'null')
    except (TypeError, ValueError, KeyError, IndexError):
        return {}
    return found if isinstance(found, dict) else {}


SKILL_DONE_PREFIX = 'skill-created:'  # decision id prefix of a to-do closed by approving the skill it asked for, then the skill's id
STEP_OPEN = ('queued', 'sending', 'local_preparation', 'paused', 'uncertain', 'finish_uncertain')  # an approved step not known to be through


def left_open(db, row, outcome, job_id=None):
    """Whether something on this to-do still waits, so nothing but the owner's own Mark done closes it: a message, change,
    final step or handoff that didn't go through (not approved, under way, failed or never confirmed), or an outcome that
    leaves something (a need, a question, a wait, a date). job_id: the action job going through now, which counts as done."""
    jobs = db.execute('SELECT id,revision,status FROM action_jobs WHERE suggestion_id=?', (row['id'],)).fetchall()
    went = {j['revision'] for j in jobs if j['status'] in ('sent', 'done') or j['id'] == job_id}
    return (any(j['status'] in STEP_OPEN and j['id'] != job_id for j in jobs)
            or any(a['kind'] in next_actions.WAITING_KINDS and a.get('revision') not in went for a in next_actions.actions(row['next_action']))
            or (outcome or {}).get('state') not in (None, 'done', 'already_done'))


def reaches(steps, line):
    """A save's steps, each change the app makes and checks itself (REACH) that says it is the to-do's result bound to
    that result's words; the word goes from any other step: a message is only the owner's part."""
    def bound(step):
        if not isinstance(step, dict) or MET not in step:
            return step
        kept = {k: v for k, v in step.items() if k != MET}
        return {**kept, MET: line} if line and step[MET] in (True, line) and step.get('kind') in REACH else kept
    return [bound(s) for s in steps] if isinstance(steps, list) else bound(steps)


def finished(db, suggestion_id, state, line, met):
    """What a confirmed step that went through keeps: MET when its run says it was itself this to-do's result, only with
    finish_state:completed. A result named in the same save (line) counts already here, so the to-do waits for it."""
    if state != 'completed':
        return {}
    if line is not None:
        set_done_when(db, suggestion_id, line, 'run')
    line = db.execute('SELECT done_when FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()[0]
    return {MET: line} if met and line else {}


def result_reached(db, row):
    """Whether a step of this to-do that went through was itself the result it is for (the call is canceled, the event is in):
    the run that did or wrote it said so (MET), on the done when it still has. Not once the owner took the to-do back since."""
    line = row['done_when'] if 'done_when' in row.keys() else None
    if not line:
        return False
    back = db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND choice IN ('not_done','undo','reopen')", (row['id'],)).fetchone()[0] or ''
    for job in db.execute("SELECT payload FROM action_jobs WHERE suggestion_id=? AND status IN ('sent','done') AND updated_at>?", (row['id'], back)):
        try:
            step = json.loads(job['payload'] or '{}')
        except (TypeError, ValueError):
            continue
        if isinstance(step, dict) and step.get(MET) == line:
            return True
    return False


def waits_for_result(row):
    """An open to-do whose owner did their part and that now waits for its result (or came back still waiting)."""
    return bool(row['done_when']) and (
        (row['status'] == 'prepared' and _outcome(row).get('state') == 'waiting')
        or (row['status'] == 'pending' and _outcome(row).get('state') == 'still_waiting'))


def until_for(row, current=None):
    """When a to-do waiting for its result comes back to chase it: the morning before its deadline, else after the usual
    wait (machine.store.cards.wait_until); with a deadline too close for that, the next check-in (handoff_checkin)."""
    from machine.cards import handoff_checkin
    from machine.store.cards import wait_until
    return wait_until(row['due'], current=current) or handoff_checkin(bool(row['urgent']), row['due'], current.isoformat() if current else None)


def wait_for_result(db, row, who, stamp, decision_id=None, source='assistant'):
    """The owner's part went out but the result isn't there yet: the to-do waits on `who` (or on the result itself) under
    Waiting on others, nothing drafted left on it, and comes back to chase them at until. Its chat says what it waits for."""
    waiting_on = ' '.join(str(who or '').split())[:200] or (row['done_when'] or '')[:200]
    until = until_for(row)
    db.execute("UPDATE suggestions SET outcome=?,result_check=NULL,next_action=NULL,early=0,snoozed_until=NULL,resume_status=NULL,"
               'undo_until=NULL,deliver_after=NULL,feedback_until=NULL WHERE id=?',
               (encoded({'state': 'waiting', 'waiting_on': waiting_on, 'until': until}), row['id']))
    todo_moves.transition(db, row['id'], todo_states.PREPARED, 'wait_for_result', at=stamp)
    decision_rows.write(db, decision_id or 'outcome-wait:' + uuid.uuid4().hex, row['id'], 'update', '', source, stamp, who=decision_rows.AS_NAMED)  # its words stay sealed on the to-do
    db.execute("UPDATE deliveries SET status='cancelled',reminder=0 WHERE suggestion_id=? AND status='queued'", (row['id'],))
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (row['id'],))
    return {'waiting_on': waiting_on, 'until': until}


def result_given_back(db, suggestion_id, decision_id, stamp):
    """A teammate who had taken a to-do on, and whose result it waited for (wait_for_result), gave it back: the owner's
    own step again."""
    db.execute('UPDATE suggestions SET outcome=NULL,owner_step=1,snoozed_until=NULL,resume_status=NULL WHERE id=?', (suggestion_id,))
    todo_moves.transition(db, suggestion_id, todo_states.PENDING, 'handoff_back', at=stamp)
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
    decision_rows.write(db, decision_id, suggestion_id, 'update', '', 'fleet', stamp, who=decision_rows.AS_NAMED)
    return {'status': todo_states.PENDING}


def moment_moved(db, row, stamp):
    """Whether the meeting a to-do is about now starts later than stamp (moved in the calendar): its new start is then the
    moment the to-do closes by itself (Store.expire_passed)."""
    from machine.sources.calendar import event_start
    start = event_start(db.execute('SELECT e.kind,e.metadata FROM json_each(?) j JOIN events e ON e.id=j.value WHERE e.deleted=0 ORDER BY j.key',
                                   (row['event_ids'],)).fetchall())
    if not start or start <= stamp:
        return False
    db.execute('UPDATE suggestions SET expires_at=? WHERE id=?', (start, row['id']))
    return True


def chat_line(row):
    """The to-do's chat line when it started waiting for its result; '' when it is closed or waits for none. Where it
    waits on the result itself, "Waiting on: …" stands over the message box for as long as it does (chatStatus): no line
    here, as the two stood right under each other and said one thing. Where it waits on a person, only this line has it."""
    result = str(row['done_when'] or '') if row and row['status'] not in todo_states.CLOSED else ''
    if result and _outcome(row).get('waiting_on') == result[:200]:
        return ''
    return i18n.t('Waiting for the result: {}', result) if result else ''


def nudge_ask():
    """The chat tap a to-do that came back still waiting for its result offers: the owner's word drafts the nudge."""
    return i18n.t('Write a short nudge')


def result_seen(db, row, reason, event_ids, stamp, undo_hours=24):
    """A signal shows the result. A to-do that waits for it is checked against what was agreed first, once for the same
    messages (result_checks.py: it closes by itself only when it matches); any other open one looks done (handled_hint),
    for the owner to close. Not while a send of it is under way. Returns 'checking', 'hint' or None."""
    if row['status'] in todo_states.CLOSED:
        return None
    ids = list(event_ids)
    if waits_for_result(row) and not db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')",
                                                (row['id'],)).fetchone():
        decision_id = HANDLED + hashlib.sha256(f"{row['id']}:{sorted(int(i) for i in ids)}".encode()).hexdigest()[:32]
        if not db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
            from machine.store import result_checks
            db.execute('UPDATE suggestions SET handled_hint=NULL WHERE id=?', (row['id'],))
            return result_checks.request(db, row, 'message', reason, decision_id, stamp, event_ids=ids)
    db.execute('UPDATE suggestions SET handled_hint=? WHERE id=?', (encoded({'reason': reason, 'event_ids': ids, 'at': stamp}), row['id']))
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (row['id'],))
    return 'hint'


def unmark_done(db, suggestion_id):
    """The review took back that this to-do looks done (review_second_look.still_open): the mark comes off, nothing else changes."""
    db.execute('UPDATE suggestions SET handled_hint=NULL WHERE id=?', (suggestion_id,))
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))


def result_summaries(cards):
    """A to-do that closed by itself because its result came (a message, its page) says the result on its card and in its
    chat ("Done: <done when>, <what was checked>."), not the wait it was in; shown only while that close stands, so Undo or
    Reopen shows its own text again. One its result check brought back says why (result_checks.py) while still open.
    Nothing is rewritten. views.card_views."""
    for card in cards:
        try:
            check = json.loads(card.get('result_check') or '{}')
        except (TypeError, ValueError):
            check = {}
        check = check if isinstance(check, dict) else {}
        if card.get('status') == todo_states.COMPLETED and card.get('done_when') and _outcome(card).get('state') in ('waiting', 'still_waiting') \
                and str(card.get('closed_decision_id') or '').startswith((HANDLED, VERIFIED)):
            done = str(card['done_when']).rstrip('.')
            card['body'] = i18n.t('Done: {}.', f"{done}, {check['checked'].rstrip('.')}" if check.get('verdict') == 'matches' and check.get('checked') else done)
        elif card.get('status') in todo_states.OPEN and check.get('line') and check.get('verdict') != 'matches':
            card['body'] = check['line']


def close_handled(db, row, decision_id, reason, stamp, undo_hours=24, proof=None):
    """Close an open to-do that a signal shows done: Done, "Closed by itself: <reason>", with Undo for undo_hours.
    proof: (kind, judged_by, certainty, event ids) for its outcome with the messages behind it (action_outcomes.closed)."""
    from machine.store.decisions import close_by_itself
    from machine.store.promises import owners_part_next
    owners_part_next(db, row['id'], stamp)
    close_by_itself(db, row, decision_id, ' '.join(str(reason).split())[:200], 'handled', stamp, undo_hours)
    if proof:
        from machine.store import action_outcomes
        kind, judged_by, certainty, event_ids = proof
        action_outcomes.closed(db, row['id'], decision_id, kind, judged_by, certainty, event_ids, note=reason, at=stamp)
    db.execute('UPDATE suggestions SET early=0 WHERE id=?', (row['id'],))


def close_replaced(db, row, decision_id, reason, stamp):
    """A newer one replaced this open to-do (a Daily digest's next one): its hint shows the reason, then it closes by
    itself like close_handled, with Undo."""
    db.execute('UPDATE suggestions SET handled_hint=? WHERE id=?', (json.dumps({'reason': reason, 'at': stamp}), row['id']))
    close_handled(db, row, decision_id, reason, stamp)


def project_proof(db, todo_id, condition, event_id, stamp):
    """A project's proof came in: the to-do made for its blocker has its result (result_seen)."""
    row = db.execute('SELECT * FROM suggestions WHERE id=?', (todo_id,)).fetchone() if todo_id else None
    if row and row['status'] not in todo_states.CLOSED:
        if not row['done_when']:
            return None
        return result_seen(db, row, condition, [event_id], stamp)
    return None


def follow_project(db, todo_id, before, after):
    """The project's Done when changed: its blocker to-do, which carries it (set by 'project'), tracks the new one while
    open, and its "Done when:" body with it. One a review or the run set since stays theirs. True when it changed."""
    row = db.execute('SELECT status,done_when,done_when_by,body FROM suggestions WHERE id=?', (todo_id,)).fetchone()
    if not row or row['status'] in todo_states.CLOSED or row['done_when_by'] != 'project':
        return False
    after = clean(after)
    change_log.change(db, 'suggestions', (todo_id,), {'done_when': after or None}, timeutil.stamp(), 'project')  # kept first
    db.execute('UPDATE suggestions SET done_when=?,done_when_by=?,done_check=NULL,result_check=NULL WHERE id=?', (after or None, 'project' if after else None, todo_id))
    _follow_waiting(db, todo_id, row['done_when'], after)
    if after and before and row['body'] == i18n.t('Done when: {}', before)[:690]:
        db.execute('UPDATE suggestions SET body=? WHERE id=?', (i18n.t('Done when: {}', after)[:690], todo_id))
    return True


def theirs_line(who, what):
    """A promise of someone else's as the result its to-do waits for."""
    return i18n.t('{} kept the promise to {}', who, what)


def handoff_reply(db, row, watch, answer, stamp):
    """A delegated to-do's person answered (Store.settle_awaiting). With a done when their answer isn't the result:
    it waits for that instead of closing, and the review reads their answer with the to-do's done when."""
    db.execute("UPDATE suggestions SET awaiting=? WHERE id=?",
               (encoded({**watch, 'delegated': False, 'answered': answer['title'][:150]}), row['id']))
    decision_rows.write(db, 'answered:' + row['id'], row['id'], 'update', f"{watch['name']} replied: {answer['title'][:150]} (signal {answer['id']})", 'assistant', stamp, who=decision_rows.BY_RULE, ignore=True)
    return wait_for_result(db, row, watch.get('name'), stamp)
