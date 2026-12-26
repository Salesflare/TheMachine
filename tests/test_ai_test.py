"""After a sign-in on the account's page: one short question to the AI, its answer in Settings, Model
(machine/app/ai_test.py). A stand-in check only: no Gateway, no model call."""
import datetime as dt
import threading
import unittest
from unittest import mock

from machine import actions
from machine.app import ai_test
from machine.owner_error import OwnerError
from machine.timeutil import now

MODEL = 'openai/gpt-6.2-sol'


class App(ai_test.AiTestApp):
    def __init__(self, *found):
        self.config, self.found, self.asked = {}, list(found), []

    def model_check_run(self, model):
        self.asked.append((model, self.ai_test_view()['state'], self._model_check_thread is threading.current_thread()))
        return self.found.pop(0)


def ago(**delta):
    return (dt.datetime.fromisoformat(now()) - dt.timedelta(**delta)).isoformat()


class AiTest(unittest.TestCase):
    def setUp(self):
        self.included = False
        for patch in (mock.patch.object(ai_test, 'main_model', lambda config: MODEL),
                      mock.patch.object(ai_test, 'models_included', lambda config: self.included),
                      mock.patch.object(ai_test.openclaw_off, 'on', lambda config: False)):
            patch.start()
            self.addCleanup(patch.stop)

    def press(self, app, at, start=True, **args):
        """The action, with its thread's work kept for the test to run."""
        with mock.patch.object(ai_test.threading, 'Thread') as thread:
            out = app.ai_test_action('ai_test', {'at': at, **args}, owner_dashboard=True)
        return out['ai_test'], thread.call_args and thread.call_args.kwargs['args']

    def test_a_chatgpt_sign_in_waits_for_the_restart_then_asks_once(self):
        app, at = App({'ok': True}), ago(minutes=1)
        view, args = self.press(app, at, name='ChatGPT')
        self.assertEqual(view, {'state': 'starting', 'at': at})
        answers = [False, False, True]
        seen, slept = [], []
        app.ai_test_run(*args, restarted=lambda config, since: seen.append(since) or answers.pop(0), sleep=slept.append)
        self.assertEqual((seen[0], len(slept)), (dt.datetime.fromisoformat(at), 2))
        self.assertEqual(app.asked, [(MODEL, 'testing', True)])
        self.assertEqual(app.ai_test_view(), {'state': 'works', 'at': at})
        self.assertEqual(self.press(app, at, name='ChatGPT'), ({'state': 'works', 'at': at}, None))  # the same sign-in: once

    def test_a_restart_that_never_comes_is_not_waited_for_forever(self):
        app, slept = App({'ok': True}), []
        _, args = self.press(app, ago(minutes=1), name='ChatGPT')
        app.ai_test_run(*args, restarted=lambda *_: False, sleep=slept.append)
        self.assertEqual((sum(slept), app.ai_test_view()['state']), (ai_test.RESTART_WAIT, 'works'))

    def test_what_is_wrong(self):
        for found, state, why in (({'ok': False, 'error': 'You hit your usage limit', 'limit': 'limit'}, 'limit', None),
                                  ({'ok': False, 'error': 'x', 'signed_out': 'chatgpt'}, 'failed', 'auth'),
                                  ({'ok': False, 'error': '401 Unauthorized'}, 'failed', 'auth'),
                                  ({'ok': False, 'error': 'out of credits', 'limit': 'quota'}, 'failed', 'billing'),
                                  ({'ok': False, 'error': 'The model gave an empty answer.'}, 'failed', 'timeout')):
            app = App(found)
            _, args = self.press(app, ago(minutes=1), name='Claude')
            self.assertEqual(args, (None,))  # a Claude sign-in restarts nothing
            app.ai_test_run(*args, sleep=self.fail)
            self.assertEqual((app.ai_test_view()['state'], app.ai_test_view().get('why')), (state, why), found)

    def test_one_that_never_reached_the_ai_is_asked_again(self):
        down = {'ok': False, 'error': 'Gateway not reachable'}
        app, slept = App(down, {'ok': True}), []
        app.ai_test_run(*self.press(app, ago(minutes=1), name='Claude')[1], sleep=slept.append)
        self.assertEqual((app.ai_test_view()['state'], len(slept)), ('works', 1))
        app = App(down, down, down)
        app.ai_test_run(*self.press(app, at := ago(minutes=1), name='Claude')[1], sleep=slept.append)
        self.assertEqual(app.ai_test_view(), {'state': 'failed', 'at': at, 'why': 'timeout'})
        self.assertEqual(self.press(app, at, name='Claude', again=True), ({'state': 'testing', 'at': at}, (None,)))  # Try again

    def test_nothing_for_an_old_one_included_ai_or_anyone_else(self):
        app = App()
        self.assertEqual(self.press(app, ago(hours=1), name='ChatGPT'), (None, None))
        self.included = True
        self.assertEqual(self.press(app, ago(minutes=1), name='ChatGPT'), (None, None))
        self.assertRaises(OwnerError, app.ai_test_action, 'ai_test', {'at': ago(minutes=1)})
        self.assertRaises(OwnerError, self.press, app, 'soon')
        self.assertIn('ai_test', actions.DASHBOARD_ACTIONS)

    def test_restarted_only_once_it_started_after_the_sign_in_and_answers(self):
        at = dt.datetime.now(dt.timezone.utc)
        late, early = at + dt.timedelta(seconds=9), at - dt.timedelta(days=1)
        with mock.patch.object(ai_test.openclaw_gateway, 'unit', lambda: 'gw.service'), \
                mock.patch.object(ai_test.openclaw_gateway, 'starting', lambda config: self.starting):
            for up, starting, said in (({'gw.service': late}, False, True), ({'gw.service': late}, True, False),
                                       ({'gw.service': early}, False, False), ({}, False, False)):
                self.starting = starting
                self.assertIs(ai_test.restarted_since({}, at, lambda units: up), said)
        with mock.patch.object(ai_test.openclaw_gateway, 'unit', lambda: None):
            self.assertTrue(ai_test.restarted_since({}, at))


if __name__ == '__main__':
    unittest.main()
