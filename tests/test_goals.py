"""The owner's goals (goals.py, goals_app.py): off unless turned on, and then nothing runs, asks a model or shows; found
only in the owner's own words, never someone else's, each area on its own; checked in code and by a second turn; asked
about one step at a time, a day apart; added, edited, completed and removed by the owner on the dashboard only; used
as context, never as a to-do; one rare recap line for an important goal gone quiet. Made-up data, a stand-in model."""
import datetime as dt
import json
import re
import tempfile
import unittest
from pathlib import Path

import goals
import machine.main as machine_main
import timeutil
from machine.owner_error import OwnerError

NOW = dt.datetime(2026, 11, 10, 10, tzinfo=dt.timezone.utc)  # a Tuesday
ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:Larkspur', 'email': 'robin@larkspur.example'},
            {'id': 'p', 'service': 'gmail', 'boundary': 'personal:home', 'email': 'robin@mail.example'}]
TRAINING = ['Long run on Sunday went well, 24 km. The marathon in April is my first, so I keep the plan strict.',
            'Skipping drinks Friday, I have a 30 km training run Saturday morning for the marathon.',
            'Signed up for a half in February as a test before my first marathon.']
FILLER = ['Dinner at seven works for us, see you then.', 'Thanks for the photos from the weekend, lovely.',
          'Can you pick up the kids on Thursday? I have a late call.', 'The plumber comes between nine and noon.',
          'Happy birthday! Have a great day with the family.', 'We land at six, no need to pick us up.']
WORK = ['The seed round is our focus this quarter: three partner meetings booked for next week.',
        'Sent the updated deck to two more funds, aiming to close the seed round by March.',
        'Weekly report attached as usual.', 'Invoice for October attached.', 'Thanks, see you at the standup.',
        'Moved our call to Thursday.', 'Contract looks fine, please go ahead.', 'Agenda for Monday attached.']
FRIEND = 'I am finally going for my pilot license this year, lessons start in January!'


