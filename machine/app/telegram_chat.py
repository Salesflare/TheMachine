"""Chatting with The Machine in its Telegram bot, for what is no tap and no answer to a to-do's question (machine/app/telegram_taps.py).

The same path as The Machine in Slack (machine/bot/run.py): a question is the connector's tools in a loop (machine/owner_tools.py), work is
New to-do and Do it, with the to-do's own rules for everything that goes out; what comes of it arrives as that to-do's message. Only the
owner's private chat comes here. A photo, a file and a forwarded message are things to read: never the owner's own words, and never an
instruction. The last turns are kept a week (machine/store/telegram_said.py); /new forgets them. With Chat on (`main_chat`,
machine/app/main_chat.py) it is the same conversation as in the app, kept there, and here only until its answer went."""
import contextlib
import json
import queue
import threading
import time

from machine import ai_access
import i18n
from machine import chat_files, owner_tools, todo_states, turn_steps
from machine.app import ask_connect, chat_reactions, main_chat, owner_turn, sent_files, sticker_back
from machine.bot import run
from machine.config import LOG
from machine.dashboard_link import dashboard_link
from machine.delivery import telegram_bot as bot
from machine.owner_error import OwnerError
from machine.search import ask as search_ask
from machine.store import main_chat as chat_lines, telegram_said

GATHER = .7       # seconds a message waits for what is sent with it: more photos, or what is forwarded after a word about it
TYPING = 4        # Telegram shows "typing" for five
BEFORE_CHARS = 600  # of each earlier answer, as a new message goes on from it
TRIES = (2, 10, 30)  # seconds before an answer Telegram never got is sent again
LOCK = threading.Lock()
QUOTED = 60       # characters of their question, in a word about its answer


def came(app, message):
    """Keeps a message before anything is done with it, so a restart loses none. Its key; None when it is here already."""
    with app.store.connect() as db:
        return ident(app, message) if telegram_said.came(db, ident(app, message), as_it_came(message)) else None


def as_it_came(message):
    return json.dumps({'text': message.get('text') or message.get('caption') or '', 'given': [], 'message': message})


def take(app, message, key=None):
    """One message of the owner's, answered in its turn beside the reader. key: of one that is kept already (a voice message, now in words)."""
    if key:
        with app.store.connect() as db:
            telegram_said.asks(db, key, as_it_came(message))
    elif not (key := came(app, message)):
        return
    put(app, {'key': key, 'message': message})


def put(app, item):
    with LOCK:
        waiting = app.__dict__.setdefault('_telegram_chat', queue.Queue())
        waiting.put(item)
        if not app.__dict__.get('_telegram_chatting'):
            app._telegram_chatting = threading.Thread(target=answer_all, args=(app, waiting), name='telegram-chat', daemon=True)
            app._telegram_chatting.start()


def resume(app, hear=None):
    """What a restart cut off is taken up again. hear: starts on a voice message that isn't in words yet."""
    with app.store.connect() as db:
        telegram_said.sends_cut_off(db)  # tell_owed says so
        rows = telegram_said.cut_off(db)
    for key, asked in rows:
        try:
            asked = json.loads(asked)
            message = asked.get('message')
        except (ValueError, AttributeError):
            LOG.warning('telegram: one that a restart cut off could not be read')
            continue  # one of them never stops the bot
        if message and hear and not asked['text'] and (message.get('voice') or message.get('audio')):
            hear(message, key)
        else:
            put(app, {'key': key, 'message': {**message, 'again': True}} if message else {'key': key, 'asked': asked})


def tell_owed(app):
    """The answers that couldn't go yet, now that Telegram may be there again."""
    with app.store.connect() as db:
        keys = telegram_said.owed(db)
    for key in keys:
        put(app, {'key': key})


