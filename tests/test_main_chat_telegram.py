"""Chat and the Telegram bot as one conversation (`main_chat`): made-up words, a stand-in for Telegram and for the model."""
import datetime as dt
import json
import time
import unittest
from unittest import mock

from machine import chat, turn_steps
from machine.app import telegram_chat
from machine.delivery import deliver
from machine.store import main_chat as lines
import test_main_chat
import test_telegram_chat


def load_tests(_loader, _tests, _pattern):
    """Only what is new here: the classes this one builds on run in their own files."""
    return unittest.TestSuite(InTelegram(name) for name in InTelegram.__dict__ if name.startswith('test_'))


class InTelegram(test_telegram_chat.Chat):
    act, view, rows, ready = (getattr(test_main_chat.MainChat, k) for k in ('act', 'view', 'rows', 'ready'))
    ago = staticmethod(test_main_chat.MainChat.ago)

    def setUp(self):
        super().setUp()
        self.app.config['main_chat'] = True

    def model(self, _config, prompt):
        if 'asking you on' not in prompt:
            return '{}'
        self.prompts.append(prompt)
        return json.dumps(self.replies.pop(0) if self.replies else {'is': 'question', 'answer': 'Nothing today.'})

    def in_app(self, text, *replies):
        self.replies, self.number = list(replies), self.number + 1
        self.act('main_chat_say', id=f'message-{self.number}', text=text)
        end = time.monotonic() + 10
        while self.app.__dict__.get('_main_chat_on') and time.monotonic() < end:
            time.sleep(.01)
        return self.view()

    def said(self):
        return [(r['who'], r['via'], r['text']) for r in self.view()['lines']]

    def test_said_in_one_place_and_gone_on_from_in_the_other(self):
        before = len(self.sent('sendMessage'))
        self.in_app('When is the offsite?', {'is': 'question', 'answer': 'On the made-up Thursday.'})
        self.replies = [{'is': 'question', 'answer': 'At ten.'}]
        self.assertEqual([m['text'] for m in self.write({'text': 'what time?'})], ['At ten.'])
        self.assertIn('When is the offsite? (you answered: ', self.prompts[-1])
        self.in_app('And where?', {'is': 'question', 'answer': 'In the hall.'})
        self.assertIn('what time? (you answered: ', self.prompts[-1])
        self.assertEqual(self.said(), [('owner', 'app', 'When is the offsite?'), ('machine', 'app', 'On the made-up Thursday.'), ('owner', 'telegram', 'what time?'),
                                       ('machine', 'telegram', 'At ten.'), ('owner', 'app', 'And where?'), ('machine', 'app', 'In the hall.')])
        self.assertEqual(len(self.sent('sendMessage')) - before, 1)  # what was asked in the app is answered there

    def test_what_a_further_look_adds_is_a_second_message(self):
        def ask(question, **more):
            turn_steps.telling()('Kim said March.', True)
            return {'answer': 'Kim said March.\n\nI looked further: Lee was against it.', 'sources': [{'type': 'message', 'id': 1}]}
        self.app.ask_tool = ask
        self.replies = [{'is': 'question', 'calls': [{'tool': 'ask', 'args': {'question': 'Who was against it?'}}]}]
        self.assertEqual([m['text'] for m in self.write({'text': 'Who was against it?'}, answers=2)], ['Kim said March.\n\nI’m looking a bit further.', 'I looked further: Lee was against it.'])
        self.assertEqual(self.said()[-1], ('machine', 'telegram', 'Kim said March.\n\nI looked further: Lee was against it.'))  # one line in the app

    def test_the_words_are_kept_in_one_place(self):
        self.write({'text': 'what is on today'})
        self.assertEqual([(a, b) for a, b, _ in self.kept()], [('', '')])
        self.assertEqual(self.said()[-1], ('machine', 'telegram', 'Nothing today.'))
        self.act('main_chat_clear')
        self.assertEqual(self.said(), [])
        self.write({'text': 'and tomorrow'})
        self.assertNotIn('what is on today', self.prompts[-1])

    def test_a_new_start_forgets_nothing_you_can_read(self):
        self.write({'text': 'what is on today'})
        self.write({'text': '/new'})
        self.write({'text': 'and tomorrow'})
        self.assertNotIn('what is on today', self.prompts[-1])
        self.assertEqual([t for _, _, t in self.said()], ['what is on today', 'Nothing today.', 'and tomorrow', 'Nothing today.'])

    def test_a_change_made_there_has_its_undo_in_the_app(self):
        self.replies = [{'is': 'question', 'calls': [{'tool': 'snooze_todo', 'args': {'id': self.sid, 'option': 'tomorrow'}}]}, {'answer': 'It is back tomorrow.'}]
        self.assertEqual([m['text'] for m in self.write({'text': 'Snooze the offsite one until tomorrow'})], ['It is back tomorrow.'])
        event = self.view()['lines'][1]
        self.assertEqual((event['who'], event['via'], event['undo']), ('event', 'telegram', True))
        self.act('main_chat_undo', id=event['id'])
        self.assertEqual(self.rows('SELECT status FROM suggestions WHERE id=?', self.sid), [('pending',)])

    def test_work_from_there_comes_back_in_both(self):
        self.replies = [{'is': 'work'}]
        self.assertEqual([m['text'] for m in self.write({'text': 'Find a room for ten'})], ['On it'])
        shown = self.view()
        sid = shown['working']['todo']
        self.assertEqual(self.kept()[0], ('', '', sid))  # what comes of it still goes to Telegram (telegram_said.asked_for)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',body='Found: the made-up hall' WHERE id=?", (sid,))
            db.execute("UPDATE preparations SET status='done' WHERE suggestion_id=?", (sid,))
        self.assertEqual(self.said()[-1], ('machine', 'telegram', 'Found: the made-up hall'))
        self.replies = [{'is': 'more', 'note': 'Now for twelve'}]
        self.write({'text': 'Take one for twelve, Robin joins too'})
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='done' WHERE suggestion_id=?", (sid,))
        self.view()
        with self.store.connect() as db:
            said = json.dumps(self.app.card_chat_service(db, sid)[0])
        self.assertIn('Now for twelve, as you asked in Chat', said)
        self.assertNotIn('Robin joins', said)

    def test_what_was_asked_for_there_is_told_there_and_not_by_a_push_too(self):
        for on, pushes in ((True, 0), (False, 1)):
            self.app.config['main_chat'] = on
            self.replies = [{'is': 'work'}]
            self.write({'text': f'Find a room for ten {on}'})
            sid = self.kept()[-1][2]
            with self.store.connect() as db:
                db.execute("UPDATE suggestions SET status='prepared',body='Found: the made-up hall' WHERE id=?", (sid,))
                db.execute('DELETE FROM deliveries')
                db.execute("INSERT INTO deliveries(suggestion_id,status,reminder,previous_message_ids,updated_at) VALUES(?,'queued',1,'[]',?)", (sid, deliver.now()))
            before = len(self.sent('sendMessage'))
            with mock.patch.object(deliver.notify, 'allowed', return_value=True), mock.patch.object(deliver.notify, 'calm_reason', return_value=None), \
                    mock.patch.object(deliver.notify, 'active', return_value=False), mock.patch.object(deliver, 'push_notify') as push:
                deliver.deliver_one(self.store, self.app.config)
            self.assertEqual((len(self.sent('sendMessage')) - before, push.call_count), (1, pushes))

    def test_a_forwarded_message_and_what_goes_wrong_are_lines_too(self):
        self.write({'text': 'Dinner moved to eight', 'forward_origin': {'type': 'hidden_user', 'sender_user_name': 'Kim'}})
        self.app.ask_model = lambda *_: 1 / 0
        self.write({'text': 'so when is it'})
        told = self.said()
        self.assertEqual([w for w, _, _ in told], ['owner', 'machine', 'owner', 'machine'])
        self.assertIn('What should I do with it?', told[1][2])

    def yes(self, *, there, on_screen):
        """Why a yes said in Telegram may not send the draft the conversation was about in the app."""
        self.ready()
        with self.store.connect() as db:
            db.execute('DELETE FROM deliveries WHERE suggestion_id=?', (self.sid,))
            db.execute("INSERT INTO deliveries(suggestion_id,status,message_id,previous_message_ids,updated_at) VALUES(?,'sent',?,'[]',?)", (self.sid, there, self.ago(minutes=5)))
            if on_screen:
                action = json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])
                chat.talk_live.saw(db, self.sid, 'r1', chat.talk_live.digest(action), int(dt.datetime.fromisoformat(self.ago(minutes=5)).timestamp() * 1000))
        self.in_app('Is the offsite mail ready?', {'is': 'question', 'answer': 'Yes.', 'about': [self.sid]})
        self.replies = [{'is': 'more'}]
        self.write({'text': 'Send it'})
        with self.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()['job_id']
            return chat.unseen_draft(db, self.sid, 'r1', job)

    def test_a_yes_there_for_a_draft_telegram_showed(self):
        self.assertIsNone(self.yes(there='77', on_screen=False))

    def test_a_yes_there_for_a_draft_the_app_showed(self):
        self.assertIsNone(self.yes(there='web-1', on_screen=True))

    def test_a_yes_there_for_a_draft_nobody_saw(self):
        self.assertIn('neither Telegram nor the chat', self.yes(there='web-1', on_screen=False))

    def test_off_it_is_as_before(self):
        self.app.config['main_chat'] = False
        self.write({'text': 'what is on today'})
        self.assertEqual(self.kept()[0][1], 'Nothing today.')
        self.assertEqual(self.rows('SELECT count(*) FROM main_chat'), [(0,)])

    def test_off_again_that_one_is_still_the_last_to_do(self):
        self.replies = [{'is': 'work'}]
        self.write({'text': 'Find a room for ten'})
        self.app.config['main_chat'] = False
        self.replies = [{'is': 'more'}]
        self.write({'text': 'Make that one for twelve'})
        self.assertIn('Find a room for ten', self.prompts[-1])
        self.assertEqual(self.rows("SELECT feedback FROM decisions WHERE suggestion_id=? AND choice='other'", self.kept()[0][2]), [('Make that one for twelve',)])

    def test_a_restart_answers_once(self):
        key = telegram_chat.came(self.app, {'message_id': 900, 'text': 'what is on today'})
        with self.store.connect() as db:
            lines.add(db, telegram_chat.line_of(key), 'owner', 'what is on today', via='telegram')
        before = len(self.sent('sendMessage'))
        telegram_chat.resume(self.app)
        self.until(lambda: len(self.sent('sendMessage')) == before + 1)
        self.assertEqual([t for _, _, t in self.said()], ['what is on today', 'Nothing today.'])


if __name__ == '__main__':
    unittest.main()
