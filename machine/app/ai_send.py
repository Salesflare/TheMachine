"""Send an email draft from a connected AI, on a card press or after approval in chat."""
import datetime as dt
import json
import threading
import uuid

from machine import ai_access
import i18n
import next_actions
from machine import talk_live
import timeutil
from machine import action_basis, mail_quotes
from machine.app import ai_drafts
from machine.cards import card_draft
from machine.config import LOG
from machine.dashboard_link import dashboard_link
from machine.owner_error import OwnerError
from machine.sources.reading import credential, gog_read

PER_HOUR = 5
APPROVAL_CHARS = 300
REVIEW = 'Open the draft in The Machine to review and send it.'
CHANGED = 'This draft changed. Read it again, then ask the owner to approve the new draft.'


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
    if a.get('part'):
        return None, 'Each message of this to-do is read and sent in The Machine.'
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


def draft_pin(action):
    """Pin the serialized email, not private draft advice or dashboard display state."""
    return ai_access.digest(json.dumps({k: v for k, v in action.items() if k != 'response_options'}, sort_keys=True))


def approval_revision(revision, pin):
    return revision + ':' + ai_access.digest(pin)


def allowed_areas(app, row, action):
    areas = []
    for area in ai_access.AREAS:
        ids, want = app.ai_accounts({'area': area})
        if action.get('account_id') in ids and app.ai_visible(row['account_ids'], ids, want, row['area']):
            areas.append(area)
    return areas


def approval_view(app, connection, tid, read_action, draft):
    """Only get_todo grants an approval read, with everything the owner must review."""
    with app.store.connect() as db:
        row = shown_row(app, db, tid)
        view, why = sendable(app, row)
        action = app.ai_draft_action(row['next_action']) if view else None
    if not action or draft_pin(action) != draft_pin(read_action):
        return {'send_refused': f'{why or CHANGED} {REVIEW}'}
    if connection['area'] not in allowed_areas(app, row, action):
        return {'send_refused': f'The sender is outside this connection’s area. {REVIEW}'}
    try:
        mail = next_actions.EmailTransport(app.config, credential, gog_read)
        account = mail.account(action)
        sender = action['from']
        signature = mail.signature(action, account, strict=True) if action.get('signature') else ''
        if len(signature) > ai_access.BODY_MAX or not ai_access.EMAIL.fullmatch(sender):
            return {'send_refused': REVIEW}
        text = next_actions.signature_text(signature)
        quote = mail_quotes.quote_tail(action).lstrip('\n')
        if (signature and not text or len(text) + len(quote) + len(draft['text']) > 8000 or
                any(ai_access.has_code(x) or ai_access.readable(x) != x for x in (signature, text, quote))):
            return {'send_refused': REVIEW}
    except Exception as error:
        LOG.info('AI approval preview error=%s', type(error).__name__)
        return {'send_refused': REVIEW}
    pin = draft_pin(action) + ':' + ai_access.digest(signature)
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        try:
            current = ai_access.held(db, connection)
        except ai_access.Refused:
            return {'send_refused': REVIEW}
        row = db.execute('SELECT status,next_action,area,account_ids FROM suggestions WHERE id=?', (tid,)).fetchone()
        latest = next_actions.selected(row['next_action'], action['revision']) if row and row['status'] == 'prepared' else None
        if (not latest or draft_pin(latest) != draft_pin(action) or not ai_access.send_granted(current) or
                current['area'] not in allowed_areas(app, row, latest)):
            return {'send_refused': REVIEW}
        ai_access.record_draft_read(db, current, tid, pin)
    return {'from': sender, 'signature': ai_access.untrusted(text, 'messages'), 'quote': ai_access.untrusted(quote, 'messages'),
            'approval_revision': approval_revision(action['revision'], pin)}


def _confirm(app, tid, revision, approval, source, **kwargs):
    try:
        return app.store.confirm_action(tid, revision, approval, source, **kwargs)
    except OwnerError as error:
        raise (ai_access.TodoChanged if error.field == 'todo_changed' else ValueError)(str(error)) from None


