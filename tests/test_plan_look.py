"""Plans from chats on Included AI (machine/app/plan_look.py): the review names a chat, the better model reads it once, and code keeps what it
says honest: the owner wrote there, the day is ahead, two possible days are asked. Made-up chats only; the model is a stub."""
import datetime as dt
import json
import time
import unittest
from unittest.mock import patch

import models
import next_actions
import test_plan_todos as base
from machine import locale_prefs, talk_question, todo_states
from machine.app import plan_look, plan_todos
from machine.meetings import chat_plans
from machine.prompts.plan_look import PLAN_LOOK

said = base.said
FRIDAY = {'agreed': True, 'day': '2027-03-12', 'time': '20:00'}


class PlanLook(unittest.TestCase):
    setUp, accounts, add, agreed, row = (getattr(base.PlanTodos, k) for k in ('setUp', 'accounts', 'add', 'agreed', 'row'))

    def look(self, ids, answer, named=None):
        self.asked = []
        self.app.plan_look_turn = lambda prompt: (self.asked.append(prompt), answer if isinstance(answer, str) else json.dumps(answer))[1]
        return plan_look.keep(self.app, [{'event_id': i} for i in (named or ids[-1:])], set(ids), dt.datetime.fromisoformat(base.NOW))

    def step(self, sid):
        return next(iter(next_actions.actions(json.loads(self.row(sid)['next_action'] or 'null'))), None)

    def test_the_day_in_words_beside_what_was_said(self):
        ids = self.agreed()
        made, = self.look(ids, FRIDAY, named=ids)  # both its messages named: read once
        self.assertEqual(self.asked, [PLAN_LOOK + '[Tue 2027-03-09 18:00] Robin: Shall we go bowling on Friday at 8 pm?\n[Tue 2027-03-09 18:05] owner: Sounds good, count us in!'])
        row = self.row(made)
        self.assertEqual((row['title'], row['status']), ('Add to your calendar: Plan with Robin', 'prepared'))
        self.assertEqual(row['body'], '**Friday, March 12:** “Shall we go bowling on Friday at 8 pm?”')
        self.assertEqual((self.step(made)['title'], self.step(made)['start']), ('Plan with Robin', '2027-03-12T20:00:00+01:00'))
        self.assertEqual(set(json.loads(row['event_ids'])), set(ids))
        self.assertEqual(self.look(ids, FRIDAY), [])
        self.assertEqual(self.asked, [])  # nothing new in that chat

    def test_nothing_agreed_unclear_or_past_shows_nothing(self):
        for n, answer in enumerate(({'agreed': False, 'day': None, 'time': None}, 'no idea', {'agreed': 'yes', **{k: FRIDAY[k] for k in ('day', 'time')}}, {**FRIDAY, 'day': '2027-03-08'},
                                    {**FRIDAY, 'day': '2027-03-09', 'time': '17:00'}, {**FRIDAY, 'day': '2030-03-08'}, {**FRIDAY, 'day': None}, '[]', '{"agreed": true, "day": 5}')):
            with self.subTest(answer):
                chat = f'c{n}'
                ids = self.add(said(f'{n}a', '2027-03-09T18:00', 'Robin', 'Friday at 8?', chat), said(f'{n}b', '2027-03-09T18:05', 'owner', 'Maybe', chat))
                self.assertEqual(self.look(ids, answer), [])
                self.assertEqual(len(self.asked), 1)

    def test_a_chat_the_owner_is_silent_in_is_not_read(self):
        ids = self.add(said(1, '2027-03-09T18:00', 'Robin', 'Bowling Friday at 8?'), said(2, '2027-03-09T18:05', 'Kim', 'Yes!'))
        self.assertEqual(self.look(ids, FRIDAY), [])
        self.assertEqual(self.asked, [])

    def test_called_off_or_moved_it_goes(self):
        first, = self.look(self.agreed(), FRIDAY)
        later = self.add(said(3, '2027-03-09T18:06', 'Robin', 'Saturday is better, same time?'), said(4, '2027-03-09T18:07', 'owner', 'Fine'))
        second, = self.look(later, {**FRIDAY, 'day': '2027-03-13', 'others': [{'day': '2027-03-12', 'time': '20:00', 'stands': False}]})
        self.assertEqual([self.row(x)['status'] for x in (first, second)], ['completed', 'prepared'])
        off = self.add(said(5, '2027-03-09T18:08', 'Robin', 'Sorry, I’m ill, let’s skip it'))
        self.assertEqual(self.look(off, {'agreed': False, 'day': None, 'time': None, 'others': [{'day': '2027-03-13', 'time': None, 'stands': False}]}), [])
        self.assertEqual(self.row(second)['status'], 'completed')

    def test_two_plans_in_one_chat_both_stay(self):
        first, = self.look(self.agreed(), FRIDAY)
        later = self.add(said(3, '2027-03-09T18:06', 'Robin', 'And a call on Tuesday at 10?'), said(4, '2027-03-09T18:07', 'owner', 'Fine'))
        second, = self.look(later, {'agreed': True, 'day': '2027-03-16', 'time': '10:00', 'what': 'a call'})  # says nothing of the first
        self.assertEqual([self.row(x)['status'] for x in (first, second)], ['prepared', 'prepared'])
        self.look(self.add(said(5, '2027-03-09T18:08', 'Robin', 'Hm')), {'agreed': False, 'day': None, 'time': None})  # nor of either
        self.assertEqual([self.row(x)['status'] for x in (first, second)], ['prepared', 'prepared'])

    def test_two_plans_read_at_once_are_two_to_dos(self):
        ids = self.add(said(1, '2027-03-09T18:00', 'Robin', 'Bowling on Friday at 8 pm, and a call on Tuesday at 10?'), said(2, '2027-03-09T18:05', 'owner', 'Yes to both'))
        made = self.look(ids, {'agreed': True, 'day': '2027-03-16', 'time': '10:00', 'what': 'a call', 'others': [{'day': '2027-03-12', 'time': '20:00', 'what': 'bowling', 'stands': True}, 'x', {'day': 'soon', 'stands': True}]})
        self.assertEqual([self.row(x)['title'] for x in made], ['Add to your calendar: A call with Robin', 'Add to your calendar: Bowling with Robin'])

    def test_which_open_ones_go(self):
        still = [('a', 'c', '2027-03-12', '20:00', 'prepared'), ('b', 'c', '2027-03-12', None, 'prepared'), ('c', 'c', '2027-03-13', None, 'prepared')]
        def gone(stand, *those):
            return plan_look.closed(still, [{'day': d, 'time': c} for d, c in stand], list(those))
        self.assertEqual(gone([], ('2027-03-12', '20:00')), ['a', 'b'])
        self.assertEqual(gone([('2027-03-12', '21:00')], ('2027-03-12', '20:00')), ['a'])  # the hour moved
        self.assertEqual(gone([('2027-03-12', '21:00')], ('2027-03-12', None)), ['b'])
        self.assertEqual(gone([('2027-03-12', '20:00')], ('2027-03-12', '20:00'), ('2027-03-13', '15:00')), ['c'])  # what stands never goes
        self.assertEqual(gone([('2027-03-14', '20:00')]), [])

    def test_a_name_only_in_the_chat_s_own_words(self):
        for n, (what, title) in enumerate((('bowling', 'Bowling with Robin'), ('go bowling', 'Go bowling with Robin'), ('dinner', 'Plan with Robin'), (None, 'Plan with Robin'), (5, 'Plan with Robin'),
                                           ('bowling on Friday at 8 pm sounds good count us in', 'Plan with Robin'))):
            chat = f'n{n}'
            ids = self.add(said(f'{n}a', '2027-03-09T18:00', 'Robin', 'Shall we go bowling on Friday?', chat), said(f'{n}b', '2027-03-09T18:05', 'owner', 'Sounds good, count us in!', chat))
            made, = self.look(ids, {'agreed': True, 'day': '2027-03-12', 'time': f'2{n % 4}:0{n}', 'what': what})
            self.assertEqual(self.row(made)['title'], 'Add to your calendar: ' + title)

    def test_an_answer_nobody_can_read_or_a_plan_out_of_sight_closes_nothing(self):
        made, = self.look(self.agreed(), FRIDAY)
        later = self.add(said(3, '2027-03-09T18:06', 'Robin', 'See you!'))
        self.look(later, 'hm')
        with patch.object(plan_todos, 'BACK', 0):
            more = self.add(said(4, '2027-03-09T18:07', 'owner', 'Bye'))
            self.look(more, {'agreed': False, 'day': None, 'time': None, 'others': []})
        self.assertEqual(self.row(made)['status'], 'prepared')

    def test_eight_days_asks_which_day_and_the_answer_writes_the_step(self):
        ids = self.add(said(1, '2027-03-09T18:00', 'Robin', 'Sauna heute in 8 Tagen um 19 Uhr?'), said(2, '2027-03-09T18:05', 'owner', 'Gern!'))
        made, = self.look(ids, {'agreed': True, 'day': '2027-03-17', 'time': '19:00', 'what': 'sauna'})
        row = self.row(made)
        self.assertEqual((row['status'], row['next_action']), ('pending', None))
        self.assertNotIn('March', row['body'])
        self.assertEqual(row['expires_at'], '2027-03-17T18:00:00+00:00')
        with self.store.connect() as db:
            prep = dict(db.execute('SELECT * FROM preparations').fetchone())
        self.assertEqual((prep['status'], json.loads(prep['questions'])), ('blocked', [{'question': 'Which day did you agree on?', 'options': ['Tuesday, March 16', 'Wednesday, March 17']}]))
        self.assertIsNone(plan_todos.picked(self.app, made, 'Which day did you agree on? Neither'))  # any other answer is a run's
        answer = {'suggestion_id': made, 'choice': 'other', 'feedback': 'Which day did you agree on? Tuesday, March 16', 'decision_id': 'd1'}
        self.assertEqual(self.app.decide_action('decide', answer, owner_dashboard=True)['status'], 'prepared')
        self.assertEqual((self.step(made)['title'], self.step(made)['start']), ('Sauna with Robin', '2027-03-16T19:00:00+01:00'))
        self.assertTrue(self.row(made)['body'].startswith('**Tuesday, March 16:** “Sauna heute in 8 Tagen'))
        self.assertTrue(self.app.decide_action('decide', {**answer, 'decision_id': 'd2'}, owner_dashboard=True)['duplicate'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM preparations').fetchone()[0], 'done')
            self.assertEqual(plan_todos.days(db), [{'offered': '2027-03-17', 'time': '19:00', 'kept': None, 'kept_time': None, 'status': 'prepared'}])

    def test_which_words_can_mean_two_days(self):
        def days(text, day):
            found = plan_look.either(dt.date.fromisoformat(day), [{'id': 1, 'at': dt.datetime(2027, 3, 9, 18, tzinfo=base.ZONE), 'text': text}])
            return found and found[0]
        for text in ('Heute in 8 Tagen?', 'dans huit jours', 'Aujourd’hui en huit', 'vandaag over acht dagen', 'oggi a otto', 'de hoy en ocho', 'daqui a oito dias'):
            for day in ('2027-03-16', '2027-03-17'):
                self.assertEqual(days(text, day), ['2027-03-16', '2027-03-17'], text)
        self.assertEqual(days('dans quinze jours', '2027-03-24'), ['2027-03-23', '2027-03-24'])
        for text, day in (('Freitag in acht Tagen', '2027-03-19'), ('in 10 Tagen', '2027-03-19'), ('in 14 Tagen', '2027-03-23'), ('in 8 days', '2027-03-17'), ('8 dagen vakantie', '2027-03-17')):
            self.assertIsNone(days(text, day), text)

    def test_how_the_days_turned_out(self):
        made, = self.look(self.agreed(), FRIDAY)
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id,message_id) VALUES('j',?,'r',?,'sent',?,?,'a','dashboard','','calendar:g1')",
                       (made, json.dumps({'kind': 'calendar', 'start': '2027-03-12T20:00:00+01:00'}), base.NOW, base.NOW))
            self.assertEqual(plan_todos.days(db)[0]['kept'], '2027-03-12')
        self.add({**base.event('Plan with Robin', '2027-03-13T20:30'), 'source_id': 'g1'})  # moved in their calendar afterwards
        with self.store.connect() as db:
            self.assertEqual([(d['offered'], d['kept'], d['kept_time']) for d in plan_todos.days(db)], [('2027-03-12', '2027-03-13', '20:30')])
            with self.assertLogs(level='INFO') as log:
                self.app.plan_days_told(db)
                self.app.plan_days_told(db)
        self.assertEqual([m.split('chat plans ')[1] for m in log.output], ['offered=1 added=1 other_day=1 other_time=0 not_needed=0'])

    def test_the_text_never_shows_an_app_s_own_id(self):
        ids = self.add(said(1, '2027-03-09T18:00', 'U04ABCDEF12', 'Bowling on Friday at 8 pm?', chat_name=''), said(2, '2027-03-09T18:05', 'owner', 'Yes!', chat_name=''))
        made, = self.look(ids, FRIDAY)
        self.assertEqual(self.row(made)['title'], 'Add to your calendar: Plan from a chat')
        self.assertNotIn('U04', self.row(made)['body'])

    def test_only_on_included_ai_with_room_in_its_month(self):
        self.app.config['chat_plans'] = True
        with patch.object(models, 'openclaw_model', return_value='included/gpt-6-luna'), patch.object(plan_look.chat_model, 'allowed', return_value=True):
            on = lambda model='included/gpt-6-luna': plan_look.on(self.app, model)  # noqa: E731
            self.assertTrue(on())
            self.assertEqual(self.app.batch_plans('included/gpt-6-luna'), chat_plans.LOOSE)
            self.assertFalse(on('included/gpt-6.1-terra'))
            budget = {'used': 15.9, 'cap': 20, 'resets_at': time.time() + 9999}
            for seen, room in ((budget, True), ({**budget, 'used': 16}, False), ({**budget, 'used_up': True}, False)):
                self.app.included_budget_seen = (0, seen)
                self.assertEqual(on(), room)
            self.app.included_budget_seen = (0, budget)
            with patch.object(plan_look.chat_model, 'allowed', return_value=False):
                self.assertFalse(on())
            self.app.config['chat_plans'] = False
            self.assertFalse(on())
        self.app.config['chat_plans'] = True
        with patch.object(models, 'openclaw_model', return_value='openai/gpt-6-luna'):
            self.assertFalse(plan_look.on(self.app, 'openai/gpt-6-luna'))

    def test_no_more_than_a_day_s_worth(self):
        with patch.object(plan_look, 'DAY_MAX', 1):
            self.look(self.agreed(), 'hm')
            self.look(self.add(said(3, '2027-03-09T18:06', 'Robin', 'So?')), 'hm')
        self.assertEqual(self.asked, [])

    def test_a_long_day_in_every_language(self):
        day = dt.date(2027, 1, 12)
        for language, locale, text in (('en', 'en-US', 'Tuesday, January 12'), ('en', 'en-GB', 'Tuesday 12 January'), ('nl', 'nl-BE', 'dinsdag 12 januari'), ('fr', 'fr-FR', 'mardi 12 janvier'), ('de', 'de-DE', 'Dienstag, 12. Januar'),
                                       ('es', 'es-ES', 'martes 12 de enero'), ('it', 'it-IT', 'martedì 12 gennaio'), ('pt-BR', 'pt-BR', 'terça-feira, 12 de janeiro'), ('ru', 'ru-RU', 'вторник, 12 января'),
                                       ('ja', 'ja-JP', '1月12日火曜日'), ('zh-CN', 'zh-CN', '1月12日星期二'), ('ko', 'ko-KR', '1월 12일 화요일')):
            locale_prefs._current.update(locale=locale, language=language)
            self.assertEqual(talk_question.long_day_text(day), text)

    def test_beside_the_review_a_failure_stays_there(self):
        self.app.plan_look_turn = lambda prompt: (_ for _ in ()).throw(RuntimeError('down'))
        ids = self.agreed()
        with self.assertLogs(level='WARNING'):
            plan_look.later(self.app, [{'event_id': ids[-1]}], set(ids))
        with self.store.connect() as db:
            self.assertEqual([k for k in plan_todos.kept(db) if k[4] in todo_states.OPEN_NOT_SNOOZED], [])


if __name__ == '__main__':
    unittest.main()
