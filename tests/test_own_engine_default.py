"""Our own engine as the default of a self-hosted Machine (machine/feature_flags.py ours_by_default)."""
import re
import unittest
from unittest import mock

from machine import feature_flags
from machine.config import ROOT
from machine.engine import kinds

HERE = {'database': '/x/events.sqlite'}
FIRST = {**HERE, 'own_loop_first': True}


class Default(unittest.TestCase):
    def test_only_where_it_starts(self):
        self.assertEqual(feature_flags.ours_by_default(HERE), feature_flags.EVERYONE)
        with mock.patch.object(feature_flags, 'EVERYONE', True):
            self.assertTrue(feature_flags.ours_by_default(HERE))
            self.assertFalse(feature_flags.ours_by_default({**HERE, 'manage_url': 'https://x.example'}))  # hosted stays as it is
            self.assertFalse(feature_flags.ours_by_default({}) or feature_flags.ours_by_default(None))

    def test_all_of_it_is_on(self):
        for flag in feature_flags.OURS:
            self.assertTrue(feature_flags.on(FIRST, flag))
        for name in kinds.KINDS:
            self.assertTrue(kinds.on(FIRST, name))
        self.assertTrue(kinds.on(FIRST, 'once', 'batch_review') and kinds.on(FIRST, 'once', 'first_pass'))
        self.assertFalse(kinds.on(FIRST, 'nothing_we_know'))
        self.assertFalse(feature_flags.on(FIRST, 'own_loop_terra'))  # another choice

    def test_what_somebody_chose_wins(self):
        self.assertFalse(feature_flags.on({**FIRST, 'own_loop': False}, 'own_loop'))
        for chosen in (True, False):
            self.assertFalse(feature_flags.ours_by_default({**FIRST, 'own_loop': chosen}))
        self.assertFalse(kinds.on({**FIRST, 'own_loop': True}, 'review'))  # as it was
        self.assertFalse(kinds.on({**FIRST, 'own_loop_kinds': ['preparation']}, 'review'))
        self.assertFalse(feature_flags.on({**FIRST, 'own_loop_browser': False}, 'own_loop_browser'))

    def test_the_plugin_says_the_same(self):
        plugin = (ROOT / 'openclaw-plugin' / 'route' / 'model-route.ts').read_text()
        self.assertEqual(re.search(r'const EVERYONE = (true|false);', plugin)[1], str(feature_flags.EVERYONE).lower())
        self.assertIn('own_loop_first === true', plugin)


if __name__ == '__main__':
    unittest.main()
