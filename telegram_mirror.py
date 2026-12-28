#!/usr/bin/env python3
"""The Telegram chats mirror: the one process that holds the owner's Telegram session (Telethon, from the pinned
libraries machine/setup/telegram_release.py unpacks), as a logged-in device of their own account, like Telegram Desktop.

    telegram_mirror.py --store DIR --app FILE --lib DIR login [--phone +32...]   log in (QR code, or a code by phone)
    telegram_mirror.py --store DIR --app FILE --lib DIR follow                  keep the store in step (a user service)
    telegram_mirror.py --store DIR --app FILE --lib DIR logout                  log this device out at Telegram
    telegram_mirror.py --lib DIR version                                         the Telethon version, to check the libraries

`login` speaks JSON lines: it prints {"event": "qr", "url", "matrix", "expires"} (again each time Telegram renews the
code), {"event": "code_sent"}, {"event": "password", "hint"} and {"event": "connected", "identity", "name"}, and reads
{"code": "..."} or {"password": "..."} lines on stdin. The cloud password only passes through memory: it is never
written, logged or printed.

How it treats the account (Telegram's terms, and the owner's account kept safe):
- One fixed device profile ("The Machine"), so Telegram sees one device that stays; it never logs in by itself again.
  Signed out, it stops and says so (state `error`), and the owner logs in again from Connections.
- Reads private chats and small groups only (telegram_store.readable): never channels, bots, Telegram's service
  notifications or Saved Messages, and muted or archived chats only when the owner opts them in.
- At the first start, the last 7 days of those chats, paged slowly; then what arrives. After a stop or a sleep, the
  same chats back to where it left off (state `read_to`): Telegram doesn't send again what came in meanwhile, since the
  saved session holds no place in its updates. No full history pulls.
- Never marks anything read, never sends typing, and tells Telegram it is offline: the owner's own apps show their
  read and online status as they are.
- Telegram's flood waits are kept: short ones inside Telethon, longer ones stop the run until they are over.
- Sends only what the outbox holds, which the app writes for a message the owner approved with Send; one at a time,
  at least SEND_GAP seconds apart. A send that may have gone out is never sent again (status `sending` stays).
- Fetches a person's small profile photo only when the app asks (`photo_asks`: people in its graph without a photo),
  only for someone in a chat it reads, one at a time with a pause, at most PHOTOS_PER_DAY a day; a flood wait pauses
  the photos until it is over, without stopping the chats.
- Fetches a small group's photo and members only when the app asks (`group_asks`: a group it reads, at most once a
  day each), paced like the photos, at most GROUPS_PER_DAY a day. Never the owner or a bot among the members.
- `logout` (and a logout row from Disconnect) ends this device at Telegram and deletes the session."""
import argparse
import asyncio
import datetime as dt
import json
import platform
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import portable  # noqa: E402
from machine.chat_stores import telegram_store as ts  # noqa: E402
import timeutil

DEVICE = 'The Machine'
APP_VERSION = '1.0'
SEND_GAP = 20          # seconds between two sends, at least
OUTBOX_TICK = 0.25    # local, read-only check when idle
CHAT_PAUSE = (1.0, 2.5)  # seconds between two chats while reading the last week
BACKFILL_CHATS = 100   # chats read back at the first start, the most recent first
CATCH_UP_MARGIN = 600  # seconds: read back this much before the last known moment, and again after a gap this long
CATCH_UP_DAYS = 90     # the longest stop that is read back
CATCH_UP_MESSAGES = 3000  # messages of one chat read back after a stop
REFRESH_CHATS = 6 * 3600  # how often the chat list (muted, archived, names) is read again
FLOOD_LIMIT = 900      # a longer flood wait stops the run; the service starts again after it
QR_WAIT = 600          # seconds a login waits for the code to be scanned
TEMPORARY = 75         # exit code: try again later (the service restarts it)
SIGNED_OUT = ('AuthKeyUnregisteredError', 'SessionRevokedError', 'SessionExpiredError', 'UserDeactivatedError',
              'UserDeactivatedBanError', 'AuthKeyDuplicatedError', 'AuthKeyInvalidError')
APP_BLOCKED = ('ApiIdInvalidError', 'ApiIdPublishedFloodError')
PHOTO_PAUSE = (3.0, 6.0)  # seconds between two profile photos, at least


def emit(event, **data):
    print(json.dumps({'event': event, **data}), flush=True)


def error_name(error):
    return type(error).__name__


def stop_reason(error):
    """'signed_out' or 'app_blocked' for an error that ends this session or this app ID, else None."""
    name = error_name(error)
    return 'signed_out' if name in SIGNED_OUT else 'app_blocked' if name in APP_BLOCKED else None


def flood_seconds(error):
    return int(getattr(error, 'seconds', 0) or 0) if error_name(error) in ('FloodWaitError', 'FloodPremiumWaitError', 'SlowModeWaitError') else 0


