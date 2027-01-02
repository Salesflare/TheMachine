"""The owner's dashboard reaction: resolve it from a stored message and use that account's existing send path."""
import json
import re
import threading
import time
import uuid
from email.message import EmailMessage
from email.policy import SMTP
from email.utils import format_datetime

import i18n
from machine import mail_senders
import next_actions
from machine.sending import signal_send
from machine.sources import slack_api
from machine import emoji_names, feature_flags, reactions, reply_target
from machine.kinds import KINDS
from machine.owner_error import OwnerError
from machine.sources import browser_history
from machine.sources.connectors import teams_transport
from machine.shared_accounts import received
from machine.sources.reading import credential, gog_read
from timeutil import clock, now

LAYER = 2  # Stored message eligibility and the owner's write through the connected source

READ = 'https://www.googleapis.com/auth/gmail.readonly'
GMAIL = re.compile(r'[a-z0-9.]+@gmail\.com', re.I)
SLACK_SCOPE = 'reactions:write'
_granted = {}
_sending = tuple(threading.Lock() for _ in range(64))


def denied():
    return OwnerError(i18n.t('Reactions aren’t available on this message.'))


def mode(account, kind):
    """Known grants only. Short cache for the viewer; each write rechecks its own authentication."""
    found = KINDS.get(kind, {}).get('react') or 'none'
    if not account or received(account) or account.get('service') != kind.split('.')[0]:
        return 'none'
    service = account['service']
    if service == 'slack':
        return found if account.get('transport') == 'broker' and SLACK_SCOPE in slack_api.cached_scopes(account) else 'none'
    if service in ('whatsapp', 'signal', 'telegram'):
        return found if account.get('store') and account.get('identity_sha256') else 'none'
    return found


def slack_reconnect(account):
    """A Slack sign-in from before reactions:write was asked: its card says Reconnect to add reactions (no to-do, no push).
    Only once its scopes are known, and never for someone else's sign-in shared with a Fleet."""
    scopes = slack_api.cached_scopes(account) if account.get('transport') == 'broker' and not received(account) else ()
    return bool(scopes) and SLACK_SCOPE not in scopes


def allowed(config, account):
    """Account-level checks not available in a message row. Bound the cache to current connections."""
    service = account['service']
    if service == 'gmail' and not next_actions.mail_account(account):
        return False
    if service == 'linkedin':
        return linkedin_on(config)
    if service not in ('gmail', 'teams'):
        return True
    key = (str(config.get('database')), account['id'], account.get('transport'), account.get('email'), account.get('connected_at'))
    at = time.monotonic()
    if key in _granted and _granted[key][0] > at:
        return _granted[key][1]
    if len(_granted) >= 64:
        _granted.clear()
    try:
        ok = (bool(next_actions.granted_scopes(config, credential, account) & next_actions.SEND_SCOPES) if service == 'gmail'
              else 'ChatMessage.Send' in teams_transport(config).sender({'account_id': account['id']}).source.granted())
    except Exception:  # an unavailable sign-in should not break reading messages
        ok = False
    _granted[key] = (at + 60, ok)
    return ok


def linkedin_on(config):
    """On by default; only the bundled reader has the react command."""
    return feature_flags.on(config, 'linkedin_reactions') and config.get('linkedin_inbox', str(next_actions.LINKEDIN_INBOX)) == str(next_actions.LINKEDIN_INBOX)


