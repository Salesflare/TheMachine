"""Revision-specific draft delivery and the small, tool-free rewrite used by connected AIs."""
import datetime as dt
import json
import logging

from machine import ai_access
from machine import i18n
import next_actions
from machine import talk_live
from machine import timeutil
from machine.action_basis import ai_send, can_undo_send
from machine.store.decisions import delivery_rows, delivery_state

DRAFTS = ('email_reply', 'reply', *next_actions.SEND_KINDS)
NOT_SENT = {'sent': False, 'state': 'not_sent'}


def draft_action(value):
    """The first ready message or a final step with a message."""
    try:
        action = json.loads(value or 'null') if isinstance(value, str) or value is None else value
    except ValueError:
        return None
    actions = action.get('actions') if isinstance(action, dict) and action.get('kind') == 'menu' else [action]
    return next((a for a in actions or [] if isinstance(a, dict) and (a.get('kind') in DRAFTS or a.get('kind') == 'finish' and a.get('message'))), None)


def for_todos(db, rows, accounts):
    drafts, cleared = {}, set()
    for row in rows:
        action = draft_action(row['next_action'])
        if action:
            drafts[row['id']] = action.get('revision')
        elif not row['next_action']:
            cleared.add(row['id'])
    if cleared:
        # A send that leaves work to do clears its draft (keep_owed, wait_for_result). Retain only the latest
        # confirmation, never the outbox payload's words. A current draft always wins over this history.
        drafts.update(db.execute(
            "SELECT d.value,j.revision FROM json_each(?) d JOIN action_jobs j ON j.rowid=("
            "SELECT rowid FROM action_jobs WHERE suggestion_id=d.value AND status='sent' "
            "AND json_extract(payload,'$.kind') IN (SELECT value FROM json_each(?)) "
            "ORDER BY updated_at DESC,rowid DESC LIMIT 1)", (json.dumps(sorted(cleared)), json.dumps(DRAFTS))))
    states = outcomes(db, drafts, accounts)
    return {sid: states.get(sid, NOT_SENT) for sid in drafts if sid not in cleared or states.get(sid, {}).get('sent')}


def put_back_since(db, todo_id, at):
    """Whether Undo put a connected AI's rewrite (ask_for_changes) of this to-do's draft back since `at`: the draft it
    restores was revised away meanwhile, so a send canceled before that (by the rewrite, or earlier) no longer describes it."""
    return bool(db.execute("SELECT 1 FROM ai_writes WHERE node_id=? AND tool='ask_for_changes' AND undone_at IS NOT NULL "
                           "AND substr(undone_at,1,19)>=substr(?,1,19)", (todo_id, at)).fetchone())


def undo_until(job, at):
    """The initial voice/card hold, not a queued worker retry or a follow-up's spacing."""
    if can_undo_send(job, at) and (retry := job['retry_at']) and retry > at:
        if ai_send(job['source'], job['approval_id']):
            return retry  # earliest dispatch, not a deadline to undo
        hold = talk_live.UNDO_SECONDS
        delay = dt.datetime.fromisoformat(retry) - dt.datetime.fromisoformat(job['updated_at'])
        if round(delay.total_seconds()) == hold:
            return retry
    return None


def card_send(db, connection_id, todo_id, *, held=True, revision=None):
    """This connection's last card send, or its attempt on the given revision."""
    prefix = f'ai_card:{connection_id}:'
    row = db.execute(
        "SELECT approval_id,status,revision,source,error,updated_at,retry_at FROM action_jobs "
        "WHERE suggestion_id=? AND source='ai_card' AND substr(approval_id,1,?)=? AND (? IS NULL OR revision=?) "
        "ORDER BY updated_at DESC LIMIT 1", (todo_id, len(prefix), prefix, revision, revision)).fetchone()
    if not row:
        return None
    until = undo_until(row, timeutil.now())
    return {**dict(row), 'undo_until': until} if until or not held else None


def approved_send(db, connection_id, todo_id, revision=None):
    row = db.execute("SELECT approval_id,status,source,created_at,updated_at,retry_at FROM action_jobs "
                     "WHERE suggestion_id=? AND source=? AND approval_id GLOB ? AND (? IS NULL OR revision=?) "
                     "ORDER BY created_at DESC LIMIT 1",
                     (todo_id, f'ai:{connection_id}', f'ai_send:{connection_id}:*', revision, revision)).fetchone()
    return dict(row) if row else None


