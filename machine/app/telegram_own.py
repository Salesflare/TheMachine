"""Settings, Notifications: a Telegram bot of The Machine's own, beside the one OpenClaw has. A bot has one reader at a time, so only with its own
does The Machine take the taps itself, whatever OpenClaw does. The owner makes it in Telegram (@BotFather) and pastes its token;
it counts once the person whose Telegram ID this Machine already has (`telegram_owner`) pressed Start in it. Nobody else can.

The token is in the request that brings it and then in a file of its own (telegram_bot.KEY_FILE, 0600): never in an answer, an error or the
log. OpenClaw's bot, its token and its chats stay as they are, and a bot OpenClaw reads is refused here."""
import datetime as dt
import json
import re
import threading
import time

import i18n
import timeutil
from machine import openclaw_off
from machine.app import telegram_taps
from machine.config import LOG
from machine.credentials.vault import write_private
from machine.delivery import deliver, telegram_bot as bot
from machine.owner_error import OwnerError

WAIT = 600         # seconds for the person to press Start
HELD = 20          # how long Telegram holds one question meanwhile
TAKEN = 3          # refusals because something else reads the bot, before we believe it
SENDING = 90       # and a message that was going out at the switch
LINKED_DAYS = 14   # messages this young get a link, and those of every open to-do


class Waiting:
    """A bot that was pasted and that nobody pressed Start in yet. Only in memory."""

    def __init__(self, token, name, title):
        self.token, self.name, self.title, self.id = token, name, title, token.split(':')[0]
        self.over = threading.Event()


