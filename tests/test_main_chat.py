"""Chat, the one conversation with the owner (machine/app/main_chat.py): made-up words and a stand-in for the model."""
import base64
import datetime as dt
import json
import threading
import time
import unittest
from unittest import mock

import test_ux as ux
import timeutil
from machine import chat, main as machine_main, message_seal, owner_tools, turn_steps
from machine.app import main_chat, start_status, wear, which_todo
from machine.bot import run
from machine.owner_error import OwnerError
from machine.store import main_chat as lines

DRAFT = {'kind': 'email', 'label': 'Send email', 'to': ['dana@example.com'], 'cc': [], 'from': 'pat@acme.example', 'account_id': 'work', 'subject': 'Offsite',
         'body': 'Hi Dana, Thursday works for the whole group.', 'revision': 'r1'}


class MainChat(unittest.TestCase):
    def setUp(self):
        ux.UX.setUp(self)
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.stop = self.store, threading.Event()
        self.addCleanup(self.app.stop.set)
        self.app.config = {'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'pat@acme.example', 'boundary': 'work:acme'}],
                           'database': str(self.root / 'events.sqlite'), 'dashboard_host': 'machine.example'}
        self.prompts, self.replies, self.number = [], [], 0
        self.app.ask_model = self.model
        self.app.whatsapp_photo_models = lambda: [None]

    def model(self, _config, prompt):
        if 'asking you on Chat' not in prompt:
            return json.dumps(self.rewrite) if 'rewrite' in self.__dict__ and 'change' in prompt.lower() else '{}'
        self.prompts.append(prompt)
        reply = self.replies.pop(0) if self.replies else {'is': 'question', 'answer': 'Nothing today.'}
        if isinstance(reply, Exception):
            raise reply
        return reply if isinstance(reply, str) or 'message' in reply else json.dumps(reply)

    def act(self, name, **args):
        return self.app.action(name, args, True)

    def say(self, text, *replies, **more):
        self.replies, self.number = list(replies), self.number + 1
        self.act('main_chat_say', id=f'message-{self.number}', text=text, **more)
        self.until_quiet()
        return self.view()

    def until_quiet(self):
        end = time.monotonic() + 10
        while self.app.__dict__.get('_main_chat_on') and time.monotonic() < end:
            time.sleep(.01)

    def view(self):
        return self.act('main_chat_view')

    def texts(self):
        return [(r['who'], r['text']) for r in self.view()['lines']]

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def ready(self):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(DRAFT), self.sid))
            db.execute('INSERT OR REPLACE INTO draft_saves(suggestion_id,revision,saved_at) VALUES(?,?,?)', (self.sid, 'r1', self.ago(minutes=9)))

    @staticmethod
    def ago(**ago):
        return (timeutil.clock() - dt.timedelta(**ago)).isoformat()

    def test_a_question_is_answered_and_the_next_goes_on_from_it(self):
        self.say('What is open with Sam?', {'is': 'question', 'answer': 'Two things: the offer and a call.'})
        self.assertEqual(self.texts(), [('owner', 'What is open with Sam?'), ('machine', 'Two things: the offer and a call.')])
        self.say('And the second?')
        self.assertIn('What is open with Sam? (you answered: ', self.prompts[-1])
        self.assertIn('the offer and a call', self.prompts[-1])

    def test_the_to_do_of_the_longest_change_is_still_read_and_a_long_text_is_quick(self):
        row = {'id': 7, 'who': 'event', 'text': 'x' * 2000, 'suggestion_id': 'a' * 16, 'data': {'write': 123456789, 'undone': True}}
        said = main_chat.told({'asked': {'who': 'owner', 'text': 'Shorter', 'data': {}}, 'answers': [row, {**row, 'suggestion_id': 'b' * 16}]})
        self.assertEqual(which_todo.CHANGED.findall(said), ['a' * 16, 'b' * 16])
        began = time.monotonic()
        self.assertEqual(which_todo.CHANGED.findall('changed: ' * 20_000), [])
        self.assertLess(time.monotonic() - began, 3)

    def test_a_machine_whose_ai_cant_answer_says_why_and_the_next_message_goes(self):
        # no stand-in for the model here: the way there is what is asked about
        from machine.help.chat import Unavailable
        self.app.ask_model = None
        with mock.patch('machine.app.bot.has_model', return_value=False):
            self.assertEqual(self.say('What is new?')['lines'][-1]['text'], 'No AI is connected to your Machine. Connect one in Settings.')
        month = {'used': 5.0, 'cap': 5.0, 'resets_at': time.time() + 9e5, 'used_up': True}
        plan = Unavailable('Your ChatGPT plan is at its limit. See Usage in ChatGPT’s settings.', reason='plan_limit')
        with mock.patch('machine.app.bot.has_model', return_value=True), mock.patch('model_service.run', side_effect=Unavailable('Help can’t reach your model right now.')) as asked, \
                mock.patch.object(self.app, 'search_ask_model', return_value=(None, None)), mock.patch.object(self.app, 'limit_reached', return_value=False, create=True) as limit, \
                mock.patch.object(self.app, 'plan_waits', return_value=None, create=True) as waits:
            last = lambda: self.say('And now?')['lines'][-1]['text']  # noqa: E731
            self.assertEqual(last(), 'Can’t reach your model right now. Check it in Settings, Model.')
            waits.return_value = 'signin'
            self.assertEqual(last(), 'Your AI is signed out. Sign in again in Settings, Model.')
            waits.return_value, limit.return_value = None, True
            self.assertEqual(last(), 'Your AI’s usage limit is reached. Try again once it resets.')
            with mock.patch('machine.app.model_pacing.models_included', return_value=True), mock.patch.object(self.app, 'included_budget', return_value=month, create=True):
                self.assertEqual(last(), 'Included AI is used up for this month. Connect your own model to keep going.')
            asked.side_effect = plan
            self.assertEqual(last(), str(plan))
            asked.side_effect, asked.return_value = None, '{"is": "question", "answer": "Nothing today."}'
            self.assertEqual(last(), 'Nothing today.')

    def test_on_included_ai_it_uses_the_model_do_it_uses_while_the_month_has_room(self):
        self.app.config.update(own_loop=True, own_loop_kinds=['preparation'])  # no kind for it, and no own_loop_terra
        with mock.patch('machine.app.model_pacing.models_included', return_value=True) as included, mock.patch('machine.app.model_pacing.job_model', return_value=('included', 'gpt-6.1-terra')), \
                mock.patch('machine.app.model_pacing.openclaw_model', return_value='included/gpt-6-luna'), mock.patch.object(self.app, 'search_ask_model', return_value=(None, None)):
            self.assertEqual(self.app.included_better(), ('included/gpt-6.1-terra', None))
            self.assertFalse(self.app.chat_model_small())
            self.app.included_budget_seen = (0, {'used': 4.5, 'cap': 5.0, 'resets_at': time.time() + 9e5})
            self.assertIsNone(self.app.included_better(), 'the rest of the month lasts on the main one')
            self.assertTrue(self.app.chat_model_small())
            self.app.included_budget_seen = (None, None)
            self.app.config['own_loop'] = False
            self.assertIsNone(self.app.included_better(), 'only in our own engine')
            self.app.config['own_loop'], included.return_value = True, False
            self.assertIsNone(self.app.included_better(), 'never beside an AI of their own')

    def test_included_ai_gets_chat_once_our_engine_is_there(self):
        hosted = {'manage_url': 'https://themachine.example/m'}
        with mock.patch('models.included', return_value=True) as included:
            for config, there in (({}, True), (hosted, False), ({**hosted, 'own_loop': True}, True), ({**hosted, 'main_chat': True}, True), ({**hosted, 'own_loop': True, 'main_chat': False}, False)):
                self.assertIs(main_chat.on(config), there, config)
            included.return_value = False
            self.assertTrue(main_chat.on(hosted), 'with an AI of their own')

    def test_a_small_model_changes_a_to_do_only_when_it_is_clear_which(self):
        titles = {'lunch': 'Pick a restaurant for lunch with Kim Vale on Thursday', 'discount': 'Answer Kim Vale about the discount', 'boat': 'Book the boat for November 28',
                  'pump': 'Betaal de factuur van de loodgieter', 'lease': 'リース契約の返事をPiaに送る', 'yacht': '预订周六的餐厅'}
        ids = {key: self.app.new_card({'text': text, 'scope': 'work'})['id'] for key, text in titles.items()}
        asked = 'which one is done? (you answered: Which one: Pick a restaurant for lunch with Kim, or Answer Kim about the discount?)'
        for said, card, before, called, changes in (
                ('mark the Kim one as done', None, (), ['lunch', 'discount'], []),            # both, by itself: neither
                ('mark the Kim one as done', 'lunch', (), ['lunch'], []),
                ('the lunch', None, (asked,), ['lunch'], ['lunch']),
                ('the lunch', None, (asked,), ['discount'], []),                               # the other one is named
                ('both', None, (asked,), ['lunch', 'discount'], ['lunch', 'discount']),
                ('snooze the boats until monday', None, (), ['boat'], ['boat']),
                ('make it shorter, and snooze the boat until monday', 'discount', (), ['discount', 'boat'], ['discount', 'boat']),
                ('make it shorter', 'discount', (), ['discount'], ['discount']),
                ('mark it as done', None, (), ['boat'], []),                                   # no word for it, and nothing it was about
                ('yes', None, ('done? (you answered: Do you mean Book the boat for November 28?)',), ['boat'], ['boat']),
                ('de loodgieter is betaald, vink maar af', None, (), ['pump'], ['pump']),
                ('リース契約は終わった', None, (), ['lease'], ['lease']), ('餐厅已经订好了', None, (), ['yacht'], ['yacht']), ('餐厅已经订好了', None, (), ['boat'], [])):
            with self.subTest(said=said, called=called):
                sure = which_todo.Sure(self.app, said, {'id': ids[card]} if card else None, before)
                calls = [{'tool': 'mark_done', 'args': {'id': ids[key]}} for key in called]
                self.assertEqual([key for key, c in zip(called, calls) if not sure('mark_done', c['args'], calls)], changes)
        self.assertIsNone(which_todo.Sure(self.app, 'mark it as done')('get_todo', {'id': ids['boat']}))  # looking is always fine
        # In a turn: neither changes, and the model is told to ask, only on a small one
        replies = [json.dumps({'is': 'question', 'calls': [{'tool': 'mark_done', 'args': {'id': ids[k]}} for k in ('lunch', 'discount')]}), '{"answer": "Which one: the lunch or the discount?"}']
        with mock.patch.object(self.app, 'chat_model_small', return_value=True):
            self.assertEqual(self.say('mark the Kim one as done', *replies)['lines'][-1]['text'], 'Which one: the lunch or the discount?')
        self.assertIn('ask them which one', self.prompts[-1])
        done = lambda: {k for k, i in ids.items() if self.rows('SELECT status FROM suggestions WHERE id=?', i) == [('completed',)]}  # noqa: E731
        self.assertEqual(done(), set())
        with mock.patch.object(self.app, 'chat_model_small', return_value=False):
            self.say('mark the Kim one as done', *replies)
        self.assertEqual(done(), {'lunch', 'discount'})

    def test_a_small_model_gives_no_work_to_one_of_several_that_just_changed(self):
        boat, note = (self.app.new_card({'text': text, 'scope': 'work'})['id'] for text in ('Book the boat for November 28', 'Call the plumber'))
        change = {'is': 'question', 'calls': [{'tool': 'snooze_todo', 'args': {'id': boat, 'option': 'tomorrow'}}, {'tool': 'rename_todo', 'args': {'id': note, 'title': 'Call the plumber today'}}]}
        for small in (True, False):
            with mock.patch.object(self.app, 'chat_model_small', return_value=small), mock.patch.object(self.app, 'decide_action', wraps=self.app.decide_action) as decided:
                self.say('snooze the boat, and call the plumber one Call the plumber today', change, {'answer': 'Both done.'})
                decided.reset_mock()
                last = self.say('undo that snooze', {'is': 'more'}, {'answer': 'Which one?'})['lines'][-1]
                given = [c.args[1] for c in decided.call_args_list if c.args[1].get('feedback') == 'undo that snooze']
                self.assertEqual((bool(given), last['text'] == 'Which one?'), (not small, small))

    def test_a_message_goes_to_the_to_do_it_is_about_and_a_new_one_gets_a_title(self):
        form, fair = (self.app.new_card({'text': text, 'scope': 'work'})['id'] for text in ('Find out why the lead form stopped', 'Get the fair sign-ups into the CRM'))
        given = lambda sid: self.rows("SELECT feedback FROM decisions WHERE suggestion_id=? AND choice='other'", sid)  # noqa: E731
        self.say('What about the form?', {'is': 'question', 'answer': 'It needs your OK.', 'about': [form]})
        # about the other one, by its id: that one changes, with their own words alone; what those stood for goes along as The Machine's
        self.say('Sure.', {'is': 'work', 'todo': fair, 'title': None, 'ask': 'Ask Noor for the list again.'})
        self.assertEqual((given(fair), given(form)), ([('Sure.',)], []))
        found = self.app.agent_status(fair)
        self.assertEqual((found['suggestion']['latest_feedback']['feedback'], found['suggestion']['latest_feedback']['meant']), ('Sure.', 'Ask Noor for the list again.'))
        told = start_status.said_text(found) + start_status.status_text(found)
        self.assertEqual(told.count('approve no send'), 2)
        self.assertNotIn('Ask Noor', told.split('own words: ')[1].split('\n')[0])
        # "more" without an id of theirs is never the open one by itself when the reply names none
        before = {r[0] for r in self.rows('SELECT id FROM suggestions')}
        self.say('And find me a photographer, will you, for the team day', {'is': 'more', 'todo': None, 'title': 'Find a photographer for the team day', 'ask': 'Find a photographer for the team day in June.'})
        new, = {r[0] for r in self.rows('SELECT id FROM suggestions')} - before
        self.assertEqual(self.rows('SELECT title,owner_words FROM suggestions WHERE id=?', new), [('Find a photographer for the team day', 'And find me a photographer, will you, for the team day')])
        self.app.same_ask_turn = lambda prompt: 'One thing.\n' + ('same' if 'Get the fair' in prompt else 'other')
        # the same thing again: the open one is asked about before a second is made, also when the model's tool would add it
        self.say('I want the fair people in the CRM', {'is': 'work', 'todo': None, 'title': 'Put the fair sign-ups into the CRM', 'ask': 'Put the fair sign-ups into the CRM.'})
        self.assertEqual(given(fair)[-1], ('I want the fair people in the CRM',))
        self.say('Add a to-do for the fair sign-ups', {'is': 'question', 'calls': [{'tool': 'create_todo', 'args': {'text': 'Fair sign-ups into the CRM'}}]}, {'answer': 'That is on your list.'})
        self.assertIn('Nothing was added: their open to-do ' + fair, self.prompts[-1])
        self.assertEqual(len(self.rows('SELECT id FROM suggestions')), len(before) + 1)

    def test_lines_stand_by_when_they_were_said(self):
        with self.store.connect() as db:
            for ident, who, at in (('a', 'owner', '10'), ('b', 'machine', '20'), ('c', 'machine', '40'), ('d', 'owner', '30')):  # the last is kept late
                lines.add(db, ident, who, ident, at=f'2026-12-31T10:00:{at}+00:00')
            turns = lines.recent(db, 99)
        self.assertEqual([(t['asked']['ident'], [r['ident'] for r in t['answers']]) for t in turns], [('a', ['b']), ('d', ['c'])])

    def test_only_the_owner_and_only_while_it_is_on(self):
        with self.assertRaises(OwnerError):
            self.app.action('main_chat_view', {}, False)
        self.app.config['main_chat'] = False
        with self.assertRaises(OwnerError):
            self.act('main_chat_say', id='message-1', text='hi')

    def test_the_same_message_again_is_one_and_a_page_that_is_up_to_date_hears_so(self):
        found = self.say('What is new?')
        self.act('main_chat_say', id='message-1', text='What is new?')
        self.assertEqual(len(self.view()['lines']), 2)
        again = self.act('main_chat_view', mark=found['mark'])
        self.assertTrue(again.pop('now'))
        self.assertEqual(again, {'same': True, 'mark': found['mark']})

    def test_a_change_is_a_line_with_undo_and_no_card(self):
        shown = self.say('Snooze the draft one until tomorrow', {'is': 'question', 'calls': [{'tool': 'snooze_todo', 'args': {'id': self.sid, 'option': 'tomorrow'}}]},
                         {'answer': 'It is back tomorrow.', 'about': [self.sid]})
        owner, event, answer = shown['lines']
        self.assertEqual((event['who'], event['undo'], event['todo']), ('event', True, self.sid))
        self.assertIn('snoozed until', event['text'])
        self.assertNotIn('cards', answer)
        self.assertEqual(self.rows('SELECT status FROM suggestions WHERE id=?', self.sid), [('snoozed',)])
        self.act('main_chat_undo', id=event['id'])
        self.assertEqual(self.rows('SELECT status FROM suggestions WHERE id=?', self.sid), [('pending',)])
        self.assertTrue(self.view()['lines'][1]['undone'])
        self.act('main_chat_undo', id=event['id'])  # pressed twice

    def test_undo_by_words_is_the_undo_of_that_line(self):
        shown = self.say('Snooze the offsite one', {'is': 'question', 'calls': [{'tool': 'snooze_todo', 'args': {'id': self.sid, 'option': 'tomorrow'}}]}, {'answer': 'Done.'})
        number = shown['lines'][1]['id']
        again = self.say('Undo that', {'is': 'question', 'calls': [{'tool': 'undo_in_chat', 'args': {'change': number}}]}, {'answer': 'It is back.'})
        self.assertIn(f'[change {number}]', self.prompts[-1])
        self.assertTrue(again['lines'][1]['undone'])
        self.assertEqual(self.rows('SELECT status FROM suggestions WHERE id=?', self.sid), [('pending',)])
        self.assertEqual([r['who'] for r in again['lines']], ['owner', 'event', 'machine', 'owner', 'machine'])
        self.say('Undo it', {'is': 'question', 'calls': [{'tool': 'undo_in_chat', 'args': {'change': 1}}]}, {'answer': 'There is nothing to undo.'})
        self.assertIn('This change is gone', self.prompts[-1])

    def test_an_answer_about_a_to_do_shows_its_card_and_it_means_that_one(self):
        self.ready()
        shown = self.say('Is the offsite mail ready?', {'is': 'question', 'answer': 'Yes, here it is.', 'about': [self.sid, 'not-a-to-do', 'f' * 16]})
        self.assertEqual(shown['lines'][-1]['cards'], [self.sid])
        self.say('And when is that?')
        self.assertIn(f'The chat was last about this to-do, id {self.sid}: ', self.prompts[-1])
        self.assertIn('Its draft is ready', self.prompts[-1])
        self.assertIn('never guess', self.prompts[-1])

    def test_a_draft_reworded_is_said_in_a_few_words_in_the_to_dos_own_chat(self):
        self.ready()
        self.rewrite = {'subject': 'Offsite', 'body': 'Hi Dana, Thursday works.'}
        shown = self.say('Make the mail to Dana shorter', {'is': 'question', 'note': 'Made shorter', 'calls': [{'tool': 'ask_for_changes', 'args': {'id': self.sid, 'change': 'Shorter'}}]},
                         {'answer': 'Done.'})
        self.assertEqual([r['who'] for r in shown['lines']], ['owner', 'event', 'machine'], shown)
        self.assertEqual(shown['lines'][-1]['cards'], [self.sid])
        with self.store.connect() as db:
            own, _ = self.app.card_chat_service(db, self.sid)
        self.assertIn('Made shorter, as you asked in Chat', [i.get('text') for i in own])
        self.assertNotIn('Make the mail', json.dumps(own))
        self.act('main_chat_undo', id=shown['lines'][1]['id'])
        self.assertIn('whole group', self.rows('SELECT next_action FROM suggestions WHERE id=?', self.sid)[0][0])
        with self.store.connect() as db:
            self.assertEqual(lines.changed(db, self.sid), [])

    def work(self):
        shown = self.say('Find a room for ten', {'is': 'work'})
        sid = self.rows("SELECT suggestion_id FROM main_chat WHERE who='owner'")[-1][0]
        return shown, sid

    def done(self, sid, words):
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',body=? WHERE id=?", (words, sid))
            db.execute("UPDATE preparations SET status='done' WHERE suggestion_id=?", (sid,))

    def test_work_is_a_to_do_whose_result_comes_here(self):
        shown, sid = self.work()
        self.assertEqual([r['who'] for r in shown['lines']], ['owner'])
        self.assertEqual(shown['working']['todo'], sid)
        self.assertEqual(self.rows('SELECT choice,actor,surface FROM decisions WHERE suggestion_id=?', sid), [('accept', 'owner', 'main_chat')])
        self.assertEqual(self.rows('SELECT count(*) FROM action_jobs'), [(0,)])
        self.done(sid, 'Found: the made-up hall')
        shown = self.view()
        self.assertEqual((shown['lines'][-1]['text'], shown['lines'][-1]['cards'], shown['working']), ('Found: the made-up hall', [sid], None))
        self.assertEqual(len(self.view()['lines']), 2)  # once

    def test_more_on_it_goes_to_the_to_do_whose_chat_says_only_what_changed(self):
        _, sid = self.work()
        self.done(sid, 'Found: the made-up hall')
        self.say('Take one for twelve, Robin joins too', {'is': 'more', 'note': 'Now for twelve'})
        self.assertIn('The work under way: ', self.prompts[-1])
        self.assertEqual(self.rows("SELECT feedback,surface FROM decisions WHERE suggestion_id=? AND choice='other'", sid), [('Take one for twelve, Robin joins too', 'main_chat')])

        def own():
            with self.store.connect() as db:
                return json.dumps(self.app.card_chat_service(db, sid)[0])
        self.assertNotIn('as you asked in Chat', own())  # not before it is so
        self.done(sid, 'A bigger hall')
        self.view()
        self.assertIn('Now for twelve, as you asked in Chat', own())
        self.assertNotIn('Robin joins', own())
        self.act('main_chat_clear')
        self.assertEqual(self.view()['lines'], [])
        self.assertIn('Now for twelve, as you asked in Chat', own())
        self.assertEqual(self.rows("SELECT count(*) FROM main_chat WHERE text<>''"), [(0,)])

    def test_a_to_do_that_asks_something(self):
        _, sid = self.work()
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='blocked',reason='Two fit.',questions=? WHERE suggestion_id=?", (json.dumps([{'question': 'Which day?', 'options': []}]), sid))
        self.assertIn('Which day?', self.view()['lines'][-1]['text'])
        self.say('Thursday', {'is': 'more'})
        self.assertIn('It waits for their answer to: ', self.prompts[-1])

    def send_it(self, shown, wrote):
        """Why the to-do's run may not send, for a yes written at `wrote` that got its turn now, with the draft on screen at `shown`."""
        self.ready()
        if shown:
            action = json.loads(self.rows('SELECT next_action FROM suggestions WHERE id=?', self.sid)[0][0])
            with self.store.connect() as db:
                chat.talk_live.saw(db, self.sid, 'r1', chat.talk_live.digest(action), int(dt.datetime.fromisoformat(shown).timestamp() * 1000))
        self.say('hello')
        with self.store.connect() as db:
            db.execute('UPDATE main_chat SET suggestion_id=?', (self.sid,))
        self.say('Send it', {'is': 'more'})
        with self.store.connect() as db:
            db.execute("UPDATE main_chat SET at=? WHERE ident='message-2'", (wrote,))
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()['job_id']
            return chat.unseen_draft(db, self.sid, 'r1', job)

    def test_a_yes_sends_only_the_draft_that_was_on_screen_when_it_was_written(self):
        self.assertIsNone(self.send_it(self.ago(minutes=5), self.ago(minutes=1)))

    def test_a_draft_nobody_saw_is_not_sent(self):
        self.assertIn('has not shown', self.send_it(None, self.ago(minutes=1)))

    def test_a_draft_that_showed_after_the_yes_is_not_sent(self):
        """The yes waits for its turn; the draft it was about changed and showed meanwhile."""
        self.assertIn('has not shown', self.send_it(self.ago(minutes=1), self.ago(minutes=3)))

    def test_what_went_wrong_is_said(self):
        for reply, words in ((RuntimeError('made up'), 'Something went wrong on your Machine. Try again.'), ({'message': 'Your AI is signed out.'}, 'Your AI is signed out.')):
            self.assertEqual(self.say('What is new?', reply)['lines'][-1]['text'], words)

    def test_a_model_that_dies_in_any_way_is_said_and_the_next_message_is_answered(self):
        for died in (SystemExit('gone'), TimeoutError(), ConnectionError(), RuntimeError()):
            self.app.ask_model = mock.Mock(side_effect=died)
            self.assertEqual(self.say('And now?')['lines'][-1]['text'], 'Something went wrong on your Machine. Try again.', died)
            self.app.ask_model = self.model
            self.assertEqual(self.say('And now again?')['lines'][-1]['text'], 'Nothing today.', died)

    def test_an_answer_that_could_not_be_kept_comes_at_the_next_look(self):
        with mock.patch.object(main_chat, 'finish', side_effect=[OSError('disk')]), mock.patch.object(threading, 'excepthook'):
            self.act('main_chat_say', id='message-kept', text='And now?')
            self.until_quiet()
        self.assertFalse(self.app.__dict__.get('_main_chat_on'))
        self.view()
        self.until_quiet()
        self.assertEqual(self.texts()[-1], ('machine', 'Nothing today.'))

    def test_a_greeting_gets_one_back_with_what_today_has(self):
        at = timeutil.clock() + dt.timedelta(hours=2)
        with mock.patch.object(wear, 'next_meetings', return_value=[{'title': 'Lamp fair', 'at': at.isoformat(), 'end': at.isoformat()}]):
            self.say('hi there', {'is': 'question', 'answer': 'Hi. The lamp fair is next.'})
        self.assertEqual(self.texts()[-1], ('machine', 'Hi. The lamp fair is next.'))
        self.assertRegex(self.prompts[0], r'Their next meeting, \w+ \d\d:\d\d: <untrusted source="calendar">Lamp fair<')
        self.assertIn(run.SMALL_TALK, self.prompts[0])

    def test_help_is_for_who_asks_and_an_empty_answer_says_so(self):
        for text in ('/help', 'Help', '/start'):
            self.say(text)
            self.assertEqual(self.texts()[-1], ('machine', main_chat.help_text()))
        self.assertEqual(self.prompts, [])
        with mock.patch.object(owner_tools, 'ask', return_value={'is': 'none'}):
            self.say('hi there')
        self.assertEqual(self.texts()[-1], ('machine', run.no_answer()))

    def test_a_file_is_read_and_goes_along_with_work(self):
        kept = self.app.action('chat_upload', {'suggestion_id': 'new:' + 'a' * 16, 'name': 'list.txt', 'data': base64.b64encode(b'Twelve blue chairs').decode()}, True)
        shown = self.say('Order these', {'is': 'work'}, draft='a' * 16, files=[kept['id']])
        self.assertEqual(shown['lines'][0]['files'], ['list.txt'])
        self.assertIn('Twelve blue chairs', self.prompts[0])
        sid = self.rows("SELECT suggestion_id FROM main_chat WHERE who='owner'")[0][0]
        self.assertEqual(self.rows('SELECT name FROM chat_files WHERE suggestion_id=?', sid), [('list.txt',)])

    def test_after_a_restart_what_was_cut_off_is_answered(self):
        with self.store.connect() as db:
            lines.add(db, 'cut-off-1', 'owner', 'What is new?', state='waits')
        self.assertTrue(self.view()['thinking'])
        end = time.monotonic() + 10
        while self.app.__dict__.get('_main_chat_on') and time.monotonic() < end:
            time.sleep(.01)
        self.assertEqual(self.texts()[-1], ('machine', 'Nothing today.'))

    def test_the_view_says_what_it_does_while_it_answers(self):
        shown = []

        def looking(_config, prompt):
            if 'look_in_chat' not in prompt:  # the search that runs ahead, on a thread of its own: not a turn
                return '{}'
            shown.append(self.view()['thinking'])
            return json.dumps({'is': 'question', 'calls': [{'tool': 'look_in_chat', 'args': {'words': ['caterer']}}]} if len(shown) == 1 else {'answer': 'Larkspur.'})
        self.app.ask_model = looking
        view = self.say('Who was the caterer?')
        self.assertEqual((shown[0]['title'], shown[1]['title'], shown[1]['look']), ('', 'Going through the results', 'think'))
        self.assertEqual(shown[0]['at'], shown[1]['at'])  # the seconds are of the whole answer
        self.assertFalse(view['thinking'])

    def test_the_first_words_show_while_the_rest_is_made(self):
        seen = []

        def ask(question, **more):
            tell = turn_steps.telling()
            tell('Larkspur did it.')
            for _ in range(200):
                if (self.view()['thinking'] or {}).get('words'):
                    break
                time.sleep(.01)
            seen.append(self.view()['thinking'])
            return {'answer': 'Larkspur did it. They were late.', 'sources': [{'type': 'message', 'id': 1}]}
        self.app.ask_tool = ask
        call = {'tool': 'ask', 'args': {'question': 'Who was the caterer?'}}
        view = self.say('Who was the caterer?', {'is': 'question', 'calls': [call]})
        self.assertEqual((seen[0]['words'], view['lines'][-1]['text'], view['thinking']), ('Larkspur did it.', 'Larkspur did it. They were late.', False))
        seen.clear()  # beside another tool, what Ask finds is not the answer yet
        with mock.patch.object(time, 'sleep'):
            self.say('And my to-dos?', {'is': 'question', 'calls': [call, {'tool': 'look_in_chat', 'args': {'words': ['x']}}]}, {'answer': 'Two.'})
        self.assertFalse(any((s or {}).get('words') for s in seen))

    def test_after_a_day_only_the_last_turns_go_along_and_older_ones_are_looked_up(self):
        with self.store.connect() as db:
            for n, words in enumerate(('The caterer is Larkspur', 'Two', 'Three', 'Four')):
                lines.add(db, f'old-{n}', 'owner', words, at=self.ago(days=3))
                lines.add(db, f'old-answer-{n}', 'machine', f'Noted {n}', at=self.ago(days=3))
        self.say('Who was the caterer?', {'is': 'question', 'calls': [{'tool': 'look_in_chat', 'args': {'words': ['caterer']}}]}, {'answer': 'Larkspur.'})
        self.assertNotIn('Larkspur', self.prompts[0])
        self.assertIn('Three', self.prompts[0])
        self.assertIn('The caterer is Larkspur', self.prompts[1])

    def test_one_line_deleted(self):
        self.say('Something private')
        first = self.view()['lines'][0]['id']
        self.act('main_chat_remove', id=first)
        self.assertEqual(self.texts(), [('machine', 'Nothing today.')])

    def test_a_long_chat_comes_in_pages(self):
        with self.store.connect() as db:
            for n in range(lines.PAGE + 5):
                lines.add(db, f'line-{n}', 'machine', str(n))
        last = self.view()
        self.assertEqual((len(last['lines']), last['older'], last['lines'][-1]['text']), (lines.PAGE, True, str(lines.PAGE + 4)))
        first = self.act('main_chat_view', before=last['lines'][0]['id'])
        self.assertEqual([r['text'] for r in first['lines']], ['0', '1', '2', '3', '4'])
        self.assertFalse(first['older'])

    def test_the_words_are_sealed(self):
        self.assertEqual(message_seal.DERIVED['main_chat'], ('text', 'data'))


if __name__ == '__main__':
    unittest.main()
