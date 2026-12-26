"""Chatting with The Machine in its Telegram bot, for what is no tap and no answer to a to-do's question (machine/app/telegram_taps.py).

The same path as The Machine in Slack (machine/bot/run.py): a question is the connector's tools in a loop (machine/owner_tools.py), work is
New to-do and Do it, with the to-do's own rules for everything that goes out; what comes of it arrives as that to-do's message. Only the
owner's private chat comes here. A photo, a file and a forwarded message are things to read: never the owner's own words, and never an
instruction. The last turns are kept a week (machine/store/telegram_said.py); /new forgets them."""
import contextlib
import hashlib
import json
import queue
import threading

from machine import ai_access
from machine import i18n
from machine import timeutil
from machine import chat_files, file_text, openclaw_cli, owner_tools, todo_states
from machine.ai import photo_reading
from machine.bot import run
from machine.config import LOG
from machine.dashboard_link import dashboard_link
from machine.delivery import telegram_bot as bot
from machine.owner_error import OwnerError
from machine.sources import whatsapp_images
from machine.store import telegram_said

GATHER = .7       # seconds a message waits for what is sent with it: more photos, or what is forwarded after a word about it
TYPING = 4        # Telegram shows "typing" for five
BEFORE_CHARS = 600  # of each earlier answer, as a new message goes on from it
TRIES = (2, 10, 30)  # seconds before an answer Telegram never got is sent again
LOCK = threading.Lock()
NO_WORDS = '(They sent this without a word of their own.)'


class NotRead(Exception):
    """Something they sent couldn't be read; its words are for the owner."""


def take(app, message):
    """One message of the owner's, answered in its turn beside the reader."""
    with LOCK:
        waiting = app.__dict__.setdefault('_telegram_chat', queue.Queue())
        waiting.put(message)
        if not app.__dict__.get('_telegram_chatting'):
            app._telegram_chatting = threading.Thread(target=answer_all, args=(app, waiting), name='telegram-chat', daemon=True)
            app._telegram_chatting.start()


def resume(app):
    """What a restart cut off is taken up again (its photos and files are gone by then, their words aren't)."""
    with app.store.connect() as db:
        rows = telegram_said.cut_off(db)
    for ident, asked in rows:
        take(app, {'again': ident, **json.loads(asked)})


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
        for again in [m for m in messages if 'again' in m]:
            attempt(app, again['again'], again['text'], again['given'], [], None)
        if new := [m for m in messages if 'again' not in m]:
            together(app, new)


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


def together(app, messages):
    """What was sent at once, as one: the owner's own words, and what they sent along."""
    own = []
    for m in messages:
        words = str(m.get('text') or m.get('caption') or '').strip()
        if words == '/new':
            with app.store.connect() as db:
                telegram_said.clear(db)
            own = []
            say(app, i18n.t('We start over. What can I do for you?'))
        elif words == '/help':
            say(app, help_text())
        else:
            own.append((m, words))
    if not own:
        return
    text = '\n'.join(words for m, words in own if words and not m.get('forward_origin'))
    files = [m for m, _ in own if m.get('photo') or m.get('document')]
    given = [words for m, words in own if words and m.get('forward_origin')]
    if not files and not given and (quick := run.quick(text, help_text())):
        return say(app, quick)
    if given and not files and not text:
        return keep_given(app, own[-1][0], given)
    attempt(app, ident(app, own[-1][0]), text, given, files, own[-1][0].get('reply_to_message'))


def help_text():
    return i18n.t('Ask me anything about your messages, meetings and people, or tell me what to do. Nothing is sent without your OK. /new starts a new chat.')


def ident(app, message):
    return f"{bot.own(app.config).get('id') or 'openclaw'}-{message['message_id']}"


def keep_given(app, message, given):
    """Forwarded without a word: something to go on from."""
    asked = i18n.t('Got it. What should I do with it?')
    with app.store.connect() as db:
        telegram_said.add(db, ident(app, message), json.dumps({'text': '', 'given': given}))
        telegram_said.answered(db, ident(app, message), asked)
    say(app, asked)


def attempt(app, key, text, given, files, reply):
    """One turn, start to end. Whatever goes wrong is said in one line."""
    problem = None
    with typing(app):
        try:
            found = [read(app, m, text) for m in files]
            given = [*given, *(words for _, _, words in found if words)]
            with app.store.connect() as db:
                if not telegram_said.add(db, key, json.dumps({'text': text, 'given': given})):
                    return
            problem = turn(app, key, text, given, [(name, data) for name, data, _ in found], reply)
        except (NotRead, OwnerError) as error:
            problem = str(error)
        except Exception as error:  # noqa: BLE001 - the owner is waiting: never silence
            LOG.warning('telegram chat error=%s', type(error).__name__)
            problem = i18n.t('Something went wrong on your Machine. Try again.')
    if problem:
        with app.store.connect() as db:
            telegram_said.drop(db, key)
        say(app, problem)


def turn(app, key, text, given, files, reply):
    """Answers or does it. Returns why it couldn't, in words, or None."""
    with app.store.connect() as db:
        before = telegram_said.before(db, key)
        card = card_of(db, before, reply)
        waits = run.asked(db, card['id']) if card else []
    keys, lines = run.verdict_lines(card, waits, thread=False)
    lines = [*lines, 'With is "work" or "more", reply with that key only: no calls and no answer. With "none", add a few words back as "answer".']
    found = owner_tools.ask(app, 'telegram', text or NO_WORDS, app.bot_turn, before=[told(*t) for t in before], given=given, first=(keys, lines))
    if found.get('error'):
        return found.get('message') or i18n.t('I couldn’t look that up just now. Try again in a minute.')
    verdict = (found.get('first') or found).get('is')
    if verdict in ('work', 'more'):
        return carry_out(app, key, text, given, files, card if verdict == 'more' else None)
    if not found.get('answer'):
        return help_text()
    finish(app, key, found['answer'])


