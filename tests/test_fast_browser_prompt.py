"""Fast browser steps (config fast_browser, off by default): with it on, a Do it run and a to-do's chat are told about the
bridge's assistant_browser_step (openclaw-plugin/fast-browser.ts, tested in test_fast_browser_plugin.mjs); off, nothing."""
import unittest
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402,F401
from machine.app import preparation


class FastBrowserPrompt(unittest.TestCase):
    def test_the_run_is_told_only_with_the_flag_on(self):
        job = {'job_id': 'j' * 32, 'suggestion_id': 's1', 'ahead': False}
        with patch.object(preparation, 'calendar_prompt', lambda config: ''):
            for config, told in (({}, False), ({'fast_browser': 'yes'}, False), ({'fast_browser': True}, True)):
                for prompt in (preparation.preparation_prompt(job, config=config), preparation.chat_prompt(job, config)):
                    self.assertEqual('assistant_browser_step' in prompt, told, config)
        self.assertIn('target_id', preparation.fast_browser_prompt({'fast_browser': True}))


if __name__ == '__main__':
    unittest.main()
