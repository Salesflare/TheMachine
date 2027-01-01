"""A sticker for a sticker, or for a message that is only an emoji, in Chat and in Telegram (machine/stickers.py says which
gets which). Without words and without a model. Only while nothing waits for them: after a question, or with a draft or a to-do that needs their
word, it goes to the chat. There an emoji they typed is their answer, as any word is; a sticker is never a yes to anything that sends, changes
or approves (no_yes).

Asked for one in words, the chat's own first reply says which (KEY), in Chat and in Telegram, alone or with its words."""
import json
import random
import time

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
LOOKS = (1.5, 2.5)  # seconds he looks at one before his goes
IN_A_ROW = 3        # stickers he sends back; then a line, and after that only reactions
LATELY = .5         # hours that count for that
KEY = ', "sticker": string or null'
LINE = ('sticker: yours, only when they ask for one, a "question"; answer "" if it says enough. "any", also for another, or the one that fits their words: ' + ', '.join(stickers.ASKED) + '.')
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
    """The same for what came to Telegram beside the chat. A thumbs up or a check mark under a new to-do or a request looks like a yes to it, so it gets none back."""
    if db.execute('SELECT 1 FROM suggestions WHERE feedback_until>? LIMIT 1', (timeutil.now(),)).fetchone():
        return True  # Ask for changes waits for their words
    if name not in ('thumbs-up', stickers.DONE):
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


def line_means(row):
    """Which one a line of theirs is, when it is nothing else."""
    name = row['data'].get('sticker')
    return None if row['data'].get('ids') or row['data'].get('reacted') else name if name in stickers.STICKERS else stickers.meant(row['text'])


def lately(app, key=''):
    """(the sticker he sent last in this chat, how many times in a row he answered one of theirs just now)."""
    with app.store.connect() as db:
        if main_chat.on(app.config):
            turns = [(t['asked'] and lines.hours(t['asked']['at']) < LATELY and line_means(t['asked']), any(r['data'].get('sticker') or r['data'].get('enough') for r in t['answers']) or t['asked'] and chat_reactions.shown(t['asked']), [r['data'].get('sticker') for r in t['answers']])
                     for t in lines.recent(db, 1 << 62)]
        else:
            turns = [(stickers.meant(json.loads(asked)['text']), True, [json.loads(asked).get('sticker') or stickers.meant(answer)]) for asked, answer, _ in telegram_said.before(db, key, LATELY)]
    row = 0
    for theirs_, answered, _ in reversed(turns):
        if not theirs_:
            break
        row += bool(answered)
    return next((n for _, _, mine in reversed(turns) for n in reversed(mine) if n), None), row


def answer(app, names, rows, surface, key='', typed=False):
    """What they get for these: {'sticker'}, {'words'} or {'react'}. typed: the last one is an emoji."""
    last, row = lately(app, key)
    if row >= IN_A_ROW:
        if (row > IN_A_ROW or names[-1] == 'sad') and chat_reactions.may(app, rows, surface):
            return {'react': {'emoji': '❤️', 'only': True}}
        if names[-1] != 'sad':
            return {'words': enough()}
    return {'sticker': stickers.back(names, last, typed)}


def enough():
    return random.choice((i18n.t('I’m nearly out of stickers. They don’t grow on motherboards.'), i18n.t('You win this one. My sticker arm needs a rest.'),
                          i18n.t('That’s a lot of stickers. My circuits are blushing.')))


def looks():
    """Until when he looks at it."""
    return time.monotonic() + random.uniform(*LOOKS)


def in_chat(app, rows):
    """For messages typed in Chat: the robot's sticker as its answer. False: they go to the model."""
    if not all(r['via'] == 'app' and line_means(r) for r in rows) or main_chat_voice.open_one(app)[1] or chat_waits(app, rows[0]['id']):
        return False
    until, rows, more = looks(), list(rows), []
    while not more and time.monotonic() < until:  # one they add meanwhile joins; with anything else waiting he is done looking
        if app.stop.wait(min(.1, max(0, until - time.monotonic()))):
            return True  # still waits: it has its turn after the start
        with app.store.connect() as db:
            more = [r for r in lines.waiting(db) if r['id'] > rows[-1]['id']]
        while more and more[0]['via'] == 'app' and line_means(more[0]):
            rows.append(more.pop(0))
    send(app, rows, answer(app, [line_means(r) for r in rows], rows, 'chat', typed=not rows[-1]['data'].get('sticker')))
    return True