def qr_matrix(url):
    """The QR code for a login link as rows of 0 and 1, which the dashboard draws."""
    import qrcode
    code = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M)
    code.add_data(url)
    code.make(fit=True)
    return [''.join('1' if cell else '0' for cell in row) for row in code.get_matrix()]


def classify(entity, dialog=None):
    """{'id', 'kind', 'name', 'members', 'muted', 'archived'} of a Telegram user, group or channel."""
    kind = type(entity).__name__
    if kind == 'User':
        chat = 'self' if getattr(entity, 'is_self', False) else 'bot' if getattr(entity, 'bot', False) else 'dm'
        name = ' '.join(p for p in (getattr(entity, 'first_name', None), getattr(entity, 'last_name', None)) if p) or (getattr(entity, 'username', None) or 'Telegram chat')
        members = 2
    elif kind in ('Chat', 'ChatForbidden'):
        chat, name, members = 'group', getattr(entity, 'title', '') or 'Telegram group', getattr(entity, 'participants_count', None)
    elif kind in ('Channel', 'ChannelForbidden'):
        chat = 'group' if getattr(entity, 'megagroup', False) else 'channel'
        name, members = getattr(entity, 'title', '') or 'Telegram group', getattr(entity, 'participants_count', None)
    else:
        chat, name, members = 'other', 'Telegram chat', None
    muted = archived = False
    if dialog is not None:
        settings = getattr(getattr(dialog, 'dialog', None), 'notify_settings', None)
        until = getattr(settings, 'mute_until', None)
        if isinstance(until, dt.datetime):
            muted = until > timeutil.clock()
        elif isinstance(until, int):
            muted = until > time.time()
        archived = bool(getattr(dialog, 'archived', False) or getattr(dialog, 'folder_id', None) == 1)
    return {'id': str(peer_id(entity, dialog)), 'kind': 'channel' if chat == 'other' else chat, 'name': name[:200],
            'members': members if isinstance(members, int) else None, 'muted': muted, 'archived': archived}


def peer_id(entity, dialog=None):
    if dialog is not None and getattr(dialog, 'id', None) is not None:
        return dialog.id
    kind, raw = type(entity).__name__, getattr(entity, 'id', 0)
    if kind in ('Chat', 'ChatForbidden'):
        return -raw
    if kind in ('Channel', 'ChannelForbidden'):
        return -(10 ** 12) - raw
    return raw


def save_chat(db, seal, chat, include=()):
    skipped = ts.readable(chat, include)
    if chat['kind'] == 'dm' and ts.forgotten(db)(chat['id']):  # someone deleted permanently: not read, their name not kept
        chat, skipped = {**chat, 'name': ''}, 'forgotten'
    db.execute('INSERT INTO chats(id, kind, name, members, muted, archived, skipped, updated_at) VALUES (?,?,?,?,?,?,?,?) '
               'ON CONFLICT(id) DO UPDATE SET kind=excluded.kind, name=excluded.name, members=excluded.members, muted=excluded.muted, '
               'archived=excluded.archived, skipped=excluded.skipped, updated_at=excluded.updated_at',
               (chat['id'], chat['kind'], seal.seal(chat['name']), chat['members'], int(chat['muted']), int(chat['archived']), skipped, ts.now()))
    return skipped


def media_kind(message):
    for attribute, name in (('photo', 'photo'), ('video', 'video'), ('voice', 'voice note'), ('audio', 'audio'), ('sticker', 'sticker'),
                            ('gif', 'GIF'), ('document', 'file'), ('geo', 'location'), ('contact', 'contact'), ('poll', 'poll')):
        if getattr(message, attribute, None):
            return name
    return 'other' if getattr(message, 'media', None) else ''


def sender_name(message, chat_name):
    sender = getattr(message, 'sender', None)
    if sender is None:
        return chat_name
    if type(sender).__name__ == 'User':
        return ' '.join(p for p in (getattr(sender, 'first_name', None), getattr(sender, 'last_name', None)) if p) or getattr(sender, 'username', None) or chat_name
    return getattr(sender, 'title', None) or chat_name


def reaction_counts(value):
    """Telegram's counts and which were chosen by the linked account; custom and paid reactions aren't emoji."""
    return [[r.reaction.emoticon, r.count, r.chosen_order is not None] for r in (getattr(value, 'results', None) or [])[:100]
            if getattr(r.reaction, 'emoticon', '')]


