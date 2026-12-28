"""WhatsApp as a source: the wacli client (WhatsApp), the photo askers, a message as an event (whatsapp_event), a
call as an event (call_events), the chats that are the owner's, where a reply goes (reply_spots), the first sync's
history window and its sync (sync_whatsapp). Moved out of assistant.py as is."""
import contextlib
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import time

import portable
from machine.sources import chat_groups
from machine.sources import chat_names, live_arrival, phone_calls, whatsapp_polls
from machine.sources.connectors import load_connector
from machine import quotes, reactions, table_names
from machine.sources.rows import Skips
from machine.sources import read_gaps
from machine.text import encoded
from machine.sources.reading import NO_PROGRAM, SourceError
from timeutil import local_tz, now
from machine.sources import whatsapp_hd
from machine.sources import whatsapp_images
from machine.sources import whatsapp_voice
from machine.owner_error import OwnerError


class WhatsApp:
    def __init__(self, config, account):
        self.config, self.account = config, account

    def read(self, command):
        # A group's members are the snapshot wacli's own sync keeps (`groups participants list`: local, no call to
        # WhatsApp), for chat_groups.refresh_whatsapp. Every other groups command changes a group: never here.
        # `contacts resolve` maps a mention's LID or number to the person's number and name from the local session.
        listed = command[:3] == ['groups', 'participants', 'list'] or command[:2] == ['contacts', 'resolve']
        if command[:2] not in (['auth', 'status'], ['polls', 'list'], ['poll', 'show'], ['messages', 'list'], ['messages', 'changes'], ['chats', 'show'], ['chats', 'list'], ['profile', 'picture-info'], ['calls', 'list']) and not listed:
            raise SourceError('unsupported_whatsapp_method')
        env = os.environ.copy()
        env['WACLI_READONLY'] = '1'
        args = [self.config.get('wacli', 'wacli'), '--store', self.account['store'],
                '--read-only', '--json', '--timeout', '15s', *command]
        try:
            result = subprocess.run(args, env=env, capture_output=True, text=True, timeout=20)
        except subprocess.TimeoutExpired:
            raise SourceError('whatsapp_read_timeout') from None
        except NO_PROGRAM:
            raise SourceError('whatsapp:not_installed') from None
        except OSError:
            raise SourceError('whatsapp_source_unavailable') from None
        if result.returncode:
            raise SourceError('whatsapp_source_unavailable')
        try:
            data = json.loads(result.stdout)
        except ValueError:
            raise SourceError('whatsapp_invalid_json') from None
        if listed and data.get('success') is True and data.get('data') is None:
            return []  # wacli has no snapshot of this group yet
        if data.get('success') is not True or data.get('error') is not None or not isinstance(data.get('data'), list if command[:2] == ['chats', 'list'] or listed else dict):
            raise SourceError('whatsapp_invalid_response')
        return data['data']

    def profile(self):
        """wacli's session, when it is linked to this account's number. No session (WhatsApp logged the linked device
        out, from the phone or by itself; wacli then clears it) is whatsapp_unlinked: link again. Only a session on
        another number is account_identity_mismatch."""
        data = self.read(['auth', 'status'])
        linked = data.get('linked_jid')
        if data.get('authenticated') is not True or not isinstance(linked, str) or not linked:
            raise SourceError('whatsapp_unlinked')
        if hashlib.sha256(linked.encode()).hexdigest() != self.account['identity_sha256']:
            raise SourceError('account_identity_mismatch')
        return data

    def picture(self, jid):
        """A person's or group's picture, asked through the always-on mirror (`wacli sync --follow --profile-picture-budget`),
        which owns the session: {'id', 'url'}, or {} when they have none the owner can see. Read-only here: wacli only
        passes this one query on to the mirror, and refuses it when no mirror answers (SourceError)."""
        if not re.fullmatch(r'[0-9]{5,20}@(?:s\.whatsapp\.net|lid)', str(jid)) and not chat_groups.GROUP_ID['whatsapp'].fullmatch(str(jid)):
            raise SourceError('whatsapp_invalid_picture_target')
        data = self.read(['profile', 'picture-info', '--jid', jid])
        if data.get('none') is True or data.get('unchanged') is True:
            return {}
        url, picture = str(data.get('url') or ''), str(data.get('id') or '')
        return {'id': picture[:64], 'url': url} if url.startswith('https://') and picture else {}

    def download(self, chat, message_id, target):
        """One message's photo into `target` (a file in a private folder), read-only: wacli takes the media key and the
        checksums from its own store and the bytes from WhatsApp's media servers, checks them, and writes nothing else
        (`--read-only`: no session, no phone recovery). Returns wacli's answer ({'path', 'bytes', 'mime_type', ...})."""
        if not re.fullmatch(WHATSAPP_JID, str(chat)) or not re.fullmatch(r'[A-Za-z0-9_.:-]{1,128}', str(message_id)):
            raise SourceError('whatsapp_invalid_message')
        env = os.environ.copy()
        env['WACLI_READONLY'] = '1'
        args = [self.config.get('wacli', 'wacli'), '--store', self.account['store'], '--read-only', '--json', '--timeout', '60s',
                'media', 'download', '--chat', chat, '--id', message_id, '--output', str(target)]
        try:
            result = subprocess.run(args, env=env, capture_output=True, text=True, timeout=75)
            data = json.loads(result.stdout) if result.returncode == 0 else None
        except subprocess.TimeoutExpired:
            raise SourceError('whatsapp_read_timeout') from None
        except NO_PROGRAM:
            raise SourceError('whatsapp:not_installed') from None
        except (OSError, ValueError):
            raise SourceError('whatsapp_source_unavailable') from None
        if not isinstance(data, dict) or data.get('success') is not True or not isinstance(data.get('data'), dict):
            raise SourceError('whatsapp_media_unavailable')
        if str(data['data'].get('path') or '') != str(target):
            raise SourceError('whatsapp_invalid_response')
        return data['data']


