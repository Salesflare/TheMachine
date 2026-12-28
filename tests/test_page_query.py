"""Counts per week and month on a page made with queries (machine/knowledge/page_query.py): one that covers a week or month only in part says so. No model, and all data is made up."""
import json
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



class SamePersonTests(unittest.TestCase):
    """One person in two apps, and what came after a message, a promise or a move."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.enterContext(pinned('2026-12-14T09:00:00+01:00'))
        self.app = object.__new__(main.App)
        self.app.config = dict(accounts=[dict(id='work', service='gmail', boundary='work:Example', email='robin@lantern.example'), dict(id='chat', service='whatsapp', boundary='personal')])
        self.app.store = main.Store(Path(folder.name) / 'test.sqlite')
        self.app.store.accounts = self.app.config['accounts']
        self.app.routine_trigger_model = lambda prompt: '{"over": {}}'

    def person(self, node, name, side, *same, org=None):
        with self.app.store.connect() as db:
            info = dict(identifiers=[node], side=side, org=org, same=[dict(id=other, why=why) for other, why in same])
            db.execute("INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES(?,'person',?,?,1,1)", (node, name, json.dumps(info)))

    def message(self, account, n, day, body, node, mine=False):
        kind = dict(work='gmail.message', chat='whatsapp.message')[account]
        meta = {'thread_id': f'{account}-{n}', **({'from': 'robin@lantern.example', 'labels': ['SENT'], 'is_from_me': True, 'from_me': True} if mine else {'from': node})}
        self.app.store.commit_page(account, {}, [dict(account_id=account, source_id=f'{account}-{n}', kind=kind, deleted=False, reviewed=True, occurred_at=f'2026-12-{day:02d}T10:00:00+00:00', title='About it', body=body, metadata=meta)])
        with self.app.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (f'{account}-{n}',)).fetchone()[0]
            db.execute("INSERT INTO graph_events(event_id,node_id,at,direct) VALUES(?,?,'2026-12-01',1)", (event, node))
        return event

    def two(self):
        self.person('email:ada@oak.example', 'Ada Stone', 'work', ('wa:32470000001', 'Same name'))
        self.person('wa:32470000001', 'Ada Stone', 'personal', ('email:ada@oak.example', 'Same name'))

    def test_a_pair_the_graph_asks_about_is_one_person_with_the_last_day_of_both(self):
        self.two()
        self.message('work', 1, 1, 'Can you send the price?', 'email:ada@oak.example')
        self.message('chat', 2, 9, 'Any news on the price?', 'wa:32470000001')
        desk = page_query.Desk(self.app, 'Ada')
        rows = desk.query('SELECT name,known_by,namesakes,src FROM person')['rows']
        self.assertEqual(rows, [('Ada Stone', 'ada@oak.example + +32470000001', 0, 'email:ada@oak.example')])
        self.assertEqual(desk.query('SELECT app,last_day FROM person_app ORDER BY app')['rows'], [('Gmail', '2026-12-01'), ('WhatsApp', '2026-12-09')])
        desk.find({'from': '2026-12-01'})
        self.assertEqual({r[0] for r in desk.query('SELECT person_src FROM message')['rows']}, {'email:ada@oak.example'})
        self.assertIn('Any news on the price?', desk.query("SELECT newer FROM message WHERE app='Gmail'")['rows'][0][0])
        block = page_query.block_of(desk, {'title': 'Ada', 'from': 'q1', 'columns': [{'name': 'Who', 'show': '{name}'}]}, [], 1)
        self.assertIn('counted as one person, going by the name', ' '.join(block['small']))

    def test_what_the_owner_wrote_in_another_app_is_with_the_question(self):
        self.two()
        self.message('chat', 1, 9, 'Can you send the price?', 'wa:32470000001')
        self.message('work', 2, 10, 'Here is the price: see below.', 'email:ada@oak.example', mine=True)
        desk = page_query.Desk(self.app, 'who waits')
        said = desk.find({'app': 'WhatsApp'})
        self.assertIn('the owner wrote elsewhere: ', said)
        self.assertIn('Here is the price', desk.query('SELECT wrote_after FROM message')['rows'][0][0])

    def test_a_page_of_work_has_nothing_of_the_personal_side_of_one_person(self):
        self.two()
        self.message('work', 1, 1, 'Can you send the price?', 'email:ada@oak.example')
        self.message('chat', 2, 9, 'My mother is ill.', 'wa:32470000001')
        self.message('chat', 3, 10, 'So sorry.', 'wa:32470000001', mine=True)
        desk = page_query.Desk(self.app, 'Ada', area='work')
        self.assertEqual(desk.query('SELECT known_by,src FROM person')['rows'], [('ada@oak.example', 'email:ada@oak.example')])
        said = desk.find({'from': '2026-12-01'})
        self.assertNotRegex(said + str(desk.query('SELECT * FROM message')['rows']) + page_query.context(desk), 'mother|sorry|32470000001')

    def test_two_mail_addresses_or_a_name_that_fits_two_stay_apart(self):
        self.person('email:ada@oak.example', 'Ada Stone', 'work', ('wa:32470000001', 'Same name'))
        self.person('email:ada@elm.example', 'Ada Stone', 'work', ('wa:32470000001', 'Same name'))
        self.person('wa:32470000001', 'Ada Stone', 'personal', ('email:ada@oak.example', 'Same name'), ('email:ada@elm.example', 'Same name'))
        self.person('email:bo@oak.example', 'Bo Reed', 'work', ('email:bo@elm.example', 'Same name, both at oak.example'))
        self.person('email:bo@elm.example', 'Bo Reed', 'work')
        self.person('email:cy@oak.example', 'Cy', 'work', ('wa:32470000002', 'Same name'))
        self.person('wa:32470000002', 'Cy', 'personal')
        desk = page_query.Desk(self.app, 'x')
        self.assertEqual(desk.query('SELECT count(*) AS n FROM person')['rows'], [(7,)])

    def test_a_card_that_came_back_and_the_last_word_since(self):
        with self.app.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES('org:oak.example','org','Oak','{}',1,1)")
            db.execute("INSERT INTO boards(id,name,source,stages,created_at,updated_at) VALUES(1,'Testers','owner','[{\"name\":\"Installed\"},{\"name\":\"Daily use\"}]','2026-11-01','2026-11-01')")
            db.execute("INSERT INTO projects(id,name,board_id,stage,stage_at,created_at,org) VALUES(1,'Oak',1,'Daily use','2026-12-08T09:00:00+00:00','2026-11-01T09:00:00+00:00','org:oak.example')")
            for n, (stage, day) in enumerate((('Daily use', '2026-11-20'), ('Installed', '2026-12-02'), ('Daily use', '2026-12-08')), 1):
                db.execute('INSERT INTO project_moves(id,project_id,stage,at,created_at,source,board_id) VALUES(?,1,?,?,1,1,1)', (n, stage, day + 'T09:00:00+00:00'))
        self.person('email:ada@oak.example', 'Ada Stone', 'work', org='org:oak.example')
        self.message('work', 1, 10, 'It works again, thanks!', 'email:ada@oak.example')
        desk = page_query.Desk(self.app, 'which testers went back')
        self.assertEqual(desk.query("SELECT to_stage,day,stage_now,moved_again FROM project_move WHERE to_stage='Installed'")['rows'], [('Installed', '2026-12-02', 'Daily use', '2026-12-08')])
        self.assertIn('It works again', desk.query('SELECT newer FROM project')['rows'][0][0])
        self.assertIn('card Oak: came in Installed on 2026-12-02, is now in Daily use since 2026-12-08', page_query.since_then(desk, 'Oak went back'))

    def test_what_is_left_out_of_the_days_of_a_calendar_is_said(self):
        desk = page_query.Desk(self.app, 'my week')
        desk.fill('calendar now period')
        desk.put('calendar', [(title, '2026-12-15', 'Tuesday', '2026-12-14', '10:00', '11:00', 1, alone, 1 - alone, None, 0, 'work', title) for title, alone in (('Oak call', 0), ('Dentist', 1))])
        week = "SELECT title,day FROM calendar c JOIN period p ON p.name='this week' AND c.day BETWEEN p.first AND p.last WHERE {}"
        for where, line in (('alone=0', ['1 more in your calendar these days, not shown here: Dentist']), ("alone=0 AND has(title,'oak')", []), ('1=1', [])):
            with self.subTest(where):
                desk.query(week.format(where), 'week')
                block = page_query.block_of(desk, {'title': 'Meetings', 'from': 'week', 'columns': [{'name': 'What', 'show': '{title}'}]}, [], 1)
                self.assertEqual([x for x in block['small'] if 'more in your calendar' in x], line)

    def test_two_who_come_are_both_named_and_more_are_counted(self):
        self.assertEqual([page_query.few(x) for x in ([], ['Ada Stone'], ['Ada Stone', 'Bo Reed'], ['Ada Stone', 'Bo Reed', 'Cy Ash'])], ['', 'Ada Stone', 'Ada Stone, Bo Reed', 'Ada Stone and 2 more'])
        desk = page_query.Desk(self.app, 'who comes')
        self.two()
        self.person('email:bo@oak.example', 'Bo Reed', 'work')
        self.person('email:cy@oak.example', 'Cy Ash', 'work')
        one = {'title': 'Who', 'from': 'q', 'columns': [{'name': 'Who', 'show': '{names}'}]}
        desk.query("SELECT group_concat(name, ', ') AS names FROM person WHERE name IN ('Ada Stone','Bo Reed')", 'q')
        self.assertIn('Bo Reed', page_query.block_of(desk, one, [], 1)['rows'][0][0])
        desk.query("SELECT group_concat(name, ', ') AS names FROM person", 'q')
        with self.assertRaisesRegex(page_query.Off, 'more than two names in one cell'):
            page_query.block_of(desk, one, [], 1)

    def test_a_cell_with_many_parts_has_no_semicolon_besides(self):
        desk = page_query.Desk(self.app, 'x')
        self.two()
        desk.query("SELECT '1 May · Gmail · 80 devices; asks for a call' AS a FROM person LIMIT 1", 'q')
        self.assertEqual(page_query.block_of(desk, {'title': 'A', 'from': 'q', 'columns': [{'name': 'What', 'show': '{a}'}]}, [], 1)['rows'], [['1 May · Gmail · 80 devices, asks for a call']])
        self.assertEqual([page_query.clock_of(x) for x in ('2026-12-14T08:30:00+00:00', None, 'soon')], ['09:30', None, None])

    def test_a_week_that_has_just_begun_is_said_to_the_model(self):
        self.assertIn('this week has just begun', page_query.context(page_query.Desk(self.app, 'x')))
        with pinned('2026-12-16T09:00:00+01:00'):
            self.assertNotIn('has just begun', page_query.context(page_query.Desk(self.app, 'x')))


if __name__ == '__main__':
    unittest.main()
