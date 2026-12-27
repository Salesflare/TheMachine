"""A Do it in our own engine that has to wait for Slack: told `reading` it ends its turn, the to-do stays Preparing, and once
Slack has read the conversation the app carries the run on in the same session, which saves once (sync.py resume_slack_reads)."""
import json
import time
import unittest

import test_own_loop
import test_slack_read_now as slack
from machine import main
from machine.app import sync as app_sync
from machine.sources import slack as slack_source
from test_own_loop import FakeModel, calls, says

GROUP = 'G0TEAMA001'


class SlackWait(test_own_loop.Base):
    def setUp(self):
        super().setUp()
        slack_source.READ_NOW.clear()
        self.addCleanup(slack_source.READ_NOW.clear)

    def machine(self, fake):
        given = self.app(fake).config
        # a real model's room: in Base's small one a run that goes on is folded into notes, which isn't what this is about
        listed = self.folder / 'openclaw.json'
        listed.write_text(listed.read_text().replace('"contextWindow": 40000', '"contextWindow": 200000'))
        store = main.Store(self.folder / 'events.sqlite')
        store.accounts = slack.Base.accounts
        store.config = {**given, 'accounts': store.accounts, 'prepare_ahead': False, 'database': str(self.folder / 'events.sqlite'), 'engine': self.program}
        (self.folder / 'skills-catalog.json').write_text('{"skills": []}')  # OpenClaw's list: until it is there, a to-do goes to OpenClaw
        now = time.time()
        store.commit_page('work-slack', {'mode': 'incremental', 'phase': 'scan', 'index': 0, 'after': f'{now - 7 * slack.DAY:.6f}', 'next_discovery': now + slack.DAY, 'titles_named': True, 'channels': [
            {'id': GROUP, 'name': 'mpdm-team-1', 'type': 'group', 'threads': [], 'last_scan': f'{now - slack.DAY:.6f}', 'due': now + slack.DAY, 'next_full': now + slack.DAY}]}, [])
        self.slack = slack.Fake({GROUP: [{'type': 'message', 'ts': f'{now - 30:.6f}', 'user': 'U0SAM00002', 'text': 'We agreed on 900 euro.'}]})
        store.commit_page('work-gmail', {}, [{'account_id': 'work-gmail', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': 'The price', 'body': 'What price did you agree on?',
                                              'metadata': {'from': 'Jonas <jonas@halvorsen.example>', 'thread_id': 't1'}, 'deleted': False}])
        return self.started(store)

    def started(self, store):
        """The app on this database, as after a start."""
        app = object.__new__(main.App)
        app.store, app.config = store, store.config
        self.addCleanup(lambda: app.own_loop() and app.own_loop().engine.close())
        return app

    def row(self, app, sid):
        with app.store.connect() as db:
            return dict(db.execute('SELECT p.*,r.slack_resume_at FROM preparations p JOIN preparation_runs r ON r.job_id=p.job_id WHERE p.suggestion_id=?', (sid,)).fetchone())

    def steps(self, app, until):
        for _ in range(600):
            app.preparation_step(app.preparation_gateway)
            if until():
                return
            time.sleep(0.02)
        self.fail('never came')

    def test_it_waits_and_goes_on_once(self):
        for restart in (False, True):
            with self.subTest(restart=restart):
                self.tearDown()
                self.setUp()
                self.waits(restart)

    def waits(self, restart):
        def saves(handler, body):
            result = json.loads([i for i in body['input'] if i['type'] == 'function_call_output'][-1]['output'])
            self.assertEqual(result['status'], 'read')
            return [calls('prepare', 3, suggestion_id=sid, job_id=self.row(app, sid)['job_id'], body='They agreed on **900 euro**.', outcome='answered')]
        fake = FakeModel([calls('slack_read', 1, channel=GROUP)], [says('Slack is still reading; I end my turn.')], [calls('slack_read', 2, channel=GROUP)], saves)
        app = self.machine(fake)
        with app.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='m1'").fetchone()['id']
        sid = app.action('suggest', {'dedupe_key': 'price', 'title': 'Send Jonas the price', 'body': 'He asks.', 'event_ids': [event]})['id']
        app.store.decide(sid, 'accept', '', 'click-' + sid, 'dashboard')
        ended = lambda: self.ran(app) == [('ok',)]
        self.steps(app, ended)
        for _ in range(3):
            app.preparation_step(app.preparation_gateway)
        waiting = self.row(app, sid)
        first = waiting['job_id']
        self.assertEqual((waiting['status'], waiting['error'], waiting['retries_spent'], waiting['auto_retries']), ('running', None, 0, 0))  # Preparing: not blocked, not tried again
        self.assertIsNotNone(waiting['slack_resume_at'])
        self.assertEqual((len(fake.asked), app.resume_slack_reads()), (2, []))
        if restart:
            app.own_loop().engine.close()
            slack_source.READ_NOW.clear()
            app = self.started(app.store)
            app.preparation_step(app.preparation_gateway)
            self.assertEqual((self.row(app, sid)['status'], self.row(app, sid)['job_id']), ('running', first))
            self.assertEqual(app.resume_slack_reads(), [])  # it asks for the read again
        app_sync.sync_slack(app.store, {}, slack.SLACK, self.slack)
        self.steps(app, lambda: self.ran(app) == [('ok',), ('ok',)] and self.row(app, sid)['status'] not in ('queued', 'starting', 'running'))
        after = self.row(app, sid)
        self.assertEqual((after['status'], after['session_job_id'], after['retries_spent']), ('done', first, 0))
        self.assertNotEqual(after['job_id'], first)
        self.assertIsNone(after['slack_resume_at'])
        told = json.dumps(fake.asked[2]['input'])
        self.assertIn('Slack has read the conversations this run waited for', told)
        self.assertIn('I end my turn', told)  # the same session
        self.assertEqual(len(fake.asked), 4)
        with app.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM preparations WHERE status='done'").fetchone()[0], 1)

    def ran(self, app):
        with app.store.connect() as db:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE name='runtime_runs'").fetchone():
                return []
            return [tuple(r) for r in db.execute('SELECT status FROM runtime_runs ORDER BY at,rowid')]


if __name__ == '__main__':
    unittest.main()
