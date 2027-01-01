"""The changelog: what the model reads, what the generated files publish, and when a run asks for new copy."""
import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import changelog  # noqa: E402


class ChangelogTest(unittest.TestCase):
    def test_an_entry_for_one_model_names_it_and_one_for_several_needs_not(self):
        copy = {'title': 'Think longer', 'text': 'GPT-6.2 Sol thinks longer.'}
        for model, want in (('GPT-6.2 Sol', True), ('Terra', False), (('Opus 5.6', 'Terra'), True), (None, True)):
            self.assertEqual(changelog.audience_named({'model': model}, copy), want, model)
        for entry in changelog.whats_new.ENTRIES:
            changelog.audience_named(entry, {'text': entry['text']})

    def test_the_file_is_the_caches(self):
        changelog.render(changelog.load(), changelog.load(changelog.WEEK_CACHE), changelog.places(), check=True)

    def test_the_file_holds_no_email_or_em_dash(self):
        for path in [changelog.OUT, changelog.FEED, *changelog.ARCHIVE.glob('*.md')]:
            with self.subTest(path=path.name):
                text = path.read_text(encoding='utf-8')
                self.assertIsNone(changelog.EMAIL.search(text))
                self.assertNotIn('—', text)

    def test_each_published_week_has_titled_highlights(self):
        weeks = [w for w in changelog.load(changelog.FEED)['weeks'] if w['start'] <= '2026-12-14']
        self.assertEqual(len(weeks), 10)
        for week in weeks:
            with self.subTest(week=week['start']):
                self.assertTrue(week['summary'])
                self.assertTrue(3 <= len(week['highlights']) <= changelog.MOST)
                for h in week['highlights']:
                    self.assertTrue(2 <= len(h['title'].split()) <= 9)
                    self.assertEqual(h['text'], changelog.copy_text(h['text'], 80, 6))
                    self.assertNotIn('o2782', h['refs'])

    def test_a_line_about_a_feature_that_went_is_not_published(self):
        for path in (changelog.FEED, changelog.OUT, *changelog.ARCHIVE.glob('*.md')):
            for text in changelog.GONE:
                self.assertNotIn(text, path.read_text(encoding='utf-8'), path)

    def test_author_lines(self):
        self.assertEqual(changelog.author_lines('Fixes a thing.\n\nChangelog: Fixed: long titles fit on phones\n'),
                         ['Fixed: long titles fit on phones'])
        self.assertEqual(changelog.author_lines('changelog: none (tests only)'), ['none'])
        self.assertEqual(changelog.author_lines('Changelog: `None`'), ['none'])
        self.assertEqual(changelog.author_lines('No such line'), [])
        self.assertEqual(changelog.author_lines('Changelog: <one plain line a user understands> / none'), [])  # the template
        self.assertEqual(changelog.author_lines('Changelog: none\nChangelog: Added: A\r\n<!--\nChangelog: Added: Hidden\n-->\nChangelog: Fixed: B\nChangelog: Added: A'),
                         ['Added: A', 'Fixed: B'])

    def test_every_line_of_a_round_is_an_entry_as_written(self):
        body = ('A round.\n\n- Plans from chats (`chat_plans`), said here too.\n\n'
                'Changelog: Added: Connect other AIs [app:settings/apps] [help:ai-connections]\n'
                'Changelog: Improved: Calls sound clearer. [help:invented]\n'
                'Changelog: Fixed: The bot loses no message [help:telegram]\n'
                'Changelog: Added: Plans from your chats [help:calendar] [off:chat_plans]\n'
                'Changelog: Work waits out a limit [help:model]\n'
                'Changelog: Added: Write to a.b@example.com\n\nDocs: none')
        want = {'added': [{'text': 'Connect other AIs', 'refs': ['o1'], 'app': 'settings/apps', 'help': 'ai-connections'},
                          {'text': 'Plans from your chats', 'refs': ['o1'], 'help': 'calendar', 'off': 'chat_plans'}],
                'improved': [{'text': 'Calls sound clearer', 'refs': ['o1']}, {'text': 'Work waits out a limit', 'refs': ['o1'], 'help': 'model'}],
                'fixed': [{'text': 'The bot loses no message', 'refs': ['o1']}]}
        with mock.patch.object(changelog, 'ask') as ask, mock.patch('builtins.print'):
            self.assertEqual(changelog.make_day('2026-12-28', [{'id': 'o1', 'title': 'Round', 'body': body}]), want)
        ask.assert_not_called()
        self.assertEqual([changelog.hidden(x) for x in want['added']], [False, True])
        # Beside a change with one line, which the model still words: the round isn't sent
        with mock.patch.object(changelog, 'ask', return_value={'fixed': [{'text': 'Titles fit', 'refs': ['o2', 'o1']}]}) as ask, mock.patch('builtins.print'):
            result = changelog.make_day('2026-12-28', [{'id': 'o1', 'title': 'Round', 'body': body},
                                                       {'id': 'o2', 'title': 'Titles', 'body': 'Changelog: Fixed: titles fit'}])
        self.assertEqual([c['id'] for c in json.loads(ask.call_args.args[0])['changes']], ['o2'])
        self.assertEqual(result, {**want, 'fixed': [{'text': 'Titles fit', 'refs': ['o2']}, *want['fixed']]})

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
        text = changelog.rendered_files(cache, {}, changelog.places())[changelog.OUT]
        self.assertLess(text.index('## Week of November 2, 2026'), text.index('### November 2, 2026'))
        self.assertLess(text.index('## Week of October 26, 2026'), text.index('### November 1, 2026'))
        self.assertLess(text.index('### November 1, 2026'), text.index('### October 31, 2026'))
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

    def test_explicit_pointers_stay_out_of_the_text_and_unsafe_ones_are_dropped(self):
        changes = [{'id': 'o1', 'title': 'AI', 'body': 'Changelog: Added: Connect other AIs [app:settings/apps] [help:ai-connections]'},
                   {'id': 'c2', 'title': 'Calls', 'body': 'Changelog: Improved: Calls sound clearer [app:fake] [help:invented]'}]
        with mock.patch.object(changelog, 'ask', return_value={'added': [{'text': 'Connect other AIs', 'refs': ['o1']}],
                                                               'improved': [{'text': 'Calls sound clearer', 'refs': ['c2']}]}) as ask:
            result = changelog.make_day('2026-12-16', changes)
        self.assertEqual(json.loads(ask.call_args.args[0])['changes'][0]['author_line'], 'Added: Connect other AIs')
        self.assertEqual(result['added'], [{'text': 'Connect other AIs', 'refs': ['o1'],
                                           'app': 'settings/apps', 'help': 'ai-connections'}])
        self.assertEqual(result['improved'], [{'text': 'Calls sound clearer', 'refs': ['c2']}])


