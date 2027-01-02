"""The Store's to-dos, part 2 (refactor PR 16): what happens to one. The owner's decisions (_decide, confirm_action,
snooze, handoffs, feedback, not done), preparing it (prepare, revise_draft, the preparation queue and its steps), sends
and merges with their undo. The helpers above the mixin hold the send lock and retry, handoff waits and how a reply
says it's handled. A mixin of Store (assistant.py), like App's mixins. Moved out of assistant.py as is."""
import contextlib
import datetime as dt
import hashlib
import json
import re
import sqlite3
import uuid

from machine import abilities
from machine.agents import jobs as agent_jobs
from machine.todos import bug_gate
from machine import chat_files
from machine.sending import calendar_guests, calendar_writes, doc_writes, unclear_send
from machine.fleet import core as fleet
from machine.people import follow_ups
from machine import grant_history
import i18n
from machine import locale_prefs
from machine.briefings import prep as meeting_prep
from machine import action_basis, notify_again
from machine.cards import (
    ask_blocked,
    asked_snooze_time,
    back_to_chase,
    blocker_questions,
    CHAT_STOPPED,
    current_title,
    handoff_checkin,
    looks_done,
    LOOKS_DONE_SQL,
    looks_done_at,
    needs_first,
    outcome_state,
    result_ask,
    snooze_time,
    title_kept,
    undated_card,
    waits_on_others,
)
from machine.config import LOG
from machine.sources.gmail import LATE_DAYS as mail_late_days
from machine.store import browsing_refs, card_explanations
from machine.store.cards import rename_in, return_waiting, source_line, wait_until, waiting_due
from machine.text import encoded, first_sentence, no_you
import next_actions
from machine.runs import preparation_state
from machine.store import action_effects, action_outcomes, decision_rows, done_tally, outcomes
from machine.store.action_effects import NOT_TAKEN
from machine.store.review import intercom_handled
from machine.skills import core as skills
from machine.todos import task_sync
from timeutil import local_tz, now
from machine import todo_areas, todo_kinds, todo_states
from machine.store import inbox_state, matters, proposals, reply_waits, send_later, steering, todo_moves
from machine.owner_error import OwnerError
from machine.kinds import SEND
from machine.timing import StoreConnection


LOOKS_DONE_HOURS = 24  # how long a to-do looks done before it closes by itself (Store.close_looks_done)
HANDED_BACK = 'newer:'  # decision id prefix of a held save handed back to a new run (hand_back_held), then its job id


class HoldSuperseded(Exception):
    """A held save's release found that its run held a newer save meanwhile (Store.prepare held_seq)."""


NOTHING_SENT = re.compile(r'\s*Nothing (?:was |has been )?(?:sent|submitted|posted)(?: or (?:changed|submitted|posted|sent))?(?: yet)?\.?\s*$', re.I)


def settle_sent(store, db, suggestion_id, job_id, label='', note=None):
    """A ready card whose message went out, or whose final step went through, is done: it leaves
    Ready for you with one status, the sent note (2026-10-22). Not while another of its sends or final
    steps still waits, not for a handoff (that card waits for the reply) and not for a merge (it keeps
    Undo merge). The preparation's "Nothing sent." no longer holds and its needs-you outcome is answered. A to-do with
    a done when (outcomes.py) isn't done by the send: it waits for that result under Waiting on others."""
    action_outcomes.settled(db, suggestion_id, job_id)  # what went out, against what was approved, whatever the card does next
    row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if matters.sent(db, suggestion_id, job_id) or not row or row['status'] != 'prepared':  # sent: another thing the change touches still needs something
        return False
    # Without the snooze table, a sent job has no snooze to wait on.
    has_snoozes = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='thread_snoozes'").fetchone()
    snooze_fields = 't.status snooze_status,t.account_id' if has_snoozes else 'NULL snooze_status,NULL account_id'
    snooze_join = 'LEFT JOIN thread_snoozes t ON t.job_id=j.id' if has_snoozes else ''
    # Record acceptance above, but an Outlook reply awaiting confirmation or review is still an open step.
    finished = {r['revision']: r for r in db.execute(
        f'SELECT j.id,j.revision,j.payload,{snooze_fields} FROM action_jobs j {snooze_join} '
        "WHERE j.suggestion_id=? AND j.status IN ('sent','done') ORDER BY j.rowid",
        (suggestion_id,))
        if next_actions.snooze_send_status(r['snooze_status'], r['account_id'], store.accounts) not in ('confirming', 'send_unconfirmed')}
    steps = next_actions.visible_actions(row['next_action'])
    waiting = [a for a in matters.open_steps(db, suggestion_id, steps) if a['kind'] in next_actions.APPROVE_KINDS + next_actions.FINISH_KINDS and a['revision'] not in finished]
    if waiting:
        return False
    body = NOTHING_SENT.sub('', row['body'] or '').strip() or row['body']
    db.execute('UPDATE suggestions SET body=?,outcome=NULL WHERE id=?', (body, suggestion_id))
    # Every message of this to-do's draft that went out, as approved: one that only promised work keeps its promise
    # whichever went last
    def payload(job):
        try:
            sent = json.loads(job['payload']) if job else {}
        except (TypeError, ValueError):
            sent = {}
        return sent if isinstance(sent, dict) else {}
    sent = payload(db.execute('SELECT payload FROM action_jobs WHERE id=?', (job_id,)).fetchone())
    if sent.get('reply_todo'):
        settle_conversation_reply(db, sent['reply_todo'], job_id, now())
    sents = [payload(finished[a['revision']]) for a in steps if a['revision'] in finished and finished[a['revision']]['id'] != job_id] + [sent]
    if any(s.get('still_owed') or s.get('owed_unsure') for s in sents):
        # A reply only promised the work (still_owed, judged on the words that went out): the to-do stays open for it.
        # One edited after that judgment (owed_unsure) keeps it open too, with no promise or day it may no longer say.
        from machine.store.promises import keep_owed
        keep_owed(db, {**dict(row), 'body': body}, sents, job_id, now())
        return True
    if 'done_when' in row.keys() and row['done_when'] and not outcomes.result_reached(db, row):
        # The owner's part went out, the result it is for hasn't come yet (outcomes.py): it waits for that, not done
        outcomes.wait_for_result(db, row, str(sent.get('to_name') or ''), now())
        return True
    if checking_in(db, dict(row)):
        # The owner's check-in nudge went out while the teammate still has it: it waits on them again, under Later
        # until the next check-in, and their answer to the handoff still settles it (handoff_latest)
        until = handoff_checkin(bool(row['urgent']), row['due'])
        store._decide(db, suggestion_id, 'snooze', (note or (i18n.t('Sent: {}', label) if label else i18n.t('Sent')))[:200],
                      CHECKIN_SENT_PREFIX + job_id, 'assistant', snoozed_until=until)
        return True
    store._decide(db, suggestion_id, 'complete', (calendar_writes.done_all(sents) or note or (i18n.t('Sent: {}', label) if label else i18n.t('Sent')))[:200], 'sent:' + job_id, 'assistant')
    return True


def settle_conversation_reply(db, suggestion_id, job_id, stamp):
    """Apply a confirmed conversation send once; leave a reply the owner owed to the handled check."""
    row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row or row['status'] in todo_states.CLOSED or looks_done(dict(row)):
        return
    if db.execute("SELECT 1 FROM decisions WHERE id IN (?,?)", ('reply-wait:' + job_id, 'reply-sent:' + job_id)).fetchone():
        return
    if waits_on_others(dict(row)) or back_to_chase(dict(row)):
        if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','sending','uncertain')", (suggestion_id,)).fetchone():
            return
        who = json.loads(row['outcome']).get('waiting_on')
        outcomes.wait_for_result(db, row, who, stamp, 'reply-wait:' + job_id)
    else:
        decision_rows.write(db, 'reply-sent:' + job_id, suggestion_id, 'update', '', 'assistant', stamp, who=decision_rows.BY_RULE)


# A merged fix to The Machine can be undone this long; one it merged by itself undoes itself when
# its code version records an error within AUTO_UNDO_NEW, or the fault it fixed comes back.
UNDO_MERGE = dt.timedelta(hours=24)


AUTO_UNDO_NEW = dt.timedelta(hours=1)


# A message send whose outcome is unknown keeps its lock while the service checks the conversation
# (it never resends by itself). After this long with no sign of it, the owner may send it again.
SEND_RETRY_AFTER = dt.timedelta(minutes=30)


MESSAGE_KINDS = SEND


def own_title(db, suggestion_id, title):
    """A handed-off to-do's title once it is the owner's own again (Do it myself): "Waiting on Sam: send the quote"
    becomes "Send the quote". From what was promised when the to-do came from someone else's promise; else the owner's
    language's own "Waiting on {}: {}", only for the teammate it went to. Anything else stays: None."""
    from machine.store.promises import fit_title, promise_title, promise_who_named, PROMISE_TITLE_MAX
    title = ' '.join(str(title or '').split())
    whos = {r['name'] for r in db.execute("SELECT name FROM fleet_out WHERE context=? AND name IS NOT NULL", ('handoff:' + str(suggestion_id),))}
    try:
        promise = db.execute("SELECT * FROM promises WHERE suggestion_id=? AND direction='theirs' ORDER BY id DESC LIMIT 1", (suggestion_id,)).fetchone()
    except sqlite3.OperationalError:  # no promises yet
        promise = None
    if promise:
        whos |= {promise['who'], promise_who_named(db, dict(promise))['who']}
    whos = {' '.join(str(w).split()) for w in whos} - {''}
    whos |= {w.split()[0] for w in whos}
    own = lambda what: fit_title(what[:1].upper() + what[1:], PROMISE_TITLE_MAX) if what else None
    if promise and promise['what']:
        what = ' '.join(str(promise['what']).split())
        if title in {promise_title(dict(promise), i18n.t('Waiting on {}: {}', w, what)) for w in whos}:
            return own(what)
    head, mid, tail = (i18n.t('Waiting on {}: {}', '\0', '\0').split('\0') + ['', ''])[:3]
    match = re.fullmatch(re.escape(head) + '(.+?)' + re.escape(mid) + '(.+)' + re.escape(tail), title)
    if match and match.group(1).casefold() in {w.casefold() for w in whos}:
        return own(match.group(2).strip())
    return None


def send_retry_ok(job, kind):
    """An unconfirmed send the owner may retry: checked for SEND_RETRY_AFTER without a trace, and no receipt (an Intercom reply
    there without its files arrived), or told it may be there. A calendar change made again is the same event (calendar_writes.event_id)."""
    return (job['status'] == 'uncertain' and kind in (*MESSAGE_KINDS, 'calendar') and not job['message_id']
            and (job['updated_at'] <= (dt.datetime.fromisoformat(now()) - SEND_RETRY_AFTER).isoformat() or unclear_send.asked(job)))


def delivery_rows(db, drafts):
    """The outbox and follow-on snooze for `{todo_id: revision}`; None selects that to-do's every step."""
    return db.execute(
        'SELECT j.id,j.suggestion_id,j.revision,j.status,j.error,j.message_id,j.approval_id,j.source,j.updated_at,j.payload,j.retry_at,'
        't.status snooze_status,t.account_id snooze_account,t.until snooze_until,t.error snooze_error '
        'FROM json_each(?) d JOIN action_jobs j ON j.suggestion_id=d.key AND (d.value IS NULL OR j.revision=d.value) '
        'LEFT JOIN thread_snoozes t ON t.job_id=j.id', (json.dumps(drafts),))


def cancel_queued_send(db, job, at):
    if db.execute("UPDATE action_jobs SET status='cancelled',retry_at=NULL,updated_at=? WHERE id=? AND status='queued'",
                  (at, job['id'])).rowcount:
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?', (job['suggestion_id'],))


def cancel_ai_sends(db, at, connection=None, area=None):
    """Called inside the grant write, or the worker's sweep for expired grants. Leave claimed sends alone."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE name='action_jobs'").fetchone():
        return  # ai_access can also run without a Machine store (OAuth tests)
    where = ("source=?" if connection else
             "NOT EXISTS(SELECT 1 FROM ai_connections c WHERE 'ai:'||c.id=source AND c.expires_at>?)")
    for job in db.execute("SELECT id,suggestion_id,source,approval_id,basis FROM action_jobs "
                          "WHERE status='queued' AND approval_id GLOB 'ai_send:*' AND " + where,
                          (f'ai:{connection}' if connection else at,)).fetchall():
        if action_basis.ai_send(job['source'], job['approval_id']) and (
                not area or area not in ((action_basis.read(job['basis']) or {}).get('areas') or [])):
            cancel_queued_send(db, job, at)


def delivery_state(job, kind, accounts):
    """Shared delivery facts for the dashboard and connected AIs, before deciding which details to show."""
    stopped = job['status'] in ('blocked', 'cancelled') and job['error'] == follow_ups.STOPPED
    return {
        'status': 'cancelled' if stopped else job['status'],
        **({'snooze_status': next_actions.snooze_send_status(job['snooze_status'], job['snooze_account'], accounts)}
           if job['snooze_status'] else {}),
        **({'retry_ok': True} if send_retry_ok(job, kind) else {}),
        **({'sent_at': job['updated_at']} if job['status'] == 'sent' else {}),
    }


def send_lock(db, suggestion_id, revision, kind):
    """Why this draft can't be edited now, in plain words, or None. Only this draft's own attempts
    count: a reply already sent from the same card before it reopened with a new draft never blocks
    the new one. Another draft of the card that is going out right now does, for its short lock."""
    for job in db.execute('SELECT * FROM action_jobs WHERE suggestion_id=? ORDER BY updated_at DESC', (suggestion_id,)).fetchall():
        if job['revision'] == revision:
            if job['status'] == 'sent':
                at = locale_prefs.clock_text(dt.datetime.fromisoformat(job['updated_at']).astimezone(local_tz()))
                return f'Sent at {at}. This draft already went out.'
            if job['status'] == 'sending':
                return 'Sending… This draft is going out now.'
            if job['status'] == 'uncertain' and job['message_id']:
                return job['error']  # it arrived, and what is off about it
            if job['status'] == 'uncertain' and not send_retry_ok(job, kind):
                at = locale_prefs.clock_text((dt.datetime.fromisoformat(job['updated_at']) + SEND_RETRY_AFTER).astimezone(local_tz()))
                return f'I’m still checking whether the last attempt went out, so I won’t send it twice. If it isn’t there by {at}, you can try again.'
        elif job['status'] == 'sending' and (job['retry_at'] or '') > now():
            return 'Another draft on this to-do is sending right now. Try again in a minute.'
    return None


def skill_update_after(before, addition):
    """An older update from notes (no base_sha): what they taught, under the skill's instructions."""
    return before.rstrip() + '\n\n' + addition.strip()


def skill_update_view(db, cluster):
    """The before and after an Update would make, from the skill as it is now. None when the skill is gone."""
    row = db.execute("SELECT name,description,body,sha FROM skills WHERE id=? AND status IN ('on','off') AND origin!='shared'",
                     (cluster['target_id'],)).fetchone()
    if not row:
        return None
    after = cluster['body'] if cluster['base_sha'] else skill_update_after(row['body'], cluster['body'])
    return skills.update_view(cluster['id'], dict(row), after, cluster['base_sha'])


def note_first(db, name, kind, at=None):
    """A first-time milestone (first_prepared, first_verified_action) with its kind: kept once, never content."""
    db.execute('INSERT OR IGNORE INTO milestones(name,at,detail) VALUES(?,?,?)', (name, at or now(), kind))


