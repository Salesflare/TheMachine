"""The owner's taps and replies on The Machine's Telegram messages while it talks to the bot itself (machine/delivery/telegram_bot.py):
what the OpenClaw plugin's Telegram handler does (openclaw-plugin/index.ts), through the same actions with the same checks. Only the
owner's private chat with the bot counts; everything else is left unanswered."""
import contextlib
import json
import re
import sqlite3
import tempfile
import threading
from pathlib import Path

import i18n
from machine.cards import action_busy, card_draft, snooze_choices
from machine.config import LOG
from machine.app import chat_reactions, telegram_chat
from machine.dashboard_link import dashboard_link
from machine.delivery import deliver, telegram_bot as bot, telegram_review
from machine import openclaw_cli, openclaw_gateway, todo_states
from machine.store import telegram_said
from machine.voice import voice_input, voice_notes
import next_actions

WAIT = 50  # seconds Telegram holds a question for news
REASONS = {'dismiss_irrelevant': 'Not relevant', 'dismiss_handled': 'Already handled', 'dismiss_wrong': 'Wrong facts'}  # the reviewer reads these
SILENT = re.compile(r'(Undo has expired|A newer decision|This item is already done|Mark done only|Try again is available only|Unknown suggestion)')
SEPARATE = ((re.compile(r'assistant:fleet:(q_[a-f0-9]{16}):(once|always|decline|stop)'), 'fleet_decide'),
            (re.compile(r'assistant:fleetn:(fn_[a-f0-9]{16}):(confirm|decline)'), 'fleet_notice_decide'),
            (re.compile(r'assistant:recap:(r_[a-f0-9]{12}):(filter|keep|undo|drop|now)'), 'recap_decide'))
CARD = re.compile(r'assistant:([a-f0-9]{16}):(accept|reject|snooze|other|complete|undo|unmerge|retry|back|snooze_(?:2h|tomorrow|3d|1w)'
                  r'|dismiss_(?:irrelevant|handled|wrong|other|none)|(?:send|confirm|next)_[a-f0-9]{12}|confirm_[a-f0-9]{12}_[0-5r])')
CHANGED = 'That draft changed or is no longer ready, so nothing was sent. Check the updated to-do.'
BUSY = (1, 3, 10)  # seconds before a tap or reply that couldn't be saved is tried again
UNKNOWN = 'That button did nothing: it is not one this Machine knows. Please use the dashboard.'


def listen(app, after=None):
    """The bot's one reader, until the app stops. The Machine's own bot is read whatever OpenClaw does, until it is another one or gone.
    OpenClaw's: while its Gateway runs here (it is being turned off, or brought back) that is the reader, and this one waits. A lean Gateway (`openclaw_off: "lean"`) runs too, with its Telegram off."""
    kept = bot.own(app.config)
    pause, own = 0, kept.get('id')
    # its own bot in each question, also while another takes its place: that one would lose what our offset says was read
    config = lambda: {**app.config, bot.BEFORE: kept}  # noqa: E731
    owed = app.__dict__.setdefault('_telegram_owed', [])
    me = app.telegram_reader = object()
    telegram_chat.resume(app, lambda message, key: hear(app, message, key))
    while not app.stop.wait(pause):
        if app.telegram_reader is not me or own and bot.own(app.config).get('id') != own:
            return  # also when the same bot was connected again, which started a reader of its own
        if not kept.get('shared') and own in bot.openclaw_bots(app.config)[0] if own else app.config.get('openclaw_off') != 'lean' and openclaw_gateway.running(app.config):
            pause, after = 60 if own else 15, let_go(config(), after)
            continue
        if not pause:
            with contextlib.suppress(sqlite3.Error):
                telegram_chat.tell_owed(app)
        try:
            while owed:
                write(app, owed[0])
                owed.pop(0)
            news = bot.call(config(), 'getUpdates', {'timeout': WAIT, 'allowed_updates': ['message', 'callback_query', *(['message_reaction'] if chat_reactions.on(app.config) else [])], **({'offset': after} if after else {})},
                            timeout=WAIT + 15)
            pause = 0
        except bot.Refused as refused:  # 409: something else reads this bot; 401: its token is over
            pause = max(1, refused.wait or 60) if refused.code == 429 else 60 if refused.code == 409 else 600
            LOG.warning('telegram reading refused code=%s', refused.code)
            continue
        except (OSError, ValueError, KeyError) as error:
            pause = min(30 if kept.get('shared') else 300, max(5, pause * 2))
            LOG.info('telegram not reached error=%s', type(error).__name__)
            continue
        for update in news if app.telegram_reader is me and bot.own(app.config).get('id') == own else ():  # gone while Telegram held the question: not ours to answer
            after = update['update_id'] + 1  # each once: a tap that failed says so, and the owner taps again
            try:
                saved(app, update)
            except Exception as error:  # noqa: BLE001 - one update never ends the reader
                LOG.error('telegram update error=%s', type(error).__name__)
                if ours(app, update) and not update.get('message_reaction'):
                    owed.append(i18n.t('Your Machine did not answer just now, so nothing was done. Tap the button again in a minute.') if update.get('callback_query') else
                                i18n.t('Your reply was not saved. Please send it again in a minute.'))
    let_go(config(), after)