def answer_all(app, waiting):
    while not app.stop.is_set():
        try:
            messages = [waiting.get(timeout=1)]
        except queue.Empty:
            with LOCK:
                if waiting.empty():
                    app._telegram_chatting = None
                    return
            continue
        app.stop.wait(GATHER)
        while not waiting.empty():
            messages.append(waiting.get())
        try:
            for item in messages:
                if 'asked' in item:
                    asked = item['asked']
                    attempt(app, item['key'], asked['text'], asked['given'], asked.get('files') or [], asked.get('reply'), asked.get('nod', False))
                elif 'message' not in item:
                    tell(app, item['key'])
            if new := [m for m in messages if 'message' in m]:
                together(app, new)
        except Exception as error:  # noqa: BLE001 - the next message is still answered, and this one at the next start
            LOG.warning('telegram chat error=%s', type(error).__name__)


@contextlib.contextmanager
def typing(app):
    """Telegram shows that an answer is on its way for as long as it takes."""
    over = threading.Event()

    def show():
        while True:
            with contextlib.suppress(OSError, ValueError, KeyError, bot.Refused):
                bot.call(app.config, 'sendChatAction', {'chat_id': str(app.config['telegram_owner']), 'action': 'typing'})
            if over.wait(TYPING) or app.stop.is_set():
                return
    threading.Thread(target=show, name='telegram-typing', daemon=True).start()
    try:
        yield
    finally:
        over.set()


def look(app, got, fits):
    """He is typing for a moment. What they add that fits joins got; anything else ends it, and is next. False when the app stops."""
    waiting, until = app.__dict__.get('_telegram_chat') or queue.Queue(), sticker_back.looks() - GATHER
    with typing(app):
        while time.monotonic() < until and not app.stop.wait(min(.1, max(0, until - time.monotonic()))):
            while not waiting.empty():
                item = waiting.queue[0]  # only this thread takes from it
                if 'message' not in item or not fits(item['key'], item['message']):
                    return True
                waiting.get()
                got.setdefault(item['key'], item['message'])
    return not app.stop.is_set()


def together(app, messages):
    """What was sent at once, as one: the owner's own words, and what they sent along."""
    own, keys = [], []
    with app.store.connect() as db:
        # One that comes in just as the app starts is here twice: as it came counts, not as cut off (resume)
        messages = {item['key']: item['message'] for item in sorted(messages, key=lambda i: not i['message'].get('again')) if telegram_said.waits(db, item['key'])}
    for key in [k for k, m in messages.items() if m.get('reacted')]:  # a turn of its own (chat_reactions.in_telegram)
        attempt(app, key, messages.pop(key)['text'], [], [], None)
    if all(map(sticker_back.alone, messages.values())):
        done = sticker_back.in_telegram(app, messages, lambda key, m: in_chat(app, key, m['text'], sticker=sticker_back.theirs(m)), lambda got, fits: look(app, got, fits),
                                        lambda key, words, others: only_say(app, key, words, others))
        messages = {key: m for key, m in messages.items() if key not in done}
    for key, m in messages.items():
        words = str(m.get('text') or m.get('caption') or '').strip()
        if words == '/new':
            with app.store.connect() as db:
                for before in keys:
                    telegram_said.drop(db, before)
                telegram_said.clear(db)
                if main_chat.on(app.config):
                    chat_lines.fresh(db, line_of(key))
            own, keys = [], []
            only_say(app, key, i18n.t('We start over. What can I do for you?'))
        elif words == '/help':
            only_say(app, key, help_text())
        else:
            own.append((m, words))
            keys.append(key)
    if not own:
        return
    stuck = all(m.get('sticker') for m, _ in own)
    if not stuck:  # a sticker sent together with words is left out: in the message it would read as their word. The turn is that of the last words
        own, keys = [(m, words) for m, words in own if not m.get('sticker')], sorted(keys, key=lambda k: not messages[k].get('sticker'))
    text = '\n'.join(words for m, words in own if words and not m.get('forward_origin'))
    files = [m for m, _ in own if m.get('photo') or m.get('document')]
    given = [words for m, words in own if words and m.get('forward_origin')]
    if not files and not given and (quick := run.quick(text, help_text())):
        if (react := chat_reactions.thanks(app, [], text, 'telegram')) and chat_reactions.to_telegram(app, keys[-1], react):
            main_chat.finish(app, [in_chat(app, keys[-1], text)], quick, react=react)
            return only_reacted(app, keys[-1], keys[:-1])
        main_chat.came_to(app, in_chat(app, keys[-1], text), quick)
        return only_say(app, keys[-1], quick, keys[:-1])
    asked = {'text': text, 'given': given, 'files': files, 'reply': own[-1][0].get('reply_to_message'), **({'nod': True} if stuck else {})}
    with app.store.connect() as db:
        telegram_said.asks(db, keys[-1], json.dumps(asked), keys[:-1])
    if given and not files and not text:  # forwarded without a word: something to go on from
        got = i18n.t('Got it. What should I do with it?')
        main_chat.came_to(app, in_chat(app, keys[-1], '', read=given), got)
        finish(app, keys[-1], got)
        return tell(app, keys[-1])
    attempt(app, keys[-1], text, given, files, asked['reply'], stuck)