def owner_area_open(db, suggestion_id):
    """Whether a to-do the owner added without an area is still unplaced (owner_card_area): no review, linked message
    or move put it anywhere. Returns its area ids then, else []."""
    row = db.execute('SELECT area,origin,event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row or row['area'] or row['origin'] != 'owner':
        return []
    if db.execute('SELECT 1 FROM card_moves WHERE suggestion_id=? LIMIT 1', (suggestion_id,)).fetchone():
        return []
    for r in db.execute("SELECT e.metadata FROM events e JOIN json_each(?) j ON j.value=e.id WHERE e.kind='owner.card'", (row['event_ids'] or '[]',)):
        found = json.loads(r[0] or '{}').get('area_open')
        if isinstance(found, list) and found:
            return [str(x) for x in found]
    return []


def follows_sources(db, suggestion_id, area, accounts):
    """Whether a run's move to area happens by itself (Store.preparation_blocked): every message the to-do came from
    came in on that area (todo_areas.sources_area), so the move takes it where its sources already are, and nothing on
    it reaches anyone they did not already. Not for a to-do pinned Personal (its own life, never a Work Fleet's), nor
    once it has moved: the owner's own move stands, and after a move it made itself or an Undo the next one is theirs.
    A to-do made only from the Machine's own words (a routine's draft, MACHINE_OWN) has no messages from anyone: it
    goes where the account it needs is, since nothing on it reaches anyone new there."""
    row = db.execute('SELECT area,event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row or row['area'] == todo_areas.PERSONAL:
        return False
    if db.execute('SELECT 1 FROM card_moves WHERE suggestion_id=? LIMIT 1', (suggestion_id,)).fetchone():
        return False
    rows = db.execute('SELECT e.account_id,e.kind FROM events e JOIN json_each(?) j ON j.value=e.id', (row['event_ids'] or '[]',)).fetchall()
    found = [r[0] for r in rows if r[1] not in MACHINE_OWN]
    if rows and not found:
        return True
    return bool(found) and todo_areas.sources_area(found, accounts) == area


MACHINE_OWN = ('routine.draft',)  # evidence the Machine wrote itself (machine.app.routines.routine_draft_todo), from no one


def draft_saved(db, suggestion_id, action, at=None):
    """Note when each message draft first showed on the card (draft_saves): an assistant send needs the owner to have
    had it in front of them before they wrote the message that approves it (unseen_draft)."""
    for a in next_actions.actions(action) if action else []:
        if a.get('kind') in MESSAGE_KINDS and a.get('revision'):
            db.execute('INSERT OR IGNORE INTO draft_saves(suggestion_id,revision,saved_at) VALUES(?,?,?)', (suggestion_id, a['revision'], at or now()))


def reply_lead(db, suggestion_id, next_action):
    """The email a ready reply answers leads the to-do's evidence, so its source line and Read email open that one."""
    target = next((a['in_reply_to'] for a in next_actions.actions(next_action) if a.get('kind') == 'email' and a.get('in_reply_to')), None)
    row = target and db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        return
    ids = json.loads(row['event_ids'] or '[]')
    rows = {r['id']: dict(r) for r in db.execute("SELECT e.* FROM events e JOIN json_each(?) ids ON ids.value=e.id", (row['event_ids'],))}
    lead = next((i for i in ids if i in rows and rows[i]['kind'] == 'gmail.message'
                 and str(json.loads(rows[i]['metadata'] or '{}').get('message-id') or '').strip() == target.strip()), None)
    if lead is None or ids[0] == lead:
        return
    ids = [lead] + [i for i in browsing_refs.kept(db, ids) if i != lead]  # one kept before the rule goes
    db.execute('UPDATE suggestions SET event_ids=?,source_line=? WHERE id=?', (encoded(ids), source_line([rows[i] for i in ids if i in rows]), suggestion_id))


ALREADY_HANDLED = re.compile(r"(?i)\balready (?:handled|done|did|sorted|taken care|replied|answered|paid|fixed|signed|reviewed|sent|booked|finished)"
                             r"|\b(?:handled|did|done|sorted|fixed|paid|signed|reviewed) (?:it |this |that )?(?:already|myself)\b"
                             r"|\btook care of (?:it|this|that)\b")


# A negative that applies to the completion itself ("haven't handled it", "didn't do it", "but I haven't"),
# not to the card ("Not needed — I already did it" is still completed work).
NEGATED_COMPLETION = re.compile(r"(?i)\b(?:no\s+longer|not|never|haven't|hadn't|hasn't|didn't|wasn't|isn't|won't|can't|cannot|couldn't|don't|doesn't)\s+"
                                # Up to four words ("think this is already handled"), never across a new statement.
                                r"(?:(?!(?:but|and|so|though|i)\b)\w+\s+){0,4}?(?:already\s+)?(?:handled?|done|did|do|sorted|fix(?:ed)?|finished|taken care|took care|sent|send|paid|pay|signed|sign|booked|reviewed)\b"
                                r"|\bi\s+(?:haven't|have not|didn't|did not|hadn't)\s*$")


def owner_reports_handled(text):
    """Explicit completed-work feedback, not a broad substring guess or an owner decision."""
    text = (text or '').replace('’', "'")
    clauses = [c for c in re.split(r'(?<=[.!?;\n,—–])|\s-\s', text) if c and c.strip()]
    if any(NEGATED_COMPLETION.search(c.strip(' .!;,—–\n')) for c in clauses):
        return False
    for clause in clauses:
        if clause.rstrip().endswith('?'):
            continue  # a question about it is not a report that it was done
        clause = clause.strip(' .!;,—–\n')
        if ALREADY_HANDLED.search(clause) or re.match(
                r"(?i)^\s*i(?: have|'ve)?\s+(?:already\s+)?(?:handled|did|done|sorted|fixed|paid|signed|reviewed|finished|booked|sent)\s+(?:it|this|that)\b(?!\s+(?:badly|poorly|partially|incompletely|yet)\b)",clause):
            return True
    return False


def pause_idle_steps(db, suggestion_id=None, stamp=None):
    """A confirmed step (a finish or a next preparation) is 'local_preparation' only while a preparation of its card is
    queued or running. When that preparation stops without saving a result (it is blocked, it timed out, a snooze or a
    close canceled it), the step is 'paused': still approved, nothing runs, so it never counts as active work. Try
    again, the end of a snooze, Undo or Reopen resume it (queue_preparation, and admission in preparation_step)."""
    return db.execute("""UPDATE action_jobs SET status='paused',updated_at=? WHERE status='local_preparation' AND (? IS NULL OR suggestion_id=?)
        AND NOT EXISTS(SELECT 1 FROM preparations p WHERE p.suggestion_id=action_jobs.suggestion_id AND p.status IN ('queued','starting','running'))""",
        (stamp or now(), suggestion_id, suggestion_id)).rowcount


def keeps_preparation(db, suggestion_id):
    """A to-do waking from its snooze (Store.wake_snoozed) keeps its finished preparation instead of being prepared
    again, unless something new came in for it while it slept (an update or a prepare-ahead after the snooze) or an
    approved step waits paused for its run."""
    if not db.execute("SELECT 1 FROM preparations WHERE suggestion_id=? AND status='done'", (suggestion_id,)).fetchone():
        return False
    if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status='paused'", (suggestion_id,)).fetchone():
        return False
    slept = db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND choice='snooze'", (suggestion_id,)).fetchone()[0]
    return bool(slept) and not db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND choice IN ('update','prepare_ahead') AND created_at>?",
                                          (suggestion_id, slept)).fetchone()


def recheck_decision(db, suggestion_id):
    """Link back to the request without making it this run's approval to act."""
    job = db.execute('SELECT decision_id FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
    return action_basis.SNOOZE_RECHECK + ((job[0] or '').removeprefix(action_basis.SNOOZE_RECHECK) if job else '')


def close_by_itself(db, row, decision_id, feedback, source, stamp, undo_hours, lapsed=False):
    """Close an open to-do without the owner: Done with Undo for undo_hours, its unfinished work stopped and its message
    redrawn. lapsed: it reads Not needed (expired_at), not done by them. Store.expire_passed, close_taken_intercom and
    plan_changed."""
    sid = row['id']
    prior_job = db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
    resume = row['resume_status'] if row['status'] == 'snoozed' else row['status']
    decision_rows.write(db, decision_id, sid, 'complete', feedback, source, stamp, who=decision_rows.AS_NAMED)
    db.execute("UPDATE suggestions SET completed_from=?,closed_from=?,closed_decision_id=?,undo_until=?,closed_state=?,"
               'snoozed_until=NULL,resume_status=NULL,feedback_until=NULL' + (',expired_at=?' if lapsed else '') + ' WHERE id=?',
               (resume if resume in todo_states.OPEN_NOT_SNOOZED else 'pending', row['status'], decision_id,
                (dt.datetime.fromisoformat(stamp) + dt.timedelta(hours=undo_hours)).isoformat(),
                encoded({**{k: row[k] for k in ('snoozed_until', 'resume_status')}, 'preparation': dict(prior_job) if prior_job else None}),
                *((stamp,) if lapsed else ()), sid))
    todo_moves.transition(db, sid, todo_states.COMPLETED, 'by_itself_' + str(source), at=stamp)
    db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status!='done'", (stamp, sid))
    pause_idle_steps(db, sid)
    db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','blocked')", (stamp, sid))
    db.execute("UPDATE deliveries SET status='cancelled',reminder=0 WHERE suggestion_id=? AND status='queued'", (sid,))
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (sid,))


HANDOFFS = ("SELECT context,name,status,answer FROM fleet_out WHERE context IN (SELECT value FROM json_each(?)) AND kind='handoff' "
            "AND 'handoff_withdrawn:'||id NOT IN (SELECT key FROM fleet_meta WHERE key LIKE 'handoff_withdrawn:%') ORDER BY at DESC,rowid DESC")


def handoffs_of(db, ids):
    """{context: the newest handoff not taken back} of these to-dos, read once for a list (views.card_reads)."""
    out = {}
    for row in db.execute(HANDOFFS, (json.dumps(['handoff:' + str(i) for i in ids]),)):
        out.setdefault(row['context'], row)
    return out


def handoff_wait(db, suggestion, awake=False, handoffs=None):
    """A card under Later because it is with a teammate who hasn't answered its handoff yet: {'name': their first name}.
    Its time is when it comes back to check in with them, not a snooze of the owner's. awake: the same for a card that
    is back on the list (the check-in is due, or the owner brought it back) while the teammate still has it.
    handoffs: handoffs_of for a list of cards."""
    if suggestion.get('status') not in (todo_states.OPEN_NOT_SNOOZED if awake else (todo_states.SNOOZED,)):
        return None
    try:  # the newest handoff not taken back
        row = handoffs.get('handoff:' + str(suggestion['id'])) if handoffs is not None else \
            next(iter(handoffs_of(db, [suggestion['id']]).values()), None)
    except sqlite3.OperationalError:  # no Fleet on this Machine
        return None
    try:
        stage = (json.loads(row['answer'] or 'null') or {}).get('stage') if row else None
    except (ValueError, AttributeError):
        stage = None
    if not row or (stage or row['status']) not in ('asked', 'waiting'):
        return None
    return {'name': (str(row['name'] or '').split() or ['them'])[0]}


# Check in now on a to-do a teammate still has (machine/app/fleet.py handoff_checkin): the owner's ask for a nudge, and
# the to-do going back to wait on them once that nudge went out (settle_sent)
CHECKIN_PREFIX = 'handoff-checkin:'
CHECKIN_SENT_PREFIX = 'handoff-checkin-sent:'


def checking_in(db, suggestion):
    """A to-do working on, or showing, a check-in nudge to the teammate who still has it: open, not snoozed, and the
    owner's Check in now is newer than its handoff's wait (or the last check-in's send)."""
    if suggestion.get('status') not in todo_states.TAKEN_ON:
        return False
    row = db.execute("SELECT id FROM decisions WHERE suggestion_id=? AND (id LIKE 'handoff-checkin%' OR id LIKE 'fleet-handoff-wait-%') "
                     'ORDER BY rowid DESC LIMIT 1', (suggestion['id'],)).fetchone()
    return bool(row and row['id'].startswith(CHECKIN_PREFIX)) and bool(handoff_wait(db, suggestion, awake=True))


def handoff_latest(db, suggestion_id):
    """The to-do's latest decision as a handoff's answer sees it: the owner's check-in (Check in now), the send of its
    nudge (its edits in the chat, its Send) and its wait after are no choice of theirs about the handoff, so the
    teammate's answer still settles it. Closing or reopening it is."""
    rows = db.execute('SELECT id,source,choice FROM decisions WHERE suggestion_id=? ORDER BY rowid DESC LIMIT 200', (suggestion_id,)).fetchall()
    handed = next((n for n, r in enumerate(rows) if r['source'] == 'fleet' and r['id'].startswith('fleet-handoff-')), len(rows))
    checks = [n for n, r in enumerate(rows[:handed]) if r['id'].startswith('handoff-checkin')]
    first = checks[-1] if checks else -1  # the first check-in since it was handed off: from there on, the check-ins' own
    return next((r for n, r in enumerate(rows) if n > first or r['choice'] in ('complete', 'reject', 'reopen', 'undo')), None)


def kept_steps(db, suggestion_id, job_id, action, do_now=False):
    """(action, kept): a run carrying out one step (a Confirm, or do_now) keeps the to-do's other waiting steps
    (next_actions.kept_steps), so it closes only when every step is done or the owner marks it done (2026-11-06)."""
    job = db.execute('SELECT action_id FROM preparations WHERE suggestion_id=? AND job_id=?', (suggestion_id, job_id)).fetchone()
    if not do_now and not (job and db.execute("SELECT 1 FROM action_jobs WHERE id=? AND status='local_preparation'", (job['action_id'],)).fetchone()):
        return action, []
    taken = {r[0] for r in db.execute(f"SELECT revision FROM action_jobs WHERE suggestion_id=? AND status NOT IN {NOT_TAKEN}", (suggestion_id,))}
    return next_actions.kept_steps(db.execute('SELECT next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()[0], action, taken)


def queue_preparation(db, suggestion_id, decision_id, action_id=None, resume_action=False, keep_retries=False):
    """Queue a run for the to-do, which starts its automatic retries over (preparation_state.AUTO_RETRIES): something
    new for it. `keep_retries`: the owner's bare Try again, which runs once without new automatic retries."""
    todo_kinds.hands_off(db, suggestion_id)  # an experiment's to-do: no agent works on it
    old = db.execute('SELECT * FROM preparations WHERE suggestion_id=?',(suggestion_id,)).fetchone()
    if old and old['status'] in ('queued','starting','running'):
        return
    if isinstance(db, StoreConnection):
        db.queued_run = True  # looked at once this transaction is in (Store.connect)
    spent = old['retries_spent'] if old and keep_retries else 0
    session_job_id = old['session_job_id'] or None if old else None  # '': its last run had no session (one_turn.py)
    if resume_action and old:action_id=old['action_id']
    # New work replaces a confirmed final step that never saved its result. It may have
    # gone through already, so a later Confirm checks the source first, never resubmits blindly.
    for left in db.execute("SELECT id,status,payload FROM action_jobs WHERE suggestion_id=? AND status IN ('local_preparation','paused') AND id IS NOT ?",(suggestion_id,action_id)).fetchall():
        payload=json.loads(left['payload'])
        if payload['kind']!='finish':continue
        payload['finish_result']={'state':'uncertain','body':'Replaced by new work before its result was saved.','at':now(),'was':left['status']}
        db.execute("UPDATE action_jobs SET status='finish_uncertain',payload=?,updated_at=? WHERE id=?",(encoded(payload),now(),left['id']))
    db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,?,?,'queued',?,?) ON CONFLICT(suggestion_id) DO UPDATE SET decision_id=excluded.decision_id,job_id=excluded.job_id,status='queued',created_at=excluded.created_at,updated_at=excluded.updated_at,error=NULL,reason=NULL,details=NULL,questions=NULL,move_to=NULL,use_events=NULL,connect=NULL,started_at=NULL,retry_at=NULL,provider_wait=NULL,attempts=0,auto_retries=0",
               (suggestion_id,decision_id,uuid.uuid4().hex,now(),now()))
    db.execute('UPDATE preparations SET session_job_id=coalesce(?,job_id),retries_spent=? WHERE suggestion_id=?',(session_job_id,spent,suggestion_id))
    db.execute('UPDATE preparations SET action_id=? WHERE suggestion_id=?',(action_id,suggestion_id))
    if action_id:  # the same approved step carries on (Try again, the end of a snooze, Undo, Reopen)
        db.execute("UPDATE action_jobs SET status='local_preparation',updated_at=? WHERE id=? AND status='paused'",(now(),action_id))


def preparation_saved(db, suggestion_id, stamp):
    db.execute("UPDATE preparations SET status='done',updated_at=?,error=NULL,reason=NULL WHERE suggestion_id=?", (stamp, suggestion_id))


def stop_chat(db, suggestion_id, job_id, text, via=None):
    """The chat's Stop: the card's current run ends now, kept as it was. Its preparation waits (blocked, error
    'stopped', so Try again or a new message carries on), any further tool call of the run is refused
    (preparation_state.tool_intent) and the worker aborts it in its session at once (stop_stale_runs). What it had
    said so far is kept for the chat, and where Stop was pressed (`via`: None the chat, 'browser' the Browser view).
    False when nothing was running any more."""
    db.execute('BEGIN IMMEDIATE')
    stamp = now()
    stopped = db.execute("UPDATE preparations SET status='blocked',reason=?,details=NULL,questions=NULL,error='stopped',retry_at=NULL,updated_at=? "
                         "WHERE suggestion_id=? AND job_id=? AND status IN ('queued','starting','running')",
                         (CHAT_STOPPED, stamp, suggestion_id, job_id)).rowcount
    if not stopped:
        return False
    db.execute('INSERT OR REPLACE INTO chat_stops(job_id,suggestion_id,text,at,via) VALUES(?,?,?,?,?)', (job_id, suggestion_id, text or '', stamp, via))
    pause_idle_steps(db, suggestion_id)
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
    return True


def skill_update_reviewed(db, suggestion_id, source, reviewed):
    """Update <skill> on a card from notes changes the owner's skill: only from the dashboard, after its before and
    after (reviewed names what was shown, skill_review_token). It keeps that version, so nothing else is applied."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE name='skill_clusters'").fetchone():
        return
    cluster = db.execute("SELECT c.* FROM skill_clusters c JOIN suggestions s ON s.id=c.suggestion_id WHERE c.suggestion_id=? "
                         "AND c.status IN ('pending','declined','failed') AND c.target_id IS NOT NULL AND s.status!='snoozed'", (suggestion_id,)).fetchone()
    if not cluster:
        return
    shown = skill_update_view(db, cluster)
    if not shown:
        raise OwnerError('That skill is gone')
    if shown.get('stale'):
        raise OwnerError(f"{shown['skill']} changed after this was suggested. Not now, or wait: the next check suggests it on the new version")
    if source != 'dashboard' or not reviewed:
        raise OwnerError('Open it on the dashboard to see the before and after first')
    if reviewed != shown['review']:
        raise OwnerError(f"{shown['skill']} changed since. Look at the before and after again")
    sha = db.execute('SELECT sha FROM skills WHERE id=?', (cluster['target_id'],)).fetchone()['sha']
    db.execute('UPDATE skill_clusters SET reviewed_sha=? WHERE id=?', (sha, cluster['id']))


def handoffs_due(db, suggestion_id=None):
    """A card that came back early from a teammate's handoff, by an older check-in rule (an urgent card after 3 hours),
    while they still haven't answered and nothing else happened on it: back to Later until its check-in now."""
    try:
        rows = db.execute("SELECT s.id,s.urgent,s.due,d.created_at FROM suggestions s JOIN decisions d ON d.rowid="
                          "(SELECT MAX(rowid) FROM decisions WHERE suggestion_id=s.id) WHERE s.status='pending' "
                          "AND d.source='fleet' AND d.choice='snooze' AND d.id LIKE 'fleet-handoff-wait-%'"
                          + (' AND s.id=?' if suggestion_id is not None else ''),
                          (suggestion_id,) if suggestion_id is not None else ()).fetchall()
    except sqlite3.OperationalError:
        return
    for row in rows:
        if not handoff_wait(db, {'id': row['id'], 'status': 'snoozed'}):
            continue  # answered, declined or gone: it is back for a reason
        try:
            until = handoff_checkin(bool(row['urgent']), row['due'], start=row['created_at'])
        except ValueError:
            continue
        if until > now():
            yield row['id'], until


def rewait_handoffs(db, ids=None):
    moved = 0
    rows = handoffs_due(db) if ids is None else (r for sid in ids for r in handoffs_due(db, sid))
    for sid, until in list(rows):
        if todo_moves.transition(db, sid, todo_states.SNOOZED, 'handoff_rewait', only=todo_states.PENDING):
            db.execute('UPDATE suggestions SET snoozed_until=?,resume_status=? WHERE id=?', (until, todo_states.PENDING, sid))
            moved += 1
    return moved


def waiting_questions(db, row):
    return [q['question'] for q in question_details(db, row)]


def question_details(db, row, prep=None):
    """The questions a to-do waits on the owner's answer to, as its Needs you line asks them: those its stopped run
    named (ask_blocked), else what its result asks (result_ask, with nothing to send). [] when it asks nothing. Same rule
    as ask_question() in machine/cards.py, from the stored rows."""
    if row['status'] in todo_states.CLOSED_OR_SNOOZED or row['handled_hint']:
        return []
    prep = prep or db.execute('SELECT status,reason,error,questions FROM preparations WHERE suggestion_id=?', (row['id'],)).fetchone()
    view = {'preparation_status': prep['status'], 'preparation_reason': prep['reason'], 'preparation_error': prep['error'],
            'preparation_questions': prep['questions']} if prep else {}
    if ask_blocked(view):
        return blocker_questions(view['preparation_questions'])
    if row['status'] != 'prepared' or view.get('preparation_status') == 'blocked':
        return []
    if any(a.get('kind') != 'open' for a in next_actions.visible_actions(row['next_action'])) and not needs_first(row):
        return []
    asked = result_ask({**dict(row), **view}, db)
    return [{'question': asked}] if asked else []


def bind_feedback_prompt(db, suggestion_id, request_id, message_id):
    db.execute("UPDATE feedback_prompts SET status='sent',message_id=?,error=NULL,updated_at=? WHERE request_id=? AND suggestion_id=?",
               (str(message_id),now(),request_id,suggestion_id))
    db.execute('UPDATE suggestions SET feedback_prompt_message_id=? WHERE id=? AND feedback_request_id=? AND feedback_until>?',
               (str(message_id),suggestion_id,request_id,now()))


def _not_done(db, row, feedback, decision_id, source):
    """Not done on a to-do that looked done (looks_done): it is a normal to-do again, and the decision (with what the
    hint or the run said) is what the next review and the learning pass read. A run's already_done result goes back to
    Needs your decision; nothing starts by itself."""
    if row['status'] in todo_states.CLOSED_OR_SNOOZED or not looks_done(dict(row)):
        if source == 'telegram':
            return {'status': row['status'], 'duplicate': True, 'skipped': True, 'reason': 'stale_not_done'}
        raise OwnerError('This to-do no longer looks done')
    try:
        said = json.loads(row['handled_hint'] or 'null') or {}
    except ValueError:
        said = {}
    why = (said.get('reason') if isinstance(said, dict) else '') or first_sentence(row['body'])
    note = ' '.join(str(feedback or '').split()) or 'Not done yet. It looked done because: ' + why
    decision_rows.write(db, decision_id, row['id'], 'not_done', note[:decision_rows.SAID_MAX], source, now(), who=decision_rows.AS_NAMED)
    status = 'pending' if row['status'] == 'prepared' and outcome_state(row) == 'already_done' else row['status']
    db.execute("UPDATE suggestions SET handled_hint=NULL,outcome=CASE WHEN ?='pending' THEN NULL ELSE outcome END,undo_until=NULL WHERE id=?",
               (status, row['id']))
    todo_moves.transition(db, row['id'], status, 'not_done')
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (row['id'],))
    return {'status': status, 'not_done': True}


def _undo_error(db, row):
    if row['status'] not in todo_states.CLOSED or not row['undo_until'] or row['undo_until'] <= now():
        return OwnerError('Undo has expired; use Reopen for a completed item')
    last = db.execute('SELECT id FROM decisions WHERE suggestion_id=? ORDER BY rowid DESC LIMIT 1', (row['id'],)).fetchone()
    if not last or row['closed_decision_id'] != last['id']:
        return OwnerError('A newer decision replaced this action')


def undo_allowed(db, row):
    """Whether Undo is still available for this to-do in the caller's transaction."""
    return _undo_error(db, row) is None


def task_due_again(meta, today):
    return (meta.get('recurring') and not meta.get('done') and not meta.get('next_due_unconfirmed')
            and (task_sync.due_moment(meta)[0] or '9999') <= today)


