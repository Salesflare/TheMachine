"""Answering a Messenger or Instagram chat through its notification on the owner's phone (machine/sources/phone_threads.py):
one owner-approved text, through the notification's own reply action, as if typed there. check() validates a draft
(next_actions.validate); PhoneReplyTransport leaves an approved one for the phone the chat came in on, wakes it, and
waits for what the phone says came of it. It counts as sent only once Android handed it to the app's reply action.

An answer can only go out while the chat's notification still shows on the phone, and when the app gives the chat no id
of its own, while it still holds the message answered (PhoneChats.holds: someone of the same name may have taken it over). Gone (read, or swiped away), nothing
is sent and the to-do says so, with the app to open instead. A reply the phone took and never answered for stays
unconfirmed and is never sent again (imessage_send.Outbox)."""
import contextlib
import json
import re

import i18n
from machine import kinds
from machine.owner_error import OwnerError
from machine.sending.imessage_send import Outbox
from machine.sources import phone_threads
from machine.step_labels import to_shown

SENDS = tuple(service for service, _ in phone_threads.APPS.values())
APP_URLS = dict(phone_threads.APPS.values())
FIELDS = {'kind', 'label', 'account_id', 'chat_id', 'to_name', 'body'}
MAX_LENGTH = 2000
CHAT_ID = re.compile(r'pn:[0-9a-f]{32}')
JOB_ID = re.compile(r'[A-Za-z0-9_.:-]{1,120}')
# What the phone says came of a reply (PhoneChats.Outcome)
OUTCOMES = ('accepted', 'gone', 'no_reply', 'refused', 'off', 'away', 'unknown')


def name(kind):
    return kinds.SENDS[kind]['name']


def said(kind, code):
    """A reply that didn't go out, as its to-do says it; the page adds a link to the app (app_url)."""
    app = name(kind)
    if code == 'gone':
        return i18n.t('The {} notification is gone from your phone, so this answer can’t go out from here. Nothing was sent.', app)
    if code == 'no_reply':
        return i18n.t('This {} notification can’t be answered from here. Nothing was sent.', app)
    if code == 'off':
        return i18n.t('Answering {} chats is off on your phone. Nothing was sent. Turn it on in The Machine app, under Connections.', app)
    if code in ('offline', 'away'):
        return i18n.t('Your phone didn’t respond, so nothing was sent. Open The Machine on it and tap Send again.')
    return i18n.t('{} didn’t take this answer. Nothing was sent.', app)


def chats(db, event_ids, group):
    """The phone chats among a to-do's own messages, for check: {chat_id: {account_id, kind, name, group,
    answers: their newest message there, which a reply is an answer to}}."""
    out = {}
    for kind, account, meta, at in db.execute('SELECT e.kind,e.account_id,e.metadata,e.occurred_at FROM events e JOIN json_each(?) ids ON ids.value=e.id '
                                          'WHERE e.kind IN (SELECT value FROM json_each(?)) ORDER BY e.occurred_at', (event_ids, json.dumps(phone_threads.KINDS))):
        m = json.loads(meta)
        if m.get('chat_id'):
            answers = out.get(m['chat_id'], {}).get('answers') if m.get('from_me') else {'at_ms': phone_threads.at_ms(at), 'sender': m.get('sender_key') or ''}
            out[m['chat_id']] = {'account_id': account, 'kind': kinds.KINDS[kind]['send'], 'name': m.get('chat_name') or '', 'group': group(kind, m),
                                 'answers': answers}
    return out


