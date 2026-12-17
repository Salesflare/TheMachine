"""Send an email draft from a connected AI, on a card press or after approval in chat."""
import datetime as dt
import json
import threading
import uuid

import ai_access
import i18n
import next_actions
import talk_live
import timeutil
from machine import action_basis, mail_quotes
from machine.app import ai_drafts
from machine.cards import card_draft
from machine.config import LOG
from machine.dashboard_link import dashboard_link
from machine.owner_error import OwnerError

PER_HOUR = 5
APPROVAL_CHARS = 300
REVIEW = 'Open the draft in The Machine to review and send it.'


def shown_row(app, db, tid):
    from machine.delivery.deliver import CARD_ROWS, shown_rows
    row = db.execute(shown_rows(db, CARD_ROWS), (json.dumps([tid]),)).fetchone()
    if row:
        row = dict(row)
        row.update(app.store.suggestion_result(row, db))
    return row


def sendable(app, row):
    """The same single, fully shown email for either way of sending. Return the first reason it cannot go."""
    a = app.ai_draft_action(row.get('next_action')) if row else None
    if not a or a.get('kind') != 'email':
        return None, 'Only a ready email draft can be sent from here.'
    for keys, why in ((('cc', 'bcc'), 'This draft has Cc or Bcc recipients.'),
                      (('attachments', 'files'), 'This draft has attachments.'),
                      (('to_options',), 'Someone still needs to choose the recipient.')):
        if any(a.get(k) for k in keys):
            return None, why
    if mail_quotes.forwarding(a):
        return None, 'This draft forwards a message that is not shown here.'
    to = a.get('to') if isinstance(a.get('to'), list) else []
    if not to or len(to) > 10 or not all(ai_access.EMAIL.fullmatch(str(x)) for x in to):
        return None, 'The full recipient list cannot be shown here.'
    body, subject = next_actions.draft_text(a), str(a.get('subject') or '')
    if app.ai_hides(a):
        return None, 'Part of the draft is hidden, such as a code.'
    shown = card_draft(row)
    if not shown or shown['action'].get('revision') != a.get('revision'):
        return None, 'There is no single ready email to send.'
    if not shown['full'] or len(body) > 8000 or len(subject) > 300:
        return None, 'This draft is too long to show in full here.'
    return a, None


def _confirm(app, tid, revision, approval, source, **kwargs):
    try:
        return app.store.confirm_action(tid, revision, approval, source, **kwargs)
    except OwnerError as error:
        raise (ai_access.TodoChanged if error.field == 'todo_changed' else ValueError)(str(error)) from None


def todo(app, connection, tid):
    with app.store.connect() as db:
        row = app.ai_todo_row(db, tid, *app.ai_accounts(connection))
        item = app.ai_todo(row, full=True, state=app.ai_states(db, [row])[tid], marks=app.ai_marks(db, [row])[tid])
    return item, i18n.t('“{}”', row['title'][:80])


def card(app, connection, args):
    """The existing press path and its existing hold, including a new press after Undo."""
    tid, revision = args['id'], args['revision']
    with app.store.connect() as db:
        app.ai_todo_row(db, tid, *app.ai_accounts(connection), refuse=True)
        action, _ = sendable(app, shown_row(app, db, tid))
    if not action or action['revision'] != revision:
        raise ai_access.TodoChanged('This draft changed or is no longer ready. Look at it again, then press Send.')
    approval = f"ai_card:{connection['id']}:{uuid.uuid4().hex}"
    result = _confirm(app, tid, revision, approval, 'ai_card', hold=talk_live.UNDO_SECONDS)
    if result.get('duplicate'):
        with app.store.connect() as db:
            again = ai_drafts.card_send(db, connection['id'], tid)
        if not again or again['approval_id'] != approval:
            raise ai_access.TodoChanged('This draft was sent already.')
    item, summary = todo(app, connection, tid)
    phase = item.get('draft', {}).get('state')
    item.update(sending=phase in ('waiting_to_send', 'sending'),
                **({'undo_seconds': talk_live.UNDO_SECONDS} if phase == 'waiting_to_send' else {}))
    return item, summary


