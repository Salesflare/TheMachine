"""The AI switched in Settings, Model (Included AI or the owner's own): what starts meanwhile waits for the new one, a run
that fails because of the switch counts as no failure, and Settings never shows the AI before it."""
import unittest
from unittest import mock

import test_preparation_retry_budget as retry_budget
from machine.app import model_pacing
from machine.owner_error import OwnerError

FAILED = {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', 'reason': 'auth_failed'}


class Switch(retry_budget.RetryBudget):
    def setUp(self):
        super().setUp()
        self.here = False  # the main model is Included AI's
        self.clock = 1000.0
        for patch in (mock.patch.object(model_pacing, 'models_included', lambda config: self.here),
                      mock.patch.object(model_pacing.time, 'monotonic', lambda: self.clock)):
            patch.start()
            self.addCleanup(patch.stop)

    def press(self, to='included'):
        return self.app.ai_switch_action('ai_switch', {'to': to}, owner_dashboard=True)

    def test_a_do_it_pressed_during_the_switch_starts_on_the_new_ai(self):
        self.press()
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.step()
        self.assertEqual(self.starts(), [])
        self.here = True
        self.clock += 3
        self.step()
        self.assertEqual(self.starts(), [])  # in its config, not read yet
        self.clock += model_pacing.SWITCH_SETTLE
        self.step()
        self.assertEqual(len(self.starts()), 1)

    def test_it_waits_half_a_minute_at_most(self):
        self.press()
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.clock += model_pacing.SWITCH_WAIT + 1
        self.step()
        self.assertEqual(len(self.starts()), 1)

    def test_a_press_on_what_is_on_already_holds_nothing(self):
        self.press('own')
        self.assertFalse(self.app.switch_hold())

    def test_only_the_owner_says_so(self):
        self.assertRaises(OwnerError, self.app.ai_switch_action, 'ai_switch', {'to': 'included'})
        self.assertRaises(OwnerError, self.press, 'other')

    def test_a_run_the_switch_broke_goes_again_at_once_and_counts_as_no_failure(self):
        self.app.switch_hold()
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.step()
        self.here = True
        self.step(FAILED)
        job = self.prep()
        self.assertEqual((job['status'], job['retries_spent'], job['auto_retries'], job['retry_at']), ('queued', 0, 0, None))
        self.clock += model_pacing.SWITCH_SETTLE + 1
        self.step()
        self.assertEqual(len(self.starts()), 2)

    def test_a_failure_on_the_new_ai_counts_as_ever(self):
        self.app.switch_hold()
        self.here = True
        self.app.switch_hold()
        self.app.ai_switched = (self.clock, retry_budget.ago(minutes=2))
        self.clock += 120
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.step()
        self.step(FAILED)
        self.assertEqual(self.prep()['retries_spent'], 1)

    def test_settings_shows_no_model_of_the_ai_before(self):
        self.app.model_status = {'provider': 'openai', 'model': 'openai/example'}
        self.assertEqual(self.app.shown_model_status()['provider'], 'openai')
        self.here = True
        self.assertIsNone(self.app.shown_model_status())

    def test_the_limits_are_read_again_once_right_after_a_switch(self):
        self.app.switch_hold()
        self.app.model_usage_read_at = self.clock
        self.assertFalse(self.app.usage_before_switch())
        self.here = True
        self.clock += 1
        self.assertFalse(self.app.usage_before_switch())
        self.clock += model_pacing.SWITCH_SETTLE
        self.assertTrue(self.app.usage_before_switch())
        self.app.model_usage_read_at = self.clock
        self.assertFalse(self.app.usage_before_switch())

    def test_a_switch_reads_the_limits_when_none_were_read_yet(self):
        self.app.switch_hold()
        self.here = True
        self.app.switch_hold()
        self.clock += model_pacing.SWITCH_SETTLE
        self.assertTrue(self.app.usage_before_switch())

    def test_a_missing_reading_is_tried_again_soon_three_times(self):
        waits, reads, app = [], [], self.app
        class Stop:
            def is_set(self): return len(reads) >= 7
            def wait(self, seconds): waits[-1] += 1
        def read():
            reads.append(1)
            waits.append(0)
            if len(reads) == 6:
                app.model_status = {'provider': 'openai'}
        with mock.patch.multiple(app, create=True, stop=Stop(), refresh_model_usage=read, check_fallback=lambda: None, chat_models=lambda: None), \
             mock.patch.object(model_pacing.model_discovery, 'step', return_value=False):
            app.model_usage_worker()
        self.assertEqual(waits, [30, 30, 30, 300, 300, 300, 300])


for name in [n for n in dir(retry_budget.RetryBudget) if n.startswith('test_')]:
    setattr(Switch, name, None)  # its own tests run in their own file


if __name__ == '__main__':
    unittest.main()