def whatsapp_photo_asker(config):
    """ask(account id, jid) for enrichment.whatsapp_photos_step: the owner's own WhatsApp accounts only (never one
    shared from a Fleet); None when the mirror can't answer."""
    accounts = {a['id']: a for a in config.get('accounts', []) if a.get('service') == 'whatsapp' and a.get('store') and not a.get('shared')}
    def ask(account_id, jid):
        try:
            return WhatsApp(config, accounts[account_id]).picture(jid)
        except (SourceError, KeyError):
            return None
    return list(accounts), ask


WHATSAPP_JID = r'(?:[0-9]+(?::[0-9]+)?@(?:s\.whatsapp\.net|lid)|[0-9]+(?:-[0-9]+)?@g\.us)'


def reply_spots(config, db, event_ids):
    """The Slack, WhatsApp and Signal messages a to-do came from, newest first, for a reply to go in their thread or quote
    them (next_actions.slack_thread, whatsapp_quote): the to-do's own messages, and a message a teammate's Machine carried
    (fleet.message) when this Machine has that same message itself (same moment and text). One carried that it
    doesn't have stays without a place ('service': None), so the draft says what it answers (next_actions.reply_context)."""
    accounts = {a['id']: a for a in config.get('accounts', [])}
    rows = db.execute("SELECT e.id,e.account_id,e.kind,e.body,e.metadata,e.occurred_at FROM events e JOIN json_each(?) ids ON ids.value=e.id "
                      "WHERE e.kind IN ('slack.message','whatsapp.message','signal.message','imessage.message','fleet.message') AND e.deleted=0 ORDER BY e.occurred_at DESC",
                      (event_ids or '[]',)).fetchall()
    spots = []
    for row in rows:
        evidence = row['kind'] != 'fleet.message'  # the to-do's own message, not one a teammate's Machine carried in
        if row['kind'] == 'fleet.message':
            own = [r for r in db.execute("SELECT id,account_id,kind,body,metadata,occurred_at FROM events WHERE account_id IN (SELECT value FROM json_each(?)) "
                                         "AND occurred_at=? AND deleted=0 AND kind IN ('slack.message','whatsapp.message')",
                                         (table_names.accounts(db), row['occurred_at']))
                   if ' '.join(str(r['body'] or '').split()) == ' '.join(str(row['body'] or '').split()) and str(row['body'] or '').strip()]
            if len(own) != 1:
                carried = json.loads(row['metadata'] or '{}')
                spots.append({'service': None, 'when': row['occurred_at'], 'carried_by': carried.get('carried_by'), 'from': carried.get('from')})
                continue
            row = own[0]
        account, m = accounts.get(row['account_id']) or {}, json.loads(row['metadata'] or '{}')
        service = row['kind'].removesuffix('.message')
        if service != account.get('service'):
            continue
        if service == 'slack':
            channel, ts = str(m.get('channel_id') or ''), str(m.get('message_ts') or '')
            if not re.fullmatch(r'[CDG][A-Z0-9]{6,20}', channel) or not re.fullmatch(r'[0-9]{6,12}\.[0-9]{1,8}', ts):
                continue
            thread = str(m.get('thread_ts') or ts)
            dm = m.get('conversation_type') == 'dm' or channel.startswith('D')
            later = db.execute("SELECT 1 FROM events WHERE account_id=? AND kind='slack.message' AND deleted=0 AND json_extract(metadata,'$.channel_id')=? "
                               "AND occurred_at>? LIMIT 1", (row['account_id'], channel, row['occurred_at'])).fetchone() is not None
            members = sorted({r[0] for r in db.execute("SELECT DISTINCT json_extract(metadata,'$.user_id') FROM events WHERE account_id=? AND kind='slack.message' "
                                                        "AND json_extract(metadata,'$.channel_id')=?", (row['account_id'], channel))
                              if r[0] and r[0] != account.get('user_id')}) if dm else []
            spots.append({'service': 'slack', 'account_id': row['account_id'], 'evidence': evidence, 'channel_id': channel, 'ts': ts,
                          'thread_ts': thread if re.fullmatch(r'[0-9]{6,12}\.[0-9]{1,8}', thread) else ts, 'dm': dm,
                          'channel_name': str(m.get('channel_name') or ''), 'sender_id': m.get('user_id'),
                          'sender_name': str(m.get('sender_display') or ''), 'own': bool(account.get('user_id')) and m.get('user_id') == account.get('user_id'),
                          'members': members, 'later': later, 'when': row['occurred_at']})
        elif service in ('whatsapp', 'signal', 'imessage') and m.get('chat_id') and m.get('message_id'):
            later = db.execute("SELECT 1 FROM events WHERE account_id=? AND kind=? AND deleted=0 AND json_extract(metadata,'$.chat_id')=? "
                               "AND occurred_at>? AND json_extract(metadata,'$.from_me')=0 LIMIT 1",
                               (row['account_id'], row['kind'], m['chat_id'], row['occurred_at'])).fetchone() is not None
            sender = m.get('sender_id')
            spots.append({'service': service, 'account_id': row['account_id'], 'chat_id': m['chat_id'], 'message_id': str(m['message_id']),
                          'sender_id': sender if service == 'whatsapp' and isinstance(sender, str) and re.fullmatch(WHATSAPP_JID, sender) else None,
                          'later': later, 'when': row['occurred_at']})
    return spots