class TelegramOwnApp:
    ACTIONS = {'telegram_own': 'telegram_own_action'}

    def telegram_own_view(self):
        """What Settings shows; None without a person to bind it to. Never the token."""
        shared, known = self.telegram_shared_view(), bool(re.fullmatch(r'\d+', str(self.config.get('telegram_owner') or '')))
        if not known and not shared:
            return None
        kept, waiting = bot.own(self.config), self.__dict__.get('_telegram_waiting')
        kept = {} if kept.get('shared') else kept
        return {'shared': shared, 'own': known, 'name': kept.get('name'), 'waiting': waiting.name if waiting and not kept else None, 'problem': self.__dict__.get('_telegram_problem'),
                'links': not kept and openclaw_off.unused(self.config),
                'there': bool(shared and known and not bot.own(self.config)) and (bot.direct(self.config) or not openclaw_off.on(self.config))}  # to-dos come from OpenClaw's bot

    def telegram_own_action(self, name, args, owner_dashboard=False):
        """{'do': 'add', 'token'}, 'cancel' or 'disconnect'. Only the owner, on the dashboard."""
        if not owner_dashboard:
            raise ValueError('Only the owner can do this, on the dashboard')
        if not (self.telegram_own_view() or {}).get('own'):
            raise OwnerError(i18n.t('This isn’t available on this Machine.'))
        do = args.get('do')
        with self.__dict__.setdefault('_telegram_lock', threading.Lock()):
            self.telegram_own_stop()
            if do == 'add':
                self.telegram_own_add(str(args.get('token') or '').strip())
            elif do == 'disconnect':
                self.telegram_own_disconnect()
            elif do != 'cancel':
                raise ValueError('Unknown action')
        return {'telegram_own': self.telegram_own_view()}

    def telegram_own_stop(self):
        if waiting := self.__dict__.get('_telegram_waiting'):
            waiting.over.set()
        self._telegram_waiting = self._telegram_problem = None

    def telegram_own_add(self, token):
        if not re.fullmatch(r'\d{5,}:[\w-]{20,}', token):
            raise OwnerError(i18n.t('That isn’t a bot’s token. Copy the whole line @BotFather gave you.'))
        if bot.own(self.config):
            raise OwnerError(i18n.t('Disconnect the bot you have first.'))
        theirs, sure = bot.openclaw_bots(self.config)
        if token.split(':')[0] in theirs:
            raise OwnerError(i18n.t('That bot already sends your to-dos. Make a new one.'))
        if not sure:
            raise OwnerError(i18n.t('I couldn’t check which bot you have now. Try again in a minute.'))
        config = {**self.config, bot.BEFORE: {'token': token}}
        try:
            me = bot.call(config, 'getMe', {})
            hook = bot.call(config, 'getWebhookInfo', {}).get('url')
        except bot.Refused as refused:
            raise OwnerError(i18n.t('Telegram is busy. Try again in a minute.' if refused.code == 429 else 'Telegram doesn’t know that token. Copy it again from @BotFather.')) from None
        except (OSError, ValueError, KeyError):
            raise OwnerError(i18n.t('Telegram can’t be reached right now. Try again in a minute.')) from None
        if hook:
            raise OwnerError(i18n.t('Another program uses that bot. Make a new one.'))
        waiting = self._telegram_waiting = Waiting(token, str(me.get('username') or ''), str(me.get('first_name') or ''))
        threading.Thread(target=self.telegram_own_wait, args=(waiting,), name='telegram-own', daemon=True).start()

    def telegram_own_wait(self, waiting):
        """Reads the new bot until the owner's first word in it, Start most of all. What anybody else says there is dropped."""
        config, problem = {**self.config, bot.BEFORE: {'token': waiting.token}}, 'Nobody pressed Start in time. Paste the token again.'
        after, until, taken = None, time.monotonic() + WAIT, 0
        while time.monotonic() < until and not waiting.over.is_set() and not self.stop.is_set():
            try:
                news = bot.call(config, 'getUpdates', {'timeout': HELD, 'allowed_updates': ['message', 'callback_query'], **({'offset': after} if after else {})}, timeout=HELD + 15)
            except bot.Refused as refused:
                taken += refused.code == 409  # once can be our own reader from before a Disconnect, on its way out
                if refused.code in (401, 404) or taken >= TAKEN:
                    problem = 'Another program uses that bot. Make a new one.' if refused.code == 409 else 'Telegram doesn’t know that token. Copy it again from @BotFather.'
                    break
                waiting.over.wait(max(2, refused.wait))
                continue
            except (OSError, ValueError, KeyError):
                waiting.over.wait(5)
                continue
            for update in news:
                after = update['update_id'] + 1
                if update.get('message') and telegram_taps.ours(self, update):
                    with self._telegram_lock:
                        if not waiting.over.is_set():
                            return self.telegram_own_use(waiting, after)
        if not waiting.over.is_set():
            self._telegram_waiting, self._telegram_problem = None, i18n.t(problem)

    def telegram_own_use(self, waiting, after):
        kept = json.dumps({'token': waiting.token, 'id': waiting.id, 'name': waiting.name, 'title': waiting.title}) + '\n'
        try:
            self.telegram_own_switch({}, lambda: write_private(bot.own_file(self.config), kept.encode()))
        except Exception as error:  # noqa: BLE001 - whatever it is, the screen must not wait on it for ever
            LOG.warning('telegram own bot not kept error=%s', type(error).__name__)
            self._telegram_waiting, self._telegram_problem = None, i18n.t('Your Machine couldn’t save that. Try again.')
            return
        self._telegram_waiting = None
        LOG.info('telegram own bot on')
        threading.Thread(target=telegram_taps.listen, args=(self, after), name='telegram', daemon=True).start()
        try:
            bot.call(self.config, 'setMyCommands', {'commands': [{'command': 'new', 'description': i18n.t('Start a new chat')}]})
            telegram_taps.write(self, i18n.t('Your to-dos come here from now on. You can also ask me anything here, or tell me what to do.'))
        except (OSError, bot.Refused):
            pass  # only a hello

    def telegram_own_disconnect(self):
        kept = bot.own(self.config)
        if kept.get('shared'):  # its own Disconnect tells our cloud (telegram_shared.py)
            raise ValueError('Unknown action')
        self.telegram_own_switch({'token': kept['token']} if kept else {}, lambda: bot.own_file(self.config).unlink(missing_ok=True))
        LOG.info('telegram own bot off')

    def telegram_own_switch(self, before, change, links=True):
        """From one bot to the other: `change` does it. Each numbers its messages itself, so those of the bot of before are let go first, and
        once more for what went out meanwhile. They get a link in place of their buttons, beside this, unless nothing can reach that bot any more (links)."""
        found = self.telegram_own_let_go()
        change()
        found = [ours + theirs for ours, theirs in zip(found, self.telegram_own_let_go())]
        if not links:
            return
        with self.store.connect() as db:
            going = [row[0] for row in db.execute("SELECT suggestion_id FROM deliveries WHERE status='sending'")]
        threading.Thread(target=self.telegram_own_links, args=({**self.config, bot.BEFORE: before}, found, going), name='telegram-links', daemon=True).start()

    def telegram_own_let_go(self, only=None):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            rows = deliver.bot_changed(db, (timeutil.clock() - dt.timedelta(days=LINKED_DAYS)).isoformat(), only)
            if only is not None:
                return rows
            self.forget_question(db)
            return [rows, self.recap_bot_changed(db), self.fleet.bot_changed(db) if getattr(self, 'fleet', None) else []]

    def telegram_own_links(self, before, found, going):
        """Best effort: a message left as it was says on a tap that the to-do is on the dashboard."""
        cards, choices, questions = found
        until = time.monotonic() + SENDING
        while going and time.monotonic() < until and not self.stop.wait(1):
            with self.store.connect() as db:
                busy = {row[0] for row in db.execute("SELECT suggestion_id FROM deliveries WHERE status='sending'")}
            if done := [sid for sid in going if sid not in busy]:
                cards += self.telegram_own_let_go(done)
                going = [sid for sid in going if sid in busy]
        for row in cards:
            if self.stop.is_set():
                return
            try:
                deliver.link_only(self.store, before, row)
            except Exception as error:  # noqa: BLE001 - each on its own
                LOG.info('telegram link not placed error=%s', type(error).__name__)
        for item_id, message_id in choices:
            self.recap_retell(item_id, before, message_id)
        for message_id in questions:
            self.fleet_retell(message_id, config=before)
