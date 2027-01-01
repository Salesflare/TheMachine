"""A sticker for a sticker, or for a message that is only an emoji, in Chat and in Telegram (machine/stickers.py says which
gets which). Without words and without a model. Only while nothing waits for them: after a question, or with a draft or a to-do that needs their
word, it goes to the chat. There an emoji they typed is their answer, as any word is; a sticker is never a yes to anything that sends, changes
or approves (no_yes).

Asked for one in words, the chat's own first reply says which (KEY), in Chat and in Telegram, alone or with its words."""
import json

import i18n
from machine import ai_access, stickers, todo_states
from machine.app import main_chat, main_chat_voice
from machine.bot import run
from machine.config import LOG
from machine.delivery import telegram_bot as bot
from machine.store import main_chat as lines, telegram_said
import timeutil

ASKS = ('?', '？', '؟', 'か。')  # in the last answer: it may be a question to them
NOD = ('They sent only a sticker. Answer it in a few words. It is never a yes: nothing is sent, changed, started or approved for it. '
       'If you had asked for one, ask them, as a question, to say so in words.')
KEY = ', "sticker": string or null'
LINE = ('sticker: yours, only when they ask for one, a "question"; answer "" if it says enough: ' + ', '.join(stickers.STICKERS) + '. Another is a different one.')
NOT_IN_SLACK = 'You have stickers in Chat and Telegram, not in Slack: say so only when asked for one.'


def no_yes(name, args, calls=()):
    """owner_tools.ask's `sure` for a sticker: whatever isn't only looking something up waits for words."""
    return None if ai_access.TOOLS[name][0] == 'read' and name not in ai_access.ASKS else 'Nothing changed. ' + NOD


def asked(words):
    return any(mark in str(words or '') for mark in ASKS)


def needs_them(app, db, sid):
    """Whether this to-do waits for their answer, or has a draft that a yes would send."""
    row = sid and db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()
    return bool(row and row['status'] not in todo_states.CLOSED and (run.asked(db, sid) or app.talk_drafts(sid)))


def chat_waits(app, number=1 << 62):
    """Whether Chat waits for something from them, before this line, or now."""
    with main_chat.LOCK:
        main_chat.settle(app)  # what a to-do came back with may be a question
        main_chat_voice.left(app)
    with app.store.connect() as db:
        before = lines.recent(db, number)
        sid, old = lines.focus(db, number)
        return bool(before and any(asked(r['text']) for r in before[-1]['answers'])) or not old and needs_them(app, db, sid)


def number(ident):
    """Telegram's number of a message, which goes up by one: from its id, or from its key here."""
    last = str(ident or '').rpartition('-')[2]
    return int(last) if last.isdigit() else 0


def telegram_waits(app, db, key, name):
    """The same for what came to Telegram beside the chat. A thumbs up under a new to-do or a request looks like a yes to it, so it gets none back."""
    if db.execute('SELECT 1 FROM suggestions WHERE feedback_until>? LIMIT 1', (timeutil.now(),)).fetchone():
        return True  # Ask for changes waits for their words
    if name != 'thumbs-up':
        return False
    last = max((number(r['id']) for r in db.execute('SELECT id FROM telegram_said WHERE id<>?', (key,))), default=0)
    came = [r['message_id'] for r in db.execute('SELECT d.message_id,s.status FROM deliveries d JOIN suggestions s ON s.id=d.suggestion_id WHERE d.message_id IS NOT NULL')
            if r['status'] not in todo_states.CLOSED_OR_SNOOZED]
    if getattr(app, 'fleet', None):
        came += [r['telegram_message_id'] for r in db.execute("SELECT telegram_message_id FROM fleet_in WHERE status='waiting' AND telegram_message_id IS NOT NULL")]
    return any(number(ident) > last for ident in came)


def picked(rows):
    """Whether these lines of Chat are only stickers, picked there behind the + (stickers.PICK)."""
    return all(r['data'].get('sticker') for r in rows)


def in_chat(app, rows, text):
    """For messages typed in Chat: the robot's sticker as its answer. False: they go to the model."""
    name = rows[-1]['data']['sticker'] if picked(rows) else stickers.meant(text)
    if not name or any(r['via'] != 'app' or r['data'].get('ids') for r in rows) or main_chat_voice.open_one(app)[1] or chat_waits(app, rows[0]['id']):
        return False
    name = stickers.back(name)
    main_chat.finish(app, rows, stickers.emoji(name), data={'sticker': name})
    return True


def alone(message):
    """A sticker in Telegram, or a typed message that is only an emoji."""
    return bool(message.get('sticker') or not any(message.get(k) for k in ('caption', 'photo', 'document')) and stickers.meant(message.get('text')))


def in_telegram(app, key, message, add):
    """For one of those in the Telegram bot; add(): theirs as a line in Chat, None with Chat off. False: it goes to the chat, also when the sticker couldn't be sent."""
    name = stickers.meant(message['text'])
    if not name or message.get('again') or message.get('reply_to_message') or message.get('forward_origin') or main_chat_voice.open_one(app)[1]:
        return False
    with app.store.connect() as db:
        if telegram_waits(app, db, key, name):
            return False
        before = telegram_said.before(db, key)
        if not main_chat.on(app.config) and before and (asked(before[-1][1]) or needs_them(app, db, before[-1][2])):
            return False
    if main_chat.on(app.config) and chat_waits(app):
        return False
    name = stickers.back(name)
    if not (sent := to_telegram(app, name)):
        return False
    if line := add():
        main_chat.finish(app, [line], stickers.emoji(name), data={'sticker': name})
    with app.store.connect() as db:
        telegram_said.asks(db, key, '' if line else json.dumps({'text': message['text'], 'given': []}))
        telegram_said.answered(db, key, '' if line else stickers.emoji(name))
        chat_reactions.there(app, db, key, [sent])
    return True


def to_telegram(app, name):
    """Sends one there: the number of its message, or None when that didn't work."""
    try:
        return bot.sticker(app.config, name)['message_id']
    except (bot.Refused, OSError, ValueError, KeyError) as error:
        LOG.info('telegram sticker not sent error=%s code=%s', type(error).__name__, getattr(error, 'code', '-'))
        return None


def may(app, surface):
    """Whether one can go with an answer here: never with the voice on."""
    return surface in ('chat', 'telegram') and not main_chat_voice.open_one(app)[1]


def wanted(found):
    """The one the first reply sends, or None."""
    name = found.get('sticker')
    return name if isinstance(name, str) and name in stickers.STICKERS else None


def without(words):
    """An answer whose sticker couldn't be sent."""
    return f"{words}\n\n{i18n.t('I couldn’t send the sticker just now. Ask me again in a minute.')}".strip()


def theirs(message):
    """What Chat keeps of a sticker they sent: which of the robot's own it is, or only that it was one."""
    sent = message.get('sticker') or {}
    return (sent.get('set_name') == stickers.PACK and stickers.meant(sent.get('emoji')) or True) if sent else None


from machine.app import chat_reactions  # noqa: E402 - it builds on this