def owner_whatsapp_chats(config, db, raw, task_chats, source=None):
    """The chats a prepare's WhatsApp messages go to that are not from the task's own messages: the person's
    existing chat in the owner's own WhatsApp account, for a card that switches to WhatsApp because that is
    where the owner talks to them. A chat_id is checked against the account's synced messages, else its chat
    list (read-only); a to_name alone is looked up there and must match one chat. Never a new number, never a
    chat the owner excluded. Returns {chat_id: {account_id, name, switched}} and fills in the chat_id it found."""
    found = {}
    for item in raw if isinstance(raw, list) else [raw]:
        if not isinstance(item, dict) or item.get('kind') != 'whatsapp' or str(item.get('chat_id') or '') in task_chats:
            continue
        account = next((a for a in config['accounts'] if a['id'] == item.get('account_id') and a.get('service') == 'whatsapp'), None)
        if not account:
            continue
        excluded = {c for r in account.get('exclude') or [] if set(r) == {'chats'} for c in r['chats']}
        reader = source(config, account) if source else WhatsApp(config, account)
        chat_id, name = str(item.get('chat_id') or ''), None
        if chat_id:
            if not re.fullmatch(WHATSAPP_JID, chat_id) or chat_id in excluded:
                continue
            row = db.execute("SELECT metadata FROM events WHERE kind='whatsapp.message' AND account_id=? AND json_extract(metadata,'$.chat_id')=? "
                             'ORDER BY occurred_at DESC LIMIT 1', (account['id'], chat_id)).fetchone()
            if row:
                name = json.loads(row['metadata']).get('chat_name')
            else:
                try:
                    chat = reader.read(['chats', 'show', '--jid', chat_id])
                except SourceError:
                    continue
                if chat.get('jid') != chat_id:
                    continue
                name = chat.get('name')
        elif isinstance(item.get('to_name'), str) and 2 <= len(item['to_name'].strip()) <= 100:
            try:
                chats = reader.read(['chats', 'list', '--query', item['to_name'].strip(), '--limit', '10'])
            except SourceError:
                raise OwnerError('WhatsApp can’t be read right now, so I can’t find the chat. Put the message in the body and say '
                                 'in one line that they can send it on WhatsApp themselves.') from None
            chats = [c for c in chats if isinstance(c, dict) and isinstance(c.get('jid'), str) and re.fullmatch(WHATSAPP_JID, c['jid'])
                     and c['jid'] not in excluded] if isinstance(chats, list) else []
            people = [c for c in chats if c.get('kind') == 'dm'] or chats
            if len(people) != 1:
                raise ValueError(('More than one WhatsApp chat matches: ' + '; '.join(f"{c.get('name') or 'chat'} (chat_id {c['jid']})" for c in people[:5])
                                  + '. Give the right chat_id.') if people else
                                 'No WhatsApp chat with ' + item['to_name'].strip() + ' in this account. Never start a new one: put the message '
                                 'in the body and say in one line that they can send it on WhatsApp themselves.')
            chat_id, name = people[0]['jid'], people[0].get('name')
            item['chat_id'] = chat_id
        else:
            continue
        found[chat_id] = {'account_id': account['id'], 'name': chat_names.whatsapp(name, chat_id), 'switched': True}
    return found


def not_read(raw):
    """A well-formed row from a chat this importer doesn't read: a WhatsApp Channel post (...@newsletter), a status
    update or broadcast list (...@broadcast), a bot or other non-chat server, or a row wacli imported (imported_...).
    Skipped by design (whatsapp_not_read), so a window holding only these, as a burst of Channel posts in a woken read
    can, is no broken page."""
    if not isinstance(raw, dict):
        return False
    jid, mid = raw.get('ChatJID'), raw.get('MsgID')
    if not isinstance(jid, str) or not isinstance(mid, str) or not mid:
        return False
    found = re.fullmatch(r'[0-9A-Za-z_.:-]+@([a-z][a-z.]{0,30})', jid)
    return bool(found and found[1] not in ('s.whatsapp.net', 'lid', 'g.us')) or mid.startswith('imported_')