class WeeksTest(unittest.TestCase):
    def setUp(self):
        self.catalog = mock.patch.object(changelog.whats_new, 'ENTRIES', [])
        self.catalog.start()
        self.addCleanup(self.catalog.stop)
        refs = mock.patch.object(changelog, 'entry_refs', return_value={})
        refs.start()
        self.addCleanup(refs.stop)
        moments = mock.patch.object(changelog, 'turned_on', return_value={})
        self.moments = moments.start()
        self.addCleanup(moments.stop)
        self.allowed = changelog.places()
        self.cache = {
            '2026-12-10': {'added': [{'text': 'Connect other AIs', 'refs': ['o1'], 'app': 'settings/apps'}],
                           'fixed': [{'text': 'Rescheduled meetings stay in the calendar', 'refs': ['o2']}],
                           'release': 'release-20261210-1200'},
            '2026-12-09': {'improved': [{'text': 'Meeting locations are easier to see', 'refs': ['c2']}],
                           'release': 'release-20261210-1200'},
            '2026-12-01': {'added': [{'text': 'See what changed', 'refs': ['o3']}]},
        }
        self.answer = {
            'summary': ['Connect other AIs in Settings.'],
            'highlights': [
                {'title': 'Connect other AIs', 'text': 'Give another AI access from Settings.',
                 'app': 'fake', 'help': 'ai-connections', 'lines': [1]},
            ],
            'pointers': [
                {'line': 1, 'app': 'calendar', 'help': 'ai-connections'},  # the author's app pointer wins
                {'line': 2, 'app': 'calendar', 'help': 'calendar'},  # fixed
                {'line': 3, 'app': 'calendar', 'help': 'invented'},
                {'line': 600, 'app': 'calendar'},
            ],
        }
        self.older_answer = {
            'summary': ['The changelog shows changes by week.'],
            'highlights': [{'title': 'The changelog', 'text': 'See what changed each week.', 'lines': [1]}],
        }

    def request(self, cache=None, refs=None):
        week, = changelog.weeks_from_days(cache or {'2026-12-10': self.cache['2026-12-10']}, self.allowed)
        return changelog.week_request(week, self.allowed, refs)

    def test_brussels_sunday_midnight_in_winter_and_summer(self):
        for utc, day, start in (
            ('2026-12-13T22:59:59Z', '2026-12-13', '2026-12-07'),
            ('2026-12-13T23:00:00Z', '2026-12-14', '2026-12-14'),
            ('2026-10-18T21:59:59Z', '2026-10-18', '2026-10-12'),
            ('2026-10-18T22:00:00Z', '2026-10-19', '2026-10-19'),
        ):
            self.assertEqual(changelog.day_of(utc), day)
            self.assertEqual(changelog.week_start(changelog.day_of(utc)), start)

    def test_running_week_refreshes_on_new_finished_days_past_weeks_only_when_lines_change(self):
        weekly = {}
        with mock.patch.object(changelog, 'ask', side_effect=[self.older_answer, self.answer]) as ask:
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-10')
            self.assertEqual(ask.call_count, 2)
            self.assertEqual(ask.call_args.kwargs, {'instructions': changelog.WEEK_INSTRUCTIONS, 'attempts': 1})
            self.assertEqual(json.loads(ask.call_args.args[0])['previous_lead']['title'], 'The changelog')
            ask.reset_mock()
            ask.side_effect = None
            ask.return_value = self.answer
            self.cache['2026-12-11'] = {'cloud': True}  # a finished day even though it has no public lines
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-11')
            ask.assert_called_once()
            self.assertEqual(json.loads(ask.call_args.args[0])['start'], '2026-12-07')
            self.assertEqual(weekly['2026-12-07']['days'][0], '2026-12-11')
            ask.reset_mock()
            self.cache['2026-12-13'] = {'cloud': True, 'release': 'release-20261213-1000'}
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-13')
            ask.assert_not_called()
            self.cache['2026-12-13']['improved'] = [{'text': 'Do something new', 'refs': ['o8']}]
            ask.return_value = {**self.answer, 'highlights': [{**self.answer['highlights'][0], 'lines': [2]}]}
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-13')
            ask.assert_called_once()
            payload = json.loads(ask.call_args.args[0])
            self.assertEqual(payload['lines'][0], {'line': 1, 'kind': 'improved', 'day': '2026-12-13',
                                                   'text': 'Do something new', 'refs': ['o8'], 'eligible': True})
            self.assertEqual(payload['places']['help']['ai-connections'], 'Connect other AIs')

    def test_failed_week_drops_the_stale_summary_and_does_not_stop_other_weeks(self):
        weekly = {}
        with mock.patch.object(changelog, 'ask', side_effect=[self.older_answer, self.answer]):
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-10')
        self.cache['2026-12-11'] = {}
        self.cache['2026-12-01']['added'][0]['text'] = 'See the changes by week'
        with mock.patch.object(changelog, 'ask', side_effect=[self.older_answer, SystemExit('HTTP 403'), SystemExit('HTTP 403')]) as ask, \
                contextlib.redirect_stdout(io.StringIO()):
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-11')
        self.assertEqual(ask.call_count, 3)
        first, second = changelog.weekly_feed(self.cache, weekly, self.allowed)['weeks']
        self.assertNotIn('summary', first)
        self.assertNotIn('highlights', first)
        self.assertTrue(first['added'])
        self.assertIn('summary', second)
        with mock.patch.object(changelog, 'ask', return_value=self.answer) as ask:
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-11')
            ask.assert_called_once()

    def test_an_answer_in_the_wrong_shape_is_asked_for_once_more(self):
        weekly, cache = {}, {'2026-12-10': self.cache['2026-12-10']}
        with mock.patch.object(changelog, 'ask', side_effect=[{'summary': 'One long text'}, self.answer]) as ask, \
                contextlib.redirect_stdout(io.StringIO()):
            changelog.update_weeks(cache, weekly, self.allowed, '2026-12-10')
        self.assertEqual(ask.call_count, 2)
        self.assertIn('summary', weekly['2026-12-07'])

    def test_feed_is_the_shared_format_and_drops_invented_pointers(self):
        weekly = {}
        with mock.patch.object(changelog, 'ask', side_effect=[self.older_answer, self.answer]):
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-10')
        files = changelog.rendered_files(self.cache, weekly, self.allowed)
        feed = json.loads(files[changelog.FEED])
        self.assertEqual(set(feed), {'weeks'})
        first, second = feed['weeks']
        self.assertEqual(second['start'], '2026-11-30')
        self.assertEqual(first, {
            'start': '2026-12-07', 'end': '2026-12-13',
            'summary': 'Connect other AIs in Settings.',
            'highlights': [{'title': 'Connect other AIs', 'text': 'Give another AI access from Settings.',
                            'app': 'settings/apps', 'help': 'ai-connections', 'refs': ['o1']}],
            'added': [{'text': 'Connect other AIs', 'day': '2026-12-10', 'refs': ['o1'],
                       'app': 'settings/apps', 'help': 'ai-connections'}],
            'improved': [{'text': 'Meeting locations are easier to see', 'day': '2026-12-09', 'refs': ['c2'], 'app': 'calendar'}],
            'fixed': [{'text': 'Rescheduled meetings stay in the calendar', 'day': '2026-12-10', 'refs': ['o2']}],
            'releases': ['release-20261210-1200'],
        })
        no_help = {**self.allowed, 'help': {}}
        self.assertNotIn('help', changelog.weekly_feed(self.cache, weekly, no_help)['weeks'][0]['highlights'][0])
        self.assertIn('**Connect other AIs.** Give another AI access from Settings.', files[changelog.OUT])
        weekly['2026-12-07']['highlights'][0].pop('title')
        legacy = changelog.weekly_feed(self.cache, weekly, self.allowed)['weeks'][0]['highlights'][0]
        self.assertEqual(legacy['text'], 'Give another AI access from Settings.')
        self.assertNotIn('title', legacy)

    def test_fix_only_weeks_can_highlight_a_fix(self):
        cache = {'2026-12-10': {'fixed': self.cache['2026-12-10']['fixed']}}
        answer = {'summary': ['Rescheduled meetings now stay in the calendar.'],
                  'highlights': [{'title': 'Rescheduled meetings', 'text': 'Find them in the calendar.', 'lines': [1]}]}
        result = changelog.week_answer(answer, self.request(cache), self.allowed)
        self.assertEqual(result['highlights'], [{'title': 'Rescheduled meetings',
                                                'text': 'Find them in the calendar.', 'refs': ['o2']}])

    def test_highlight_copy_and_lines_are_checked_with_one_retry(self):
        cache = {'2026-12-10': self.cache['2026-12-10']}
        base = self.answer['highlights'][0]
        for update, message in [
            ({'title': ''}, 'two to nine words'),
            ({'title': 'Connect other AIs and edit your writing preferences in one place'}, 'two to nine words'),
            ({'text': ('word ' * 81).strip()}, '80 words'),
            ({'text': 'One. Two. Three. Four. Five. Six. Seven.'}, '6 sentences'),
            ({'text': 'Click [here](https://example.invalid)'}, 'plain text'),
            ({'image': '../robot.png', 'alt': 'The robot'}, 'a picture needs'),
            ({'image': 'robot.webp'}, 'a picture needs'),
            ({'lines': [2]}, 'eligible lines'),  # fix in a week with additions
            ({'lines': [900]}, 'eligible lines'),
            ({'lines': [1, 2, 3, 4, 5, 6]}, 'eligible lines'),
        ]:
            with self.subTest(update=update), contextlib.redirect_stdout(io.StringIO()) as out:
                weekly = {}
                bad = {**self.answer, 'highlights': [base | update]}
                with mock.patch.object(changelog, 'ask', side_effect=[bad, self.answer]) as ask:
                    changelog.update_weeks(cache, weekly, self.allowed, '2026-12-10')
                self.assertEqual(ask.call_count, 2)
                self.assertIn(message, out.getvalue())
                self.assertEqual(weekly['2026-12-07']['highlights'][0]['refs'], ['o1'])

    def test_several_lines_in_a_highlight_give_only_the_pointer_they_share(self):
        cache = {d: self.cache[d] for d in ('2026-12-10', '2026-12-09')}
        answer = {**self.answer, 'highlights': [self.answer['highlights'][0] | {'lines': [1, 3]}]}
        highlight, = changelog.week_answer(answer, self.request(cache), self.allowed)['highlights']
        self.assertEqual((highlight['refs'], highlight.get('app')), (['o1', 'c2'], None))
        cache['2026-12-09'] = {'improved': [{'text': 'Connected AIs can draft email', 'refs': ['o3'],
                                            'help': 'ai-connections'}]}
        highlight, = changelog.week_answer(answer, self.request(cache), self.allowed)['highlights']
        self.assertEqual(highlight['refs'], ['o1', 'o3'])
        self.assertEqual(highlight['help'], 'ai-connections')

    def test_catalog_copy_weights_and_eligibility(self):
        entry = {'id': 'connect-ai', 'date': '2026-12-10', 'weight': 3, 'flag': 'ai_apps',
                 'title': 'Open AI connections', 'text': 'Give an AI permission to draft. It cannot send drafts.'}
        changelog.whats_new.ENTRIES.extend([
            {**entry, 'id': 'old', 'date': '2026-12-06'},
            {**entry, 'id': 'upcoming', 'date': '2026-12-11'},
            {**entry, 'id': 'disabled', 'flag': 'test_flag_not_on_by_default'},
            {**entry, 'id': 'unnamed-team', 'who': 'team'},
            {**entry, 'id': 'named-team', 'who': 'team', 'weight': 1,
             'text': 'Share drafts in your Work Fleet.'},
            entry,
        ])
        cache = {'2026-12-10': {'added': [*self.cache['2026-12-10']['added'],
                                        {'text': 'Feature with a disabled flag', 'refs': ['o8']},
                                        {'text': 'Feature for a restricted group', 'refs': ['o9']}]}}
        request = self.request(cache, refs={'connect-ai': 'o1', 'disabled': 'o8', 'unnamed-team': 'o9'})
        self.assertEqual([line['eligible'] for line in request['lines']], [True, False, False])
        top, other = request['whats_new']
        self.assertEqual(top, {
            'id': 'connect-ai', 'date': '2026-12-10', 'title': entry['title'], 'text': entry['text'], 'weight': 3,
            'lines': [1], 'shortened': {'title': entry['title'], 'text': 'Give an AI permission to draft.'},
        })
        self.assertEqual(other['id'], 'named-team')
        # something bigger than a What's new entry may lead
        self.assertEqual(changelog.week_answer(self.answer, request, self.allowed)['highlights'][0]['title'], 'Connect other AIs')
        answer = {'summary': ['Open AI connections to let another AI draft.'],
                  'highlights': [{'entry': 'connect-ai', 'lines': [1], 'title': 'Replacement title',
                                  'text': 'This rewrite must never appear.'}]}
        self.assertEqual(changelog.week_answer(answer, request, self.allowed)['highlights'],
                         [{'title': entry['title'], 'text': 'Give an AI permission to draft.', 'refs': ['o1'],
                           'app': 'settings/apps'}])
        with self.assertRaisesRegex(RuntimeError, 'matched line'):
            other_line = {**request['lines'][0], 'line': 4, 'refs': ['o4']}
            changelog.week_answer({**answer, 'highlights': [{'entry': 'connect-ai', 'lines': [4]}]},
                                  {**request, 'lines': request['lines'] + [other_line]}, self.allowed)

    def test_summary_is_about_the_top_highlight_and_stays_short(self):
        for summary in (['More things get done.'], ['Connect other AIs ' + 'word ' * 20],
                        ['Connect other AIs.', 'Two.', 'Three.']):
            with self.subTest(summary=summary), self.assertRaises(RuntimeError):
                changelog.week_answer({**self.answer, 'summary': summary}, self.request(), self.allowed)
        # two sentences in one string are two sentences, not one too long or broken one
        two = ['Connect other AIs in Settings. Give one access to your Machine.']
        self.assertEqual(changelog.week_answer({**self.answer, 'summary': two}, self.request(), self.allowed)['summary'], two[0])
        with self.assertRaises(RuntimeError):
            changelog.week_answer({**self.answer, 'summary': ['Connect other AIs. Two.', 'Three.']}, self.request(), self.allowed)

    def test_a_named_week_is_summarized_again_when_its_lines_are_unchanged(self):
        weekly = {}
        with mock.patch.object(changelog, 'ask', side_effect=[self.older_answer, self.answer]):
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-13')
        with mock.patch.object(changelog, 'ask', return_value=self.older_answer) as ask:
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-13')
            ask.assert_not_called()  # nothing changed
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-13', redo=['2026-12-07'])
            ask.assert_called_once()
        self.assertEqual(json.loads(ask.call_args.args[0])['start'], '2026-12-07')
        self.assertEqual(weekly['2026-12-07']['highlights'][0]['title'], 'The changelog')
        self.assertEqual(weekly['2026-11-30']['highlights'][0]['title'], 'The changelog')

    def test_highlights_wait_for_an_app_release_and_a_store_launch(self):
        cache = {'2026-12-10': {'last': 'sha1', 'added': [
            {'text': 'Connect other AIs', 'refs': ['o1']},
            {'text': 'New store listing', 'refs': ['o2782']},  # landed before approval
            {'text': 'New web page', 'refs': ['c2']},
            {'text': 'Install a new app (coming soon)', 'refs': ['c3']},
        ]}}
        self.assertEqual([line['eligible'] for line in self.request(cache)['lines']], [False, False, True, False])
        weekly = {}
        hosted = {'summary': ['New web page shows how it works.'],
                  'highlights': [{'title': 'New web page', 'text': 'See how it works.', 'lines': [3]}]}
        with mock.patch.object(changelog, 'ask', side_effect=[hosted, self.answer]) as ask:
            changelog.update_weeks(cache, weekly, self.allowed, '2026-12-14')
            cache['2026-12-10']['release'] = 'release-20261214-1000'
            changelog.update_weeks(cache, weekly, self.allowed, '2026-12-14')
            self.assertEqual(ask.call_count, 2)
        self.assertEqual([line['eligible'] for line in self.request(cache)['lines']], [True, False, True, False])
        self.assertEqual(weekly['2026-12-07']['highlights'][0]['refs'], ['o1'])

    def test_what_is_off_is_kept_and_not_published(self):
        cache = {'2026-12-10': {'added': [{'text': 'Connect other AIs', 'refs': ['o1']},
                                          {'text': 'Listen all day', 'refs': ['o2'], 'off': 'wear_listen_all_day'},
                                          {'text': 'A setting that is off by default', 'refs': ['o3']}]}}
        week, = changelog.weeks_from_days(cache, self.allowed)
        self.assertEqual(len(week['lines']), 3)
        self.assertEqual([line['eligible'] for line in self.request(cache)['lines']], [True, False, False])
        public, = changelog.weekly_feed(cache, {}, self.allowed)['weeks']
        self.assertEqual([line['text'] for line in public['added']], ['Connect other AIs'])

    def test_what_is_turned_on_is_news_that_day(self):
        self.moments.return_value = {'2026-12-10': [{'date': '2026-12-10', 'flag': 'x', 'who': 'own-computer', 'refs': ['o9'],
                                                     'line': 'On your own computer, listen all day', 'help': 'wear-os'}]}
        cache = {'2026-12-10': self.cache['2026-12-10']}
        first = self.request(cache)['lines'][0]
        self.assertEqual((first['text'], first['who'], first['eligible']), ('On your own computer, listen all day', 'own-computer', True))
        self.assertEqual(changelog.weekly_feed(cache, {}, self.allowed)['weeks'][0]['added'][0]['help'], 'wear-os')
        lead = {'title': 'Listen all day', 'text': 'I listen all day.', 'lines': [1]}
        with self.assertRaisesRegex(RuntimeError, 'most people can use'):
            changelog.week_answer({'summary': ['I listen all day.'], 'highlights': [lead]}, self.request(cache), self.allowed)

    def test_the_order_puts_useful_lines_first_and_loses_none(self):
        cache = {'2026-12-10': {'fixed': [{'text': t, 'refs': ['o1']} for t in ('One', 'Two', 'Three')]}}
        week, = changelog.weeks_from_days(cache, self.allowed)
        weekly = {'2026-12-07': {'stamp': changelog.line_stamp(week), 'order': [3, 1]}}
        public, = changelog.weekly_feed(cache, weekly, self.allowed)['weeks']
        self.assertEqual([line['text'] for line in public['fixed']], ['Three', 'One', 'Two'])

    def test_two_highlights_never_tell_the_same_thing(self):
        cache = {'2026-12-10': {'added': [{'text': t, 'refs': [r], 'help': 'talk-live'} for t, r in (('Talk sounds better', 'o1'), ('Talk waits', 'o2'))]}}
        answer = {'summary': ['Talk sounds better.'], 'highlights': [{'title': 'Talk to me', 'text': 'Talk sounds better.', 'lines': [1]},
                                                                      {'title': 'Talk waits', 'text': 'Talk waits.', 'lines': [2]}]}
        with self.assertRaisesRegex(RuntimeError, 'the same thing'):
            changelog.week_answer(answer, self.request(cache), self.allowed)

    def test_also_new_cites_lines_no_highlight_tells(self):
        cache = {d: self.cache[d] for d in ('2026-12-10', '2026-12-09')}
        for lines, message in (([1], 'none a highlight tells'), ([], 'needs the lines'), ([40], 'needs the lines')):
            with self.assertRaisesRegex(RuntimeError, message):
                changelog.week_answer({**self.answer, 'also': {'text': 'Meeting locations show.', 'lines': lines}}, self.request(cache), self.allowed)
        weekly, answer = {}, {**self.answer, 'also': {'text': 'Meeting locations show.', 'lines': [3]}}
        with mock.patch.object(changelog, 'ask', return_value=answer):
            changelog.update_weeks(cache, weekly, self.allowed, '2026-12-10')
        self.assertEqual(changelog.weekly_feed(cache, weekly, self.allowed)['weeks'][0]['also'], {'text': 'Meeting locations show.', 'refs': ['c2']})
        self.assertIn('**Also new.** Meeting locations show.', changelog.rendered_files(cache, weekly, self.allowed)[changelog.OUT])

    def test_a_week_a_person_wrote_stays_as_written(self):
        cache = {'2026-12-10': self.cache['2026-12-10']}
        week, = changelog.weeks_from_days(cache, self.allowed)
        made = changelog.week_answer({**self.answer, 'highlights': [{**self.answer['highlights'][0], 'image': 'ask.webp', 'alt': 'A question'}]},
                                     self.request(cache), self.allowed)
        weekly = {'2026-12-07': {'by': 'hand', 'stamp': changelog.line_stamp(week), 'days': week['days'], 'unreleased': [], **made}}
        cache['2026-12-11'] = {'improved': [{'text': 'A later line', 'refs': ['o4']}]}
        with mock.patch.object(changelog, 'ask') as ask:
            changelog.update_weeks(cache, weekly, self.allowed, '2026-12-14')
        ask.assert_not_called()
        public, = changelog.weekly_feed(cache, weekly, self.allowed)['weeks']
        self.assertEqual((public['highlights'][0]['image'], public['highlights'][0]['alt']), ('ask.webp', 'A question'))
        self.assertEqual(public['improved'][0]['text'], 'A later line')
        self.assertNotIn('app', public['improved'][0])  # its line numbers belong to other lines now

    def test_dry_run_prints_only_requests_from_finished_lines_and_writes_nothing(self):
        out = io.StringIO()
        with mock.patch.object(changelog, 'ask') as ask, mock.patch.object(changelog, 'changes') as changes, \
                contextlib.redirect_stdout(out):
            weekly = {}
            changelog.update_weeks(self.cache, weekly, self.allowed, '2026-12-09', dry_run=True)
        changes.assert_not_called()
        ask.assert_not_called()
        self.assertFalse(weekly)
        self.assertIn('Meeting locations are easier to see', out.getvalue())
        self.assertNotIn('"day": "2026-12-10"', out.getvalue())

    def test_check_covers_json_main_markdown_and_every_archive_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive, feed, out = root / 'changelog', root / 'changelog.json', root / 'changelog.md'
            cache = {**self.cache, '2026-11-08': {'added': [{'text': 'Browse safely', 'refs': ['o4'], 'help': 'browser'}]}}
            with mock.patch.multiple(changelog, ROOT=root, ARCHIVE=archive, FEED=feed, OUT=out):
                changelog.render(cache, {}, self.allowed)
                changelog.render(cache, {}, self.allowed, check=True)
                old = archive / '2026-11-02.md'
                self.assertIn('[Help](../help/browser.md)', old.read_text(encoding='utf-8'))
                self.assertIn(f'(changelog/{old.name})', out.read_text(encoding='utf-8'))
                for path in (out, feed, old):
                    with self.subTest(path=path.name):
                        path.write_text('stale\n', encoding='utf-8')
                        with self.assertRaisesRegex(SystemExit, path.name):
                            changelog.render(cache, {}, self.allowed, check=True)
                        self.assertEqual(path.read_text(encoding='utf-8'), 'stale\n')
                        changelog.render(cache, {}, self.allowed)



