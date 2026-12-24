"""Sending on iMessage, as on Signal: one owner-approved text into an existing conversation of the owner's own Messages
on their Mac (machine/sources/imessage.py). check() validates a draft (next_actions.validate); ImessageTransport sends
an approved one through Messages with AppleScript (osascript, the text and the chat as its arguments, never in the
script), on the Mac itself ('imessage-mac') or through The Machine desktop app on it ('imessage-desktop'), which takes
it from OUTBOX with its next check-in and says what came of it (imessage_sent). Never a new conversation, never a file
and never a tapback: Messages' AppleScript has no way to send one."""
import contextlib
import sqlite3
import subprocess
import threading
import time

from machine.owner_error import OwnerError
from machine.sources import imessage
from machine.step_labels import to_shown

FIELDS = {'kind', 'label', 'account_id', 'chat_id', 'to_name', 'body'}
MAX_LENGTH = 4000
# Messages' AppleScript: the chat by Messages' own id (chat.db's chat.guid), the text as the second argument
SCRIPT = 'on run argv\n tell application "Messages" to send (item 2 of argv) to chat id (item 1 of argv)\nend run'
OSASCRIPT = '/usr/bin/osascript'
# What osascript's errors mean for the owner: -1743 Automation for Messages not allowed, -1728 no such chat
REFUSALS = {'-1743': 'automation', '-1728': 'no_chat', '-600': 'messages_off'}
SAID = {'automation': 'Allow The Machine to control Messages: System Settings, Privacy & Security, Automation. Nothing was sent.',
        'no_chat': 'Messages couldn’t find that conversation on the Mac. Nothing was sent.',
        'messages_off': 'Messages isn’t running on the Mac. Nothing was sent.',
        'offline': 'Your Mac isn’t connected right now, so nothing was sent. Open The Machine on it and tap Send again.'}


def check(value, config, imessage_chats, reply_spots=None):
    """An iMessage draft as the card keeps it: a conversation from this to-do's own iMessage messages."""
    if set(value) - FIELDS:
        raise OwnerError('Unsupported iMessage fields; plain text only, no files')
    account = next((a for a in config['accounts'] if a['id'] == value.get('account_id') and a.get('service') == imessage.SERVICE
                    and a.get('transport') in imessage.TRANSPORTS), None)
    if not account or account.get('shared'):
        raise OwnerError('Use the owner’s iMessage connection')
    result = {'kind': 'imessage', 'account_id': account['id']}
    if value.get('label'):
        if value['label'] != 'Send' and not str(value['label']).startswith('Send '):
            raise OwnerError('iMessage button labels must say Send, such as Send reply')
        result['label'] = value['label']
    chat = (imessage_chats or {}).get(str(value.get('chat_id') or ''))
    if not chat or chat.get('account_id') != account['id'] or not imessage.CHAT_GUID.fullmatch(str(value['chat_id'])):
        raise ValueError('Send only in an existing iMessage conversation: one from this task’s own messages (its metadata.chat_id)')
    result.update(chat_id=str(value['chat_id']), to_name=chat.get('name') or 'iMessage conversation', max_length=MAX_LENGTH)
    to_shown(result, chat)  # a group says so on its Send sheet (next_actions.validate's to_line), never just a name
    body = value.get('body')
    if not isinstance(body, str) or not body.strip() or len(body) > MAX_LENGTH or '\x00' in body:
        raise OwnerError(f'Provide the concrete iMessage text, at most {MAX_LENGTH} characters')
    result['body'] = body.strip()
    return result


_SENT = imessage.SENT_SQL.replace("'{chat}'", '?').replace('{after}', '?')  # SENT_SQL's text is also the desktop app's


def command(chat, body):
    """The osascript call that sends `body` into `chat`: both as arguments, so nothing in them is read as AppleScript."""
    if not imessage.CHAT_GUID.fullmatch(str(chat)) or not isinstance(body, str) or not body or '\x00' in body:
        raise ValueError('chat')
    return [OSASCRIPT, '-e', SCRIPT, chat, body]


def said(code):
    """A refused send's line on its to-do."""
    return 'Last attempt failed: ' + SAID.get(code, 'Messages refused this iMessage. Nothing was sent; change it or try again.')


def refusal(stderr):
    """osascript's error as one of REFUSALS' codes, or 'failed'."""
    return next((code for number, code in REFUSALS.items() if f'({number})' in str(stderr or '')), 'failed')