# A WhatsApp mention as its text keeps it: "@" and the person's number, or their LID (a privacy ID that is no number),
# the real tag riding along out of the text. Not after a letter, digit or "@": an email address or a longer word.
MENTION = re.compile(r'(?<![\w@])@([0-9]{5,20})\b')
MENTION_TEXT = ('Text', 'DisplayText', 'MediaCaption')


def mention_names(source, rows):
    """{digits: {'name': '<name or +number>', 'id': 'wa:<number>'}} for the mentions in a page of rows, from wacli's
    local LID and number map (`contacts resolve`: read-only, no call to WhatsApp). One it can't place is left out."""
    found = sorted({d for raw in rows if isinstance(raw, dict) for key in MENTION_TEXT
                    for d in MENTION.findall(str(raw.get(key) or ''))})
    named = {}
    for i in range(0, len(found), 50):
        part = found[i:i + 50]
        try:
            answer = source.read(['contacts', 'resolve', *(f'{d}@{space}' for d in part for space in ('lid', 's.whatsapp.net'))])
        except SourceError:
            return named
        for r in answer if isinstance(answer, list) else ():
            if not isinstance(r, dict) or r.get('resolved') is not True:
                continue
            digits = str(r.get('input') or '').partition('@')[0]
            phone = re.sub(r'\D', '', str(r.get('phone') or ''))
            name = re.sub(r'\s+', ' ', str(r.get('name') or '')).strip()[:100]
            if re.fullmatch(r'[+0-9 ().-]*', name):
                name = ''  # a number as a name: the number below, formatted
            label = name or ('+' + phone if phone else '')
            if digits in part and label and digits not in named:
                named[digits] = {'name': label, 'id': 'wa:' + (phone or digits)}
    return named


def mentions_named(text, named):
    """Text with each mention it can place as "@Name", and those mentions ({'name', 'id'}), each once."""
    used = {}

    def name(m):
        if m[1] not in named:
            return m[0]
        used.setdefault(m[1], named[m[1]])
        return '@' + named[m[1]]['name']
    return MENTION.sub(name, text), list(used.values())


