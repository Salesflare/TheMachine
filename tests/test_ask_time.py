"""The time of a question as a preference (`search_time`, machine/app/ask_time.py): the weeks before a feast or birthday, messages that name
the day asked about, and the best from another time. The questions are those of evals/ask-questions/cases-6.json, all made up."""
import datetime as dt
import json
import threading
import time
import unittest
from unittest import mock

import test_ask_people as tp
from machine.app import ask_time
from machine.app import search_ask as app_search_ask
from machine.owner_error import OwnerError
from machine.search import ask as search_ask
from machine.shared_graph import core as shared_graph

UTC = dt.timezone.utc
TODAY = dt.date(2026, 11, 9)


class Around(unittest.TestCase):
    def test_a_feast_is_the_weeks_before_it(self):
        ((since, until),) = ask_time.around({'day': dt.date(2025, 12, 25)}, UTC, TODAY)
        self.assertEqual((since[:10], until[:10]), ('2025-12-04', '2025-12-28'))
        self.assertEqual(ask_time.around({'day': None}, UTC, TODAY), [])

    def test_a_feast_whose_weeks_have_not_begun_is_last_years(self):
        self.assertEqual([ask_time.when(day, TODAY) for day in (TODAY + dt.timedelta(days=21), TODAY + dt.timedelta(days=22), dt.date(2025, 12, 25), dt.date(2028, 2, 29))],
                         [TODAY + dt.timedelta(days=21), (TODAY + dt.timedelta(days=22)).replace(year=TODAY.year - 1), dt.date(2025, 12, 25), dt.date(2027, 3, 1)])
        self.assertEqual(ask_time.around({'day': dt.date(2026, 12, 25)}, UTC, dt.date(2026, 11, 9)), ask_time.around({'day': dt.date(2025, 12, 25)}, UTC, dt.date(2026, 11, 9)))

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


class ThatMonth(unittest.TestCase):
    def test_what_is_about_a_month_comes_after_it(self):
        row = lambda title, at: {'title': title, 'body': '', 'occurred_at': at + 'T09:00:00+00:00'}
        rows = [row('Bill August', '2026-09-01'), row('Bill Oktober', '2025-11-01'), row('Bill October', '2026-11-01'), row('10月の請求', '2026-11-02'), row('Bill', '2026-11-01')]
        first = lambda start, end: [rows.index(r) for r in ask_time.about_then(rows, dt.date.fromisoformat(start), dt.date.fromisoformat(end))]
        self.assertEqual(first('2026-10-01', '2026-10-31'), [2, 3, 0, 1, 4], 'not the one of a year before')
        self.assertEqual(first('2026-10-12', '2026-10-14'), [0, 1, 2, 3, 4], 'no month was asked about')


