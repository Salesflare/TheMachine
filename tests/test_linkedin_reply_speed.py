"""Inbox approval, immediate pickup and the public outbox states; no real provider calls."""
import json
import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

from machine.app import action_runs
from machine.main import App, Store
import next_actions
from timeutil import now

ACCOUNT = {'id': 'li', 'service': 'linkedin', 'boundary': 'work', 'transport': 'linkedin-inbox'}
CONVERSATION = 'urn:li:msg_conversation:(urn:li:fsd_profile:SELF,2-THREAD==)'


def setup(folder, protect=False):
    app = object.__new__(App)
    app.store = Store(Path(folder) / 'events.sqlite', protect=protect)
    app.config = {'accounts': [ACCOUNT]}
    app.store.config = app.config
    app.store.accounts = app.config['accounts']
    app.stop = threading.Event()
    app.reply_wake = threading.Event()
    app.store.commit_page('li', {}, [{
        'account_id': 'li', 'source_id': 'inbox-fixture', 'kind': 'linkedin.message', 'occurred_at': now(),
        'title': 'Fixture conversation', 'body': 'Are you free?',
        'metadata': {'conversation_id': CONVERSATION, 'chat_name': 'Fixture conversation', 'from_me': False,
                     'sender_display': 'Fixture contact'}, 'deleted': False,
    }])
    with app.store.connect() as db:
        event = db.execute('SELECT id FROM events').fetchone()[0]
    return app, event


def approve(app, event, key, text, later=None):
    began = time.monotonic()
    reply = app.action('message_reply_send', {'event': event, 'body': text}, owner_dashboard=True)
    args = {**reply, 'approval_id': key, **({'later': later} if later else {})}
    app.action('confirm_action', args, owner_dashboard=True)
    return args, began


def jobs(app):
    with app.store.connect() as db:
        return [dict(row) for row in db.execute('SELECT * FROM action_jobs ORDER BY created_at,rowid')]


class Wake(unittest.TestCase):
    def test_approval_wakes_an_idle_worker_and_normal_worker_leaves_the_job_to_it(self):
        with tempfile.TemporaryDirectory() as folder:
            app, event = setup(folder)
            sleeping, sent = threading.Event(), threading.Event()

            class Watch(threading.Event):
                def wait(self, timeout=None):
                    sleeping.set()
                    return super().wait(timeout)

            class Transport:
                def preflight(self, action):
                    pass

                def send(self, action, job):
                    sent.set()
                    return {'message_id': 'urn:li:msg_message:RECEIPT'}

            app.reply_wake = Watch()
            action_step = app.action_step
            app.action_step = lambda **kwargs: action_step(Transport(), **kwargs)
            thread = threading.Thread(target=app.reply_worker, daemon=True)
            thread.start()
            try:
                self.assertTrue(sleeping.wait(3), 'worker reached its idle wait')
                args, _ = approve(app, event, 'fixture-approve', 'I am free.')
                self.assertTrue(sent.wait(3), 'approval woke the worker without a timer')
                self.assertIsNone(action_step(Transport(), replies=False))
            finally:
                app.stop.set()
                app.reply_wake.set()
                thread.join(5)
            self.assertEqual([row['status'] for row in jobs(app)], ['sent'])
            reply = app.action('message_reply_status', args, owner_dashboard=True)
            self.assertEqual(reply['state'], 'sent')

    def test_a_busy_reply_stays_at_the_head_and_automated_jobs_stay_in_the_normal_lane(self):
        with tempfile.TemporaryDirectory() as folder:
            app, event = setup(folder, protect=True)
            self.assertTrue(app.store.protected)
            auto = app.action('message_reply_send', {'event': event, 'body': 'Automated fixture'}, owner_dashboard=True)
            app.store.confirm_action(auto['suggestion_id'], auto['revision'], 'fixture-auto', 'auto:fixture')
            approve(app, event, 'fixture-first', 'First')
            approve(app, event, 'fixture-next', 'Second')
            sent = []

            class Transport:
                def preflight(self, action):
                    pass

                def send(self, action, job):
                    sent.append(action['body'])
                    return {'not_sent': True} if len(sent) == 1 else {'message_id': 'urn:li:msg_message:' + job['id']}

            transport = Transport()
            self.assertEqual(app.action_step(transport, replies=True), 'waiting')
            self.assertEqual(app.action_step(transport, replies=True), 'waiting')
            self.assertEqual(sent, ['First'])
            with app.store.connect() as db:
                db.execute('UPDATE action_jobs SET retry_at=NULL WHERE approval_id=?', ('fixture-first',))
            self.assertEqual(app.action_step(transport, replies=True), 'sent')
            self.assertEqual(app.action_step(transport, replies=True), 'sent')
            self.assertIsNone(app.action_step(transport, replies=True))
            self.assertEqual(app.action_step(transport, replies=False), 'sent')
            self.assertEqual(sent, ['First', 'First', 'Second', 'Automated fixture'])


def browser_case():
    """Runner for test_linkedin_reply_browser.mjs; the provider and browser profile are throwaway."""
    class Log:
        @staticmethod
        def info(message, *args):
            print(message % args, file=sys.stderr)

    action_runs.LOG = next_actions.LOG = Log()
    with tempfile.TemporaryDirectory() as folder:
        app, event = setup(folder)
        transport = next_actions.ActionTransport(None, next_actions.LinkedInTransport(app.config))
        test_case = os.environ['LINKEDIN_REPLY_TEST_CASE']
        baseline = test_case == 'before'
        stamps = {}
        took = []
        if test_case == 'reader':
            # An actual read has the regular reader tab guard while the reply uses its own.
            read = Path(os.environ['LINKEDIN_REPLY_TEST_READING'])
            until = time.monotonic() + 10
            while not read.exists() and time.monotonic() < until:
                time.sleep(.02)
            assert read.exists(), 'the background history request did not start'

        do_step = app.action_step

        def step(**kwargs):
            start = time.monotonic()
            result = do_step(transport, **kwargs)
            if result in ('sent', 'uncertain', 'blocked', 'failed'):
                row = jobs(app)[len(took)]
                took.append({'outcome': result, 'from_press_ms': round((time.monotonic() - stamps[row['suggestion_id']]) * 1000),
                             'step_ms': round((time.monotonic() - start) * 1000)})
                if len(took) == (2 if test_case in ('before', 'after', 'reader') else 1):
                    app.stop.set()
            return result

        app.action_step = step
        count = 2 if test_case in ('before', 'after', 'reader') else 1
        for i in range(count):
            args, stamp = approve(app, event, f'fixture-{i}', f'Fixture reply {i+1}')
            stamps[args['suggestion_id']] = stamp
        if baseline:
            # Old worker cadence; maintenance is idle here, to measure the minimum path without unrelated work.
            while not app.stop.wait(3):
                step()
        else:
            app.reply_worker()
        if test_case == 'uncertain':
            row = jobs(app)[0]
            action = json.loads(row['payload'])
            assert row['status'] == 'uncertain'
            # Simulate the same approved job being delivered again, even if the worker lost its saved status.
            assert transport.linkedin.send_reply(action, row) == {}
            with app.store.connect() as db:
                db.execute('UPDATE action_jobs SET retry_at=NULL WHERE id=?', (row['id'],))
            do_step(transport, replies=False)
            assert jobs(app)[0]['status'] == 'uncertain'
        print(json.dumps(took))


if __name__ == '__main__':
    if sys.argv[1:] == ['--browser']:
        browser_case()
    else:
        unittest.main()
