"""What the owner says while a to-do's run works goes into that run (`steering`). There is no queue of its own: their message is
a decision like every other, and run_turns says which run was given it (run_record.unread). While one waits, the run changes and
saves nothing; it is read before the run's next question to the model, or, in OpenClaw, which can't hear it, after its turn, in
the same session. A run that has not begun, that only waits, that nobody asked for or that carries out a confirmed step is stopped
for a new one, as with this off."""
from __future__ import annotations

import json

import models
from machine import feature_flags, talk_live
from machine.chat import chat_draft, chat_ms
from machine.runs import run_record

FLAG = 'steering'
TRIED = ('gpt-6.1-terra', 'gpt-6.2-sol')  # corrected halfway through real work in our own engine, 2026-12-26. Not yet: the claude program, OpenClaw, any other model
READ_FIRST = 'Not done: the owner said something new while you worked. Read it first, it comes right after this, then decide again whether and how to do this.'
END_TURN = 'The owner said something new. End this turn now, without another step: you go on right after it, with what they said and all you did so far.'
SAYS = ('The owner says this now, while you work on it. It goes before what they said earlier where the two differ; keep what is still of use of '
        'what you did. It approves only what it plainly says.')
A_NOTE = 'It is a Change note, as one in latest_feedback. The rules for one:\n'
GONE_OUT = 'Already out, and not to be taken back; say so where it matters: {}.'


ID = 'decision_id: {}\n'  # before the words of each; a run taken up again finds in its transcript which it has


def on(config):
    return feature_flags.on(config, FLAG) and run_record.on(config)


def hears(db, config, job_id):
    """Whether what the owner says goes into this run. Not with GPT-6 Luna: corrected halfway through a long search it left out what it had
    read before (right in 4 of 20 runs, against 17 of 24 when it began again; 2026-12-26). There a message starts a new run, and so it does
    with what was not tried yet for real (TRIED), unless config.json itself says `steering`."""
    if not on(config):
        return False
    ours = db.execute("SELECT model FROM runtime_runs WHERE id=?", (job_id,)).fetchone()  # it works in our own engine
    row = ours or db.execute("SELECT nullif(asked_model,'default') FROM run_attempts WHERE run_id=? ORDER BY attempt DESC LIMIT 1", (job_id,)).fetchone()
    model = row and row[0] or models.openclaw_model(config) or ''
    if 'luna' in model or config.get(FLAG) is True:
        return 'luna' not in model
    if not any(name in model for name in TRIED):
        return False
    # with ours on, one that has not begun yet goes there too
    return bool(ours) or feature_flags.on(config, 'own_loop') and not db.execute("SELECT 1 FROM preparation_runs WHERE job_id=? AND status='running'", (job_id,)).fetchone()


def takes(db, config, suggestion_id, decision_id, source, early):
    """The run that works now and that this message goes into, which then stays; '' for a new one."""
    if not on(config) or source not in ('dashboard', 'telegram') or early or str(decision_id).startswith('handoff-checkin'):
        return ''
    row = db.execute("""SELECT p.job_id FROM preparations p JOIN preparation_runs r ON r.job_id=p.job_id WHERE p.suggestion_id=? AND p.status='running' AND p.action_id IS NULL
                AND r.finished_at IS NULL AND r.saved_at IS NULL AND r.held IS NULL AND r.slack_resume_at IS NULL""", (suggestion_id,)).fetchone()
    return row[0] if row and hears(db, config, row[0]) else ''


def goes_in(db, job_id, decision_id, suggestion_id, stamp):
    """In the message's own transaction: which run it goes into, and the worker that tells the run wakes (App.tell_runs)."""
    run_record.said_into(db, job_id, decision_id, suggestion_id, stamp)
    if hasattr(db, 'queued_run'):
        db.queued_run = True


def waiting(db, job_id):
    """The messages that went into the run that works on its to-do (goes_in) and that it hasn't read, oldest first: (id, words). The flag
    is not asked: it decides whether one goes in, and one that did is not lost when it is switched off. Nothing else ever waits."""
    found = run_record.unheard(db, job_id)
    return found if found and db.execute("SELECT 1 FROM preparations WHERE job_id=? AND status='running'", (job_id,)).fetchone() else []


