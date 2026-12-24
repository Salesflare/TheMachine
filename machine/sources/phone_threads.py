"""Messenger and Instagram chats from the phone's notifications (docs/sources.md, Chats from notifications). Android
keeps a chat notification's own message list (MessagingStyle: each message's words, time and sender, the owner's own
included), and The Machine app sends it with the notification (mobile PhoneChats.java) while the `phone_chats` flag is
on. Each message is one event of its own kind, on the phone's account, so a chat reads and is answered like any other.

- chat_id: from the app's own conversation id when Android has one, else from the phone, the notification and the
  chat's name. The phone works out the same id (PhoneChats.chatId) to find the chat's live notification again, so an
  answer only ever goes into the chat it was written for.
- A message is one event however often its notification is shown again (source_id), and one that came in before as a
  plain notification is not stored again (told).
- The newest message says whether its notification still shows (is_active): only then can an answer go out
  (machine/sending/phone_reply.py)."""
import datetime as dt
import hashlib
import json

import message_seal
from machine import feature_flags
from machine.sources import phone_chats
from machine.sources.android import ONE_TIME_CODE, android_app_name
from timeutil import clock

FLAG = 'phone_chats'
# package -> (service: its kind '<service>.message' and its send, where the owner opens the chat)
APPS = {'com.facebook.orca': ('messenger', 'https://www.messenger.com/'),
        'com.instagram.android': ('instagram', 'https://www.instagram.com/direct/inbox/')}
KINDS = tuple(f'{service}.message' for service, _ in APPS.values())
MESSAGES_MAX, ID_MAX, NAME_MAX, TEXT_MAX = 50, 512, 200, 2000
AHEAD_MS = 3600 * 1000  # as phone_app.AHEAD_MS
TOLD_DAYS = 3  # a plain notification this recent may hold a message its chat now brings again
COVERAGE = 'Messages in the notifications the phone shows while The Machine app has notification access; older ones and files stay out.'
# What changes on a message without it saying anything new: never a new version (Store.commit_page)
FACTS = ('is_active', 'can_reply', 'notification_key_hash', 'last_notification_event_ms', 'last_notification_event_id')


def on(config):
    return feature_flags.on(config, FLAG)


def _hash(*parts, n=64):
    return hashlib.sha256('\n'.join(str(p) for p in parts).encode()).hexdigest()[:n]


def chat_id(package, device, key, conversation, name):
    """The chat's id, as the phone works it out too (PhoneChats.chatId; one test vector holds both to it)."""
    return 'pn:' + (_hash(package, conversation, n=32) if conversation else _hash(device, key, name, n=32))


def at_ms(occurred_at):
    """An event's time as the phone gave it."""
    return round(dt.datetime.fromisoformat(occurred_at).timestamp() * 1000)


def _said(value, limit):
    if not isinstance(value, str):
        raise ValueError('chat')
    return value[:limit]


def parse(device, package, key, chat, now_ms):
    """A notification's chat as android_inbox keeps it, or None for an app this doesn't read. ValueError: malformed."""
    if chat is None or package not in APPS:
        return None
    if not isinstance(chat, dict) or not isinstance(chat.get('messages'), list) or len(chat['messages']) > MESSAGES_MAX:
        raise ValueError('chat')
    name = _said(chat.get('name', ''), NAME_MAX)
    out = []
    for m in chat['messages']:
        if not isinstance(m, dict) or type(m.get('at_ms')) is not int or not 0 < m['at_ms'] < 10 ** 14 or not isinstance(m.get('mine'), bool):
            raise ValueError('chat')
        text = _said(m.get('text'), TEXT_MAX).strip()
        if not text or ONE_TIME_CODE.search(text):
            continue
        mine = m['mine']
        out.append({'at_ms': min(m['at_ms'], now_ms + AHEAD_MS), 'text': text, 'mine': mine,
                    'sender': '' if mine else ' '.join(_said(m.get('sender', ''), NAME_MAX).split()),
                    'sender_key': '' if mine or not m.get('sender_key') else _hash(package, _said(m['sender_key'], ID_MAX), n=32)})
    return {'id': chat_id(package, device, key, _said(chat.get('id', ''), ID_MAX), name), 'name': ' '.join(name.split()),
            'group': chat.get('group') is True, 'can_reply': chat.get('can_reply') is True, 'messages': out}


def message(account, raw, chat, m):
    """One message of a chat as an event."""
    service, url = APPS[raw['package_name']]
    # who a chat of two is with, also on the owner's own messages: their id in the app, when it gives one (person)
    other = '' if chat['group'] else next((x['sender_key'] for x in chat['messages'] if x['sender_key']), '')
    name = chat['name'] or m['sender'] or android_app_name(raw['package_name'])
    who = 'You' if m['mine'] else m['sender'] or name
    return {'account_id': account['id'], 'kind': service + '.message', 'deleted': False,
            'source_id': 'chat:' + _hash(chat['id'], m['at_ms'], m['sender'], m['text']),
            'occurred_at': dt.datetime.fromtimestamp(m['at_ms'] / 1000, dt.timezone.utc).isoformat(), 'title': name, 'body': m['text'],
            'metadata': {'chat_id': chat['id'], 'chat_name': name, 'chat_kind': 'group' if chat['group'] else 'dm',
                         'from': who, 'sender_display': who, 'from_me': m['mine'], 'package_name': raw['package_name'],
                         'app_name': android_app_name(raw['package_name']), 'category': raw.get('category'), 'phone': raw['device'],
                         'transport': 'machine_app', 'source_url': url, 'coverage': COVERAGE,
                         **({'sender_key': m['sender_key']} if m['sender_key'] else {}),
                         **({'chat_with': other} if other else {})}}


