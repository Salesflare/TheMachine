"""Fast browser steps (config fast_browser, on unless set to false): a Do it run and a to-do's chat are told about the
bridge's assistant_browser_step (openclaw-plugin/fast-browser.ts, tested in test_fast_browser_plugin.mjs), unless it is
turned off or the main model's sign-in has no step model (a Claude sign-in, where the bridge offers no tool)."""
import hashlib
import unittest
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402,F401
import chat_model
from machine.app import preparation


class FastBrowserPrompt(unittest.TestCase):
    def test_the_run_is_told_unless_turned_off_or_without_a_step_model(self):
        job = {'job_id': 'j' * 32, 'suggestion_id': 's1', 'ahead': False}
        cases = ((None, {}, True), (None, {'fast_browser': True}, True), (None, {'fast_browser': False}, False),
                 ('openai/gpt-6.2-sol', {}, True), ('included/gpt-6-luna', {}, True), ('claude-cli/opus', {}, False),
                 ('anthropic/claude-opus-5', {'fast_browser': True}, False))
        with patch.object(preparation, 'calendar_prompt', lambda config: ''):
            for main, config, told in cases:
                with patch.object(chat_model, 'main', lambda config, main=main: (main, None)):
                    for prompt in (preparation.preparation_prompt(job, config=config), preparation.chat_prompt(job, config)):
                        self.assertEqual('assistant_browser_step' in prompt, told, (main, config))
        with patch.object(chat_model, 'main', lambda config: ('openai/gpt-6.2-sol', None)):
            line = preparation.fast_browser_prompt({})
        # OpenClaw's Code Mode shows a run no tool descriptions: what the step is for stands here, reading included
        for part in ('target_id', 'searching a site', 'reading pages for facts', 'comparing results', 'filling in forms', "action:'open'", 'final submits'):
            self.assertIn(part, line)

    def test_our_own_engine_has_its_own_words_and_openclaw_keeps_its_line(self):
        job = {'job_id': 'j' * 32, 'suggestion_id': 's1', 'ahead': False}
        with patch.object(preparation, 'calendar_prompt', lambda config: ''), patch.object(chat_model, 'main', lambda config: ('openai/gpt-6.2-sol', None)):
            line = preparation.fast_browser_prompt({})
            self.assertEqual(hashlib.sha256(line.encode()).hexdigest()[:16], 'd63be08d720be53f')  # measured with OpenClaw: change it only with a new measurement
            for make in (lambda tools: preparation.preparation_prompt(job, config={}, tools=tools), lambda tools: preparation.chat_prompt(job, {}, tools)):
                self.assertIn(line, make(None))
                ours, without = make({'assistant_signals', 'browser'}), make({'assistant_signals'})
                for words in ('assistant_browser_step', 'targetId', "profile:'openclaw'"):
                    self.assertNotIn(words, ours)
                self.assertIn('one act batch', ours)
                self.assertNotIn('one act batch', without)


if __name__ == '__main__':
    unittest.main()