def told(asked, answered, _card):
    """An earlier turn as the model reads it. What others wrote stays marked, also in an answer."""
    was = json.loads(asked)
    along = ''.join(' [sent along: ' + ai_access.untrusted(str(g)[:BEFORE_CHARS], 'telegram') + ']' for g in was['given'])
    return f"{was['text']}{along} (you answered: {ai_access.untrusted(str(answered)[:BEFORE_CHARS], 'telegram')})"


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


def carry_out(app, key, text, given, files, card):
    """New to-do and Do it, or the owner's next words in the chat of the to-do under way."""
    files = [*files, *((f"{i18n.t('Forwarded message')} {n}.txt", words.encode()) for n, words in enumerate(given[:len(given) - len(files)], 1))][:chat_files.MAX_FILES]
    sid = card['id'] if card else hashlib.sha256(('telegram|' + key).encode()).hexdigest()[:16]
    draft = hashlib.sha256(('draft|' + key).encode()).hexdigest()[:16]
    with app.store.connect() as db:
        there = db.execute('SELECT 1 FROM suggestions WHERE id=?', (sid,)).fetchone()
        kept = [chat_files.save_bytes(db, app.config, sid if card else 'new:' + draft, name, data, timeutil.now())['id'] for name, data in files] if card or not there else []
    if not there:
        app.new_card({'text': text, 'via': 'telegram', **({'draft': draft, 'files': kept} if kept else {})}, suggestion_id=sid)
    result = app.decide_action('decide', {'suggestion_id': sid, 'choice': 'other' if card else 'accept', 'feedback': text if card else '', 'decision_id': 'telegram-chat-' + key,
                                          **({'files': kept} if card and kept else {})}, owner_dashboard=True)
    link = dashboard_link(app.config, '#card=' + sid)
    finish(app, key, i18n.t('This starts once your AI’s usage limit resets.') if (result or {}).get('held') else i18n.t('On it'), sid,
           [[{'text': i18n.t('Open the to-do'), 'url': link}]] if link else None)


def finish(app, key, words, suggestion_id=None, rows=None):
    with app.store.connect() as db:
        telegram_said.answered(db, key, words, suggestion_id)
    say(app, words, rows)


def say(app, words, rows=None):
    """To the owner's chat, over several messages when it is long. What Telegram may have got is never sent again."""
    for wait in (*TRIES, None):
        try:
            return bot.deliver(app.config, {'action': 'send', 'message': words, 'reply_markup': {'inline_keyboard': rows} if rows else None})
        except (bot.Refused, OSError) as error:
            LOG.info('telegram answer not sent error=%s code=%s', type(error).__name__, getattr(error, 'code', '-'))
            again = isinstance(error, bot.NotReached) or getattr(error, 'code', None) == 429
            if not again or wait is None or app.stop.wait(max(wait, getattr(error, 'wait', 0) or 0)):
                return None


# ---------------------------------------------------------------- what they send along
def read(app, message, text):
    """(name, bytes, what it says) of a photo or a file."""
    sent = message['photo'][-1] if message.get('photo') else message['document']
    name = chat_files.plain_name(sent.get('file_name')) or 'photo.jpg'
    if int(sent.get('file_size') or 0) > chat_files.FILE_BYTES:
        raise NotRead(i18n.t('That file is too big. Files can be up to {}.', chat_files.human(chat_files.FILE_BYTES)))
    try:
        data = bot.fetched(app.config, sent['file_id'])
    except (OSError, ValueError, KeyError, bot.Refused):
        raise NotRead(i18n.t('I couldn’t get that file from Telegram. Try again in a minute.')) from None
    mime = chat_files.kind(name, data)
    if not mime:
        raise NotRead(i18n.t('I can’t read that type of file. Add an image, a PDF, a text or an Office file.'))
    if mime.startswith('image/'):
        words = photo(app, data, mime, text)
    else:
        words = file_text.excerpt(data, mime)
    return name, data, f'{name}: {words}' if words else f'{name}: a file whose words could not be read here'


def photo(app, data, mime, text):
    """What a photo shows and says, with an eye to what they ask about it, by the model that reads their WhatsApp photos."""
    ask = whatsapp_images.PROMPT.replace('This photo came in a WhatsApp chat.', 'The owner sent this photo to their assistant.')
    if text:
        ask += '\nThey wrote along: ' + json.dumps(text[:1000], ensure_ascii=False) + '\nLet the DESCRIPTION also say what in the photo answers that.'
    folder = whatsapp_images.private_dir(app.config)
    try:
        path = folder / ('photo.' + mime.split('/')[1].replace('jpeg', 'jpg'))
        path.write_bytes(data)
        path.chmod(0o600)
        for model in app.whatsapp_photo_models():
            said = photo_reading.describe(app.config, path, model, openclaw_cli.run, prompt=ask)
            if said and any(said):
                return '\n'.join(filter(None, said))
    except (photo_reading.SignedOut, openclaw_cli.SlotBusy) as error:
        LOG.info('telegram photo not read error=%s', type(error).__name__)
    finally:
        whatsapp_images.drop(folder)
    raise NotRead(i18n.t('I couldn’t read that photo just now. Try again in a minute.'))
