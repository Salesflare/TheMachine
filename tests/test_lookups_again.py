"""What is looked up again and again in the browser, and the offer to keep an eye on it (machine/routines/lookups_again.py, machine/app/lookups_again.py)."""
import datetime as dt
import json
import unittest
from unittest import mock

import timeutil
from evals.proactive.searches import cases, run
from machine import apart, feature_flags, model_reply
from machine.app import offers
from machine.routines import core as routines, finding_steps, lookups_again
from machine.store import findings

YES = {'about': 'a price', 'sensitive': False, 'person': False, 'same': True, 'public': True, 'changes': True, 'kind': 'price'}


class Base(unittest.TestCase):
    def setUp(self):
        for target, name, value in ((apart, 'readable', lambda store: None), (findings, 'left', lambda *_: 1.0), (findings, 'spend', lambda *_, **__: 0.0)):
            patch = mock.patch.object(target, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        timeutil.pin(run.NOW)
        self.addCleanup(timeutil.pin, None)
        self.asked, self.answer = [], dict(YES)

    def app(self, *keys, **config):
        def model(prompt, used=None):
            self.asked.append(prompt)
            return json.dumps(self.answer)
        made = run.app([c for c in cases.CASES if c[0] in keys], model, config)
        self.addCleanup(made.folder.cleanup)
        return made

    def turn(self, app):
        began = app.lookups_step()
        if began:
            app._lookups_thread.join()
        return began

    def offer(self, app):
        with app.store.connect() as db:
            return lookups_again.offer(db)

    def rows(self, app):
        with app.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM routines')]


class Found(Base):
    def test_plain_code_finds_what_came_back_and_nothing_else(self):
        made = self.app(*[c[0] for c in cases.CASES])
        found = {run.key_of(x) for x in run.repeats(made)}
        self.assertEqual(found, {c[0] for c in cases.CASES} - cases.CODE_ONLY)

    def test_only_the_searches_of_one_repeat_go_to_the_model(self):
        made = self.app('lens', 'twice')
        self.turn(made)
        self.assertEqual(len(self.asked), 2)  # a yes is asked twice
        self.assertIn('fujifilm', self.asked[0])
        for other in ('marathon', *cases.NOISE):
            self.assertNotIn(other, self.asked[0])


class Judged(Base):
    def test_only_a_plain_fact_of_a_known_kind_is_offered(self):
        self.assertEqual(lookups_again.read(json.dumps(YES)), 'ok')
        for change, why in (({'sensitive': True}, 'sensitive'), ({'person': True}, 'person'), ({'public': False}, 'public'), ({'kind': 'other'}, 'kind'), ({'kind': 'health'}, 'kind')):
            self.assertEqual(lookups_again.read(json.dumps({**YES, **change})), why)
        with self.assertRaises(model_reply.Unreadable):
            lookups_again.read(json.dumps({'kind': 'price'}))

    def test_a_no_of_the_model_is_asked_once(self):
        made = self.app('debt')
        self.answer['sensitive'] = True
        self.turn(made)
        timeutil.pin(run.NOW + dt.timedelta(days=1))
        self.turn(made)
        self.assertEqual((len(self.asked), self.offer(made), self.rows(made)), (1, None, []))


class Offered(Base):
    def test_the_offer_says_how_often_and_since_when_in_their_own_words(self):
        made = self.app('lens')
        self.turn(made)
        offer = self.offer(made)
        self.assertEqual(offer['ask'], 'Shall I check it every Monday and only tell you when it changed?')
        self.assertIn('fujifilm', offer['seen'])
        self.assertIn('on 4 days since', offer['seen'])

    def test_the_yes_runs_it_every_monday(self):
        made = self.app('lens')
        self.turn(made)
        self.assertTrue(made.lookups_answer(self.offer(made)['id'], True)['added'])
        row = self.rows(made)[0]
        self.assertEqual((row['state'], row['work'], dt.datetime.fromisoformat(row['next_due']).weekday(), self.offer(made)), ('on', 0, 0, None))
        self.assertIn('Tell me only what changed', row['instructions'])

    def test_a_no_is_final_for_the_subject_also_in_other_words(self):
        made = self.app('lens')
        self.turn(made)
        made.lookups_answer(self.offer(made)['id'], False)
        self.assertEqual(self.rows(made), [])
        run.add(made.store, [('lens', ('fujifilm 23mm f2 cheapest price',), (70, 41, 3, 1), True, '')], 'again')
        timeutil.pin(run.NOW + dt.timedelta(days=10))
        self.turn(made)
        self.assertEqual((len(self.asked), self.offer(made)), (2, None))
        with made.store.connect() as db:
            self.assertFalse([r for r in db.execute('SELECT value FROM finding_state WHERE maker=?', (lookups_again.MAKER,)) if 'fuji' in str(r['value'])])

    def test_a_no_on_the_routines_page_leaves_no_words(self):
        made = self.app('lens')
        self.turn(made)
        with made.store.connect() as db:
            routines.set_state(db, self.offer(made)['id'], 'stopped', made.routines_now(), made.routines_stamp())
        self.turn(made)
        self.assertEqual(self.rows(made), [])

    def test_one_at_a_time_and_a_week_apart(self):
        made = self.app('lens', 'etias')
        self.turn(made)
        made.lookups_answer(self.offer(made)['id'], False)
        timeutil.pin(run.NOW + dt.timedelta(days=2))
        self.assertFalse(self.turn(made))
        timeutil.pin(run.NOW + dt.timedelta(days=8))
        self.assertTrue(self.turn(made))
        self.assertIsNotNone(self.offer(made))

    def test_deleted_searches_take_the_offer_with_them(self):
        made = self.app('lens')
        self.turn(made)
        with made.store.connect() as db:
            db.execute('INSERT INTO browser_hidden(account_id,event_id,version) SELECT account_id,id,version FROM events')
        self.assertIsNone(self.offer(made))
        self.turn(made)
        self.assertEqual(self.rows(made), [])

    def test_on_the_work_side_it_is_work(self):
        made = self.app('lens')
        made.config['accounts'][0]['boundary'] = 'work:acme'
        self.turn(made)
        self.assertEqual(self.rows(made)[0]['work'], 1)

    def test_it_is_never_suggested_to_a_connected_ai(self):
        made = self.app('lens')
        self.turn(made)
        with made.store.connect() as db:
            self.assertEqual(offers.routine_candidates(db, [], run.NOW, None), [])


class Off(Base):
    def test_off_for_everyone(self):
        self.assertNotIn(lookups_again.FLAG, feature_flags.ON_BY_DEFAULT)
        made = self.app('lens', lookups_again=False)
        with mock.patch.object(made, 'lookups_step') as step:
            finding_steps.step(made)
        step.assert_not_called()

    def test_nothing_is_read_without_the_yes_in_the_extension(self):
        for change in ({'browser_prepare': False}, None):
            made = self.app('lens', **(change or {}))
            if change is None:
                with made.store.connect() as db:
                    db.execute('UPDATE browser_devices SET consent_version=2')
            self.assertFalse(self.turn(made))


if __name__ == '__main__':
    unittest.main()