class Outbox:
    """The desktop app's sends, in this Machine's memory: each waits for the app's next check-in (TAKE seconds at most,
    else it never goes), is taken once, and waits for what the app says came of it. A restart forgets them: a send
    taken and not answered stays unconfirmed, never sent twice."""
    TAKE = 60

    def __init__(self, clock=time.monotonic):
        self.lock, self.items, self.clock, self.seen = threading.Lock(), {}, clock, {}

    def heard(self, account_id):
        """The desktop app checked in for this account just now."""
        with self.lock:
            self.seen[account_id] = self.clock()

    def there(self, account_id, seconds):
        """Whether the app checked in for this account in the last `seconds`."""
        with self.lock:
            at = self.seen.get(account_id)
            return at is not None and self.clock() - at <= seconds

    def put(self, account_id, job, chat, body):
        with self.lock:
            self.items[job] = {'account': account_id, 'chat': chat, 'body': body, 'at': self.clock(), 'taken': False,
                               'done': threading.Event(), 'result': None}
            return self.items[job]

    def take(self, account_id):
        """The sends waiting for this account's Mac, marked taken; those past TAKE go unsent."""
        out = []
        with self.lock:
            for job, item in list(self.items.items()):
                if item['account'] != account_id or item['taken']:
                    continue
                if self.clock() - item['at'] > self.TAKE:
                    item['result'] = {'rejected': 'offline'}
                    item['done'].set()
                    self.items.pop(job)
                    continue
                item['taken'] = True
                out.append({'id': job, 'chat': item['chat'], 'body': item['body']})
        return out

    def waiting(self, account_id):
        with self.lock:
            return any(i['account'] == account_id and not i['taken'] for i in self.items.values())

    def answer(self, account_id, job, guid=None, error=None):
        """What the Mac says of a send it took: its message's guid, or why Messages refused it. False for one it never had."""
        with self.lock:
            item = self.items.get(job)
            if not item or item['account'] != account_id or not item['taken']:
                return False
            item['result'] = {'message_id': 'imessage:' + guid} if guid and imessage.GUID.fullmatch(guid) else (
                {'rejected': error if error in SAID else 'failed'} if error else {})
            item['done'].set()
            self.items.pop(job)
            return True

    def wait(self, job, item, seconds):
        item['done'].wait(seconds)
        with self.lock:
            if item['result'] is None:  # never handed out again: not taken, nothing went; taken and not answered, unconfirmed
                self.items.pop(job, None)
                if not item['taken']:
                    return {'rejected': 'offline'}
            return item['result'] or {}


OUTBOX = Outbox()


class ImessageTransport:
    """Sends one owner-approved iMessage text into an existing conversation, on the Mac or through its desktop app."""
    WAIT = 120  # seconds a send waits for the Mac: the app checks in every few seconds while one waits
    HEARD = 120  # the desktop app checked in this recently, else the Mac is asleep or off and nothing is queued

    def __init__(self, config, run=subprocess.run, outbox=OUTBOX, home=None, sleep=time.sleep):
        self.config, self.run, self.outbox, self.home, self.sleep = config, run, outbox, home, sleep

    def account(self, action):
        return next(a for a in self.config['accounts'] if a['id'] == action['account_id'] and a.get('service') == imessage.SERVICE)

    def preflight(self, action, store=None):
        if action['kind'] != 'imessage':
            raise OwnerError('Only an owner-approved iMessage message can use the iMessage transport')
        if not imessage.CHAT_GUID.fullmatch(str(action.get('chat_id') or '')):
            raise OwnerError('That iMessage conversation can’t be sent to. Nothing was sent.')
        account = self.account(action)
        if account.get('transport') == imessage.LOCAL and imessage.readable(self.home):
            raise OwnerError('The Machine can’t read Messages on this Mac: give it Full Disk Access. Nothing was sent.')

    def send(self, action, job, *, mirror_wait=None):
        account = self.account(action)
        if account.get('transport') == imessage.DESKTOP:
            return self.send_desktop(account, action, job, mirror_wait)
        return self.send_local(action)

    def send_desktop(self, account, action, job, mirror_wait=None):
        """Queued for the desktop app only while it is there (it checked in in the last HEARD seconds); else refused,
        nothing sent."""
        if not self.outbox.there(account['id'], self.HEARD):
            return {'rejected': 'offline'}
        item = self.outbox.put(account['id'], job['id'], action['chat_id'], action['body'])
        with mirror_wait or contextlib.nullcontext():
            return self.outbox.wait(job['id'], item, self.WAIT)

    def newest(self):
        with contextlib.closing(imessage.open_db(self.home)) as db:
            return db.execute('SELECT coalesce(max(ROWID),0) FROM message').fetchone()[0]

    def sent_guid(self, chat, after):
        with contextlib.closing(imessage.open_db(self.home)) as db:
            row = db.execute(_SENT, (chat, int(after))).fetchone()
        return row[0] if row else None

    def send_local(self, action):
        try:
            before = self.newest()
        except Exception:  # noqa: BLE001 - chat.db unreadable: nothing was sent
            raise OwnerError('The Machine can’t read Messages on this Mac: give it Full Disk Access. Nothing was sent.') from None
        done = self.run(command(action['chat_id'], action['body']), capture_output=True, text=True, timeout=60)
        if done.returncode != 0:
            return {'rejected': refusal(done.stderr)}
        for _ in range(20):  # Messages writes the row as it sends
            try:
                guid = self.sent_guid(action['chat_id'], before)
            except (imessage.SourceError, sqlite3.Error):
                guid = None
            if guid:
                return {'message_id': 'imessage:' + guid}
            self.sleep(0.25)
        return {}

    def react(self, action, job, emoji, previous):
        raise OwnerError('Tapbacks can’t be sent from here: Messages has no way to send one. Nothing was sent.')

    def reconcile(self, action, job):
        return {}
