"""The one Telegram bot for everybody, on a Machine (machine/app/telegram_shared.py): a stand-in for our cloud that keeps what waits and
passes calls on, made-up people, ids and to-dos. The cloud's own side is tested in its repository, with this code end to end."""
import base64
import json
import threading
import time
import unittest
from unittest import mock

import test_telegram_own as own
from machine import main as machine_main
from machine.app import telegram_shared
from machine.bot import telegram_capability
from machine.delivery import telegram, telegram_bot as bot
from machine.fleet import core, network, network_crypto as nc
from machine.owner_error import OwnerError
from machine.store import telegram_said

OWNER, SAM, KIM, SLOT = own.OWNER, '1000001', '1000002', 'fd_0123456789abcdef'
BOT = {'bot': '7000000001', 'bot_name': 'larkspur_test_bot'}


class Cloud:
    """What cloud/telegram_bot.py answers a Machine."""

    def __init__(self, app):
        self.private, self.app = nc.new_keys(), app
        self.waits, self.n, self.linked, self.calls, self.answers, self.taken, self.shut = [], 0, None, [], [], {}, False

    def brings(self, body):
        self.n += 1
        ident = f'tu_{self.n}'
        public = nc.public_keys(self.private)
        self.waits.append({'n': self.n, 'id': ident, 'to': SLOT, 'box': nc.seal_box(body, nc.unb64(public['box'], 32), f'{ident}|{SLOT}'.encode(), info=telegram_shared.INFO)})
        self.app.telegram_shared_rung(1)

    def links(self, person, name='Sam Reed', username='samreed'):
        self.linked = person
        self.brings({'linked': {'person': person, 'name': name, 'username': username, **BOT}})

    def call(self, method, path, body, timeout=40):
        assert (method, path) == ('POST', '/telegram')
        if body['do'] == 'updates':
            self.waits = [w for w in self.waits if w['n'] >= (body.get('offset') or 0)]
            return {'updates': list(self.waits)}
        if body['do'] == 'code':
            if self.shut:  # no longer open, as HttpError 403 reaches the app (machine/fleet/core.py)
                raise ValueError('Telegram isn’t open for your account yet.')
            return {'url': 'https://t.me/larkspur_test_bot?start=' + 'x' * 32, 'expires_at': '2099-01-01T00:00:00+00:00'}
        if body['do'] == 'disconnect':
            self.linked = None
        if body['do'] != 'call':
            return {'open': True, 'linked': self.linked}
        if self.answers:
            answer = self.answers.pop(0)
            if isinstance(answer, Exception):
                raise answer
            if answer == 'lost':  # it went, and our own answer didn't come back
                self.taken.setdefault(body['key'], self.went(body))
                raise TimeoutError
            return answer
        if not self.linked:
            return {'ok': False, 'error_code': 403, 'description': 'not connected', 'retry_after': 0}
        return {'ok': True, 'result': self.taken.get(body['key']) or self.went(body)}

    def went(self, body):
        self.calls.append((body['method'], body['params']))
        return {'data': base64.b64encode(b'made-up sound').decode()} if body['method'] == 'getFile' else {'message_id': 40 + len(self.calls)}


class Shared(own.Own):
    def setUp(self):
        super().setUp()
        self.app.config.update(telegram_owner='')  # telegram_shared is on by default
        self.app.config_path = None
        self.cloud = Cloud(self.app)
        self.app.config['fleet'] = {'url': 'http://127.0.0.1:1'}
        self.app.fleet = core.Fleet(self.store.connect, self.app.config, lambda: 'made-up')
        self.app.fleet.relay = self.cloud
        self.opens(True)
        self.enterContext(mock.patch.object(bot, 'carry', self.app.telegram_carry))
        self.enterContext(mock.patch.object(telegram_shared, 'AGAIN', (.01, .01)))

    def opens(self, yes):
        self.app.fleet.set_meta('directory', {'fleets': [], 'telegram': {'open': yes, 'linked': None}})

    def shared(self, **args):
        return self.app.action('telegram_shared', args, owner_dashboard=True)

    def view(self):
        return self.app.telegram_own_view()['shared']

    def connect(self, person=SAM, **who):
        found = self.shared(do='connect')
        self.assertEqual(found['telegram_own']['shared']['waiting'], found['url'])
        self.cloud.links(person, **who)
        self.until(lambda: self.view()['linked'])

    def sent(self, method='sendMessage'):
        return [params for name, params in self.cloud.calls if name == method]

    def writes(self, text, number=70, person=SAM):
        self.cloud.brings({'message': {'message_id': number, 'date': 4102444800, 'from': {'id': int(person)}, 'chat': {'id': int(person)}, 'text': text}})


