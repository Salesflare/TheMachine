"""The owner's own Telegram bot without OpenClaw: The Machine sends its to-dos to it and takes the taps itself. Either a bot of The
Machine's own (`own`, set up in Settings, Notifications: machine/app/telegram_own.py), also beside an OpenClaw that runs, or the one
OpenClaw has (`telegram_direct`, off by default). That one only while OpenClaw is off here (`openclaw_off`): a bot has one reader at a time. Where OpenClaw runs for the owner alone
(`"unused"`) it stays that reader: we only send, with links in place of buttons (links_only). The bot's token stays where
OpenClaw keeps it (openclaw.json), and the messages and buttons are the same, so going back needs nothing. No library: Telegram's
own HTTP API (https://core.telegram.org/bots/api). The taps: machine/app/telegram_taps.py."""
import base64
import html
import http.client
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

import i18n
from machine import notify, openclaw_off, stickers, telegram_cache
from machine.config import ROOT
from machine.credentials.vault import write_private
from machine.dashboard_link import dashboard_link
from machine.model_usage import telegram_account, telegram_on

API = 'https://api.telegram.org'
QUICK = 8     # seconds for an edit, or the answer to a tap
SILENT = 20   # and how long nothing is asked after Telegram didn't answer
_rest = {'until': 0.0}
_had = {}     # (a bot's id, a sticker's name) -> its file_id at that bot, which has the picture from then on
LIMIT = 4096  # characters of a message, as shown
MOST = 20_000_000  # bytes of a file a bot may fetch
own, own_file, TOKEN = telegram_cache.own_bot, telegram_cache.own_file, telegram_cache.TOKEN  # The Machine's own bot
# In a copy of the config, in memory only: the bot its messages were sent with before ({'token'}, or {} for OpenClaw's), to put links in them
BEFORE = '_telegram_before'
carry = None  # the app's way to the one bot for everybody, through our cloud: (method, params, timeout) -> Telegram's answer (machine/app/telegram_shared.py)
_MARKS = re.compile(r'''
    ^(?P<fence>`{3,})[^\n`]*\n(?P<block>.*?)\n(?P=fence)[ ]*$
  | \\(?P<plain>[!-/:-@\[-`{-~])
  | (?<!`)(?P<ticks>`{1,4})(?!`)(?P<code>[^\n]+?)(?<!`)(?P=ticks)(?!`)
  | \[(?P<label>(?:\\.|[^\[\]\\\n])*)\]\((?P<url>(?:https?://|mailto:|tel:)[^\s)]+)\)
  | \*\*(?P<bold>(?:\\.|[^\\\n])+?)\*\*
  | (?<!\w)_(?P<italic>(?:\\.|[^_\\\n])+)_(?!\w)
  | ^\#{1,6}[ ]+(?P<title>[^\n]+)$''', re.X | re.M | re.S)


class Refused(Exception):
    """Telegram took the call and said no. code: its number (400, 401, 403, 409, 429)."""

    def __init__(self, code, why, wait=0):
        super().__init__(f'telegram {code}: {why}')
        self.code, self.why, self.wait = code, why, wait


class NotReached(OSError):
    """Telegram was never reached, so nothing went out."""


class Unclear(OSError):
    """No answer came: it may have gone through."""


def not_sent(error):
    """Whether it surely didn't go, and can go later."""
    return isinstance(error, NotReached) or getattr(error, 'code', None) == 429


def openclaw_bots(config):
    """(the ids of the bots OpenClaw reads, whether those are all of them). An id is the part of a token before the colon; the token of a
    bot can be where only OpenClaw can read it, then its messages in the owner's chat say which it is."""
    import onboarding  # late, as in token()
    ids, sure = set(), True
    try:
        given = (config or {}).get('openclaw_config')
        settings = onboarding.json5(Path(given).expanduser().read_text(encoding='utf-8')) if given else onboarding.openclaw_settings()
        accounts = onboarding.telegram_accounts(settings) if (settings.get('channels') or {}).get('telegram') else {}
    except FileNotFoundError:
        return ids, True
    except (OSError, ValueError, AttributeError, TypeError):
        accounts, sure = {}, False
    for account in accounts.values():
        found = account.get('botToken')
        if not found and account.get('tokenFile'):
            try:
                found = Path(account['tokenFile']).expanduser().read_text(encoding='utf-8')
            except (OSError, TypeError):
                found = None
        if isinstance(found, str) and TOKEN.fullmatch(found.strip()):
            ids.add(found.split(':')[0].strip())
        else:
            sure = False
    if not sure and (seen := telegram_cache.bot_ids(config)):
        ids, sure = ids | seen, True
    return ids, sure


def ours(config):
    """The Machine's own bot, or the shared one, in a copy with BEFORE too; {} for OpenClaw's."""
    before = (config or {}).get(BEFORE)
    return own(config) if before is None else before


