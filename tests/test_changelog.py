"""The changelog (scripts/changelog.py, docs/changelog.md): what the model reads, what is kept of its answer, the
file it makes, and that a run asks only for days it doesn't have."""
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import changelog  # noqa: E402


class ChangelogTest(unittest.TestCase):
    def test_the_file_is_the_caches(self):
        self.assertEqual(changelog.OUT.read_text(encoding='utf-8'), changelog.render(changelog.load()),
                         'run python3 scripts/changelog.py render')

    def test_the_file_holds_no_email_or_em_dash(self):
        text = changelog.OUT.read_text(encoding='utf-8')
        self.assertIsNone(changelog.EMAIL.search(text))
        self.assertNotIn('—', text)

    def test_author_line(self):
        self.assertEqual(changelog.author_line('Fixes a thing.\n\nChangelog: Fixed: long titles fit on phones\n'),
                         'Fixed: long titles fit on phones')
        self.assertEqual(changelog.author_line('changelog: none (tests only)'), 'none')
        self.assertEqual(changelog.author_line('Changelog: `None`'), 'none')
        self.assertIsNone(changelog.author_line('No such line'))
        self.assertIsNone(changelog.author_line('Changelog: <one plain line a user understands> / none'))  # the template

    def test_description_leaves_out_proof_code_and_comments(self):
        body = 'What it does.\n<!-- hidden -->\n```\ncode()\n```\nMore.\n\nProof:\n- Keep old cases: x\nDocs: none'
        self.assertEqual(changelog.description(body), 'What it does. More.')
        self.assertEqual(len(changelog.description('x' * 5000)), changelog.BODY_CHARS)

    def test_the_answer_keeps_only_that_days_changes(self):
        answer = {'added': [{'text': 'Calendar shows locations.', 'refs': ['o1', 'o9']},
                            {'text': 'Mail a.b@example.com', 'refs': ['o2']},
                            {'text': 'Nothing of the day', 'refs': ['o9']}],
                  'fixed': [{'text': 'titles fit — on phones', 'refs': ['c3', 'c3']}], 'other': [{'text': 'x', 'refs': ['o1']}]}
        self.assertEqual(changelog.entries(answer, {'o1', 'o2', 'c3'}),
                         {'added': [{'text': 'Calendar shows locations', 'refs': ['o1']}],
                          'fixed': [{'text': 'Titles fit, on phones', 'refs': ['c3']}]})

    def test_none_lines_are_never_sent(self):
        with mock.patch.object(changelog, 'ask') as ask:
            self.assertEqual(changelog.make_day('2026-11-02', [{'id': 'o1', 'title': 'CI', 'body': 'Changelog: none'}]), {})
        ask.assert_not_called()

    def test_render(self):
        cache = {'2026-11-02': {'added': [{'text': 'A', 'refs': ['o5', 'c2']}], 'fixed': [{'text': 'B', 'refs': ['c3']}],
                                'release': 'release-20261102-1200'},
                 '2026-11-01': {'improved': [{'text': 'C', 'refs': ['ocabcdef1234']}]},
                 '2026-10-31': {'added': [{'text': 'D', 'refs': ['o1']}]}, '2026-10-30': {}}
        text = changelog.render(cache)
        self.assertLess(text.index('## November 2026'), text.index('### November 2, 2026'))
        self.assertLess(text.index('### November 1, 2026'), text.index('## October 2026'))
        self.assertIn('Released in [release-20261102-1200](https://github.com/Salesflare/TheMachine/releases/tag/release-20261102-1200).', text)
        self.assertIn('- A ([#5](https://github.com/Salesflare/TheMachine/pull/5))\n', text)
        self.assertIn('- B\n', text)  # the hosted service's repository is private: no link
        self.assertIn('[abcdef1](https://github.com/Salesflare/TheMachine/commit/abcdef1234)', text)
        self.assertNotIn('October 30', text)  # a day with nothing to tell has no heading

    def test_a_run_asks_only_for_new_days(self):
        cache = {'2026-10-15': {'added': [], 'cloud': True}, '2026-10-16': {'cloud': False}}
        found = {'2026-10-16': [{'id': 'o1', 'title': 't', 'body': ''}], '2026-10-17': [{'id': 'o2', 'title': 't', 'body': ''}]}
        asked = []
        with mock.patch.object(changelog, 'changes', return_value=(found, True)) as changes, \
                mock.patch.object(changelog, 'make_day', side_effect=lambda d, items: asked.append(d) or {}), \
                mock.patch.object(changelog, 'last_app_commit', return_value=None):
            made = changelog.update(cache, until='2026-10-17')
        changes.assert_called_once_with('2026-10-16', '2026-10-17', None, None)
        self.assertEqual(sorted(asked), ['2026-10-16', '2026-10-17'])  # made without the hosted service's, and new
        self.assertEqual(made, ['2026-10-16', '2026-10-17'])
        with mock.patch.object(changelog, 'changes') as changes:
            self.assertEqual(changelog.update(cache, until='2026-10-17'), [])
        changes.assert_not_called()

    def test_without_the_hosted_service_only_new_days_are_made(self):
        cache = {'2026-10-15': {'cloud': False}}
        asked = []
        with mock.patch.object(changelog, 'changes', return_value=({}, False)), \
                mock.patch.object(changelog, 'make_day', side_effect=lambda d, items: asked.append(d) or {}), \
                mock.patch.object(changelog, 'last_app_commit', return_value=None):
            changelog.update(cache, until='2026-10-16')
        self.assertEqual(asked, ['2026-10-16'])
        self.assertFalse(cache['2026-10-16']['cloud'])


if __name__ == '__main__':
    unittest.main()
