"""machine/sending/old_step.py: a last step on Google Calendar from before calendar steps is prepared again, never clicked on its old OK.
Made-up people, no provider."""
import json
import unittest
from unittest.mock import patch

import next_actions
import test_action_recovery as recovery
import test_calendar_writes as tcw
from machine.sending import old_step

STEP = {'kind': 'finish', 'label': 'Save two events', 'url': 'https://calendar.google.com/calendar/u/0/r/eventedit',
        'instructions': 'Create the all-day events Offsite and Retreat, invite dana@acme.example, press Save.', 'preview': 'Offsite and Retreat, all day. Guest: dana@acme.example.'}
SHOP = {**STEP, 'url': 'https://shop.example.com/checkout'}
OWN = [{'id': 'cal', 'name': 'Mine', 'own': True, 'invite': True}]


class OldStep(unittest.TestCase):
    def test_only_a_step_on_the_owners_calendar_is_one(self):
        for url, one in ((STEP['url'], True), ('https://www.google.com/calendar/render?action=TEMPLATE', True), (SHOP['url'], False), ('https://www.google.com/travel', False),
                         ('https://calendar.google.com/calendar/u/0/appointments/schedules/abc', False), ('https://calendar.google.com.evil.example/', False), (None, False), ('https://[', False)):
            with self.subTest(url):
                self.assertEqual(bool(old_step.again({**STEP, 'url': url}, lambda: OWN)), one)

    def test_not_without_a_calendar_of_their_own_to_write(self):
        self.assertIsNone(old_step.again(STEP, lambda: []))
        self.assertIsNone(old_step.again(STEP, lambda: [{**OWN[0], 'own': False}]))
        self.assertIsNone(old_step.again(SHOP, lambda: self.fail('asked for nothing')))

    def test_one_saved_now_says_so_and_never_by_the_model(self):
        config = {'accounts': [tcw.OWN]}
        self.assertTrue(next_actions.validate(STEP, config, set())['on_site'])
        self.assertNotIn('on_site', next_actions.validate({**SHOP, 'on_site': True}, config, set()))
        self.assertNotIn('on_site', next_actions.validate({**STEP, 'on_site': True}, {'accounts': []}, set()))
        self.assertIsNone(old_step.again(next_actions.validate(STEP, config, set()), lambda: OWN))


class Run(unittest.TestCase):
    setUp = recovery.p.Preparation.setUp
    job = recovery.p.Preparation.job
    accept = recovery.p.Preparation.accept
    ended = recovery.Finish.ended
    message = recovery.Finish.message

    def started(self, calendars):
        """What the run is told that starts when the owner presses the button of a step saved before."""
        with patch('machine.app.preparation.writable_calendars', return_value=calendars):
            self.accept()
            self.app.preparation_step(lambda r: {'status': 'admitted'})
            self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready.', 'next_actions': [STEP], 'outcome': 'needs_you', 'needs': 'Confirm'})
            self.ended()
            self.revision = self.steps()[0]['revision']
            self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': self.revision, 'approval_id': 'confirm'}, owner_dashboard=True)
            return self.message()

    def steps(self):
        with self.store.connect() as db:
            return next_actions.actions(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])

    def approved(self):
        with self.store.connect() as db:
            row = db.execute('SELECT status,payload FROM action_jobs').fetchone()
        return row['status'], json.loads(row['payload'])

    def test_it_is_prepared_again_and_waits_for_a_new_ok(self):
        told = self.started(OWN)
        self.assertNotIn('The owner confirmed the last step', told)
        for words in ('approves nothing now', 'not in the browser either', STEP['instructions'], STEP['preview']):
            self.assertIn(words, told)
        status, payload = self.approved()
        self.assertEqual((status, payload['kind'], payload['old_step']['kind']), ('local_preparation', 'prepare', 'finish'))
        new = {**STEP, 'label': 'Save the room'}
        with self.assertRaises(ValueError):  # nothing goes out on the old OK
            self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Again.', 'next_actions': [new], 'send_now': True, 'outcome': 'needs_you', 'needs': 'Confirm'})
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Again.', 'next_actions': [new], 'outcome': 'needs_you', 'needs': 'Confirm'})
        self.assertEqual((self.approved()[0], len(self.steps())), ('done', 1))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0], 'prepared')

    def test_try_again_prepares_it_too(self):
        self.started(OWN)
        self.store.preparation_blocked(self.sid, self.job()['job_id'], 'Cut off.')
        self.ended()
        self.store.decide(self.sid, 'retry', '', 'retry', 'dashboard')
        self.assertIn('approves nothing now', self.message())

    def test_without_a_calendar_to_write_it_runs_as_approved(self):
        self.assertIn('The owner confirmed the last step', self.started([]))
        self.assertEqual(self.approved()[1]['kind'], 'finish')


if __name__ == '__main__':
    unittest.main()