class Cases(unittest.TestCase):
    FILE = 'cases-6.json'
    setUpClass = classmethod(lambda cls: tp.start(cls, cls.FILE))
    ask, case = tp.Cases.ask, tp.Cases.case

    def setUp(self):
        self.app.config['chat_stretches'] = False  # the time alone; both are on by themselves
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
        del self.app.config['chat_stretches']
        missed = []
        for case in self.world['cases']:
            if case['kind'] == 'stretch':
                _, prompts = self.ask(case)
                missed += [case['id'] for need in case['needs'] if not prompts or f'<<<{need}' not in prompts[0]]
                self.assertLessEqual(prompts[0].count('whatsapp beside from'), 8)
        self.assertEqual(missed, [])

    def test_the_first_turn_is_told_the_languages_of_their_messages(self):
        """So its words for the subject are in those too: someone's message is found by words in its own language."""
        said = {'Dutch': 'ik heb het nog niet gezien maar we gaan er morgen naar kijken', 'English': 'we have not seen it yet but they will look at it for you'}
        rows = [{'kind': 'whatsapp.message', 'body': body, 'title': '', 'metadata': {}} for body in said.values() for _ in range(6)]
        self.app.__dict__.pop('_ask_spoken', None)
        self.addCleanup(self.app.__dict__.pop, '_ask_spoken', None)
        began = time.monotonic()
        with mock.patch.object(self.app, 'search_ask_recent', return_value=rows) as read:
            self.assertEqual(sorted(self.app.search_ask_spoken('all')), ['Dutch', 'English'])
            self.app.search_ask_spoken('all')
            self.assertEqual(read.call_count, 1, 'kept for a minute')
            read.return_value = [r for r in rows if r['body'] == said['English']]
            with mock.patch.object(app_search_ask.time, 'monotonic', return_value=began + 61):  # few yet: their mail is still coming in
                self.assertEqual(self.app.search_ask_spoken('all'), ['English'])
            read.return_value = rows * 40
            with mock.patch.object(app_search_ask.time, 'monotonic', return_value=began + 200):
                self.assertEqual(sorted(self.app.search_ask_spoken('all')), ['Dutch', 'English'])
            read.return_value = rows[:6] * 80
            with mock.patch.object(app_search_ask.time, 'monotonic', return_value=began + 1000):  # many: the question that finds it old doesn't wait
                self.assertEqual(sorted(self.app.search_ask_spoken('all')), ['Dutch', 'English'])
                for thread in [t for t in threading.enumerate() if t.name == 'ask-languages']:
                    thread.join(5)
                self.assertEqual(self.app.search_ask_spoken('all'), ['Dutch'])
        self.assertIn("in the question's language, English, Dutch.", search_ask.plan_prompt('q', TODAY, spoken=['Dutch', 'English']))

    def test_nothing_of_the_other_side_is_read(self):
        """A question with Work in view reads no chat of a Personal account: not theirs, not what names the day, not what stands around a hit."""
        del self.app.config['chat_stretches']
        prompts, seen = [], []
        real = self.app.store.events
        self.addCleanup(setattr, self.app.store, 'events', real)

        def events(accounts, *args, **kw):
            rows = real(accounts, *args, **kw)
            seen.extend(r['account_id'] for r in rows)
            return rows
        self.app.store.events = events
        for case in self.world['cases']:
            def model(config, text, plan=case['plan']):
                if 'reply with one JSON object' in text:
                    return json.dumps({**tp.PLAN, **plan})
                prompts.append(text)
                return 'x [1].\nABOUT 1'
            self.app.ask_model = model
            search_ask._asked.clear()
            self.app.action('search_ask', {'query': case['q'], 'area': 'work'}, owner_dashboard=True)
        self.assertTrue(prompts and seen)
        self.assertEqual(set(seen), {'acme'}, 'only the Work mailbox')
        self.assertNotIn('whatsapp', ''.join(prompts))

    def test_a_thread_about_their_own_life_stays_out_of_work_beside_a_hit_too(self):
        rows = [{'id': 1, 'kind': 'whatsapp.message', 'account_id': 'wa', 'metadata': {'chat_id': 'private@g.us'}}, {'id': 2, 'kind': 'whatsapp.message', 'account_id': 'wa', 'metadata': {'chat_id': 'team@g.us'}}]
        thread = shared_graph.thread_of(rows[0]['kind'], rows[0]['metadata'], 1)
        with self.app.store.connect() as db:
            shared_graph.ensure(db)
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES(?,'personal','2026-11-09')", (thread,))
        self.addCleanup(self.clear)
        with mock.patch.object(self.app.store, 'events', lambda *a, **k: rows), mock.patch.object(self.app, 'search_ask_within', lambda *a: ['wa']):
            self.assertEqual([r['id'] for r in self.app.search_ask_event_rows([1, 2], 'work')], [2])
            self.assertEqual([r['id'] for r in self.app.search_ask_event_rows([1, 2], None)], [1, 2])

    def test_a_thread_with_the_team_stays_out_of_personal(self):
        """Not as a hit, not as what was said right around one, and not by the extra search for the words."""
        rows = [{'id': n, 'kind': 'slack.message', 'account_id': 'club', 'occurred_at': f'2026-11-02T10:0{n}:00+00:00', 'title': 'general', 'body': body,
                 'metadata': {'channel_id': 'C1', 'ts': str(n), 'thread_ts': str(n), 'from': 'Ana'}} for n, body in ((1, 'Who brings the tent?'), (2, 'The Q4 forecast is ready.'), (3, 'The tent budget of the client.'))]
        with self.app.store.connect() as db:
            shared_graph.ensure(db)
            db.executemany("INSERT INTO share_threads(thread,verdict,at) VALUES(?,?,'2026-11-09')", [(shared_graph.thread_of(r['kind'], r['metadata'], r['id']), v) for r, v in zip(rows[1:], ('internal', 'client'))])
        self.addCleanup(self.clear)
        beside = lambda db, opened, anchors, have: opened([2])
        with mock.patch.object(self.app.store, 'events', lambda accounts, event_ids=(), **k: [r for r in rows if r['id'] in event_ids]), \
                mock.patch.object(self.app, 'search_ask_within', lambda *a: ['club']), mock.patch('machine.app.ask_people.beside', beside), \
                mock.patch('machine.search.embeddings.fts_ids', lambda *a, **k: [3]):
            self.assertEqual([r['id'] for r in self.app.search_ask_talk(rows[:1], 'personal', 'tent')], [1])
            self.assertEqual(sorted(r['id'] for r in self.app.search_ask_talk(rows[:1], None, 'tent')), [1, 2, 3])

    def clear(self):
        with self.app.store.connect() as db:
            db.execute('DELETE FROM share_threads')

    def test_it_is_only_in_the_owners_own_dashboard(self):
        with self.assertRaisesRegex(OwnerError, 'only in your own dashboard'):
            self.app.action('search_ask', {'query': 'where is Eva now', 'area': 'all'}, owner_dashboard=False)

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
