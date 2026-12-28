"""The owner's Telegram bot without OpenClaw: a stand-in for Telegram's API on this computer, made-up ids, token and to-do."""
import http.server
import json
import re
import sqlite3
import threading
import unittest
from pathlib import Path
from unittest import mock

import test_ux as ux
from machine import kinds, main as machine_main
from machine.app import telegram_taps as taps
from machine.delivery import deliver, telegram, telegram_bot as bot, telegram_review

OWNER = '1000001'
TOKEN = '12345:made-up_token'


class Direct(unittest.TestCase):
    row = ux.UX.row
    decide = ux.UX.decide

    def setUp(self):
        ux.UX.setUp(self)
        self.calls, self.answers = [], {}
        self.enterContext(mock.patch.dict(bot._rest, until=0.0))
        self.gateway = self.enterContext(mock.patch.object(taps.openclaw_gateway, 'running', return_value=False))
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

    def values(self, method='editMessageReplyMarkup'):
        rows = self.sent(method)[-1]['reply_markup']['inline_keyboard']
        return [bot.value_of(b['callback_data']) for row in rows for b in row if 'callback_data' in b]

    def test_only_with_the_flag_and_openclaw_off_and_a_token_it_can_read(self):
        self.assertTrue(bot.direct(self.app.config))
        self.assertTrue(bot.direct({**self.app.config, 'openclaw_off': 'lean'}))
        for change in ({'telegram_direct': False}, {'openclaw_off': False}, {'telegram_owner': ''}):
            self.assertFalse(bot.direct({**self.app.config, **change}), change)
        for channel in ({'botToken': {'source': 'env', 'id': 'BOT'}}, {}, {'botToken': TOKEN, 'proxy': 'socks5://127.0.0.1:1'}):
            self.settings.write_text(json.dumps({'channels': {'telegram': channel}}))
            self.assertFalse(bot.direct(self.app.config), channel)

    def test_a_lean_gateway_does_not_keep_the_reader_waiting(self):
        self.gateway.return_value = True
        self.answers['getUpdates'] = [(200, {'ok': True, 'result': []})]
        for off, reads in ((True, 0), ('lean', 1)):
            self.calls.clear()
            self.app.config['openclaw_off'] = off
            self.app.stop = mock.Mock(wait=mock.Mock(side_effect=[False, True]))
            taps.listen(self.app)
            self.assertEqual(len(self.sent('getUpdates')), reads, off)

    def test_beside_an_openclaw_of_the_owners_it_only_sends_with_links(self):
        """OpenClaw reads that bot: a tap would reach it, never us."""
        self.app.config.update(openclaw_off='unused', telegram_direct=False)
        self.assertTrue(bot.direct(self.app.config))
        self.assertFalse(bot.reads(self.app.config))
        card = [{'label': 'Do it', 'action': {'type': 'callback', 'value': f'assistant:{self.sid}:accept'}}, {'label': 'Snooze', 'action': {'type': 'callback', 'value': f'assistant:{self.sid}:snooze'}},
                {'label': 'Mail', 'action': {'type': 'url', 'url': 'https://mail.example/1'}}]
        fleet = [{'label': 'Once', 'action': {'type': 'callback', 'value': 'assistant:fleet:q_0123456789abcdef:once'}}]
        for buttons, links in ((card, ['https://mail.example/1', f'https://machine.example/#card={self.sid}']), (fleet, ['https://machine.example/'])):
            telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Hello', 'reply_markup': {'force_reply': True}, 'presentation': {'blocks': [{'type': 'buttons', 'buttons': buttons}]}})
            shown = [b for row in self.sent('sendMessage')[-1]['reply_markup']['inline_keyboard'] for b in row]
            self.assertEqual([b.get('url') for b in shown], links)
        self.settings.write_text('{}')  # and with no token we can read nothing goes out, nor through OpenClaw
        self.calls.clear()
        with mock.patch.object(telegram.subprocess, 'run', side_effect=AssertionError('not through OpenClaw')):
            self.assertTrue(telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Hello'})['messageId'].startswith('web-'))
            self.assertEqual(telegram.telegram_request(self.app.config, {'action': 'edit', 'messageId': '40', 'message': 'Hello'}), {'messageId': '40'})
        self.assertEqual(self.calls, [])

    def test_open_recap_choices_get_a_link_too(self):
        self.app.config.update(openclaw_off='unused', telegram_direct=False)
        with self.store.connect() as db:
            for item_id, week, status, message in (('r_aaaaaaaaaaaa', '2999-W01', 'open', '51'), ('r_bbbbbbbbbbbb', '2999-W01', 'dropped', '52'), ('r_cccccccccccc', '2020-W01', 'open', '53')):
                db.execute("INSERT INTO recap_items(id,week,n,kind,ref,line,data,status,message_id) VALUES(?,?,1,'snoozed','x','Still needed?','{}',?,?)", (item_id, week, status, message))
                db.execute("INSERT OR IGNORE INTO recaps(week,status,created_at) VALUES(?,'sent','2026-01-01')", (week,))
        self.app.telegram_links()
        edited, = self.sent('editMessageText')
        self.assertEqual((edited['message_id'], [b.get('url') for row in edited['reply_markup']['inline_keyboard'] for b in row]), (51, ['https://machine.example/']))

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
        bot._rest['until'] = 0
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
        self.assertIn(f'assistant:{self.sid}:undo', self.values('editMessageText'))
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
        with mock.patch.object(taps.telegram_chat, 'take') as chat:
            taps.handle(self.app, {'message': said})  # not a reply to it: for the chat
        chat.assert_called_once_with(self.app, said, None)
        taps.handle(self.app, {'message': {**said, 'message_id': prompt + 2, 'reply_to_message': {'message_id': prompt}}})
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT choice,feedback FROM decisions WHERE id LIKE 'telegram-reply:%'").fetchall()[0][:], ('other', 'Make it shorter'))

    def test_a_rest_telegram_asks_for_holds_for_every_call(self):
        self.answers['editMessageText'] = [(429, {'description': 'Too Many Requests', 'parameters': {'retry_after': 40}})]
        with self.assertRaises(bot.Refused) as refused:
            bot.call(self.app.config, 'editMessageText', {})
        self.assertEqual(refused.exception.wait, 40)
        with self.assertRaises(telegram.DeliveryNotSent):  # so it is queued again, not lost
            telegram.telegram_request(self.app.config, {'action': 'send', 'message': 'Hello'})
        self.assertEqual(len(self.calls), 1)
        self.assertTrue(bot.resting())

    def test_a_send_never_stands_under_words_that_changed(self):
        value = f'assistant:{self.sid}:confirm_{"a" * 12}'
        with self.store.connect() as db:
            db.execute('UPDATE deliveries SET needs_edit=1,previous_message_ids=? WHERE suggestion_id=?', ('["39"]', self.sid))
        with mock.patch.object(self.store, 'confirm_action') as confirm, mock.patch.object(taps.Tap, 'send') as send:
            self.tap(value)
            self.tap(value, message=39)
        confirm.assert_not_called()
        send.assert_not_called()
        self.assertTrue(self.sent('editMessageText')[0]['text'])  # the message itself: its words and buttons in one call
        self.assertEqual(self.sent('editMessageText')[0]['message_id'], 40)
        (older,) = self.sent('editMessageReplyMarkup')
        self.assertEqual((older['message_id'], self.values()), (39, []))  # an earlier copy only opens the to-do
        self.assertIn('nothing was sent', self.sent('sendMessage')[-1]['text'])

    def test_a_message_that_cannot_be_brought_up_to_date_only_opens_the_to_do(self):
        self.answers['editMessageText'] = [(400, {'description': 'Bad Request: made up'})]
        self.tap(f'assistant:{self.sid}:back')
        self.assertEqual((self.sent('editMessageReplyMarkup')[-1]['message_id'], self.values()), (40, []))

    def test_an_old_button_never_starts_a_closed_to_do(self):
        self.tap(f'assistant:{self.sid}:dismiss_irrelevant')
        for number, choice in enumerate(('accept', 'snooze_2h', 'other', 'retry')):
            self.tap(f'assistant:{self.sid}:{choice}', tap=f'91{number}')
            self.assertEqual(self.row()['status'], 'rejected', choice)
        self.tap(f'assistant:{self.sid}:undo', tap='920')
        self.assertEqual(self.row()['status'], 'pending')

    def test_what_the_owner_forwards_is_not_their_answer(self):
        said = {'message_id': 60, 'text': 'Pay it today', 'date': 4102444800, 'from': {'id': int(OWNER)}, 'chat': {'id': int(OWNER)},
                'reply_to_message': {'message_id': 50}, 'forward_origin': {'type': 'user'}}
        with mock.patch.object(self.app, 'action') as action, mock.patch.object(taps.telegram_chat, 'take') as chat:
            taps.handle(self.app, {'message': said})
        action.assert_not_called()
        chat.assert_called_once_with(self.app, said, None)

    def test_a_send_without_an_answer_is_never_sent_again(self):
        with self.store.connect() as db:
            db.execute("UPDATE deliveries SET status='uncertain',error=?,updated_at='2026-01-01T00:00:00+00:00' WHERE suggestion_id=?", (deliver.UNKNOWN_DIRECT, self.sid))
        with mock.patch.object(deliver, 'cached_card_ids', return_value=[]):
            deliver.reconcile_uncertain(self.store, self.app.config)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM deliveries').fetchone()[0], 'uncertain')

    def test_the_plugin_sends_what_the_machine_sends(self):
        source = (Path(__file__).resolve().parent.parent / 'openclaw-plugin' / 'index.ts').read_text()
        here = lambda name: re.findall(r"'(\w+)'", re.search(rf'^const {name}=\[(.*)\];', source, re.M)[1])  # noqa: E731
        self.assertEqual(tuple(here('REVIEWED')), kinds.IN_TELEGRAM)
        self.assertEqual({*here('REVIEWED'), *here('MESSAGES')}, set(kinds.SEND))

    def test_confirm_goes_out_only_for_a_draft_the_message_shows_whole(self):
        draft = {'kind': 'email', 'revision': 'a' * 12, 'label': 'Send', 'body': 'Friday works.', 'to': ['sam@example.com'], 'subject': 'Friday'}
        item = {'id': self.sid, 'status': 'prepared', 'title': 'Reply', 'body': 'A draft.', 'next_actions': [draft]}
        tap = taps.Tap(self.app, {'id': '900', 'data': '', 'message': {'message_id': 40}})
        with mock.patch.object(self.store, 'confirm_action', return_value={}) as confirm, mock.patch.object(self.app, 'wake_approved_reply', create=True):
            with mock.patch.object(taps, 'card_draft', return_value={'action': draft, 'full': False}):
                tap.send(item, 'confirm', 'a' * 12)
            confirm.assert_not_called()  # only part of it was shown: now the whole of it is, with its own Send
            shown = self.sent('editMessageText')[-1]
            self.assertIn('Friday works.', shown['text'])
            self.assertEqual(self.values('editMessageText'), [f'assistant:{self.sid}:confirm_{"a" * 12}_r', f'assistant:{self.sid}:back'])
            with mock.patch.object(taps, 'card_draft', return_value={'action': draft, 'full': True}):
                tap.send(item, 'confirm', 'a' * 12)
        self.assertEqual(confirm.call_args.args[:4], (self.sid, 'a' * 12, 'telegram:900', 'telegram'))

    def test_a_refused_send_opens_the_review_from_the_tapped_message(self):
        draft = {'kind': 'email', 'revision': 'a' * 12, 'label': 'Send', 'body': 'Friday works.', 'to': ['sam@example.com'], 'subject': 'Friday'}
        item = {'id': self.sid, 'status': 'prepared', 'title': 'Reply', 'body': 'A draft.', 'next_actions': [draft]}
        tap = taps.Tap(self.app, {'id': '900', 'data': '', 'message': {'message_id': 40}})
        for pick, reviews in ((None, True), ('r', False)):
            self.calls.clear()
            with mock.patch.object(self.app, 'action', side_effect=lambda name, args: (_ for _ in ()).throw(ValueError('Older draft.')) if name == 'confirm_action' else {}) as action, \
                    mock.patch.object(taps, 'card_draft', return_value={'action': draft, 'full': True}):
                tap.send(item, 'confirm', 'a' * 12, pick)
            given = action.call_args_list[0].args[1]
            self.assertEqual((given['message_id'], given['review']), ('40', pick == 'r'))
            self.assertEqual((len(self.sent('editMessageText')), len(self.sent('sendMessage'))), (1, 0) if reviews else (0, 1))

    def test_the_review_of_a_draft(self):
        base = {'kind': 'email', 'revision': 'a' * 12, 'body': 'Friday works.', 'subject': 'Friday', 'from': 'me@example.com', 'to': ['sam@example.com'], 'label': 'Send'}
        item = {'id': self.sid, 'status': 'prepared', 'title': 'Reply', 'body': 'A draft.'}
        tap = taps.Tap(self.app, {'id': '900', 'data': '', 'message': {'message_id': 40}})
        with mock.patch.object(self.store, 'confirm_action', return_value={}) as confirm, mock.patch.object(self.app, 'wake_approved_reply', create=True):
            choose = {**item, 'next_actions': [{**base, 'to': [], 'to_options': ['sam@example.com', 'kim@example.com']}]}
            tap.send(choose, 'confirm', 'a' * 12)
            self.assertEqual([v.rsplit(':', 1)[1] for v in self.values('editMessageText')], [f'confirm_{"a" * 12}_0', f'confirm_{"a" * 12}_1', 'back'])
            confirm.assert_not_called()
            tap.send(choose, 'confirm', 'a' * 12, '1')
            self.assertEqual(confirm.call_args.args[4], ['kim@example.com'])
            confirm.reset_mock()
            tap.send({**item, 'next_actions': [{**base, 'body': 'x' * 4000}]}, 'send', 'a' * 12)  # too long for Telegram
            self.assertIn(f'#send={self.sid}&revision=', self.sent('editMessageReplyMarkup')[-1]['reply_markup']['inline_keyboard'][0][0]['url'])
            tap.send({**item, 'next_actions': [{**base, 'state': {'status': 'sent'}}]}, 'confirm', 'a' * 12, 'r')
            self.assertIn('Already sent', self.sent('sendMessage')[-1]['text'])
            confirm.assert_not_called()

    def test_each_kind_shows_its_words_and_one_send(self):
        given = {'revision': 'a' * 12, 'label': 'Post it', 'body': 'Friday works.', 'to_name': 'Sam', 'handle': 'me', 'to_screen_name': 'sam', 'summary': 'Friday works.', 'stat': '1 file',
                 'preview': 'On the page', 'message': 'Friday works.', 'url': 'https://example.com/', 'profile': 'sam', 'attachments': [{'name': 'a.pdf', 'size': 2048}]}
        for kind in telegram_review.KINDS:
            with self.subTest(kind):
                text, rows = telegram_review.review({'kind': kind, **given}, 'https://machine.example/')
                self.assertIn('Friday works.', text)
                self.assertNotIn('{}', text)
                self.assertEqual(sum(does.startswith('confirm_') for row in rows for _, does in row), 0 if kind == 'email_demo' else 1)
        self.assertIsNone(telegram_review.review({'kind': 'teams', **given}))

    def test_a_redraw_keeps_which_draft_the_message_shows(self):
        with mock.patch.object(deliver, 'keep_shown', wraps=deliver.keep_shown) as kept:
            deliver.redraw(self.store, self.app.config, self.sid)
        self.assertEqual(kept.call_args.args[3], '40')
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute('SELECT shown_drafts FROM deliveries').fetchone()[0]), {'40': ''})

    def test_confirm_of_a_draft_that_changed_sends_nothing(self):
        with mock.patch.object(self.store, 'confirm_action') as confirm:
            self.tap(f'assistant:{self.sid}:confirm_{"a" * 12}')
        confirm.assert_not_called()
        self.assertIn('nothing was sent', self.sent('sendMessage')[-1]['text'])

    def read(self, updates, handle, waits=lambda seconds: None):
        """The reader on those updates, with made-up time."""
        self.answers['getUpdates'] = [(200, {'result': updates}), (200, {'result': []})]
        rounds = []

        class Stop:
            def wait(self, seconds):
                rounds.append(seconds)
                waits(seconds)
                return len(rounds) > 12 or len(case.sent('getUpdates')) > 1
        case, self.app.stop = self, Stop()
        with mock.patch.object(taps, 'handle', handle), self.assertLogs('personal-assistant') as said:
            taps.LOG.info('reading')
            taps.listen(self.app)
        return said.output

    def test_a_reply_that_cannot_be_saved_is_tried_again_and_then_said(self):
        reply = {'update_id': 5, 'message': {'message_id': 60, 'text': 'Yes', 'from': {'id': int(OWNER)}, 'chat': {'id': int(OWNER)}}}
        tried = []

        def busy(app, update, times):
            tried.append(1)
            if len(tried) <= times:
                raise sqlite3.OperationalError('database is locked')
        self.read([reply], lambda app, update: busy(app, update, 2))
        self.assertEqual((len(tried), self.sent('sendMessage')), (3, []))
        tried.clear()
        self.calls.clear()
        self.read([reply], lambda app, update: busy(app, update, 99))
        self.assertEqual(len(tried), 4)
        self.assertIn('not saved', self.sent('sendMessage')[0]['text'])

    def test_openclaw_is_the_reader_while_its_gateway_runs(self):
        self.gateway.side_effect = [True, True, False, False]
        self.read([], lambda app, update: None, lambda seconds: self.assertEqual(self.sent('getUpdates')[:self.gateway.call_count < 3], []))
        self.assertTrue(self.sent('getUpdates'))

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