def whatsapp_event(account, raw, named=None):
    if not_read(raw):
        raise SourceError('whatsapp_not_read')
    jid, mid, timestamp = raw.get('ChatJID'), raw.get('MsgID'), raw.get('Timestamp')
    if (not isinstance(jid, str) or not re.fullmatch(r'(?:[0-9]+(?::[0-9]+)?@(?:s\.whatsapp\.net|lid)|[0-9]+(?:-[0-9]+)?@g\.us)', jid)
            or not isinstance(mid, str) or not mid or mid.startswith('imported_')
            or any(c.isspace() or ord(c) < 32 for c in mid) or type(raw.get('FromMe')) is not bool
            or not isinstance(timestamp, str)):
        raise SourceError('whatsapp_invalid_message')
    try:
        stamp = dt.datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
    except ValueError:
        raise SourceError('whatsapp_invalid_timestamp') from None
    if stamp.tzinfo is None:
        raise SourceError('whatsapp_missing_timezone')
    for key in ('Text','DisplayText','MediaCaption'):
        if key in raw and not isinstance(raw[key], str):
            raise SourceError('whatsapp_invalid_content')
    # wacli stores a row for every message it sees, also those with nothing to read: WhatsApp's own notices from a
    # history sync (the encryption notice, a member who joined, a changed number), a message still on its way, a type
    # it doesn't parse. Their DisplayText is a placeholder, "(message)", or a quoted reply above one. Such a row is
    # kept deleted (so one taken in before goes too); a later copy with content replaces it.
    display = raw.get('DisplayText') or ''
    if re.fullmatch(r'(?s)(?:> .*\n)?\(message\)\s*', display):
        display = ''
    if not raw.get('Text') and not raw.get('MediaType') and CALL_TEXT.fullmatch(display):
        display = ''  # a call's own row ("WhatsApp audio call missed (12s)"): the call comes as a call (call_events)
    body = raw.get('Text') or display or raw.get('MediaCaption') or ''
    caption = raw.get('MediaCaption') or ''
    if caption and caption not in body:
        body += '\n' + caption
    # mentions by name, never the number or LID the text keeps them as: for the viewer, the to-do, search and the AI
    body, mentions = mentions_named(body, named or {})
    empty = not body.strip()
    if empty and raw.get('MediaType'):  # a photo or file without a caption: say what it is
        body, empty = 'Sent ' + str(raw['MediaType']).replace('_', ' '), False
    sensitive = bool(re.search(r'(?i)verification code|security code|one.time (?:code|password)|\bOTP\b|verificatiecode', body))
    if sensitive:
        body = '[One-time security code omitted]'
    identity = hashlib.sha256(encoded([jid, mid, raw['FromMe']]).encode()).hexdigest()
    sender = raw.get('SenderJID') or ''
    sender_known = bool(re.fullmatch(r'[0-9]+(?::[0-9]+)?@(?:s\.whatsapp\.net|lid)', sender))
    revoked = raw.get('Revoked') is True or raw.get('DeletedForMe') is True
    chat_name, wrote = chat_names.whatsapp(raw.get('ChatName'), jid), chat_names.person(raw.get('SenderName'))
    if not wrote:  # in a chat with one person, the chat's name is theirs
        wrote = chat_name if not jid.endswith('@g.us') and chat_names.rank(chat_name) >= chat_names.PARTLY else 'Unknown sender'
    metadata = {'chat_name': chat_name, 'chat_id': jid,
                'message_id': mid, 'from_me': raw['FromMe'], 'sender_id': None if raw['FromMe'] else sender,
                'sender_identity': 'authenticated_account_owner' if raw['FromMe'] else ('source_label_unverified' if sender_known else 'unknown'),
                'from': 'You' if raw['FromMe'] else wrote,
                'sender_display': 'You' if raw['FromMe'] else wrote,
                'sender_display_source': 'authenticated_account_owner' if raw['FromMe'] else 'source_label_unverified',
                'edited': raw.get('Edited') is True, 'revoked': revoked, 'no_content': empty,
                # the body is WhatsApp's DisplayText, not what the sender typed (a reaction's "Reacted 👍 to" with the
                # message it reacts to, a quoted reply, a notice): learning from the owner's own words skips it (history_notes)
                'display_text': not raw.get('Text') and bool(display),
                'forwarded': raw.get('IsForwarded') is True,
                'media_type': raw.get('MediaType') or '', 'media_collected': False,
                'security_code_omitted': sensitive, 'truncated': len(body) > 40000,
                'transport': 'existing_wacli_local_store',
                'coverage': 'Available synced messages, not proof of complete or live account sync.'}
    if mentions and not sensitive:  # who "@Name" is, for the viewer's mention (message_view.whatsapp_mention_view)
        metadata['mentions'] = mentions
    if str(raw.get('ReactionToID') or '').strip() or str(raw.get('ReactionEmoji') or '').strip():  # a badge on its message (machine/reactions.py)
        metadata[reactions.KEY] = reactions.mark(raw.get('ReactionToID'), raw.get('ReactionEmoji'))
    elif quoted := quotes.mark(raw.get('quoted_msg_id') if isinstance(raw.get('quoted_msg_id'), str) else None):
        metadata[quotes.KEY] = quoted  # the message it answers, shown on top of its bubble (machine/quotes.py)
    first = whatsapp_hd.linked(raw)  # only the sharper file of an HD photo or video: commit_page folds it into that message
    return {'account_id':account['id'], 'source_id':identity, 'kind':'whatsapp.message',
            'occurred_at':stamp.astimezone(dt.timezone.utc).isoformat(),
            'title':metadata['chat_name'][:1000], 'body':body[:40000], 'metadata':metadata, 'deleted':revoked or empty and reactions.KEY not in metadata,
            **({whatsapp_hd.LINK: first} if first else {})}


# The text wacli gives a call's own message row (its callDisplayText): "WhatsApp", the media, "call", the outcome or
# event, the length ("(12s)", "(4m)", "(4m05s)")
CALL_TEXT = re.compile(r'WhatsApp(?: (?:audio|video))? call(?: [a-z_]+)?(?: \((?:\d+s|\d+m(?:\d\ds)?)\))?')
CALL_CHAT = re.compile(r'(?:[0-9]+(?::[0-9]+)?@(?:s\.whatsapp\.net|lid)|[0-9]+(?:-[0-9]+)?@g\.us)')
CALL_ANSWERED = {'connected', 'accepted_elsewhere'}  # its log's outcome: picked up, here or on another device
CALL_GOING = {'', 'ongoing', 'upcoming'}  # a log not final yet: the call waits for the next read
CALL_SETTLED = dt.timedelta(minutes=10)  # a call known only by its live events is over this long after the last
CALL_SAME = dt.timedelta(minutes=2)  # a call's log message and its live events: one call
CALL_LABEL = {('answered', 'audio'): 'Voice call', ('answered', 'video'): 'Video call', ('missed', 'audio'): 'Missed voice call',
              ('missed', 'video'): 'Missed video call', ('no_answer', 'audio'): 'Voice call, no answer',
              ('no_answer', 'video'): 'Video call, no answer'}


def call_rows(page):
    """The rows of one `wacli calls list` answer ({"calls": [...]}; null when there are none)."""
    rows = page.get('calls', ()) if isinstance(page, dict) else ()
    return rows if isinstance(rows, list) else []