def outcomes(db, drafts, accounts):
    """Public facts only, for the already authorized to-dos and the exact drafts the caller shows."""
    drafts = {sid: revision for sid, revision in drafts.items() if revision}
    if not drafts:
        return {}
    jobs = {r['suggestion_id']: r for r in delivery_rows(db, drafts)}
    later = {r['suggestion_id']: r for r in db.execute(
        "SELECT s.suggestion_id,s.state,s.send_at,s.updated_at FROM json_each(?) d JOIN scheduled_sends s "
        "ON s.rowid=(SELECT rowid FROM scheduled_sends WHERE suggestion_id=d.key AND revision=d.value "
        "ORDER BY approved_at DESC,rowid DESC LIMIT 1)", (json.dumps(drafts),))}
    at = timeutil.now()
    result = {}
    for sid in drafts:
        job, schedule = jobs.get(sid), later.get(sid)
        shown = delivery_state(job, json.loads(job['payload']).get('kind'), accounts) if job else {}
        raw = shown.get('status')
        # Same precedence as the dashboard's todoSendPhase. Outlook can still be checking a job the worker accepted.
        if shown.get('snooze_status') in ('send_unconfirmed', 'confirming'):
            phase = 'not_confirmed'
        elif shown.get('retry_ok'):
            phase = 'failed'
        else:
            phase = {'sent': 'sent', 'done': 'sent', 'queued': 'sending', 'sending': 'sending',
                     'uncertain': 'not_confirmed', 'finish_uncertain': 'not_confirmed', 'failed': 'failed',
                     'blocked': 'failed', 'cancelled': 'cancelled', 'undone': 'cancelled',
                     'local_preparation': 'sending'}.get(raw, 'not_sent')
        if phase == 'sent':
            result[sid] = {'sent': True, 'sent_at': shown.get('sent_at') or job['updated_at']}
        elif schedule and schedule['state'] == 'waiting':
            result[sid] = {'sent': False, 'state': 'scheduled', 'send_at': schedule['send_at']}
        elif job and ai_send(job['source'], job['approval_id']) and can_undo_send(job, at):
            result[sid] = {'sent': False, 'state': 'waiting_to_send', 'undo_available': True}
            if (until := undo_until(job, at)):
                result[sid]['undo_until'] = until
        elif job and (until := undo_until(job, at)):
            result[sid] = {'sent': False, 'state': 'waiting_to_send', 'undo_until': until}
        else:
            if schedule and schedule['state'] == 'canceled' and (not job or schedule['updated_at'] > job['updated_at']):
                phase = 'cancelled'
            elif phase == 'cancelled' and job and put_back_since(db, sid, job['updated_at']):
                phase = 'not_sent'  # the draft as it was came back after that cancel: ready again, as its card shows it
            result[sid] = {'sent': False, 'state': phase}
    return result


def rewrite(app, change, action, description, started):
    """One turn on the lighter model used by Draft it for me. A reply keeps its subject."""
    from machine.help import chat as help_chat
    import model_service
    from machine import model_reply
    from machine.prompts import bias, draft_change
    from models import has_model

    stand_in = getattr(app, 'ask_model', None)  # sandbox and tests: (config, prompt)
    if not stand_in and not has_model(app.config, wait=False):
        raise ValueError('No AI is set up in The Machine to rewrite it. The owner can edit the draft there.')
    if stand_in:
        model, turn = None, lambda text: stand_in(app.config, text)
    else:
        model, thinking = app.search_ask_model()
        turn = lambda text: model_service.run(app.config, text, model, thinking, timeout=ai_access.CHANGE_SECONDS, purpose='ai_draft', asked=True)  # noqa: E731
    fixed = bool(action.get('in_reply_to') or action.get('thread_id'))
    old = next_actions.draft_text(action)
    try:
        text = draft_change.prompt(change, old, None if fixed else str(action.get('subject') or ''),
                                   bias.plain_writing(model), app.store.voice_text(['Email'], ai_access.CHANGE_VOICE),
                                   description, i18n.prompt_rule())
        started()
        subject, body, described, verbatim = draft_change.parse(turn(text))
    except (help_chat.Unavailable, model_reply.Unreadable) as error:
        logging.getLogger(__name__).info('draft change not written error=%s', type(error).__name__)
        raise ValueError('The Machine couldn\'t rewrite it just now. The draft is as it was; try again in a moment.') from None
    exact = body if verbatim and body in change else draft_change.exact_body(change)
    if described and (ai_access.has_code(described) or ai_access.readable(described) != described):
        described = None
    return (None if fixed else subject, exact if exact is not None else draft_change.restore_name(old, change, body),
            described, exact is not None)
