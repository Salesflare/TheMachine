"""Inbox approval, immediate pickup and the public outbox states; no real provider calls."""
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

from machine.app import action_runs
from machine.main import App, Store
import next_actions
from integrations import linkedin_inbox as reader
from test_browser_cdp import FakeBrowser
from machine.timeutil import now

ACCOUNT = {'id': 'li', 'service': 'linkedin', 'boundary': 'work', 'transport': 'linkedin-inbox'}
CONVERSATION = 'urn:li:msg_conversation:(urn:li:fsd_profile:SELF,2-THREAD==)'


def setup(folder, protect=False):
    app = object.__new__(App)
    app.store = Store(Path(folder) / 'events.sqlite', protect=protect)
    app.config = {'accounts': [ACCOUNT]}
    app.store.config = app.config
    app.store.accounts = app.config['accounts']
    app.stop = threading.Event()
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

            app.reply_wakes[True] = Watch()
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
                app.reply_wakes[True].set()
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

    def test_a_held_follow_up_lets_other_conversations_go_and_keeps_its_own_in_order(self):
        with tempfile.TemporaryDirectory() as folder:
            app, event = setup(folder)
            app.store.commit_page('li', {}, [{
                'account_id': 'li', 'source_id': 'other-fixture', 'kind': 'linkedin.message', 'occurred_at': now(),
                'title': 'Other conversation', 'body': 'And you?', 'deleted': False,
                'metadata': {'conversation_id': CONVERSATION.replace('THREAD', 'OTHER'), 'chat_name': 'Other conversation', 'from_me': False,
                             'sender_display': 'Other contact'}}])
            with app.store.connect() as db:
                other = db.execute("SELECT id FROM events WHERE source_id='other-fixture'").fetchone()[0]
            approve(app, event, 'held', 'Follow-up')
            approve(app, event, 'behind', 'Behind it')
            approve(app, other, 'free', 'Other')
            held_job, sent, holding = jobs(app)[0]['id'], [], [True]

            class Transport:
                def preflight(self, action):
                    pass

                def send(self, action, job):
                    sent.append(action['body'])
                    return {'message_id': 'urn:li:msg_message:' + job['id']}

            later = '2999-01-01T00:00:00+00:00'
            for rule in ('held_until', 'paused_send'):
                holding[0] = True
                with patch.object(action_runs.follow_ups, rule, lambda db, job, at: later if holding[0] and job == held_job else None):
                    if rule == 'held_until':
                        self.assertEqual(app.action_step(Transport(), replies=True), 'sent')
                    self.assertEqual(sent, ['Other'])
                    self.assertEqual([app.action_step(Transport(), replies=True) for _ in range(3)], ['waiting'] * 3)
            self.assertEqual([app.action_step(Transport(), replies=True) for _ in range(3)], ['sent', 'sent', None])  # as soon as it ends
            self.assertEqual(sent, ['Other', 'Follow-up', 'Behind it'])


