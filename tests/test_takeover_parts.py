"""What recurring messages are made of, by plain code (machine/routines/takeover_parts.py)."""
import json
import unittest

from machine.routines import takeover_parts as parts, triggers
from machine.routines.takeover_replay import SENTENCES


class Parts(unittest.TestCase):
    def test_a_price_that_is_the_same_each_time_and_the_sum_made_with_it(self):
        texts = [f'Hi, {h} hours at 45 euros, {h * 45} euros in all. Sam' for h in (3, 7, 12)]
        same, changed = parts.fixed(texts)
        self.assertEqual((same, changed), ({45.0: 'hours at 45 euros'}, {}))
        self.assertEqual(parts.sums(texts, [''] * 3), [(45.0, 0)])
        self.assertEqual(parts.worked_out([[45.0, 0]], 'Finished, 9 hours'), ['9 × 45 = 405'])

    def test_a_sum_with_a_fixed_part_on_top(self):
        texts = [f'{h} hours at 18 euros plus 12 euros for the drive, {h * 18 + 12} euros.' for h in (3, 7, 10)]
        self.assertEqual(parts.sums(texts, [''] * 3), [(18.0, 12.0)])
        self.assertEqual(parts.worked_out([(18.0, 12.0)], '9 hours'), ['9 × 18 + 12 = 174'])

    def test_a_price_that_goes_with_a_word(self):
        texts = [f"Hi, a {'big' if n % 2 else 'small'} box costs {7 if n % 2 else 4} euros, {k * (7 if n % 2 else 4)} euros for {k}." for n, k in enumerate((3, 8, 5, 9, 11))]
        self.assertEqual(parts.by_word(texts, [''] * 5), {7.0: 'big', 4.0: 'small'})
        self.assertEqual(sorted(parts.sums(texts, [''] * 5)), [(4.0, 0), (7.0, 0)])
        self.assertEqual(parts.by_word(['That is 7 euros today.', 'That is 4 euros today.'] * 2, [''] * 4), {})  # for no reason that shows

    def test_one_sum_that_does_not_hold_and_no_sum_is_made(self):
        texts = [f'Hi, {h} hours at 45 euros, {h * 45 - off} euros in all. Sam' for h, off in ((3, 0), (7, 15), (12, 0))]
        self.assertEqual(parts.sums(texts, [''] * 3), [])

    def test_a_price_that_changed_counts_once_it_was_used_again(self):
        said = lambda *prices: [f'A chair is {p} euros, so {n} chairs are {n * p} euros.' for n, p in enumerate(prices, 5)]  # noqa: E731
        self.assertEqual(parts.fixed(said(38, 38, 38, 42, 42))[1], {42.0: (38.0, 2)})
        self.assertEqual(parts.sums(said(38, 38, 38, 42, 42), [''] * 5), [(42.0, 0)])
        self.assertEqual(parts.fixed(said(38, 38, 38, 42))[1], {})          # once says nothing yet
        self.assertEqual(parts.fixed(said(38, 42, 38, 42, 42))[1], {})      # back and forth is no change

    def test_a_part_that_comes_and_goes_and_another_wording_which_does_not(self):
        texts = ['Hours: Tom 30.', 'Hours: Tom 34. An was ill on Monday.', 'Hours: Tom 31.', 'Hours: Tom 36. Tom was ill on Friday.']
        self.assertEqual(parts.at_times(texts, SENTENCES), [('Tom was ill on Friday.', 2)])
        self.assertEqual(parts.without(texts, parts.at_times(texts, SENTENCES), SENTENCES)[3], 'Hours: Tom 36.')
        self.assertEqual(parts.at_times(['Hi Bo, it is done.', 'Hi Al, your boat is ready.', 'Hi Bo, it is done.', 'Hi Cy, your boat is ready.'], SENTENCES), [])

    def test_numbers_as_people_write_them(self):
        self.assertEqual([parts.value(n) for n in ('1.250,50', '1,250.50', '1.250', '45', '4,5', '09:30', '12/01', '1.2.2026')], [1250.5, 1250.5, 1250.0, 45.0, 4.5, None, None, None])

    def test_which_word_of_a_name_they_greet_with(self):
        self.assertEqual([parts.greeted(*x) for x in (('Bonjour Luc, voici', 'Moreau Luc <luc@x.example>'), ('Hi Luc,', 'Luc Moreau'), ('Hi,', 'Luc Moreau'), ('Hi Luc,', 'Luc'))], [-1, 0, None, None])

    def test_a_file_is_told_by_its_name_and_kind_as_data(self):
        self.assertEqual(parts.came_with(['count 30.xlsx', 'a"b.jpg']), '"count 30.xlsx" (spreadsheet), "a b.jpg" (photo)')
        self.assertEqual(parts.came_with([], ['voice']), 'a voice')
        self.assertEqual(parts.came_with([f'{n}.pdf' for n in range(5)]), '"0.pdf" (document), "1.pdf" (document), "2.pdf" (document), 2 more')
        long = 'x' * 100 + 'y.pdf'
        self.assertEqual(parts.file_name(parts.came_with([long]), ['z.pdf', long]), long)
        self.assertEqual(parts.file_name('Count 30.xlsx', ['count 30.xlsx']), 'count 30.xlsx')

    def test_the_question_what_a_trigger_matches_names_the_files(self):
        row = {'id': 1, 'kind': 'gmail.message', 'title': '', 'body': 'Here it is', 'occurred_at': '2026-12-01T10:00:00+00:00', 'metadata': json.dumps({'from': 'bo@x.example', 'attachments': [{'filename': 'plan.pdf'}]})}
        self.assertIn('files with it: "plan.pdf" (document)', triggers.prompt({'when': 'someone sends a plan'}, [row]))
        self.assertIn('files with it: a photo', triggers.prompt({'when': 'x'}, [{**row, 'kind': 'whatsapp.message', 'body': 'Sent image', 'metadata': json.dumps({'media_type': 'image'})}]))


if __name__ == '__main__':
    unittest.main()