def token(config):
    """The Machine's own bot's token (own), else the bot's token as OpenClaw has it (channels.telegram, or the account of it that talks to the owner); '' when it has none, or
    keeps it where only OpenClaw can read it."""
    if (found := ours(config)).get('token') or found.get('shared'):
        return found.get('token') or ''  # the shared one's is on no Machine
    import onboarding  # late: it imports this app's own modules
    try:
        own_ = (config or {}).get('openclaw_config')
        settings = onboarding.json5(Path(own_).expanduser().read_text(encoding='utf-8')) if own_ else onboarding.openclaw_settings()
        channel = settings['channels']['telegram']
        name = telegram_account(config)
        account = (channel.get('accounts') or {}).get(name) or (channel if name == 'default' else {})
        if channel.get('proxy') or account.get('proxy') or channel.get('apiRoot') or account.get('apiRoot'):
            return ''  # a way out of the owner's own: not followed here
        found = account.get('botToken') or account.get('tokenFile') and Path(account['tokenFile']).expanduser().read_text(encoding='utf-8')
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        return ''
    return found.strip() if isinstance(found, str) and re.fullmatch(r'\s*\d+:[\w-]+\s*', found) else ''


def direct(config):
    """Whether The Machine sends to the bot itself."""
    config = config or {}
    if (found := ours(config)).get('token') or found.get('shared'):
        return telegram_on(config)
    allowed = openclaw_off.unused(config) or config.get('telegram_direct') is True and openclaw_off.on(config)
    return allowed and telegram_on(config) and bool(token(config))


def reads(config):
    """Whether it is the bot's reader too. OpenClaw is where it runs for the owner alone."""
    if BEFORE in (config or {}):
        return False
    return direct(config) and (bool(own(config)) or not openclaw_off.unused(config))


def doctor(config):
    """The doctor's line (mark, words, fix) where OpenClaw is off, so its pairing says nothing."""
    if reads(config):
        return '✓', 'Telegram: The Machine answers your bot itself', ''
    return '✗', 'Telegram has no bot that The Machine can use', 'dashboard: Settings, Notifications, Telegram'


def hand_over(config):
    """The bot this Machine talks to, for our cloud to read for everybody from now on: {'token', 'owner'}. Only for a pipe
    (`assistant telegram hand-over`). Nothing changes here: once Telegram answers the cloud alone, it says so, and this copy goes (telegram_shared.py)."""
    found, owner = token(config), str((config or {}).get('telegram_owner') or '')
    if not found or not re.fullmatch(r'\d+', owner):
        raise ValueError('this Machine has no Telegram bot of its own to hand over')
    return {'token': found, 'owner': owner}


def take_back(config, given):
    """The way back: the bot is this Machine's own again. Its name. The app reads it after a restart."""
    try:
        found = str(json.loads(given)['token'])
        if not TOKEN.fullmatch(found):
            raise ValueError
    except (ValueError, KeyError, TypeError):
        raise ValueError('nothing usable came in, so nothing changed') from None
    me = call({**(config or {}), BEFORE: {'token': found}}, 'getMe', {})
    write_private(own_file(config), json.dumps({'token': found, 'id': str(me['id']), 'name': str(me['username']), 'title': str(me.get('first_name') or '')}).encode() + b'\n')
    return str(me['username'])


def resting():
    return _rest['until'] > time.monotonic()


def call(config, method, params, timeout=None, file=None):
    """Telegram's answer to one call. file: (the field it is for, its name, its bytes), sent along. Raises NotReached, Refused, or Unclear when it may have gone through. While Telegram
    asked for a rest, or right after it didn't answer, nothing is asked: Refused at once, so nothing else waits for it."""
    if (left := _rest['until'] - time.monotonic()) > 0:
        raise Refused(429, 'resting', left)
    if ours(config).get('shared'):
        if carry is None:
            raise NotReached('no way there')
        try:
            return carry(method, params)
        except (Refused, NotReached, Unclear) as error:
            if not_sent(error) or isinstance(error, Unclear):
                _rest['until'] = time.monotonic() + (getattr(error, 'wait', 0) or SILENT)
            raise
    timeout = timeout or (30 if method == 'sendMessage' else QUICK)
    body, kind = (json.dumps(params).encode(), 'application/json') if not file else _form(params, *file)
    request = urllib.request.Request(f'{API}/bot{token(config)}/{method}', data=body, headers={'Content-Type': kind})
    return json.loads(_answer(request, timeout))['result']


def _form(params, field, name, data):
    """multipart/form-data: how Telegram takes a file."""
    edge = uuid.uuid4().hex
    fields = ''.join(f'--{edge}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n' for k, v in params.items())
    head = f'{fields}--{edge}\r\nContent-Disposition: form-data; name="{field}"; filename="{name}"\r\nContent-Type: image/webp\r\n\r\n'
    return head.encode() + data + f'\r\n--{edge}--\r\n'.encode(), f'multipart/form-data; boundary={edge}'


