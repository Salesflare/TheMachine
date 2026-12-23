"""The owner's Telegram bot without OpenClaw: a stand-in for Telegram's API on this computer, made-up ids, token and to-do."""
import http.server
import json
import threading
import unittest
from unittest import mock

import test_ux as ux
from machine import main as machine_main
from machine.app import telegram_taps as taps
from machine.delivery import telegram, telegram_bot as bot

OWNER = '1000001'
TOKEN = '12345:made-up_token'


class Direct(unittest.TestCase):
    row = ux.UX.row
    decide = ux.UX.decide

    def setUp(self):
        ux.UX.setUp(self)
        self.calls, self.answers = [], {}
        case = self

        class Telegram(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                method = self.path.rsplit('/', 1)[1]
                params = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                case.calls.append((method, params))
                assert self.path == f'/bot{TOKEN}/{method}'
                queued = case.answers.get(method) or []
                code, body = queued.pop(0) if queued else (200, {'result': {'message_id': 70 + len(case.calls)}})
                data = json.dumps(body).encode()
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
        self.settings = self.root / 'openclaw.json'
        self.settings.write_text(json.dumps({'channels': {'telegram': {'botToken': TOKEN}}}))
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.stop = self.store, threading.Event()
        self.app.config = {'telegram_owner': OWNER, 'accounts': [], 'telegram_direct': True, 'openclaw_off': True, 'dashboard_host': 'machine.example',
                           'openclaw_config': str(self.settings), 'prompt_receipts': str(self.root / 'receipts'), 'openclaw_state': str(self.root / 'native.sqlite')}
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO deliveries(suggestion_id,status,message_id,updated_at) VALUES(?,'sent','40','2026-01-01T00:00:00+00:00')", (self.sid,))

    def tap(self, value, message=40, sender=OWNER, tap='900'):
        taps.handle(self.app, {'callback_query': {'id': tap, 'data': bot.mark(value), 'from': {'id': int(sender)}, 'message': {'message_id': message, 'chat': {'id': int(sender)}}}})

    def sent(self, method):
        return [params for name, params in self.calls if name == method]

    def values(self):
        rows = self.sent('editMessageReplyMarkup')[-1]['reply_markup']['inline_keyboard']
        return [bot.value_of(b['callback_data']) for row in rows for b in row if 'callback_data' in b]

    def test_only_with_the_flag_and_openclaw_off_and_a_token_it_can_read(self):
        self.assertTrue(bot.direct(self.app.config))
        for change in ({'telegram_direct': False}, {'openclaw_off': False}, {'telegram_owner': ''}):
            self.assertFalse(bot.direct({**self.app.config, **change}), change)
        for channel in ({'botToken': {'source': 'env', 'id': 'BOT'}}, {}, {'botToken': TOKEN, 'proxy': 'socks5://127.0.0.1:1'}):
            self.settings.write_text(json.dumps({'channels': {'telegram': channel}}))
            self.assertFalse(bot.direct(self.app.config), channel)

    def test_a_named_account_and_a_token_file(self):
        (self.root / 'token').write_text(TOKEN + '\n')
        self.settings.write_text(json.dumps({'channels': {'telegram': {'botToken': '1:other', 'accounts': {'mine': {'tokenFile': str(self.root / 'token')}}}}}))
        self.assertEqual(bot.token({**self.app.config, 'telegram_account': 'mine'}), TOKEN)

    def test_a_message_goes_out_with_its_words_and_buttons(self):
        found = telegram.telegram_request(self.app.config, {'action': 'send', 'message': '**Call \\*Sam\\* & Co**\n\n[Open](https://machine.example/?a=1&b=2)\n```\n<b> **x**\n```',
                                                            'silent': True, 'replyTo': '40', 'presentation': {'blocks': [{'type': 'buttons', 'buttons': [
                                                                {'label': 'Do it', 'action': {'type': 'callback', 'value': 'assistant:aa:accept'}}]}]}})
        (method, params), = self.calls
        self.assertEqual((method, found), ('sendMessage', {'messageId': '71'}))
        self.assertEqual(params['text'], '<b>Call *Sam* &amp; Co</b>\n\n<a href="https://machine.example/?a=1&amp;b=2">Open</a>\n<pre>&lt;b&gt; **x**</pre>')
        self.assertTrue(params['disable_notification'])
        self.assertEqual(params['reply_parameters']['message_id'], 40)
        self.assertEqual(bot.value_of(params['reply_markup']['inline_keyboard'][0][0]['callback_data']), 'assistant:aa:accept')

    def test_a_refusal_is_not_sent_and_an_unclear_answer_is_not_sent_again(self):
        args = {'action': 'send', 'message': 'Hello'}
        self.answers['sendMessage'] = [(429, {'description': 'Too Many Requests'}), (502, {})]
        with self.assertRaises(telegram.DeliveryNotSent):
            telegram.telegram_request(self.app.config, args)
        with self.assertRaises(ValueError) as unclear:
            telegram.telegram_request(self.app.config, args)
        self.assertNotIsInstance(unclear.exception, telegram.DeliveryNotSent)
        self.assertNotIn(TOKEN, str(unclear.exception))
        with mock.patch.object(bot, 'API', 'http://127.0.0.1:1'), self.assertRaises(telegram.DeliveryNotSent):
            telegram.telegram_request(self.app.config, args)

    def test_an_edit_that_changes_nothing_counts_and_marks_it_refuses_go_as_words(self):
        self.answers['editMessageText'] = [(400, {'description': 'Bad Request: message is not modified'})]
        self.assertEqual(telegram.telegram_request(self.app.config, {'action': 'edit', 'messageId': '40', 'message': 'Hello'}), {'messageId': '40'})
        self.answers['sendMessage'] = [(400, {'description': "Bad Request: can't parse entities"})]
        telegram.telegram_request(self.app.config, {'action': 'send', 'message': '**Hello**'})
        self.assertEqual(self.sent('sendMessage')[-1]['text'], 'Hello')

    def test_a_long_message_is_cut_to_what_telegram_takes(self):
        self.assertLessEqual(len(bot.plain(bot.fitting('A line of words\n' * 600))), bot.LIMIT)

    def test_the_value_of_a_button_is_the_one_openclaw_writes(self):
        self.assertEqual(bot.value_of('assistant:aa:accept'), 'assistant:aa:accept')
        self.assertIsNone(bot.value_of('tgcb1:00000:assistant:aa:accept'))
        self.assertIsNone(bot.value_of('other:thing'))

    def test_a_tap_decides_once_and_the_buttons_follow(self):
        self.tap(f'assistant:{self.sid}:complete')
        self.assertEqual(self.row()['status'], 'completed')
        self.assertIn(f'assistant:{self.sid}:undo', self.values())
        self.tap(f'assistant:{self.sid}:complete')  # Telegram gives it again after a restart
        self.assertEqual(self.row()['status'], 'completed')
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE id='telegram:900'").fetchone()[0], 1)

    def test_nobody_else_and_no_other_message_decides(self):
        self.tap(f'assistant:{self.sid}:complete', sender='1000002')
        self.assertEqual(self.calls, [])
        self.tap(f'assistant:{self.sid}:complete', message=41)
        self.assertEqual(self.row()['status'], 'pending')
        self.assertIn('not the current recorded delivery', self.sent('sendMessage')[-1]['text'])

    def test_snooze_and_not_needed_ask_first(self):
        self.tap(f'assistant:{self.sid}:snooze')
        self.assertIn(f'assistant:{self.sid}:snooze_2h', self.values())
        self.tap(f'assistant:{self.sid}:reject', tap='901')
        self.assertIn(f'assistant:{self.sid}:dismiss_irrelevant', self.values())
        self.assertEqual(self.row()['status'], 'pending')
        self.tap(f'assistant:{self.sid}:dismiss_irrelevant', tap='902')
        self.assertEqual(self.row()['status'], 'rejected')

    def test_ask_for_changes_asks_and_the_reply_counts(self):
        self.app.action('request_feedback', {'suggestion_id': self.sid, 'request_id': '900', 'card_message_id': '40', 'managed_prompt': True})
        self.assertEqual(self.app.feedback_prompt_step(), 'sent')
        asked = self.sent('sendMessage')[-1]
        self.assertTrue(asked['reply_markup']['force_reply'])
        prompt = int(self.row()['feedback_prompt_message_id'])
        said = {'message_id': prompt + 1, 'text': 'Make it shorter', 'date': 4102444800, 'from': {'id': int(OWNER)}, 'chat': {'id': int(OWNER)}}
        taps.handle(self.app, {'message': said})  # not a reply to it
        self.assertIn('dashboard', self.sent('sendMessage')[-1]['text'])
        taps.handle(self.app, {'message': {**said, 'message_id': prompt + 2, 'reply_to_message': {'message_id': prompt}}})
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT choice,feedback FROM decisions WHERE id LIKE 'telegram-reply:%'").fetchall()[0][:], ('other', 'Make it shorter'))

    def test_confirm_goes_out_only_for_a_draft_the_message_shows_whole(self):
        draft = {'kind': 'email', 'revision': 'a' * 12, 'label': 'Send', 'body': 'Friday works.', 'to': ['sam@example.com'], 'subject': 'Friday'}
        item = {'id': self.sid, 'status': 'prepared', 'title': 'Reply', 'body': 'A draft.', 'next_actions': [draft]}
        tap = taps.Tap(self.app, {'id': '900', 'data': '', 'message': {'message_id': 40}})
        with mock.patch.object(self.store, 'confirm_action', return_value={}) as confirm, mock.patch.object(self.app, 'wake_approved_reply', create=True):
            with mock.patch.object(taps, 'card_draft', return_value={'action': draft, 'full': False}):
                tap.send(item, 'confirm', 'a' * 12)
            confirm.assert_not_called()  # only part of it was shown: the whole of it is read on the dashboard first
            self.assertIn('#send=', self.sent('editMessageReplyMarkup')[-1]['reply_markup']['inline_keyboard'][0][0]['url'])
            with mock.patch.object(taps, 'card_draft', return_value={'action': draft, 'full': True}):
                tap.send(item, 'confirm', 'a' * 12)
        self.assertEqual(confirm.call_args.args[:4], (self.sid, 'a' * 12, 'telegram:900', 'telegram'))

    def test_confirm_of_a_draft_that_changed_sends_nothing(self):
        with mock.patch.object(self.store, 'confirm_action') as confirm:
            self.tap(f'assistant:{self.sid}:confirm_{"a" * 12}')
        confirm.assert_not_called()
        self.assertIn('nothing was sent', self.sent('sendMessage')[-1]['text'])

    def test_the_reader_goes_on_after_an_update_that_failed(self):
        self.answers['getUpdates'] = [(200, {'result': [{'update_id': 5}, {'update_id': 6}]}), (200, {'result': []})]
        seen = []

        def handle(app, update):
            seen.append(update['update_id'])
            if update['update_id'] == 5:
                raise ValueError('made up')
            app.stop.set()
        with mock.patch.object(taps, 'handle', handle), self.assertLogs('personal-assistant', 'ERROR'):
            taps.listen(self.app)
        self.assertEqual(seen, [5, 6])


if __name__ == '__main__':
    unittest.main()