def call_events(account, rows, stamp):
    """WhatsApp calls as events (kind whatsapp.call), from wacli's call rows: each call's rows by chat and call id, its
    log message (whose id is the message's) joined to the live events within CALL_SAME of it. A call reads as its log
    says (answered, with how long; else missed when it came in, no answer when the owner called), or for one with live
    events only, once CALL_SETTLED has passed: answered when it was accepted. One still going, or with no direction,
    waits. Shown in the chat's thread (machine/store/conversation.py); stored as reviewed, so never a to-do or a reply
    owed. A row it can't read is left out."""
    groups = {}
    for raw in rows:
        if not isinstance(raw, dict):
            continue
        jid, cid, what = raw.get('chat_jid'), raw.get('call_id'), raw.get('event_type')
        if not isinstance(jid, str) or not CALL_CHAT.fullmatch(jid) or not isinstance(cid, str) or not cid or len(cid) > 200 \
                or not isinstance(what, str) or not isinstance(raw.get('timestamp'), str):
            continue
        try:
            at = dt.datetime.fromisoformat(raw['timestamp'].replace('Z', '+00:00'))
        except ValueError:
            continue
        if at.tzinfo is not None:
            groups.setdefault((jid, cid), []).append((at, raw))
    logged = lambda g: any(r.get('event_type') == 'call_log' and r.get('msg_id') == r.get('call_id') for _, r in g)
    calls = sorted(groups.items(), key=lambda kv: (kv[0][0], min(at for at, _ in kv[1])))
    merged = []  # [chat, its call ids, its rows]
    for (jid, cid), rows_of in calls:
        last = merged[-1] if merged else None
        if last and last[0] == jid and logged(last[2]) != logged(rows_of) and \
                abs(min(at for at, _ in rows_of) - min(at for at, _ in last[2])) <= CALL_SAME:
            last[1].append(cid)
            last[2].extend(rows_of)
            continue
        merged.append([jid, [cid], list(rows_of)])
    out = []
    for jid, ids, got in merged:
        cid = next((c for c in ids if not logged(groups[(jid, c)])), ids[0])  # the live call id when there is one
        got.sort(key=lambda x: x[0])
        direction = next((r['direction'] for _, r in got if r.get('direction') in ('inbound', 'outbound')), None)
        if not direction:
            continue
        media = next((r['media'] for _, r in got if r.get('media') in ('audio', 'video')), 'audio')
        logs = [r for _, r in got if r.get('event_type') == 'call_log']
        secs = lambda r: r.get('duration_secs') if isinstance(r.get('duration_secs'), int) and 0 <= r['duration_secs'] < 10 ** 7 else 0
        if logs:
            log = max(logs, key=lambda r: (r.get('outcome') not in CALL_GOING, secs(r)))
            if log.get('outcome') in CALL_GOING:
                continue
            answered, length = log['outcome'] in CALL_ANSWERED, secs(log)
        else:
            if stamp - got[-1][0] < CALL_SETTLED:
                continue
            seen = {r.get('event_type'): at for at, r in got}  # each live event's last time
            answered = 'accept' in seen
            length = int((seen['terminate'] - seen['accept']).total_seconds()) if answered and seen.get('terminate', seen['accept']) > seen['accept'] else 0
        outcome = 'answered' if answered else 'missed' if direction == 'inbound' else 'no_answer'
        mine = direction == 'outbound'
        name = next((r['chat_name'] for _, r in got if isinstance(r.get('chat_name'), str) and r['chat_name'].strip()), '')
        name = chat_names.whatsapp(name, jid)
        caller = next((r['sender_name'] for _, r in got if isinstance(r.get('sender_name'), str) and r['sender_name'].strip()), '')
        caller = chat_names.person(caller)
        sender = next((r['sender_jid'] for _, r in got if isinstance(r.get('sender_jid'), str) and r['sender_jid']), '')
        who = 'You' if mine else (caller if jid.endswith('@g.us') or chat_names.rank(name) < chat_names.PARTLY else name) or 'Unknown caller'
        body = CALL_LABEL[(outcome, media)] + (f', {phone_calls.duration_text(length)}' if answered and length else '')
        metadata = {'chat_name': name, 'chat_id': jid, 'call_id': cid, 'from_me': mine, 'direction': direction, 'media': media,
                    'outcome': outcome, 'duration_s': length if answered else 0, 'sender_id': None if mine else sender or None,
                    'from': who, 'sender_display': who,
                    'sender_identity': 'authenticated_account_owner' if mine else 'source_label_unverified',
                    'sender_display_source': 'authenticated_account_owner' if mine else 'source_label_unverified',
                    'transport': 'existing_wacli_local_store'}
        out.append({'account_id': account['id'], 'source_id': hashlib.sha256(encoded(['call', jid, cid]).encode()).hexdigest(),
                    'kind': 'whatsapp.call', 'occurred_at': got[0][0].astimezone(dt.timezone.utc).isoformat(),
                    'title': name[:1000], 'body': body, 'metadata': metadata, 'deleted': False, 'reviewed': True})
    return out


# wacli keeps whole seconds and leaves out both ends of a stretch: the next one starts a second early, or a message right
# where they meet is in neither
ONE_SECOND = dt.timedelta(seconds=1)