def target(row, m, account):
    """One gate for the picker and write. Never takes a destination or account from the browser."""
    kind = row['kind']
    how = mode(account, kind)
    if how == 'none' or m.get('revoked') or m.get('sent_echo') or reactions.of(kind, m, row['body']):
        return None
    service, chat, mid = account['service'], str(m.get('chat_id') or ''), reactions.key_of(m)
    action = {'kind': service, 'mode': how, 'account_id': account['id'], 'chat_id': chat, 'message_id': mid}
    if service == 'gmail':
        own = str(account.get('email') or '').lower()
        sender = mail_senders.addresses(m.get('from'))
        to = mail_senders.addresses(m.get('to'))
        # Only direct consumer Gmail mail: no mailing lists, hidden address, alias, reply redirected elsewhere,
        # protected mail or Workspace policies that we cannot verify. Rechecked against the message in Gmail.
        if (not GMAIL.fullmatch(own) or len(sender) != 1 or not GMAIL.fullmatch(sender[0][1])
                or sender[0][1].replace('.', '') == own.replace('.', '') or len(to) != 1 or to[0][1] != own):
            return None
        mid = str(m.get('message-id') or '')
        if (any(m.get(k) for k in ('bcc', 'cc', 'list_id', 'list_unsubscribe', 'unreadable', 'reaction_protected', 'bounce'))
                or set(m.get('labels') or ()) & {'DRAFT', 'SENT', 'SPAM', 'TRASH'}
                or (m.get('reply-to') and mail_senders.addresses(m['reply-to']) != sender)
                or not next_actions.MESSAGE_ID.fullmatch(mid) or not m.get('thread_id')):
            return None
        action.update(kind='email', thread_id=m['thread_id'], source_id=row['source_id'], in_reply_to=mid,
                      subject=reply_target.reply_subject(row['title']), to=[sender[0][1]])
        action['from'] = own
    elif service == 'slack':
        channel = str(m.get('channel_id') or '')
        if not re.fullmatch(r'[CDG][A-Z0-9]{6,20}', channel) or not reply_target.SLACK_TS.fullmatch(mid):
            return None
        action['channel_id'] = channel
    elif service == 'whatsapp':
        from machine.sources.whatsapp import WHATSAPP_JID
        peer = str(m.get('sender_id') or '')
        if not re.fullmatch(WHATSAPP_JID, chat) or not re.fullmatch(r'[A-Za-z0-9_.:-]{1,128}', mid):
            return None
        if chat.endswith('@g.us') and not m.get('from_me') and not re.fullmatch(WHATSAPP_JID, peer):
            return None
        action.update(own=m.get('from_me') is True, sender_id=peer if re.fullmatch(WHATSAPP_JID, peer) else '')
    elif service == 'telegram':
        if not re.fullmatch(r'-?\d{1,20}', chat) or not mid.isdecimal():
            return None
    elif service == 'signal':
        from machine.chat_stores import signal_store
        author, _, sent = mid.rpartition(':')
        if not signal_store.re_chat(chat) or not (author == 'me' or signal_store.re_person(author)) or not sent.isdecimal():
            return None
        action['quote'] = {'author': author, 'sent_at': int(sent)}
    elif service == 'teams':
        if m.get('chat_kind') not in ('oneOnOne', 'group', 'meeting') or not chat or not mid:
            return None
    elif service == 'linkedin':
        # Both in the mailbox the message was read from; the reader checks that mailbox is the signed-in one
        conversation = str(m.get('conversation_id') or '')
        box = re.fullmatch(r'urn:li:msg_conversation:\((urn:li:fsd_profile:[\w-]+),[\w=+/-]+\)', conversation)
        if not box or not re.fullmatch(r'urn:li:msg_message:\(' + re.escape(box[1]) + r',[\w=+/-]+\)', mid):
            return None
        action['conversation_id'] = conversation
    return action


def history(db, account_id, event_id):
    """Recent dashboard confirmations or unknown sends for this message, via the existing account/source index."""
    prefix = f'owner-reaction:{event_id}:'
    return [json.loads(r['metadata'])['owner_reaction'] for r in db.execute(
        'SELECT metadata FROM events WHERE account_id=? AND source_id GLOB ? AND deleted=0 ORDER BY id DESC LIMIT 30',
        (account_id, prefix + '*'))]


def remember(store, row, action, job, emoji, previous, result):
    """Observed provider outcome, linked to the owner input and its exact message. Kept and exported as evidence;
    no conversation ID, so it does not become a second reaction from the connector's next read."""
    fact = {'event_id': row['id'], 'at': now(), 'emoji': emoji, 'previous': previous, 'outcome': 'sent' if result.get('message_id')
            else 'refused' if result.get('rejected') else 'unknown', 'receipt': result.get('message_id')}
    store.commit_page(row['account_id'], None, [{'account_id': row['account_id'], 'kind': row['kind'], 'title': '', 'body': '', 'occurred_at': fact['at'],
        'source_id': f"owner-reaction:{row['id']}:{job['id']}", 'deleted': False,
        'metadata': {'reaction': reactions.mark(action['message_id'], emoji), 'from_me': True, 'owner_reaction': fact}}], record_sync=False)
    return fact


def mail_bytes(action, job, emoji):
    from machine.sources.gmail import REACTION_PART
    msg = EmailMessage(policy=SMTP)
    for k, value in {'From': action['from'], 'To': ', '.join(action['to']), 'Subject': action['subject'],
                     'Message-ID': job['rfc_message_id'], 'Date': format_datetime(clock()),
                     'In-Reply-To': action['in_reply_to'], 'References': action['in_reply_to']}.items():
        msg[k] = value
    msg.set_content(emoji)
    msg.add_alternative(json.dumps({'version': 1, 'emoji': emoji}, ensure_ascii=False), subtype=REACTION_PART.split('/')[1])
    msg.add_alternative(f'<p>{emoji}</p>', subtype='html')  # emoji is one of the fixed, allowed choices
    return msg.as_bytes()


