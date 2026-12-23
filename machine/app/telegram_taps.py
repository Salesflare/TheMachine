"""The owner's taps and replies on The Machine's Telegram messages while it talks to the bot itself (machine/delivery/telegram_bot.py):
what the OpenClaw plugin's Telegram handler does (openclaw-plugin/index.ts), through the same actions with the same checks. Only the
owner's private chat with the bot counts; everything else is left unanswered."""
import json
import re

import i18n
from machine.cards import card_draft, controls, snooze_choices
from machine.config import LOG
from machine.dashboard_link import dashboard_link
from machine.delivery import telegram_bot as bot
from machine import todo_states
import next_actions

WAIT = 50  # seconds Telegram holds a question for news
REASONS = {'dismiss_irrelevant': 'Not relevant', 'dismiss_handled': 'Already handled', 'dismiss_wrong': 'Wrong facts'}  # the reviewer reads these
SILENT = re.compile(r'(Undo has expired|A newer decision|This item is already done|Mark done only|Try again is available only|Unknown suggestion)')
SEPARATE = ((re.compile(r'assistant:fleet:(q_[a-f0-9]{16}):(once|always|decline|stop)'), 'fleet_decide'),
            (re.compile(r'assistant:fleetn:(fn_[a-f0-9]{16}):(confirm|decline)'), 'fleet_notice_decide'),
            (re.compile(r'assistant:recap:(r_[a-f0-9]{12}):(filter|keep|undo|drop|now)'), 'recap_decide'))
CARD = re.compile(r'assistant:([a-f0-9]{16}):(accept|reject|snooze|other|complete|undo|unmerge|retry|back|snooze_(?:2h|tomorrow|3d|1w)'
                  r'|dismiss_(?:irrelevant|handled|wrong|other|none)|(?:send|confirm|next)_[a-f0-9]{12}|confirm_[a-f0-9]{12}_[0-5])')
UNKNOWN = 'That button did nothing: it is not one this Machine knows. Please use the dashboard.'


def listen(app):
    """The bot's one reader, until the app stops."""
    after, pause = None, 0
    while not app.stop.wait(pause):
        try:
            news = bot.call(app.config, 'getUpdates', {'timeout': WAIT, 'allowed_updates': ['message', 'callback_query'], **({'offset': after} if after else {})},
                            timeout=WAIT + 15)
            pause = 0
        except bot.Refused as refused:  # 409: something else reads this bot; 401: its token is over
            pause = 60 if refused.code in (409, 429) else 600
            LOG.warning('telegram reading refused code=%s', refused.code)
            continue
        except (OSError, ValueError, KeyError) as error:
            pause = min(300, max(5, pause * 2))
            LOG.info('telegram not reached error=%s', type(error).__name__)
            continue
        for update in news:
            after = update['update_id'] + 1  # each once: a tap that failed says so, and the owner taps again
            try:
                handle(app, update)
            except Exception as error:  # noqa: BLE001 - one update never ends the reader
                LOG.error('telegram update error=%s', type(error).__name__)


def handle(app, update):
    owner = str(app.config.get('telegram_owner') or '')
    tap, message = update.get('callback_query'), update.get('message')
    given = (tap or {}).get('message') or message or {}
    sender = (tap or message or {}).get('from') or {}
    if not owner or str(sender.get('id')) != owner or str((given.get('chat') or {}).get('id')) != owner:
        return
    if tap:
        Tap(app, tap).answer()
    elif message.get('text'):
        said(app, message)


def said(app, message):
    """A reply to a to-do's question, else a word that chatting happens on the dashboard."""
    reply = message.get('reply_to_message') or {}
    result = app.action('feedback_reply', {'text': message['text'], 'message_id': str(message['message_id']), 'timestamp': message.get('date'),
                                           'reply_to_id': str(reply['message_id']) if reply.get('message_id') else ''})
    if result.get('cancelled'):
        write(app, i18n.t('Canceled.'))
    elif not result.get('handled'):
        root = dashboard_link(app.config)
        write(app, i18n.t('I can’t chat here right now. Ask me on the dashboard.'), [[{'text': i18n.t('Open'), 'url': root}]] if root else [])


def write(app, text, rows=()):
    bot.call(app.config, 'sendMessage', {'chat_id': str(app.config['telegram_owner']), 'text': text[:bot.LIMIT], 'reply_markup': {'inline_keyboard': list(rows)}})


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
        except bot.Refused as refused:  # the message is gone or too old to change; what was asked is done
            LOG.info('telegram answer refused code=%s', refused.code)
        except Exception:
            self.say(i18n.t('Your Machine did not answer just now, so nothing was done. Tap the button again in a minute.'))
            raise

    def say(self, text):
        write(self.app, text)

    def buttons(self, rows):
        try:
            bot.call(self.app.config, 'editMessageReplyMarkup', {'chat_id': str(self.app.config['telegram_owner']), 'message_id': int(self.message),
                                                                 'reply_markup': {'inline_keyboard': rows}})
        except bot.Refused as refused:
            if 'not modified' not in refused.why:
                raise

    def choices(self, item):
        return bot.keyboard(controls(item, self.root))['inline_keyboard']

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
        opens = lambda text: [[{'text': text, 'url': f'{self.root}#chat={item_id}'}]] if self.root else []
        if notice and item['status'] in todo_states.CLOSED_OR_SNOOZED:
            return self.buttons(opens(i18n.t('Open')))
        if choice.startswith(('send_', 'confirm_', 'next_')):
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
            self.app.action('refresh_card', about)
            return self.buttons(self.choices(item)) if choice == 'back' else None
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
                return self.buttons(opens(i18n.t('Marked it done' if choice == 'complete' else 'Snoozed it')))
        now = self.state(item_id)[1]
        return self.buttons(self.choices(now) if now else [])

    def send(self, item, step, revision, pick=None):
        """Send or Confirm on a draft the message shows whole goes to the same confirm as the dashboard's; any other draft opens there."""
        about = {'suggestion_id': item['id']}
        draft = next((a for a in next_actions.visible_actions({'kind': 'menu', 'actions': item.get('next_actions') or []}) if a.get('revision') == revision), None)
        if not draft or item['status'] != 'prepared':  # a button on an older version of the to-do
            self.buttons(self.choices(item))
            return self.say(i18n.t('That draft changed or is no longer ready, so nothing was sent. Check the updated to-do.')) if step == 'confirm' else None
        shown = card_draft(item)
        if draft['kind'] != 'prepare' and not (step == 'confirm' and shown and shown['full'] and shown['action']['revision'] == revision):
            if not self.root:
                return self.say(i18n.t(UNKNOWN))
            return self.buttons([[{'text': i18n.t('Review'), 'url': f'{self.root}#send={item["id"]}&revision={revision}'},
                                  {'text': i18n.t('Cancel'), 'callback_data': bot.mark(f'assistant:{item["id"]}:back')}]])
        try:
            self.app.action('confirm_action', {**about, 'revision': revision, 'approval_id': self.source})
        except ValueError as refused:
            self.say(i18n.t('Nothing was sent: {}', str(refused)))
        self.app.action('refresh_card', about)
        return None