def sticker(config, name):
    """One of the robot's stickers (machine/stickers.py), to the owner's chat. Raises as call() does. Its picture goes to the bot once, until the app
    starts again. The shared bot has them itself: our cloud only gets the name."""
    to, file = {'chat_id': str(config['telegram_owner'])}, stickers.STICKERS[name][0]
    if ours(config).get('shared'):
        return call(config, 'sendSticker', {**to, 'sticker': name})
    at = token(config).partition(':')[0], name
    if at in _had:
        return call(config, 'sendSticker', {**to, 'sticker': _had[at]})
    sent = call(config, 'sendSticker', to, 30, ('sticker', file, (ROOT / 'brand' / file).read_bytes()))
    if found := (sent.get('sticker') or {}).get('file_id'):
        _had[at] = found
    return sent


def react(config, message_id, emoji):
    """The bot's reaction on a message in the owner's chat, in place of the one it had there. Raises as call() does."""
    return call(config, 'setMessageReaction', {'chat_id': str(config['telegram_owner']), 'message_id': message_id, 'reaction': [{'type': 'emoji', 'emoji': emoji}]})


def _answer(request, timeout):
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.read(MOST)
    except urllib.error.HTTPError as error:
        try:
            said = json.loads(error.read())
            why, wait = str(said.get('description') or ''), float((said.get('parameters') or {}).get('retry_after') or 0)
        except (OSError, ValueError, AttributeError, TypeError):
            why, wait = '', 0
        if error.code == 429:
            _rest['until'] = time.monotonic() + (wait or SILENT)
        if error.code >= 500:
            raise Unclear(f'telegram {error.code}') from None
        raise Refused(error.code, why, wait) from None
    except urllib.error.URLError as error:  # never with the address, which has the token in it
        _rest['until'] = time.monotonic() + SILENT
        # urllib raises this only until the request is out: no network, no connection or no handshake in time. One cut while it went may be there
        kind = Unclear if isinstance(error.reason, (ConnectionResetError, BrokenPipeError)) else NotReached
        raise kind(type(error.reason).__name__) from None
    except (TimeoutError, ConnectionError, http.client.HTTPException) as error:
        _rest['until'] = time.monotonic() + SILENT
        raise Unclear(type(error).__name__) from None


def fetched(config, file_id):
    """The bytes of a file somebody sent to the bot."""
    found = call(config, 'getFile', {'file_id': file_id})
    if 'data' in found:  # the shared bot's: its files need the token too, so our cloud passes them on
        return base64.b64decode(found['data'])
    path = str(found['file_path'])
    return _answer(urllib.request.Request(f'{API}/file/bot{token(config)}/{urllib.parse.quote(path)}'), 60)


def as_html(text):
    """The Markdown our messages are written in, as the HTML Telegram takes."""
    out, at = [], 0
    for m in _MARKS.finditer(text):
        out.append(html.escape(text[at:m.start()], quote=False))
        at = m.end()
        if m['fence']:
            out.append(f'<pre>{html.escape(m["block"], quote=False)}</pre>')
        elif m['plain']:
            out.append(html.escape(m['plain'], quote=False))
        elif m['ticks']:
            out.append(f'<code>{html.escape(m["code"], quote=False)}</code>')
        elif m['url']:
            out.append(f'<a href="{html.escape(m["url"])}">{as_html(m["label"])}</a>')
        elif m['italic']:
            out.append(f'<i>{as_html(m["italic"])}</i>')
        else:
            out.append(f'<b>{as_html(m["bold"] or m["title"])}</b>')
    return ''.join(out) + html.escape(text[at:], quote=False)


def escaped(text):
    """Words as they are, for a message in Markdown."""
    return re.sub(r'([\\`*_{}\[\]()#+.!>|~-])', r'\\\1', text)


def plain(text):
    return html.unescape(re.sub(r'<[^>]+>', '', as_html(text)))


def fitting(text):
    """The text, cut at a line where it is longer than a message may be; the whole of it is on the dashboard."""
    if len(plain(text).encode('utf-16-le')) // 2 <= LIMIT:
        return text
    lines = text.split('\n')
    while len(lines) > 1 and len('\n'.join(lines).encode('utf-16-le')) // 2 > LIMIT - 40:
        lines.pop()
    cut = '\n'.join(lines)[:LIMIT - 40]
    return cut + ('\n```' if cut.count('```') % 2 else '') + '\n…'


def size(text):
    return len(text.encode('utf-16-le')) // 2


