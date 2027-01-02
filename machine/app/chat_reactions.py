"""Reactions in the one conversation (machine/app/main_chat.py), also in its Telegram bot and its private chat in Slack (`chat_reactions` in
config.json, off by default; docs/main-chat.md, Reactions).

A reaction is no line: it is kept on the line it is on (`react` in its data: the emoji, '' once taken back, and when), the owner's on a line of The
Machine's and The Machine's on one of theirs. The owner's goes with the next turn. Only on a message that asked them something and still waits is it their
answer, as the same emoji typed would be, once (`counted`): then a line that the page doesn't show (`reacted`: the line it is on) has its turn
in the place where they reacted. It never approves a send (chat.unseen_draft).

The Machine's own comes with its answer, from the same model turn (KEYS). Where it can't be put on the message, the words go instead."""
import i18n
from machine import ai_access, emoji_names, feature_flags, reactions
from machine.app import main_chat, main_chat_voice, sticker_back
from machine.bot import run
from machine.config import LOG
from machine.delivery import telegram_bot as bot
from machine.owner_error import OwnerError
from machine.store import main_chat as lines, telegram_said
from machine.text import clamp
import timeutil

FLAG = 'chat_reactions'
# The ones The Machine gives. Never one that can be read as "done" or "yes": no check mark, no thumbs up
OURS = ('❤️', '😂', '🎉', '👏', '🔥', '😢')
TELEGRAM = {'❤️': '❤', '😂': '🤣'}  # those a bot may use there, where that is another one (core.telegram.org/bots/api#reactiontypeemoji)
KEYS = ', "react": string or null, "enough": true or false'
LINES = ('react: one of ' + ' '.join(OURS) + ', which goes on their message as a friend would react to thanks, a joke or good news (😢 only for sad news). null for most '
         'messages, and for any that asks, decides or orders something.',
         'enough: true when that reaction says it all, as with thanks, a joke or good news: then your answer, which you still write, is not shown. false for sad news and for an answer that tells them something.')
MORE = 5  # reactions on lines further back than the turns a message goes on from


def on(config):
    return feature_flags.on(config, FLAG) and main_chat.on(config)


def known(emoji):
    """An emoji as the picker has it (Telegram's heart comes without its variation mark), '' for none."""
    emoji = str(emoji or '')[:reactions.EMOJI]
    return next((e for e in reactions.CHOICES if e.replace('\ufe0f', '') == emoji.replace('\ufe0f', '')), emoji)


def shown(line):
    """The reaction on a line now, or ''. A Slack workspace's own emoji is ":name:"."""
    return emoji_names.shown((line['data'].get('react') or {}).get('emoji') or '')


# ---------------------------------------------------------------- the owner's
def put(app, db, line, emoji):
    """Their reaction on this line, in a transaction of the caller's. True when it is their answer to it."""
    data = {'react': {'emoji': emoji, 'at': timeutil.now()}}
    answers = bool(emoji) and not line['data'].get('counted') and waits(app, db, line)
    lines.change(db, line['id'], data={**data, **({'counted': emoji} if answers else {})})
    return answers


def waits(app, db, line):
    """Whether this line asked them something and they said nothing since."""
    if lines.said_after(db, line['id']) or main_chat_voice.open_one(app)[1]:
        return False
    return sticker_back.asked(line['text']) or any(run.asked(db, sid) for sid in {line['suggestion_id'], *line['data'].get('cards', ())} if sid)


def answer_line(db, ident, via, line, emoji, **data):
    """The turn of a reaction that is their answer: a line nobody sees."""
    lines.add(db, ident, 'owner', emoji, via=via, state='waits' if via == 'app' else None, data={'reacted': line['id'], **data})


def in_app(app, args):
    """main_chat_react {id, emoji}: '' takes it back."""
    emoji = args.get('emoji')
    if not on(app.config) or emoji != '' and emoji not in reactions.CHOICES:
        raise OwnerError(i18n.t('Couldn’t change the reaction.'))
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        line = lines.line(db, args.get('id'))
        if not line or line['who'] != 'machine':
            raise OwnerError(i18n.t('Couldn’t change the reaction.'))
        if answers := put(app, db, line, emoji):
            answer_line(db, f"react-{line['id']}", 'app', line, emoji)
        at = lines.line(db, line['id'])['data']['react']['at']
    if answers:
        app.main_chat_wake()
    return {'ok': True, 'at': at}


def in_telegram(app, given):
    """What Telegram says of a message in the owner's chat with the bot (message_reaction): all their reactions on it now, the last one of which counts."""
    from machine.app import telegram_chat  # it builds on this
    if not on(app.config):
        return
    emoji = known(next((r.get('emoji') for r in reversed(given.get('new_reaction') or ()) if r.get('type') == 'emoji'), ''))
    message = {'message_id': given['message_id'], 'text': emoji, 'reacted': True}
    key = telegram_chat.ident(app, message)
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        line = lines.newest(db, 'machine', 'telegram', lambda r: key in r['data'].get('there', ()))
        if not line or not put(app, db, line, emoji):
            return
        answer_line(db, telegram_chat.line_of(key), 'telegram', line, emoji)
        telegram_said.came(db, key, telegram_chat.as_it_came(message))
    telegram_chat.put(app, {'key': key, 'message': message})


