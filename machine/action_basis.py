"""What allowed each outward step: the tap, the owner's words or the setting behind it (Settings, Activity;
docs/help/activity.md#what-allowed-it).

Record only. Nothing here decides whether a step may run, adds a check or a confirmation, or changes what The Machine
or Do it may do: each path keeps its own rules, and this module only notes which one let the step through, as it
happens, so Activity can say it afterwards.

Where it is kept: an outbox send or step (action_jobs.basis, written with the job by Store.confirm_action and
Store.auto_merge) and a preparation run (preparation_runs.basis, written by preparation_state.tool_intent at the
run's first tool call, from the decision that started it). Rows from before this existed say BEFORE, and Activity
keeps its older wording for them.

A basis is a small JSON object: {'kind': one of KINDS, ...}. Kinds:
- todo, telegram, voice: the owner's tap on the to-do's own button (Send, Confirm, Merge, Try again), in the
  dashboard, in Telegram or by voice. 'approval' is that tap's approval id. A voice one made with Siri on the iPhone
  app has 'via': 'siri', with the Android app's assistant (Gemini) 'via': 'android' (siri()). A todo one pressed on the watch has 'via': 'watch' (watch()).
- card: the owner pressed Send on The Machine's card in their AI's chat (ChatGPT: machine.app.ai_access.ai_tool_send_draft), on
  the draft it showed. 'approval' is that press's approval id.
- ai_approval: a connected AI requested a send and reported the owner's words. 'connection' and 'name' identify the
  AI, 'approval' links its send decision, and 'quote' is what the AI reported, not an authenticated owner message.
- chat: the owner asked for it in words (a to-do's chat, a Change note, or their own main chat). 'decision' is their
  message (decisions.id, or the main chat's note id) and 'quote' the start of their words. A quote is only shown when
  it is still found in that owner message (quoted), so words never get put in the owner's mouth.
- doit: the owner tapped Do it, which approves what the to-do offers (AGENTS.md).
- follow_up: an automated follow-up the owner's follow-up settings send by themselves.
- self_doc, self_fix: The Machine's own rules: a new private doc in the owner's Drive, a small tested fix to its own
  error.
- ahead: work prepared ahead, by itself.
- none: nothing recorded allowed it. The step still runs as before; it is shown as "No approval recorded" and goes
  to the error feed (missing), so the path that skipped it can be found."""
from __future__ import annotations

import json

from machine import authorship
from machine import error_feed

LAYER = 0  # what allowed each outward step, recorded for Activity (never a check)

KINDS = ('todo', 'telegram', 'voice', 'card', 'ai_approval', 'chat', 'doit', 'follow_up', 'self_doc', 'self_fix', 'ahead', 'none')
BEFORE = json.dumps({'kind': 'before'})  # a row from before bases were recorded
NEW_DOC = 'new-doc:'  # the approval id of a new doc made while its to-do was prepared, without an OK (Store.make_new_docs)
QUOTE_MAX = 80
AI_SEND_HOLD = 30
AI_SEND_TAG = 'ai-send-'
OWNER_SOURCES = ('dashboard', 'telegram')  # where an owner's own message or tap comes from (decisions.source)
TAPS = {'dashboard': 'todo', 'telegram': 'telegram', 'voice': 'voice', 'ai_card': 'card'}  # ai_card: Send on The Machine's card in an AI's chat


def clip(words):
    words = ' '.join(str(words or '').split())
    return words if len(words) <= QUOTE_MAX else words[:QUOTE_MAX - 1].rstrip() + '…'


def chat(decision_id, words=None):
    """The owner asked in words: their message's id and the start of what they wrote (None: words not kept)."""
    basis = {'kind': 'chat', 'decision': str(decision_id or '')}
    if str(words or '').strip():
        basis['quote'] = clip(words)
    return basis


def ai_approval(connection, approval_id, words):
    """Words reported by the connected AI, with its identity and the approval it queued."""
    return {'kind': 'ai_approval', 'approval': approval_id, 'connection': connection['id'],
            'name': connection['name'], 'quote': words}


def ai_send(source, approval):
    return source.startswith('ai:') and str(approval or '').startswith(f'ai_send:{source[3:]}:')


def can_undo_send(job, at):
    """Chat approvals can be canceled up to the worker's claim. Card and voice presses keep their timed hold."""
    return job['status'] == 'queued' and (ai_send(job['source'], job['approval_id']) or
           job['source'] in ('voice', 'ai_card') and bool(job['retry_at'] and job['retry_at'] > at))


SIRI, ANDROID = 'siri', 'android'
ASSISTANTS = (SIRI, ANDROID)  # the phone's own assistants the app answers (machine/app/siri.py)


def siri(approval_id, via=SIRI):
    """A yes to the phone assistant's confirmation (machine/app/siri.py): Siri on the iPhone app, or the Android app's
    assistant (via 'android': Gemini as a rule, but the app can't see which). A voice approval, made with that assistant. An older Machine reads it as any voice
    approval."""
    return {'kind': 'voice', 'approval': str(approval_id or ''), 'via': via if via in ASSISTANTS else SIRI}


def watch(approval_id):
    """Send pressed on the watch, under the whole draft it showed (machine/app/wear_todo.py)."""
    return {'kind': 'todo', 'approval': str(approval_id or ''), 'via': 'watch'}