class Goals(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        timeutil.pin(NOW)
        self.addCleanup(timeutil.pin, None)
        self.store = machine_main.Store(Path(self.temp.name) / 'g.sqlite')
        self.store.accounts = ACCOUNTS
        self.addCleanup(setattr, machine_main.Store, 'accounts', [])
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.fleet = self.store, None
        self.app.config = {'accounts': ACCOUNTS, 'goals': True, 'review_worker': {'enabled': True}}
        self.app.goals_model = self.model
        self.prompts, self.n = [], 0
        self.labels = {'work': lambda texts: [], 'personal': lambda texts: []}  # area -> [M texts] -> items
        self.second = lambda text: True
        for i, body in enumerate(TRAINING):
            self.mail('p', body, days=3 + i * 9)
        for i, body in enumerate(FILLER):
            self.mail('p', body, days=1 + i)
        for i, body in enumerate(WORK):
            self.mail('w', body, days=2 + i * 5)
        self.mail('p', FRIEND, days=2, sent=False)  # someone else's goal, to the owner

    def mail(self, account, body, days, sent=True):
        self.n += 1
        own = ACCOUNTS[0 if account == 'w' else 1]['email']
        meta = {'from': own if sent else 'Sam <sam@friends.example>', 'to': 'Sam <sam@friends.example>' if sent else own,
                'thread_id': f't{self.n}', 'labels': ['SENT'] if sent else ['INBOX']}
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f's{self.n}', 'kind': 'gmail.message', 'deleted': False,
                                              'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(), 'title': f'Note {self.n}',
                                              'body': body, 'metadata': meta}])

    def model(self, config, text):
        self.prompts.append(text)
        if text.startswith('Weekly background task'):
            area = re.search(r'\((\w+) side only\)', text).group(1)
            texts = dict(re.findall(r'^(M\d+) \([^)]*\): (.*)$', text, re.M))
            return json.dumps({'items': self.labels[area](texts)})
        return json.dumps({f'G{n}': {'goal': self.second(text), 'owner': True, 'why': 'x'} for n in range(1, 5)})

    def source(self, texts, words):
        return next(k for k, v in texts.items() if words in v)

    def marathon(self, texts):
        return [{'kind': 'goal', 'text': 'Run a first marathon in April', 'confidence': 3,
                 'quotes': [{'source': self.source(texts, '24 km'), 'quote': 'The marathon in April is my first'},
                            {'source': self.source(texts, '30 km'), 'quote': 'I have a 30 km training run Saturday morning'}]},
                {'kind': 'obligation', 'text': 'Pick up the kids', 'confidence': 3, 'quotes': []}]

    def run_once(self, current=NOW):
        timeutil.pin(current)
        with self.store.connect() as db:
            run_id = goals.begin(db, current.isoformat())
        return self.app.goals_run(run_id, current.isoformat())

    def rows(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM goals ORDER BY id')]

    def test_off_runs_nothing_asks_no_model_and_shows_nothing(self):
        self.app.config['goals'] = False
        self.assertIsNone(self.app.goals_step())
        self.assertIsNone(self.app.goals_view())
        self.assertEqual(self.app.goals_text(), '')
        self.assertEqual(self.prompts, [])
        with self.assertRaises(OwnerError):
            self.app.goal_action('goal_change', {'op': 'add', 'text': 'Learn Spanish'}, True)
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM sqlite_master WHERE name='goals'").fetchone())
        del self.app.config['goals']  # and off when never set
        self.assertIsNone(self.app.goals_step())
        self.assertIsNone(self.app.goals_view())

    def test_a_goal_in_the_owners_own_words_is_proposed_and_nothing_else(self):
        self.labels['personal'] = self.marathon
        self.assertEqual(self.run_once(), 1)
        [g] = self.rows()
        self.assertEqual((g['text'], g['area'], g['status'], g['step'], g['source']), ('Run a first marathon in April', 'personal', 'proposed', 'active', 'found'))
        self.assertIn('The marathon in April is my first', g['evidence'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)  # never a to-do
        self.assertTrue(all(FRIEND not in p for p in self.prompts))  # someone else's message never goes in

    def test_someone_elses_words_are_never_the_owners_goal(self):
        def theirs(texts):
            return [{'kind': 'goal', 'text': 'Get a pilot license', 'confidence': 3,
                     'quotes': [{'source': 'M1', 'quote': 'going for my pilot license this year'}, {'source': 'M2', 'quote': 'lessons start in January'}]}]
        self.labels['personal'] = theirs
        self.assertEqual(self.run_once(), 0)
        self.assertEqual(self.rows(), [])

    def test_work_and_personal_stay_apart(self):
        def borrowed(texts):  # the work turn quoting personal words: not in its own messages
            return [{'kind': 'goal', 'text': 'Run a first marathon', 'confidence': 3,
                     'quotes': [{'source': 'M1', 'quote': 'The marathon in April is my first'}, {'source': 'M2', 'quote': 'a 30 km training run'}]}]
        self.labels['work'] = borrowed
        self.assertEqual(self.run_once(), 0)
        said = lambda side: next(p for p in self.prompts if f'({side} side only)' in p).split("The owner's own words:")[1]
        work, personal = said('work'), said('personal')
        self.assertNotIn('marathon', work)
        self.assertNotIn('seed round', personal)

    def test_a_goal_in_one_area_never_reaches_or_blocks_the_other(self):
        self.app.goal_action('goal_change', {'op': 'add', 'text': 'Run the first company marathon', 'area': 'work'}, True)
        self.labels['personal'] = self.marathon
        self.assertEqual(self.run_once(), 1)  # alike in words, but another area: still proposed
        personal = next(p for p in self.prompts if '(personal side only)' in p)
        self.assertNotIn('company marathon', personal)

    def test_thin_evidence_unsure_labels_and_a_failed_second_check_drop_it(self):
        def once(texts):
            return [{'kind': 'goal', 'text': 'Run a first marathon', 'confidence': 3,
                     'quotes': [{'source': self.source(texts, '24 km'), 'quote': 'The marathon in April is my first'}]},
                    {'kind': 'goal', 'text': 'Run a half marathon', 'confidence': 2,
                     'quotes': [{'source': self.source(texts, '24 km'), 'quote': 'Long run on Sunday went well'},
                                {'source': self.source(texts, 'February'), 'quote': 'Signed up for a half in February'}]}]
        self.labels['personal'] = once
        self.assertEqual(self.run_once(), 0)
        self.labels['personal'], self.second = self.marathon, lambda text: False
        self.assertEqual(self.run_once(NOW + dt.timedelta(days=8)), 0)
        self.assertEqual(self.rows(), [])

    def test_unchanged_inputs_ask_no_model_and_waiting_proposals_stop_runs(self):
        self.labels['personal'] = self.marathon
        self.run_once()
        asked = len(self.prompts)
        self.run_once(NOW + dt.timedelta(days=8))
        self.assertEqual(len(self.prompts), asked)  # nothing new read: no model
        with self.store.connect() as db:
            db.execute("INSERT INTO goals(text,area,status,step,source,created_at,updated_at) VALUES('Learn Spanish','personal','proposed','active','found','x','x')")
            self.assertFalse(goals.due(db, NOW + dt.timedelta(days=30)))  # two wait for the owner

    def test_questions_come_one_at_a_time_a_day_apart(self):
        self.labels['personal'] = self.marathon
        self.run_once()
        gid = self.rows()[0]['id']
        ask = self.app.goals_view()['ask']
        self.assertEqual((ask['id'], ask['step']), (gid, 'active'))
        self.assertTrue(ask['quotes'])
        self.app.goal_action('goal_answer', {'id': gid, 'step': 'active', 'value': 'yes'}, True)
        self.assertIsNone(self.app.goals_view()['ask'])  # the next waits a day
        self.assertEqual(self.app.goals_view()['items'][0]['text'], 'Run a first marathon in April')
        timeutil.pin(NOW + dt.timedelta(hours=goals.ASK_GAP_HOURS + 1))
        self.assertEqual(self.app.goals_view()['ask']['step'], 'importance')
        self.app.goal_action('goal_answer', {'id': gid, 'step': 'active', 'value': 'no'}, True)  # an old question: nothing
        self.assertEqual(self.rows()[0]['status'], 'active')
        self.app.goal_action('goal_answer', {'id': gid, 'step': 'importance', 'value': 'high'}, True)
        timeutil.pin(NOW + dt.timedelta(hours=2 * goals.ASK_GAP_HOURS + 2))
        self.assertEqual(self.app.goals_view()['ask']['step'], 'success')
        self.app.goal_action('goal_answer', {'id': gid, 'step': 'success', 'value': 'Finish under 4 hours'}, True)
        timeutil.pin(NOW + dt.timedelta(days=5))
        self.assertIsNone(self.app.goals_view()['ask'])
        g = self.rows()[0]
        self.assertEqual((g['importance'], g['success'], g['step']), ('high', 'Finish under 4 hours', None))

    def test_no_declines_it_for_good(self):
        self.labels['personal'] = self.marathon
        self.run_once()
        gid = self.rows()[0]['id']
        self.app.goal_action('goal_answer', {'id': gid, 'step': 'active', 'value': 'no'}, True)
        self.assertEqual(self.app.goals_view(), {'items': [], 'ask': None})
        self.mail('p', 'Another note so the inputs change.', days=0)
        self.assertEqual(self.run_once(NOW + dt.timedelta(days=8)), 0)  # never proposed again
        self.assertEqual([g['status'] for g in self.rows()], ['declined'])

    def test_the_owner_adds_edits_completes_and_removes_on_the_dashboard_only(self):
        with self.assertRaises(OwnerError):
            self.app.goal_action('goal_change', {'op': 'add', 'text': 'Learn Spanish', 'area': 'personal'}, False)
        out = self.app.goal_action('goal_change', {'op': 'add', 'text': 'Learn Spanish', 'area': 'personal'}, True)
        [item] = out['goals']['items']
        self.assertEqual((item['text'], item['area'], item['status']), ('Learn Spanish', 'personal', 'active'))
        self.app.goal_action('goal_change', {'op': 'edit', 'id': item['id'], 'text': 'Learn Spanish to B2', 'success': 'Pass the B2 exam'}, True)
        self.app.goal_action('goal_change', {'op': 'done', 'id': item['id']}, True)
        [done] = self.app.goals_view()['items']
        self.assertEqual((done['text'], done['success'], done['status']), ('Learn Spanish to B2', 'Pass the B2 exam', 'done'))
        self.app.goal_action('goal_change', {'op': 'reopen', 'id': item['id']}, True)
        self.app.goal_action('goal_change', {'op': 'remove', 'id': item['id']}, True)
        self.assertEqual(self.app.goals_view()['items'], [])
        with self.assertRaises(OwnerError):
            self.app.goal_action('goal_change', {'op': 'done', 'id': item['id']}, True)

    def test_confirmed_goals_are_context_with_their_area(self):
        self.app.goal_action('goal_change', {'op': 'add', 'text': 'Close the seed round', 'area': 'work'}, True)
        self.app.goal_action('goal_change', {'op': 'add', 'text': 'Run a first marathon', 'area': 'personal'}, True)
        text = self.app.goals_text()
        self.assertIn('- [Work] Close the seed round', text)
        self.assertIn('- [Personal] Run a first marathon', text)
        self.assertIn('Never make a to-do only because a goal exists', text)
        with self.store.connect() as db:
            self.assertNotIn('marathon', goals.area_text(db, 'work'))
            self.assertIn('seed round', goals.area_text(db, 'work'))

    def test_one_rare_nudge_for_an_important_goal_gone_quiet(self):
        with self.store.connect() as db:
            goals.ensure(db)
            old = (NOW - dt.timedelta(days=40)).isoformat()
            db.execute("INSERT INTO goals(text,area,status,importance,source,created_at,updated_at,confirmed_at) "
                       "VALUES('Close the seed round','work','active','high','owner',?,?,?)", (old, old, old))
            db.execute("INSERT INTO goals(text,area,status,importance,source,created_at,updated_at,confirmed_at) "
                       "VALUES('Run a first marathon','personal','active','medium','owner',?,?,?)", (old, old, old))
        for days in (35, 30):
            with self.store.connect() as db:
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,status,created_at,account_ids,event_ids) VALUES(?1,?1,?2,?3,?4,?5,?6,?7)",
                           (f'seed{days}', 'Send the seed round deck to a fund', 'x', 'done', (NOW - dt.timedelta(days=days)).isoformat(), '["w"]', '[]'))
        with self.store.connect() as db:
            g = goals.neglected(db, ACCOUNTS, NOW)
            self.assertEqual(g['text'], 'Close the seed round')
            goals.nudged(db, g['id'], NOW.isoformat())
            self.assertIsNone(goals.neglected(db, ACCOUNTS, NOW + dt.timedelta(days=7)))  # not again soon
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,status,created_at,account_ids,event_ids) VALUES(?1,?1,?2,?3,?4,?5,?6,?7)",
                       ('seed-now', 'Follow up on the seed round term sheet', 'x', 'pending', (NOW + dt.timedelta(days=49)).isoformat(), '["w"]', '[]'))
            self.assertIsNone(goals.neglected(db, ACCOUNTS, NOW + dt.timedelta(days=50)))  # active again: quiet

    def test_opportunities_get_only_their_areas_goals(self):
        import opportunities
        event = lambda n: {'id': n, 'at': NOW.isoformat(), 'from': 'a@b.example', 'title': f'Note {n}', 'body': 'Text'}
        found = {k: {'people': {'a@b.example': 'Ann'}, 'events': [event(n)]} for n, k in enumerate(('t1', 't2'), 1)}
        plain = opportunities.judge_prompt('work', found, [['t1', 't2']], [], [], NOW)[0]
        aimed = opportunities.judge_prompt('work', found, [['t1', 't2']], [], [], NOW, goals='- Close the seed round')[0]
        self.assertNotIn('Goals the owner confirmed', plain)
        self.assertIn('- Close the seed round', aimed)
        self.assertIn('never propose only because of a goal', aimed)

    def test_off_means_no_recap_line(self):
        from machine.app.recap import weekly_recap_message
        self.app.config['goals'] = False
        self.assertIsNone(weekly_recap_message(self.store, self.app.config, NOW)['nudge'])


if __name__ == '__main__':
    unittest.main()