def save_message(db, seal, chat_id, message, chat_name):
    """One message into the store (again after an edit). Service messages (joined, changed the title) are not kept, nor
    a message in a chat with, or from, someone deleted permanently."""
    if getattr(message, 'action', None) is not None:
        return False
    date = message.date if message.date.tzinfo else message.date.replace(tzinfo=dt.timezone.utc)
    out = bool(getattr(message, 'out', False))
    gone = ts.forgotten(db)
    if gone(str(chat_id)) or (not out and gone(str(getattr(message, 'sender_id', '') or ''))):
        return False
    name = 'You' if out else sender_name(message, chat_name)
    db.execute('INSERT INTO messages(chat_id, msg_id, from_me, sender_id, sender_name, text, media_type, occurred_at, edited, deleted, reply_to, reactions, forwarded) '
               'VALUES (?,?,?,?,?,?,?,?,?,0,?,?,?) ON CONFLICT(chat_id, msg_id) DO UPDATE SET text=excluded.text, media_type=excluded.media_type, '
               'edited=excluded.edited, sender_name=excluded.sender_name, reactions=excluded.reactions, forwarded=excluded.forwarded',
               (str(chat_id), int(message.id), int(out), None if out else str(getattr(message, 'sender_id', '') or ''),
                seal.seal(name[:200]), seal.seal((getattr(message, 'message', None) or '')[:40000]), media_kind(message),
                date.astimezone(dt.timezone.utc).isoformat(), int(getattr(message, 'edit_date', None) is not None),
                getattr(message, 'reply_to_msg_id', None), seal.seal(json.dumps(reaction_counts(getattr(message, 'reactions', None)))),
                int(getattr(message, 'fwd_from', None) is not None)))  # a forward is someone else's words, also when the owner sent it
    return True


