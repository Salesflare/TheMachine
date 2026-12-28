"""No wasted re-preparations (2026-11-22): a restart or release never redoes a finished to-do, failed runs back off and
stop after preparation_state.AUTO_RETRIES automatic retries until something new comes in, and every run records why it
started from its first moment (preparation_runs.basis), also one that never makes a tool call."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest

from machine import error_feed
import machine.main as machine_main
from machine.cards import card
import model_fallback
from machine.runs import preparation_state
import timeutil
from pinned import pinned

OVERLOADED = {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime',
              'reason': 'provider_overloaded', 'served_model': 'openai/example', 'message': 'private text'}


def ago(**delta):
    return (dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(**delta)).isoformat()


class RetryBudget(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.data = Path(self.temp.name)
        self.store = self.open_store()
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Evidence', 'body': 'Actual evidence', 'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('task:reply', 'Prepare a useful draft', 'I can draft this.', [1])['id']
        self.app = self.open_app(self.store)
        self.calls = []

    def open_store(self):
        return machine_main.Store(self.data / 'events.sqlite')

    def open_app(self, store):
        app = object.__new__(machine_main.App)
        app.store = store
        app.config = {'accounts': [], 'database': str(self.data / 'events.sqlite')}
        app.routine_claim_model = lambda prompt: 'TRUE'
        self.addCleanup(self.claims_checked, app)
        return app

    @staticmethod
    def claims_checked(app):
        """A saved reply is checked after it, in a thread of its own (routine_claim_later): waited for, or it logs into the next test."""
        thread = app.__dict__.get('_claims_later', {}).get('thread')
        if thread:
            thread.join(30)

    def step(self, status='admitted'):
        """One worker tick: a start is admitted, a running run's status check says `status`."""
        self.app.preparation_step(lambda r: self.calls.append(r) or (
            {'status': 'admitted'} if r['action'] == 'start' else {'status': 'lost'} if r['action'] == 'stop' else
            status if isinstance(status, dict) else {'status': status}))

    def starts(self):
        return [c for c in self.calls if c['action'] == 'start']

    def prep(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone())

    def runs(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM preparation_runs WHERE suggestion_id=? ORDER BY rowid', (self.sid,))]

    def due(self):
        """The backoff is over."""
        with self.store.connect() as db:
            db.execute('UPDATE preparations SET retry_at=NULL')

    def run_fails(self, status='error'):
        """The current queued run starts and then fails with `status`; True when it started."""
        before = len(self.starts())
        self.step()
        if len(self.starts()) == before:
            return False
        self.step(status)
        return True

    def card(self):
        return next(s for s in self.store.snapshot([])['suggestions'] if s['id'] == self.sid)

    def test_a_finished_preparation_is_never_redone_by_a_restart_or_a_release(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.step()
        self.store.prepare(self.sid, 'Draft ready.', self.prep()['job_id'])
        self.step('ok')
        self.assertEqual((self.prep()['status'], len(self.runs())), ('done', 1))
        for version in ('release-a', 'release-b'):  # a release, then the service restarted on it
            self.store = self.open_store()
            self.store.code_version = version
            self.app = self.open_app(self.store)
            for _ in range(3):
                self.step()
        self.assertEqual((self.prep()['status'], len(self.runs()), len(self.starts())), ('done', 1, 1))

    def test_failed_runs_back_off_and_stop_after_two_automatic_retries(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.assertTrue(self.run_fails('error'))
        job = self.prep()
        self.assertEqual((job['status'], job['retries_spent']), ('queued', 1))
        self.assertGreater(job['retry_at'], timeutil.now())  # first retry after a pause
        self.assertFalse(self.run_fails())  # not before it
        self.due()
        self.assertTrue(self.run_fails('lost'))  # the first automatic retry, lost too (2026-11-20)
        job = self.prep()
        self.assertEqual((job['status'], job['retries_spent']), ('blocked', 1))
        self.store.code_version = 'release-a'
        self.step()
        self.assertEqual(self.prep()['status'], 'blocked')  # a release right after the failure: it backs off first
        with self.store.connect() as db:
            db.execute('UPDATE preparations SET updated_at=?', (ago(minutes=20),))
        self.assertTrue(self.run_fails('timed_out'))  # the second: the release's
        job = self.prep()
        self.assertEqual((job['status'], job['retries_spent']), ('blocked', preparation_state.AUTO_RETRIES))
        with self.store.connect() as db:
            db.execute('UPDATE preparations SET updated_at=?', (ago(hours=1),))
        self.store.code_version = 'release-b'
        before = len(self.starts())
        for _ in range(3):
            self.step()
        self.assertEqual(len(self.starts()), before)  # no third, also not for a newer release
        card = self.card()
        self.assertEqual((card['status'], card['preparation_status']), ('accepted', 'blocked'))  # Stuck with Try again, not Preparing…
        self.assertEqual(len(self.runs()), 3)

    def test_each_failure_is_counted_by_its_class_without_its_text(self):
        # An ordinary failure still records retry and stopped. Provider waits have separate tests below.
        receipt = {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', 'reason': 'repeated_tool_error', 'message': 'private text'}
        fail = lambda r: {'status': 'admitted'} if r['action'] == 'start' else receipt
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with self.assertLogs('personal-assistant', 'WARNING') as logs:
            for _ in range(2):
                self.app.preparation_step(fail)
                self.app.preparation_step(fail)
                self.due()
        self.assertEqual([line.split(':', 2)[2] for line in logs.output], [
            'preparation failed error=runtime_error phase=runtime after=retry reason=repeated_tool_error',
            'preparation failed error=runtime_error phase=runtime after=stopped reason=repeated_tool_error'])
        with self.store.connect() as db:
            rows = [tuple(r) for r in db.execute('SELECT source,kind,message,location,count FROM error_feed ORDER BY message')]
            self.assertTrue(all(error_feed.allowed(r[2]) for r in rows))
        self.assertEqual(rows, [('job', 'runtime_error.repeated_tool_error', f'runtime {after}', 'machine/app/preparation.py:preparation_run_step', 1)
                                for after in ('retry', 'stopped')])
        # a reason or code outside the fixed lists never goes
        receipt.update(error='private_code', reason='private reason', error_phase='private')
        self.store.decide(self.sid, 'retry', '', 'try', 'dashboard')
        self.app.preparation_step(fail)
        self.app.preparation_step(fail)
        with self.store.connect() as db:
            kinds = {r[0] for r in db.execute('SELECT kind FROM error_feed')}
        self.assertEqual(kinds, {'runtime_error.repeated_tool_error', 'runtime_error'})

    def test_three_overloads_restart_and_success_keep_the_normal_retry_budget(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with pinned('2026-12-01T12:00:00Z') as pin, self.assertLogs('personal-assistant', 'WARNING') as logs:
            self.step()
            session = self.prep()['session_job_id']
            for count, delay in enumerate((5, 20, 60), 1):
                self.step(OVERLOADED)
                job = self.prep()
                self.assertEqual((job['status'], job['auto_retries'], job['retries_spent']), ('queued', 0, 0))
                self.assertEqual(dt.datetime.fromisoformat(job['retry_at']), pin.at + dt.timedelta(seconds=delay))
                if count == 1:
                    self.store = self.open_store()
                    self.app = self.open_app(self.store)
                    expected = 'OpenAI is overloaded right now. I’ll carry on as soon as it answers.'
                    self.assertEqual(self.card()['preparation_hold']['note'], expected)
                    self.assertIn(expected, card({**self.card(), 'preparation_provider_wait': job['provider_wait']}))
                    self.app.card_chat_gateway = lambda _: {'messages': []}
                    self.assertEqual(self.app.card_chat(self.sid)['status_note'], expected)
                pin.move(seconds=delay-1)
                self.step()
                self.assertEqual(len(self.starts()), count)
                pin.move(seconds=1)
                self.step()
            self.store.prepare(self.sid, 'Draft ready.', self.prep()['job_id'])
            self.step('ok')
        self.assertEqual((self.prep()['status'], self.prep()['retries_spent']), ('done', 0))
        self.assertEqual({r['session_job_id'] for r in self.starts()}, {session})
        self.assertEqual(len({r['job_id'] for r in self.starts()}), 4)
        self.assertEqual(sum('after=retry reason=provider_overloaded' in line for line in logs.output), 3)
        self.assertNotIn('private text', '\n'.join(logs.output))

    def test_at_six_hours_even_an_overdue_wait_closes_without_starting_another_run(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with pinned('2026-12-01T12:00:00Z') as pin:
            deadline = pin.at + dt.timedelta(hours=6)
            service_error = {**OVERLOADED, 'reason': 'provider_error', 'served_model': 'custom/example'}
            for n, delay in enumerate((5, 20, 60, 120, 300)):
                self.assertTrue(self.run_fails(service_error))
                self.assertEqual(dt.datetime.fromisoformat(self.prep()['retry_at']), pin.at + dt.timedelta(seconds=delay))
                if n < 4:
                    pin.move(seconds=delay)
            self.assertEqual(self.card()['preparation_hold']['note'], 'The AI service isn’t responding right now. I’ll carry on as soon as it answers.')
            pin.move(seconds=(deadline-pin.at).total_seconds())
            self.assertFalse(self.run_fails())
            job = self.prep()
            self.assertEqual((job['status'], job['retries_spent']), ('blocked', 0))
            self.assertIn('Try again', job['reason'])
            self.assertEqual(len(self.starts()), 5)

    def test_a_draft_nobody_asked_for_gives_the_service_its_minute(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with pinned('2026-12-01T12:00:00Z') as pin:
            self.step()
            with self.store.connect() as db:
                db.execute('UPDATE suggestions SET early=1 WHERE id=?', (self.sid,))
                job = dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone())
                for delay in (60, 120, 300, 900, 900):
                    self.app.wait_for_provider(db, job, OVERLOADED)
                    job = dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone())
                    self.assertEqual(dt.datetime.fromisoformat(job['retry_at']), pin.at + dt.timedelta(seconds=delay))
                    wait = json.loads(job['provider_wait'])
                    job['provider_wait'] = json.dumps({**wait, 'step': wait.get('step', 0) + 1})  # as its next start counts it

    def test_a_known_fallback_takes_over_once_and_keeps_uncertain_send_history(self):
        model = self.data / 'openclaw.json'
        model.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/example',
                                                                      'fallbacks': ['azure-openai/example']}}}}))
        self.app.config['openclaw_config'] = str(model)
        self.app.observe_fallback({'status': 'ok', 'served_model': 'azure-openai/example'})
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with pinned('2026-12-01T12:00:00Z') as pin:
            self.step()
            old = self.prep()['job_id']
            send = {'call_id': 'send', 'tool': 'browser', 'params': {'action': 'click', 'ref': 'send'}, 'sends': True}
            self.assertTrue(self.app.action('preparation_tool_intent', {**send, 'job_id': old})['active'])
            self.step(OVERLOADED)  # send may have gone through; its tool result was lost
            self.step()  # no clock advance: the known fallback goes now
            start = self.starts()[-1]
            self.assertEqual((start['provider'], start['model'], start['session_job_id']), ('azure-openai', 'example', old))
            new = start['job_id']
            self.assertFalse(self.app.action('preparation_tool_intent', {**send, 'job_id': new})['active'])
            history = self.app.action('preparation_history', {'job_id': new})
            self.assertIn('uncertain', history['history'])
            self.assertIn('send', history['history'])
            self.assertIn('Do not repeat an external step', start['message'])
            failed = {**OVERLOADED, 'served_model': 'azure-openai/example'}
            self.app.observe_fallback(failed)
            self.step(failed)
            self.step()
            self.assertEqual(len(self.starts()), 2)
            pin.move(minutes=1)
            self.step()
            self.assertEqual(len(self.starts()), 3)
            self.assertNotIn('provider', self.starts()[-1])
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT count(*) FROM preparation_calls WHERE tool=\'browser\'').fetchone()[0], 1)

    def test_a_send_saved_before_the_provider_error_is_not_queued_again(self):
        self.app.config['accounts'] = [{'id': 'work', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@example.com'}]
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.step()
        draft = {'kind': 'email', 'account_id': 'work', 'to': ['person@example.com'], 'subject': 'Subject', 'body': 'Exact approved draft.'}
        args = {'suggestion_id': self.sid, 'next_action': draft, 'outcome': 'needs_you', 'needs': 'approve the send'}
        self.app.action('prepare', {**args, 'job_id': self.prep()['job_id'], 'body': 'Draft ready.'})
        self.step('ok')
        self.store.decide(self.sid, 'other', 'Send it now', 'chat-send', 'dashboard')
        self.step()
        job = self.prep()
        saved = self.app.action('prepare', {**args, 'job_id': job['job_id'], 'body': 'Approved to send.',
                                          'send_now': True, 'note_kind': 'new_ask'})
        self.assertEqual(saved['send'], {'status': 'queued'})
        # The model's next request failed while its approved send was already in the outbox.
        self.app.preparation_run_step(job, lambda _: OVERLOADED)
        self.due()
        self.step()
        self.assertEqual((self.prep()['status'], len(self.starts())), ('done', 2))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM action_jobs WHERE suggestion_id=?', (self.sid,)).fetchone()[0], 1)

    def test_due_provider_waits_share_preparation_pacing(self):
        second = self.store.suggest('task:second', 'Prepare another draft', 'I can draft this too.', [1])['id']
        for n, sid in enumerate((self.sid, second)):
            self.store.decide(sid, 'accept', '', 'accept-' + str(n), 'dashboard')
        with pinned('2026-12-01T12:00:00Z') as pin:
            self.step()
            self.assertEqual(len(self.starts()), 2)
            self.step(OVERLOADED)
            pin.move(minutes=1)
            self.step()
            self.assertEqual(len(self.starts()), 3)
            self.step('pending')
            self.assertEqual(len(self.starts()), 4)

    def test_a_provider_wait_can_use_a_fallback_as_soon_as_its_check_passes(self):
        model = self.data / 'openclaw.json'
        model.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/example',
                                                                      'fallbacks': ['azure-openai/example']}}}}))
        self.app.config['openclaw_config'] = str(model)
        checks = []
        self.app._fallback_health = model_fallback.Health(lambda config, ref: checks.append(ref) or True)
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with pinned('2026-12-01T12:00:00Z'):
            self.assertIsNone(self.app.check_fallback())
            self.assertTrue(self.run_fails(OVERLOADED))
            self.step()
            self.assertEqual(len(self.starts()), 1)
            self.assertEqual(self.app.check_fallback(), 'azure-openai/example')
            self.step()
            self.assertEqual(checks, ['azure-openai/example'])
            self.assertEqual(self.starts()[-1]['provider'], 'azure-openai')

    def test_a_sign_in_the_ai_cant_use_is_logged_but_never_reported(self):
        # Claude Code's sign-in lapsed: the owner's to fix (Needs you says it), not a bug in the error reports
        receipt = {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', 'reason': 'auth_failed'}
        fail = lambda r: {'status': 'admitted'} if r['action'] == 'start' else receipt
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        with self.assertLogs('personal-assistant', 'WARNING') as logs:
            self.app.preparation_step(fail)
            self.app.preparation_step(fail)
        self.assertTrue(any('reason=auth_failed' in line for line in logs.output), logs.output)
        self.assertEqual(self.counted(), [])

    def counted(self):
        with self.store.connect() as db:
            error_feed.ensure(db)
            return [r[0] for r in db.execute("SELECT kind FROM error_feed WHERE source='job'")]

    def running(self):
        self.setUp()
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.step()
        self.assertEqual(self.prep()['status'], 'running')
        return self.prep()

    def test_a_run_somebody_ended_is_no_failure(self):
        owner = {'stop': lambda: self.app.action('chat_stop', {'suggestion_id': self.sid}, owner_dashboard=True),
                 'change': lambda: self.store.decide(self.sid, 'other', 'Make it shorter', 'own', 'dashboard'),
                 'dismiss': lambda: self.store.decide(self.sid, 'reject', '', 'own', 'dashboard'),
                 'done': lambda: self.store.decide(self.sid, 'complete', '', 'own', 'dashboard')}
        # pressed while the status check was on its way, whatever it then says
        for name, status in (('stop', 'aborted'), ('stop', 'error'), ('change', 'aborted'), ('dismiss', 'lost'), ('done', 'error')):
            with self.subTest(name=name, status=status):
                job = self.running()
                self.app.card_chat_gateway = lambda *args, **kwargs: {'messages': []}
                asked = []

                def runner(request):
                    asked.append(request['action'])
                    owner[name]()
                    return {'status': status}
                self.app.preparation_run_step(job, runner)
                now = self.prep()
                self.assertEqual(asked, ['status'])
                self.assertTrue(now['job_id'] != job['job_id'] or now['status'] not in ('starting', 'running'))
                self.app.preparation_step(lambda r: {'status': 'aborted'} if r['action'] == 'stop' else {'status': 'admitted'})
                self.assertEqual(self.counted(), [])
        self.running()  # ended in OpenClaw itself, or by a restart: tried again as before, not counted
        self.step('aborted')
        self.assertEqual((self.prep()['status'], self.prep()['error']), ('queued', 'ai_run_interrupted'))
        self.assertEqual(self.counted(), [])
        self.running()
        self.step('error')
        self.assertEqual(self.counted(), ['runtime_error'])  # and a real failure is

    def test_a_refused_key_says_so(self):
        # 2026-12: a key that was withdrawn read as "often a model timeout or overload"
        refused = {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', 'reason': 'auth_failed'}
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.assertTrue(self.run_fails(refused))
        self.due()
        self.assertTrue(self.run_fails(refused))
        self.assertEqual((self.prep()['status'], self.prep()['reason']), ('blocked', 'Your AI service refused your key or sign-in. Check it in Settings, Model, then tap Try again.'))
        self.assertNotIn('overload', self.prep()['details'])

    def test_the_owners_try_again_runs_once_and_something_new_brings_new_retries(self):
        # 2026-11-18: each Try again ran, ended within a minute without a result, and was retried by itself the same way
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.assertTrue(self.run_fails('error'))
        self.due()
        self.assertTrue(self.run_fails('ok'))  # its retry ended without a result too
        self.assertEqual((self.prep()['status'], self.prep()['retries_spent']), ('blocked', 1))
        self.store.decide(self.sid, 'retry', '', 'try-0', 'dashboard')
        self.assertTrue(self.run_fails('ok'))
        self.assertEqual((self.prep()['status'], self.prep()['retries_spent']), ('queued', 2))  # the last automatic retry left
        self.due()
        self.assertTrue(self.run_fails('ok'))
        self.assertEqual(self.prep()['reason'], 'I tried twice but couldn’t finish this. Tap Try again, or change the request.')
        for n in (1, 2):
            self.store.decide(self.sid, 'retry', '', f'try-{n}', 'dashboard')
            self.assertTrue(self.run_fails('ok'))  # the owner's Try again always runs
            job = self.prep()
            self.assertEqual(job['status'], 'blocked')  # with no automatic retry behind it
            self.assertEqual(job['reason'], 'This didn’t finish. Tap Try again, or change the request.')
            self.due()
            self.step()
        self.assertEqual(len(self.runs()), 6)  # Do it and its retry, Try again and its retry, two more Try agains
        self.store.decide(self.sid, 'other', 'Use the shorter version', 'chat-new', 'dashboard')  # new words: new retries
        self.assertTrue(self.run_fails('error'))
        self.assertEqual((self.prep()['status'], self.prep()['retries_spent']), ('queued', 1))

    def test_a_run_lost_at_the_deadline_is_retried_once_after_a_pause(self):
        # 2026-11-20: runs lost after 35 minutes were retried at once and again on every release
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        for _ in range(2):
            self.step()
            with self.store.connect() as db:
                db.execute('UPDATE preparations SET started_at=?', (ago(hours=1),))
            self.step('pending')  # overdue: stopped, confirmed ended
            self.step()
            self.due()
        self.assertEqual(len(self.starts()), 2)  # the run and its one retry
        job = self.prep()
        self.assertEqual((job['status'], job['error'], job['retries_spent']), ('blocked', 'completion_unconfirmed', 1))
        self.store.decide(self.sid, 'retry', '', 'try', 'dashboard')  # the owner's Try again, lost the same way
        self.step()
        with self.store.connect() as db:
            db.execute('UPDATE preparations SET started_at=?', (ago(hours=1),))
        self.step('pending')
        self.assertEqual(self.prep()['reason'], 'This is taking too long. I’ll stop that run and try once more.')  # one left
        self.step()
        self.due()
        self.step()
        self.assertEqual((len(self.starts()), self.prep()['retries_spent']), (4, 2))
        with self.store.connect() as db:
            db.execute('UPDATE preparations SET started_at=?', (ago(hours=1),))
        self.step('pending')
        self.step()
        self.due()
        for _ in range(3):
            self.step()
        self.assertEqual((len(self.starts()), self.prep()['status']), (4, 'blocked'))

    def test_every_run_records_why_it_started_from_its_first_moment(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.step()
        first = self.runs()[0]
        self.assertEqual(json.loads(first['basis']), {'kind': 'doit', 'approval': 'click'})  # before any tool call
        self.step('ok')  # ended without a tool call or a result (2026-11-18)
        self.due()
        self.step()
        self.step('error')
        retry = self.runs()[1]
        self.assertEqual(json.loads(retry['basis']), {'kind': 'doit', 'approval': 'click', 'retry': 'auto'})
        self.store.decide(self.sid, 'other', 'Make it shorter', 'chat-1', 'dashboard')
        self.step()
        self.assertEqual(json.loads(self.runs()[2]['basis'])['kind'], 'chat')
        self.assertEqual([r for r in self.runs() if r['basis'] is None], [])

    def snooze_and_wake(self, news=False):
        """The owner snoozes the to-do while it shows as being worked on; with `news` something new comes in for it while
        it sleeps (kept on it without waking it); then the snooze is over."""
        self.store.decide(self.sid, 'snooze', '', 'later', 'dashboard', snooze_hours=1)
        if news:
            with self.store.connect() as db:
                db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('update:new',?,'update','A later message was added','assistant',?)",
                           (self.sid, timeutil.now()))
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET snoozed_until=? WHERE id=?", (ago(minutes=1), self.sid))
        self.assertEqual(self.store.wake_snoozed(), 1)
        self.assertEqual(self.card()['status'], 'accepted')

    def prepared_while_accepted(self):
        """A finished preparation on a to-do that still shows as taken on (Do it, its result saved)."""
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.step()
        self.store.prepare(self.sid, 'Draft ready.', self.prep()['job_id'])
        self.step('ok')
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='accepted' WHERE id=?", (self.sid,))
        self.assertEqual((self.prep()['status'], len(self.runs())), ('done', 1))

    def test_a_to_do_waking_from_its_snooze_with_nothing_new_keeps_its_preparation(self):
        self.prepared_while_accepted()
        self.snooze_and_wake()
        self.step()
        self.step()
        self.assertEqual((self.prep()['status'], len(self.runs()), len(self.starts())), ('done', 1, 1))

    def test_a_to_do_waking_with_something_new_is_prepared_again_with_what_allowed_it(self):
        self.prepared_while_accepted()
        self.snooze_and_wake(news=True)
        self.step()
        self.assertEqual((len(self.runs()), len(self.starts())), (2, 2))
        self.assertEqual(json.loads(self.runs()[1]['basis']), {'kind': 'doit', 'approval': 'click', 'resumed': 'snooze'})

    def test_a_to_do_waking_without_a_finished_preparation_is_prepared_as_before(self):
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.snooze_and_wake()  # snoozed before its run started: that run was stopped
        self.step()
        self.assertEqual((len(self.runs()), len(self.starts())), (1, 1))
        self.assertEqual(json.loads(self.runs()[0]['basis']), {'kind': 'doit', 'approval': 'click', 'resumed': 'snooze'})


if __name__ == '__main__':
    unittest.main()