def person(kind, m):
    """Who the Graph knows this message by: the same full name as a plain notification of the app gives (phone_chats.py),
    so a chat that came in both ways is one person, and with their id in the app when it gives one: two people of one name
    stay two (join_keys.Keys.join_names). The other person in a chat of two; in a group whoever wrote it."""
    group, mine = m.get('chat_kind') == 'group', m.get('from_me') is True
    name = '' if group and mine else str(m.get('chat_name' if mine else 'from') or '')
    who, key = phone_chats.identifier({'app': kind.split('.')[0], 'name': name}), m.get('sender_key') or m.get('chat_with')
    return f'{who}~{key[:12]}' if who and key else who, name


def touches(kind, m, weights):
    """The Graph's (identifier, name, weight, role) for a message (graph.touches)."""
    who, name = person(kind, m)
    if not who:
        return []
    role = 'seen' if m.get('chat_kind') == 'group' else 'owner' if m.get('from_me') is True else 'them'
    return [(who, name, weights.get(role, 0.1), role)]


def told(db, account, package, name, texts):
    """Which of these texts of the chat `name` are already kept as a plain notification (from before the chat came in
    as one), so a message is never stored twice. The plain text is 'Name - words', a group's with 'Sender: ' before them."""
    since = (clock() - dt.timedelta(days=TOLD_DAYS)).isoformat()
    kept = []
    for r in db.execute("SELECT body,metadata FROM events WHERE account_id=? AND kind='android.notification' AND occurred_at>=? AND deleted=0",
                        (account, since)):
        m = json.loads(r['metadata'])  # opened by the reader: SQL sees it sealed
        if m.get('package_name') == package:  # its account line (Android's subText) follows the words: not part of them
            kept.append(' '.join(str(r['body'] or '').split()).removesuffix(' ' + str(m.get('account_line') or '')))
    heads = [k[len(name) + 3:] for k in kept if k.startswith(name + ' - ')]
    found = set()
    for text in texts:
        words = ' '.join(text.split())
        if any(head == words or head.endswith(': ' + words) for head in heads):
            found.add(text)
    return found


def newest(db, account, chat):
    """The chat's newest message that came through its notification: {id, metadata}, or None."""
    row = db.execute("SELECT id,metadata FROM events WHERE account_id=? AND kind IN (SELECT value FROM json_each(?)) AND deleted=0 "
                     "AND json_extract(metadata,'$.chat_id')=? AND source_id LIKE 'chat:%' ORDER BY occurred_at DESC,id DESC LIMIT 1",
                     (account, json.dumps(KINDS), chat)).fetchone()
    return {'id': row['id'], 'metadata': json.loads(row['metadata'])} if row else None


def split(rows):
    """(rows of notifications that came with a chat, the others), each notification key whole on one side."""
    keys = {}
    for row in rows:
        raw = json.loads(row['payload'])
        keys.setdefault(raw['notification_key_hash'], []).append((row, 'chat' in raw))
    chats = [row for group in keys.values() if any(c for _, c in group) for row, _ in group]
    ids = {row['id'] for row in chats}
    return chats, [row for row in rows if row['id'] not in ids]


def events(store, account, rows):
    """(events, inbox ids taken) for the rows split() gave: every message not kept yet, and the newest of each chat
    with whether its notification still shows."""
    out, taken = {}, []
    with store.connect() as db:
        for row in rows:
            raw = json.loads(row['payload'])
            taken.append(row['id'])
            if raw['change'] == 'removed':
                for event in out.values():
                    if event['metadata'].get('notification_key_hash') == raw['notification_key_hash']:
                        event['metadata']['is_active'] = False
                continue
            if 'chat' not in raw:  # its messages only held a code, or an app from before
                continue
            chat = json.loads(message_seal.open_inbox(store.sealer, raw['chat']))
            if not chat['messages']:
                continue
            made = [message(account, raw, chat, m) for m in chat['messages']]
            have = {r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))',
                                             (account['id'], json.dumps([e['source_id'] for e in made])))}
            fresh = [e for e in made if e['source_id'] not in have]
            twice = told(db, account['id'], raw['package_name'], chat['name'], [e['body'] for e in fresh]) if fresh else set()
            for event in made:
                last = event is made[-1]
                if last:  # kept even when a plain notification had it: the chat's answers hang on it
                    event['metadata'].update(is_active=True, can_reply=chat['can_reply'], notification_key_hash=raw['notification_key_hash'],
                                             last_notification_event_ms=raw['at_ms'], last_notification_event_id=raw['id'])
                if last or event['source_id'] not in have and event['body'] not in twice:
                    if last or event['source_id'] not in out:
                        out[event['source_id']] = event
    return list(out.values()), taken