class Mirror:
    """The follow loop's state, apart from Telethon so it is tested with a stand-in client."""

    def __init__(self, client, store, seal, include=(), sleep=asyncio.sleep, clock=time.monotonic):
        self.client, self.store, self.seal, self.include = client, Path(store), seal, {str(i) for i in include}
        self.db = ts.connect(store)
        self.sleep, self.clock = sleep, clock
        self.names = {}
        self.last_send = -SEND_GAP
        self.next_photo = 0.0
        self.me = None

    def chat_row(self, chat_id):
        return self.db.execute('SELECT * FROM chats WHERE id=?', (str(chat_id),)).fetchone()

    async def refresh_chats(self):
        """The chat list once: which chats are read, and their names. One page of dialogs per 100 chats."""
        seen = []
        async for dialog in self.client.iter_dialogs(limit=None, ignore_migrated=True):
            chat = classify(dialog.entity, dialog)
            skipped = save_chat(self.db, self.seal, chat, self.include)
            ts.read_outbox(self.db, chat['id'], getattr(getattr(dialog, 'dialog', None), 'read_outbox_max_id', None))
            self.db.commit()  # the dialog iterator can wait for Telegram between rows
            self.names[chat['id']] = chat['name']
            seen.append((chat['id'], skipped, getattr(dialog, 'date', None)))
        ts.set_state(self.db, chats_at=ts.now())
        return seen

    async def backfill(self, seen, days=ts.BACKFILL_DAYS):
        """The last `days` days of the chats it reads, once, newest chats first, slowly."""
        await self.read_back(seen, timeutil.clock() - dt.timedelta(days=days), BACKFILL_CHATS, 300)
        ts.set_state(self.db, backfilled_at=ts.now(), backfill_days=days)

    async def catch_up(self, days=ts.BACKFILL_DAYS):
        """At a start and after a sleep: the chat list, the first read when there was none, and what came in since the
        mirror last kept up. `read_to` moves only once all of it is in, so a catch-up cut short is done again."""
        started, state = ts.now(), ts.get_state(self.db)
        seen = await self.refresh_chats()
        if not state.get('backfilled_at'):
            await self.backfill(seen, days)
        if state.get('read_to'):
            since = dt.datetime.fromisoformat(state['read_to']) - dt.timedelta(seconds=CATCH_UP_MARGIN)
            await self.read_back(seen, max(since, timeutil.clock() - dt.timedelta(days=CATCH_UP_DAYS)), None, CATCH_UP_MESSAGES)
        ts.set_state(self.db, read_to=started)

    def behind(self):
        """The computer slept, or the loop stood still: what came in meanwhile may never have arrived."""
        read_to = ts.get_state(self.db).get('read_to')
        return not read_to or timeutil.clock() - dt.datetime.fromisoformat(read_to) > dt.timedelta(seconds=CATCH_UP_MARGIN)

    async def read_back(self, seen, since, chats, limit):
        """The first `chats` chats with something since then, `limit` messages of each at most."""
        recent = [(cid, date) for cid, skipped, date in seen if not skipped and isinstance(date, dt.datetime)
                  and (date if date.tzinfo else date.replace(tzinfo=dt.timezone.utc)) >= since]
        for cid, _ in recent[:chats]:
            async for message in self.client.iter_messages(int(cid), limit=limit):
                date = message.date if message.date.tzinfo else message.date.replace(tzinfo=dt.timezone.utc)
                if date < since:
                    break
                save_message(self.db, self.seal, cid, message, self.names.get(cid, 'Telegram chat'))
                self.db.commit()  # outbox writes must not wait for remote history pages
            await self.sleep(random.uniform(*CHAT_PAUSE))

    async def on_message(self, chat_id, message, chat=None):
        """A new or edited message, kept when its chat is one it reads."""
        row = self.chat_row(chat_id)
        if row is None:
            entity = chat or await message.get_chat()
            info = classify(entity)
            info['id'] = str(chat_id)
            save_chat(self.db, self.seal, info, self.include)
            self.names[info['id']] = info['name']
            row = self.chat_row(chat_id)
        if row['skipped']:
            return False
        kept = save_message(self.db, self.seal, chat_id, message, self.names.get(str(chat_id)) or self.seal.open(row['name']) or 'Telegram chat')
        self.db.commit()
        return kept

    def on_deleted(self, chat_id, ids):
        """Deleted messages stay as deleted rows (their text gone). Without a chat (a private chat or a small group,
        where message IDs are the account's own), every chat that is not a channel."""
        for mid in ids:
            if chat_id is None:
                self.db.execute("UPDATE messages SET deleted=1, text=NULL WHERE msg_id=? AND chat_id NOT LIKE '-100%'", (int(mid),))
            else:
                self.db.execute('UPDATE messages SET deleted=1, text=NULL WHERE chat_id=? AND msg_id=?', (str(chat_id), int(mid)))
        self.db.commit()

    def on_read(self, event):
        if not event.inbox and not event.contents:
            ts.read_outbox(self.db, event.chat_id, event.max_id)
            self.db.commit()

    async def outbox(self):
        """The next queued row: a send the owner approved, or a logout. Returns 'logout' after logging out."""
        row = self.db.execute("SELECT * FROM outbox WHERE status='queued' ORDER BY created_at, rowid LIMIT 1").fetchone()
        if not row:
            return None
        done = lambda status, **values: (self.db.execute(
            'UPDATE outbox SET status=?, msg_id=?, error=?, done_at=? WHERE id=?',
            (status, values.get('msg_id'), values.get('error'), ts.now(), row['id'])), self.db.commit())
        if row['op'] == 'logout':
            try:
                await self.client.log_out()
            finally:
                ts.forget_session(self.store)
                done('done')
                ts.set_state(self.db, error='logged_out')
            return 'logout'
        if row['op'] not in ('send', 'react') or not row['approval'] or not row['chat_id']:
            done('failed', error='not_approved')
            return 'failed'
        chat = self.chat_row(row['chat_id'])
        if chat is None or chat['skipped']:
            done('failed', error='chat_not_read')
            return 'failed'
        wait = SEND_GAP - (self.clock() - self.last_send)
        if wait > 0:
            await self.sleep(wait)
            chat = self.chat_row(row['chat_id'])
            if chat is None or chat['skipped']:
                done('failed', error='chat_not_read')
                return 'failed'
        claimed = self.db.execute("UPDATE outbox SET status='sending' WHERE id=? AND status='queued'", (row['id'],)).rowcount
        self.db.commit()
        if not claimed:
            return None
        text = self.seal.open(row['text'])
        self.last_send = self.clock()
        try:
            if row['op'] == 'react':
                from telethon.tl.functions.messages import SendReactionRequest
                from telethon.tl.types import ReactionEmoji
                input_ = json.loads(text)
                await self.client(SendReactionRequest(peer=await self.client.get_input_entity(int(row['chat_id'])),
                                                      msg_id=input_['message'], reaction=[ReactionEmoji(input_['emoji'])] if input_['emoji'] else []))
                done('sent', msg_id=input_['message'])
                return 'sent'
            sent = await self.client.send_message(int(row['chat_id']), text, link_preview=False)
        except Exception as error:  # noqa: BLE001 - every refusal is said on the to-do, and nothing is retried
            if stop_reason(error):
                raise
            seconds = flood_seconds(error)
            if seconds or getattr(error, 'code', None) in (400, 403, 404):
                done('failed', error='flood_wait:%d' % seconds if seconds else error_name(error)[:80])
                return 'failed'
            return None  # a transport timeout or disconnect may have happened after dispatch
        save_message(self.db, self.seal, row['chat_id'], sent, self.names.get(row['chat_id'], 'Telegram chat'))
        done('sent', msg_id=int(sent.id))
        return 'sent'


    def reads_person(self, user_id):
        """Whether someone is in a chat it reads: their private chat, or a small group they wrote in."""
        return bool(self.db.execute("SELECT 1 FROM chats WHERE id=? AND kind='dm' AND skipped=''", (user_id,)).fetchone()
                    or self.db.execute("SELECT 1 FROM messages m JOIN chats c ON c.id=m.chat_id WHERE m.sender_id=? AND c.kind='group' "
                                       "AND c.skipped='' LIMIT 1", (user_id,)).fetchone())

    async def photo(self):
        """The next profile photo the app asked for, the small one only, paced and within the day's budget. Returns
        the answer ('done', 'none', 'failed', 'flood') or None when there was nothing to do now."""
        if self.clock() < self.next_photo:
            return None
        state = ts.get_state(self.db)
        stamp = timeutil.clock()
        if (state.get('photos_until') or '') > stamp.isoformat(timespec='seconds'):
            return None
        today = stamp.strftime('%Y-%m-%d')
        used = state.get('photos_count', 0) if state.get('photos_day') == today else 0
        if used >= ts.PHOTOS_PER_DAY:
            return None
        # An answer the app never took (it found a photo elsewhere meanwhile) goes after 30 days.
        self.db.execute("DELETE FROM photo_asks WHERE status!='queued' AND done_at<?", ((stamp - dt.timedelta(days=30)).isoformat(),))
        row = self.db.execute("SELECT user_id FROM photo_asks WHERE status='queued' ORDER BY asked_at, rowid LIMIT 1").fetchone()
        if not row:
            return None
        user_id = row['user_id']
        if not user_id.isdigit() or not self.reads_person(user_id):
            ts.answer_photo(self.db, self.seal, user_id, 'none')
            return 'none'
        self.next_photo = self.clock() + random.uniform(*PHOTO_PAUSE)
        ts.set_state(self.db, photos_day=today, photos_count=used + 1)
        try:
            entity = await self.client.get_entity(int(user_id))
            photo = getattr(entity, 'photo', None)
            if photo is None or type(photo).__name__ == 'UserProfilePhotoEmpty':
                ts.answer_photo(self.db, self.seal, user_id, 'none')
                return 'none'
            data = await self.client.download_profile_photo(entity, file=bytes, download_big=False)
        except Exception as error:  # noqa: BLE001 - a photo is never worth stopping the chats for
            if stop_reason(error):
                raise
            seconds = flood_seconds(error)
            if seconds:  # the ask stays queued; no photo is asked until the wait is over
                ts.set_state(self.db, photos_until=(stamp + dt.timedelta(seconds=seconds)).isoformat(timespec='seconds'))
                return 'flood'
            ts.answer_photo(self.db, self.seal, user_id, 'failed')
            return 'failed'
        return ts.answer_photo(self.db, self.seal, user_id, 'done' if data else 'none',
                               str(getattr(photo, 'photo_id', '') or '')[:64] or None, data or None)

    async def group(self):
        """The next group the app asked about (chat_groups.refresh_telegram): its small photo and its members, for a
        small group it reads only, paced like the photos and within GROUPS_PER_DAY. Members are people only: never
        the owner, never a bot. Returns the answer ('done', 'none', 'failed', 'flood') or None when there was nothing to
        do now."""
        if self.clock() < self.next_photo:
            return None
        state = ts.get_state(self.db)
        stamp = timeutil.clock()
        if (state.get('photos_until') or '') > stamp.isoformat(timespec='seconds'):
            return None
        today = stamp.strftime('%Y-%m-%d')
        used = state.get('groups_count', 0) if state.get('groups_day') == today else 0
        if used >= ts.GROUPS_PER_DAY:
            return None
        ts.old_answers_gone(self.db, (stamp - dt.timedelta(days=30)).isoformat())
        row = self.db.execute("SELECT chat_id FROM group_asks WHERE status='queued' ORDER BY asked_at, rowid LIMIT 1").fetchone()
        if not row:
            return None
        chat_id = row['chat_id']
        read = self.db.execute("SELECT members FROM chats WHERE id=? AND kind='group' AND skipped=''", (chat_id,)).fetchone()
        if not read or not chat_id.lstrip('-').isdigit():
            return ts.answer_group(self.db, self.seal, chat_id, 'none')
        self.next_photo = self.clock() + random.uniform(*PHOTO_PAUSE)
        ts.set_state(self.db, groups_day=today, groups_count=used + 1)
        try:
            entity = await self.client.get_entity(int(chat_id))
            photo = getattr(entity, 'photo', None)
            data = None
            if photo is not None and type(photo).__name__ != 'ChatPhotoEmpty':
                data = await self.client.download_profile_photo(entity, file=bytes, download_big=False)
            # A bigger group the owner opted in (telegram_include) keeps no list: a part of it would mislead.
            small = (read['members'] or 0) <= ts.GROUP_LIMIT
            members = [] if small else None
            for user in await self.client.get_participants(entity, limit=ts.GROUP_LIMIT) if small else ():
                if getattr(user, 'is_self', False) or getattr(user, 'bot', False) or getattr(user, 'deleted', False):
                    continue
                name = ' '.join(p for p in (getattr(user, 'first_name', None), getattr(user, 'last_name', None)) if p)
                members.append({'id': str(getattr(user, 'id', '')), 'name': name[:200], 'username': getattr(user, 'username', None) or None})
        except Exception as error:  # noqa: BLE001 - a group's photo is never worth stopping the chats for
            if stop_reason(error):
                raise
            seconds = flood_seconds(error)
            if seconds:  # the ask stays queued; nothing is asked until the wait is over
                ts.set_state(self.db, photos_until=(stamp + dt.timedelta(seconds=seconds)).isoformat(timespec='seconds'))
                return 'flood'
            return ts.answer_group(self.db, self.seal, chat_id, 'failed')
        forgotten = ts.forgotten(self.db)
        members = None if members is None else [m for m in members if m['id'].isdigit() and not forgotten(m['id'])]
        return ts.answer_group(self.db, self.seal, chat_id, 'done', data or None, members)