class TurnedOnTest(unittest.TestCase):
    """scripts/changelog_turned_on.json: what people got after it was built. CONTRIBUTING.md, Changelog, says how to add to it."""

    def setUp(self):
        self.told = changelog.load(changelog.TURNED_ON)

    def test_every_flag_that_is_on_has_its_moment(self):
        """A flag's default went on in this pull request, so people get something: say what, or that there is nothing to tell."""
        flags = changelog.feature_flags
        on = {*flags.ON_BY_DEFAULT, *(flags.OURS if flags.EVERYONE else ())}
        for row in (ROOT / 'docs' / 'configuration.md').read_text(encoding='utf-8').splitlines():
            found = re.match(r'\| `([a-z0-9_]+)` \| `?(?:true|on)\b', row)
            if found:
                on.add(found[1])
        known = {m['flag'] for m in self.told['turned_on']} | set(self.told['nothing_to_tell'])
        self.assertFalse(sorted(on - known), 'on by default, and not in scripts/changelog_turned_on.json: add the day, for whom and the line '
                         'people should read to "turned_on", or the name to "nothing_to_tell" when nobody would notice')

    def test_moments_say_who_has_it_and_point_somewhere_real(self):
        days, allowed = changelog.load(), changelog.places()
        for m in self.told['turned_on'] + self.told['launched']:
            with self.subTest(m=m.get('flag') or m['what']):
                self.assertRegex(m['date'], r'^\d{4}-\d\d-\d\d$')
                self.assertIn(m['who'], ('everyone', 'hosted', 'own-computer', 'team', 'some'))
                if 'told' in m:  # a day line has it already
                    refs = {r for day in days.values() for k in changelog.KINDS for line in day.get(k, []) if not changelog.hidden(line) for r in line['refs']}
                    self.assertIn(m['told'], refs)
                    continue
                self.assertEqual(changelog.pointers(m, allowed), {k: m[k] for k in allowed if k in m})
                self.assertFalse(changelog.hidden({'text': m['line']}))
                if m['who'] in ('hosted', 'own-computer'):
                    self.assertIn({'hosted': 'we host', 'own-computer': 'own computer'}[m['who']], m['line'])

    def test_what_waits_is_not_published(self):
        feed = changelog.FEED.read_text(encoding='utf-8')
        for m in self.told['waiting']:
            if 'line' in m:  # none: its pull request has the day line, and only the highlight waits
                self.assertNotIn(m['line'], feed)
            self.assertNotIn(m['title'], feed)
            changelog.copy_text(m['text'], 80, 6)
        for text in self.told['waiting_also'].values():
            self.assertNotIn(text, feed)
            changelog.copy_text(text, 45, 2)


if __name__ == '__main__':
    unittest.main()