def let_go(config, after):
    """Tells Telegram what we have, which the next question would: whoever reads this bot next doesn't get it again."""
    if after:
        with contextlib.suppress(OSError, ValueError, KeyError, bot.Refused):
            bot.call(config, 'getUpdates', {'timeout': 0, 'limit': 1, 'offset': after})
    return None


def saved(app, update):
    """handle(), tried again while the database is busy: each tap and reply counts once, by its own id."""
    for wait in BUSY:
        try:
            return handle(app, update)
        except sqlite3.OperationalError:
            if app.stop.wait(wait):
                break
    return handle(app, update)


def ours(app, update):
    """Whether it is the owner's, in their private chat with the bot."""
    owner = str(app.config.get('telegram_owner') or '')
    tap, message, reaction = update.get('callback_query'), update.get('message'), update.get('message_reaction') or {}
    given = (tap or {}).get('message') or message or reaction
    sender = (tap or message or {}).get('from') or reaction.get('user') or {}
    return bool(owner) and str(sender.get('id')) == owner and str((given.get('chat') or {}).get('id')) == owner


def handle(app, update):
    tap, message = update.get('callback_query'), update.get('message')
    if not ours(app, update):
        return
    if tap:
        Tap(app, tap).answer()
    elif update.get('message_reaction'):
        chat_reactions.in_telegram(app, update['message_reaction'])
    elif message.get('text') in ('/start', '/start machine'):
        inform(app, i18n.t('Your to-dos come here. You can also ask me anything here, or tell me what to do.'))
    elif message.get('text'):
        said(app, message)
    elif message.get('voice') or message.get('audio'):
        if key := telegram_chat.came(app, message):
            hear(app, message, key)
    elif message.get('caption'):
        said(app, {**message, 'text': message['caption']})
    elif message.get('photo') or message.get('document'):
        telegram_chat.take(app, message)
    elif emoji := (message.get('sticker') or {}).get('emoji'):  # as if they typed it, but never the answer to a to-do's question, nor a yes; most get one back (sticker_back.py)
        telegram_chat.take(app, {**message, 'text': emoji})
    else:
        inform(app, i18n.t('I can’t read that here. Please write it in words.'))


def hear(app, message, key):
    threading.Thread(target=spoken, args=(app, message, message.get('voice') or message['audio'], key), name='telegram-voice', daemon=True).start()  # taps go on meanwhile