def page_rows(page):
    """The rows of one `wacli messages list` answer. A window with no messages comes back as "messages": null (wacli's
    empty list), so that is an empty page; a page without the key or with anything else is whatsapp_invalid_page."""
    rows = page.get('messages', ()) if isinstance(page, dict) else ()
    if rows is None:
        return []
    if not isinstance(rows, list):
        raise SourceError('whatsapp_invalid_page')
    return rows


def arrived_late(source, token, floor):
    """Where a read must start to catch messages that reached wacli after the last read with an older time: a phone's
    offline backlog, replayed minutes or hours later, or a history sync. The time window alone misses them; wacli's
    content-free change feed (`messages changes`, in arrival order) since the last read's checkpoint names them.
    Returns (the oldest such message's time, never before `floor`, or None; the checkpoint for the next read, or None
    to keep the old one). No checkpoint yet, or one wacli no longer has, starts at `floor`: once, a full window."""
    def page(*args):
        try:
            data = source.read(['messages', 'changes', *args])
        except SourceError:
            return None
        return data if isinstance(data, dict) and isinstance(data.get('next_checkpoint'), str) else None
    got = page('--since', token, '--limit', '1000') if token else None
    if got is None:
        fresh = page('--checkpoint')
        return (floor if fresh else None), (fresh or {}).get('next_checkpoint')
    if got.get('has_more'):  # more arrived than one page: read the whole window, and the rest of the feed next time
        return floor, got['next_checkpoint']
    times = []
    for change in got.get('changes') or ():
        if isinstance(change, dict) and not not_read({'ChatJID': change.get('chat_jid'), 'MsgID': change.get('msg_id')}):
            with contextlib.suppress(TypeError, ValueError):
                times.append(dt.datetime.fromisoformat(change['message_time']))
    oldest = min((t for t in times if t.tzinfo), default=None)
    return (max(floor, oldest - dt.timedelta(seconds=1)) if oldest else None), got['next_checkpoint']


def store_busy(store):
    """Whether another wacli (such as your own sync) holds the store: then that one keeps it synced."""
    try:
        with open(Path(store) / 'LOCK', 'a') as lock:
            portable.lock(lock, blocking=False)
            portable.unlock(lock)
        return False
    except BlockingIOError:
        return True
    except OSError:
        return False


def last_synced(store, stamp):
    """When wacli last kept this store in step: now while its sync holds it, else when the store last changed."""
    folder = Path(store).expanduser()
    if store_busy(folder):
        return stamp.isoformat()
    seen = [s[0] for s in live_arrival.files_seen(folder / 'wacli.db') if s]
    return dt.datetime.fromtimestamp(max(seen) / 1e9, dt.timezone.utc).isoformat() if seen else None