def for_outbox(source, approval_id):
    """The basis of an outbox step from who approved it (action_jobs.source and approval_id), when the caller had none
    of its own to give."""
    if source in TAPS:
        return {'kind': TAPS[source], 'approval': str(approval_id or '')}
    if source == 'auto_follow_up':
        return {'kind': 'follow_up'}
    if source == 'auto':
        return {'kind': 'self_fix'}
    if source == 'assistant' and str(approval_id or '').startswith(NEW_DOC):
        return {'kind': 'self_doc'}
    return {'kind': 'none', 'source': str(source or '')[:40]}


def read(value):
    """A stored basis as a dict, or None (not recorded)."""
    try:
        basis = json.loads(value) if isinstance(value, str) else value
    except ValueError:
        return None
    return basis if isinstance(basis, dict) and isinstance(basis.get('kind'), str) else None


SNOOZE_RESUMED = 'snooze-resumed:'  # a to-do's work carrying on once its snooze is over (Store.wake_snoozed)
SNOOZE_RECHECK = 'snooze-recheck:'  # a scheduled check, with the original decision for context only


def from_decision(db, decision_id, action_id=None, suggestion_id=None):
    """The basis of a preparation run, from the decision that started it (preparations.decision_id) and the outbox step
    it carries on, if any (preparations.action_id). Work that carries on after a snooze keeps what allowed it before
    the snooze (that to-do's last run before then), marked 'resumed'. Reads only."""
    decision_id = str(decision_id or '')
    if decision_id.startswith(SNOOZE_RECHECK):
        return {'kind': 'ahead', 'decision': decision_id[len(SNOOZE_RECHECK):], 'resumed': 'snooze'}
    for job_id, own in ((action_id, True), (decision_id[len('after:'):] if decision_id.startswith('after:') else None, False)):
        if job_id:  # a confirmed step's own run ('job': that step), or the work after one: what allowed that step
            row = db.execute('SELECT basis FROM action_jobs WHERE id=?', (job_id,)).fetchone()
            found = read(row[0]) if row else None
            if found and found['kind'] in KINDS:
                return {**found, 'job': job_id} if own else found
    if decision_id.startswith(SNOOZE_RESUMED) and suggestion_id:
        row = db.execute('SELECT basis FROM preparation_runs WHERE suggestion_id=? AND started_at<? AND basis IS NOT NULL '
                         'ORDER BY started_at DESC LIMIT 1', (suggestion_id, decision_id[len(SNOOZE_RESUMED):])).fetchone()
        found = read(row[0]) if row else None
        if found and found['kind'] in KINDS and found['kind'] != 'none':
            return {**found, 'resumed': 'snooze'}
        # No earlier run says why (it predates recorded bases): the latest ask before the snooze ended that allows work.
        for (earlier,) in db.execute("SELECT id FROM decisions WHERE suggestion_id=? AND created_at<? AND choice IN ('accept','other','retry','prepare_ahead') "
                                     'ORDER BY created_at DESC LIMIT 20', (suggestion_id, decision_id[len(SNOOZE_RESUMED):])).fetchall():
            found = from_decision(db, earlier)
            if found['kind'] != 'none':
                return {**found, 'resumed': 'snooze'}
    row = db.execute('SELECT choice,feedback,source FROM decisions WHERE id=?', (decision_id,)).fetchone() if decision_id else None
    if not row:
        return {'kind': 'none', 'source': 'run'}
    choice, feedback, source = row[0], row[1], row[2]
    if source == 'connected':  # it stopped for a source and carries on now that it's there (Store.resume_connected): what allowed it before
        earlier = db.execute("SELECT id FROM decisions WHERE suggestion_id=(SELECT suggestion_id FROM decisions WHERE id=?) AND source!='connected' "
                             "AND choice IN ('accept','other','retry','prepare_ahead') ORDER BY created_at DESC LIMIT 1", (decision_id,)).fetchone()
        return {**from_decision(db, earlier[0]), 'resumed': 'connected'} if earlier else {'kind': 'none', 'source': 'run'}
    if choice == 'prepare_ahead' or (choice == 'other' and source.startswith('ai:')):
        return {'kind': 'ahead'}
    if choice == 'other' and source in OWNER_SOURCES:
        return chat(decision_id, feedback)
    if choice == 'accept' and source in TAPS:
        return {'kind': 'doit', 'approval': decision_id}
    if source in TAPS:
        return {'kind': TAPS[source], 'approval': decision_id}
    return {'kind': 'none', 'source': 'run'}


def quoted(db, basis):
    """The basis's quote when it is still in that owner message (authorship.norm: spacing and case evened out), else
    None. A main chat's words are kept nowhere, so its basis has no quote to show."""
    quote = str(basis.get('quote') or '').rstrip('…').strip()
    if not quote:
        return None
    row = db.execute("SELECT feedback FROM decisions WHERE id=? AND choice='other' AND source IN (?,?)",
                     (str(basis.get('decision') or ''), *OWNER_SOURCES)).fetchone()
    return basis['quote'] if row and authorship.norm(quote) in authorship.norm(row[0]) else None


def shown(db, basis):
    """(kind, quote or None) for Activity to say (activity_log), or None for a row from before. An unknown kind is
    none."""
    if not basis or basis.get('kind') == 'before':
        return None
    kind = basis['kind'] if basis.get('kind') in KINDS else 'none'
    return kind, quoted(db, basis) if kind == 'chat' else None


def missing(db, where, version=None):
    """A step went out with nothing recorded that allowed it: one error-feed signature per path ('where', a code
    name like 'confirm_action.assistant'), never what the step was. It still went; this only makes the path findable."""
    try:
        error_feed.record(db, 'service', 'NoApprovalRecorded', 'no approval recorded', 'machine/action_basis.py', where, None, version)
    except Exception:  # the error feed never stops a step
        pass