def lock(store):
    handle = open(Path(ts.private_dir(store)) / ts.LOCK_NAME, 'a')
    try:
        portable.lock(handle, blocking=False)
    except BlockingIOError:
        handle.close()
        return None
    return handle


def app_of(path):
    app = ts.read_app(path)
    if not app:
        emit('error', code='no_app', message='No Telegram app ID: add your own, or the one this Machine gets from its hosting.')
        raise SystemExit(2)
    return app


def client_for(args, session_text, receive=False):
    from telethon import TelegramClient
    from telethon.sessions import StringSession
    api_id, api_hash = app_of(args.app)
    return TelegramClient(StringSession(session_text or ''), api_id, api_hash, device_model=DEVICE,
                          system_version=f'{platform.system()} {platform.machine()}'.strip(), app_version=APP_VERSION,
                          lang_code='en', system_lang_code='en', flood_sleep_threshold=60, request_retries=3,
                          connection_retries=5, retry_delay=5, auto_reconnect=True, catch_up=receive, receive_updates=receive)


RESEND = '\x00resend'  # the owner asked for the login code again
# Where Telegram sent a login code (auth.SentCode's type), as the dashboard says it
SENT_VIA = {'SentCodeTypeApp': 'app', 'SentCodeTypeSms': 'sms', 'SentCodeTypeSmsWord': 'sms', 'SentCodeTypeSmsPhrase': 'sms',
            'SentCodeTypeFirebaseSms': 'sms', 'SentCodeTypeCall': 'call', 'SentCodeTypeFlashCall': 'call',
            'SentCodeTypeMissedCall': 'call', 'SentCodeTypeFragmentSms': 'fragment', 'SentCodeTypeEmailCode': 'email',
            'SentCodeTypeSetUpEmailRequired': 'email_setup'}