def in_slack(app, entry):
    """A `reaction` job: {'reaction': {'name', 'added'}, 'on': the job whose answer it is on}. Their answer has its turn as a message there has, else nothing is said."""
    body, given = entry['body'], entry['body'].get('reaction') or {}
    name, of = str(given.get('name') or ''), str(body.get('on') or '')
    emoji = known(emoji_names.emoji(name)) or f":{name.partition('::')[0][:100]}:"
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        line = (lines.by_ident(db, 'came-' + of) or lines.by_ident(db, 'answer-' + of)) if on(app.config) and name else None
        if line and (given.get('added') or shown(line) == emoji) and put(app, db, line, emoji if given.get('added') else ''):  # of two there, the other one stays
            answer_line(db, entry['id'], 'slack', line, emoji_names.said(emoji), fleet=entry['fleet'], team=body.get('tenant'))
        row = lines.by_ident(db, entry['id'])  # also the one a restart cut off
    return app.bot_in_chat(entry, row) if row else run.silent(app, entry)


def about(db, rows):
    """What the model is told of a message that is only a reaction."""
    row = next((r for r in rows if r['data'].get('reacted')), None)
    line = row and lines.line(db, row['data']['reacted'])
    return [f"{emoji_names.said(row['text'])} is only their reaction to your message {ai_access.untrusted(clamp(line['text'], 600), 'chat')}. It answers what that message asked, as the emoji typed would. "
            'It is never a yes to sending, paying or booking: for that, ask them to say so in words or to press the button.'] if line else []


def for_the_run(rows, text):
    """The same for the to-do it goes on with, whose chat doesn't have the question."""
    only = rows and all(r['data'].get('reacted') for r in rows)
    return f'{text} (only a reaction to the last message, never a yes to sending, paying or booking)' if only else text


def further_back(db, before, number):
    """Their reactions since their last message, on lines older than the turns the model gets (main_chat.told has those on the turns)."""
    seen = {r['id'] for t in before for r in t['answers']}
    said = [r for r in lines.page(db, number)[0] if r['who'] == 'machine' or r['who'] == 'owner' and not r['data'].get('reacted')]
    last = max((r['at'] for r in said if r['who'] == 'owner'), default='')
    found = [r for r in said if r['who'] == 'machine' and r['id'] not in seen and shown(r) and r['data']['react']['at'] > last][-MORE:]
    return ['Since their last message they reacted to what you said earlier: ' + '; '.join(f"{emoji_names.said(shown(r))} to {ai_access.untrusted(clamp(r['text'], 200), 'chat')}" for r in found)] if found else []


def told(line):
    """What an earlier line's reaction adds to it, as the model reads it. One that counted as an answer is a turn of its own."""
    emoji = emoji_names.said(shown(line))
    if not emoji or emoji == emoji_names.said(line['data'].get('counted')):
        return ''
    return f' (you reacted with {emoji})' if line['who'] == 'owner' else f' (they reacted with {emoji} to this)'


# ---------------------------------------------------------------- The Machine's
def may(app, rows, surface):
    """Whether it may react to this message: in the chat's own places, never with the voice on."""
    return surface in ('chat', 'telegram', 'slack') and on(app.config) and not any(r['data'].get('reacted') for r in rows) and not main_chat_voice.open_one(app)[1]


def given(found, more):
    """{'emoji', 'only'} of the first reply, or None. more: there is something to read or press besides the words."""
    emoji = known(found.get('react'))
    return {'emoji': emoji, 'only': found.get('enough') is True and not more and not sticker_back.asked(found.get('answer'))} if emoji in OURS else None


def thanks(app, rows, text, surface='chat'):
    """What a plain thanks gets, without a model (bot/run.quick): a heart. None: words."""
    return {'emoji': '❤️', 'only': True} if run.thanked(text) and may(app, rows, surface) else None


def to_telegram(app, key, react):
    """Puts it on their message there. False when that didn't work."""
    try:
        bot.react(app.config, sticker_back.number(key), TELEGRAM.get(react['emoji'], react['emoji']))
        return True
    except (bot.Refused, OSError, ValueError, KeyError) as error:
        LOG.info('telegram reaction not sent error=%s code=%s', type(error).__name__, getattr(error, 'code', '-'))
        return False


def for_slack(entry, react):
    """The same in a reply to the cloud (bot/jobs.reply)."""
    return {'name': reactions.SLACK_NAMES[react['emoji']], 'ts': str((entry['body'].get('message') or {}).get('ts') or ''), 'only': react['only']}


def not_in_slack(db, ident, react, words):
    """Slack didn't take it. In its place the words went, when it was the whole answer."""
    line = lines.by_ident(db, ident)
    if line:
        lines.change(db, line['id'], data={'react': None})
        if react['only']:
            lines.add(db, 'answer-' + ident, 'machine', words, via='slack')


def there(app, db, key, ids, part='answer-'):
    """Which messages in Telegram an answer of this chat became, so that a reaction on one finds it."""
    if on(app.config) and (line := lines.by_ident(db, part + 'telegram-' + key)):
        lines.change(db, line['id'], data={'there': [f"{key.rpartition('-')[0]}-{number}" for number in ids]})
