"""The time of a question as a preference (`search_time`, machine/app/ask_time.py): the weeks before a feast or birthday, messages that name
the day asked about, and the best from another time. The questions are those of evals/ask-questions/cases-6.json, all made up."""
import datetime as dt
import json
import unittest

import test_ask_people as tp
from machine.app import ask_time
from machine.search import ask as search_ask

UTC = dt.timezone.utc
TODAY = dt.date(2026, 11, 9)


class Around(unittest.TestCase):
    def test_a_feast_is_the_weeks_before_it(self):
        ((since, until),) = ask_time.around({'day': dt.date(2025, 12, 25)}, UTC, TODAY)
        self.assertEqual((since[:10], until[:10]), ('2025-12-04', '2025-12-28'))
        self.assertEqual(ask_time.around({'day': None}, UTC, TODAY), [])

    def test_a_birthday_is_the_last_one_and_the_next_when_it_is_near(self):
        days = lambda month, day: [since[:4] for since, _ in ask_time.around({'day': 'birthday'}, UTC, TODAY, {'month': month, 'day': day})]
        self.assertEqual(days(9, 4), ['2026'])
        self.assertEqual(days(12, 20), ['2026', '2025'])
        self.assertEqual(days(1, 2), ['2026', '2025'], 'from the weeks before it, so the year before')
        self.assertEqual(len(days(2, 29)), 1)
        self.assertEqual(ask_time.around({'day': 'birthday'}, UTC, TODAY), [], 'nobody knows theirs')

    def test_the_first_turn_says_the_day_only_when_it_is_asked_for(self):
        self.assertNotIn('feast', search_ask.plan_prompt('q', TODAY))
        self.assertIn('feast', search_ask.plan_prompt('q', TODAY, feasts=True))


class Cases(unittest.TestCase):
    FILE = 'cases-6.json'
    setUpClass = classmethod(lambda cls: tp.start(cls, cls.FILE))
    ask, case = tp.Cases.ask, tp.Cases.case

    def setUp(self):
        self.app.config['search_time'] = True
        self.addCleanup(self.app.config.pop, 'search_time', None)
        self.addCleanup(self.app.config.pop, 'chat_stretches', None)

    def test_the_messages_that_answer_are_read(self):
        missed = []
        for case in self.world['cases']:
            if case['kind'] == 'time':
                _, prompts = self.ask(case)
                missed += [case['id'] for need in case['needs'] if not prompts or f'<<<{need}' not in prompts[0]]
                self.assertLessEqual(len(prompts[0]), search_ask.PROMPT_CHARS + 200)
        self.assertEqual(missed, [])

    def test_what_was_said_around_a_hit_is_read_with_it(self):
        case = self.case('guitar-fr')
        _, prompts = self.ask(case)
        self.assertNotIn('Allora chiedo', prompts[0] if prompts else '')
        self.app.config['chat_stretches'] = True
        missed = []
        for case in self.world['cases']:
            if case['kind'] == 'stretch':
                _, prompts = self.ask(case)
                missed += [case['id'] for need in case['needs'] if not prompts or f'<<<{need}' not in prompts[0]]
                self.assertLessEqual(prompts[0].count('whatsapp beside from'), 8)
        self.assertEqual(missed, [])

    def test_a_question_without_spaces_is_asked(self):
        self.assertTrue(self.ask(self.case('boat-ja'))[1])
        self.assertEqual(self.app.action('search_ask', {'query': '予定', 'area': 'all'}, owner_dashboard=True), {'none': True})

    def test_one_from_another_time_is_marked_and_off_it_is_not_there(self):
        _, prompts = self.ask(self.case('discount-en'))
        self.assertRegex(prompts[0], r'another time from [^\n]*Discount\n<<<We can live')
        self.app.config['search_time'] = False
        _, prompts = self.ask(self.case('discount-en'))
        self.assertNotIn('We can live', prompts[0])

    def test_a_day_named_last_year_is_not_this_one(self):
        with self.app.store.connect() as db:
            wa = [a['id'] for a in self.world['accounts'] if a['id'] == 'wa']
            day = dt.date(2026, 11, 14)
            found = ask_time.naming(db, wa, day, day)
            bodies = [r[0] for r in db.execute('SELECT body FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(found),))]
            self.assertTrue(bodies and all('14 november' in b for b in bodies))
            self.assertEqual(ask_time.naming(db, wa, day.replace(year=2024), day.replace(year=2024)), [])
            self.assertEqual(ask_time.naming(db, wa, day, day + dt.timedelta(days=9)), [], 'a week is no day')


if __name__ == '__main__':
    unittest.main()
