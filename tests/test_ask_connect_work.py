"""Work that lacks a source (machine/app/ask_connect.py need): a to-do's run and a routine's ask for it in their own place, and go on by themselves
once it is there. Made-up data, no engine and no sign-in."""
import unittest
from unittest import mock

from machine.app import ask_connect as ac
from machine.routines import core as routines
import test_routines
import test_slack_read_now

ADD = [{'service': n, 'name': name, 'can_add': True} for n, name in (('calendar', 'Google Calendar'), ('outlook_calendar', 'Outlook Calendar'), ('slack', 'Slack'), ('gmail', 'Gmail'), ('outlook', 'Outlook'))]
MAIL = test_slack_read_now.MAIL
CAL = {'id': 'wcal', 'service': 'calendar', 'boundary': 'work:acme', 'email': 'pat@acme.example', 'transport': 'gog', 'client': 'default'}
SIGNED_OUT = 'google_signin_expired_run_gog_auth_add'


def load_tests(_loader, _tests, _pattern):
    return unittest.TestSuite(c(name) for c in (Todo, Routine) for name in c.__dict__ if name.startswith('test_'))


class Lacks:
    """The connections as they are now, and a sign-in that is only an account in the config."""

    def on(self, accounts):
        p = mock.patch.object(ac.ai_connections, 'available', lambda app: ADD)
        p.start()
        self.addCleanup(p.stop)
        self.app.config['ask_connect'] = True
        self.have(*accounts)

    def have(self, *accounts, error=None, read=True):
        self.app.config['accounts'] = self.store.accounts = [dict(a) for a in accounts]
        for a in accounts if read else ():
            self.store.commit_page(a['id'], {'mode': 'incremental'}, [])
        with self.store.connect() as db:
            db.execute('UPDATE checkpoints SET error=?', (error,))


class Todo(Lacks, test_slack_read_now.Blocker):
    def setUp(self):
        super().setUp()
        self.on([MAIL])

    def block(self, sid, job, connect):
        return self.app.action('preparation_blocked', {'suggestion_id': sid, 'job_id': job, 'connect': connect, 'questions': [], 'reason': 'I need your calendar to see when you are free.'})

    def step(self):
        self.app.preparation_step(lambda req: {'status': 'admitted'})

    def test_it_waits_for_the_first_read_and_goes_on_once(self):
        sid, job, message = self.start()
        self.assertIn('signed out or switched off', message)
        self.block(sid, job, 'calendar')
        self.assertEqual(self.card(sid)['preparation_connect'], 'calendar')
        self.have(MAIL, CAL, read=False)
        self.step()
        self.assertEqual(self.card(sid)['preparation_status'], 'blocked')  # connected, and nothing of it is in yet
        self.have(MAIL, CAL)
        self.step()
        self.assertNotEqual(self.card(sid)['preparation_status'], 'blocked')
        self.step()
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM decisions WHERE suggestion_id=? AND source='connected'", (sid,)).fetchone()[0], 1)

    def test_signed_out_is_a_reason_to_stop_and_signed_in_again_goes_on(self):
        self.have(MAIL, CAL)
        sid, job, _ = self.start()
        with self.assertRaisesRegex(ValueError, 'calendar is connected already'):
            self.block(sid, job, 'calendar')
        self.have(MAIL, CAL, error=SIGNED_OUT)
        self.block(sid, job, 'calendar')
        self.step()
        self.assertEqual(self.card(sid)['preparation_status'], 'blocked')
        self.have(MAIL, CAL)
        self.step()
        self.assertNotEqual(self.card(sid)['preparation_status'], 'blocked')

    def test_someone_with_outlook_is_asked_for_outlook(self):
        sid, job, _ = self.start()
        self.have({**MAIL, 'service': 'outlook'})
        self.block(sid, job, 'calendar')
        self.assertEqual(self.card(sid)['preparation_connect'], 'outlook_calendar')


class Routine(Lacks, test_routines.Runs):
    def setUp(self):
        super().setUp()
        self.mail = self.app.config['accounts'][0]
        self.on([self.mail])
        self.rid = self.make('every day at 9, what is on today')
        self.now = test_routines.T(2026, 11, 9, 10)
        self.app.routines_step()

    def report(self, **args):
        with self.store.connect() as db:
            run, = db.execute("SELECT id FROM routine_runs WHERE state='running'").fetchone()
        return self.act('routine_result', owner=False, _routine_session=test_routines.SESSION + run, **args)

    def card(self):
        return self.app.routines_view()['routines'][0]

    @mock.patch('machine.app.passkey_notice.notice')
    def test_it_says_what_it_needs_without_a_notice_and_goes_again_once(self, notice):
        self.assertIn('routine_result with needs', self.sent[-1]['message'])
        self.report(needs='calendar')
        self.app.routines_step()
        card = self.card()
        self.assertEqual((card['needs']['do'], card['needs']['source']), ('connect', 'calendar'))
        self.assertEqual(card['runs'][0]['state'], 'waits')
        self.assertEqual(card['waiting'], 'It goes on once Google Calendar is connected.')
        for day in (10, 11, 12):  # no run is spent on it meanwhile
            self.now = test_routines.T(2026, 11, day, 10)
            self.app.routines_step()
        self.assertEqual([r['state'] for r in self.runs()], ['failed'])
        notice.assert_not_called()
        self.have(self.mail, CAL)
        self.app.routines_step()
        self.app.routines_step()
        self.assertEqual([r['state'] for r in self.runs()][0], 'failed')
        self.assertEqual(sum(r['period'].startswith('now:back:') for r in self.runs()), 1)
        self.assertNotIn('needs', self.card())

    def test_one_that_can_be_read_is_read(self):
        self.have(self.mail, CAL)
        with self.assertRaisesRegex(ValueError, 'is connected and can be read'):
            self.report(needs='calendar')
        with self.assertRaisesRegex(ValueError, 'no source that can be connected'):
            self.report(needs='foo')
        self.assertEqual([r['state'] for r in self.runs()], ['running'])

    def test_off_it_is_any_failed_run(self):
        self.report(needs='calendar')
        self.app.config['ask_connect'] = False
        self.app.routines_step()
        self.assertIsNone(self.card()['waiting'])
        self.assertEqual(routines.waiting_reason('needs:calendar'), 'Waiting for a connection.')


if __name__ == '__main__':
    unittest.main()