def refusal(db, job_id, hears, looks):
    """Why this step of a run isn't done now, or ''. hears: the program that runs it is told while it works."""
    if not waiting(db, job_id):
        return ''
    return END_TURN if not hears else '' if looks else READ_FIRST


def before_save(db, job_id):
    """In the transaction of a save: none goes over the head of a message nobody read."""
    if job_id and waiting(db, job_id):
        raise ValueError(READ_FIRST)


def stopped(db, job_id):
    """Whether the owner pressed Stop on this run. It is down here before the run hears of it."""
    return bool(db.execute('SELECT 1 FROM chat_stops WHERE job_id=?', (job_id,)).fetchone())


def read(db, job_id, decision_id, stamp):
    """This run's model has it now. It works for that message from here on, so what rests on the owner's word (a send, a name, a
    step done now) is checked against it as in a run of its own. False, and nothing written, once it was stopped: the message is
    the next run's. In a transaction that has begun to write (BEGIN IMMEDIATE), so no Stop comes in between."""
    if stopped(db, job_id):
        return False
    row = db.execute('SELECT suggestion_id,feedback,source FROM decisions WHERE id=?', (decision_id,)).fetchone()
    if row and run_record.add_turn(db, job_id, 'owner', row[1], stamp, 'decision:' + decision_id, row[2], suggestion_id=row[0], decision_id=decision_id):
        db.execute('UPDATE preparations SET decision_id=?,updated_at=? WHERE job_id=?', (decision_id, stamp, job_id))
    return True


def carry_on(db, suggestion_id, job_id, queue, stamp):
    """In the transaction that ends a run: with a message left unread the to-do goes on with it at once, in the same session."""
    left = waiting(db, job_id)
    if left:
        db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE job_id=?", (stamp, job_id))
        queue(db, suggestion_id, left[-1][0])
    return bool(left)


def gone_out(db, job_id):
    """What went out from its to-do since this run began, in a few words each."""
    found = []
    for payload, status in db.execute("""SELECT a.payload,a.status FROM action_jobs a JOIN preparation_runs r ON r.suggestion_id=a.suggestion_id
            WHERE r.job_id=? AND a.status IN ('sending','sent') AND a.updated_at>=r.started_at ORDER BY a.updated_at""", (job_id,)):
        draft = chat_draft(json.loads(payload))
        if draft:
            found.append(f"{draft['kind']} to {', '.join(draft['to'][:3]) or 'them'}" + (' (on its way)' if status == 'sending' else ''))
    return found


def words(ident, text, out=(), rules=''):
    asked = talk_live.RELAY_NOTE if ident.startswith(talk_live.RELAY_PREFIX) else ''  # the voice waits for the answer
    # its id as in a start's latest_feedback: without it a run that keeps a fact from it asked `status` for it first
    return '\n'.join(filter(None, (SAYS, GONE_OUT.format('; '.join(out)) if out else '', asked, rules, ID.format(ident) + text)))


def states(db, config, suggestion_id):
    """{decision id: {'steer': 'waiting'} or {'steer': 'read', 'read_at'}} of the messages sent while a run worked, for the chat."""
    if not on(config):
        return {}
    begins = db.execute("SELECT 1 FROM preparations WHERE suggestion_id=? AND status IN ('queued','starting')", (suggestion_id,)).fetchone()  # with all of them
    found = {} if begins else {r[0]: {'steer': 'waiting'} for r in run_record.unread(db, suggestion_id)}
    for ident, at in db.execute("SELECT t.decision_id,t.at FROM run_turns t JOIN decisions d ON d.id=t.decision_id JOIN preparation_runs r ON r.job_id=t.run_id "
                                "WHERE t.suggestion_id=? AND t.role='owner' AND d.created_at>r.started_at", (suggestion_id,)):  # one that began it was there first
        found[ident] = {'steer': 'read', 'read_at': chat_ms(at)}
    return found