def check(value, config, phone_chats):
    """A Messenger or Instagram draft as the to-do keeps it: a chat from this to-do's own messages."""
    app = name(value['kind'])
    if set(value) - FIELDS:
        raise OwnerError(f'Unsupported {app} fields; plain text only, no files')
    if not phone_threads.on(config):
        raise OwnerError(f'Answering {app} chats isn’t turned on here')
    result = {'kind': value['kind']}
    if value.get('label'):
        if value['label'] != 'Send' and not str(value['label']).startswith('Send '):
            raise OwnerError(f'{app} button labels must say Send, such as Send reply')
        result['label'] = value['label']
    chat = (phone_chats or {}).get(str(value.get('chat_id') or ''))
    if not chat or chat['kind'] != value['kind'] or chat['account_id'] != value.get('account_id'):
        raise ValueError(f'Send only in an existing {app} chat: one from this task’s own messages (its metadata.chat_id)')
    result.update(account_id=chat['account_id'], chat_id=str(value['chat_id']), to_name=chat['name'] or f'{app} chat', max_length=MAX_LENGTH,
                  app_url=APP_URLS[value['kind']],  # where the to-do sends the owner when it can't go out from here
                  **({'answers': chat['answers']} if chat.get('answers') else {}))
    to_shown(result, chat)
    body = value.get('body')
    if not isinstance(body, str) or not body.strip() or len(body) > MAX_LENGTH or '\x00' in body:
        raise OwnerError(f'Provide the concrete {app} message, at most {MAX_LENGTH} characters')
    result['body'] = body.strip()
    return result


class PhoneOutbox(Outbox):
    """Replies waiting for a phone's next upload, by phone: in memory, each handed over once (imessage_send.Outbox)."""

    def answer(self, device, job, outcome):
        with self.lock:
            item = self.items.get(job)
            if not item or item['account'] != device or not item['taken'] or outcome not in OUTCOMES:
                return False
            item['result'] = ({'message_id': job} if outcome == 'accepted' else {} if outcome == 'unknown' else {'rejected': outcome})
            item['done'].set()
            self.items.pop(job)
            return True


OUTBOX = PhoneOutbox()


def replied(batch):
    """What a phone's upload says came of the replies it took: [(job, outcome)]. ValueError: malformed."""
    found = batch.get('replied', [])
    if not isinstance(found, list) or len(found) > 20:
        raise ValueError('replied')
    out = []
    for r in found:
        if not isinstance(r, dict) or not JOB_ID.fullmatch(str(r.get('id') or '')) or r.get('outcome') not in OUTCOMES:
            raise ValueError('replied')
        out.append((r['id'], r['outcome']))
    return out


class PhoneReplyTransport:
    WAIT = 120  # seconds a send waits for the phone's word; one it hasn't taken after Outbox.TAKE never goes

    def __init__(self, config, store, wake=None, outbox=OUTBOX):
        self.config, self.store, self.wake, self.outbox = config, store, wake, outbox

    def chat(self, action):
        with self.store.connect() as db:
            found = phone_threads.newest(db, action['account_id'], action['chat_id'])
            phone = found and db.execute('SELECT replies FROM phone_devices WHERE id=? AND ended_at IS NULL',
                                         (found['metadata'].get('phone'),)).fetchone()
        return (found or {}).get('metadata') or {}, phone

    def preflight(self, action):
        if action['kind'] not in SENDS or not CHAT_ID.fullmatch(str(action.get('chat_id') or '')):
            raise OwnerError('Only an owner-approved Messenger or Instagram message can go out through the phone')
        if not phone_threads.on(self.config):
            raise OwnerError(said(action['kind'], 'off'))
        chat, phone = self.chat(action)
        code = ('offline' if not phone else 'off' if phone['replies'] != 'on' else 'gone' if not chat.get('is_active')
                else 'no_reply' if not chat.get('can_reply') else None)
        if code:
            raise OwnerError(said(action['kind'], code))

    def send(self, action, job, *, mirror_wait=None):
        chat, _ = self.chat(action)
        item = self.outbox.put(chat['phone'], job['id'], action['chat_id'], action['body'], **(action.get('answers') or {}))
        if self.wake:
            self.wake()
        with mirror_wait or contextlib.nullcontext():
            result = self.outbox.wait(job['id'], item, self.WAIT)
        # the phone gives no id of its own: the job's, by which sent_echo knows there is none (sent_key)
        return {'message_id': f"{action['kind']}:{result['message_id']}"} if result.get('message_id') else result

    def reconcile(self, action, job):
        """Nothing to look it up by: a reply the phone never answered for stays unconfirmed. The owner's own message, once
        the notification shows it, comes in as any other."""
        return {}
