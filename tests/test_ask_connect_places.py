"""A question that waits for a source (machine/app/ask_connect.py), asked in Telegram, in Slack or in a call: one link or a button in the chat, and the
answer goes back to where it was asked, once. Made-up data; Telegram, the cloud, the model and the sign-in are stand-ins."""
import threading
import time
import unittest
from unittest import mock

from machine.app import ask_connect as ac, main_chat, telegram_chat
from machine.bot import jobs
from machine.delivery import telegram_bot
from machine.store import telegram_said
import test_codex_voice
import test_main_chat_slack
import test_main_chat_telegram
import test_main_chat_voice
from test_ask_connect_work import ADD, CAL, SIGNED_OUT

ASK = 'When do I see Robin?'
NEEDS = {'is': 'question', 'answer': 'I can check that if you connect your calendar.', 'connect': {'sources': ['Google Calendar']}}
FOUND = {'is': 'question', 'answer': 'Robin is on Tuesday at 10.'}


def load_tests(_loader, _tests, _pattern):
    return unittest.TestSuite(c(name) for c in (InTelegram, InSlack, InACall, OnTheirPlan) for name in c.__dict__ if name.startswith('test_'))


class Connects:
    def on(self):
        p = mock.patch.object(ac.ai_connections, 'available', lambda app: ADD)
        p.start()
        self.addCleanup(p.stop)
        self.app.config.update(ask_connect=True, dashboard_host='machine.example', accounts=[])
        self.app.store.accounts = []

    def connected(self, account=CAL, error=None):
        self.app.config['accounts'] = self.app.store.accounts = [dict(account)]
        self.app.store.commit_page(account['id'], {'mode': 'incremental'}, [])
        with self.app.store.connect() as db:
            db.execute('UPDATE checkpoints SET error=?', (error,))
        self.app.__dict__.pop('_parts_read', None)

    def goes_on(self):
        """The worker's round, and the answer it starts."""
        self.app.main_chat_connected()
        end = time.monotonic() + 10
        while self.app.__dict__.get('_main_chat_on') and time.monotonic() < end:
            time.sleep(.01)
        self.assertFalse(self.app.__dict__.get('_main_chat_on'))

    def states(self):
        with self.app.store.connect() as db:
            return [r[0] for r in db.execute("SELECT state FROM main_chat WHERE who='owner' ORDER BY id")]