def sync_whatsapp(store, config, account, source=None):
    source = source or WhatsApp(config, account)
    linked = source.profile()
    if isinstance(linked, dict) and linked.get('linked_jid'):
        store.keep_linked_number(linked['linked_jid'])  # the owner's own number: theirs in the graph, findable on the Network (hashed)
    stamp = dt.datetime.fromisoformat(now())
    retained_start = stamp - dt.timedelta(days=config.get('bootstrap_days', 7))
    before = stamp.isoformat()
    # Normal polls and live wakes advance the same cursor. A minute of overlap covers whole-second
    # bounds and ordinary arrival lag; edits of older messages come in on the daily replay.
    start, full = live_arrival.window(store, config, account, stamp, full_seconds=86400, overlap_seconds=60)
    # A message that reached wacli late with an older time (the phone's offline backlog) pulls the start back to it,
    # asked before the window is read so nothing arriving in between is passed over.
    # After an outage longer than the window that backlog is older than it: read in the background (read_gaps).
    read_gaps.outage(store, config, account['id'], stamp)
    with store.connect() as db:
        floor = min(read_gaps.arriving(db, account['id'], stamp) or retained_start, retained_start)
    late, changes = arrived_late(source, (store.checkpoint(account['id']) or {}).get('changes'), floor)
    if late and late < retained_start:
        with store.connect() as db:
            read_gaps.arrived(db, account['id'], late, retained_start, stamp)
        late = retained_start
    start = min(start, late or start)
    def read_window(start, end):
        rows = page_rows(source.read(['messages','list','--after',start.isoformat(),'--before',end.isoformat(),'--limit','1000']))
        if len(rows) < 1000:
            return rows
        # CLI has no opaque page cursor; split a saturated window rather than
        # failing every poll during a busy week. A saturated hour still fails
        # visibly: it must not claim to be complete.
        if end - start <= dt.timedelta(hours=1):
            raise SourceError('whatsapp_window_limit')
        middle = start + (end - start) / 2
        return read_window(start, middle) + read_window(middle - ONE_SECOND, end)
    rows = read_window(start, stamp)
    # A row this importer can't take (a WhatsApp Channel post from an ...@newsletter chat, a status update, an imported
    # row, an odd timestamp) is skipped and counted by reason, never failing the whole account (machine/sources/rows.py).
    # Rows from chats it doesn't read (not_read) are left out of the all-refused check: a woken read of only Channel
    # posts is a quiet window, not a changed source.
    skipped = Skips()
    named = mention_names(source, [raw for raw in rows if not not_read(raw)])
    pairs = skipped.every([raw for raw in rows if not not_read(raw)], lambda raw: whatsapp_event(account, raw if isinstance(raw, dict) else {}, named))
    skipped.check()
    if left := sum(1 for raw in rows if not_read(raw)):
        skipped['whatsapp_not_read'] += left
    events = list({e['source_id']: e for e, _ in pairs}.values())
    raws = {e['source_id']: raw for e, raw in pairs}
    state = live_arrival.keep_read(
        store.checkpoint(account['id']) or {}, full, retained_start.isoformat(), before, max((e['occurred_at'] for e in events), default=None),
        retained_days=config.get('bootstrap_days', 7), available_messages=len(rows), skipped_messages=dict(sorted(skipped.items())),
        upstream_live_sync='Not established by a successful local read',
        coverage='Incremental reads with a daily replay of the retained window. No network sync, backfill or media download by this collector.')
    if account.get('store'):
        live_arrival.mirror_heard(state, last_synced(account['store'], stamp), stamp)
    if changes:
        state['changes'] = changes
    if not state.get(whatsapp_hd.SINCE) and any(isinstance(raw, dict) and 'AssociationType' in raw for raw in rows):
        state[whatsapp_hd.SINCE] = before  # this wacli says which message a photo belongs to: from here on only that counts
    # A live-only call is first skipped while it settles. Revisit it with enough overlap to retain its
    # opening events and match its log row, without widening the more frequent message reads.
    call_start = max(retained_start, start - CALL_SETTLED - CALL_SAME)
    try:  # a wacli without calls still brings messages
        calls = call_events(account, call_rows(source.read(['calls','list','--after',call_start.isoformat(),'--before',before,'--limit','1000','--asc'])), stamp)
    except SourceError:
        calls = []
    events = whatsapp_polls.read(store, account, source, state, events + calls, raws)
    names = {raw.get('ChatJID'): raw.get('ChatName') for raw in rows if isinstance(raw, dict) and raw.get('ChatName')}
    chat_names.settle(store, account, state, events, names, lambda chats: chat_list(source, chats), stamp.date().isoformat(), 'WhatsApp', whatsapp_polls.older(state))
    events = store_page(store, config, account, state, events, raws)
    if isinstance(source, WhatsApp) and not account.get('shared'):  # its groups' members, once a day each (machine/sources/chat_groups.py)
        chat_groups.refresh('whatsapp', store, config, account, source, now())
    return {'mode':'incremental','events':len(events),'filtered':sum(skipped.values())}


def chat_list(source, chats):
    """{chat id: name} of these chats as wacli has them now: its chat list, and for a person it lists under another id
    (WhatsApp's hidden "…@lid") its local contacts, else their number. All read-only and local."""
    try:
        found = {c['jid']: c.get('name') for c in source.read(['chats', 'list', '--limit', '20000']) if isinstance(c, dict) and isinstance(c.get('jid'), str)}
        people = [c for c in chats if not c.endswith('@g.us') and chat_names.rank(found.get(c)) < chat_names.NAMED]
        for i in range(0, len(people), 50):
            for r in source.read(['contacts', 'resolve', *people[i:i + 50]]):
                if isinstance(r, dict) and r.get('resolved') is True:
                    phone = re.sub(r'\D', '', str(r.get('phone') or ''))
                    found[r.get('input')] = r['name'] if chat_names.rank(r.get('name')) == chat_names.NAMED else '+' + phone if phone else None
    except SourceError:
        return {}
    return found


def store_page(store, config, account, state, events, raws):
    """One page of a WhatsApp sync stored: what read photos and written-down voice notes said joined to their messages,
    the page committed (commit_page), then its new photos and voice notes noted (whatsapp_images.note,
    whatsapp_voice.note). Returns the events as joined. state None: no cursor moves (a test's page)."""
    with store.connect() as db:  # what read photos and written-down voice notes said, joined to their messages
        events = whatsapp_voice.joined(db, account, whatsapp_images.joined(db, account, events))
    joined = {e['source_id'] for e in events if 'photo' in e['metadata'] or 'voice' in e['metadata']}

    def left_with_media(db, rules, left):
        # a message left out with its photo or voice note joined in (a text rule matching what it said, say): its photo
        # and voice note go, marked left out under the rules the page was judged by, in the page's own transaction
        out = sorted(left & joined)
        if out:
            whatsapp_images.media_gone(db, config, account['id'], out)
            whatsapp_voice.media_gone(db, account['id'], out)
            for source_id in out:
                whatsapp_images.suppress(db, account['id'], source_id, rules, now())

    store.commit_page(account['id'], state, events, after=left_with_media)
    rules = (getattr(store, 'exclusions', None) or {}).get(account['id'])
    with store.connect() as db:  # new photos and voice notes, only of the messages the page kept (whatsapp_images.note)
        whatsapp_images.note(db, account, events, raws, now(), rules)
        whatsapp_voice.note(db, account, events, raws, now(), rules)
    return events