def help_text():
    return i18n.t('Ask me anything about your messages, meetings and people, or tell me what to do. Nothing is sent without your OK. /new starts a new chat.')


def ident(app, message):
    return f"{bot.own(app.config).get('id') or 'openclaw'}-{message['message_id']}"


def only_say(app, key, words, others=()):
    """An answer that is nothing to go on from: a greeting, or why something didn't work."""
    with app.store.connect() as db:
        telegram_said.asks(db, key, '', others)
        telegram_said.answered(db, key, words, state='owed')
    tell(app, key)


def only_reacted(app, key, others=()):
    """Answered with a reaction or a sticker alone: no words are sent."""
    with app.store.connect() as db:
        telegram_said.asks(db, key, '', others)
        telegram_said.answered(db, key, '')


def attempt(app, key, text, given, files, reply, nod=False):
    """One turn, start to end. Whatever goes wrong is said in one line. nod: stickers only (owner_turn.answer)."""
    problem, line = None, in_chat(app, key, text, files=[named(m) for m in files], read=given)
    with typing(app):
        try:
            found = [read(app, m, text) for m in files]
            asked = {'text': text, 'given': given, 'files': files, 'reply': reply, 'read': [words for _, _, words in found if words], **({'nod': True} if nod else {})}
            given = [*given, *asked['read']]
            with app.store.connect() as db:
                if not telegram_said.waits(db, key):
                    return
                telegram_said.asks(db, key, json.dumps(asked))
            problem = (joined if line else turn)(app, key, text, given, [(name, data) for name, data, _ in found], reply, nod)
        except OwnerError as error:
            problem = str(error)
        except (Exception, SystemExit) as error:  # noqa: BLE001 - the owner is waiting: never silence
            LOG.warning('telegram chat error=%s', type(error).__name__)
            problem = i18n.t('Something went wrong on your Machine. Try again.')
    if problem and app.stop.is_set():
        return  # it was the stop that cut it off: answered at the next start
    if problem:
        main_chat.came_to(app, line, problem)
        return only_say(app, key, problem)
    tell(app, key)


def line_of(key):
    return 'telegram-' + key


def in_chat(app, key, text, **along):
    """Their message as a line of Chat, when that is on."""
    return main_chat.elsewhere(app, 'telegram', line_of(key), text, **along) if main_chat.on(app.config) else None


def joined(app, key, text, given, files, reply, nod):
    """turn(), in the one conversation the app shows too. Its words go to both; what it changed is a line of its own there."""
    line = in_chat(app, key, text)
    with app.store.connect() as db:
        chat_lines.change(db, line['id'], data={'read': given})
        card = card_of(db, (), reply)
    told = []

    def first(words, further=False):  # an answer that fell short goes at once: what a further look adds is a message of its own
        if further and words and say(app, words + '\n\n' + i18n.t('I’m looking a bit further.')):
            told.append(words)
    with turn_steps.showing(None, turn_steps.mood_here(), first):
        found = main_chat.respond(app, [line], text, attached(files, given), given, surface='telegram', about=card and card['id'], nod=nod)
    if found.get('problem'):
        return found['problem']
    tell, words = found.pop('tell', None), found['words']
    words = words if words or tell or found.get('sticker') else owner_turn.under_way(False)
    if found.get('react') and not chat_reactions.to_telegram(app, key, found['react']):
        del found['react']
    sent = found.get('sticker') and sticker_back.to_telegram(app, found['sticker'])
    if found.get('sticker') and not sent:
        del found['sticker']
        words = sticker_back.without(words)
    main_chat.finish(app, [line], **{**found, 'words': words})
    if sent:
        with app.store.connect() as db:
            chat_reactions.there(app, db, key, [sent], 'sticker-')
    words = search_ask.unsaid(words, told[0]) if told else words
    if not words or found.get('react') and found['react']['only']:
        return only_reacted(app, key)
    finish(app, key, tell or words, found.get('sid'))