class InTelegram(Connects, test_main_chat_telegram.InTelegram):
    def setUp(self):
        super().setUp()
        self.on()

    @staticmethod
    def buttons(message):
        return [(b['text'], b['url']) for row in (message.get('reply_markup') or {}).get('inline_keyboard') or () for b in row]

    def test_one_link_and_the_answer_comes_there_once(self):
        self.replies = [NEEDS]
        sent, = self.write({'text': ASK})
        self.assertEqual(sent['text'], 'I can check that if you connect your calendar.')
        self.assertEqual(self.buttons(sent), [('Connect Google Calendar', 'https://machine.example/#connect=calendar')])
        self.assertEqual(self.states(), ['needs'])
        before = len(self.sent('sendMessage'))
        self.goes_on()
        self.assertEqual(len(self.sent('sendMessage')), before)  # not there yet: nothing is said
        self.connected()
        self.replies = [FOUND]
        self.goes_on()
        self.goes_on()
        self.assertEqual([m['text'] for m in self.sent('sendMessage')[before:]], ['Robin is on Tuesday at 10.'])
        self.assertEqual(self.states(), [None])
        self.assertEqual(self.state(), None)  # the message stays known: a further answer can still go to it

    # ---- two threads at the same answer
    def key(self, words=None, state=None):
        """The one message's key, with these words owed to it. The bot's own reader keeps off it from here on: each test says who is there."""
        if words and not isinstance(telegram_chat.tell_owed, mock.Mock):
            self.enterContext(mock.patch.object(telegram_chat, 'tell_owed'))
        with self.store.connect() as db:
            key = db.execute('SELECT id FROM telegram_said').fetchone()[0]
            if words:
                telegram_said.answered(db, key, words, None, state)
        return key

    def state(self):
        with self.store.connect() as db:
            return db.execute('SELECT state FROM telegram_said').fetchone()[0]

    def both_read_first(self, key):
        """Two threads tell it, and neither goes on before both have read the row."""
        real, both, failed = telegram_said.to_tell, threading.Barrier(2, timeout=20), []

        def read(db, ident):
            row = real(db, ident)
            both.wait()
            return row

        def tell():
            try:
                telegram_chat.tell(self.app, key)
            except BaseException as error:  # noqa: BLE001 - told below
                failed.append(repr(error))
        with mock.patch.object(telegram_said, 'to_tell', read):
            threads = [threading.Thread(target=tell) for _ in range(2)]
            for t in threads:
                t.start()
            for t in threads:
                t.join(30)
        self.assertEqual(failed, [])

    def test_two_threads_that_both_read_it_as_owed_send_it_once(self):
        self.write({'text': ASK})
        for state, after in (('owed', None), ('cut', 'unsure')):
            key, before = self.key('Robin is on Tuesday at 10.', state), len(self.sent('sendMessage'))
            self.both_read_first(key)
            self.assertEqual((len(self.sent('sendMessage')) - before, self.state()), (1, after), state)

    def failing(self, error, then=lambda: None):
        """Telegram fails the first try like this; `then` happens while the next one is waited for."""
        real, tries, me, wait = telegram_bot.deliver, [], threading.current_thread(), self.app.stop.wait

        def deliver(config, args):
            tries.append(args['message'])
            if len(tries) == 1:
                raise error
            return real(config, args)
        stop = mock.Mock(wraps=self.app.stop)
        stop.wait.side_effect = lambda seconds: bool(then()) and False if threading.current_thread() is me else wait(seconds)
        return tries, mock.patch.object(telegram_bot, 'deliver', deliver), mock.patch.object(self.app, 'stop', stop)

    def test_another_thread_takes_it_while_the_next_try_waits(self):
        self.write({'text': ASK})
        key, before = self.key('Robin is on Tuesday at 10.', 'owed'), len(self.sent('sendMessage'))
        tries, deliver, stop = self.failing(ConnectionRefusedError(), lambda: telegram_chat.tell(self.app, key))
        with mock.patch.object(telegram_bot, 'not_sent', return_value=True), deliver, stop:
            telegram_chat.tell(self.app, key)
        self.assertEqual((len(tries), len(self.sent('sendMessage')) - before, self.state()), (2, 1, None))

    def test_a_stop_between_two_tries_still_owes_it_and_one_in_the_middle_of_a_send_says_so(self):
        self.write({'text': ASK})
        key, states = self.key('Robin is on Tuesday at 10.', 'owed'), []
        _, deliver, stop = self.failing(ConnectionRefusedError(), lambda: states.append(self.state()))
        with mock.patch.object(telegram_bot, 'not_sent', return_value=True), deliver, stop:
            telegram_chat.tell(self.app, key)
        self.assertEqual(states, ['owed'])  # a restart here sends it
        self.key('Robin is on Tuesday at 10.', 'sending')
        with self.store.connect() as db:
            telegram_said.sends_cut_off(db)
        before = len(self.sent('sendMessage'))
        telegram_chat.tell(self.app, key)
        telegram_chat.tell(self.app, key)
        said = [m['text'] for m in self.sent('sendMessage')[before:]]
        self.assertEqual(len(said), 1)
        self.assertIn('may not have reached you', said[0])

    def test_an_answer_waits_for_the_offer_that_is_on_its_way_and_replaces_one_that_never_went(self):
        self.replies = [NEEDS]
        self.write({'text': ASK})
        self.connected()
        self.key('I can check that if you connect your calendar.', 'sending')
        before = len(self.sent('sendMessage'))
        self.goes_on()
        self.assertEqual((self.states(), len(self.sent('sendMessage'))), (['needs'], before))
        self.key('I can check that if you connect your calendar.', 'owed')
        self.replies = [FOUND]
        self.goes_on()
        self.assertEqual([m['text'] for m in self.sent('sendMessage')[before:]], ['Robin is on Tuesday at 10.'])

    def test_a_restart_right_after_the_answer_was_kept_still_sends_it(self):
        self.replies = [NEEDS]
        self.write({'text': ASK})
        self.connected()
        self.replies, before = [FOUND], len(self.sent('sendMessage'))
        with mock.patch.object(telegram_chat, 'tell'):  # it stops before the send
            self.goes_on()
        self.assertEqual((self.states(), self.state()), ([None], 'owed'))
        telegram_chat.tell(self.app, self.key())
        self.goes_on()
        self.assertEqual([m['text'] for m in self.sent('sendMessage')[before:]], ['Robin is on Tuesday at 10.'])

    def test_an_answer_that_breaks_is_said_there_once(self):
        self.replies = [NEEDS]
        self.write({'text': ASK})
        self.connected()
        before = len(self.sent('sendMessage'))
        with mock.patch.object(main_chat, 'respond', side_effect=RuntimeError('made up')):
            self.goes_on()
        self.assertEqual([m['text'] for m in self.sent('sendMessage')[before:]], ['Something went wrong on your Machine. Try again.'])

    def test_an_answer_that_fails_is_said_there_too(self):
        self.replies = [NEEDS]
        self.write({'text': ASK})
        before = len(self.sent('sendMessage'))
        self.connected()
        with mock.patch.object(main_chat, 'respond', return_value={'problem': 'Your AI plan’s usage limit was reached.'}):
            self.goes_on()
        self.assertEqual([m['text'] for m in self.sent('sendMessage')[before:]], ['Your AI plan’s usage limit was reached.'])
        self.assertEqual(self.states(), [None])

    def test_two_choices_open_the_chat_and_signed_out_its_own_sign_in(self):
        self.replies = [{**NEEDS, 'connect': {'sources': ['calendar', 'outlook_calendar']}}]
        sent, = self.write({'text': ASK})
        self.assertEqual(self.buttons(sent), [('Open the chat', 'https://machine.example/#chat')])
        self.connected(error=SIGNED_OUT)
        self.replies = [NEEDS]
        sent, = self.write({'text': 'And Sam?'})
        (words, url), = self.buttons(sent)
        self.assertEqual(words, 'Sign in again')
        self.assertRegex(url, r'^https://machine\.example/#reconnect=[a-f0-9]{12}$')


