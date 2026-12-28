"""Counts per week and month on a page made with queries (machine/knowledge/page_query.py): one that covers a week or month only in part says so. No model, and all data is made up."""
import tempfile
import unittest
from pathlib import Path

import machine.main as main
from machine.knowledge import page_query
from pinned import pinned

WEEKS = "SELECT week,count(*) AS n FROM calendar WHERE {} GROUP BY week ORDER BY week"
FROM_A_WEEK = '''WITH RECURSIVE w(week) AS (SELECT min(week) FROM calendar UNION ALL SELECT date(week,'+7 days') FROM w WHERE week<(SELECT max(week) FROM calendar))
SELECT w.week,count(c.src) AS n FROM w LEFT JOIN calendar c ON c.week=w.week AND c.day>=(SELECT since FROM goal LIMIT 1) GROUP BY w.week ORDER BY w.week'''


class CutPeriodsTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.enterContext(pinned('2026-12-14T09:00:00+01:00'))
        app = object.__new__(main.App)
        app.config = dict(accounts=[dict(id='work', service='gmail', boundary='work:Example')])
        app.store = main.Store(Path(folder.name) / 'test.sqlite')
        app.store.accounts = app.config['accounts']
        self.desk = page_query.Desk(app, 'am I on track with my swimming goal?')
        self.desk.fill('calendar goal now period')
        swims = [('2026-10-19', '2026-10-19'), ('2026-10-22', '2026-10-19'), ('2026-10-26', '2026-10-26'), ('2026-11-02', '2026-11-02'), ('2026-11-30', '2026-11-30'), ('2026-12-14', '2026-12-14')]
        self.desk.db.execute('PRAGMA query_only=0')
        self.desk.put('calendar', [('Swim', day, 'Monday', week, '07:00', '07:45', .75, 1, 0, None, int(day < '2026-12-14'), 'personal', f'c{n}') for n, (day, week) in enumerate(swims)])
        self.desk.put('goal', [('Swim two kilometres', 'active', '2026-10-25', None, 'personal', 'g1')])

    def lines(self, sql):
        self.desk.query(sql, 'weekly')
        return page_query.cut(self.desk, 'weekly')

    def test_a_count_from_the_middle_of_a_week_says_from_when(self):
        """It showed 0 swims in a week that had two, as it counted from the day the goal was set."""
        self.assertEqual(self.desk.query(FROM_A_WEEK, 'weekly')['rows'][0], ('2026-10-19', 0))
        page = page_query.hand_in(self.desk, {'title': 'Swims', 'parts': [{'asked': 'my swimming goal', 'missing': ''}], 'may_miss': '',
                                              'blocks': [{'title': 'Per week', 'from': 'weekly', 'columns': [{'name': 'Week', 'show': '{week}'}, {'name': 'Swims', 'show': '{n}'}]}]})
        self.assertIn('The week of 2026-10-19 is counted only from 2026-10-25', page['blocks'][0]['small'])

    def test_every_way_to_write_the_day(self):
        said = ['The week of 2026-10-19 is counted only from 2026-10-22']
        for day in ("day>='2026-10-22'", "day>'2026-10-21'", "day BETWEEN '2026-10-22' AND '2026-12-20'", "day>=date('2026-10-20','+2 days')", "day>=(SELECT date(since,'-3 days') FROM goal)"):
            with self.subTest(day):
                self.assertEqual(self.lines(WEEKS.format(day)), said)
        self.assertEqual(self.lines(WEEKS.format("day<='2026-12-02'")), ['The week of 2026-11-30 is counted only until 2026-12-02'])

    def test_the_day_an_expression_stands_for(self):
        """Worked out with its parts as values, never by putting a query together from the model's words; only a SELECT of its own is run as it is, under the limits of every query."""
        for words, day in (("'2026-10-22'", '2026-10-22'), ('now.today', '2026-12-14'), ('n.month_start', '2026-12-01'), ("date('2026-10-20','+2 days')", '2026-10-22'), ("date(now.today,'start of month','-1 month')", '2026-11-01'),
                           ("date((SELECT since FROM goal LIMIT 1),'-3 days')", '2026-10-22'), ("(SELECT date(since,'-3 days') FROM goal)", '2026-10-22'), ("strftime('%Y-%m-01',now.today)", '2026-12-01'),
                           ('c.day', None), ('date(c.day)', None), ("date('now')", None), ("date('2026-10-20','nonsense')", None), ('(SELECT name FROM sqlite_master)', None), ("upper('2026-10-20')", None)):
            with self.subTest(words):
                self.assertEqual(page_query.day_of(self.desk, words), day)
        self.assertNotIn('a_day', self.desk.results)

    def test_whole_weeks_say_nothing(self):
        for day in ('1=1', "day>='2026-10-19'", "day>='2026-10-19' AND day<'2026-12-07'"):
            with self.subTest(day):
                self.assertEqual(self.lines(WEEKS.format(day)), [])

    def test_this_week_up_to_today_and_a_named_span(self):
        self.desk.db.execute('PRAGMA query_only=0')
        self.desk.put('calendar', [('Swim', '2026-12-14', 'Monday', '2026-12-14', '06:00', '06:45', .75, 1, 0, None, 1, 'personal', 'c9')])
        self.assertEqual(self.lines(WEEKS.format('past=1')), ['The week of 2026-12-14 is counted only until 2026-12-14'])
        self.assertIn('2026-11 is counted only from 2026-11-15', self.lines(
            "SELECT substr(c.day,1,7) AS month,count(*) AS n FROM calendar c JOIN period p ON p.name='last 30 days' AND c.day BETWEEN p.first AND p.last GROUP BY month"))

    def test_the_month_in_which_the_data_begins(self):
        self.assertEqual(self.lines("SELECT substr(day,1,7) AS month,count(*) AS n FROM calendar GROUP BY month"), ['2026-10 is counted only from 2026-10-19'])

    def test_months_that_messages_report_on_are_whole(self):
        """It said that January's sales, from a monthly report, counted only from the first day there are messages."""
        self.desk.oldest = '2026-01-18'
        self.desk.db.execute('PRAGMA query_only=0')
        self.desk.put('note', [('sales', 'January', None, None, 342.0, 'EUR', None, '2026-01-31', None, None, None, None, 7, 'work', 'm7')])
        self.assertEqual(self.lines("SELECT substr(day,1,7) AS month,sum(amount) AS total FROM note WHERE list='sales' GROUP BY month"), [])

    def test_a_day_the_page_cannot_know_is_sent_back(self):
        with self.assertRaises(page_query.Off):
            self.lines('SELECT c.week,count(*) AS n FROM calendar c JOIN goal g ON c.day>=g.since GROUP BY c.week')


if __name__ == '__main__':
    unittest.main()