def read_answer(field, stream=None):
    """One JSON line from the dashboard (through onboarding): {"code": ...}, {"password": ...} or {"resend": true}."""
    line = (stream or sys.stdin).readline()
    if not line:
        raise SystemExit(TEMPORARY)
    try:
        data = json.loads(line)
        value = RESEND if data.get('resend') is True else data.get(field)
    except (ValueError, AttributeError):
        value = None
    return str(value or '')


def sent_event(sent):
    """What the owner is told about a login code: where it went, and how it can come next. Never the code."""
    kind = type(getattr(sent, 'type', None)).__name__
    via = SENT_VIA.get(kind, 'other')
    data = {'via': via, 'kind': kind[:60]}
    pattern = getattr(sent.type, 'email_pattern', None) or getattr(sent.type, 'prefix', None)
    if isinstance(pattern, str) and via in ('email', 'call'):
        data['to'] = pattern[:80]  # Telegram's own masked form, such as j***@example.com
    if getattr(sent, 'next_type', None) is not None:
        data['next'] = SENT_VIA.get(type(sent.next_type).__name__, 'other')
    if isinstance(getattr(sent, 'timeout', None), int):
        data['wait'] = sent.timeout
    return data


async def login(client, store, seal, phone=None, ask=read_answer, wait=QR_WAIT):
    """Logs this device in: a QR code to scan in Telegram (Settings, Devices, Link Desktop Device), or a code Telegram
    sends to the owner's own Telegram app for their phone number. Then the cloud password, if the account has one."""
    from telethon import errors
    from telethon.tl.functions.account import GetPasswordRequest
    db = ts.connect(store)
    await client.connect()

    async def password():
        try:
            hint = (await client(GetPasswordRequest())).hint or ''
        except Exception:  # noqa: BLE001 - the hint is only a help
            hint = ''
        for _ in range(3):
            emit('password', hint=hint[:100])
            try:
                await client.sign_in(password=ask('password'))
                return
            except errors.PasswordHashInvalidError:
                emit('password_wrong')
        raise RuntimeError('password_wrong')

    if phone:
        from telethon.tl.functions.auth import ResendCodeRequest
        sent = await client.send_code_request(phone)
        info = sent_event(sent)
        if info['via'] == 'email_setup':  # Telegram sends no code until the account has a login email: the QR code works
            raise RuntimeError('email_setup_required')
        emit('code_sent', **info)
        wrong = resent = 0
        while True:
            code = ask('code')
            if code == RESEND:
                resent += 1
                if resent > 3:
                    emit('code_resend_failed', reason='too_many')
                    continue
                try:
                    sent = await client(ResendCodeRequest(phone, sent.phone_code_hash))
                    emit('code_sent', again=True, **sent_event(sent))
                except Exception as error:  # noqa: BLE001 - no other way left, or a wait: said, and the old code still works
                    wait = flood_seconds(error)
                    emit('code_resend_failed', reason=error_name(error)[:60], **({'wait': wait} if wait else {}))
                continue
            try:
                await client.sign_in(phone=phone, code=code, phone_code_hash=sent.phone_code_hash)
                break
            except errors.SessionPasswordNeededError:
                await password()
                break
            except errors.PhoneCodeExpiredError:
                emit('code_expired')
            except (errors.PhoneCodeInvalidError, errors.PhoneCodeEmptyError):
                wrong += 1
                if wrong >= 3:
                    raise RuntimeError('code_wrong') from None
                emit('code_wrong')
    else:
        qr = await client.qr_login()
        until = time.monotonic() + wait
        while True:
            emit('qr', url=qr.url, matrix=qr_matrix(qr.url), expires=qr.expires.isoformat())
            left = min(until - time.monotonic(), max(5.0, (qr.expires - timeutil.clock()).total_seconds()))
            if left <= 0:
                raise RuntimeError('qr_expired')
            try:
                await qr.wait(timeout=left)
                break
            except asyncio.TimeoutError:
                if time.monotonic() >= until:
                    raise RuntimeError('qr_expired') from None
                await qr.recreate()
            except errors.SessionPasswordNeededError:
                await password()
                break
    me = await client.get_me()
    ts.save_session(store, seal, client.session.save())
    if ts.get_state(db).get('identity') != ts.identity(me.id):
        ts.set_state(db, read_to=None)
    ts.set_state(db, identity=ts.identity(me.id), linked_at=ts.now(), error=None, backfilled_at=None)
    name = ' '.join(p for p in (getattr(me, 'first_name', None), getattr(me, 'last_name', None)) if p)
    emit('connected', identity=ts.identity(me.id), name=name[:100])
    await client.disconnect()


