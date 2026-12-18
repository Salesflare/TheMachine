"""Text cut to size ends in one "…", never after the space or punctuation the cut landed on: a draft cut after
"rollout." read "rollout.…" (machine.text.ellipsis; the dashboard's own is in test_card_meta_dashboard.mjs)."""
import unittest

import machine.cards as machine_cards
from machine.text import ellipsis


class Ellipsis(unittest.TestCase):
    def test_the_cut_ends_on_a_word(self):
        for cut, want in [('before the rollout.', 'before the rollout…'), ('Hi Robin, ', 'Hi Robin…'),
                          ('the pilot; ', 'the pilot…'), ('Ready?!', 'Ready…'), ('so…', 'so…'),
                          ('stores:\n', 'stores…'), ('plain words', 'plain words…')]:
            with self.subTest(cut=cut):
                self.assertEqual(ellipsis(cut), want)

    def test_a_card_line_cut_after_a_sentence(self):
        text = 'Thanks for the call. ' + 'More words here ' * 20
        self.assertEqual(machine_cards.plain(text, 22), 'Thanks for the call…')
        self.assertEqual(machine_cards.plain('Short.', 22), 'Short.')


if __name__ == '__main__':
    unittest.main()
