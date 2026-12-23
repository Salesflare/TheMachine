"""The owner's own Telegram bot without OpenClaw (`telegram_direct`, off by default): The Machine sends its to-dos to it and takes
the taps itself. Only while OpenClaw is off here (`openclaw_off`): a bot has one reader at a time. The bot's token stays where
OpenClaw keeps it (openclaw.json), and the messages and buttons are the same, so going back needs nothing. No library: Telegram's
own HTTP API (https://core.telegram.org/bots/api). The taps: machine/app/telegram_taps.py."""
import html
import json
import re
import socket
import urllib.error
import urllib.request
from pathlib import Path

from machine.model_usage import telegram_account, telegram_on

API = 'https://api.telegram.org'
LIMIT = 4096  # characters of a message, as shown
_MARKS = re.compile(r'''
    ^(?P<fence>`{3,})[^\n`]*\n(?P<block>.*?)\n(?P=fence)[ ]*$
  | \\(?P<plain>[!-/:-@\[-`{-~])
  | (?P<ticks>`+)(?P<code>[^\n]+?)(?P=ticks)
  | \[(?P<label>(?:\\.|[^\]\\\n])*)\]\((?P<url>(?:https?://|mailto:|tel:)[^\s)]+)\)
  | \*\*(?P<bold>(?:\\.|[^\\\n])+?)\*\*
  | (?<!\w)_(?P<italic>(?:\\.|[^_\\\n])+)_(?!\w)
  | ^\#{1,6}[ ]+(?P<title>[^\n]+)$''', re.X | re.M | re.S)


class Refused(Exception):
    """Telegram took the call and said no. code: its number (400, 401, 403, 409, 429)."""

    def __init__(self, code, why):
        super().__init__(f'telegram {code}: {why}')
        self.code, self.why = code, why


class NotReached(OSError):
    """Telegram was never reached, so nothing went out."""


def token(config):
    """The bot's token as OpenClaw has it (channels.telegram, or the account of it that talks to the owner); '' when it has none, or
    keeps it where only OpenClaw can read it."""
    import onboarding  # late: it imports this app's own modules
    try:
        own = (config or {}).get('openclaw_config')
        settings = onboarding.json5(Path(own).expanduser().read_text(encoding='utf-8')) if own else onboarding.openclaw_settings()
        channel = settings['channels']['telegram']
        name = telegram_account(config)
        own = (channel.get('accounts') or {}).get(name) or (channel if name == 'default' else {})
        if channel.get('proxy') or own.get('proxy') or channel.get('apiRoot') or own.get('apiRoot'):
            return ''  # a way out of the owner's own: not followed here
        found = own.get('botToken') or own.get('tokenFile') and Path(own['tokenFile']).expanduser().read_text(encoding='utf-8')
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        return ''
    return found.strip() if isinstance(found, str) and re.fullmatch(r'\s*\d+:[\w-]+\s*', found) else ''


def direct(config):
    """Whether The Machine talks to the bot itself."""
    config = config or {}
    return config.get('telegram_direct') is True and config.get('openclaw_off') is True and telegram_on(config) and bool(token(config))


def call(config, method, params, timeout=30):
    """Telegram's answer to one call. Raises NotReached, Refused, or another OSError when it may have gone through."""
    request = urllib.request.Request(f'{API}/bot{token(config)}/{method}', data=json.dumps(params).encode(), headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read())['result']
    except urllib.error.HTTPError as error:
        try:
            why = str(json.loads(error.read()).get('description') or '')
        except (OSError, ValueError, AttributeError):
            why = ''
        if error.code >= 500:
            raise OSError(f'telegram {error.code}') from None
        raise Refused(error.code, why) from None
    except urllib.error.URLError as error:  # never with the address, which has the token in it
        kind = NotReached if isinstance(error.reason, (socket.gaierror, ConnectionRefusedError)) else OSError
        raise kind(type(error.reason).__name__) from None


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


def deliver(config, args):
    """What telegram_request sends or edits, straight to the bot: {'messageId'}. Raises as call() does."""
    params = {'chat_id': str(config['telegram_owner']), 'text': as_html(fitting(args['message'])), 'parse_mode': 'HTML',
              'link_preview_options': {'is_disabled': True}, 'reply_markup': args.get('reply_markup') or keyboard(args.get('presentation'))}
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