def gmail_send(config, row, account, action, job, emoji):
    from machine.sources.gmail import message_event
    sender = next_actions.EmailTransport(config, credential, gog_read)
    sender.preflight(action)
    # Fetch the current original; this catches a changed or incomplete saved reading before any write.
    raw = gog_read(config, account, 'gmail', 'v1', 'gmail.users.messages.get',
                   {'userId': 'me', 'id': row['source_id'], 'format': 'full'}, READ)
    current = raw and message_event(account, raw, config)
    verified = current and target(current, current['metadata'], account)
    fields = ('source_id', 'to', 'subject', 'thread_id', 'in_reply_to')
    if not verified or any(action[k] != verified[k] for k in fields):
        raise denied()
    # One from this dashboard per message. Check Gmail's sent thread too, including reactions sent elsewhere.
    thread = gog_read(config, account, 'gmail', 'v1', 'gmail.users.threads.get',
                      {'userId': 'me', 'id': action['thread_id'], 'format': 'full'}, READ)
    if not isinstance(thread.get('messages'), list) or any(
            'SENT' in (m.get('labelIds') or ()) and reactions.of(row['kind'], e['metadata'])
            and reactions.of(row['kind'], e['metadata'])['to'] == action['message_id']
            for m in thread['messages'] if (e := message_event(account, m, {}))):
        raise denied()
    return sender.gmail_raw(account, mail_bytes(action, job, emoji), action['thread_id'])


def dispatch(config, row, account, action, job, emoji, previous):
    channel = account['service']
    if channel == 'gmail':
        return gmail_send(config, row, account, action, job, emoji)
    if channel == 'slack':
        return next_actions.SlackTransport(config, credential).react(action, emoji, previous)
    if channel == 'teams':
        return teams_transport(config).sender(action).react(action['chat_id'], action['message_id'], emoji, previous)
    if channel == 'linkedin':
        if not linkedin_on(config):
            raise denied()
        return next_actions.LinkedInTransport(config).react(action, job, emoji, previous)
    transport = {'whatsapp': next_actions.WhatsAppTransport, 'telegram': next_actions.TelegramTransport,
                 'signal': signal_send.SignalTransport}[channel](config)
    transport.preflight(action)
    return transport.react(action, job, emoji, previous)


def send(app, args, owner_dashboard):
    if not owner_dashboard:
        raise OwnerError(i18n.t('Only the owner can react from the dashboard.'))
    event, emoji, previous = args.get('event'), args.get('emoji'), args.get('previous', '')
    if (type(event) is not int or emoji not in ('', *reactions.CHOICES) or not isinstance(previous, str)
            or (previous and previous not in reactions.CHOICES and not reactions.REMOVABLE.fullmatch(previous) and not emoji_names.code(previous)) or not (emoji or previous)):
        raise denied()
    lock = _sending[event % len(_sending)]
    if not lock.acquire(blocking=False):
        raise OwnerError(i18n.t('Another reaction is still sending.'))
    try:
        return send_one(app, event, emoji, previous)
    finally:
        lock.release()


def send_one(app, event, emoji, previous):
    with app.store.connect() as db:
        row = db.execute('SELECT * FROM events WHERE id=? AND deleted=0 AND ' + browser_history.SHOWN.format(e='events'), (event,)).fetchone()
        account = row and next((a for a in app.config['accounts'] if a['id'] == row['account_id']), None)
        action = row and target(row, json.loads(row['metadata']), account)
        if not action:
            raise denied()
        if previous.startswith(':') and action['kind'] != 'slack':
            raise denied()
        kept = history(db, account['id'], event)
    if action['mode'] == 'mail' and (not emoji or previous or any(k['outcome'] != 'refused' for k in kept)):
        raise denied()
    job = {'id': uuid.uuid4().hex, 'rfc_message_id': f'<reaction.{uuid.uuid4().hex}@{account.get("email", "owner@machine.invalid").split("@")[-1]}>'}
    try:
        result = dispatch(app.config, row, account, action, job, emoji, previous)
    except OwnerError:
        raise denied() from None
    except Exception:  # provider details can contain account or message data
        result = {}
    fact = remember(app.store, row, action, job, emoji, previous, result)
    if fact['outcome'] == 'unknown':
        raise OwnerError(i18n.t('Reaction not confirmed. Check in the original app.'))
    if fact['outcome'] == 'refused':
        raise OwnerError(i18n.t('Couldn’t change the reaction.'))
    return {'at': fact['at']}