class WarmTab(unittest.TestCase):
    cdp = 'http://127.0.0.1:19001'
    native = 'NATIVE123'

    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(reader, 'CDP', ''))
        self.enterContext(patch.object(reader, 'PROFILE', 'openclaw'))
        self.enterContext(patch.object(reader, 'OPEN_TABS', Path(folder) / 'tabs'))
        self.enterContext(patch.object(reader, 'SENDS_LOG', Path(folder) / 'sends.jsonl'))
        self.config = Path(folder) / 'config.json'
        self.browser = {'profiles': {'openclaw': {'cdpPort': 19001}}}
        self.config.write_text(json.dumps({'browser': self.browser}))
        self.enterContext(patch.dict(os.environ, {'OPENCLAW_CONFIG_PATH': str(self.config),
                                                  'LINKEDIN_INBOX_REPLY_CDP': self.cdp,
                                                  'OPENCLAW_PROFILE': '', 'OPENCLAW_GATEWAY_PORT': ''}))
        self.lease = self.enterContext(patch.object(reader, 'lease', return_value=subprocess.CompletedProcess([], 0)))
        self.calls, self.cdp_calls, self.tabs = [], [], {'OWNER': reader.NEUTRAL_URL}
        self.opened = 0
        self.available = True
        self.close_fails = False
        self.gateway_error = ''
        self.result = {'sent': 'sent', 'messageUrn': 'urn:li:msg_message:FIXTURE'}
        self.direct = self.enterContext(patch.object(reader.browser_cdp, 'evaluate', return_value=self.result))
        self.real_cdp = {name: getattr(reader.browser_cdp, name) for name in ('_http', 'open_background_tab', 'Session', 'navigate', 'close_tab')}
        self.probe = self.enterContext(patch.object(reader.browser_cdp, 'Session', side_effect=self.session))
        for name, fn in (('_http', self.inventory), ('open_background_tab', self.open),
                         ('navigate', self.navigate), ('close_tab', self.close)):
            self.enterContext(patch.object(reader.browser_cdp, name, side_effect=fn))
        self.enterContext(patch.object(reader.subprocess, 'run', side_effect=self.gateway))
        self.enterContext(patch.object(reader.time, 'sleep', side_effect=AssertionError('fixed wait in reply')))

    @contextmanager
    def session(self, address, target, *, timeout):
        self.assertEqual(address, self.cdp)
        if not self.available or target not in self.tabs:
            raise reader.browser_cdp.CdpError('not found')

        class Page:
            def call(_, method):
                self.assertEqual(method, 'Target.getTargetInfo')
                return {'targetInfo': {'targetId': target, 'type': 'page', 'url': self.tabs[target]}}

        yield Page()

    def new_tab(self, url):
        self.opened += 1
        target = self.native + str(self.opened)
        self.tabs[target] = url
        return target

    def inventory(self, base, path, *, timeout):
        self.assertEqual((base, path, timeout), (self.cdp, '/json/list', 2))
        self.cdp_calls.append('list')
        if not self.available:
            raise reader.browser_cdp.CdpError('not reachable')
        return [{'id': target, 'type': 'page', 'url': url} for target, url in self.tabs.items()]

    def open(self, base, url, *, rows, timeout):
        self.assertEqual(base, self.cdp)
        self.assertTrue(url.startswith('about:blank#the-machine-'))
        self.cdp_calls.append('open')
        return self.new_tab(url)

    def navigate(self, base, target, url, *, timeout, wait_for_commit):
        self.assertEqual((base, url, timeout, wait_for_commit), (self.cdp, reader.NEUTRAL_URL, 15, True))
        self.cdp_calls.append('navigate')
        self.tabs[target] = url

    def close(self, base, target, *, timeout):
        self.assertEqual(base, self.cdp)
        self.cdp_calls.append('close')
        if self.close_fails:
            raise reader.browser_cdp.CdpError('could not close')
        del self.tabs[target]

    def gateway(self, command, **kwargs):
        self.assertEqual(command[:4], ['openclaw', 'browser', '--browser-profile', reader.PROFILE])
        args = tuple(command[4:])
        self.calls.append(args[1] if args[0] == '--json' else args[0])

        def reply(data):
            return subprocess.CompletedProcess(command, 0, json.dumps(data), '')

        def receipt(target, url):
            return {'targetId': target, 'tabId': 't1', 'url': url}  # no wsUrl in a headless receipt
        if args[:2] == ('--json', 'open'):
            return reply(receipt(self.new_tab(args[-1]), args[-1]))
        if args[:2] == ('--json', 'tabs'):
            return reply({'tabs': [receipt(target, url) for target, url in self.tabs.items()]})
        if args[0] == 'evaluate':
            self.assertIn(args[2], self.tabs)
            return subprocess.CompletedProcess(command, 1, '', self.gateway_error) if self.gateway_error else reply(self.result)
        if args[0] == 'close':
            if self.close_fails:
                return subprocess.CompletedProcess(command, 1, '', 'could not close')
            del self.tabs[args[1]]
            return reply({})
        self.fail(f'unexpected browser command: {args[:2]}')

    def reply(self, token, reused):
        timing = {}
        result = reader.reply_locked(token, CONVERSATION, 'Fixture', timing)
        self.assertEqual(timing['reused_tab'], reused)
        self.assertTrue({'tab_ms', 'lease_ms', 'release_ms'} <= timing.keys())
        return result

    def test_direct_cold_open_warm_reuse_and_reopen_when_gone(self):
        os.environ.pop('LINKEDIN_INBOX_REPLY_CDP')  # use the configured OpenClaw profile without a Machine override
        self.assertEqual(self.reply('first', 0), self.result)
        self.assertEqual(self.calls, [])
        self.cdp_calls.clear()
        self.assertEqual(self.reply('second', 1), self.result)
        self.assertEqual((self.cdp_calls, self.calls), ([], []), 'the warm reply needs neither inventory nor gateway')
        self.assertEqual(self.direct.call_count, 2)
        target = self.direct.call_args.args[1]
        self.assertEqual(target, self.native + '1')
        self.assertEqual(self.lease.call_count, 4, 'both use the normal lease')
        del self.tabs[target]
        self.assertEqual(self.reply('third', 0), self.result)
        self.assertEqual(self.opened, 2)
        self.assertIn('OWNER', self.tabs, 'do not adopt another tab even at the same URL')

    def test_implicit_default_profile_uses_the_managed_port(self):
        self.config.write_text('{}')
        os.environ.pop('LINKEDIN_INBOX_REPLY_CDP')
        self.assertEqual(reader.managed_reply_cdp(), 'http://127.0.0.1:18800')
        self.config.write_text(json.dumps({'gateway': {'port': 18989}}))
        self.assertEqual(reader.managed_reply_cdp(), 'http://127.0.0.1:19000')
        os.environ['OPENCLAW_GATEWAY_PORT'] = '18990'
        self.assertEqual(reader.managed_reply_cdp(), self.cdp)

    def test_policy_or_another_browser_profile_leaves_control_to_the_gateway(self):
        os.environ.pop('LINKEDIN_INBOX_REPLY_CDP')
        for config in (
            {'browser': {'ssrfPolicy': {}}},
            {'browser': {'cdpUrl': self.cdp}},
            {'browser': {'profiles': {'openclaw': {'cdpPort': 19001, 'attachOnly': True}}}},
            {'gateway': {'mode': 'remote'}},
        ):
            with self.subTest(config=config):
                self.config.write_text(json.dumps(config))
                self.assertEqual(reader.managed_reply_cdp(), '')
        self.config.write_text('{}')
        with patch.object(reader, 'PROFILE', 'another-account'):
            self.assertEqual(reader.managed_reply_cdp(), '')

    def test_gateway_opens_and_sends_once_if_devtools_cannot_open_or_navigate(self):
        class ColdBrowser(FakeBrowser):
            def answer(self, conn, status, body):
                if isinstance(body, dict) and body.get('id') == 'B2':
                    if fail_at == 'open':
                        del self.tabs['B2']
                        return super().answer(conn, status, {'error': 'could not create tab'})
                    self.crashed = True  # the new tab crashes before navigation can commit
                return super().answer(conn, status, body)

        for fail_at in ('open', 'navigate'):
            with self.subTest(fail_at=fail_at):
                browser = ColdBrowser(None)
                self.addCleanup(browser.stop)
                self.config.write_text(json.dumps({'browser': {'profiles': {
                    'openclaw': {'cdpPort': browser.server.getsockname()[1]},
                }}}))
                self.calls.clear()
                with (patch.object(reader, 'OPEN_TABS', reader.OPEN_TABS.with_name('tabs-' + fail_at)),
                      patch.multiple(reader.browser_cdp, **self.real_cdp),
                      patch.dict(os.environ, {'LINKEDIN_INBOX_REPLY_CDP': browser.base})):
                    self.assertEqual(self.reply(fail_at, 0), self.result)
                self.assertEqual(self.calls, ['open', 'evaluate'])
                self.direct.assert_not_called()
                attempted = [path.split('?')[0] for _, path, *_ in browser.calls if path.startswith('/json/')]
                self.assertEqual(attempted[:2], ['/json/list', '/json/new'])
                self.assertEqual(browser.tabs, {'A1': 'page'}, 'leave other tabs alone and close the failed one')
                writes = [json.loads(line) for line in reader.SENDS_LOG.read_text().splitlines()]
                self.assertEqual([row['result'] for row in writes if row['token'] == fail_at], ['intent', 'sent'])

    def test_gateway_starts_the_browser_when_direct_endpoint_is_down(self):
        self.available = False
        self.assertEqual(self.reply('first', 0), self.result)
        self.assertEqual(self.cdp_calls, ['list'])
        self.assertEqual(self.calls, ['open', 'evaluate'])
        self.direct.assert_not_called()
        self.available = True
        self.assertEqual(self.reply('second', 1), self.result)
        self.assertEqual(self.cdp_calls, ['list'])
        self.assertEqual(self.calls, ['open', 'evaluate'])
        self.direct.assert_called_once()

    def test_changed_endpoint_keeps_the_gateway_path(self):
        self.assertEqual(self.reply('first', 0), self.result)
        self.direct.reset_mock()
        self.browser['profiles']['openclaw']['cdpPort'] += 1
        self.config.write_text(json.dumps({'browser': self.browser}))
        self.assertEqual(self.reply('second', 1), self.result)
        self.assertEqual(self.calls, ['tabs', 'evaluate'])
        self.direct.assert_not_called()
        self.probe.assert_not_called()

    def test_disabled_evaluation_after_a_config_change_does_not_use_cached_devtools(self):
        self.assertEqual(self.reply('first', 0), self.result)
        self.direct.reset_mock()
        self.config.write_text(json.dumps({'browser': {**self.browser, 'evaluateEnabled': False}}))
        self.gateway_error = 'Error: act:evaluate is disabled by config (browser.evaluateEnabled=false).'
        self.assertEqual(self.reply('second', 1), {'sent': 'uncertain'})
        self.direct.assert_not_called()
        self.assertEqual(self.calls, ['tabs', 'evaluate'])

    def test_pending_open_for_selected_target_only_removes_the_marker(self):
        self.assertEqual(self.reply('first', 0), self.result)
        target = self.native + '1'
        self.tabs[target] += '#the-machine-selected'  # a tab originally opened through the gateway
        self.tabs['ORPHAN'] = reader.NEUTRAL_URL + '#the-machine-orphan'
        reader.remember_tab('pending:' + self.tabs[target], True, reader.reply_ledger())
        reader.remember_tab('pending:' + self.tabs['ORPHAN'], True, reader.reply_ledger())
        self.assertEqual(self.reply('second', 1), self.result)
        self.assertEqual(reader.reply_ledger().read_text(), target)
        self.assertEqual(self.cdp_calls, ['list', 'open', 'navigate', 'list', 'close'])
        self.assertEqual(self.calls, [])
        self.assertEqual(set(self.tabs), {target, 'OWNER'})
        self.assertEqual(self.reply('third', 1), self.result)
        self.assertEqual(self.direct.call_count, 3)

    def test_crashed_gateway_tab_is_invalidated_even_if_close_fails(self):
        self.available = False
        self.close_fails = True
        self.gateway_error = 'Error: page.evaluate: Page crashed'
        with patch.object(reader.sys, 'stderr'):
            self.assertEqual(self.reply('crashed', 0), {'sent': 'uncertain'})
        self.assertEqual(self.calls, ['open', 'evaluate', 'close'])
        self.assertEqual(reader.prior_send('crashed')['result'], 'intent')
        self.assertEqual(reader.reply_ledger().read_text(), '')
        self.gateway_error = ''
        self.assertEqual(self.reply('next', 0), self.result)
        self.assertEqual(self.calls, ['open', 'evaluate', 'close', 'open', 'evaluate'])
        self.assertIn('OWNER', self.tabs)

    def test_reply_candidate_honors_its_lock_and_browser_lease(self):
        with reader.tab_guard(reader.reply_ledger()), self.assertRaises(reader.Busy):
            self.reply('first', 0)
        self.lease.return_value = subprocess.CompletedProcess([], 3)
        with self.assertRaises(reader.Busy):
            self.reply('first', 0)
        self.assertEqual(self.calls, [])

    def test_no_evaluation_retry_when_context_is_lost(self):
        self.assertEqual(self.reply('first', 0), self.result)
        self.direct.reset_mock()
        self.direct.side_effect = reader.browser_cdp.CdpError('context destroyed')
        self.assertEqual(self.reply('test-token', 1), {'sent': 'uncertain'})
        self.direct.assert_called_once()
        self.assertEqual(self.calls, [])
        self.assertEqual(reader.prior_send('test-token')['result'], 'intent')

    def test_signed_out_tab_and_crashed_tab_are_not_reused(self):
        self.assertEqual(self.reply('first', 0), self.result)
        self.close_fails = True
        self.direct.side_effect = [{'error': 'signed-out'}, self.result, reader.browser_cdp.TargetCrashed('tab crashed')]
        with patch.object(reader.sys, 'stderr'):
            self.assertEqual(self.reply('signed-out', 1),
                             {'sent': 'not-sent', 'code': 'signed-out'})
        self.assertEqual(reader.reply_ledger().read_text(), '')
        self.close_fails = False
        self.assertEqual(self.reply('next', 0), self.result)
        self.assertEqual(self.reply('crashed', 1), {'sent': 'uncertain'})
        self.assertEqual(self.opened, 2)
        self.assertEqual(set(self.tabs), {'OWNER', self.native + '1'})