class InSlack(Connects, test_main_chat_slack.InSlack):
    def setUp(self):
        super().setUp()
        self.on()

    def test_its_job_stays_open_and_the_answer_ends_it(self):
        self.replies = [NEEDS]
        self.send('j1', text=ASK)
        self.assertEqual(self.cloud.said('j1'), [('answer', 'here', 'I can check that if you connect your calendar.\nConnect Google Calendar: https://machine.example/assistant/#connect=calendar', False)])
        self.assertEqual((self.row('j1')['state'], self.states()), (jobs.NEEDS, ['needs']))
        self.send('j2', text='Did Kim answer?')  # it holds nothing else up
        self.assertEqual(self.cloud.last('j2')['text'], self.answer)
        self.connected()
        self.replies = [FOUND]
        self.goes_on()
        self.goes_on()
        self.tick(2)
        self.assertEqual(self.cloud.said('j1')[1:], [('answer', 'here', 'Robin is on Tuesday at 10.', True)])
        self.assertEqual(self.row('j1')['state'], jobs.DONE)

    def test_two_threads_that_both_read_the_job_as_waiting_answer_once(self):
        self.replies = [NEEDS]
        self.send('j1', text=ASK)
        real, both, failed = jobs.job, threading.Barrier(2, timeout=20), []

        def read(db, ident):
            row = real(db, ident)
            both.wait()
            return row

        def answer():
            try:
                self.app.bot_went_on('j1', 'Robin is on Tuesday at 10.', {})
            except BaseException as error:  # noqa: BLE001 - told below
                failed.append(repr(error))
        with mock.patch.object(jobs, 'job', read):
            threads = [threading.Thread(target=answer) for _ in range(2)]
            for t in threads:
                t.start()
            for t in threads:
                t.join(30)
        self.assertEqual(failed, [])
        self.tick(2)
        self.assertEqual(self.cloud.said('j1')[1:], [('answer', 'here', 'Robin is on Tuesday at 10.', True)])

    def test_one_asked_in_the_app_and_one_here_each_get_their_own_answer(self):
        self.replies = [NEEDS]
        self.app.main_chat_say({'text': 'When is the dentist?', 'id': 'message-app-1'})
        self.goes_on()
        self.replies = [{**NEEDS, 'connect': {'sources': ['Google Calendar'], 'asked': True}}]
        self.send('j1', text=ASK)
        self.assertEqual(self.states(), ['needs', 'needs'])
        self.connected()
        self.replies = [{'is': 'question', 'answer': 'The dentist is on Friday.'}, FOUND]
        self.goes_on()
        self.tick(2)
        self.assertEqual(self.cloud.said('j1')[1:], [('answer', 'here', 'Robin is on Tuesday at 10.', True)])
        self.assertEqual([s for s in self.said() if s[0] == 'machine'][-2:], [('machine', 'app', 'The dentist is on Friday.'), ('machine', 'slack', 'Robin is on Tuesday at 10.')])

    def test_the_account_it_waited_for_is_removed(self):
        self.connected(error=SIGNED_OUT)
        self.replies = [NEEDS]
        self.send('j1', text=ASK)
        self.assertEqual(self.states(), ['needs'])
        self.connected({**CAL, 'id': 'another'})
        self.goes_on()
        self.goes_on()
        self.tick(2)
        self.assertEqual(self.cloud.said('j1')[1:], [('answer', 'here', 'Google Calendar was disconnected. Ask again if you still want to know.', True)])
        self.assertEqual(self.row('j1')['state'], jobs.DONE)

    def test_past_its_time_the_answer_is_in_the_chat_only(self):
        self.replies = [NEEDS]
        self.send('j1', text=ASK)
        with self.store.connect() as db:
            db.execute("UPDATE bot_jobs SET expires_at='2020-01-01T00:00:00+00:00'")
        self.tick()
        self.connected()
        self.replies = [FOUND]
        self.goes_on()
        self.tick()
        self.assertEqual(len(self.cloud.said('j1')), 1)
        self.assertEqual(self.said()[-1], ('machine', 'slack', 'Robin is on Tuesday at 10.'))


