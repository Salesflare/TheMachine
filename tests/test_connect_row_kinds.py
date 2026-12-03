"""Connections' quick links under a kind's list (dashboard/shell-render.js, #connect-more): each names the source it opens
(data-of), and connections-cards.js shows it only under that source's group in machine/services.py. So every link must
name a service the registry has, with a group, and a sign-in link (#connect=<sign-in>) must open that service's own
sign-in: Connect Google is Gmail's, so it sits under Email and never under Chat. The browser side, every kind against
the whole registry, is tests/test_connections_row_calendar_dashboard.mjs."""
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from machine import services  # noqa: E402

RENDER = (ROOT / 'dashboard' / 'shell-render.js').read_text(encoding='utf-8')
LINK = re.compile(r"make\('(?:a|details)',\{([^}]*'data-of':'([a-z_]+)'[^}]*)\}")


class ConnectRowKinds(unittest.TestCase):
    def test_every_quick_link_names_a_source_of_one_kind(self):
        found = LINK.findall(RENDER)
        self.assertGreaterEqual(len(found), 4, 'Connect Google, Connect Microsoft, Connect other email and the commands')
        for attrs, of in found:
            with self.subTest(link=attrs):
                self.assertIn(of, services.SERVICES)
                self.assertTrue(services.SERVICES[of]['group'], f'{of} has a kind to show under')
                signin = re.search(r"href:'#connect=([a-z_]+)'", attrs)
                if signin:
                    self.assertEqual(services.SERVICES[of]['signin'], signin.group(1), f'#connect={signin.group(1)} opens {of}')
                opens = re.search(r"'data-connect-open':'([a-z_]+)'", attrs)
                if opens:
                    self.assertEqual(opens.group(1), of)

    def test_every_pill_in_the_row_says_what_it_opens(self):
        pills = re.findall(r"make\('a',\{class:'manage',[^}]*\}", RENDER.split("$('#connect-more')", 1)[1].split('\n', 1)[0])
        self.assertTrue(pills)
        for pill in pills:
            with self.subTest(pill=pill):
                self.assertIn("'data-of':", pill, 'a pill without data-of would show under every kind')


if __name__ == '__main__':
    unittest.main()