async def follow(client, mirror, refresh=REFRESH_CHATS, days=ts.BACKFILL_DAYS):
    """Keeps the store in step until Telegram ends the session or a long flood wait stops it."""
    from telethon import events
    from telethon.utils import get_peer_id
    from telethon.tl.functions.account import UpdateStatusRequest
    from telethon.tl.types import UpdateMessageReactions
    db = mirror.db
    await client.connect()
    if not await client.is_user_authorized():
        raise_signed_out()
    me = await client.get_me()
    if ts.get_state(db).get('identity') not in (None, ts.identity(me.id)):
        ts.set_state(db, error='signed_out')
        return 0
    await client(UpdateStatusRequest(offline=True))  # the owner's own apps say whether they are online
    async def arrived(event):
        await mirror.on_message(event.chat_id, event.message)

    async def deleted(event):
        mirror.on_deleted(event.chat_id, event.deleted_ids)

    async def read(event):
        mirror.on_read(event)

    async def reacted(update):
        db.execute('UPDATE messages SET reactions=? WHERE chat_id=? AND msg_id=? AND deleted=0',
                   (mirror.seal.seal(json.dumps(reaction_counts(update.reactions))), str(get_peer_id(update.peer)), update.msg_id))
        db.commit()

    client.add_event_handler(arrived, events.NewMessage())
    client.add_event_handler(arrived, events.MessageEdited())
    client.add_event_handler(deleted, events.MessageDeleted())
    client.add_event_handler(read, events.MessageRead())
    client.add_event_handler(reacted, events.Raw(types=UpdateMessageReactions))
    before = ts.get_state(db)
    if before.get('backfilled_at') and not before.get('read_to'):
        ts.set_state(db, read_to=before.get('last_ok'))  # a store from before read_to: its last sign of life
    ts.set_state(db, error=None, flood_until=None, last_ok=ts.now())

    async def outbox():
        while client.is_connected():
            if await mirror.outbox() == 'logout':
                return 0
            await asyncio.sleep(OUTBOX_TICK)
        return TEMPORARY

    tasks = (asyncio.create_task(outbox()), asyncio.create_task(follow_chats(client, mirror, days, refresh)))
    try:
        done, _ = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        for task in tasks:
            if task in done and task.exception():
                raise task.exception()
        return 0 if tasks[0] in done and tasks[0].result() == 0 else TEMPORARY
    finally:
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)