def turn(app, key, text, given, files, reply, nod):
    """Answers or does it. Returns why it couldn't, in words, or None."""
    with app.store.connect() as db:
        before = telegram_said.before(db, key)
        card = card_of(db, before or [('', '', telegram_said.last_todo(db, key))], reply)
        waits = run.asked(db, card['id']) if card else []
    sticks = not nod and sticker_back.may(app, 'telegram')
    told_files = [words for asked, _, _ in before for words in json.loads(asked).get('read') or ()] + given
    found = owner_turn.answer(app, 'telegram', text, card=card, waits=waits, before=[told(*t) for t in before], given=given, files=told_files, nod=nod,
                              **({'keys': sticker_back.KEY, 'lines': [sticker_back.LINE]} if sticks else {}))
    if found.get('problem'):
        return found['problem']
    if 'work' in found:
        return carry_out(app, key, text, given, files, found['work'], title=found.get('title', ''), ask=found.get('ask', ''))
    if found.get('go'):
        return carry_out(app, key, text, given, files, {'id': found['go']}, go=True)
    words, sticker = found.get('answer') or '', sticker_back.wanted(found, sticker_back.lately(app, key)[0]) if sticks else None
    if not words and not sticker:
        return help_text()
    if sticker and not sticker_back.to_telegram(app, sticker):
        words, sticker = sticker_back.without(words), None
    if kept := {k: v for k, v in (('rests', found.get('rests')), ('sticker', sticker)) if v}:
        with app.store.connect() as db:
            telegram_said.along(db, key, kept)
    if words:
        return finish(app, key, words)
    with app.store.connect() as db:
        telegram_said.answered(db, key, '')


def told(asked, answered, _card):
    """An earlier turn as the model reads it. What others wrote stays marked, also in an answer."""
    was = json.loads(asked)
    along = ''.join(' [sent along: ' + ai_access.untrusted(str(g)[:BEFORE_CHARS], 'telegram') + ']' for g in [*was['given'], *was.get('read', ())])
    sticker = f" [your sticker {was['sticker']}]" if was.get('sticker') else ''
    return f"{was['text']}{along} (you answered:{sticker} {ai_access.untrusted(str(answered)[:BEFORE_CHARS], 'telegram')}){owner_tools.rested(was.get('rests'))}"


def card_of(db, before, reply):
    """The open to-do this is about: the one whose message they reply to, else the one the chat worked on last."""
    row = None
    if reply and reply.get('message_id'):
        row = db.execute('SELECT s.id,s.title,s.status FROM deliveries d JOIN suggestions s ON s.id=d.suggestion_id WHERE d.message_id=? OR d.notification_message_id=? '
                         'OR s.feedback_prompt_message_id=?', (str(reply['message_id']),) * 3).fetchone()
    last = next((sid for _, _, sid in reversed(before) if sid), None)
    if not row and last:
        row = db.execute('SELECT id,title,status FROM suggestions WHERE id=?', (last,)).fetchone()
    return dict(row) if row and row['status'] not in todo_states.CLOSED else None


def carry_out(app, key, text, given, files, card, go=False, **said):
    """New to-do and Do it, or the owner's next words in the chat of the to-do under way. go: Do it on a to-do that is there already."""
    sid, held = owner_turn.start(app, 'telegram', key, text, attached(files, given), card, go, **said)
    if not sid:
        return i18n.t('This to-do is gone.')
    finish(app, key, owner_turn.under_way(held), sid)


def attached(files, given):
    """What goes with a to-do: the files, and each forwarded message as one."""
    return [*files, *((f"{i18n.t('Forwarded message')} {n}.txt", words.encode()) for n, words in enumerate(given[:len(given) - len(files)], 1))]