def spoken(app, message, sound, key):
    """A voice message, written down as those from WhatsApp are (machine/voice/voice_notes.py), then as if typed. The sound is kept nowhere,
    and with Voice input set to On this Machine it goes nowhere else."""
    text = ''
    with telegram_chat.typing(app):
        try:
            with tempfile.TemporaryDirectory(prefix='telegram-voice-') as folder:
                file = Path(folder) / 'voice.ogg'
                file.write_bytes(bot.fetched(app.config, sound['file_id']))
                with app.store.connect() as db:
                    here = voice_input.prefs(db)['engine'] == 'local'
                way = 'local' if here else voice_notes.way(app.config, openclaw_cli.run, app.dictation)
                text = (voice_notes.included(app.config, file, voice=app.dictation) if way == 'included' else voice_notes.azure(app.config, file, voice=app.dictation, allowed=app.voice_away) if way == 'azure' else voice_notes.here(app.config, app.dictation, file) if way == 'local'
                        else way and voice_notes.transcribe(app.config, file, openclaw_cli.run, voice=app.dictation, allowed=app.voice_away)) or ''
        except (OSError, ValueError, KeyError, bot.Refused, openclaw_cli.SlotBusy) as error:
            LOG.info('telegram voice not written down error=%s', type(error).__name__)
    if not text and app.stop.is_set():
        return None  # cut off by the stop: written down at the next start
    if not text:
        return telegram_chat.only_say(app, key, i18n.t('I couldn’t make out that voice message. Please type it, as a reply to my question.' if message.get('reply_to_message') else
                                 'I couldn’t make out that voice message. Please type it.'))
    return said(app, {**message, 'text': text}, key)


def said(app, message, key=None):
    """A reply to a to-do's question, else something for the chat (telegram_chat.py). What the owner forwards is someone else's words,
    never their answer."""
    reply = message.get('reply_to_message') or {}
    result = {} if message.get('forward_origin') else app.action('feedback_reply', {'text': message['text'], 'message_id': str(message['message_id']), 'timestamp': message.get('date'), 'bot': bot.own(app.config).get('id'),
                                           'reply_to_id': str(reply['message_id']) if reply.get('message_id') else ''})
    if not result.get('handled') and not result.get('cancelled'):
        return telegram_chat.take(app, message, key)
    if key:
        with app.store.connect() as db:
            telegram_said.drop(db, key)
    if result.get('cancelled'):
        inform(app, i18n.t('Canceled.'))


def write(app, text, rows=()):
    bot.call(app.config, 'sendMessage', {'chat_id': str(app.config['telegram_owner']), 'text': text[:bot.LIMIT], 'reply_markup': {'inline_keyboard': list(rows)}})


def inform(app, text):
    """write(), for what is done already: when it can't go now, it goes once Telegram is back."""
    try:
        write(app, text)
    except (bot.Refused, bot.NotReached, bot.Unclear) as error:
        LOG.info('telegram answer not sent error=%s code=%s', type(error).__name__, getattr(error, 'code', '-'))
        if bot.not_sent(error):
            app.__dict__.setdefault('_telegram_owed', []).append(text)