for name in [n for n in dir(own.Own) if n.startswith('test_')]:
    setattr(Shared, name, None)


class SharedTest(Shared):
    def test_connect_says_who_it_is_and_undo_takes_it_back(self):
        self.assertEqual(self.view(), {'waiting': None, 'name': None, 'username': None, 'linked': False, 'just': False, 'problem': None})
        self.assertFalse(self.app.telegram_own_view()['own'])  # nobody to bind a bot of their own to yet
        self.connect(KIM, name='Kim Vos', username='')
        self.assertEqual({k: self.view()[k] for k in ('name', 'username', 'just', 'waiting')}, {'name': 'Kim Vos', 'username': '', 'just': True, 'waiting': None})
        self.assertEqual(self.app.config['telegram_owner'], KIM)
        self.assertTrue(bot.reads(self.app.config))
        self.assertEqual(bot.token(self.app.config), '')  # never on a Machine
        self.shared(do='disconnect')
        self.assertEqual((self.view()['linked'], self.app.config['telegram_owner'], self.cloud.linked), (False, '', None))
        self.assertFalse(bot.direct(self.app.config))
        self.until(lambda: not [t for t in threading.enumerate() if t.name == 'telegram'])

    def test_the_kept_status_says_it_too(self):
        """Settings polls the status, kept until the database or the config changes: neither does when the owner presses Connect."""
        built = {'review_health': {}, 'notify': {'telegram': True, 'telegram_own': self.app.telegram_own_view()}}
        with mock.patch.object(self.app, 'status_kept', return_value=built), mock.patch.object(self.app, 'status_recent', return_value=None):
            row = lambda: self.app.action('status', {'full': True}, owner_dashboard=True)['notify']['telegram_own']['shared']  # noqa: E731
            self.assertIsNone(row()['waiting'])
            url = self.shared(do='connect')['url']
            self.assertEqual(row()['waiting'], url)
            self.cloud.links(KIM, name='Kim Vos', username='')
            self.until(lambda: self.view()['linked'])
            self.assertEqual((row()['name'], row()['waiting']), ('Kim Vos', None))
            self.shared(do='disconnect')
            self.assertFalse(row()['linked'])

    def test_who_was_there_before_is_there_again(self):
        self.app.config['telegram_owner'] = '1000009'
        self.connect()
        self.assertEqual(self.app.config['telegram_owner'], SAM)
        self.shared(do='disconnect')
        self.assertEqual(self.app.config['telegram_owner'], '1000009')

    def test_only_where_it_is_open_and_only_the_owner(self):
        with self.assertRaises(ValueError):
            self.app.action('telegram_shared', {'do': 'connect'})
        self.opens(False)
        self.assertIsNone(self.app.telegram_own_view())
        with self.assertRaises(ValueError):
            self.shared(do='connect')
        self.opens(True)
        self.app.config['telegram_shared'] = False
        self.assertIsNone(self.app.telegram_own_view())

    def test_the_cloud_hears_that_this_machine_can(self):
        """On by default, so without a word about it in config.json: else the setup page and the bot's own Connect don't know this Machine."""
        self.assertEqual(telegram_capability({}, None), {'telegram': 1})
        self.assertEqual(telegram_capability({'telegram_shared': False}, {'telegram': 1}), {'telegram': 0})
        self.assertEqual(telegram_capability({'telegram_shared': False}, {}), {})

    def test_where_it_is_not_open_everything_is_as_it_was(self):
        """An older cloud, one where it is closed, and a computer without an account: a bot of one's own, and not a word about ours."""
        self.app.config['telegram_owner'] = SAM
        paired = self.app.fleet
        for directory, fleet in (({'fleets': []}, paired), ({'fleets': [], 'telegram': {'open': False, 'linked': None}}, paired), ({}, paired), (None, None)):
            paired.set_meta('directory', directory)
            self.app.fleet = fleet
            view = self.app.telegram_own_view()
            self.assertEqual((view['shared'], view['own'], view['there']), (None, True, False))
            with self.assertRaises(OwnerError):
                self.shared(do='connect')
        self.app.config['telegram_owner'] = ''
        self.assertIsNone(self.app.telegram_own_view())

    def test_closed_since_it_was_last_asked(self):
        """The directory is read every ten minutes: the press meets a no, in the owner's language and not as a fault of ours."""
        self.cloud.shut = True
        with self.assertRaises(OwnerError) as said:
            self.shared(do='connect')
        self.assertEqual(str(said.exception), 'This isn’t available on this Machine.')
        self.assertIsNone(self.view()['waiting'])

    def test_to_dos_that_come_through_openclaws_bot(self):
        """They stay there until the owner moves over, and come back with Undo. OpenClaw's bot is never read here."""
        self.app.config['telegram_owner'] = SAM
        self.assertTrue(self.app.telegram_own_view()['there'])
        telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Call Sam'})
        self.assertEqual((len(self.through), self.sent()), (1, []))
        self.connect()
        self.assertFalse(self.app.telegram_own_view()['there'])
        telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Once'})
        self.assertEqual(([p['text'] for p in self.sent()].count('Once'), [a['message'] for a in self.through if a['action'] == 'send']), (1, ['Call Sam']))
        self.shared(do='disconnect')
        telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'There again'})
        self.assertEqual([a['message'] for a in self.through if a['action'] == 'send'], ['Call Sam', 'There again'])
        self.assertFalse([name for name, _ in self.calls if name == 'getUpdates'])

    def test_one_reader_where_the_machine_read_openclaws_bot(self):
        """telegram_direct with OpenClaw off: that bot has our reader, and it stops when the shared bot takes over."""
        self.app.config.update(telegram_owner=SAM, telegram_direct=True, openclaw_off=True)
        self.settings.write_text(json.dumps({'channels': {'telegram': {'botToken': own.OURS}}}))  # the one the stand-in knows
        self.assertTrue(bot.reads(self.app.config))
        before = threading.Thread(target=telegram_shared.telegram_taps.listen, args=(self.app,), name='telegram-before', daemon=True)
        with mock.patch.object(telegram_shared.telegram_taps.openclaw_gateway, 'running', return_value=False):
            before.start()
            self.connect()
            self.until(lambda: not before.is_alive())
        # an earlier test's reader may still be on its way out: it sees at its next look that it isn't the one any more
        self.until(lambda: len([t for t in threading.enumerate() if t.name == 'telegram']) == 1)

    def test_a_to_do_goes_there_and_a_tap_decides(self):
        self.connect()
        found = telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Call Sam', 'presentation': {'blocks': [{'type': 'buttons', 'buttons': [
            {'label': 'Mark done', 'action': {'type': 'callback', 'value': f'assistant:{self.sid}:complete'}}]}]}})
        self.assertEqual(self.through, [])  # none through OpenClaw
        data = self.sent()[-1]['reply_markup']['inline_keyboard'][0][0]['callback_data']
        with self.store.connect() as db:
            db.execute('UPDATE deliveries SET message_id=?', (found['messageId'],))
        tap = lambda person: {'callback_query': {'id': '900', 'data': data, 'from': {'id': int(person)}, 'message': {'message_id': int(found['messageId']), 'chat': {'id': int(person)}}}}  # noqa: E731
        self.cloud.brings(tap(KIM))  # the Machine looks too: only who is connected counts
        self.until(lambda: not self.cloud.waits)
        self.assertNotEqual(self.status(), 'completed')
        self.cloud.brings(tap(SAM))
        self.until(lambda: self.status() == 'completed')
        self.until(lambda: not self.cloud.waits)  # and the cloud may let go of it

    def test_a_voice_message(self):
        self.connect()
        self.assertEqual(bot.fetched(self.app.config, 'voice-1'), b'made-up sound')

    def test_a_message_goes_once_whatever_happens_to_the_answer(self):
        self.connect()
        self.cloud.answers = ['lost']
        found = telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Once'})
        self.assertEqual([p['text'] for p in self.sent()].count('Once'), 1)
        self.assertTrue(found['messageId'])
        for answer, error in (({'ok': False, 'sent': True}, bot.Unclear), ({'ok': False, 'sent': False}, bot.NotReached), ({'ok': False, 'error_code': 429, 'description': 'busy', 'retry_after': 3}, bot.Refused)):
            bot._rest['until'] = 0
            self.cloud.answers = [answer]
            with self.assertRaises(error) as failed:
                bot.call(self.app.config, 'sendMessage', {'text': 'x'})
            self.assertEqual(bot.not_sent(failed.exception), error is not bot.Unclear)
        bot._rest['until'] = 0
        self.cloud.answers = [network.NetworkUnavailable('away')] * 3
        with self.assertRaises(bot.Unclear):  # our cloud could have passed it on
            bot.call(self.app.config, 'sendMessage', {'text': 'x'})
        bot._rest['until'] = 0

    def test_it_ends_there_too(self):
        for why, words in (('telegram', 'disconnected there'), ('moved', 'another Machine')):
            self.connect()
            self.cloud.linked = None
            self.cloud.brings({'ended': {'person': SAM, 'why': why}})
            self.until(lambda: self.view()['problem'])
            self.assertIn(words, self.view()['problem'])
            self.assertEqual(self.app.config['telegram_owner'], '')
        self.connect()
        self.cloud.brings({'ended': {'person': KIM, 'why': 'moved'}})  # about somebody before
        self.until(lambda: not self.cloud.waits)
        self.assertTrue(self.view()['linked'])
        self.cloud.linked = None  # and when that word never came: Telegram's answer says it
        with self.assertRaises(bot.Refused):
            bot.call(self.app.config, 'sendMessage', {'text': 'x'})
        self.until(lambda: not self.view()['linked'])

    def test_the_owners_own_bot_moves_to_the_cloud(self):
        """The same bot, read by the cloud from now on: its messages stay as they are, and its token goes."""
        self.app.config['telegram_owner'] = SAM
        own.telegram_own.write_private(bot.own_file(self.app.config), json.dumps({'token': f"{BOT['bot']}:made_up_token_0123456789", 'id': BOT['bot'], 'name': BOT['bot_name'], 'title': 'x'}).encode())
        before = self.message()
        self.cloud.links(SAM)
        self.until(lambda: self.view()['linked'])
        self.assertEqual(self.message(), before)
        self.assertNotIn('made_up_token', bot.own_file(self.app.config).read_text())
        self.assertNotIn('token', bot.own(self.app.config))

    def test_from_a_bot_of_ones_own_to_this_one(self):
        self.app.config['telegram_owner'] = SAM
        own.telegram_own.write_private(bot.own_file(self.app.config), json.dumps({'token': own.OURS, 'id': '67890', 'name': 'larkspur_todo_bot', 'title': 'x'}).encode())
        self.connect()
        self.assertEqual(self.message(), 'web-40')  # another bot numbers its messages itself
        self.until(lambda: [p for name, p in self.calls if name == 'editMessageText'])  # links in place of the buttons there
        self.shared(do='disconnect')  # Undo: that bot again, as it was
        self.assertEqual((bot.token(self.app.config), self.app.config['telegram_owner'], self.view()['linked']), (own.OURS, SAM, False))
        self.connect()
        kept = bot.own(self.app.config)
        own.telegram_own.write_private(bot.own_file(self.app.config), json.dumps({**kept, 'at': '2020-01-01T00:00:00+00:00'}).encode())
        self.shared(do='disconnect')  # much later it is only off
        self.assertEqual(bot.own(self.app.config), {})

    def test_somebody_else_begins_with_an_empty_chat(self):
        self.connect()
        with self.store.connect() as db:
            telegram_said.ensure(db)
            telegram_said.add(db, 'made-up', json.dumps({'text': 'What is open?'}))
            db.execute("UPDATE telegram_said SET machine_wrote='Two to-dos.'")  # answered: the bot, starting beside this, leaves it alone

        def said():
            with self.store.connect() as db:
                return db.execute('SELECT COUNT(*) FROM telegram_said').fetchone()[0]
        self.cloud.links(SAM)
        self.until(lambda: not self.cloud.waits)
        self.assertEqual(said(), 1)
        self.cloud.links(KIM, name='Kim Vos')
        self.until(lambda: self.app.config['telegram_owner'] == KIM)
        self.assertEqual(said(), 0)

    def test_what_waits_is_looked_at_again(self):
        """The Machine says what it has with its next question; what it couldn't open isn't asked for for ever."""
        self.connect()
        self.cloud.n += 1
        self.cloud.waits.append({'n': self.cloud.n, 'id': 'tu_x', 'to': SLOT, 'box': {'nonsense': 1}})
        self.app.telegram_shared_rung(1)
        self.until(lambda: not self.cloud.waits)
        with mock.patch.object(telegram_shared.telegram_taps, 'handle') as handled:
            self.writes('What is open?')
            self.until(lambda: handled.called)
            time.sleep(.1)
        self.assertEqual(handled.call_count, 1)



class SealedTest(SharedTest):
    """The same on a sealed database, as every Machine has."""

    def setUp(self):
        store = machine_main.Store
        with mock.patch.object(machine_main, 'Store', lambda path: store(path, protect=True)):
            super().setUp()
        self.assertTrue(self.store.protected)


if __name__ == '__main__':
    unittest.main()