class DecisionsStore:
    """Store methods for what the owner decides about a to-do and for preparing it."""

    def card_message_changed(self, suggestion_id):
        """A Claude Code or Codex job on the to-do started or ended: its Telegram message is edited to match
        (agent_jobs.shown_preparation: Working…, not Stuck, while it runs)."""
        with self.connect() as db:
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (str(suggestion_id),))

    def waiting_steps(self, suggestion_id, action, finish_state=None):
        """The steps in a result that still wait for the owner: a send, merge, calendar change, final click or handoff
        they haven't approved yet. One they already approved (an action job for that exact revision that didn't fail)
        or a final step this run carried out (finish_state:completed) is not waiting any more."""
        steps = [a for a in next_actions.actions(action) if a['kind'] in next_actions.WAITING_KINDS
                 and not (a['kind'] in next_actions.FINISH_KINDS and finish_state == 'completed')]
        if not steps:
            return []
        with self.connect() as db:
            taken = {r['revision'] for r in db.execute(f"SELECT revision FROM action_jobs WHERE suggestion_id=? AND status NOT IN {NOT_TAKEN}", (suggestion_id,))}
        return [a for a in steps if a.get('revision') not in taken]

    def kept_steps(self, suggestion_id, job_id, action, do_now=False):
        with self.connect() as db:
            return kept_steps(db, suggestion_id, job_id, action, do_now)

    def only_trouble(self, event_ids):
        """Whether these signals are all news of money that didn't come in (a payment that failed, a dispute opened):
        whatever a review makes of them, they never show a to-do done."""
        with self.connect() as db:
            rows = db.execute('SELECT kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                              (json.dumps(list(event_ids or [])),)).fetchall()
        # The type is read here, not in SQL: a sealed message opens only on its way out of the store
        return bool(rows) and all(r['kind'] == 'stripe.event' and json.loads(r['metadata'] or '{}').get('type') in
                                  ('invoice.payment_failed', 'charge.dispute.created') for r in rows)

    def looks_handled(self, suggestion_id, reason, event_ids, *, private_reason=False):
        """A later signal suggests an open to-do is already done. It looks done for a day, then closes by itself
        (close_looks_done). A to-do waiting for this result goes through its result check (outcomes.py)."""
        reason = no_you(' '.join(str(reason or '').split()))  # an event line: never "You ..."
        if not 5 <= len(reason) <= 200 or not event_ids:
            raise ValueError('Give a short plain reason (5-200 characters) and the event_ids that show it')
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row:
                raise ValueError('Unknown suggestion')
            if row['status'] in todo_states.CLOSED:
                return {'skipped': 'already closed'}
            found = db.execute('SELECT count(*) FROM events WHERE deleted=0 AND id IN (' + ','.join('?' for _ in event_ids) + ')', event_ids).fetchone()[0]
            if found != len(set(event_ids)):
                raise OwnerError('Every event must exist and be live')
            browsing_refs.refuse(db, event_ids)  # a result never rests on the owner's browsing
            # The owner put it back: only a signal that came in after that can say it is handled after all
            said = db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND choice IN ('not_done','undo','reopen')",
                              (suggestion_id,)).fetchone()[0]
            newest = db.execute('SELECT max(ingested_at) FROM events WHERE id IN (' + ','.join('?' for _ in event_ids) + ')', event_ids).fetchone()[0]
            if said and (newest or '') <= said:
                return {'skipped': 'the owner said it is not done; only a newer signal can show otherwise'}
            if private_reason:
                # A private coding note can confirm ordinary completion. It cannot prove the separate,
                # explicit outcome check of work that is waiting for a result.
                if outcomes.waits_for_result(row):
                    return {'skipped': 'needs the agreed outcome proof'}
            if outcomes.result_seen(db, row, reason, event_ids, now()) == 'checking':
                return {'saved': True, 'checking': True, 'note': 'It waited for this result: checked against what was agreed, it closes by itself or comes back.'}
        return {'saved': True}

    def bill_paid(self, suggestion_id, reason, event_ids, undo_hours=24):
        """A newer message shows an open bill to-do paid (the payee confirms the payment came in, a receipt for it, the
        debit went through): nothing is left to do, so it closes by itself as Done, "Closed by itself: <reason>", with
        Undo for a day (outcomes.close_handled), instead of looking done for a day first. Only on messages that came in
        after the to-do was made and after the owner's own last word on it; once per set of messages. Not while a send
        of it is under way. Anything else it can't say falls back to looks_handled."""
        reason = no_you(' '.join(str(reason or '').split()))  # an event line: never "You ..."
        ids = sorted({int(i) for i in event_ids or []})
        if not 5 <= len(reason) <= 200 or not ids:
            raise ValueError('Give a short plain reason (5-200 characters) and the event_ids that show it paid')
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row:
                raise ValueError('Unknown suggestion')
            if row['status'] not in todo_states.OPEN:
                return {'skipped': 'already closed'}
            marks = ','.join('?' * len(ids))
            found = db.execute(f'SELECT count(*),max(ingested_at) FROM events WHERE deleted=0 AND id IN ({marks})', ids).fetchone()
            if found[0] != len(ids):
                raise OwnerError('Every event must exist and be live')
            browsing_refs.refuse(db, ids)  # never closed on the owner's browsing
            newest = found[1] or ''
            said = db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND source IN ('dashboard','telegram')", (suggestion_id,)).fetchone()[0]
            decision_id = 'paid:' + hashlib.sha256(f'{suggestion_id}:{ids}'.encode()).hexdigest()[:32]
            if (newest > row['created_at'] and not (said and newest <= said)
                    and not db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone()
                    and not db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (suggestion_id,)).fetchone()):
                outcomes.close_handled(db, row, decision_id, reason, now(), undo_hours, proof=('done', 'model:bill_paid', 'likely', ids))
                db.execute('UPDATE suggestions SET handled_hint=NULL WHERE id=?', (suggestion_id,))
                return {'closed': True, 'note': 'Paid: it closed by itself, with Undo for a day.'}
        return self.looks_handled(suggestion_id, reason, ids)

    def plan_changed(self, suggestion_id, reason, event_ids, undo_hours=24):
        """A newer message overturned the plan an open to-do was built on (the party moved to another venue, the booking
        was dropped, they no longer need it): the to-do closes by itself as Not needed, its chat says "Updated: <reason>",
        with Undo for a day. Only on messages that came in after the to-do was made and after the owner's own last word on
        it; once per set of messages, so after the owner takes it back the same messages never close it again. Not while
        a send of theirs is under way."""
        reason = no_you(' '.join(str(reason or '').split()))  # an event line: never "You ..."
        ids = sorted({int(i) for i in event_ids or []})
        if not 5 <= len(reason) <= 200 or not ids:
            raise ValueError('Give a short plain reason (5-200 characters) and the event_ids of the newer messages')
        stamp = now()
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row:
                raise ValueError('Unknown suggestion')
            if row['status'] not in todo_states.OPEN:
                return {'skipped': 'already closed'}
            marks = ','.join('?' * len(ids))
            found = db.execute(f'SELECT count(*),max(ingested_at) FROM events WHERE deleted=0 AND id IN ({marks})', ids).fetchone()
            if found[0] != len(ids):
                raise OwnerError('Every event must exist and be live')
            browsing_refs.refuse(db, ids)  # never closed on the owner's browsing
            newest = found[1] or ''
            if newest <= row['created_at']:
                return {'skipped': 'the to-do was made after these messages: update it with suggest and card_id instead'}
            said = db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND source IN ('dashboard','telegram')", (suggestion_id,)).fetchone()[0]
            if said and newest <= said:
                return {'skipped': 'the owner decided on it after these messages; their word stands'}
            decision_id = 'plan-changed:' + hashlib.sha256(f'{suggestion_id}:{ids}'.encode()).hexdigest()[:32]
            if db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                return {'skipped': 'the owner took it back after these messages closed it'}
            if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (suggestion_id,)).fetchone():
                return {'skipped': 'a send of this to-do is under way'}
            close_by_itself(db, row, decision_id, reason, 'plan', stamp, undo_hours, lapsed=True)
            action_outcomes.closed(db, suggestion_id, decision_id, 'not_needed', 'model:plan_changed', 'likely', ids, note=reason, at=stamp)
        return {'closed': True}

    def clash_untouched(self, db, suggestion_id):
        """Whether the owner did nothing on an open to-do yet (a calendar clash, one from late mail): no decision of theirs
        (a tap, a chat message, Later), no edited draft, no step approved, not with a coding agent or a teammate. Only
        then may it close by itself."""
        row = db.execute('SELECT status FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        if not row or row['status'] not in todo_states.OPEN_NOT_SNOOZED:
            return False
        have = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        return not any(table in have and db.execute(sql, (key,)).fetchone() for table, sql, key in (
            ('decisions', "SELECT 1 FROM decisions WHERE suggestion_id=? AND source!='assistant' LIMIT 1", suggestion_id),
            ('draft_edits', 'SELECT 1 FROM draft_edits WHERE suggestion_id=? LIMIT 1', suggestion_id),
            ('action_jobs', 'SELECT 1 FROM action_jobs WHERE suggestion_id=? LIMIT 1', suggestion_id),
            ('agent_jobs', 'SELECT 1 FROM agent_jobs WHERE suggestion_id=? LIMIT 1', suggestion_id),
            ('fleet_out', 'SELECT 1 FROM fleet_out WHERE context=? LIMIT 1', 'handoff:' + str(suggestion_id))))

    def clash_gone(self, db, suggestion_id, why, undo_hours=24, kind='clash', reason=None):
        """An open calendar clash to-do the owner did nothing on (clash_untouched) closes by itself as Not needed, with
        Undo for a day: its overlap is on another to-do ('moved'), its events no longer overlap ('over'), or it was with
        a block that only frames the day (calendar_clashes.plan). Once: after an Undo it stays. kind, reason: another kind's own (a plan from a chat, plan_todos.py)."""
        row, decision_id = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone(), kind + '-gone:' + str(suggestion_id)
        if not row or not self.clash_untouched(db, suggestion_id) or db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
            return False
        reason = reason or {'moved': i18n.t('The same clash is on another to-do'), 'over': i18n.t('They no longer overlap')}.get(why) or i18n.t('Not a clash after all')
        close_by_itself(db, row, decision_id, reason, 'plan', now(), undo_hours, lapsed=True)
        action_outcomes.closed(db, suggestion_id, decision_id, 'not_needed', f'rule:{kind}_{why}', 'proven', note=reason)
        db.execute('UPDATE suggestions SET expires_at=NULL,early=0 WHERE id=?', (suggestion_id,))  # it closed before its moment, so its Done line doesn't name it
        return True

    # Open to-dos of The Machine's own made only from mail that came in more than a month after it was sent (an archived
    # or moved old message a mailbox listed as changed, before machine/sources/gmail.py late kept such mail as history),
    # made after that mail came in. One that rests on any message that was new when it came in is never one of them.
    LATE_MAIL_TODOS = ('SELECT s.id FROM suggestions s WHERE s.status IN ' + todo_states.sql(todo_states.OPEN_NOT_SNOOZED) +
                       " AND s.origin IS NULL AND s.title_source='auto' AND json_valid(s.event_ids) AND json_array_length(s.event_ids)>0 "
                       'AND NOT EXISTS(SELECT 1 FROM json_each(s.event_ids) j LEFT JOIN events e ON e.id=j.value WHERE e.id IS NULL '
                       "OR e.kind!='gmail.message' OR e.first_seen_at IS NULL OR julianday(e.first_seen_at)-julianday(e.occurred_at)<=? "
                       'OR julianday(e.first_seen_at)>julianday(s.created_at))')

    def close_late_mail_todos(self, undo_hours=24):
        """Once (store_fixes 'late-mail-todos'): LATE_MAIL_TODOS the owner did nothing on (clash_untouched) close by
        themselves as Not needed, with Undo for a day; nothing is sent. A copy of the database comes first. Returns how many."""
        name, days = 'late-mail-todos', max(mail_late_days, int((self.config or {}).get('bootstrap_days') or 0))
        if self.fix_done(name):
            return 0
        with self.connect() as db:
            found = db.execute(self.LATE_MAIL_TODOS, (days,)).fetchall()
        if found:
            self.copy_before(name)
        closed, reason, stamp = 0, i18n.t('From old mail, not a new message'), now()
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute('SELECT 1 FROM store_fixes WHERE name=?', (name,)).fetchone():
                return 0
            for (sid,) in db.execute(self.LATE_MAIL_TODOS, (days,)).fetchall():
                row = db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone()
                if not self.clash_untouched(db, sid):
                    continue
                decision_id = 'late-mail:' + str(sid)
                close_by_itself(db, row, decision_id, reason, 'plan', stamp, undo_hours, lapsed=True)
                action_outcomes.closed(db, sid, decision_id, 'not_needed', 'rule:late_mail', 'proven', note=reason, at=stamp)
                closed += 1
            db.execute('INSERT INTO store_fixes(name,at) VALUES(?,?)', (name, stamp))
        return closed

    def queue_preparation(self, db, suggestion_id, decision_id, action_id=None, resume_action=False, keep_retries=False):
        return queue_preparation(db, suggestion_id, decision_id, action_id, resume_action, keep_retries)

    def resume_slack_run(self, suggestion_id, job_id, read=True):
        """A run that ended its turn for Slack reads (sync.py slack_park, resume_slack_reads): its session carries on
        (a 'continue' step, as after a doc), with the retries it had left. read: the reads are in; else the
        run waited long enough. True when it was queued; False when that run isn't the to-do's current one any more."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            job = db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
            if not job or job['job_id'] != job_id or job['status'] not in ('starting', 'running'):
                return False
            step = ('Slack has read the conversations this run waited for: call slack_read again for each, then carry on '
                    'where you left off.' if read else
                    "Slack hasn't read every conversation this run waited for: call slack_read again for each. It gives what is "
                    'here and up to when. Carry on where you left off with that; nothing more is waited for.')
            decision = (preparation_state.SLACK_CONTINUED if read else preparation_state.SLACK_UNREAD) + job_id
            self._carry_on(db, suggestion_id, job_id, decision, step)
            return True

    def _carry_on(self, db, suggestion_id, job_id, decision, step):
        decision_rows.write(db, decision, suggestion_id, 'continue', step, 'assistant', now(), who=decision_rows.BY_RULE)
        db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE job_id=?", (now(), job_id))
        self.queue_preparation(db, suggestion_id, decision, keep_retries=True)

    def resume_tool_server(self, db, suggestion_id, job_id, decision, server):
        """A run that needs a tool server it was started without (machine/app/tool_servers.py): its session carries on with
        it, once this turn has ended, with the retries it had left. False when that run isn't the to-do's current one."""
        job = db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
        if not job or job['job_id'] != job_id or job['status'] not in ('starting', 'running'):
            return False
        self._carry_on(db, suggestion_id, job_id, decision, f'The tool server {server} is connected now: carry on where you left off.')
        preparation_state.note_saved(db, job_id, now())
        return True

    def routine_change_line(self, db, suggestion_id, name):
        """The to-do's chat line once its routine took the change its note taught (routine_changes.save): "Changed the
        routine X" (card_chat)."""
        decision_rows.write(db, 'routine-change:' + uuid.uuid4().hex, suggestion_id, 'routine_change', name, 'dashboard', now(), who=decision_rows.AS_NAMED)

    def decide(self, suggestion_id, choice, feedback, decision_id, source, snooze_hours=24, snoozed_until=None, snooze_option=None, verified_terminal_job=None, work=False,
               reviewed=None, files=None, check=None, then=None):
        """check: called with the transaction's connection before the decision, raising to refuse it, so what it
        checked still holds when the decision is made; then: with it and the result after, in the same transaction
        (a connected AI's Mark done and its Undo: machine/app/ai_access.py)."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if check:
                check(db)
            if choice == 'accept':
                self.skill_update_reviewed(db, suggestion_id, source, reviewed)
            # Files added to a chat message go with it, in the same transaction, so its run always has them
            rows = chat_files.check(db, suggestion_id, files, decision_id) if files and choice == 'other' else []
            result = self._decide(db, suggestion_id, choice, feedback, decision_id, source,
                                  snooze_hours, snoozed_until, snooze_option, verified_terminal_job, work)
            inbox_state.decision(self, db, suggestion_id, choice, source, result, decision_id)
            if rows and not result.get('duplicate'):
                chat_files.bind(db, decision_id, rows)
            if choice in ('other', 'undo', 'reopen', 'retry', 'accept') and source in ('dashboard', 'telegram') and not result.get('duplicate') and \
                    db.execute(f"SELECT 1 FROM suggestions WHERE id=? AND status NOT IN {todo_states.sql(todo_states.CLOSED)}", (suggestion_id,)).fetchone():
                # The owner's word ("keep trying", Undo, Reopen) opens a skipped or stopped follow-up again (never one a hard fact closed)
                follow_ups.reopen(db, suggestion_id)
            if then:
                then(db, result)
            return result

    def stop_chat(self, suggestion_id, job_id, text, via=None):
        with self.connect() as db:
            return stop_chat(db, suggestion_id, job_id, text, via)

    def skill_update_reviewed(self, db, suggestion_id, source, reviewed):
        return skill_update_reviewed(db, suggestion_id, source, reviewed)

    def wait_handoff(self, suggestion_id, feedback, decision_id, expected_decision):
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            latest = db.execute('SELECT id FROM decisions WHERE suggestion_id=? ORDER BY rowid DESC LIMIT 1',
                                (suggestion_id,)).fetchone()
            if (latest['id'] if latest else None) != expected_decision:
                return {'skipped': True, 'reason': 'newer_card_choice'}
            card = db.execute('SELECT urgent,due FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            # Back to check in if they haven't answered: by the card's own deadline, else in 3 work days (handoff_checkin).
            until = handoff_checkin(bool(card['urgent']), card['due']) if card else None
            return self._decide(db, suggestion_id, 'snooze', feedback, decision_id, 'fleet', snoozed_until=until, work=True)

    def decide_handoff(self, suggestion_id, choice, feedback, decision_id, request_id):
        """Apply an answer only while this exact handoff still owns the card. Owner input wins, atomically."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            latest = handoff_latest(db, suggestion_id)  # a check-in the owner asked for meanwhile leaves it theirs to settle
            # Handed off, or taken on and waiting for the to-do's result (handoff_result_wait): their Done closes it
            if not latest or latest['source'] != 'fleet' or latest['id'] not in ('fleet-handoff-wait-' + request_id, 'fleet-handoff-result-' + request_id):
                return {'skipped': True, 'reason': 'newer_card_choice'}
            return self._decide(db, suggestion_id, choice, feedback, decision_id, 'fleet')

    def handoff_result_wait(self, suggestion_id, name, request_id):
        """A teammate's Machine took on a handoff (accepted, adjusted) whose to-do has a done when (outcomes.py): taking it on
        isn't the result, so the to-do waits for that under Waiting on others instead of closing, while this handoff still
        owns it. Their Done, or a signal with the result (looks_handled), closes it. True when it waits."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row or not row['done_when'] or row['status'] in todo_states.CLOSED:
                return False
            latest = handoff_latest(db, suggestion_id)
            if not latest or latest['source'] != 'fleet' or latest['id'] not in ('fleet-handoff-wait-' + request_id, 'fleet-handoff-result-' + request_id):
                return False
            if latest['id'] == 'fleet-handoff-result-' + request_id:
                return True  # waiting already (an adjusted answer after accepted)
            # The wait's line is the fleet's, so this handoff still owns the to-do for their Done (decide_handoff)
            outcomes.wait_for_result(db, row, name, now(), 'fleet-handoff-result-' + request_id, 'fleet')
            return True

    def handoff_back(self, suggestion_id, decision_id, request_id, handed_at):
        """A teammate declined a handoff: the card comes back to Ready. From Later while this handoff still owns the card,
        or reopened when the owner's own last choice was to close it after handing it off (it was with them then).
        Any other later choice of the owner's wins."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                return {'skipped': True, 'reason': 'already_back'}
            latest = db.execute('SELECT id,source,choice,created_at FROM decisions WHERE suggestion_id=? ORDER BY rowid DESC LIMIT 1', (suggestion_id,)).fetchone()
            card = db.execute('SELECT status FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not latest or not card:
                return {'skipped': True, 'reason': 'no_card'}
            own = handoff_latest(db, suggestion_id)  # waiting again after a check-in nudge went out: still this handoff's
            if card['status'] == 'snoozed' and own and own['source'] == 'fleet' and own['id'] == 'fleet-handoff-wait-' + request_id:
                return self._decide(db, suggestion_id, 'accept', '', decision_id, 'fleet')
            if card['status'] in todo_states.OPEN and own and own['source'] == 'fleet' and own['id'] == 'fleet-handoff-result-' + request_id:
                return outcomes.result_given_back(db, suggestion_id, decision_id, now())
            try:
                after = dt.datetime.fromisoformat(latest['created_at']) >= dt.datetime.fromisoformat(str(handed_at))
            except (TypeError, ValueError):
                after = False
            taken = db.execute('SELECT 1 FROM decisions WHERE id=?', ('fleet-handoff-' + request_id,)).fetchone()  # they took it on, it closed
            if card['status'] == 'completed' and latest['choice'] == 'complete' and latest['source'] in ('dashboard', 'telegram') and after and not taken:
                return self._decide(db, suggestion_id, 'reopen', '', decision_id, 'fleet')
            # they had taken it on (it closed with their answer), then said Not mine: back to the owner, while nothing newer came
            if card['status'] == 'completed' and latest['source'] == 'fleet' and latest['id'] == 'fleet-handoff-' + request_id:
                return self._decide(db, suggestion_id, 'reopen', '', decision_id, 'fleet')
            return {'skipped': True, 'reason': 'newer_card_choice'}

    def handoff_mine_card(self, suggestion_id):
        """Do it myself on a handoff that came back: the to-do is the owner's own now. Its prepared result no longer
        waits on the teammate (out of Waiting on others), the handoff step and the text about it go, and its title is its
        own (own_title), so it reads and acts as the owner's own to-do. The handoff's note stays (annotate_requests)."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT status,outcome,next_action,title,title_source FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row or row['status'] != 'prepared':
                return False
            title = own_title(db, suggestion_id, row['title']) if row['title_source'] != 'user' else None
            if title and title != row['title']:
                db.execute('UPDATE suggestions SET title=? WHERE id=?', (title, suggestion_id))
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
            try:
                outcome = json.loads(row['outcome'] or 'null')
            except (TypeError, ValueError):
                outcome = None
            waiting = isinstance(outcome, dict) and outcome.get('state') == 'waiting'
            try:
                current = json.loads(row['next_action'] or 'null')
            except (TypeError, ValueError):
                current = None
            kept = [a for a in next_actions.actions(current) if a.get('kind') != 'handoff'] if current else []
            dropped = bool(current) and len(kept) != len(next_actions.actions(current))
            if not waiting and not dropped:
                return bool(title and title != row['title'])
            action = (current if not dropped else {**current, 'actions': kept} if current.get('kind') == 'menu' and len(kept) > 1
                      else kept[0] if kept else None)
            # The prepared text described the handoff ("Prepared a short handoff to Sam"): it goes. With a draft of its
            # own left, that draft is still ready for the owner; else it is the owner's own step again, under Needs you,
            # with Mark done leading (owner_step) and nothing prepared to read.
            db.execute("UPDATE suggestions SET body='',outcome=?,next_action=?,owner_step=CASE WHEN ? THEN owner_step ELSE 1 END WHERE id=?",
                       (row['outcome'] if action and not waiting else None, encoded(action) if action else None,
                        1 if action else 0, suggestion_id))
            todo_moves.transition(db, suggestion_id, todo_states.PREPARED if action else todo_states.PENDING, 'handoff_mine')
            return True

    def _decide(self, db, suggestion_id, choice, feedback, decision_id, source, snooze_hours=24, snoozed_until=None, snooze_option=None, verified_terminal_job=None, work=False, completed_from=None):
        # The caller owns one IMMEDIATE transaction, including any prompt validation.
        if choice not in ['accept', 'reject', 'snooze', 'other', 'complete', 'reopen', 'undo', 'retry', 'not_done'] or not decision_id:
            raise ValueError('Invalid decision')
        # fleet: a declined handoff (handoff_back), never a request; a task app: the owner reopened their own task there,
        # only for a to-do that closed because it was done there (follow_tasks)
        if choice == 'reopen' and source not in ('dashboard', 'fleet', *task_sync.SERVICES):
            raise OwnerError('Reopen is available only through the owner dashboard')
        if choice == 'other' and not feedback.strip():
            raise OwnerError('Change requires written instructions')
        if db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
            current = db.execute('SELECT status,snoozed_until FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()
            return {'duplicate': True, **dict(current)}
        row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        proposals.keep(db, suggestion_id)  # what a decision is about is always in the log
        if not row:
            raise ValueError('Unknown suggestion')
        if source in ('telegram', 'dashboard') and row['early']:
            db.execute('UPDATE suggestions SET early=0 WHERE id=?', (suggestion_id,))  # the owner's own decision from here on
            if choice == 'accept':  # Do it on one still waiting to be prepared ahead: its queued run is the owner's tap now,
                # so the ahead pacing no longer holds it (preparation_step) and its run has the tap's approval (action_basis)
                db.execute("UPDATE preparations SET decision_id=? WHERE suggestion_id=? AND status='queued'", (decision_id, suggestion_id))
        if choice == 'reject' and row['status'] in todo_states.OPEN and owner_reports_handled(feedback):
            # "Not needed — I already did it" is a finished task, not a bad suggestion.
            choice = 'complete'
        if choice in ('undo', 'reopen') and row['done_report']:
            db.execute('UPDATE suggestions SET done_report=NULL WHERE id=?', (suggestion_id,))  # back in the list: nothing to report
        if choice == 'undo':
            error = _undo_error(db, row)
            if error:
                # Older running bridges throw validation errors into the
                # ordered Telegram ingress queue, blocking later clicks.
                # A stale owner callback is a no-op, not a new decision.
                if source == 'telegram':
                    return {'status': row['status'], 'duplicate': True, 'skipped': True, 'reason': 'stale_undo'}
                raise error
            restored = row['closed_from'] or 'pending'
            decision_rows.write(db, decision_id,suggestion_id,choice,feedback[:decision_rows.SAID_MAX],source,now(), who=decision_rows.AS_NAMED)
            previous=json.loads(row['closed_state'] or '{}')
            db.execute('UPDATE suggestions SET snoozed_until=?,resume_status=?,undo_until=NULL,feedback_until=NULL WHERE id=?',
                       (previous.get('snoozed_until'),previous.get('resume_status'),suggestion_id))
            db.execute('UPDATE suggestions SET expires_at=NULL,expired_at=NULL WHERE id=? AND expired_at IS NOT NULL',(suggestion_id,))  # theirs now: it stays
            if str(row['closed_decision_id']).startswith(('handled:','looks-done:')):
                # It closed because it looked done: Undo says it isn't, like Not done, so it is a normal to-do again
                previous_state=outcome_state(dict(row))
                if restored=='prepared' and previous_state=='already_done':
                    restored='pending'
                db.execute("UPDATE suggestions SET handled_hint=NULL,outcome=CASE WHEN ?='pending' AND ?='already_done' THEN NULL ELSE outcome END WHERE id=?",
                           (restored,previous_state or '',suggestion_id))
            todo_moves.transition(db, suggestion_id, restored, 'undo')
            action_outcomes.drop_done_elsewhere(db, suggestion_id)  # what was linked to its Mark done goes with it
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL',(suggestion_id,))
            prior=previous.get('preparation') or {}
            if restored in todo_states.PREPARING and prior.get('status') == 'blocked' and db.execute(
                    "UPDATE preparations SET status='blocked' WHERE suggestion_id=? AND job_id=? AND status='cancelled'",
                    (suggestion_id,prior.get('job_id'))).rowcount:
                pass  # back exactly as it was, waiting on the owner: Try again restarts it, Undo doesn't
            elif restored in todo_states.PREPARING:
                if prior.get('status') == 'queued':
                    # Resume custody of the same job, not another still-running
                    # preparation canceled only by the reversible owner close.
                    db.execute("UPDATE preparations SET status=? WHERE suggestion_id=? AND job_id=? AND status='cancelled'",
                               (prior['status'],suggestion_id,prior.get('job_id')))
                self.queue_preparation(db,suggestion_id,decision_id,resume_action=True)
            db.execute("UPDATE deliveries SET status='sent',reminder=0 WHERE suggestion_id=? AND status='cancelled' AND message_id IS NOT NULL",(suggestion_id,))
            # Restore a canceled original notification only if no card was ever sent.
            db.execute("UPDATE deliveries SET status='queued',reminder=? WHERE suggestion_id=? AND status='cancelled' AND message_id IS NULL",
                       (int(restored != 'pending'),suggestion_id))
            return {'status':restored,'undone':True}
        if choice == 'not_done':
            return self._not_done(db, row, feedback, decision_id, source)
        if choice == 'retry':
            job=db.execute('SELECT status,error,job_id,decision_id FROM preparations WHERE suggestion_id=?',(suggestion_id,)).fetchone()
            ahead=row['status']=='pending' and job and job['status']=='blocked'  # a prepared-ahead run stuck on a blocker (settle_ahead)
            if row['status'] not in todo_states.PREPARING and not ahead or not job or job['status']!='blocked':
                if row['status'] in todo_states.TAKEN_ON and job and job['status'] in ('queued','starting','running','done'):
                    # Already carrying on (its sign-in was seen, another device or a second tap was first) or done:
                    # this tap from a card drawn before that asks for what is already happening, so nothing to do.
                    return {'status':row['status'],'already':'done' if job['status']=='done' else 'running'}
                # Closed, snoozed or never started meanwhile: a stale tap, not an error (and never one in the ordered
                # Telegram ingress queue). The card redraws as it is now.
                return {'status':row['status'],'duplicate':True,'skipped':True,'reason':'stale_retry','already':'closed'}
            decision_rows.write(db, decision_id,suggestion_id,choice,feedback[:decision_rows.SAID_MAX],source,now(), who=decision_rows.AS_NAMED)
            if ahead:  # Try again accepts it first: a run works only on an accepted to-do (preparation_state.tool_intent)
                db.execute('UPDATE suggestions SET undo_until=NULL WHERE id=?',(suggestion_id,))
                todo_moves.transition(db, suggestion_id, todo_states.ACCEPTED, 'retry')
            # The owner's own Try again runs, but brings no new automatic retries: those wait for something new
            self.queue_preparation(db,suggestion_id,job['decision_id'] if job['decision_id'].startswith((action_basis.SNOOZE_RECHECK, 'ai-answer:')) else decision_id,
                                   resume_action=True,keep_retries=source in action_basis.TAPS)
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL',(suggestion_id,))
            return {'status':'accepted' if ahead else row['status'],'retrying':True}
        if row['status'] == 'completed':
            if choice == 'complete':
                return {'status': 'completed', 'duplicate': True}
            if choice != 'reopen':
                raise OwnerError('This item is already done')
        if choice == 'reopen':
            if row['status'] != 'completed':
                if row['completed_from'] and row['status'] == row['completed_from']:
                    return {'status': row['status'], 'duplicate': True}
                raise OwnerError('Only a completed item can be reopened')
            restored = (row['closed_from'] if row['completed_from'] == 'inbox' else row['completed_from']) or 'accepted'
            if restored == todo_states.SNOOZED and row['completed_from'] == 'inbox':
                restored = json.loads(row['closed_state'] or '{}').get('resume_status') or todo_states.PENDING
            if restored not in todo_states.OPEN_NOT_SNOOZED:
                restored = 'accepted'
            decision_rows.write(db, decision_id,suggestion_id,choice,feedback[:decision_rows.SAID_MAX],source,now(), who=decision_rows.AS_NAMED)
            db.execute('UPDATE suggestions SET completed_from=?,snoozed_until=NULL,resume_status=NULL,feedback_until=NULL,feedback_request_id=NULL,undo_until=NULL WHERE id=?',
                       (restored,suggestion_id))
            db.execute('UPDATE suggestions SET expires_at=NULL,expired_at=NULL WHERE id=? AND expired_at IS NOT NULL',(suggestion_id,))
            if str(row['closed_decision_id']).startswith(('handled:','looks-done:')):  # it closed as looking done: it isn't
                if restored=='prepared' and outcome_state(dict(row))=='already_done':
                    restored='pending'
                    db.execute("UPDATE suggestions SET completed_from='pending',outcome=NULL WHERE id=?",(suggestion_id,))
                db.execute('UPDATE suggestions SET handled_hint=NULL WHERE id=?',(suggestion_id,))
            todo_moves.transition(db, suggestion_id, restored, 'reopen')
            action_outcomes.drop_done_elsewhere(db, suggestion_id)  # what was linked to its Mark done goes with it
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
            if restored in todo_states.PREPARING:
                self.queue_preparation(db,suggestion_id,decision_id,resume_action=True)
            # Reopen edits the existing card; it never sends another notification.
            return {'status':restored, 'note':'Back in Outstanding. Telegram will update too.'}
        # The owner may already have handled it without asking for preparation.
        if choice == 'complete' and row['status'] not in todo_states.OPEN:
            raise OwnerError('Mark done only an open item')
        status = {'accept': 'accepted', 'reject': 'rejected', 'snooze': 'snoozed', 'other': 'instructions', 'complete': 'completed'}[choice]
        row, waits = reply_waits.decide(self, db, row, choice, None if snoozed_until else snooze_option, decision_id, feedback, source)
        if waits: return waits
        until = snooze_time(snooze_option, snoozed_until, snooze_hours, work) if choice == 'snooze' else None
        resume = row['resume_status'] if row['status'] == 'snoozed' else row['status']
        if resume not in todo_states.OPEN_NOT_SNOOZED:
            resume = 'pending'
        unsnoozed = choice == 'accept' and row['status'] == 'snoozed'
        if unsnoozed:
            status = resume
        # A note while the to-do waits on a question answers it: the question is kept beside the answer (decision_asks),
        # so the chat shows it as its own line and the run reads it as its question, never glued into the owner's words.
        asked = waiting_questions(db, row) if choice == 'other' else []
        decision_rows.write(db, decision_id, suggestion_id, choice, feedback[:decision_rows.SAID_MAX], source, now(), who=decision_rows.AS_NAMED, until=until)
        if asked:
            db.execute('INSERT OR IGNORE INTO decision_asks(decision_id,suggestion_id,questions,created_at) VALUES(?,?,?,?)',
                       (decision_id, suggestion_id, encoded(asked), now()))
        if choice == 'complete':
            db.execute('UPDATE suggestions SET completed_from=? WHERE id=?', (completed_from or resume,suggestion_id))
            done_tally.seed(db)  # the daily celebration's seed, made at the first done (the status only reads it)
        if choice in ('complete','reject'):
            prior_job=db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=?',(suggestion_id,)).fetchone()
            db.execute('UPDATE suggestions SET closed_from=?,closed_decision_id=?,undo_until=?,closed_state=? WHERE id=?',
                       (row['status'],decision_id,(dt.datetime.fromisoformat(now())+dt.timedelta(minutes=5)).isoformat(),
                        encoded({**{k:row[k] for k in ('snoozed_until','resume_status')},'preparation':dict(prior_job) if prior_job else None}),suggestion_id))
        else:
            db.execute('UPDATE suggestions SET undo_until=NULL WHERE id=?',(suggestion_id,))
        db.execute('UPDATE suggestions SET snoozed_until=?,resume_status=?,feedback_until=NULL WHERE id=?', (until, resume if choice == 'snooze' else None, suggestion_id))
        todo_moves.transition(db, suggestion_id, status, choice)
        db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','blocked')",(now(),suggestion_id))
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
        cluster = db.execute("SELECT id FROM skill_clusters WHERE suggestion_id=? AND status IN ('pending','declined','failed')", (suggestion_id,)).fetchone()
        if cluster and choice in ('accept', 'reject', 'complete') and not (choice == 'accept' and row['status'] == 'snoozed'):  # Unsnooze isn't Create skill
            db.execute('UPDATE skill_clusters SET status=?,updated_at=? WHERE id=?', ('accepting' if choice == 'accept' else 'declined', now(), cluster['id']))
            if choice == 'accept':
                db.execute("UPDATE suggestions SET completed_from='pending' WHERE id=?", (suggestion_id,))
                todo_moves.transition(db, suggestion_id, todo_states.COMPLETED, 'skill_made')
                return {'status': 'completed', 'snoozed_until': None, 'note': 'Moving those notes into the skill.'}
        if status in todo_states.PREPARING:
            if choice == 'other' and (into := steering.takes(db, self.config, suggestion_id, decision_id, source, row['early'])):
                steering.goes_in(db, into, decision_id, suggestion_id, now())
                return {'status': status, 'snoozed_until': until, 'steered': True}
            if choice == 'other':
                db.execute("UPDATE preparations SET status='cancelled' WHERE suggestion_id=?",(suggestion_id,))
            check = unsnoozed and outcomes._outcome(row).get('recheck')
            self.queue_preparation(db,suggestion_id,recheck_decision(db,suggestion_id) if check else decision_id,
                                   resume_action=unsnoozed and not check)
        elif status in todo_states.CLOSED_OR_SNOOZED:
            # Stop unfinished work; a finished preparation stays recorded as done. Its confirmed step waits, paused.
            db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status!='done'",(now(),suggestion_id))
            pause_idle_steps(db,suggestion_id)
        if choice in ['reject','complete']:
            db.execute("UPDATE deliveries SET status='cancelled',reminder=0 WHERE suggestion_id=? AND status='queued'",(suggestion_id,))
        return {'status': status, 'snoozed_until': until, **({'unsnoozed': True} if unsnoozed else {}),
                'note': 'Preference saved. Acceptance does not execute or authorize an unspecified external action.'}

    @staticmethod
    def move_moment(db, suggestion_id, at):
        """A to-do whose moment moved (its meeting was rescheduled or canceled) now closes by itself at `at`."""
        db.execute('UPDATE suggestions SET expires_at=? WHERE id=? AND expired_at IS NULL', (at, suggestion_id))

    def expire_passed(self, undo_hours=24):
        """To-dos whose whole point was a moment that has passed (a confirmation or reminder before a meeting: the review's
        expires_at) close by themselves: Done, "No longer needed", with Undo for a day. Not while a send of theirs is
        under way or waits for its time, nor when its meeting moved to later (outcomes.moment_moved). Returns the closed ids."""
        stamp, closed = now(), []
        with self.connect() as db:
            due = ("expires_at IS NOT NULL AND expires_at<=? AND expired_at IS NULL "
                   f"AND status IN {todo_states.sql(todo_states.OPEN)}")
            ids = [r[0] for r in db.execute('SELECT id FROM suggestions WHERE ' + due, (stamp,))]
            if not ids:
                return closed
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute('SELECT * FROM suggestions WHERE id IN (SELECT value FROM json_each(?)) AND ' + due,
                              (encoded(ids), stamp)).fetchall()
            for row in rows:
                sid = row['id']
                if send_later.approved(db, sid) or outcomes.moment_moved(db, row, stamp):
                    continue  # a send the owner approved, also for later, goes first
                decision_id = 'expired:' + uuid.uuid4().hex
                close_by_itself(db, row, decision_id, 'No longer needed: its moment passed.', 'expiry', stamp, undo_hours, lapsed=True)
                action_outcomes.closed(db, sid, decision_id, 'not_needed', 'rule:moment_passed', 'likely', at=stamp)  # the moment a review set
                closed.append(sid)
        return closed

    def close_taken_intercom(self, undo_hours=24):
        """Open to-dos made only from Intercom conversations that a teammate has since been assigned close by themselves: Done,
        "{name} took it in Intercom", with Undo for a day. Once per teammate: after an Undo it stays. Not while a send of
        theirs is under way. Returns the closed ids."""
        stamp, closed = now(), []
        with self.connect() as db:
            if not db.execute("SELECT 1 FROM events WHERE kind='intercom.conversation' LIMIT 1").fetchone():
                return closed  # no Intercom here: no write lock taken
            owners = {}
            ids = [row['id'] for row in db.execute(
                f"SELECT s.id,s.event_ids FROM suggestions s WHERE s.status IN {todo_states.sql(todo_states.OPEN)} "
                "AND EXISTS(SELECT 1 FROM json_each(s.event_ids) j JOIN events e ON e.id=j.value WHERE e.kind='intercom.conversation')").fetchall()
                   if self.intercom_taken_decision(db, row, owners)]
            if not ids:
                return closed
            db.execute('BEGIN IMMEDIATE')
            owners = {}
            rows = db.execute(f"SELECT * FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN)} "
                              "AND id IN (SELECT value FROM json_each(?))", (encoded(ids),)).fetchall()
            for row in rows:
                sid = row['id']
                match = self.intercom_taken_decision(db, row, owners)
                if not match:
                    continue
                decision_id, why, events = match
                if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (sid,)).fetchone():
                    continue  # a send on its way settles first
                close_by_itself(db, row, decision_id, why, 'intercom', stamp, undo_hours)
                action_outcomes.closed(db, sid, decision_id, 'taken', 'rule:intercom_assigned', 'proven', [e['id'] for e in events], at=stamp)
                closed.append(sid)
        return closed

    def intercom_taken_decision(self, db, row, owners):
        events = self.intercom_only(db, row)
        taken = [a for a in self.intercom_assignments(db, events, owners).values() if isinstance(a, tuple)] if events else []
        if not taken or len(taken) != len(events):
            return None
        admins = sorted(json.loads(e['metadata']).get('admin_assignee_id') or '' for e in events)
        identity = f"{row['id']}:{sorted(set(t[1] for t in taken))}:{admins}"
        decision_id = 'intercom-taken:' + hashlib.sha256(identity.encode()).hexdigest()[:32]
        if not db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
            return decision_id, taken[0][1], events  # an Undo for this assignment stands

    def intercom_only(self, db, row):
        """The Intercom conversations a to-do was made from, when they are all its evidence (other evidence, a mail or the
        owner's own words, is theirs to judge): [event rows], else []."""
        ids = json.loads(row['event_ids'] or '[]')
        events = db.execute('SELECT id,account_id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids)),)).fetchall() if ids else []
        return events if events and all(e['kind'] == 'intercom.conversation' for e in events) else []

    def close_done_notion(self, undo_hours=24):
        """Open to-dos made only from Notion tasks assigned to the owner (connectors/notion.py notion.task) that Notion
        now shows done close by themselves: Done, "Done in Notion", with Undo for a day. Once per task version: after an
        Undo it stays open until the task changes again. Not while a send of it is under way. Returns the closed ids."""
        stamp, found = now(), []
        with self.connect() as db:
            # from the open to-dos, never all messages: this asks every few minutes, also where Notion was never connected
            rows = db.execute(f"SELECT s.* FROM suggestions s WHERE s.status IN {todo_states.sql(todo_states.OPEN)} "
                              "AND EXISTS(SELECT 1 FROM json_each(s.event_ids) j JOIN events e ON e.id=j.value WHERE e.kind='notion.task')").fetchall()
            for row in rows:
                events = db.execute('SELECT e.id,e.kind,e.version,e.metadata FROM events e JOIN json_each(?) j ON j.value=e.id',
                                    (row['event_ids'],)).fetchall()
                if not events or any(e['kind'] != 'notion.task' or json.loads(e['metadata'] or '{}').get('done') is not True for e in events):
                    continue
                decision_id = 'notion-done:' + hashlib.sha256(f"{row['id']}:{sorted((e['id'], e['version']) for e in events)}".encode()).hexdigest()[:32]
                found.append((row['id'], decision_id))
        closed = []
        if not found:
            return closed
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for sid, decision_id in found:
                row = db.execute(f"SELECT * FROM suggestions WHERE id=? AND status IN {todo_states.sql(todo_states.OPEN)}", (sid,)).fetchone()
                if not row or db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                    continue  # closed already, or closed for this before and the owner took it back
                if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (sid,)).fetchone():
                    continue  # a send on its way settles first
                close_by_itself(db, row, decision_id, '', 'notion', stamp, undo_hours)
                action_outcomes.closed(db, sid, decision_id, 'done', 'rule:notion_done', 'proven', json.loads(row['event_ids'] or '[]'), at=stamp)
                db.execute('UPDATE suggestions SET early=0 WHERE id=?', (sid,))
                closed.append(sid)
        if closed:
            LOG.info('notion done closed=%s', len(closed))
        return closed

    def close_done_linear(self, undo_hours=24):
        """Open to-dos made only from Linear (connectors/linear.py) whose every issue Linear now shows done (its latest
        linear.issue event: a state of type completed or canceled) close by themselves: Done, "Done in Linear", with Undo
        for a day. Once per issue version: after an Undo it stays open until the issue changes again. Not while a change of
        it is under way. Returns the closed ids."""
        stamp, found = now(), []
        with self.connect() as db:
            rows = db.execute(f"SELECT s.* FROM suggestions s WHERE s.status IN {todo_states.sql(todo_states.OPEN)} "
                              "AND EXISTS(SELECT 1 FROM json_each(s.event_ids) j JOIN events e ON e.id=j.value WHERE e.kind LIKE 'linear.%')").fetchall()
            newest = {}  # (account, issue id) -> its latest linear.issue event, of the Linear accounts these to-dos came from
            accounts = {e[0] for row in rows for e in db.execute("SELECT e.account_id FROM json_each(?) j CROSS JOIN events e ON e.id=j.value "
                                                                 "WHERE e.kind LIKE 'linear.%'", (row['event_ids'],))}
            for e in db.execute("SELECT id,version,account_id,metadata FROM events WHERE kind='linear.issue' AND account_id IN "
                                '(SELECT value FROM json_each(?)) ORDER BY occurred_at,rowid', (json.dumps(sorted(accounts)),)) if accounts else ():
                newest[(e['account_id'], json.loads(e['metadata'] or '{}').get('issue_id'))] = e
            for row in rows:
                events = db.execute('SELECT e.kind,e.account_id,e.metadata FROM events e JOIN json_each(?) j ON j.value=e.id', (row['event_ids'],)).fetchall()
                issues = {(e['account_id'], json.loads(e['metadata'] or '{}').get('issue_id')) for e in events}
                if not events or any(not e['kind'].startswith('linear.') for e in events) or any(not i[1] for i in issues):
                    continue
                latest = [newest.get(i) for i in issues]
                if any(not e or json.loads(e['metadata'] or '{}').get('done') is not True for e in latest):
                    continue
                decision_id = 'linear-done:' + hashlib.sha256(f"{row['id']}:{sorted((e['id'], e['version']) for e in latest)}".encode()).hexdigest()[:32]
                found.append((row['id'], decision_id, [e['id'] for e in latest]))
        closed = []
        if not found:
            return closed
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for sid, decision_id, shown in found:
                row = db.execute(f"SELECT * FROM suggestions WHERE id=? AND status IN {todo_states.sql(todo_states.OPEN)}", (sid,)).fetchone()
                if not row or db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                    continue  # closed already, or closed for this before and the owner took it back
                if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (sid,)).fetchone():
                    continue  # a change on its way settles first
                close_by_itself(db, row, decision_id, '', 'linear', stamp, undo_hours)
                action_outcomes.closed(db, sid, decision_id, 'done', 'rule:linear_done', 'proven', shown, at=stamp)  # the issue versions that show it
                db.execute('UPDATE suggestions SET early=0 WHERE id=?', (sid,))
                closed.append(sid)
        if closed:
            LOG.info('linear done closed=%s', len(closed))
        return closed

    def follow_tasks(self, service='todoist', undo_hours=24, accounts=None):
        """To-dos tied to a task in a task app (machine/todos/task_sync.py) follow what the owner did there, once per change of the
        task: done there closes the to-do ("Done in Todoist", Undo for a day; not while a send of it is under way);
        reopened there, or a repeating one closed that way and due again, reopens it; a new title or due date there is
        the to-do's (their edit wins; the review's title waits behind it). A repeating task's date moving on is only a
        new due date: only its count of times done going up says it was done (a reschedule moves the date the same way),
        and going down (done undone there) reopens it. A to-do The Machine closed there (task_sync.to_push) counts as
        closed there. A copy it closed because its to-do left For you (to_push 'away:', an older version) closes nothing here.
        A task moved to a later day there snoozes its to-do until then (at the "Snoozes land at" time for a day alone);
        moved to today or before, a snoozed one comes back. Not a repeating one: its date moving is only a new due
        date. The date The Machine itself wrote on a copy ('park', 'back': task_sync.wrote_due) is never taken as a move,
        nor its earlier date read just before it wrote a new one there (task_sync.stale), a snooze to the time it is snoozed until
        already records no decision, and a to-do with an approved Send later (send_later.waiting) is never moved by a task's date.
        A task deleted there ends the tie: a copy The Machine made closes its open to-do as Not needed ("Deleted in
        Todoist", Undo for a day); the owner's own task leaves its to-do as it is. accounts: only these connected
        accounts' ties (a disconnected one's wait). Returns the counts."""
        stamp, out, moves = now(), dict.fromkeys(('closed', 'reopened', 'edited', 'unlinked', 'moved'), 0), []
        today = dt.datetime.fromisoformat(stamp).astimezone(local_tz()).date().isoformat()
        select = ('SELECT l.rowid AS link_row, l.*,e.id AS event_id,e.version AS event_version,e.title AS task_title,'
                  'e.metadata AS task_meta,e.deleted AS task_gone,e.occurred_at AS task_at,s.status AS card_status,'
                  's.closed_decision_id AS card_close FROM task_links l LEFT JOIN events e ON e.account_id=l.account_id '
                  'AND e.source_id=?||l.external_id AND e.kind=? LEFT JOIN suggestions s ON s.id=l.suggestion_id '
                  'WHERE l.service=? AND l.unlinked_at IS NULL')
        params = (task_sync.SOURCE, task_sync.kind_of(service), service)
        with self.connect() as db:
            read, read_params = select, params
            if accounts is not None:
                read += ' AND l.account_id IN (SELECT value FROM json_each(?))'
                read_params += (json.dumps(sorted(accounts)),)
            pending = []
            for link in db.execute(read, read_params):
                if link['task_gone'] or link['card_status'] is None or (link['event_id'] is None and link['origin'] != 'machine'):
                    pending.append(link['link_row'])
                    continue
                if link['event_id'] is None:
                    continue
                meta = json.loads(link['task_meta'] or '{}')
                if meta.get('legacy_unverified'):
                    continue
                due_again = task_due_again(meta, today)
                if task_sync.version_of(link['task_title'], meta) != link['remote_version'] or (
                        due_again and link['card_status'] == todo_states.COMPLETED and (
                            str(link['card_close']).startswith('task-done:') or
                            task_sync.pushed_of(link)[0] == 'close:' + str(link['card_close']))):
                    pending.append(link['link_row'])
            if not pending:
                return out
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute(select + ' AND l.rowid IN (SELECT value FROM json_each(?))', (*params, json.dumps(pending))).fetchall()
            for link in rows:
                if accounts is not None and link['account_id'] not in accounts:
                    continue
                key = (service, link['account_id'], link['external_id'])
                card = db.execute('SELECT * FROM suggestions WHERE id=?', (link['suggestion_id'],)).fetchone()
                if card and link['event_id'] is None and link['origin'] == 'machine':
                    continue  # a copy on its way there, or not read back yet
                if not card or link['event_id'] is None or link['task_gone']:
                    if card and link['task_gone'] and link['origin'] == 'machine' and card['status'] in todo_states.OPEN                             and not db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (card['id'],)).fetchone():
                        decision_id = 'task-deleted:' + hashlib.sha256(f"{card['id']}:{link['event_id']}".encode()).hexdigest()[:32]
                        if not db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                            close_by_itself(db, card, decision_id, '', service, stamp, undo_hours, lapsed=True)  # Not needed, with Undo
                            out['closed'] += 1
                    task_sync.unlink(db, *key, at=stamp)  # the owner's own task is never deleted from here
                    out['unlinked'] += 1
                    continue
                meta = json.loads(link['task_meta'] or '{}')
                if meta.get('legacy_unverified'):
                    continue  # no task-app decision until TickTick has confirmed this legacy reading
                version = task_sync.version_of(link['task_title'], meta)
                fields = task_sync.changed(link['remote_version'], version)
                pushed, pushed_at = task_sync.pushed_of(link)
                day, at = task_sync.due_moment(meta)
                due_again = task_due_again(meta, today)
                # closed there by the owner, or by The Machine for a to-do closed here (a change there before that isn't an answer to it)
                closed_there = card['status'] == todo_states.COMPLETED and (
                    str(card['closed_decision_id']).startswith('task-done:')
                    or pushed == 'close:' + str(card['closed_decision_id']) and (
                        str(link['task_at'] or '') > pushed_at or due_again and (
                            service != 'ticktick' or meta.get('repeat_close_observed_at') == pushed_at)))
                if not fields and not (due_again and closed_there):
                    continue
                before = json.loads(link['remote_version'] or '{}')
                counted = int(meta.get('completions') or 0) - int(before.get('count') or 0) if 'count' in fields and 'count' in before else 0
                sid, mark = card['id'], hashlib.sha256(f"{card['id']}:{link['event_id']}:{link['event_version']}".encode()).hexdigest()[:32]
                reopened = False
                if meta.get('done') and (pushed.startswith(('open:', 'back:')) and str(link['task_at'] or '') <= pushed_at or pushed.startswith('away:')):
                    pass  # The Machine's own close, read back after an Undo here already opened it again there, or while out of For you
                elif (meta.get('done') or counted > 0 and not before.get('done')) and card['status'] in todo_states.OPEN:
                    if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (sid,)).fetchone():
                        continue  # a send on its way settles first: this change is acted on next time
                    decision_id = 'task-done:' + mark
                    if not db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                        close_by_itself(db, card, decision_id, '', service, stamp, undo_hours)
                        action_outcomes.closed(db, sid, decision_id, 'done', f'rule:{service}_done', 'proven', [link['event_id']], at=stamp)
                        db.execute('UPDATE suggestions SET early=0 WHERE id=?', (sid,))
                        out['closed'] += 1
                elif not meta.get('done') and closed_there and ('done' in fields and not meta.get('recurring') or counted < 0 or due_again):
                    self._decide(db, sid, 'reopen', '', 'task-reopen:' + mark, service)
                    reopened = True
                    db.execute('UPDATE suggestions SET due=?,due_at=? WHERE id=?', (day, at, sid))  # a repeating one's next date
                    out['reopened'] += 1
                if (reopened or card['status'] not in todo_states.CLOSED) and link['remote_version']:
                    if 'title' in fields and link['task_title']:
                        try:
                            if rename_in(db, sid, ' '.join(link['task_title'].split())[:200], False, 'task-title:' + mark, service).get('renamed'):
                                out['edited'] += 1
                        except OwnerError as error:
                            LOG.info('task rename skipped suggestion=%s error=%s', sid, type(error).__name__)
                    # never The Machine's own move read back, also its earlier one read just before its last write there
                    moved = fields & {'due', 'due_at'} and not task_sync.wrote_due(link, meta) and not task_sync.stale(link, link['event_version'])
                    if moved and send_later.waiting(db, sid):
                        moved = False  # an approved Send later: its moment stays, whatever the task's date says
                    parked = pushed.startswith(('park:', 'away:'))  # a copy whose date says when its to-do is back
                    if moved and not reopened and not meta.get('recurring') and not meta.get('done'):
                        if day and day > today:  # moved to a later day there: snoozed until then
                            try:
                                until = at or asked_snooze_time(day)
                                if not (card['status'] == todo_states.SNOOZED and task_sync.same_moment(card['snoozed_until'], until)):  # already: no decision
                                    self._decide(db, sid, 'snooze', '', 'task-snooze:' + mark, service, snoozed_until=until)
                                    out['edited'] += 1
                            except OwnerError as error:
                                LOG.info('task snooze skipped suggestion=%s error=%s', sid, type(error).__name__)
                            moved = link['origin'] == 'owner'  # the owner's own task: its date is the to-do's too
                        elif card['status'] == todo_states.SNOOZED:  # moved to today or before: back now (wake_snoozed)
                            db.execute('UPDATE suggestions SET snoozed_until=? WHERE id=?', (stamp, sid))
                            decision_rows.write(db, 'task-back:' + mark, sid, 'update', 'Brought back in ' + task_sync.DISPLAY_NAMES[service], service, stamp,
                                                who=decision_rows.AS_NAMED)
                            out['edited'] += 1
                    if moved and not parked:
                        db.execute('UPDATE suggestions SET due=?,due_at=? WHERE id=?', (day, at, sid))
                        decision_rows.write(db, 'task-due:' + mark, sid, 'update', 'Due date changed in ' + task_sync.DISPLAY_NAMES[service], service, stamp,
                                            who=decision_rows.AS_NAMED)
                        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (sid,))
                        out['edited'] += 1
                    if 'list' in fields and link['origin'] == 'owner' and meta.get('side') in ('work', 'personal'):
                        moves.append((sid, meta['side'], link['task_title'], 'task-list:' + mark))
                task_sync.seen(db, *key, version, list_id=meta.get('project_id') or None, at=stamp)
        for sid, side, title, decision_id in moves:
            # the owner moved their own task to The Machine's Work or Personal list: its to-do goes to that side too
            if self.task_side_move(sid, side, title, decision_id, service):
                out['moved'] += 1
        if any(out.values()):
            LOG.info('tasks followed service=%s %s', service, ' '.join(f'{k}={v}' for k, v in out.items()))
        return out

    def task_side_move(self, sid, side, title, decision_id, service):
        """An owner's task moved to The Machine's Work or Personal list (follow_tasks): its open to-do moves to that side
        (move_card), once per change. Work with several companies, as a New to-do is placed (owner_card_area): the one
        its title names, the one it was in before, the one most recent to-dos are in, else the first. A task app's own
        account says nothing (it holds every area)."""
        accounts = [a for a in getattr(self, 'accounts', None) or [] if a.get('service') not in task_sync.SERVICES]
        with self.connect() as db:
            card = db.execute('SELECT status,account_ids,area FROM suggestions WHERE id=?', (sid,)).fetchone()
            if not card or card['status'] not in todo_states.OPEN:
                return False
            now_in = todo_areas.current(card['account_ids'], accounts, card['area'])
            if now_in is not None and (now_in == todo_areas.PERSONAL) == (side == 'personal'):
                return False  # already on that side
            firms = sorted(todo_areas.companies(accounts), key=str.lower)
            work = [a for a in accounts if todo_areas.area_of_account(a) in firms]
            before = [todo_areas.current(r['accounts_before'], accounts, r['area_before']) for r in db.execute(
                'SELECT accounts_before,area_before FROM card_moves WHERE suggestion_id=? ORDER BY created_at DESC,rowid DESC', (sid,))]
            recent = db.execute('SELECT account_ids,area FROM suggestions ORDER BY created_at DESC LIMIT 500').fetchall() if len(firms) > 1 else []
        picks = [todo_areas.mentioned(title, accounts), *before, todo_areas.most_used([(r['account_ids'], r['area']) for r in recent], work)]
        area = todo_areas.PERSONAL if side == 'personal' else next((x for x in picks if x in firms), firms[0] if firms else todo_areas.WORK)
        try:  # nothing connected on that side: it still moves, pinned there (todo_areas.current)
            self.move_card(sid, area, decision_id=decision_id, source=service, pinned_only=not todo_areas.accounts_in(area, accounts))
        except (OwnerError, ValueError) as error:
            LOG.info('task list move skipped suggestion=%s error=%s', sid, type(error).__name__)
            return False
        return True

    def close_handled_intercom(self, undo_hours=24):
        """Open to-dos made only from Intercom conversations that Intercom shows handled since the to-do was made close by
        themselves: Done, "Closed in Intercom" or "Answered in Intercom" (by whom, when a teammate), with Undo for a day.
        Only for certain (review.intercom_handled): someone on the team closed it, or replied and the customer hasn't
        written since, and a reply is all the to-do asks. Never a note, a snooze, an assignment, a bot or Fin. Once per
        close or reply: after an Undo that one stays, a newer one closes it again. Not while a send of it is under way.
        The first run after an update is the one-time sweep (the sync rereads open to-dos' conversations once). Only
        reads, without a write lock, until one is found. Returns the closed ids."""
        stamp, found, owners = now(), [], {}
        with self.connect() as db:
            if not db.execute("SELECT 1 FROM events WHERE kind='intercom.conversation' LIMIT 1").fetchone():
                return []
            rows = db.execute(f"SELECT s.* FROM suggestions s WHERE s.status IN {todo_states.sql(todo_states.OPEN)} "
                              "AND EXISTS(SELECT 1 FROM json_each(s.event_ids) j JOIN events e ON e.id=j.value WHERE e.kind='intercom.conversation')").fetchall()
            for row in rows:
                events, facts = self.intercom_only(db, row), []
                for e in events:
                    if e['account_id'] not in owners:
                        owners[e['account_id']] = self.intercom_owner(db, e['account_id'])[0]
                    metadata = json.loads(e['metadata'] or '{}')
                    fact = intercom_handled(metadata, dict(row), owners[e['account_id']])
                    if fact and fact[0] == 'answered' and (part := metadata['team_reply'].get('id')):
                        # This exact reply has a meaning-based check for this to-do; sync must not decide again.
                        # The payload opens as it is read: SQL sees only its kind under message protection.
                        if any(json.loads(sent['payload']).get('account_id') == e['account_id'] for sent in db.execute(
                                "SELECT j.payload FROM action_jobs j JOIN decisions d ON d.id IN ('reply-sent:'||j.id,'reply-wait:'||j.id) "
                                "WHERE j.status='sent' AND j.message_id=? AND d.suggestion_id=?",
                                (f"intercom:{metadata.get('conversation_id')}:{part}", row['id']))):
                            fact = None
                    facts.append(fact)
                if not facts or not all(facts):
                    continue
                how = 'closed' if all(f[0] == 'closed' for f in facts) else 'answered'
                names = sorted({f[1] for f in facts})
                decision_id = f'intercom-{how}:' + hashlib.sha256(f"{row['id']}:{sorted((e['id'], f[2]) for e, f in zip(events, facts))}".encode()).hexdigest()[:32]
                found.append((row['id'], decision_id, names[0] if len(names) == 1 else ''))
        closed = []
        if not found:
            return closed
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for sid, decision_id, name in found:
                row = db.execute(f"SELECT * FROM suggestions WHERE id=? AND status IN {todo_states.sql(todo_states.OPEN)}", (sid,)).fetchone()
                if not row or db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                    continue  # closed already, or closed for this before and the owner took it back
                if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (sid,)).fetchone():
                    continue  # a send on its way settles first
                close_by_itself(db, row, decision_id, name, 'intercom', stamp, undo_hours)
                action_outcomes.closed(db, sid, decision_id, 'done', 'rule:intercom_handled', 'proven', [e['id'] for e in self.intercom_only(db, row)], at=stamp)
                db.execute('UPDATE suggestions SET early=0 WHERE id=?', (sid,))
                closed.append(sid)
        if closed:
            LOG.info('intercom handled closed=%s', len(closed))
        return closed

    def intercom_rereads(self, account_id, limit=50):
        """The conversations of open to-dos in an Intercom account synced before handled_facts existed (no customer_at
        yet), newest first: the sync reads them again once (connectors/intercom.py)."""
        with self.connect() as db:
            rows = db.execute("SELECT DISTINCT e.source_id,e.metadata FROM suggestions s JOIN json_each(s.event_ids) j JOIN events e ON e.id=j.value "
                              f"WHERE s.status IN {todo_states.sql(todo_states.OPEN)} AND +e.kind='intercom.conversation' "
                              "AND +e.account_id=? ORDER BY e.occurred_at DESC", (account_id,)).fetchall()
        wanted = []
        for r in rows:
            try:
                fresh = 'customer_at' in json.loads(r['metadata'] or '{}')
            except (ValueError, TypeError):
                fresh = False
            if not fresh and r['source_id'] not in wanted:
                wanted.append(r['source_id'])
        return wanted[:limit]

    def intercom_unnamed(self, account_id, below=None, limit=50):
        """[(event id, conversation id)] of an Intercom account's conversations kept with their contact's id but no name or
        address for them (read before a sign-in could look contacts up, or before the sync did), newest first and below
        this event id: the sync reads each once again, so it names who it's with (connectors/intercom.py)."""
        found = []
        with self.connect() as db:
            for r in db.execute("SELECT id,source_id,metadata FROM events WHERE account_id=? AND kind='intercom.conversation' "
                                'AND deleted=0 AND id<? ORDER BY id DESC', (account_id, below if isinstance(below, int) else 1 << 62)):
                try:
                    m = json.loads(r['metadata'] or '{}')
                except (ValueError, TypeError):
                    continue
                if isinstance(m, dict) and m.get('contact_ids') and not m.get('contact_name') and not m.get('contact_email'):
                    found.append((r['id'], r['source_id']))
                    if len(found) >= limit:
                        break
        return found

    def close_looks_done(self, hours=LOOKS_DONE_HOURS, undo_hours=24):
        """A to-do that has looked done for `hours`, with a record behind it (handled_hint: a later message showed it
        handled, or a teammate's Machine closed theirs), without the owner taking it back closes by itself: Done,
        "Closed by itself: <what showed it>", with Undo for a day. So the list only holds what is really open, also on a
        Machine whose owner never goes through Looks done. A run that only judged it done already (outcome
        already_done, no message behind it) never closes it: it keeps looking done until the owner's Mark done or Not
        done. The day starts when the owner can know of it: at the end of its snooze, and not before the time its first
        notification was planned for when that never went out (none goes for one that looks done). Both could
        close unseen before. Once per sign: after an Undo, Reopen or Not done that same sign never closes it again. Not while
        a send is under way. The first run after an update also closes ones that stood long enough already.
        Returns the closed ids."""
        stamp, closed = now(), []
        cutoff = (dt.datetime.fromisoformat(stamp) - dt.timedelta(hours=hours)).isoformat()
        with self.connect() as db:
            if not db.execute(f"SELECT 1 FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)} AND "
                              + LOOKS_DONE_SQL + ' LIMIT 1').fetchone():
                return closed  # nothing looks done: no write lock taken
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute(f"SELECT * FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)} AND " + LOOKS_DONE_SQL).fetchall()
            for row in rows:
                row = dict(row)
                if not looks_done(row) or not row.get('handled_hint'):
                    continue  # a run's own "already done" is not a record: the owner closes it
                since = looks_done_at(db, row) or ''
                if not since:
                    continue
                try:
                    said = json.loads(row['handled_hint'])
                except ValueError:
                    said = None
                proof = said.get('event_ids') if isinstance(said, dict) else ()
                seen = db.execute('SELECT max(at) FROM todo_moves WHERE suggestion_id=? AND from_status=?', (row['id'], todo_states.SNOOZED)).fetchone()[0] or ''
                if not seen and not db.execute("SELECT 1 FROM deliveries WHERE suggestion_id=? AND "
                                               "(message_id IS NOT NULL OR notification_message_id IS NOT NULL "
                                               "OR last_notified_at IS NOT NULL OR pushed_at IS NOT NULL "
                                               "OR status IN ('sending','uncertain','sent'))", (row['id'],)).fetchone():
                    seen = row['deliver_after'] or ''
                if max(since, seen) > cutoff:
                    continue  # leave time to say Not done
                decision_id = 'looks-done:' + hashlib.sha256(f"{row['id']}:{since}".encode()).hexdigest()[:32]
                if db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                    continue
                # The owner's own word since that sign stands: theirs to close. A Do it or a Change says there is work left
                if db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND created_at>=? AND (choice IN ('reopen','undo','not_done') "
                              "OR choice IN ('accept','other','retry') AND source IN ('dashboard','telegram'))", (row['id'], since)).fetchone():
                    continue
                if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (row['id'],)).fetchone():
                    continue  # a send on its way settles first
                why = ' '.join(str((said.get('reason') if isinstance(said, dict) else '') or first_sentence(row['body']) or '').split())[:200]
                outcomes.close_handled(db, row, decision_id, why or i18n.t('Looks done'), stamp, undo_hours,
                                       proof=('done', 'model:looks_done', 'likely', proof))
                closed.append(row['id'])
        if closed:
            LOG.info('looks done closed=%s', len(closed))
        return closed

    def close_handled(self, suggestion_id, reason, event_ids, undo_hours=24, seen=None, reply_job=None):
        """An open to-do that newer messages show done already (handled_check.py: someone was already asked or told,
        or answered) closes by itself: Done, "Closed by itself: <reason>", with Undo for a day. Once for the same
        messages: after an Undo it stays. Not while a send of its is under way. seen: its newest decision (rowid) when
        the check read it; a decision since (the owner's Mark done and Undo during the turn) stands, and it stays open.
        True when it closed."""
        stamp = now()
        decision_id = ('handled:reply:' + reply_job if reply_job else
                       'handled:' + hashlib.sha256(f"{suggestion_id}:{sorted(int(i) for i in event_ids)}".encode()).hexdigest()[:32])
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute(f"SELECT * FROM suggestions WHERE id=? AND status IN {todo_states.sql(todo_states.OPEN)}",
                             (suggestion_id,)).fetchone()
            if not row or db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                return False
            if seen is not None and db.execute('SELECT 1 FROM decisions WHERE suggestion_id=? AND rowid>?', (suggestion_id, int(seen))).fetchone():
                return False  # decided on since the check read it
            if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')", (suggestion_id,)).fetchone():
                return False  # a send on its way settles first
            reason = no_you(' '.join(str(reason or '').split()))[:200]
            db.execute('UPDATE suggestions SET handled_hint=? WHERE id=?',
                       (encoded({'reason': reason, 'event_ids': list(event_ids), 'at': stamp}), suggestion_id))
            outcomes.close_handled(db, row, decision_id, reason, stamp, undo_hours,
                                   proof=('done', 'model:handled_check', 'likely', event_ids))
        return True

    def mark_looks_handled(self, suggestion_id, reason, event_ids, since=None):
        """An open to-do newer messages show done already, but whose draft the owner is looking at (machine/app/draft_first.py):
        it looks done (Mark done, Not done), it doesn't close. since: not when they decided on it or sent it after that."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not db.execute(f"SELECT 1 FROM suggestions WHERE id=? AND handled_hint IS NULL AND status IN {todo_states.sql(todo_states.OPEN)}",
                              (suggestion_id,)).fetchone():
                return False
            if since and (db.execute('SELECT 1 FROM action_jobs WHERE suggestion_id=? AND created_at>=?', (suggestion_id, since)).fetchone()
                          or db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND source IN ('dashboard','telegram') AND created_at>=?",
                                        (suggestion_id, since)).fetchone()):
                return False
            db.execute('UPDATE suggestions SET handled_hint=? WHERE id=?',
                       (encoded({'reason': no_you(' '.join(str(reason or '').split()))[:200], 'event_ids': list(event_ids), 'at': now()}), suggestion_id))
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
        return True

    def wake_snoozed_todo(self, db, suggestion_id, stamp, incoming=False):
        row = db.execute("SELECT id,resume_status,outcome FROM suggestions WHERE id=? AND status='snoozed' AND NOT EXISTS("
                         "SELECT 1 FROM scheduled_sends w WHERE w.suggestion_id=suggestions.id AND w.state='waiting')",
                         (suggestion_id,)).fetchone()
        if not row:
            return
        status = row['resume_status'] if row['resume_status'] in todo_states.OPEN_NOT_SNOOZED else 'pending'
        db.execute('UPDATE suggestions SET snoozed_until=NULL,resume_status=NULL WHERE id=?', (suggestion_id,))
        todo_moves.transition(db, suggestion_id, status, 'snooze_over')
        if status in todo_states.PREPARING and outcomes._outcome(row).get('recheck'):
            self.queue_preparation(db, suggestion_id, recheck_decision(db, suggestion_id))
            return  # the run's result, not a bare reminder, is the notification
        if status in todo_states.PREPARING and not keeps_preparation(db, suggestion_id):
            self.queue_preparation(db,suggestion_id,action_basis.SNOOZE_RESUMED+stamp,resume_action=True)
        # Exactly one new outbox intent per elapsed snooze. An unknown previous send must be reconciled.
        if incoming:
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
        else:
            db.execute("UPDATE deliveries SET status='queued',reminder=1,needs_edit=1,error=NULL WHERE suggestion_id=? AND "+notify_again.RETURN,(suggestion_id,))

    def wake_snoozed(self):
        stamp = now()
        undos = 'SELECT id FROM suggestions WHERE undo_until<=?'
        snoozes = ("SELECT id FROM suggestions WHERE status='snoozed' AND snoozed_until<=? AND NOT EXISTS("
                   "SELECT 1 FROM scheduled_sends w WHERE w.suggestion_id=suggestions.id AND w.state='waiting')")
        with self.connect() as db:
            undo_ids = [r[0] for r in db.execute(undos, (stamp,))]
            snooze_ids = [r[0] for r in db.execute(snoozes, (stamp,))]
            waiting = [r['id'] for r in waiting_due(db, stamp, include_undated=True)]
            handoffs = [sid for sid, _ in handoffs_due(db)]
            if not (undo_ids or snooze_ids or waiting or handoffs):
                return 0
            db.execute('BEGIN IMMEDIATE')
            for sid in undo_ids:
                if db.execute('UPDATE suggestions SET undo_until=NULL WHERE id=? AND undo_until<=?', (sid, stamp)).rowcount:
                    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (sid,))
            woke = []
            for sid in snooze_ids:
                if db.execute(snoozes + ' AND id=?', (stamp, sid)).fetchone():
                    self.wake_snoozed_todo(db, sid, stamp)
                    woke.append(sid)
            return_waiting(db, dict.fromkeys(waiting + woke))
            rewait_handoffs(db, dict.fromkeys(handoffs + woke + waiting))
            return len(woke)

    def rewait_handoffs(self, db):
        return rewait_handoffs(db)

    def request_feedback(self, suggestion_id, request_id, after_message_id=None, card_message_id=None, managed=False, kind='change'):
        # kind 'dismiss': the next reply is the reason for dismissing, and dismisses the item.
        if kind not in ('change','dismiss'):
            raise ValueError('Unknown reply request')
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT feedback_request_id,feedback_kind,status,feedback_until,feedback_prompt_message_id,feedback_card_message_id FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row:
                raise ValueError('Unknown suggestion')
            if row['status'] in todo_states.CLOSED or (kind=='change' and row['status']=='snoozed'):
                raise ValueError('Change is available only on an outstanding item' if kind=='change' else 'This item is already closed')
            if row['feedback_request_id'] == request_id:
                return {'duplicate': True}
            if (row['feedback_until'] and row['feedback_until']>now() and (row['feedback_prompt_message_id'] or db.execute(
                    "SELECT 1 FROM feedback_prompts WHERE request_id=? AND status NOT IN ('cancelled')",(row['feedback_request_id'],)).fetchone())
                    and str(row['feedback_card_message_id'])==str(card_message_id) and (row['feedback_kind'] or 'change')==kind):
                return {'duplicate':True,'awaiting_feedback':True}  # Reuse an already-open confirmed prompt.
            # One clearly scoped next-reply request, persisted across Gateway restarts.
            db.execute('UPDATE suggestions SET feedback_until=NULL')
            started=now()
            until = (dt.datetime.fromisoformat(started) + dt.timedelta(minutes=10)).isoformat()
            db.execute('UPDATE suggestions SET feedback_until=?,feedback_request_id=?,feedback_requested_at=?,feedback_after_message_id=?,feedback_prompt_message_id=NULL,feedback_card_message_id=?,feedback_kind=? WHERE id=?',
                       (until, request_id, started, str(after_message_id) if after_message_id is not None else None, str(card_message_id) if card_message_id is not None else None, kind, suggestion_id))
            if managed:
                title=db.execute('SELECT title FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()[0]
                db.execute("INSERT OR IGNORE INTO feedback_prompts(request_id,suggestion_id,card_id,title,status,created_at,updated_at,kind) VALUES(?,?,?,?,'queued',?,?,?)",
                    (request_id,suggestion_id,str(card_message_id),title,started,started,kind))
        return {'awaiting_feedback': True}

    def feedback_reply(self, text, message_id, timestamp=None, reply_to_id=None, bot=''):
        """bot: the id of The Machine's own bot (telegram_bot.own), which numbers its messages itself."""
        decision_id = 'telegram-reply:' + (f'{bot}:' if bot else '') + message_id
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            old = db.execute('SELECT suggestion_id FROM decisions WHERE id=?', (decision_id,)).fetchone()
            if old:
                return {'handled': True, 'duplicate': True}
            row = db.execute('SELECT * FROM suggestions WHERE feedback_until>? ORDER BY feedback_until DESC LIMIT 1', (now(),)).fetchone()
            if not row or not text.strip() or text.startswith('/'):
                return {'handled': False}
            # Dispatch may be delayed behind agent work. Only a newer native
            # message can answer this request, never an older queued message.
            boundary=row['feedback_prompt_message_id'] or row['feedback_after_message_id']
            if row['feedback_card_message_id'] and not row['feedback_prompt_message_id']:
                return {'handled': False}  # Prompt send has no confirmed receipt yet.
            if not boundary or not str(message_id).isdigit() or not str(boundary).isdigit() or int(message_id)<=int(boundary):
                return {'handled': False}
            if timestamp is not None:
                received=float(timestamp)
                if received>10**12:received/=1000
                if int(received) < int(dt.datetime.fromisoformat(row['feedback_requested_at']).timestamp()):
                    return {'handled': False}
            if row['feedback_prompt_message_id'] and str(reply_to_id) != str(row['feedback_prompt_message_id']):
                return {'handled': False}  # Only an explicit reply to this Change prompt.
            if not row['feedback_prompt_message_id'] and reply_to_id is not None and str(reply_to_id) != str(row['feedback_card_message_id']):
                return {'handled': False}
            suggestion_id = row['id']
            if text.strip().lower() in ['cancel', 'stop', 'never mind', 'nevermind']:
                db.execute('UPDATE suggestions SET feedback_until=NULL WHERE id=?', (suggestion_id,))
                return {'handled': True, 'cancelled': True}
            if (row['feedback_kind'] or 'change') == 'dismiss':
                # Validate the prompt, save the decision and cancel work atomically.
                # A later owner choice waits for this commit and wins afterwards.
                result = self._decide(db, suggestion_id, 'reject', text, decision_id, 'telegram')
                return {**result, 'handled': True}
            else:
                # Keep selection and feedback commit in the same transaction: an
                # intervening Accept must not turn an unrelated chat into feedback.
                self._decide(db, suggestion_id, 'other', text, decision_id, 'telegram')
                # The existing card is the visible receipt. Do not send a second
                # Preparing card; the finished result queues its own notification.
        return {'status': 'instructions', 'handled': True}

    def bind_feedback_prompt(self, suggestion_id, request_id, message_id):
        with self.connect() as db:
            bind_feedback_prompt(db, suggestion_id, request_id, message_id)

    def _not_done(self, db, row, feedback, decision_id, source):
        return _not_done(db, row, feedback, decision_id, source)

    def hand_back_held(self, suggestion_id, job_id, step):
        """A run's held save its people wrote after (handled_check.held_release: Newer): its draft may be stale, so its
        session carries on with those messages to read (a 'continue' step, as after a doc) instead of the save
        showing. The new run's job id; None when that run isn't the to-do's current one any more. Once per save: the
        new run keeps the retries left (keep_retries), and its own held save lands as it is (handled_check.Release).
        What it reads names people and messages, so it stays sealed with the run (preparation_runs.held_note); the
        decision only says where."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            job = db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
            if not job or job['job_id'] != job_id or job['status'] not in ('starting', 'running'):
                return None
            preparation_state.note_hand_back(db, job_id, step)
            decision_rows.write(db, HANDED_BACK + job_id, suggestion_id, 'continue', 'Newer messages to read before it shows (kept with the run).',
                                'assistant', now(), who=decision_rows.BY_RULE)
            db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE job_id=?", (now(), job_id))
            self.queue_preparation(db, suggestion_id, HANDED_BACK + job_id, keep_retries=True)
            return db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()[0]

    @staticmethod
    def prepare_check(body):
        """What prepare refuses in a to-do's result whatever else holds (not a meeting briefing's): also said to a run
        before its save is held for Slack's reads (handled_check.hold_save), while the run can still fix it."""
        if len(body) > 1000:
            raise OwnerError('Keep the preparation short: at most 1000 characters. Put longer drafts in a local document, not a wall of Telegram text.')

    def prepare(self, suggestion_id, body, job_id=None, next_action=None, outcome=None, note_kind=None, require_note=False, finish_state=None, was_asked=None, title=None, send_now=False, rename=False, held_seq=None, explanation=None, guard=None, done_when=None, done_when_met=False):
        """rename: the owner's own message in this turn asked for `title` (card_actions checks that): it becomes their
        own title, as the dashboard's Rename would, and stays over later generated ones. The result always says which
        title the to-do shows now (title_note when the given one didn't apply), so the reply never claims a rename that
        didn't happen. held_seq: a held save being released (handled_check.held_release): saved only while it is still
        the run's newest hold, checked in the save's own transaction, else HoldSuperseded."""
        if not body.strip():
            raise OwnerError('A concrete local preparation is required')
        if rename and title is None:
            raise ValueError('rename needs title: the name the owner asked for')
        unapplied, asked = None, title
        if title is not None and not rename and title_kept(outcome, finish_state, send_now):
            title = None  # a result that only finishes it keeps the title; the result and status line say how it ended
            unapplied = 'a result that finishes the to-do keeps its title'
        if title is not None:
            title = ' '.join(str(title).split())
            if not title or len(title) > 90:
                raise ValueError('title is the card\'s new short title, under 90 characters, or left out to keep the current one')
        with self.connect() as db:
            briefing = meeting_prep.briefing_todo(db, suggestion_id)
        if briefing:  # its chat's answer or the briefing with the owner's note in it: never a step, a draft or a send (told to the run)
            if next_actions.actions(next_action):
                raise ValueError('A meeting briefing has no steps: save next_actions empty, answer in reply, and say there that a new to-do does it')
            if send_now:
                raise ValueError('Nothing is sent from a meeting briefing: save without send_now')
            if len(body) > meeting_prep.BODY_CHARS:
                raise ValueError(f'Keep the briefing within {meeting_prep.BODY_CHARS} characters (meeting_prep.BODY_CHARS)')
            return self._briefing_saved(suggestion_id, body, job_id, outcome, note_kind, require_note)
        self.prepare_check(body)
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            todo_kinds.hands_off(db, suggestion_id)
            if guard:
                guard(db)  # what the caller rests this save on, checked where nothing can change it anymore
            if held_seq is not None and not preparation_state.holds(db,job_id,held_seq):
                raise HoldSuperseded(job_id)  # the run held a newer save meanwhile: that one goes, never this older one
            steering.before_save(db, job_id)
            job=db.execute('SELECT * FROM preparations WHERE suggestion_id=?',(suggestion_id,)).fetchone()
            row = db.execute('SELECT status,body,next_action,title,title_source,title_suggested,due,due_at,outcome FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if row and (outcome or {}).get('state') == 'waiting' and 'until' not in outcome and not outcome.get('no_reminder'):
                outcome = {**outcome, 'until': wait_until(row['due'], (self.config or {}).get('digest_at', '08:30'), due_at=row['due_at'])}
            next_action,body=matters.prepared(db,suggestion_id,next_action,body,row,job,(finish_state or ('completed' if (outcome or {}).get('state')=='done' else ''))=='completed')
            action_json=encoded(next_action) if next_action else None
            if job_id and job and job['job_id']==job_id and job['status']=='done' and row and row['status']=='prepared' and row['body']==body and row['next_action']==action_json:
                return {'status':'prepared','replayed':True}
            if job_id and job and job['job_id']==job_id and job['status']=='done' and row and row['status']=='snoozed' and row['body']==body and (outcome or {}).get('state')=='snoozed':
                return {'status':'snoozed','replayed':True}
            if job and job['status'] in ('starting','running') and job_id != job['job_id']:
                raise OwnerError('This preparation is owned by its already-running turn')
            if job_id and (not job or job['job_id'] != job_id or job['status'] not in ('starting','running')):
                raise OwnerError('Preparation canceled or replaced by newer owner feedback')
            if not row or row['status'] not in todo_states.TAKEN_ON:
                raise OwnerError('Prepare only an owner-accepted suggestion or written instruction')
            if row['status'] == 'prepared' and row['body'] == body and row['next_action']==action_json and outcomes._outcome(row) == (outcome or {}):
                proposals.note(db, suggestion_id, 'preparation', job_id)  # another run, the same words: its own revision
                return {'status': 'prepared', 'replayed': True}
            if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')",(suggestion_id,)).fetchone():
                raise OwnerError('An earlier send is still being checked. Resolve that outcome before replacing its draft.')
            if job_id and (note_kind or require_note):
                self.tag_note(suggestion_id, note_kind, db)
            db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','blocked')",(now(),suggestion_id))
            chosen=db.execute("SELECT * FROM action_jobs WHERE id=? AND status='local_preparation'",(job['action_id'],)).fetchone() if job and job['action_id'] else None
            if chosen and json.loads(chosen['payload'])['kind']=='finish':
                state=finish_state or ('completed' if (outcome or {}).get('state')=='done' else 'uncertain')
                if state not in ('completed','not_performed','uncertain'):raise ValueError('finish_state is completed, not_performed or uncertain')
                payload=json.loads(chosen['payload']);payload['finish_result']={'state':state,'body':body,'at':now(),**({'outcome':outcome} if outcome else {}),  # closing clears the to-do's own: kept here,
                                         **({'asked':was_asked} if was_asked else {})}  # with what its messages asked, as the run read them
                db.execute('UPDATE action_jobs SET status=?,payload=?,updated_at=? WHERE id=?',
                           ({'completed':'done','not_performed':'needs_input','uncertain':'finish_uncertain'}[state],encoded({**payload,**outcomes.finished(db,suggestion_id,finish_state,done_when,done_when_met)}),now(),chosen['id']))
                if state=='completed':action_effects.executed(db,chosen['id'])  # its effect key (its ref), for a later note
            db.execute("UPDATE action_jobs SET status='done',updated_at=? WHERE suggestion_id=? AND status IN ('local_preparation','paused') AND json_extract(payload,'$.kind')='prepare'",(now(),suggestion_id))
            proposals.keep(db, suggestion_id)  # as it read before this run's result replaces it
            db.execute('UPDATE suggestions SET body=?,next_action=?,outcome=? WHERE id=?', (body[:5000],action_json,encoded(outcome) if outcome else None,suggestion_id))
            if not finish_state and not send_now and (outcome or {}).get('state') not in ('answered', 'already_done', 'snoozed'):
                card_explanations.save(db, self.config, suggestion_id, job_id, explanation, body[:5000], action_json)
            todo_moves.transition(db, suggestion_id, todo_states.PREPARED, 'prepared')
            if (outcome or {}).get('state')!='snoozed':  # a result the owner can use (first_cards_report); a draft when there is something to approve
                note_first(db,'first_prepared','draft' if any(a['kind'] in next_actions.APPROVE_KINDS+next_actions.FINISH_KINDS for a in next_actions.visible_actions(action_json)) else 'result')
            if chosen and json.loads(chosen['payload'])['kind']=='finish' and state=='completed':
                note_first(db,'first_verified_action','finish')  # saved only with a verified receipt or changed state (PREPARATION.md)
            if title and rename:  # their own title, like Rename on the dashboard: the generated one waits for Reset
                suggested = row['title'] if row['title_suggested'] is None else row['title_suggested']
                kept = None if title == suggested else suggested
                db.execute('UPDATE suggestions SET title=?,title_suggested=?,title_source=? WHERE id=?',
                           (title, kept, 'auto' if kept is None else 'user', suggestion_id))
            elif title and current_title(row, title) != row['title']:
                db.execute('UPDATE suggestions SET title=? WHERE id=?', (title, suggestion_id))  # the new notification and the edited message carry it
            elif title and row['title_source'] == 'user':
                db.execute('UPDATE suggestions SET title_suggested=? WHERE id=?', (title[:300], suggestion_id))  # their title stays; Reset gets this one
                unapplied = 'the owner named this to-do themselves, so their title stays'
            # What the to-do is called now, for the reply: it names a rename only when this says it happened
            shown = db.execute('SELECT title FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()['title']
            unapplied = unapplied if asked and ' '.join(str(asked).split()) != shown else None
            named = {'title': shown, **({'title_note': f'Title not changed ({unapplied}); it still reads "{shown}". Don\'t say it was renamed.'} if unapplied else {})}
            draft_saved(db,suggestion_id,next_action)
            reply_lead(db,suggestion_id,next_action)
            proposals.note(db, suggestion_id, 'preparation', job_id)
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
            preparation_saved(db, suggestion_id, now())
            if job_id:
                preparation_state.note_saved(db,job_id,now())
            if (outcome or {}).get('state')=='snoozed':
                return {**self.snooze_preparation(db, suggestion_id, job_id, outcome), **named}
            # A new result is worth a notification, not only an invisible edit.
            db.execute("UPDATE deliveries SET status='queued',reminder=1,error=NULL WHERE suggestion_id=? AND "+notify_again.AGAIN,(suggestion_id,))
            # The confirmed final step went through (a verified receipt): like a sent message, the card is done.
            # Not when its run says something is left (a second question in the same message, word they wait for): then it stays.
            through = chosen and json.loads(chosen['payload'])['kind']=='finish' and state=='completed'
            if through and outcomes.left_open(db,{'id':suggestion_id,'next_action':action_json},outcome,chosen['id']):
                action_outcomes.settled(db,suggestion_id,chosen['id'])  # the step is on record, the to-do goes on
            elif through and settle_sent(self,db,suggestion_id,chosen['id'],json.loads(chosen['payload']).get('label','')):
                # The owner confirmed it and left it to run ("On it. I'll report back."): it never just leaves the list.
                # Just done shows it with its result until they saw it, and the phone hears of it (App.report_done).
                db.execute('UPDATE suggestions SET done_report=? WHERE id=?',(now(),suggestion_id))
                return {'status':'completed','reported':True,'note':'Result saved; the confirmed step went through, so the card is done.',**named}
        return {'status': 'prepared', 'note': 'Result saved. The service itself executed nothing.', **named,
                **({'returns_at': outcome.get('until')} if (outcome or {}).get('state') == 'waiting' else {})}

    def snooze_preparation(self, db, suggestion_id, job_id, outcome):
        done = self._decide(db, suggestion_id, 'snooze', '', 'snooze-ask:' + (job_id or uuid.uuid4().hex), 'assistant',
                            snoozed_until=outcome['until'])
        note = 'Result saved and the to-do is snoozed until then. Do not also add an automation or reminder for it.'
        if outcome.get('recheck'):
            db.execute("UPDATE suggestions SET resume_status=?,early=0 WHERE id=?", (todo_states.INSTRUCTIONS, suggestion_id))
            db.execute("UPDATE deliveries SET reminder=0 WHERE suggestion_id=? AND status='queued'",
                       (suggestion_id,))
            note = 'Check scheduled. The to-do comes back with the result. Do not also add an automation or reminder for it.'
        return {'status': 'snoozed', 'snoozed_until': done['snoozed_until'], 'note': note}

    def _briefing_saved(self, suggestion_id, body, job_id, outcome, note_kind, require_note):
        """A chat run's result on a meeting briefing (meeting_prep.chat_rule): its note's kind for the learning loop and,
        for a correction, the briefing with the note worked in. It goes back to To read as it was: no result to approve,
        no new notification (the owner is in its chat). Asked for later, it snoozes like any to-do."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            steering.before_save(db, job_id)
            job = db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
            row = db.execute('SELECT status FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if job and job['status'] == 'done' and job_id and job['job_id'] == job_id:
                return {'status': row['status'] if row else 'pending', 'replayed': True}
            if job_id and (not job or job['job_id'] != job_id or job['status'] not in ('starting', 'running')):
                raise OwnerError('Preparation canceled or replaced by newer owner feedback')
            if not row or row['status'] not in todo_states.TAKEN_ON:
                raise OwnerError('Prepare only an owner-accepted suggestion or written instruction')
            if job_id and (note_kind or require_note):
                self.tag_note(suggestion_id, note_kind, db)
            proposals.keep(db, suggestion_id)
            db.execute('UPDATE suggestions SET body=?,next_action=NULL,outcome=? WHERE id=?',
                       (body, encoded(outcome) if (outcome or {}).get('recheck') else None, suggestion_id))
            proposals.note(db, suggestion_id, 'preparation', job_id)
            todo_moves.transition(db, suggestion_id, todo_states.PENDING, 'briefing_note')
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
            db.execute("UPDATE preparations SET status='done',updated_at=?,error=NULL,reason=NULL WHERE suggestion_id=?", (now(), suggestion_id))
            if job_id:
                preparation_state.note_saved(db, job_id, now())
            if (outcome or {}).get('state') == 'snoozed':
                return self.snooze_preparation(db, suggestion_id, job_id, outcome)
        return {'status': 'pending', 'note': 'Saved. The briefing stays to read; nothing was sent or carried out.'}

    def review_body(self, suggestion_id, body):
        """An open to-do's text as the owner accepted it from a review (machine/fleet/reviews.py): its plan or result, never a send."""
        with self.connect() as db:
            done = db.execute(f"UPDATE suggestions SET body=? WHERE id=? AND status IN ({','.join('?' * len(fleet.OPEN_CARD))})",
                              (str(body)[:5000], suggestion_id, *fleet.OPEN_CARD)).rowcount
        if not done:
            raise OwnerError('This to-do is closed')
        return {'status': 'revised'}

    def revise_draft(self,suggestion_id,revision,source,subject=None,body=None,agent_job=None,*,alternative=None,by=None,check=None,then=None,
                     description=None,exact_body=False,event=None):  # event: what they changed in a calendar change (calendar_writes.revise)
        # The owner edits a ready draft themselves: the edit replaces that draft under a new revision, so Send always sends exactly what
        # they last saw; the before/after teaches later drafts. by: who made it when not the owner (a connected AI's Ask for changes, source
        # 'agent': nothing learns from it). check(db), then(db, before, after, edit id): run inside the edit's transaction, before and after it
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if check:check(db)
            todo_kinds.hands_off(db, suggestion_id)
            if agent_job is not None:
                job = db.execute('SELECT * FROM agent_jobs WHERE id=?', (agent_job['id'],)).fetchone()
                if (not job or job['suggestion_id'] != suggestion_id or job['status'] not in ((*agent_jobs.ACTIVE, 'result') if job['place'] == 'remote' else agent_jobs.ACTIVE)
                        or job['turns'] != agent_job['turns'] or job['outcome'] is not None
                        or job['draft_revision'] != revision):
                    raise OwnerError('This agent job stopped or the draft changed. Its result stays on the card without replacing the draft.')
            row=db.execute('SELECT * FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()
            action=next_actions.selected(row['next_action'],revision) if row else None
            if not row or row['status']!='prepared' or not action or action['kind'] not in (('calendar',) if event is not None else (*SEND,'finish')):
                raise OwnerError('This draft changed or is no longer ready. Use its current buttons.')
            lock=send_lock(db,suggestion_id,revision,action['kind'])
            if lock:raise ValueError(lock)
            if event is not None and db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND revision=? AND status='uncertain'",(suggestion_id,revision)).fetchone():  # an edited one would be a second event
                raise OwnerError(i18n.t('It may be in your calendar already, so it can’t be changed here. Look there first.'))
            # A final step that ran, or whose outcome is still unknown, may already have gone out:
            # its text stays as confirmed, so a retry checks the source instead of posting other text.
            if action['kind']=='finish' and db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND revision=? AND status IN ('local_preparation','paused','finish_uncertain','done')",(suggestion_id,revision)).fetchone():
                raise OwnerError('This step already ran or is being checked. Use its current buttons.')
            if action['kind']=='finish':subject=None
            if alternative is not None:
                other = action.get('response_options', {}).get('alternative')
                if not other or other['revision'] != alternative:
                    raise OwnerError('This draft changed or is no longer ready. Use its current buttons.')
                subject, body, source = other.get('subject'), other['body'], 'alternative'
            if description and row['body'] != description[0]:
                raise OwnerError(i18n.t('This to-do changed. Use its current buttons.'), field='todo_changed')
            revised=next_actions.revise(action,subject,body,exact_body=exact_body,event=event,config=self.config,asked=calendar_guests.picked(db,action,event) if event is not None and source=='dashboard' else None)
            if revised['revision']==revision:
                return {'status':'unchanged','revision':revision}
            current=json.loads(row['next_action'])
            if current.get('kind')=='menu':
                current['actions']=[revised if a.get('revision')==revision else a for a in current['actions']]
            else:
                current=revised
            stamp=now()
            proposals.keep(db, suggestion_id)  # the draft as it was offered, before their edit
            db.execute('UPDATE suggestions SET next_action=?,body=? WHERE id=?',
                       (encoded(current),description[1] if description else row['body'],suggestion_id))
            by = by or ('selected_alternative' if alternative is not None else 'agent_edit' if agent_job is not None else 'owner_edit')
            proposals.note(db, suggestion_id, by, said_by='owner' if by == 'owner_edit' else 'machine')
            if by != 'agent_edit' and needs_first(row):  # they filled in what was missing themselves: it can go now
                outcome=json.loads(row['outcome'])
                del outcome['needs_first']
                db.execute('UPDATE suggestions SET outcome=? WHERE id=?',(encoded(outcome),suggestion_id))
            if agent_job is not None:
                db.execute('UPDATE agent_jobs SET draft_revision=? WHERE id=? AND turns=?', (revised['revision'], agent_job['id'], agent_job['turns']))
            draft_saved(db,suggestion_id,revised,stamp)
            db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE suggestion_id=? AND revision=? AND status IN ('queued','blocked')",(stamp,suggestion_id,revision))
            edit,text=uuid.uuid4().hex,next_actions.preview if event is not None else next_actions.draft_text
            db.execute('INSERT INTO draft_edits(id,suggestion_id,old_revision,new_revision,kind,before_subject,before_body,after_subject,after_body,source,created_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                (edit,suggestion_id,revision,revised['revision'],action['kind'],action.get('subject'),text(action),revised.get('subject'),text(revised),source,stamp))
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL',(suggestion_id,))
            if then:then(db,action,revised,edit)
        return {'status':'revised','revision':revised['revision'],**({'action':revised} if event is not None else {'body':next_actions.draft_text(revised),'subject':revised.get('subject')})}  # as saved (an email gets a blank line before the name): shown before it sends

    def unrevise_draft(self,db,suggestion_id,before,revision,edit,description=None):
        """A connected AI's rewrite (revise_draft) undone, in the caller's transaction: the draft as it was (before) takes
        its place again. False, with nothing changed, once the draft changed since, left its ready state or is on its way."""
        row=db.execute('SELECT status,next_action,body FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()
        action=next_actions.selected(row['next_action'],revision) if row else None
        if (not action or row['status']!='prepared' or (description and description[1]!=row['body']) or send_lock(db,suggestion_id,revision,action['kind'])
                or db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','sending')",(suggestion_id,)).fetchone()):
            return False
        current=json.loads(row['next_action'])
        if current.get('kind')=='menu':
            current['actions']=[before if a.get('revision')==revision else a for a in current['actions']]
        else:
            current=before
        db.execute('UPDATE suggestions SET next_action=?,body=? WHERE id=?',
                   (encoded(current),description[0] if description else row['body'],suggestion_id))
        db.execute('DELETE FROM draft_edits WHERE id=?',(edit,))
        proposals.note(db,suggestion_id,'agent_edit',said_by='machine')
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL',(suggestion_id,))
        return True

    def based(self,db,basis,source,approval_id):
        """The step's basis as stored (machine/action_basis.py): the caller's, or the one its source and approval say. Record
        only: one with nothing behind it still goes, and goes to the error feed so its path can be found."""
        basis=basis or action_basis.for_outbox(source,approval_id)
        if basis['kind']=='none':action_basis.missing(db,'confirm_action.'+re.sub(r'[^A-Za-z0-9_]','_',str(source))[:30],self.code_version)
        return json.dumps(basis,ensure_ascii=False)

    def confirm_action(self,suggestion_id,revision,approval_id,source,recipients=None,sender=None,hold=None,basis=None,later=None,check=None,within=None):
        # later: the moment the owner picked for it (Send later, machine/store/send_later.py): the same approval, only no outbox job yet
        # hold: seconds the send waits before the outbox takes it (a yes by voice: Undo in the chat meanwhile, undo_voice_send)
        # basis: what allowed it, when the caller knows better than its source (the owner's words in chat: action_basis.chat). within: the open transaction of several (calendar_steps)
        with contextlib.nullcontext(within) if within else self.connect() as db:
            if not within:db.execute('BEGIN IMMEDIATE')
            if check and (existing := check(db)) is not None:return existing
            row=db.execute('SELECT * FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()
            action=next_actions.selected(row['next_action'],revision) if row else None
            proposals.keep(db, suggestion_id)  # what an approval is about is always in the log
            # A card closes once its send or final step went through (settle_sent), or waits for its result (outcomes.py):
            # a repeated tap is that same send.
            done=db.execute("SELECT status FROM action_jobs WHERE suggestion_id=? AND revision=? AND status IN ('sent','done')",(suggestion_id,revision)).fetchone() if row and (row['status']=='completed' or row['done_when']) else None
            if done:
                return {'status':done['status'],'duplicate':True}
            # A review to-do (machine/fleet/reviews.py) never sends or acts for anyone: the review goes back to the one who asked.
            if row and str(row['dedupe_key']).startswith('fleet-review:'):
                raise OwnerError('A review to-do never sends anything. Your review goes back to its owner, who sends it themselves.')
            # Several messages at once, for the same moment: the first put the to-do under Later until then
            ready=row and (row['status']=='prepared' or later and row['status']=='snoozed' and row['snoozed_until']==later and send_later.waiting(db,suggestion_id))
            if not ready or not action or action['kind'] not in (*SEND,'merge','prepare','finish','calendar','doc_write','linear','drive'):
                raise OwnerError('This result changed or is no longer ready. Use its current buttons.', field='todo_changed')
            matters.refuse(db, suggestion_id, action, source, later)
            action = {k: v for k, v in action.items() if k != 'response_options'}  # private draft advice never goes in a send
            if (action['kind']=='drive' or action['kind']=='calendar' and (action.get('guests') or action.get('removed'))) and (source in ('assistant','auto','auto_follow_up') or str(source).startswith('ai:')):
                raise OwnerError('A change in Google Drive waits for the owner’s own press.' if action['kind']=='drive' else 'Inviting people waits for the owner’s own press.')
            off=abilities.refuse(self.config,action.get('account_id'))  # its Can do things was turned off since the draft
            if off:raise ValueError(off)
            if action.get('to_options'):
                # The owner picked who gets it, only from the addresses the service found in the thread.
                if not isinstance(recipients,list) or not recipients or len(set(recipients))!=len(recipients) or not set(recipients)<=set(action['to_options']):
                    raise OwnerError('Choose who gets this email from the addresses offered.')
                action={**{k:v for k,v in action.items() if k!='to_options'},'to':list(recipients)}
            elif recipients:
                raise OwnerError('This draft already has its recipients.')
            if sender is not None:
                # The owner picked the From in the review, only from the addresses the draft offered (own_addresses.senders).
                options=[a.lower() for a in action.get('from_options') or ()] if action['kind']=='email' else []
                if not isinstance(sender,str) or sender.lower() not in options and sender.lower()!=str(action.get('from') or '').lower():
                    raise OwnerError(i18n.t('Send it from one of the addresses offered.'))
                action={**action,'from':next((a for a in action.get('from_options') or () if a.lower()==sender.lower()),action['from'])}
            if action['kind'] in ('prepare','finish') and db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('sending','uncertain')",(suggestion_id,)).fetchone():
                raise OwnerError('An earlier send is still being checked. Wait for that outcome before changing the result.')
            previous=db.execute('SELECT * FROM action_jobs WHERE suggestion_id=? AND revision=?',(suggestion_id,revision)).fetchone()
            if previous and action['kind'] in MESSAGE_KINDS:action=send_later.tried_before(action,json.loads(previous['payload']),send_retry_ok(previous,action['kind']))
            if later:
                if previous and previous['status'] not in send_later.RESEND and not send_retry_ok(previous,action['kind']):return {'status':previous['status'],'duplicate':True}
                return send_later.schedule(db,row,revision,action,approval_id,source,self.based(db,basis,source,approval_id),later,now())
            if previous and action['kind'] in ('prepare','finish') and previous['status'] in ('needs_input','finish_uncertain','cancelled','failed','blocked','paused') and previous['approval_id']!=approval_id:
                # The same approved step resumes, not a new operation. An unknown outcome
                # starts with reconciliation of that exact step, never a blind new submission.
                db.execute("UPDATE action_jobs SET status='local_preparation',approval_id=?,source=?,updated_at=?,basis=? WHERE id=?",(approval_id,source,now(),self.based(db,basis,source,approval_id),previous['id']))
                decision_rows.write(db, approval_id,suggestion_id,'prepare_next' if action['kind']=='prepare' else 'send','',source,now(), who=decision_rows.AS_NAMED)
                todo_moves.transition(db, suggestion_id, todo_states.ACCEPTED, 'step_resumed')
                self.queue_preparation(db,suggestion_id,approval_id,action_id=previous['id'])
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(suggestion_id,))
                return {'status':'queued'}
            if previous and previous['status']=='done' and action['kind']=='prepare' and previous['approval_id']!=approval_id:
                db.execute('DELETE FROM action_jobs WHERE id=?',(previous['id'],));previous=None
            if previous:
                # Repeated clicks/retries never create a second send, including an
                # unknown outcome. A blocked pre-send permission check may be retried.
                # So may an unconfirmed message send after SEND_RETRY_AFTER without a trace: only on the owner's new tap.
                if (previous['status'] in ('blocked','cancelled','failed') or send_retry_ok(previous,action['kind'])) and previous['approval_id']!=approval_id:
                    db.execute("UPDATE action_jobs SET status='queued',retry_at=?,error=NULL,updated_at=?,approval_id=?,source=?,payload=?,basis=? WHERE id=?",
                               ((dt.datetime.fromisoformat(now())+dt.timedelta(seconds=hold)).isoformat() if hold else None,now(),approval_id,source,encoded(action),
                                self.based(db,basis,source,approval_id),previous['id']))
                    follow_ups.queued(db,suggestion_id,previous['id'],action,now())  # an automated follow-up: spaced with its batch
                    decision_rows.write(db, approval_id,suggestion_id,'send','',source,now(), who=decision_rows.AS_NAMED)
                    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(suggestion_id,))
                    return {'status':'queued'}
                return {'status':previous['status'],'duplicate':True}
            job_id=uuid.uuid4().hex;stamp=now()
            send_later.insert_job(db,job_id,suggestion_id,revision,action,'local_preparation' if action['kind'] in ('prepare','finish') else 'queued',stamp,approval_id,source,
                self.based(db,basis,source,approval_id),retry_at=(dt.datetime.fromisoformat(stamp)+dt.timedelta(seconds=hold)).isoformat() if hold else None)
            decision_rows.write(db, approval_id,suggestion_id,'prepare_next' if action['kind']=='prepare' else 'send','',source,stamp, who=decision_rows.AS_NAMED)
            if action['kind'] not in ('prepare','finish'):follow_ups.queued(db,suggestion_id,job_id,action,stamp)  # an automated follow-up: spaced with its batch
            if source in ('telegram','dashboard'):db.execute('UPDATE suggestions SET early=0 WHERE id=?',(suggestion_id,))
            if action['kind'] in ('prepare','finish'):
                # A local turn: a next preparation, or the final step the owner just confirmed.
                todo_moves.transition(db, suggestion_id, todo_states.ACCEPTED, 'next_step', at=stamp)
                db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','blocked')",(stamp,suggestion_id))
                self.queue_preparation(db,suggestion_id,approval_id,action_id=job_id)
            db.execute('UPDATE suggestions SET feedback_until=NULL WHERE id=?',(suggestion_id,))
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(suggestion_id,))
        return {'status':'queued'}

    def undo_voice_send(self, suggestion_id, approval_id):
        """Cancel an undoable send in the same transaction the worker uses to claim it."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            job=db.execute("SELECT id,status,retry_at,source,approval_id,suggestion_id FROM action_jobs WHERE approval_id=? AND suggestion_id=coalesce(?,suggestion_id) AND "
                           "(source IN ('voice','ai_card') OR (source LIKE 'ai:%' AND approval_id LIKE 'ai_send:%'))",
                           (str(approval_id or ''),str(suggestion_id) if suggestion_id else None)).fetchone()
            if not job or (not suggestion_id and not action_basis.ai_send(job['source'], job['approval_id'])):
                raise OwnerError('Nothing to undo.')
            if job['status']=='cancelled':
                return {'status':'cancelled'}
            if not action_basis.can_undo_send(job, now()):
                raise OwnerError('It’s already on its way.')
            cancel_queued_send(db, job, now())
        return {'status':'cancelled'}

    def make_new_docs(self, suggestion_id):
        """A new doc the result asks for is made right away, while it is prepared: a private doc in the owner's own Google
        Drive or OneDrive that nobody else sees until they share it. Nothing goes to anyone, so it needs no OK, and the
        to-do shows its link (2026-11-03: "need to give approval to create a doc first while the skill says to make one").
        Sharing it and any edit to an existing doc still wait for the owner's OK. One per title: a second doc with the
        same title on this to-do waits for the owner. Returns the revisions queued."""
        with self.connect() as db:
            row = db.execute('SELECT status,next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row or row['status'] != 'prepared' or not row['next_action']:
                return []
            made = set()
            for job in db.execute("SELECT payload FROM action_jobs WHERE suggestion_id=? AND status NOT IN ('failed','blocked','cancelled')",
                                  (suggestion_id,)):
                try:
                    done = json.loads(job['payload'])
                except (TypeError, ValueError):
                    continue
                if done.get('kind') == doc_writes.KIND and done.get('op') == 'create':
                    made.add(str(done.get('title') or '').strip().lower())
            wanted = [a for a in next_actions.visible_actions(row['next_action'])
                      if a['kind'] == doc_writes.KIND and a.get('op') == 'create' and str(a.get('title') or '').strip().lower() not in made
                      and a.get('provider') not in ('notion', 'obsidian')]  # a Notion page or an Obsidian note waits for the owner's OK
        queued = []
        for item in wanted:
            try:
                self.confirm_action(suggestion_id, item['revision'], doc_writes.NEW_DOC + uuid.uuid4().hex, 'assistant')
            except ValueError:
                continue
            queued.append(item['revision'])
        return queued

    def auto_merge(self, suggestion_id, config):
        """Queue a fix to The Machine's own error for merging without the owner's tap, when it is small, safe and shown
        to fix a bug (next_actions.unsafe_merge, bug_gate.unsafe) and no other merge happened in the last day; a second bug check runs
        before it merges (bug_gate.second_check). Returns why
        not, or None once queued; Merge now still works if the checks stop it."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row=db.execute('SELECT * FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()
            merges=[a for a in next_actions.visible_actions(row['next_action']) if a['kind']=='merge'] if row and row['status']=='prepared' else []
            if len(merges)!=1:return 'no single fix to merge'
            action=merges[0]
            fault_info=next((json.loads(e['metadata']) for e in db.execute(
                "SELECT e.metadata FROM events e JOIN json_each(?) ids ON ids.value=e.id WHERE e.kind='machine.fault'",(row['event_ids'],))),None)
            fault=fault_info.get('fingerprint') if fault_info else None
            if not fault:return 'it does not fix one of The Machine’s recorded errors'
            if fault_info.get('outside'):return 'the error came from an outside service, not The Machine’s code'
            reason=next_actions.unsafe_merge(action,config) or bug_gate.unsafe(action)  # small and safe, and shown to fix a bug
            if reason:return reason
            since=(dt.datetime.fromisoformat(now())-UNDO_MERGE).isoformat()
            if db.execute("SELECT 1 FROM action_jobs WHERE json_extract(payload,'$.kind')='merge' AND (status IN ('queued','sending','uncertain','undoing') OR (status='sent' AND updated_at>=?))",(since,)).fetchone():
                return 'another merge happened in the last day'
            if db.execute('SELECT 1 FROM action_jobs WHERE suggestion_id=? AND revision=?',(suggestion_id,action['revision'])).fetchone():
                return 'this fix was already handled'
            job_id=uuid.uuid4().hex;stamp=now()
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id,basis) VALUES(?,?,?,?,'queued',?,?,?,'auto','',?)",
                       (job_id,suggestion_id,action['revision'],encoded({**action,'auto':True,'problem':row['title'],'fault':fault,'fault_kind':fault_info.get('fault_kind'),'fault_frames':fault_info.get('frames',[])}),stamp,stamp,'auto-merge:'+job_id,
                        self.based(db,None,'auto','auto-merge:'+job_id)))
            grant_history.link_action(db,job_id,suggestion_id,action,action_basis.for_outbox('auto','auto-merge:'+job_id),stamp)  # a record, never a check
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(suggestion_id,))
        return None

    def undo_merge(self, suggestion_id, approval_id, source, reason=None):
        """Queue the undo of a merged fix (the owner's Undo, or The Machine's own when the fix misbehaves)."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            since=(dt.datetime.fromisoformat(now())-UNDO_MERGE).isoformat()
            job=db.execute("SELECT * FROM action_jobs WHERE suggestion_id=? AND json_extract(payload,'$.kind')='merge' AND status IN ('sent','undoing','undone') ORDER BY updated_at DESC LIMIT 1",(suggestion_id,)).fetchone()
            if job and job['status'] in ('undoing','undone'):return {'status':job['status'],'duplicate':True}
            if not job or job['updated_at']<since:raise OwnerError('There is no merged fix to undo here (Undo lasts 24 hours).')
            db.execute("UPDATE action_jobs SET status='undoing',error=?,retry_at=NULL WHERE id=?",(reason,job['id']))  # updated_at stays the merge time
            decision_rows.write(db, approval_id,suggestion_id,'undo_merge',reason or '',source,now(), who=decision_rows.AS_NAMED)
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=?',(suggestion_id,))
        return {'status':'undoing'}

    def misbehaving_merges(self):
        """Fixes merged by themselves that their own code version contradicts: the fault they fixed came
        back, or a new error within the first hour."""
        found=[]
        with self.connect() as db:
            since=(dt.datetime.fromisoformat(now())-UNDO_MERGE).isoformat()
            # Once per fix: an undo that failed is not retried by itself.
            for job in db.execute("SELECT * FROM action_jobs j WHERE status='sent' AND approval_id LIKE 'auto-merge:%' AND updated_at>=? AND NOT EXISTS("
                                  "SELECT 1 FROM decisions d WHERE d.suggestion_id=j.suggestion_id AND d.choice='undo_merge' AND d.created_at>=j.updated_at)",(since,)).fetchall():
                action=json.loads(job['payload']);version=action['head'][:12]
                early=(dt.datetime.fromisoformat(job['updated_at'])+AUTO_UNDO_NEW).isoformat()
                back=db.execute('SELECT kind FROM fault_versions WHERE version=? AND fingerprint=? AND last_at>=?',(version,action.get('fault'),job['updated_at'])).fetchone()
                new=db.execute('SELECT kind FROM fault_versions WHERE version=? AND first_at>=? AND first_at<=? ORDER BY first_at LIMIT 1',(version,job['updated_at'],early)).fetchone()
                if back:found.append((job['suggestion_id'],f"The error it fixed ({back['kind']}) came back, so I undid the merge."))
                elif new:found.append((job['suggestion_id'],f"A new error ({new['kind']}) showed up right after the merge, so I undid it."))
        return found

    def resume_connected(self, lacks=None):
        """To-dos whose run stopped for a source that wasn't connected (preparation_blocked connect) carry on by themselves
        once it is: no Try again to find. lacks(source): what it still lacks (ask_connect.need). Returns the to-dos it started again."""
        have = {a.get('service', 'gmail') for a in getattr(self, 'accounts', None) or []}
        with self.connect() as db:
            waiting = [dict(r) for r in db.execute("SELECT suggestion_id,job_id,connect FROM preparations "
                                                   "WHERE status='blocked' AND error IS NULL AND connect IS NOT NULL").fetchall()]
        resumed = []
        for job in waiting:
            if lacks(job['connect']) is not None if lacks else job['connect'] not in have:
                continue
            try:
                self.decide(job['suggestion_id'], 'retry', '', 'connected:' + job['job_id'], 'connected')
                resumed.append(job['suggestion_id'])
            except ValueError as error:  # closed, snoozed or already started again in the meantime
                LOG.info('connect resume skipped suggestion=%s error=%s', job['suggestion_id'], error)
        return resumed

    def redraft_intercom_emails(self):
        """An open to-do whose reply was drafted as an email because Intercom couldn't reply here (next_actions
        INTERCOM_FALLBACK: shared to read only, replies off, not connected) is drafted again, once, when its conversation's
        Intercom can reply now (the owner signed in with Intercom themselves). Its text and draft are written anew, so it no
        longer says Intercom can't; the new reply waits for the owner's Send like any draft. Returns the to-dos it started."""
        repliable = {a['id'] for a in getattr(self, 'accounts', None) or [] if a.get('service') == 'intercom' and next_actions.intercom_replies_on(a)}
        if not repliable:
            return []
        # the accounts its messages came in on (its area's are another company's after a placement or move)
        query = ("SELECT s.id,s.next_action,(SELECT json_group_array(e.account_id) FROM events e JOIN json_each(s.event_ids) j "
                 "ON j.value=e.id) account_ids FROM suggestions s JOIN preparations p ON p.suggestion_id=s.id "
                 f"WHERE s.status IN {todo_states.sql(todo_states.PREPARED, todo_states.ACCEPTED)} AND p.status='done' AND s.next_action IS NOT NULL "
                 "AND NOT EXISTS(SELECT 1 FROM decisions d WHERE d.id='intercom-replies:'||s.id) "
                 "AND NOT EXISTS(SELECT 1 FROM action_jobs j WHERE j.suggestion_id=s.id AND j.status NOT IN ('cancelled','rejected'))")

        def drafted_again(row):
            try:
                choices, accounts = next_actions.actions(row['next_action']), set(json.loads(row['account_ids'] or '[]'))
            except (ValueError, TypeError):
                return False
            return bool(accounts & repliable) and any(a.get('kind') == 'email' and a.get('intercom_fallback') for a in choices)

        # The look runs as a read, every preparation step: under the write lock it held a press on a to-do past its busy
        # timeout on a large, busy database. Only a to-do drafted again takes the lock, briefly, and is read again under it.
        with self.connect() as db:
            found = [row['id'] for row in db.execute(query).fetchall() if drafted_again(row)]
        started = []
        for sid in found:
            with self.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                row = db.execute(query + ' AND s.id=?', (sid,)).fetchone()
                if not row or not drafted_again(row):  # changed since the look: left as it is now
                    continue
                decision_id = 'intercom-replies:' + sid
                decision_rows.write(db, decision_id, sid, 'prepare_ahead', '', 'intercom_replies', now(), who=decision_rows.BY_RULE)
                todo_moves.transition(db, sid, todo_states.ACCEPTED, 'intercom_reply')
                db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status='done'", (now(), sid))
                self.queue_preparation(db, sid, decision_id)
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (sid,))
                started.append(sid)
        for sid in started:
            LOG.info('intercom replies on: drafting again suggestion=%s', sid)
        return started

    def preparation_blocked(self, suggestion_id, job_id, reason, details=None, note_kind=None, questions=None, move_to=None, use_event_ids=None,
                            connect=None, lacking=False):
        """A run that can't go on. move_to: it needs the to-do in another of the owner's areas (machine/todo_areas.py), such as Work
        to send from the company's mailbox. The to-do offers the move for the owner's tap (move_card), and carries on after
        it; it moves by itself when the owner added it without an area (owner_area_open) or the messages it came from are
        all in that area, or it came from no one's (a routine's draft) (follows_sources). use_event_ids: collected messages from another area it needs (up to 5, not
        its own sources already): the to-do offers "Use this email for this to-do" (use_sources), and carries on after it.
        connect: a source it needs that isn't connected (slack, gmail…): the to-do offers Connect Slack, which opens it in
        Connections, and carries on by itself once it is connected (resume_connected); Try again stays in its menu.
        Refused for one that is connected: the run reads it through that connection. lacking: looked at already, and it can't be read (signed out, say)."""
        if not reason.strip() or len(reason)>400:
            raise OwnerError('Give a short, specific blocker')
        if details is not None and (not isinstance(details,str) or len(details)>2000):
            raise OwnerError('Keep blocker details under 2000 characters')
        if connect is not None:
            if move_to is not None or use_event_ids is not None:
                raise ValueError('Give connect, move_to or use_event_ids, one of them')
            if not isinstance(connect,str) or not re.fullmatch(r'[a-z][a-z0-9_]{1,30}',connect) or connect=='gateway':
                raise ValueError("connect: the source to connect, as Connections names it (slack, gmail, outlook, whatsapp…)")
            if not lacking and any(a.get('service','gmail')==connect for a in getattr(self,'accounts',None) or []):
                raise ValueError(f'connect: {connect} is connected already. Read it through that connection'
                                 +(' (assistant_signals slack_read {channel})' if connect=='slack' else '')+', never the browser.')
        questions = [{**q, 'question': undated_card(q['question'])[0][0]} for q in blocker_questions(questions, strict=True)]
        reason = undated_card(reason)[0][0]  # what it asks stays true on later days ("tomorrow" is saved as that day)
        with self.connect() as db:
            job=db.execute('SELECT * FROM preparations WHERE suggestion_id=?',(suggestion_id,)).fetchone()
            if not job or job['job_id']!=job_id or job['status'] not in ('starting','running'):
                raise OwnerError('Preparation canceled or replaced')
            steering.before_save(db, job_id)
            if use_event_ids is not None:
                if move_to is not None:
                    raise ValueError('Give move_to or use_event_ids, not both')
                ids=use_event_ids
                if not isinstance(ids,list) or not 1<=len(ids)<=5 or not all(isinstance(i,int) and not isinstance(i,bool) for i in ids) or len(set(ids))!=len(ids):
                    raise ValueError('use_event_ids: one to five event ids of collected messages')
                card=db.execute('SELECT event_ids FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()
                if set(ids)&set(json.loads(card['event_ids'] or '[]') if card else []):
                    raise ValueError('use_event_ids: its own sources are yours to read already; name only other messages')
                if len(db.execute('SELECT id FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))',(json.dumps(ids),)).fetchall())!=len(ids):
                    raise ValueError('use_event_ids: every one must be a collected, live message')
                use_event_ids=encoded(ids)
            if move_to is not None:
                card=db.execute('SELECT account_ids FROM suggestions WHERE id=?',(suggestion_id,)).fetchone()
                try:
                    todo_areas.check(move_to,card['account_ids'] if card else '[]',getattr(self,'accounts',None) or [])
                except ValueError as error:
                    raise ValueError(f"move_to: {error}. The owner's areas: "+', '.join(a['id'] for a in todo_areas.areas(getattr(self,'accounts',None) or [])))
            if note_kind:
                self.tag_note(suggestion_id, note_kind, db)
            # An empty list says the run asks nothing (ask_blocked); NULL is a blocker from before runs named questions.
            db.execute("UPDATE preparations SET status='blocked',reason=?,details=?,questions=?,move_to=?,use_events=?,connect=?,updated_at=? WHERE suggestion_id=?",
                       (reason,(details or '').strip() or None,encoded(questions),move_to,use_event_ids,connect,now(),suggestion_id))
            preparation_state.note_saved(db,job_id,now())
            pause_idle_steps(db,suggestion_id)  # nothing runs now: its confirmed step waits for Try again or an answer
            # It moves itself (no tap) when the owner added it without an area and nothing placed it yet (the run found where
            # it belongs), or when the messages it came from are all in that area or it has none, only the Machine's own
            # words, as a routine's draft (follows_sources)
            unplaced=move_to is not None and move_to in owner_area_open(db,suggestion_id)
            sourced=move_to is not None and not unplaced and follows_sources(db,suggestion_id,move_to,getattr(self,'accounts',None) or [])
            if not (unplaced or sourced):
                db.execute("UPDATE deliveries SET status='queued',reminder=1,needs_edit=1,error=NULL WHERE suggestion_id=? AND "+notify_again.AGAIN,(suggestion_id,))
        if unplaced or sourced:
            try:
                moved=self.move_card(suggestion_id,move_to,'placed:'+job_id,'placed')
                why='The owner gave this to-do no area' if unplaced else 'What this to-do came from is all in that area or The Machine\'s own'
                return {'status':'moved','area':moved['area'],'resumed':moved['resumed'],
                        'note':why+', so it moved to '+moved['label']+' by itself and carries on in a new run there. Stop here.'}
            except ValueError as error:  # it can't move now (closed meanwhile): the owner gets the one-tap move as usual
                LOG.info('placing move skipped suggestion=%s error=%s',suggestion_id,error)
                with self.connect() as db:
                    db.execute("UPDATE deliveries SET status='queued',reminder=1,needs_edit=1,error=NULL WHERE suggestion_id=? AND "+notify_again.AGAIN,(suggestion_id,))
        return {'status':'blocked','reason':reason}

    def originals(self, suggestion_id):
        """The source messages behind a card, in the reviewer's order (its main evidence first), for reading on the dashboard."""
        with self.connect() as db:
            row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row:
                raise ValueError('Unknown suggestion')
            ids = [int(i) for i in json.loads(row['event_ids'])[:20]]
            ids = browsing_refs.kept(db, ids)  # never the owner's browsing: the agent's brief reads these too
        # The reviewer lists the event that matters first; newest-first put side context on top.
        return self.event_views(ids)[:5]