async def follow_chats(client, mirror, days, refresh):
    db = mirror.db
    await mirror.catch_up(days)
    refreshed, beat = time.monotonic(), time.monotonic()
    while client.is_connected():
        await mirror.photo()
        await mirror.group()
        if time.monotonic() - refreshed > refresh:
            await mirror.refresh_chats()
            refreshed = time.monotonic()
        if time.monotonic() - beat > 60:
            ts.save_session(mirror.store, mirror.seal, client.session.save())  # a moved data center changes it
            if mirror.behind():
                await mirror.catch_up(days)
            ts.set_state(db, last_ok=ts.now(), read_to=ts.now())
            beat = time.monotonic()
        await asyncio.sleep(2)


def raise_signed_out():
    raise type('AuthKeyUnregisteredError', (Exception,), {})()


async def logout(client):
    await client.connect()
    if await client.is_user_authorized():
        await client.log_out()


def run(args):
    if args.command == 'version':
        import telethon
        print(json.dumps({'telethon': telethon.__version__}))
        return 0
    store = Path(args.store).expanduser()
    held = lock(store)
    if held is None:
        emit('error', code='busy', message='Another Telegram mirror holds this store.')
        return TEMPORARY if args.command == 'follow' else 3
    seal = ts.sealer(store, args.database)
    db = ts.connect(store)
    try:
        session = ts.load_session(store, seal)
    except Exception:  # noqa: BLE001 - sealed with another key
        ts.set_state(db, error='session_unreadable')
        return 0
    if args.command == 'login':
        if session:
            emit('error', code='already', message='This store is logged in already.')
            return 3
        client = client_for(args, None)
        try:
            asyncio.run(login(client, store, seal, phone=args.phone))
        except SystemExit:
            raise
        except Exception as error:  # noqa: BLE001 - said to the dashboard as one short code
            code = stop_reason(error) or (str(error) if isinstance(error, RuntimeError) else error_name(error))
            wait = flood_seconds(error)
            emit('error', code=code[:60], **({'wait': wait} if wait else {}))
            if stop_reason(error) == 'app_blocked':
                ts.set_state(db, error='app_blocked')
            return 1
        return 0
    if args.command == 'logout':
        if session:
            try:
                asyncio.run(logout(client_for(args, session)))
            except Exception as error:  # noqa: BLE001 - the session goes from this Machine either way
                emit('error', code=stop_reason(error) or error_name(error)[:60])
        ts.forget_session(store)
        ts.set_state(db, error='logged_out')
        emit('logged_out')
        return 0
    if not session:
        ts.set_state(db, error=ts.get_state(db).get('error') or 'signed_out')
        return 0  # nothing to follow: Connections asks to log in again
    if ts.get_state(db).get('error') in ts.ERRORS or ts.get_state(db).get('error') == 'logged_out':
        return 0  # stopped for a reason only the owner can fix (log in again, an app ID): never retried by itself
    include = [c for c in (args.include or '').split(',') if c]
    client = client_for(args, session, receive=True)
    mirror = Mirror(client, store, seal, include)
    try:
        return asyncio.run(follow(client, mirror, days=max(1, min(int(args.days or ts.BACKFILL_DAYS), 30))))
    except Exception as error:  # noqa: BLE001 - every stop leaves its reason in the store for the app
        reason, seconds = stop_reason(error), flood_seconds(error)
        if reason:
            if reason == 'signed_out':
                ts.forget_session(store)
            ts.set_state(db, error=reason)
            return 0
        if seconds:
            ts.set_state(db, flood_until=(timeutil.clock() + dt.timedelta(seconds=seconds)).isoformat(timespec='seconds'))
            time.sleep(min(seconds, FLOOD_LIMIT))
        print('telegram mirror stopped:', error_name(error), file=sys.stderr, flush=True)
        return TEMPORARY


def main(argv=None):
    parser = argparse.ArgumentParser(description='The Telegram chats mirror of The Machine')
    parser.add_argument('--store')
    parser.add_argument('--app', help='file with TELEGRAM_API_ID= and TELEGRAM_API_HASH= lines')
    parser.add_argument('--lib', required=True, help='where the pinned libraries are unpacked (telegram_release.install)')
    parser.add_argument('--database', help="The Machine's database, whose message key seals the store")
    parser.add_argument('--include', help='chat IDs to read although muted, archived or big, comma separated')
    parser.add_argument('--days', type=int, help='how many days back the first start reads (bootstrap_days, 1 to 30)')
    parser.add_argument('command', choices=('login', 'follow', 'logout', 'version'))
    parser.add_argument('--phone')
    args = parser.parse_args(argv)
    from machine.setup import telegram_release
    try:  # this pin's libraries, unpacked once (an update with a new pin unpacks the new one here)
        lib = telegram_release.installed(Path(args.lib).expanduser()) or telegram_release.install(Path(args.lib).expanduser())
    except (OSError, RuntimeError) as error:
        emit('error', code='libraries', message=str(error)[:200])
        return TEMPORARY
    sys.path.insert(0, str(lib))
    if args.command != 'version' and not (args.store and args.app):
        parser.error('--store and --app are needed')
    return run(args)


if __name__ == '__main__':
    sys.exit(main())