class Tap:
    def __init__(self, app, tap):
        self.app, self.tap, self.root = app, tap, dashboard_link(app.config)
        self.message, self.source = str(tap['message']['message_id']), 'telegram:' + str(tap['id'])

    def answer(self):
        try:
            bot.call(self.app.config, 'answerCallbackQuery', {'callback_query_id': self.tap['id']})  # the button stops spinning
        except (OSError, bot.Refused):
            pass  # too old to answer: the tap itself still counts
        value = bot.value_of(self.tap.get('data')) or ''
        try:
            for pattern, action in SEPARATE:
                if found := pattern.fullmatch(value):
                    return self.separate(action, *found.groups())
            found = CARD.fullmatch(value)
            return self.card(*found.groups()) if found else self.say(i18n.t(UNKNOWN))
        except (bot.Refused, bot.NotReached, bot.Unclear) as error:  # the message is gone or too old to change, or Telegram is away; what was asked is done
            LOG.info('telegram answer not sent error=%s code=%s', type(error).__name__, getattr(error, 'code', '-'))

    def say(self, text):
        inform(self.app, text)

    def buttons(self, rows):
        try:
            bot.call(self.app.config, 'editMessageReplyMarkup', {'chat_id': str(self.app.config['telegram_owner']), 'message_id': int(self.message),
                                                                 'reply_markup': {'inline_keyboard': rows}})
        except bot.Refused as refused:
            if 'not modified' not in refused.why:
                raise

    def open(self, item_id, text='Open'):
        return [[{'text': i18n.t(text), 'url': f'{self.root}#chat={item_id}'}]] if self.root else []

    def follow(self, item_id):
        """The message as the to-do is now, its text and buttons together: a Send never stands under words it doesn't send. An earlier
        copy keeps its words, so it only opens the to-do."""
        delivery, item = self.state(item_id)
        if not item or not delivery:
            return self.buttons([])
        if self.message != str(delivery['message_id']):
            return self.buttons(self.open(item_id))
        deliver.redraw(self.app.store, self.app.config, item_id)
        if self.state(item_id)[0]['needs_edit']:  # not shown yet: no button that does anything until it is
            self.buttons(self.open(item_id))
        return None

    def separate(self, action, item, choice):
        """A Fleet question, a request to the Fleet's owner, a line of the weekly recap: the action takes it only from the message
        it sent for it, and says what that message shows now."""
        try:
            result = self.app.action(action, {'id': item, 'choice': choice, 'source': 'telegram', 'message_id': self.message, 'decision_id': self.source}) or {}
        except ValueError as refused:
            if action != 'recap_decide':
                self.buttons([])
            return None if action == 'fleet_decide' else self.say(str(refused))
        shown, reason = result.get('message'), result.get('reason')
        if not shown or action == 'recap_decide':  # the recap changes its own message
            return self.say(reason) if reason else None
        rows = [[{'text': b['text'], **({'url': b['url']} if b.get('url') else {'callback_data': bot.mark(b['value'])})} for b in row] for row in shown['buttons']]
        try:
            bot.call(self.app.config, 'editMessageText', {'chat_id': str(self.app.config['telegram_owner']), 'message_id': int(self.message), 'text': shown['text'],
                                                          'reply_markup': {'inline_keyboard': rows}})
        except bot.Refused as refused:  # unchanged: the reason in words, so a tap never seems to do nothing
            if reason or 'not modified' not in refused.why:
                self.say(reason or shown['text'])

    def state(self, item_id):
        found = self.app.action('status', {'full': True})
        return (next((d for d in found['deliveries'] if d['suggestion_id'] == item_id), None),
                next((s for s in found['suggestions'] if s['id'] == item_id), None))

    def card(self, item_id, choice):
        delivery, item = self.state(item_id)
        notice = bool(delivery and delivery.get('notification_message_id')) and str(delivery['notification_message_id']) == self.message
        if notice and choice not in ('snooze_2h', 'complete'):
            return self.say(i18n.t(UNKNOWN))
        if not delivery or not notice and self.message not in (str(delivery['message_id']), *map(str, json.loads(delivery.get('previous_message_ids') or '[]'))):
            return self.say(i18n.t('This to-do is not the current recorded delivery. Please use the dashboard.'))
        if not item:
            return self.buttons([])
        if notice and item['status'] in todo_states.CLOSED_OR_SNOOZED:
            return self.buttons(self.open(item_id))
        if item['status'] in todo_states.CLOSED and choice not in ('undo', 'unmerge'):  # an old button never starts a closed to-do again
            return self.follow(item_id)
        if choice.startswith(('send_', 'confirm_', 'next_')):
            if self.message != str(delivery['message_id']) or delivery['needs_edit']:  # it may show other words than that draft's
                self.follow(item_id)
                return self.say(i18n.t(CHANGED)) if choice.startswith('confirm_') else None
            return self.send(item, *choice.split('_')[:3])
        about = {'suggestion_id': item_id}
        if choice in ('other', 'dismiss_other'):
            if choice == 'dismiss_other' or item['status'] != 'snoozed':
                asked = self.app.action('request_feedback', {**about, 'request_id': self.source[9:], 'card_message_id': self.message, 'managed_prompt': True,
                                                             **({'kind': 'dismiss'} if choice == 'dismiss_other' else {})})
                if (asked or {}).get('earlier_prompt') == 'uncertain':
                    self.app.action('refresh_card', about)
            return None
        if choice in ('back', 'unmerge'):
            if choice == 'unmerge':
                try:
                    self.app.action('undo_merge', {**about, 'approval_id': self.source})
                except ValueError as refused:
                    self.say(str(refused))
            return self.follow(item_id)
        press = lambda text, value: {'text': i18n.t(text), 'callback_data': bot.mark(f'assistant:{item_id}:{value}')}
        if item['status'] not in todo_states.CLOSED and choice == 'snooze':
            days = [press(label, 'snooze_' + option) for option, label in snooze_choices(self.app.is_work(item.get('account_ids')))]
            custom = [{'text': i18n.t('Choose date'), 'url': f'{self.root}#snooze-custom={item_id}'}] if self.root else []
            return self.buttons([row for row in (days[:2], days[2:4], [*custom, press('Cancel', 'back')]) if row])
        if item['status'] not in todo_states.CLOSED and choice == 'reject':
            return self.buttons([[press('Not relevant', 'dismiss_irrelevant'), press('Wrong facts', 'dismiss_wrong')],
                                 [press('Other reason…', 'dismiss_other'), press('No reason', 'dismiss_none')], [press('Cancel', 'back')]])
        try:  # a tap on a card that changed meanwhile: decide refuses it, and the card shows what it is now
            self.app.action('decide', {**about, 'choice': choice.split('_')[0].replace('dismiss', 'reject'), 'feedback': REASONS.get(choice, ''),
                                       **({'snooze_option': choice[7:]} if choice.startswith('snooze_') else {}), 'decision_id': self.source, 'source': 'telegram'})
        except ValueError as refused:
            if not SILENT.match(str(refused)):
                self.say(str(refused))
        else:
            if notice:
                return self.buttons(self.open(item_id, 'Marked it done' if choice == 'complete' else 'Snoozed it'))
        return self.follow(item_id)

    def send(self, item, step, revision, pick=None):
        """Send or Confirm on a draft the message shows whole goes to the same confirm as the dashboard's; any other draft is shown first."""
        about = {'suggestion_id': item['id']}
        draft = next((a for a in next_actions.visible_actions({'kind': 'menu', 'actions': item.get('next_actions') or []}) if a.get('revision') == revision), None)
        state = (draft or {}).get('state') or item.get('action_status') or {}
        if not draft or item['status'] != 'prepared' or action_busy(state):  # a button on an older version of the to-do, or sent since
            self.follow(item['id'])
            sent = state.get('status') in ('queued', 'sending', 'sent')
            return self.say(i18n.t('Already sent. Nothing was sent twice.' if sent else CHANGED)) if step == 'confirm' else None
        options, shown = draft.get('to_options') or [], card_draft(item)
        to = options[int(pick)] if pick and pick.isdigit() and int(pick) < len(options) else None
        whole = pick == 'r' or bool(shown and shown['full'] and shown['action']['revision'] == revision)
        if draft['kind'] != 'prepare' and (step != 'confirm' or draft['kind'] == 'email_demo' or (not to if options else not whole)):
            return self.review(item['id'], draft)
        try:
            self.app.action('confirm_action', {**about, 'revision': revision, 'approval_id': self.source, 'message_id': self.message, 'review': bool(pick),
                                               **({'recipients': [to]} if to else {})})
        except ValueError as refused:
            if not pick and draft['kind'] != 'prepare':  # e.g. the message may show another draft: the one it is now, to send from there
                return self.review(item['id'], draft)
            self.say(i18n.t('Nothing was sent: {}', str(refused)))
        self.app.action('refresh_card', about)
        return None

    def review(self, item_id, draft):
        """The whole draft with its own Send, on the message that was tapped. Too long for Telegram: on the dashboard."""
        shown = telegram_review.review(draft, self.root)
        if shown and telegram_review.fits(shown[0]):
            rows = [[{'text': label, **({'url': does.replace('{}', item_id, 1)} if '://' in does else {'callback_data': bot.mark(f'assistant:{item_id}:{does}')})}
                     for label, does in row] for row in shown[1]]
            try:
                bot.call(self.app.config, 'editMessageText', {'chat_id': str(self.app.config['telegram_owner']), 'message_id': int(self.message), 'text': shown[0],
                                                              'link_preview_options': {'is_disabled': True}, 'reply_markup': {'inline_keyboard': rows}})
            except bot.Refused as refused:
                if 'not modified' not in refused.why:
                    raise
            return None
        if not self.root:
            return self.say(i18n.t(UNKNOWN))
        label = {'merge': 'Review and merge', 'finish': 'Review'}.get(draft['kind'], 'Review and send')
        return self.buttons([[{'text': i18n.t(label), 'url': f'{self.root}#send={item_id}&revision={draft["revision"]}'},
                              {'text': i18n.t('Cancel'), 'callback_data': bot.mark(f'assistant:{item_id}:back')}]])
