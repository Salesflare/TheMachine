"""Settings, Notifications: The Machine's own bot in Telegram, the same one for everybody (`telegram_shared` in config.json, on by
default, and shown only where the cloud says it is open; its side: cloud/telegram_bot.py). Connect gives a link that works once, for ten minutes; whoever presses Start with it is
connected, and this screen says who that is, with Undo.

Everything the bot does here is what a bot of the owner's own does (telegram_taps.py, telegram_chat.py, telegram_said.py), and the same
rules hold: a press is the owner's, a message to somebody else still waits for their OK. Only the way there differs. The bot's token is
never on a Machine, so every call goes through The Machine Network (telegram_carry), which fills in the owner's chat itself; what they
write and press comes sealed for this Machine. Who is connected is kept where a bot of one's own keeps its token (telegram_cache.KEY_FILE),
with the bot's id: moving from an own bot to the same bot read by the cloud, the buttons in earlier messages stay."""
import datetime as dt
import json
import threading
import uuid

import i18n
import timeutil
from machine import feature_flags
from machine.app import telegram_taps
from machine.config import LOG
from machine.credentials.vault import write_private
from machine.delivery import telegram_bot as bot
from machine.fleet import core, network
from machine.owner_error import OwnerError
from machine.store import telegram_said

FLAG, INFO = 'telegram_shared', b'themachine-telegram-v1'
UNDO_MINUTES = 10
AGAIN = (1, 4)  # seconds before a call that got no answer is asked again, with the same key: a message goes once
LOOKS, LOOK = 20, 30  # with nothing new it asks again after ten minutes; the Fleet's inbox says sooner