def parts(text):
    """The text as the messages it takes, cut between lines, else between words. A block of code that is cut goes on as one."""
    if size(plain(text)) <= LIMIT:
        return [text]
    out, now, fence = [], '', ''
    lines = [piece for line in text.split('\n') for piece in _pieces(line, LIMIT - 200)]
    for line in lines:
        if now and size(now) + size(line) > LIMIT - 100:
            out.append(now + (f'\n{fence}' if fence else ''))
            now = fence
        now = f'{now}\n{line}' if now else line
        if ticks := re.match(r'`{3,}', line):
            fence = '' if fence and line.strip() == fence else fence or ticks[0]
    return [part for part in (*out, now) if part.strip()]


def _pieces(line, most):
    while size(line) > most:
        cut = line[:most // 2].rfind(' ') if ' ' in line[:most // 2] else most // 2
        yield line[:cut]
        line = line[cut:].lstrip(' ')
    yield line


def mark(value):
    """A button's value as OpenClaw writes it, so its buttons work here and ours work there."""
    found = 2166136261
    for letter in value:
        found = (found ^ ord(letter)) * 16777619 & 0xffffffff
    short = ''
    while found:
        found, left = divmod(found, 36)
        short = '0123456789abcdefghijklmnopqrstuvwxyz'[left] + short
    return f'tgcb1:{(short or "0")[:5].rjust(5, "0")}:{value}'


def value_of(data):
    """A tapped button's value; None for one that isn't ours."""
    value = str(data or '')
    if value.startswith('tgcb1:'):
        value = value[12:] if mark(value[12:]) == value else ''
    return value if value.startswith('assistant:') else None


def keyboard(presentation):
    rows = [[{'text': b['label'], **({'url': b['action']['url']} if b['action']['type'] == 'url' else {'callback_data': mark(b['action']['value'])})}
             for b in block['buttons']] for block in (presentation or {}).get('blocks') or () if block.get('type') == 'buttons']
    return {'inline_keyboard': [row for row in rows if row]}


def links_only(config, presentation):
    """The buttons of a message whose taps OpenClaw would get: those that open something stay, and all others become one that opens the
    to-do on the dashboard."""
    buttons = [b for block in (presentation or {}).get('blocks') or () if block.get('type') == 'buttons' for b in block['buttons']]
    links = [b for b in buttons if b['action']['type'] == 'url']
    taps, root = [b['action']['value'] for b in buttons if b['action']['type'] != 'url'], dashboard_link(config)
    if taps and root:
        to_do = next((m[1] for m in (re.match(r'assistant:([a-f0-9]{16}):', value) for value in taps) if m), None)
        url = notify.todo_link(root, to_do) if to_do else root
        if url not in [b['action']['url'] for b in links]:
            links.append({'label': i18n.t('Open'), 'action': {'type': 'url', 'url': url}})
    return {'blocks': [{'type': 'buttons', 'buttons': links}]}


def deliver(config, args):
    """What telegram_request sends or edits, straight to the bot: {'messageId'}. Raises as call() does. A text longer than a message may be
    goes as several, and the last one has the buttons and is the one that is changed later; `messageIds` are all of them."""
    if args['action'] != 'edit' and len(told := parts(args['message'])) > 1:
        more, went = {**args, 'presentation': None}, []
        for n, words in enumerate(told):
            try:
                found = deliver(config, {**(args if n == len(told) - 1 else more), 'message': words, 'silent': args.get('silent') or n > 0,
                                         'replyTo': None if n else args.get('replyTo')})
                went.append(found['messageId'])
            except (Refused, NotReached) as error:
                if not n:
                    raise
                raise Unclear(f'telegram took {n} of {len(told)} parts: {type(error).__name__}') from None  # some of it is there: never sent again
        return {**found, 'messageIds': went}
    shown = keyboard(args.get('presentation')) if reads(config) else keyboard(links_only(config, args.get('presentation')))
    params = {'chat_id': str(config['telegram_owner']), 'text': as_html(fitting(args['message'])), 'parse_mode': 'HTML',
              'link_preview_options': {'is_disabled': True}, 'reply_markup': reads(config) and args.get('reply_markup') or shown}
    if args['action'] == 'edit':
        method, params['message_id'] = 'editMessageText', int(args['messageId'])
    else:
        method, params['disable_notification'] = 'sendMessage', bool(args.get('silent'))
        if args.get('replyTo'):
            params['reply_parameters'] = {'message_id': int(args['replyTo']), 'allow_sending_without_reply': True}
    try:
        found = call(config, method, params)
    except Refused as refused:
        if 'not modified' in refused.why:
            return {'messageId': str(args['messageId'])}
        if "can't parse entities" not in refused.why:
            raise
        params.pop('parse_mode')  # it refused the marks, so nothing went out: the same words without them
        found = call(config, method, {**params, 'text': plain(fitting(args['message']))})
    return {'messageId': str(found['message_id'])}
