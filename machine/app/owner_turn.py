"""One message of the owner's to The Machine, where nobody else reads along: Chat (machine/app/main_chat.py), its Telegram bot
(machine/app/telegram_chat.py) and its private chat in Slack while that is part of Chat (machine/app/bot.py, bot_in_chat). What it is and its answer come from one tool loop (machine/owner_tools.py); work is New to-do and Do it,
with the to-do's own rules for everything that goes out. Each place keeps its own lines and says what came of it."""
import datetime as dt
import functools
import hashlib

import i18n
from machine import ai_access, chat_files, owner_tools
from machine.app import about_todo, wear, which_todo
from machine.bot import run
import timeutil

NO_WORDS = '(They sent this without a word of their own.)'
DECISIONS = {'chat': 'main-chat-', 'voice': 'main-chat-', 'telegram': 'telegram-chat-', 'slack': 'slack-chat-'}  # decision_rows.PREFIXES says whose they are


def said_in_chat(decision_id):
    """Words that are a line of Chat, wherever they were said: the to-do's own chat only says what came of them."""
    return decision_id.startswith((DECISIONS['chat'], DECISIONS['telegram'] + 'telegram-', DECISIONS['slack']))


def surface_of(via):
    """The place of a line in Chat (main_chat.via) as the ones here are called."""
    return via if via in DECISIONS else 'chat'


def decision_of(surface, key):
    return DECISIONS[surface] + key


def answer(app, surface, text, *, card=None, waits=(), before=(), given=(), files=(), keys='', lines=(), nod=False, **more):
    """{'answer': words, ...}, {'work': the to-do it goes on with or None for a new one, 'title', 'ask': about_todo.said}, {'go': a to-do to Do it on} or {'problem': why not, in words}.
    keys, lines: what else the first reply says, and what it means. nod: only a sticker, which is never a yes (sticker_back.py):
    it is answered, and starts and changes nothing. more: owner_tools.ask's own (about, here, own, did)."""
    asked, told = run.verdict_lines(card, waits, thread=False)
    keys = about_todo.KEYS + keys
    told = [*told, *about_todo.lines(app, listed=surface != 'voice'), *lines, 'With is "work" or "more", reply with these keys only: no calls and no answer. '
            'With "none", add what you say back as "answer", in a sentence.', *(today(app) if surface != 'voice' else ())]
    turn = functools.partial(app.bot_turn, chat=True)
    if nod:
        found = owner_tools.ask(app, surface, text, turn, before=before, files=files, alone=True, **{**more, 'sure': sticker_back.no_yes, 'here': [*more.get('here', ()), sticker_back.NOD], 'own': {}})
        return {'problem': found.get('message') or i18n.t('I couldn’t look that up just now. Try again in a minute.')} if found.get('error') else found
    sure = which_todo.Sure(app, text, card, before) if app.chat_model_small() else None
    common = {'before': before, 'given': given, 'files': files, 'hand': True, 'alone': True, 'sure': sure, 'enough': sticker_back.wanted, **more}
    found = owner_tools.ask(app, surface, text or NO_WORDS, turn, first=(asked + keys, told), **common)
    if found.get('error'):
        return {'problem': found.get('message') or i18n.t('I couldn’t look that up just now. Try again in a minute.')}
    first = found.get('first') or found
    if first.get('is') == 'work' or first.get('is') == 'more' and not (sure and not sure.goes_on()):
        title, ask = about_todo.said(first)
        return {**first, 'work': about_todo.of(app, first, card) or about_todo.same(app, title, ask), 'title': title, 'ask': ask}
    if found.get('work_on'):
        return {**first, 'go': found['work_on']}
    if not found.get('answer') and not (first.get('react') and first.get('enough')) and not sticker_back.wanted(first):  # the first reply said neither what it is nor an answer (small models): asked once more, without that question
        found = owner_tools.ask(app, surface, text or NO_WORDS, turn, **common)
        if found.get('work_on'):
            return {**first, 'go': found['work_on']}
        if found.get('error'):
            return {'problem': found.get('message') or run.no_answer()}
    return {**first, **found}


def today(app):
    """What a greeting may come back with, without a look: their next meeting stands here, their open to-dos already do (about_todo.lines)."""
    with app.store.connect() as db:
        meeting = next(iter(wear.next_meetings(db, timeutil.clock())), None)
    at = meeting and dt.datetime.fromisoformat(meeting['at']).astimezone(timeutil.local_tz())
    return ['Back to a good morning or another hello you may add the one thing of today that helps them most, from what stands here and nothing else: never a list, never a guess.',
            *([f"Their next meeting, {at:%A %H:%M}: {ai_access.untrusted(meeting['title'], 'calendar')}"] if meeting else [])]


def start(app, surface, key, text, files, card=None, go=False, title='', ask=''):
    """New to-do and Do it, or the owner's next words in the chat of the to-do under way. go: Do it on a to-do that is there already.
    title, ask: about_todo.said, for a new one; their own words alone go to one that is there, as a send is judged by those. (its id, whether it waits for the AI's usage limit); (None, False) when that to-do is gone. Again after a restart: the same one."""
    sid = card['id'] if card else hashlib.sha256((surface + '|' + key).encode()).hexdigest()[:16]
    draft, decision = hashlib.sha256(('draft|' + key).encode()).hexdigest()[:16], decision_of(surface, key)
    files = files[:chat_files.MAX_FILES]
    with app.store.connect() as db:
        there = db.execute('SELECT 1 FROM suggestions WHERE id=?', (sid,)).fetchone()
        kept = [chat_files.save_bytes(db, app.config, sid if card else 'new:' + draft, name, data, timeutil.now())['id'] for name, data in files] if card or not there else []
    if not there and card:
        return None, False
    if not there:
        app.new_card({'text': text, 'via': surface, **({'title': title, 'body': ask or text} if title else {}), **({'draft': draft, 'files': kept} if kept else {})}, suggestion_id=sid)
    result = app.bot_start(owner_tools.connection(surface), sid, decision) if go else app.decide_action('decide', {
        'suggestion_id': sid, 'choice': 'other' if card else 'accept', 'feedback': text if card else '', 'decision_id': decision,
        **({'files': kept} if card and kept else {})}, owner_dashboard=True)
    return sid, bool((result or {}).get('held'))


def under_way(held):
    return i18n.t('This starts once your AI’s usage limit resets.') if held else i18n.t('On it')


from machine.app import sticker_back  # noqa: E402 - it builds on main_chat, which builds on this