def send(app, connection, args):
    if args.get('_card_send'):
        return card(app, connection, args)
    cid, tid, revision = connection['id'], args['id'], args['revision']
    source, approval_id = f'ai:{cid}', f'ai_send:{cid}:{uuid.uuid4().hex}'
    words = args.get('approval') or ''
    summary = {}

    def check(db):
        current = ai_access.held(db, connection)
        if not ai_access.model_send_enabled(current):
            url = dashboard_link(app.config, f'#ai={cid}')
            link = f' ({url})' if url else ''
            raise ai_access.Refused('Press Send on the to-do in the chat or in The Machine, or turn on '
                                    f'Send when I say so for this connection{link}.', 'Send when I say so is off')
        if not current['messages']:
            raise ai_access.Refused(ai_access.refusal('messages'), i18n.t(ai_access.REFUSED['messages']))
        if not words.strip() or len(words) > APPROVAL_CHARS:
            raise ValueError('Give the owner’s exact words approving this send in this chat (1 to 300 characters).')
        ids, want = app.ai_accounts(current)
        row = app.ai_todo_row(db, tid, ids, want, refuse=True)
        read = db.execute('SELECT 1 FROM ai_draft_reads WHERE connection_id=? AND todo_id=? AND revision=? AND at>=?',
                          (cid, tid, revision, ai_access.stamp(ai_access._now() - ai_access.DRAFT_READ_AGE))).fetchone()
        if not read:
            raise ai_access.TodoChanged('Read the current draft with get_todo, show or read it to the owner, then ask again.')
        summary.update(title=row['title'], name=current['name'])
        a = app.ai_draft_action(row['next_action'])
        if a and a.get('revision') != revision:
            raise ai_access.TodoChanged('This draft changed. Read it again, then ask the owner to approve the new draft.')
        if a and a.get('kind') == 'email' and a.get('account_id') not in ids:
            raise ai_access.Refused('The sender is outside this connection’s area. ' + REVIEW,
                                    i18n.t('Refused: outside this connection’s area'))
        delivery = ai_drafts.outcomes(db, {tid: revision}, app.store.accounts)[tid]
        if delivery != ai_drafts.NOT_SENT:
            return {'delivery': delivery}
        action, why = sendable(app, shown_row(app, db, tid))
        if not action:
            raise ValueError(f'{why} {REVIEW}')
        if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','sending','uncertain','finish_uncertain') "
                      "UNION ALL SELECT 1 FROM scheduled_sends WHERE suggestion_id=? AND state='waiting' LIMIT 1", (tid, tid)).fetchone():
            raise ValueError('Another send for this to-do is already waiting or unconfirmed. Check get_todo.')
        recent = db.execute("SELECT created_at FROM decisions WHERE id GLOB ? AND created_at>? "
                            "ORDER BY created_at DESC LIMIT ?", (f'ai_send:{cid}:*',
                                                                (timeutil.clock() - dt.timedelta(hours=1)).isoformat(), PER_HOUR)).fetchall()
        if len(recent) == PER_HOUR:
            again = (dt.datetime.fromisoformat(recent[-1]['created_at']) + dt.timedelta(hours=1)).isoformat()
            raise ValueError(f'This connection can send {PER_HOUR} drafts an hour. Try again at {again}.')
        return None

    result = _confirm(app, tid, revision, approval_id, source, check=check, hold=action_basis.AI_SEND_HOLD,
                      basis=action_basis.ai_approval(connection, approval_id, words))
    queued = 'delivery' not in result and not result.get('duplicate')
    if queued:
        with app.store.connect() as db:
            delivery = ai_drafts.outcomes(db, {tid: revision}, app.store.accounts)[tid]
        threading.Thread(target=notice, args=(app, tid, summary['name'], approval_id), daemon=True).start()
    else:
        delivery = result.get('delivery') or ai_drafts.NOT_SENT
    until = delivery.get('undo_until')
    note = (f'Queued for {until}. Use undo_change with this revision before then to cancel. ' if until else '')
    note += 'Use get_todo to check when delivery is confirmed.'
    return {'id': tid, 'revision': revision, 'draft': delivery, 'note': note}, i18n.t('“{}”', summary['title'][:80])


def notice(app, tid, name, approval_id):
    """Best effort, with the owner's Results and questions preferences."""
    from machine.delivery.push import push_send, web_devices
    import security_levels
    try:
        with app.store.connect() as db:
            show = security_levels.notify_text(db, True)
            subscriptions = web_devices(db) if app.config.get('dashboard_host') else []
        title = i18n.t('Email queued by {}', name) if show else i18n.t('Email queued by a connected AI')
        body = i18n.t('Open the to-do to undo this send within 30 seconds.')
        tag = 'ai-send-' + tid
        push_send(app.store, app.config, subscriptions,
                  {'title': title, 'body': body, 'url': dashboard_link(app.config, '#chat=' + tag), 'tag': tid,
                   'actions': [{'action': 'undo_send', 'title': i18n.t('Undo')}], 'approval': approval_id,
                   '_app_tag': tag}, 'ai-send', kind='result', held=True)
    except Exception as error:
        LOG.warning('AI send notice error=%s', type(error).__name__)
