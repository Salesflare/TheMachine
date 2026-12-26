"""What an experiment told and what its goal shows (machine/experiments/results.py), from the owner's option to the next
proposal, on made-up brands: one that worked, one that can't be told, and a goal nothing can count. No sentence claims
more than its kind of test allows."""
import datetime as dt
import json
import random
import unittest
from unittest import mock

from machine import timeutil
from machine.experiments import judge, ledger, results
from machine.owner_error import OwnerError
from test_experiments_think import Brand


class Results(Brand):
    def setUp(self):
        super().setUp()
        # The real lottery falls differently every run, and by design about 1 in 20 looks like an effect by chance alone:
        # a fixed one here, so a verdict is about the numbers (test_experiments_judge.py tests the real lottery)
        real, pick = judge.draw, random.Random(1)
        fixed = mock.patch.object(judge, 'draw', lambda topics, n, choose=None: real(topics, n, choose or pick.sample))
        fixed.start()
        self.addCleanup(fixed.stop)

    def save(self, experiments, **args):
        return self.app.goal_action('goal_change', {'op': 'edit', 'id': self.goal, 'text': 'Get named by AI assistants', 'area': 'work', 'experiments': experiments, **args}, True)

    def shown(self):
        view = self.app.goals_view()
        self.assertTrue(view['experiments'])
        return view['items'][0].get('experiments')

    def started(self, **data):
        self.save('normal')
        self.data(**data)
        made = self.look()
        self.press(made)
        return made, self.row(made)['design']

    def later(self, passed, **data):
        """So many days on, with the numbers of all that time read."""
        timeutil.pin(timeutil.clock() + dt.timedelta(days=passed))
        self.today = timeutil.clock().date()
        self.data(**data)
        self.app.experiment_results()

    def result_todo(self, made):
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM suggestions WHERE dedupe_key=?', (f'experiment:{made}:result',)).fetchone()
            return dict(row, view=ledger.todo_view(db, row['id'])) if row else None

    def test_the_goals_form_turns_it_on_sets_its_ai_and_stops_it(self):
        self.assertIsNone(self.shown())
        self.save('low')
        self.assertEqual((self.choice()['state'], self.choice()['budget']), ('on', 'low'))
        self.save('high')
        self.assertEqual(self.choice()['budget'], 'high')
        self.save('anything')
        self.assertEqual(self.choice()['budget'], 'high')
        self.app.goal_action('goal_change', {'op': 'edit', 'id': self.goal, 'text': 'Get named by AI', 'area': 'work'}, True)  # an older page: left as it is
        self.assertEqual(self.choice()['state'], 'on')
        made = self.propose()
        self.save('')
        self.assertIsNone(self.choice())
        self.assertEqual(self.row(made)['state'], 'declined')

    def test_one_that_worked_then_the_next(self):
        made, design = self.started(days=80)
        self.assertEqual(self.shown()['running'][0]['line'], 'Day 1 of 42')
        changed = design['baseline']['changed']
        self.later(20, days=100, live=80, effect=.35, changed=changed)
        self.assertEqual(self.row(made)['state'], 'running')  # one look, at the end
        self.assertIsNone(self.look())  # nothing new is thought up while it runs
        self.later(26, days=126, live=80, effect=.35, changed=changed)
        row = self.row(made)
        self.assertEqual((row['state'], json.loads(row['result'])['result']), ('finished', 'win'))
        todo = self.result_todo(made)
        self.assertTrue(todo['title'].startswith('Result: '))
        self.assertTrue(todo['body'].startswith('It worked. The new pages got Acme Tools named in '))
        self.assertEqual((todo['status'], todo['view']['result'], todo['next_action']), ('pending', True, None))
        learned = self.shown()['learned']
        self.assertEqual((learned[0]['line'], learned[0]['topics']), (todo['body'], [p['topic'] for p in design['change']]))
        self.app.experiment_action('experiment_change', {'op': 'seen', 'id': made}, True)
        self.assertEqual(self.result_todo(made)['status'], 'completed')
        following = self.look()  # and on by itself, with what it learned
        self.assertNotEqual(following, made)
        self.assertEqual(self.row(following)['state'], 'ready')
        self.assertFalse(set(self.row(following)['design']['baseline']['changed']) & set(changed))
        self.assertEqual(self.shown()['waiting']['id'], self.row(following)['suggestion_id'])

    def test_a_rise_everywhere_is_not_ours_to_claim(self):
        made, design = self.started(days=80)
        self.later(46, days=126, live=80, shock=.2, changed=design['baseline']['changed'])
        self.assertEqual(json.loads(self.row(made)['result'])['result'], 'inconclusive')
        said = self.result_todo(made)['body']
        self.assertTrue(said.startswith('Can’t tell.'), said)
        for claim in ('worked', 'got', 'because', 'proof'):
            self.assertNotIn(claim, said)

    def test_a_goal_nothing_counts_is_told_so_and_costs_nothing(self):
        self.app.goal_action('goal_change', {'op': 'edit', 'id': self.goal, 'text': 'More trials become customers', 'area': 'work', 'experiments': 'normal'}, True)
        self.assertIsNone(self.look())
        shown = self.shown()
        self.assertIn('Nothing connected counts this', shown['line'])
        self.assertTrue(shown['blocked'])
        self.assertEqual((shown['running'], shown['learned'], self.model.prompts), ([], [], []))

    def test_too_few_questions_says_which_to_track(self):
        self.save('normal')
        self.data(topics=5)
        self.look()
        shown = self.shown()
        self.assertRegex(shown['line'], r'^Too few topics for a real test: 5 of about \d+\.$')
        self.assertTrue(shown['blocked'])
        self.assertTrue(shown['more'])

    def test_days_never_read_are_not_a_result(self):
        made, _ = self.started(days=80)
        timeutil.pin(timeutil.clock() + dt.timedelta(days=46))
        self.app.experiment_results()
        self.assertEqual(json.loads(self.row(made)['result'])['result'], 'invalid')
        self.assertIn('Not usable', self.result_todo(made)['body'])

    def test_harm_ends_it_early_and_a_stop_is_no_result(self):
        made, _ = self.started(days=80)
        with mock.patch.object(judge, 'harmed', return_value=True):
            self.later(21, days=101)
        self.assertEqual(self.row(made)['state'], 'stopped')
        self.assertIn('Stopped early', self.result_todo(made)['body'])

    def test_a_stopped_one_gets_no_verdict(self):
        made, _ = self.started(days=80)
        self.app.experiment_action('experiment_change', {'op': 'end', 'id': made}, True)
        self.later(46, days=126)
        self.assertIsNone(self.result_todo(made))
        self.assertEqual(self.shown()['learned'][0]['line'], 'Stopped before it told anything.')
        self.assertFalse(ledger.finish(self.store, self.app.config, made, {'result': 'win', 'effect': .3, 'low': .2, 'high': .4}))

    def test_suggest_another(self):
        self.save('normal')
        self.data()
        made = self.look()
        with self.assertRaises(OwnerError):
            self.app.experiment_action('experiment_change', {'op': 'another', 'id': made}, False)
        self.app.experiment_action('experiment_change', {'op': 'another', 'id': made}, True)
        self.assertEqual(self.row(made)['state'], 'replaced')
        again = self.look()
        self.assertNotIn(again, (made, None))
        with self.assertRaises(OwnerError):
            self.press(made)

    def test_every_verdict_has_a_sentence_and_only_a_lottery_claims(self):
        design = {'baseline': {'brand': 'Acme'}}
        for kind in ('up', 'down'):
            self.assertIn('isn’t proof', results.sentence(design, {'result': kind, 'effect': .2}))
        self.assertIn('between 2 points fewer and 9 points more', results.sentence(design, {'result': 'inconclusive', 'low': -.02, 'high': .09}))
        self.assertIn('Can’t tell', results.sentence(design, {'result': 'inconclusive'}))
        self.assertIn('It didn’t help', results.sentence(design, {'result': 'loss', 'effect': -.2, 'low': -.3, 'high': -.1}))
        self.assertEqual(results.sentence(design, None), '')

    def test_off_shows_nothing(self):
        self.save('normal')
        self.app.config['goal_experiments'] = False
        view = self.app.goals_view()
        self.assertNotIn('experiments', view)
        self.assertNotIn('experiments', view['items'][0])


class Lines(unittest.TestCase):
    def test_every_reason_has_its_own_line(self):
        from machine.experiments import think
        lines = {why: results.why({'why': why, 'facts': {'brand': 'Acme', 'brands': ['Acme', 'Zeta']}}) for why in think.WHY}
        self.assertEqual(len(set(lines.values())), len(think.WHY))
        self.assertNotIn(results.why({}), lines.values())
        self.assertIn('Acme, Zeta', lines['which_brand'])


if __name__ == '__main__':
    unittest.main()
