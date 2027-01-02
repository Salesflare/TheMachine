"""A Telegram bot of The Machine's own beside an OpenClaw that runs: a stand-in for Telegram's API on this computer with two bots, made-up
ids, tokens and to-dos. OpenClaw's bot is only ever sent to through OpenClaw, and never read."""
import http.server
import json
import subprocess
import threading
import time
import unittest
from unittest import mock

import test_ux as ux
from machine import main as machine_main, telegram_cache
from machine.app import telegram_own, telegram_taps as taps
from machine.delivery import deliver, telegram, telegram_bot as bot
from machine.engine.tools import policy
from machine.export import moving

OWNER, THEIRS, OURS = '1000001', '12345:openclaws_made_up_token', '67890:our_own_made_up_token_0123'


class Own(unittest.TestCase):
    row = ux.UX.row

    def setUp(self):
        ux.UX.setUp(self)
        self.calls, self.answers, self.news, self.through, self.refuse_reading = [], {}, [], [], 0
        self.enterContext(mock.patch.dict(bot._rest, until=0.0))
        case = self

        class Telegram(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                case.calls.append(('file', self.path))
                self.reply(200, b'made-up sound' if self.path == f'/file/bot{OURS}/voice/1.oga' else b'')

            def do_POST(self):
                _, token, method = self.path.split('/')
                params = self.params(self.rfile.read(int(self.headers['Content-Length'])))
                if token != 'bot' + OURS:
                    return self.reply(401, json.dumps({'description': 'Unauthorized'}).encode())
                if method == 'getUpdates':
                    time.sleep(.02)
                    if case.refuse_reading:
                        case.refuse_reading -= 1
                        return self.reply(409, json.dumps({'description': 'Conflict: terminated by other getUpdates request'}).encode())
                    given = [u for u in case.news if u['update_id'] >= params.get('offset', 0)]
                    return self.reply(200, json.dumps({'result': given}).encode())
                case.calls.append((method, params))
                code, body = case.answers[method].pop(0) if case.answers.get(method) else (200, {'result': {
                    'getMe': {'id': 67890, 'username': 'larkspur_todo_bot', 'first_name': 'Larkspur To-dos'}, 'getWebhookInfo': {'url': ''},
                    'getFile': {'file_path': 'voice/1.oga'}, 'sendSticker': {'message_id': 40 + len(case.calls), 'sticker': {'file_id': 'its-id'}}}.get(method, {'message_id': 40 + len(case.calls)})})
                self.reply(code, json.dumps(body).encode())

            def params(self, body):
                """JSON, or the fields of a form with a file."""
                if 'multipart' not in self.headers['Content-Type']:
                    return json.loads(body)
                parts = [p.partition(b'\r\n\r\n') for p in body.split(b'--' + self.headers['Content-Type'].partition('boundary=')[2].encode())[1:-1]]
                return {head.split(b'name="')[1].split(b'"')[0].decode(): value[:-2] if b'filename=' in head else value[:-2].decode() for head, _, value in parts}

            def reply(self, code, data):
                self.send_response(code)
                self.send_header('Content-Length', str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *_):
                pass
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Telegram)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.enterContext(mock.patch.object(bot, 'API', f'http://127.0.0.1:{server.server_port}'))
        self.enterContext(mock.patch.object(taps.openclaw_gateway, 'running', return_value=True))
        self.run = subprocess.run
        self.enterContext(mock.patch.object(telegram.subprocess, 'run', side_effect=self.openclaw))
        self.settings = self.root / 'openclaw.json'
        self.settings.write_text(json.dumps({'channels': {'telegram': {'botToken': THEIRS}}}))
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.stop = self.store, threading.Event()
        # its readers end with it: one still on its way out would tell the next test that Telegram is silent (bot._rest)
        self.addCleanup(lambda: [t.join(5) for t in threading.enumerate() if t.name == 'telegram'])
        self.addCleanup(self.app.stop.set)
        self.app.config = {'telegram_owner': OWNER, 'accounts': [], 'dashboard_host': 'machine.example', 'database': str(self.root / 'own' / 'events.sqlite'),
                           'openclaw_config': str(self.settings), 'prompt_receipts': str(self.root / 'receipts'), 'openclaw_state': str(self.root / 'native.sqlite')}
        (self.root / 'own').mkdir()
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO deliveries(suggestion_id,status,message_id,previous_message_ids,updated_at) VALUES(?,'sent','40','[\"39\"]',?)", (self.sid, deliver.now()))

    def openclaw(self, args, **kw):
        """OpenClaw's own way out, through its Gateway."""
        if not str(args[1]).endswith('.mjs'):
            return self.run(args, **kw)
        self.assertTrue(args[1].endswith('telegram-message.mjs'), args)
        self.through.append(json.loads(kw['input']))
        return subprocess.CompletedProcess(args, 0, json.dumps({'messageId': self.through[-1].get('messageId') or '41'}), '')

    def do(self, **args):
        return self.app.action('telegram_own', args, owner_dashboard=True)['telegram_own']

    def until(self, what):
        for _ in range(1500):  # a reader that met an error waits 5 seconds before it sees that it was replaced
            if found := what():
                return found
            time.sleep(.02)
        self.fail('never')

    def says(self, sender, number=1, **message):
        self.news.append({'update_id': number, 'message': {'message_id': number, 'date': 4102444800, 'from': {'id': int(sender)}, 'chat': {'id': int(sender)}, **message}})

    def connect(self):
        self.do(do='add', token=OURS)
        self.says(OWNER, text='/start')
        self.until(lambda: bot.own(self.app.config) and not self.app.telegram_own_view()['waiting'])
        self.until(lambda: self.sent('sendMessage'))

    def sent(self, method):
        return [params for name, params in self.calls if name == method]

    def message(self):
        with self.store.connect() as db:
            return db.execute('SELECT message_id FROM deliveries WHERE suggestion_id=?', (self.sid,)).fetchone()[0]

    def test_it_counts_once_the_person_allowed_today_pressed_start(self):
        shown = self.do(do='add', token=f'  {OURS}\n')
        self.assertEqual((shown['waiting'], shown['name']), ('larkspur_todo_bot', None))
        self.says('1000002', text='/start')  # somebody else found the bot
        time.sleep(.2)
        self.assertEqual((bot.own(self.app.config), self.app.telegram_own_view()['waiting']), ({}, 'larkspur_todo_bot'))
        self.assertFalse(bot.direct(self.app.config))
        self.says(OWNER, 2, text='/start')
        self.until(lambda: self.app.telegram_own_view()['name'])
        self.assertEqual(self.app.telegram_own_view(), {'shared': None, 'own': True, 'name': 'larkspur_todo_bot', 'waiting': None, 'problem': None, 'links': False, 'there': False})
        self.assertTrue(bot.reads(self.app.config))
        self.assertEqual({p['chat_id'] for p in self.until(lambda: self.sent('sendMessage'))}, {OWNER})

    def test_the_token_is_kept_like_a_key_and_said_nowhere(self):
        with self.assertLogs('personal-assistant', 'DEBUG') as logs:
            self.connect()
            self.answers['getMe'] = [(401, {'description': 'Unauthorized'})]
            with self.assertRaises(ValueError) as refused:
                self.do(do='add', token='11111:' + 'x' * 30)
        for said in ('\n'.join(logs.output), str(refused.exception), json.dumps(self.app.telegram_own_view())):
            self.assertNotIn(OURS.split(':')[1], said)
        file = bot.own_file(self.app.config)
        self.assertEqual(oct(file.stat().st_mode & 0o777), '0o600')
        self.assertTrue(moving._secretish(file, file.relative_to(self.root)))  # left out of an export without keys, in one with them
        with mock.patch.object(bot, 'API', 'http://127.0.0.1:1'), self.assertRaises(OSError) as failed:
            bot.fetched(self.app.config, 'x')
        self.assertNotIn(OURS, repr(failed.exception))

    def test_the_assistant_may_not_read_it(self):
        home = '/home/robin'
        rules = policy.Policy(home, home + '/work', home + '/.local/share/personal-assistant/config.json', {})
        kept = str(bot.own_file({'database': home + '/.local/share/personal-assistant/events.sqlite'}))
        for tool, params in (('read', {'path': kept}), ('exec', {'command': f'cat {kept}'}), ('write', {'path': kept, 'content': 'x'})):
            self.assertIn('credentials', rules.decide('preparation', tool, params, None).refused, tool)

    def test_what_is_refused(self):
        for token, words in (('hello', 'isn’t a bot’s token'), (THEIRS, 'already sends your to-dos')):
            with self.assertRaisesRegex(ValueError, words):
                self.do(do='add', token=token)
        self.answers['getWebhookInfo'] = [(200, {'result': {'url': 'https://other.example/'}})]
        with self.assertRaisesRegex(ValueError, 'Another program'):
            self.do(do='add', token=OURS)
        self.settings.write_text(json.dumps({'channels': {'telegram': {'botToken': {'source': 'env', 'id': 'BOT'}}}}))
        with self.assertRaisesRegex(ValueError, 'which bot you have now'):  # it could be this one
            self.do(do='add', token=OURS)
        with mock.patch.object(telegram_cache, 'bot_ids', return_value={'67890'}), self.assertRaisesRegex(ValueError, 'already sends your to-dos'):
            self.do(do='add', token=OURS)
        with mock.patch.object(telegram_cache, 'bot_ids', return_value={'12345'}):
            self.assertEqual(self.do(do='add', token=OURS)['waiting'], 'larkspur_todo_bot')
        self.assertIsNone(self.do(do='cancel')['waiting'])
        with self.assertRaises(ValueError):
            self.app.action('telegram_own', {'do': 'add', 'token': OURS})  # not from the dashboard
        for owner in ('', '-1001234567890'):  # nobody to bind it to, or a group
            self.app.config['telegram_owner'] = owner
            self.assertIsNone(self.app.telegram_own_view())
            with self.assertRaises(ValueError):
                self.do(do='add', token=OURS)

    def test_a_bot_that_something_else_reads(self):
        self.refuse_reading = 9
        with mock.patch.object(telegram_own, 'TAKEN', 1):
            self.do(do='add', token=OURS)
            self.assertIn('Another program', self.until(lambda: self.app.telegram_own_view()['problem']))
        self.assertEqual(bot.own(self.app.config), {})

    def test_connected_again_right_after_disconnect_has_one_reader(self):
        self.connect()
        self.do(do='disconnect')
        self.news.clear()
        self.connect()
        self.until(lambda: len([t for t in threading.enumerate() if t.name == 'telegram']) == 1)

    def test_nobody_pressed_start(self):
        with mock.patch.object(telegram_own, 'WAIT', .2):
            self.do(do='add', token=OURS)
            self.until(lambda: self.app.telegram_own_view()['problem'])
        self.assertEqual((self.app.telegram_own_view()['waiting'], bot.own(self.app.config)), (None, {}))

    def test_the_messages_of_before_get_a_link_and_no_number_is_mixed_up(self):
        self.connect()
        self.until(lambda: self.through)
        old, = self.through
        self.assertEqual((old['action'], old['messageId']), ('edit', '40'))
        self.assertEqual({b['action']['type'] for block in old['presentation']['blocks'] for b in block['buttons']}, {'url'})
        self.assertEqual(self.message(), 'web-40')
        deliver.redraw(self.store, self.app.config, self.sid)  # its number is the other bot's: nothing here is changed
        self.assertEqual(self.sent('editMessageText'), [])
        with self.store.connect() as db:  # one whose outcome was unknown at the switch, found in OpenClaw's cache later
            db.execute("UPDATE deliveries SET status='uncertain',message_id=NULL,updated_at='2026-01-01T00:00:00+00:00'")
        with mock.patch.object(deliver, 'cached_card_ids', return_value=[44]):
            deliver.reconcile_uncertain(self.store, self.app.config)
        self.assertEqual(self.message(), 'web-44')

    def test_one_that_was_going_out_at_the_switch(self):
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='sending',message_id=NULL")
        self.connect()
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='sent',message_id='45'")
        self.until(lambda: self.through)
        self.assertEqual((self.through[0]['messageId'], self.message()), ('45', 'web-45'))

    def test_a_to_do_goes_there_with_its_buttons_and_a_tap_decides_while_openclaw_runs(self):
        self.connect()
        self.until(lambda: self.through)
        found = telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Call Sam', 'presentation': {'blocks': [{'type': 'buttons', 'buttons': [
            {'label': 'Mark done', 'action': {'type': 'callback', 'value': f'assistant:{self.sid}:complete'}}]}]}})
        self.assertEqual(len(self.through), 1)  # none through OpenClaw
        data = self.sent('sendMessage')[-1]['reply_markup']['inline_keyboard'][0][0]['callback_data']
        with self.store.connect() as db:
            db.execute('UPDATE deliveries SET message_id=?', (found['messageId'],))
        self.news.append({'update_id': 9, 'callback_query': {'id': '900', 'data': data, 'from': {'id': int(OWNER)}, 'message': {'message_id': int(found['messageId']), 'chat': {'id': int(OWNER)}}}})
        self.until(lambda: self.status() == 'completed')

    def status(self):
        """As kept, whether or not it is still in the list a page gets."""
        with self.store.connect() as db:
            return db.execute('SELECT status FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0]

    def ask(self):
        """A question after Ask for changes, in our own bot: its number."""
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET message_id='41'")
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('telegram-reply:77',?,'other','from the other bot','telegram','2026-01-01T00:00:00+00:00')", (self.sid,))
        self.app.action('request_feedback', {'suggestion_id': self.sid, 'request_id': '900', 'card_message_id': '41', 'managed_prompt': True})
        self.assertEqual(self.app.feedback_prompt_step(), 'sent')
        self.assertTrue(self.sent('sendMessage')[-1]['reply_markup']['force_reply'])
        return int(self.row()['feedback_prompt_message_id'])

    def feedback(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute("SELECT feedback FROM decisions WHERE id LIKE 'telegram-reply:67890:%'")]

    def reply(self, **message):
        prompt = self.ask()
        taps.handle(self.app, {'message': {'message_id': 77, 'date': 4102444800, 'from': {'id': int(OWNER)}, 'chat': {'id': int(OWNER)}, 'reply_to_message': {'message_id': prompt}, **message}})

    def test_an_answer_in_words(self):
        self.connect()
        self.reply(text='Shorter')  # also with a number that an answer in the other bot had
        self.assertEqual(self.feedback(), ['Shorter'])

    def test_an_answer_in_the_words_with_a_photo(self):
        self.connect()
        self.reply(photo=[{'file_id': 'p'}], caption='Like this one')
        self.assertEqual(self.feedback(), ['Like this one'])

    def test_a_photo_alone_is_no_answer(self):
        self.connect()
        with mock.patch.object(taps.telegram_chat, 'take') as chat:
            self.reply(photo=[{'file_id': 'p'}])
        self.assertEqual((self.feedback(), chat.call_count), ([], 1))

    def test_an_answer_by_voice(self):
        self.connect()
        heard = []
        with mock.patch.object(taps.voice_notes, 'way', return_value='openclaw'), \
                mock.patch.object(taps.voice_notes, 'transcribe', side_effect=lambda config, file, run, **more: heard.append((file, file.read_bytes())) or 'Make it warmer'):
            self.reply(voice={'file_id': 'v'})
            self.until(self.feedback)
        self.assertEqual((self.feedback(), heard[0][1]), (['Make it warmer'], b'made-up sound'))
        self.assertFalse(heard[0][0].exists())  # the sound is kept nowhere

    def test_a_voice_message_stays_here_when_voice_input_does(self):
        self.connect()
        with self.app.store.connect() as db:
            taps.voice_notes.voice_input.set_prefs(db, {'engine': 'local'}, False)
        with mock.patch.object(taps.voice_notes, 'way', return_value='openclaw'), mock.patch.object(taps.voice_notes, 'transcribe', return_value='Sent out') as out, \
                mock.patch.object(taps.voice_notes, 'here', return_value='Make it warmer'):
            self.reply(voice={'file_id': 'v'})
            self.until(self.feedback)
        self.assertEqual((self.feedback(), out.called), (['Make it warmer'], False))

    def test_a_voice_message_nobody_could_write_down(self):
        self.connect()
        with mock.patch.object(taps.voice_notes, 'way', return_value=None):
            self.reply(voice={'file_id': 'v'})
            self.until(lambda: 'type it' in self.sent('sendMessage')[-1]['text'])
        self.assertEqual(self.feedback(), [])

    def test_what_is_said_to_openclaws_bot_never_answers_a_question_here(self):
        self.connect()
        prompt = self.ask()
        result = self.app.action('feedback_reply', {'text': 'What is the weather?', 'message_id': str(prompt + 5), 'timestamp': 4102444800, 'reply_to_id': str(prompt)})
        self.assertFalse(result.get('handled'))
        self.assertEqual(self.feedback(), [])

    def test_a_long_text_goes_as_several_messages(self):
        self.connect()
        before = len(self.sent('sendMessage'))
        words = '\n'.join(f'Line {n} with some made-up words' for n in range(300)) + '\n```\n' + 'code line\n' * 300 + '```\nThe end'
        found = telegram.telegram_request(self.app.config, {'action': 'send', 'message': words, 'replyTo': '5', 'presentation': {'blocks': [{'type': 'buttons', 'buttons': [
            {'label': 'Do it', 'action': {'type': 'callback', 'value': 'assistant:aa:accept'}}]}]}})
        parts = self.sent('sendMessage')[before:]
        self.assertGreater(len(parts), 2)
        text = '\n'.join(bot.html.unescape(bot.re.sub('<[^>]+>', '', p['text'])) for p in parts)
        self.assertEqual([line for line in text.split('\n') if line], [line for line in words.split('\n') if line and '```' not in line])
        self.assertTrue(all(len(p['text']) <= bot.LIMIT and p['text'].count('<pre>') == p['text'].count('</pre>') for p in parts))
        self.assertEqual([bool(p['reply_markup']['inline_keyboard']) for p in parts], [False] * (len(parts) - 1) + [True])  # the last has the buttons
        self.assertEqual([p['disable_notification'] for p in parts], [False] + [True] * (len(parts) - 1))
        self.assertEqual(found['messageId'], str(40 + len(self.calls)))
        self.assertEqual(['reply_parameters' in p for p in parts], [True] + [False] * (len(parts) - 1))

    def test_a_long_text_that_broke_off_halfway_is_not_sent_again(self):
        self.connect()
        self.answers['sendMessage'] = [(200, {'result': {'message_id': 60}}), (400, {'description': 'Bad Request: made up'})]
        with self.assertRaises(ValueError) as unclear:
            telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Some words here\n' * 600})
        self.assertNotIsInstance(unclear.exception, telegram.DeliveryNotSent)

    def test_disconnect_forgets_the_token_and_openclaws_bot_is_used_again(self):
        self.connect()
        self.until(lambda: self.through)
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET message_id='50'")
        self.assertIsNone(self.do(do='disconnect')['name'])
        self.assertFalse(bot.own_file(self.app.config).exists())
        edit = self.until(lambda: self.sent('editMessageText'))[-1]  # its last word in our bot: links
        self.assertEqual(edit['message_id'], 50)
        self.assertTrue(all('url' in b for row in edit['reply_markup']['inline_keyboard'] for b in row))
        self.assertEqual(self.message(), 'web-50')
        telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Hello'})
        self.assertEqual(self.through[-1]['message'], 'Hello')
        self.until(lambda: not [t for t in threading.enumerate() if t.name == 'telegram'])  # nobody reads it any more

    def test_given_to_openclaw_later_it_is_no_longer_read(self):
        self.connect()
        self.settings.write_text(json.dumps({'channels': {'telegram': {'botToken': OURS}}}))
        self.app.stop.set()  # the reader connect() started ends first
        for reader in [t for t in threading.enumerate() if t.name == 'telegram']:
            reader.join(5)
        waits = []
        self.app.stop = mock.Mock(wait=mock.Mock(side_effect=lambda seconds: waits.append(seconds) or len(waits) > 2))
        with mock.patch.object(bot, 'call', side_effect=AssertionError('read')):
            taps.listen(self.app)
        self.assertEqual(waits[1:], [60, 60])

    def test_the_phone_shows_its_messages_as_our_own(self):
        self.connect()
        self.assertIn('larkspur to-dos', telegram_cache.bot_names(self.app.config))


if __name__ == '__main__':
    unittest.main()