class TelegramSharedApp:
    ACTIONS = {'telegram_shared': 'telegram_shared_action'}

    def telegram_shared_attach(self):
        """With the Fleet's hooks (fleet_attach): news for the bot, and the way to Telegram."""
        self.fleet.telegram_waiting = self.telegram_shared_rung
        bot.carry = self.telegram_carry

    # ---------------------------------------------------------------- Settings
    def telegram_shared_view(self):
        """{waiting, name, username, just, problem}, or None where it isn't open."""
        kept = bot.own(self.config)
        if not kept.get('shared') and not self.telegram_shared_open():
            return None
        waiting = self.__dict__.get('_telegram_shared_wait')
        if waiting and (kept.get('shared') or waiting['until'] <= timeutil.clock()):
            waiting = self._telegram_shared_wait = None
        who = kept['person'] if kept.get('shared') and kept['person']['id'] == self.config.get('telegram_owner') else None
        return {'waiting': waiting and waiting['url'], 'name': who and who['name'], 'username': who and who['username'], 'linked': bool(who),
                'just': bool(who) and kept['at'] > (timeutil.clock() - dt.timedelta(minutes=UNDO_MINUTES)).isoformat(timespec='seconds'),
                'problem': None if who or waiting else self.__dict__.get('_telegram_shared_problem')}

    def telegram_shared_open(self):
        """Whether this owner may connect: the switch here, and the cloud's word in the directory."""
        fleet = getattr(self, 'fleet', None)
        said = feature_flags.on(self.config, FLAG) and fleet and (fleet.meta('directory') or {}).get('telegram')
        return isinstance(said, dict) and said.get('open') is True

    def telegram_shared_action(self, name, args, owner_dashboard=False):
        """{'do': 'connect'}: the link; 'cancel'; 'disconnect', which is Undo too. Only the owner, on the dashboard."""
        if not owner_dashboard:
            raise ValueError('Only the owner can do this, on the dashboard')
        if self.telegram_shared_view() is None:
            raise OwnerError(i18n.t('This isn’t available on this Machine.'))
        do = args.get('do')
        if do not in ('connect', 'cancel', 'disconnect'):
            raise ValueError('Unknown action')
        try:
            found = self.telegram_ask({'do': 'code' if do == 'connect' else do})
        except (network.NetworkUnavailable, network.NetworkNotPaired, network.Off, network.Limited, OSError) as error:
            LOG.info('telegram shared %s error=%s', do, type(error).__name__)
            raise OwnerError(i18n.t('The Machine Network can’t be reached right now. Try again in a minute.')) from None
        except ValueError as error:  # it said no: closed since the directory was last read, most of all
            LOG.info('telegram shared %s refused code=%s', do, getattr(error, 'code', None))
            raise OwnerError(i18n.t('This isn’t available on this Machine.')) from None
        if do == 'connect':
            with self.__dict__.setdefault('_telegram_lock', threading.Lock()):
                self.telegram_own_stop()  # one way at a time
        self._telegram_shared_problem = None
        self._telegram_shared_wait = {'url': found['url'], 'until': dt.datetime.fromisoformat(found['expires_at'])} if do == 'connect' else None
        if do == 'disconnect':
            self.telegram_shared_over(None)
        return {'telegram_own': self.telegram_own_view(), **({'url': found['url']} if do == 'connect' else {})}

    # ---------------------------------------------------------------- connected, and over
    def telegram_shared_use(self, who):
        """Somebody pressed Start with the link: they are who this Machine talks to now."""
        with self.__dict__.setdefault('_telegram_lock', threading.Lock()):
            before = bot.own(self.config)
            if before.get('shared') and before['id'] == str(who['bot']) and before['person']['id'] == str(who['person']) == self.config.get('telegram_owner'):
                return  # heard twice
            self.telegram_own_stop()
            owner = before.get('owner_before') if before.get('shared') else str(self.config.get('telegram_owner') or '')
            kept = {'shared': True, 'id': str(who['bot']), 'name': str(who['bot_name']), 'title': 'The Machine', 'owner_before': owner or '', 'at': timeutil.stamp(),
                    'person': {'id': str(who['person']), 'name': str(who.get('name') or '')[:80], 'username': str(who.get('username') or '')[:40]}}
            if before.get('shared'):
                kept['own_before'] = before.get('own_before')
            elif before.get('token') and before['id'] != kept['id']:
                kept['own_before'] = before  # for Undo; the same bot's token goes
            change = lambda: write_private(bot.own_file(self.config), json.dumps(kept).encode() + b'\n')  # noqa: E731
            if before.get('id') == kept['id']:  # the same bot, read by the cloud from now on: its messages stay as they are
                change()
            else:
                self.telegram_own_switch({'token': before['token']} if before.get('token') else {}, change, links=not before.get('shared'))
            self.telegram_owner_is(kept['person']['id'])
            self._telegram_shared_wait = self._telegram_shared_problem = None
        LOG.info('telegram shared bot on')
        self.telegram_shared_event().set()
        threading.Thread(target=telegram_taps.listen, args=(self,), name='telegram', daemon=True).start()

    def telegram_shared_over(self, why):
        """Not connected any more: disconnected here (why None) or in Telegram, or their Telegram went to another Machine."""
        with self.__dict__.setdefault('_telegram_lock', threading.Lock()):
            kept = bot.own(self.config)
            if not kept.get('shared'):
                return
            undo = why is None and kept.get('own_before') and kept['at'] > (timeutil.clock() - dt.timedelta(minutes=UNDO_MINUTES)).isoformat(timespec='seconds')
            file = bot.own_file(self.config)  # their own bot again after Undo; later on, Disconnect is what it says
            self.telegram_own_switch({}, lambda: write_private(file, json.dumps(kept['own_before']).encode() + b'\n') if undo else file.unlink(missing_ok=True), links=False)
            self.telegram_owner_is(kept.get('owner_before') or '')
            self._telegram_shared_problem = i18n.t('Telegram was connected to another Machine.') if why == 'moved' else i18n.t('Telegram was disconnected there.') if why else None
            if bot.reads(self.config):  # their own bot, or OpenClaw's without OpenClaw: ours to read again
                threading.Thread(target=telegram_taps.listen, args=(self,), name='telegram', daemon=True).start()
        LOG.info('telegram shared bot off why=%s', why or 'here')
        self.telegram_shared_event().set()  # its reader looks, and ends

    def telegram_owner_is(self, owner):
        """Whose Telegram this Machine talks to, in the running app and in config.json. Somebody else begins with an empty chat."""
        if owner != str(self.config.get('telegram_owner') or ''):
            with self.store.connect() as db:
                telegram_said.forget(db)
        path = getattr(self, 'config_path', None)
        if path:
            import onboarding
            config = onboarding.load(path)
            if str(config.get('telegram_owner') or '') != owner:
                config['telegram_owner'] = owner
                onboarding.save(path, config)
        self.config['telegram_owner'] = owner

    # ---------------------------------------------------------------- the way there and back
    def telegram_ask(self, body, timeout=40):
        if getattr(self, 'fleet', None) is None:
            raise network.NetworkUnavailable('not paired')
        return self.fleet.relay.call('POST', '/telegram', body, timeout=timeout) or {}

    def telegram_carry(self, method, params):
        """What telegram_bot.call gives, asked of the cloud. Raises as that does."""
        if method == 'getUpdates':
            return self.telegram_shared_news(params.get('offset'), params.get('timeout') or 0)
        body, sent, found = {'do': 'call', 'key': uuid.uuid4().hex, 'method': method, 'params': params}, False, None
        for wait in (0, *AGAIN):
            if wait and self.stop.wait(wait):
                break
            try:
                found = self.telegram_ask(body, timeout=70 if method == 'getFile' else 40)
                break
            except (network.Off, network.NetworkNotPaired) as error:
                raise bot.NotReached(type(error).__name__) from None
            except network.Limited as error:
                raise bot.Refused(429, 'busy', error.retry_after or 5) from None
            except (network.NetworkUnavailable, OSError) as error:
                sent = sent or not core.NetworkClient._surely_not_taken(error)
            except ValueError as error:
                raise bot.Refused(400, str(error)) from None
        if found is None:
            raise (bot.Unclear if sent else bot.NotReached)('The Machine Network')
        if found.get('ok') is True:
            return found['result']
        if 'error_code' not in found:
            raise (bot.Unclear if found.get('sent') else bot.NotReached)('Telegram')
        if found['error_code'] == 403 and found.get('description') == 'not connected':
            threading.Thread(target=self.telegram_shared_over, args=('telegram',), name='telegram-over', daemon=True).start()
        raise bot.Refused(int(found['error_code']), str(found.get('description') or ''), float(found.get('retry_after') or 0))

    def telegram_shared_event(self):
        return self.__dict__.setdefault('_telegram_shared_rung', threading.Event())

    def telegram_shared_rung(self, count):
        """The Fleet's loop: something waits for the bot. Its reader looks; without one it can only be that somebody connected."""
        if not count:
            return
        self.telegram_shared_event().set()
        if not bot.own(self.config).get('shared') and not self.__dict__.get('_telegram_shared_looking'):
            self._telegram_shared_looking = True
            threading.Thread(target=self.telegram_shared_look, name='telegram-shared', daemon=True).start()

    def telegram_shared_look(self):
        try:
            self.telegram_shared_news(None, 0)
        except Exception as error:  # noqa: BLE001 - the cloud says it again in half a minute
            LOG.warning('telegram shared not read error=%s', type(error).__name__)
        finally:
            self._telegram_shared_looking = False

    def telegram_shared_news(self, offset, wait):
        """getUpdates: what the owner wrote and pressed, oldest first, waiting up to `wait` seconds for it. Who connected or left is
        taken care of on the way, in its place between them."""
        looks = LOOKS if wait else 0
        while True:
            event = self.telegram_shared_event()
            event.clear()
            try:
                found = self.telegram_ask({'do': 'updates', 'offset': offset})['updates']
            except (network.Off, network.NetworkNotPaired, network.NetworkUnavailable, network.Limited) as error:
                raise bot.NotReached(type(error).__name__) from None
            out = []
            for item in found:
                body = self.telegram_shared_opened(item)
                if 'linked' not in body and 'ended' not in body:
                    out.append({**body, 'update_id': item['n']})
                    continue
                if out:
                    return out  # these first; the next look begins with this one
                if 'linked' in body:
                    self.telegram_shared_use(body['linked'])
                elif body['ended'].get('person') == (bot.own(self.config).get('person') or {}).get('id'):
                    self.telegram_shared_over(body['ended'].get('why'))
                self.telegram_ask({'do': 'updates', 'offset': item['n'] + 1})
                return []  # whoever reads it now begins again
            if out or not looks:
                return out
            while looks and not self.stop.is_set() and not event.wait(LOOK):
                looks -= 1
            looks = 0

    def telegram_shared_opened(self, item):
        """One of them, opened with this Machine's key. {} for one it can't open: told to nobody, and not asked for again."""
        private, who = getattr(self.fleet.relay, 'private', None), item.get('to')
        try:
            body = network.nc.open_box(item['box'], private, f'{item["id"]}|{who}'.encode(), info=INFO)
            return body if isinstance(body, dict) else {}
        except (network.nc.SealError, ValueError, TypeError, KeyError):
            LOG.warning('telegram shared not opened')
            return {}