def todo(app, connection, tid):
    with app.store.connect() as db:
        row = app.ai_todo_row(db, tid, *app.ai_accounts(connection))
        item = app.ai_todo(row, full=True, connection=connection, state=app.ai_states(db, [row])[tid], marks=app.ai_marks(db, [row])[tid])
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
    cid, tid = connection['id'], args['id']
    requested = args['revision']
    revision = requested.partition(':')[0]
    source, approval_id = f'ai:{cid}', f'ai_send:{cid}:{uuid.uuid4().hex}'
    words = args.get('approval') or ''
    summary = {}
    basis = action_basis.ai_approval(connection, approval_id, words)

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
        summary.update(title=row['title'])
        a = app.ai_draft_action(row['next_action'])
        if a and a.get('revision') != revision:
            raise ai_access.TodoChanged(CHANGED)
        if a and a.get('kind') == 'email' and a.get('account_id') not in ids:
            raise ai_access.Refused('The sender is outside this connection’s area. ' + REVIEW,
                                    i18n.t('Refused: outside this connection’s area'))
        delivery = ai_drafts.outcomes(db, {tid: revision}, app.store.accounts)[tid]
        if delivery != ai_drafts.NOT_SENT:
            return {'delivery': delivery}
        action, why = sendable(app, shown_row(app, db, tid))
        if not action:
            raise ValueError(f'{why} {REVIEW}')
        read = db.execute('SELECT revision FROM ai_draft_reads WHERE connection_id=? AND todo_id=? AND at>=?',
                          (cid, tid, ai_access.stamp(ai_access._now() - ai_access.DRAFT_READ_AGE))).fetchone()
        action_hash, _, signature_hash = read[0].partition(':') if read else ('', '', '')
        if not signature_hash:
            raise ai_access.TodoChanged('Read the current draft with get_todo, show or read it to the owner, then ask again. ' + REVIEW)
        if action_hash != draft_pin(a) or requested != approval_revision(revision, read[0]):
            raise ai_access.TodoChanged(CHANGED)
        basis.update(pin=read[0], areas=allowed_areas(app, row, a))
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

    result = _confirm(app, tid, revision, approval_id, source, check=check, hold=action_basis.AI_SEND_HOLD, basis=basis)
    queued = 'delivery' not in result and not result.get('duplicate')
    if queued:
        with app.store.connect() as db:
            delivery = ai_drafts.outcomes(db, {tid: revision}, app.store.accounts)[tid]
        threading.Thread(target=notice, args=(app, tid, approval_id), daemon=True).start()
    else:
        delivery = result.get('delivery') or ai_drafts.NOT_SENT
    until = delivery.get('undo_until')
    note = (f'Queued until at least {until}. ' if until else '')
    if delivery.get('undo_available'):
        note += 'Use undo_change with this revision to cancel until the send starts. '
    note += 'Use get_todo to check when delivery is confirmed.'
    return {'id': tid, 'revision': requested, 'draft': delivery, 'note': note}, i18n.t('“{}”', summary['title'][:80])


def notice(app, tid, approval_id):
    """Best effort, with the owner's Results and questions preferences."""
    from machine.delivery.push import ai_send_channels, ai_send_notice, push_reach, push_send
    from machine.delivery.telegram import fleet_telegram
    from machine import notify
    tag = action_basis.AI_SEND_TAG + tid
    url = dashboard_link(app.config, '#chat=' + tag)
    with app.store.connect() as db:
        payload = ai_send_notice(db, tag, approval_id)
        if not payload:
            return
        channels = ai_send_channels(app.config, db)
    for channel in ('telegram', 'push', 'email'):
        if not channels[channel]:
            continue
        try:
            if channel == 'telegram':
                fleet_telegram(app.config, {'text': payload['title'], 'buttons': [[{'text': i18n.t('Open to undo'), 'url': url}]] if url else []})
            elif channel == 'push':
                subscriptions, _ = push_reach(app.store, app.config, 'result')
                push_send(app.store, app.config, subscriptions, {**payload, 'url': url, 'approval': approval_id,
                          'actions': [{'action': 'undo_send', 'title': i18n.t('Undo')}]}, tag, kind='result', held=True)
            elif target := app.notify_mail_target():
                notify.mail(*target, payload['title'], '\n\n'.join(filter(None, (payload['body'], url))), delivery=ai_access.digest(approval_id)[:32])
        except Exception as error:
            LOG.warning('AI send notice %s error=%s', channel, type(error).__name__)