class InACall(Connects, test_main_chat_voice.InChat):
    def setUp(self):
        super().setUp()
        self.on()

    def offer(self, **args):
        return self.app.talk_tool(None, 'offer_connect', args, ids=True, talk_id=self.talk)

    def test_the_button_is_in_the_chat_and_what_they_asked_goes_on(self):
        self.assertIn('offer_connect', [t['name'] for t in self.app.talk_main_tools()])
        self.begin()
        self.assertIn('error', self.offer(sources=['Google Calendar']))  # nothing was asked yet
        self.line('user', ASK, 0, 900, 0)
        self.assertEqual(self.offer(sources=['Google Calendar']), {'shown': ['Google Calendar']})
        self.offer(sources=['Google Calendar'])
        shown = [r['connect'] for r in self.lines() if r.get('connect')]
        self.assertEqual([[o['do'] for o in s['offers']] for s in shown], [['connect']])
        self.connected()
        self.app.main_chat_connected()
        self.assertEqual(self.states(), ['waits'])

    def test_one_that_works_is_looked_in(self):
        self.connected()
        self.begin()
        self.line('user', ASK, 0, 900, 0)
        self.assertIn('is connected and is read', self.offer(sources=['Google Calendar'])['error'])

    def test_off_there_is_no_such_tool(self):
        self.app.config['ask_connect'] = False
        self.assertNotIn('offer_connect', [t['name'] for t in self.app.talk_main_tools()])


class OnTheirPlan(Connects, test_codex_voice.InACall):
    """The voice of their ChatGPT plan, where Chat answers."""

    def setUp(self):
        super().setUp()
        self.on()

    def test_it_is_said_and_the_button_is_in_the_chat(self):
        self.begin()
        self.line('user', ASK, 0, 900, 0)
        self.assertEqual(self.turn(dict(NEEDS))['say'], NEEDS['answer'])
        self.assertIn('the button is in the chat on their screen', self.prompts[0])
        self.assertEqual([[o['source'] for o in r['connect']['offers']] for r in self.lines() if r.get('connect')], [['calendar']])
        self.assertEqual(self.states(), ['needs'])
        self.connected()
        self.app.main_chat_connected()
        self.assertEqual(self.states(), ['waits'])


if __name__ == '__main__':
    unittest.main()