def finish(app, key, words, suggestion_id=None):
    with app.store.connect() as db:
        telegram_said.answered(db, key, words, suggestion_id, 'owed')


def owe(db, ident, words, found):
    """went_on's first half, in the transaction that ends the question in Chat: a restart after it still sends the answer (tell_owed)."""
    return telegram_said.owe(db, ident.removeprefix(line_of('')), words or owner_turn.under_way(False), found.get('sid'))


def went_on(app, ident, words, found):
    """The answer to a question that waited for a source (ask_connect), once that is there."""
    key = ident.removeprefix(line_of(''))
    with app.store.connect() as db:
        owed = owe(db, ident, words, found)
    if owed:
        tell(app, key)


def tell(app, key):
    """The answer to one message, once, whichever thread comes first. One that couldn't go stays owed (tell_owed). Of one that Telegram may have, the owner hears that instead."""
    with app.store.connect() as db:
        owed = telegram_said.to_tell(db, key)
    if not owed:
        return
    words, sid, asked, state = owed
    if cut := state == 'cut':
        words = may_be_lost(asked, sid)

    def mark(state):
        with app.store.connect() as db:
            if state == 'sending':
                return telegram_said.take(db, key, owed)
            telegram_said.mark(db, key, 'cut' if cut else state)
    link = dashboard_link(app.config, '#card=' + sid) if sid else ''
    offer = None if link or cut else ask_connect.button(app, line_of(key))
    went = say(app, words, [[{'text': i18n.t('Open the to-do'), 'url': link}]] if link else [[{'text': offer[0], 'url': offer[1]}]] if offer else None, mark)
    if went is None and not cut:
        mark('cut')
    if not went:
        return
    with app.store.connect() as db:
        if not cut:
            telegram_said.mark(db, key, None) if asked or main_chat.on(app.config) else telegram_said.drop(db, key)  # with Chat on no words are kept here, and a further answer may come
        if main_chat.on(app.config):
            telegram_said.told(db, key)
            chat_reactions.there(app, db, key, went)


def may_be_lost(asked, sid):
    """In place of an answer that was cut off on its way."""
    words = ' '.join(json.loads(asked)['text'].split()) if asked else ''
    words = words if len(words) <= QUOTED else words[:QUOTED].rstrip() + '…'
    if words and sid:
        return i18n.t('I took on “{}”, but my answer may not have reached you.', bot.escaped(words))
    return i18n.t('My answer to “{}” may not have reached you. If you don’t see it, ask me again.', bot.escaped(words)) if words else i18n.t(
        'My last answer may not have reached you. If you don’t see it, ask me again.')


def say(app, words, rows=None, mark=lambda state: None):
    """mark('sending') is False when another thread has it: then it is theirs. To the owner's chat, over several messages when it is long. What Telegram may have got is never sent again: None. False: it didn't go. Else the numbers of its messages."""
    for wait in (*TRIES, None):
        if mark('sending') is False:
            return False
        try:
            sent = bot.deliver(app.config, {'action': 'send', 'message': words, 'reply_markup': {'inline_keyboard': rows} if rows else None})
            return sent.get('messageIds') or [sent['messageId']]
        except (bot.Refused, OSError) as error:
            LOG.info('telegram answer not sent error=%s code=%s', type(error).__name__, getattr(error, 'code', '-'))
            if not bot.not_sent(error):
                return None
            mark('owed')
            if wait is None or app.stop.wait(max(wait, getattr(error, 'wait', 0) or 0)):
                return False


# ---------------------------------------------------------------- what they send along
def named(message):
    return chat_files.plain_name((message.get('document') or {}).get('file_name')) or 'photo.jpg'


def read(app, message, text):
    """(name, bytes, what it says) of a photo or a file."""
    sent = message['photo'][-1] if message.get('photo') else message['document']
    name = named(message)
    sent_files.fits(sent.get('file_size'))
    try:
        data = bot.fetched(app.config, sent['file_id'])
    except (OSError, ValueError, KeyError, bot.Refused):
        raise sent_files.NotRead(i18n.t('I couldn’t get that file from Telegram. Try again in a minute.')) from None
    return name, data, sent_files.words(app, name, data, text)