def send(app, rows, found):
    """His answer as a line of Chat."""
    name = found.get('sticker')
    main_chat.finish(app, rows, stickers.emoji(name) if name else found.get('words', ''), data={'sticker': name} if name else {'enough': True}, react=found.get('react'))


def alone(message):
    """A sticker in Telegram, or a typed message that is only an emoji."""
    return bool(message.get('sticker') or not any(message.get(k) for k in ('caption', 'photo', 'document')) and stickers.meant(message.get('text')))


def goes(app, key, message):
    """Whether this one in the Telegram bot is answered here, not by the chat."""
    name = stickers.meant(message.get('text'))
    if not name or not alone(message) or message.get('tried') or message.get('reply_to_message') or message.get('forward_origin') or main_chat_voice.open_one(app)[1]:
        return False
    with app.store.connect() as db:
        if telegram_waits(app, db, key, name):
            return False
        before = telegram_said.before(db, key)
        if not main_chat.on(app.config) and before and (asked(before[-1][1]) or needs_them(app, db, before[-1][2])):
            return False
    return not main_chat.on(app.config) or not chat_waits(app)


def in_telegram(app, messages, add, look, say):
    """For those in the Telegram bot, {key: message}: the keys of the ones this answers, with one sticker. The others go to the chat, also when the sticker couldn't be sent.
    add(key, message): theirs as a line in Chat, None with Chat off. look(them, fits): he looks at it; what fits joins. False when the app stops. say(key, words, others)."""
    got = {k: m for k, m in messages.items() if goes(app, k, m)}
    if not got or not look(got, lambda k, m: goes(app, k, m)):
        return list(got)  # the app stops: kept as they came, they have their turn after the start
    *others, key = got
    found = answer(app, [stickers.meant(m['text']) for m in got.values()], [], 'telegram', key, not got[key].get('sticker'))
    with app.store.connect() as db:
        for k, m in got.items():  # from here on it may be there: a restart never sends it again
            telegram_said.asks(db, k, json.dumps({'text': m['text'], 'given': [], 'message': {**m, 'tried': True}}))
    messages.update(got)
    sent = to_telegram(app, found['sticker']) if 'sticker' in found else chat_reactions.to_telegram(app, key, found['react']) if 'react' in found else True
    if not sent:
        return []
    rows = [line for k, m in got.items() if (line := add(k, m))]
    if rows:
        send(app, rows, found)
    if 'words' in found:
        say(key, found['words'], others)
        return list(got)
    with app.store.connect() as db:
        telegram_said.asks(db, key, '' if rows else json.dumps({'text': got[key]['text'], 'given': [], 'sticker': found['sticker']}), others)
        telegram_said.answered(db, key, '')
        if 'sticker' in found:
            chat_reactions.there(app, db, key, [sent])
    return list(got)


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


def wanted(found, last=None):
    """The one the first reply sends, or None. last: the one he sent last, for "any"."""
    name = found.get('sticker')
    return stickers.some(last) if name == 'any' else name if isinstance(name, str) and name in stickers.ASKED else None


def without(words):
    """An answer whose sticker couldn't be sent."""
    return f"{words}\n\n{i18n.t('I couldn’t send the sticker just now. Ask me again in a minute.')}".strip()


def theirs(message):
    """What Chat keeps of a sticker they sent: which of the robot's own it is, or only that it was one."""
    sent = message.get('sticker') or {}
    return (sent.get('set_name') == stickers.PACK and stickers.meant(sent.get('emoji')) or True) if sent else None


from machine.app import chat_reactions  # noqa: E402 - it builds on this