def browser_case():
    """Runner for test_linkedin_reply_browser.mjs; the provider and browser profile are throwaway."""
    class Log:
        @staticmethod
        def info(message, *args):
            print(message % args, file=sys.stderr)

    action_runs.LOG = next_actions.LOG = Log()
    with tempfile.TemporaryDirectory() as folder:
        app, event = setup(folder)
        test_case = os.environ['LINKEDIN_REPLY_TEST_CASE']
        if test_case == 'loading':
            app.config['browser_cdp_url'] = os.environ['LINKEDIN_REPLY_TEST_CDP']
        transport = next_actions.ActionTransport(None, next_actions.LinkedInTransport(app.config))
        baseline = test_case == 'before'
        count = 2 if test_case in ('before', 'after', 'managed', 'gateway', 'gateway-crash', 'reader',
                                   'warm-account-switch', 'cookie-rotation') else 1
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
                if test_case == 'managed':
                    with open(os.environ['LINKEDIN_REPLY_TEST_CLI_TRACE'], 'a') as trace:
                        print('reply finished', file=trace)
                row = jobs(app)[len(took)]
                took.append({'job_id': row['id'], 'outcome': result, 'from_press_ms': round((time.monotonic() - stamps[row['suggestion_id']]) * 1000),
                             'step_ms': round((time.monotonic() - start) * 1000)})
                if len(took) == count:
                    app.stop.set()
            return result

        app.action_step = step
        for i in range(count):
            args, stamp = approve(app, event, f'fixture-{i}', f'Fixture reply {i+1}')
            stamps[args['suggestion_id']] = stamp
        if baseline:
            # Compare the old transport's requests; test worker pickup separately (Wake).
            for _ in range(count):
                assert step() == 'sent'
        else:
            app.reply_worker()
        if test_case in ('uncertain', 'missing-receipt', 'gateway-crash'):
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
        # test_linkedin_reply_browser.mjs stops this after 25 s: where every thread waits by then goes to its log first
        import faulthandler
        faulthandler.dump_traceback_later(22, exit=False)
        browser_case()
    else:
        unittest.main()
