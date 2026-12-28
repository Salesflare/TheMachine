"""The one answer somebody asks a page for, worked out from its rows (machine/knowledge/page_answer.py), and a table read from messages at once
(machine/knowledge/page_fill.py). All data is made up."""
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

from machine import main
from machine.knowledge import page_answer, page_fill, page_shape
from pinned import pinned

BILLS = [['January', '€182.00'], ['July', '€78.50'], ['August', ''], ['October', '€78.50']]


def worked(how, rows, columns=('What', 'Amount'), of=None, whole=False):
    return page_answer.worked_out(page_answer.wanted([dict(how=how, of=of)]), list(columns), rows, whole, '2026-12-14')


class Answers(unittest.TestCase):
    def said(self, *args, **more):
        [got] = worked(*args, **more)
        return got['value'], got['rests']

    def test_sums_say_what_they_rest_on(self):
        self.assertEqual(self.said('total', BILLS), ('€339.00', '3 added up · 1 not known'))
        self.assertEqual(self.said('average', BILLS[:2]), ('€130.25', 'Of 2'))
        self.assertEqual(self.said('count', BILLS), ('4', ''))
        self.assertEqual(self.said('total', [['a', '1.250,50 €'], ['b', '€ 80']]), ('1.330,50 €', '2 added up'))
        self.assertEqual(self.said('total', [['a', dict(money=9000)], ['b', dict(money=12.5)]]), (dict(money=9012.5), '2 added up'))
        self.assertEqual(self.said('total', [['a', 'EUR 3.200'], ['b', 'EUR 100']]), ('EUR 3,300', '2 added up'))

    def test_the_most_and_the_least_with_all_that_share_it(self):
        [high], [low] = worked('highest', BILLS), worked('lowest', BILLS)
        self.assertEqual((high['value'], high['rests']), ('€182.00', 'January'))
        self.assertEqual((low['value'], low['shared'], low['more']), ('€78.50', ['July', 'October'], 0))

    def test_days(self):
        days = [['Rome', '2027-02-14 09:20'], ['Berlin', '2027-01-20; back 2027-01-21'], ['Oslo', '2026-03-12']]
        self.assertEqual(self.said('next', days), ('2027-01-20', 'Berlin'))
        self.assertEqual(self.said('last', days), ('2026-03-12', 'Oslo'))

    def test_never_a_guess(self):
        for how, rows, more in (('total', [['a', '€5'], ['b', '$5']], {}), ('total', [['a', '€5 or €6']], {}), ('total', [['a', 'five']], {}), ('next', [['a', '2026-01-01']], {}),
                                ('total', [['a', '3', '4']], dict(columns=('What', 'Times', 'Hours'))), ('yes', BILLS, {}), ('total', [], {})):
            with self.assertRaises(page_answer.Unclear, msg=(how, rows)):
                worked(how, rows, **more)
        self.assertEqual(self.said('total', [['a', '3', '4']], columns=('What', 'Times', 'Hours'), of='hours'), ('4', '1 added up'))
        self.assertEqual((self.said('yes', BILLS, whole=True), self.said('yes', [], whole=True)), (('Yes', ''), ('No', '')))

    def test_a_value_is_of_the_column_they_mean_or_none(self):
        goal = dict(columns=('Goal', 'Area', 'Reached'), whole=True)
        with self.assertRaises(page_answer.Unclear):
            worked('value', [['Run far', 'Personal', '']], of='amount', **goal)
        self.assertEqual(self.said('value', [['Run far', 'Personal', '']], of='goal', **goal), ('Run far', ''))
        self.assertEqual(self.said('value', [['Oak', 'Demo', '€5']], columns=('Project', 'Stage', 'Value'), of='value', whole=True), ('€5', 'Oak'))

    def test_one_bill_named_twice_is_one(self):
        row = lambda name, cost, *ids: {'cells': [name, cost], 'from': list(ids)}  # noqa: E731
        self.assertEqual([r['cells'][0] for r in page_fill.together([row('June', '€80', 1), row('June 2026', '€80', 1), row('June 2025', '€80', 2), row('June 2026', '€81', 1)])], ['June', 'June 2025', 'June 2026'])

    def test_the_difference_is_of_two(self):
        self.assertEqual(self.said('difference', [['Metro', '€12,480'], ['Oakline', '€16,900']]), ('€4,420', 'Oakline against Metro'))
        for rows in (BILLS[:1], BILLS[:3], [['a', '€5'], ['b', '€6'], ['c', '€7']]):
            with self.assertRaises(page_answer.Unclear):
                worked('difference', rows)

    def test_what_comes_back_is_the_next_time(self):
        at = dict(columns=('Meeting', 'When', 'With'), of='when', whole=True)
        times = [['Check-in', day, 'Ada'] for day in ('2026-12-17 15:00', '2026-11-26 15:00', '2026-11-05 15:00', '2027-01-07 15:00', '2026-10-15 15:00')]
        self.assertEqual(self.said('value', times, **at), ('2026-12-17 15:00', 'Check-in'))
        self.assertEqual(self.said('value', times[1:3], **at), ('2026-11-26 15:00', 'Check-in'))
        self.assertEqual(len(worked('value', [['Oak', '2026-11-01', ''], ['Elm', '2026-12-01', '']], **at)), 2)  # two things: each its own day

    def test_the_gap_between_two_brands_on_the_last_day_both_have(self):
        [got] = page_answer.between({'2026-12-07': 18, '2026-12-08': 19.4, '2026-12-09': 20}, [('Beacon', {'2026-12-07': 29, '2026-12-08': 30})], '%', None)
        self.assertEqual((got['name'], got['value'], got['rests']), ('Behind Beacon', '10.6 points', '19.4% against 30%'))

    def test_yes_needs_what_they_ask_about(self):
        table = dict(columns=['To-do', 'Since'], rows=[['Pick a kitchen', '2026-12-06']])
        with self.assertRaises(page_answer.Unclear):  # that there are to-dos doesn't say that one has a day
            page_shape.answered(dict(answer=[dict(how='yes')]), table)
        self.assertEqual(page_shape.answered(dict(answer=[dict(how='yes')], where=['kitchen']), table)[0]['value'], 'Yes')

    def test_what_a_chart_says(self):
        lines = [('Lantern', {'2026-12-07': 18, '2026-12-08': 19.4}), ('Beacon', {'2026-12-08': 30})]
        say = lambda how, lines=lines: [(a['name'], a['value'], a['rests']) for a in page_answer.drawn([dict(how=how)], lines, '%')]  # noqa: E731
        self.assertEqual(say('value'), [('Lantern', '19.4%', '2026-12-08'), ('Beacon', '30%', '2026-12-08')])
        self.assertEqual((say('lowest'), say('average')), ([('Lowest', '18%', '2026-12-07')], [('Average', '18.7%', 'Of 2')]))
        self.assertEqual(say('gap')[0][0], 'Behind Beacon')
        with self.assertRaises(page_answer.Unclear):
            say('total')

    def test_a_month_is_only_missing_from_rows_with_months(self):
        self.assertEqual(page_fill.lost('December', [dict(cells=['Ada Elm', 'Yes'])]), '')
        self.assertEqual(page_fill.lost('December', [dict(cells=['gennaio', '€182'])]), 'December')

    def test_what_a_model_gives_is_checked(self):
        self.assertEqual(page_answer.wanted(['total', dict(how='total'), dict(how='guess'), 3, dict(how='value', of='Stage', number=5)]), [dict(how='total'), dict(how='value', of='Stage')])
        self.assertIsNone(page_answer.wanted('42'))


class Filled(unittest.TestCase):
    """A table from messages: read whole, in parts, with a second search in other words."""
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.enterContext(pinned('2026-12-14T09:00:00+00:00'))
        app = self.app = object.__new__(main.App)
        app.config = dict(living_pages=True, accounts=[dict(id='work', service='gmail', boundary='work:Example'), dict(id='wa', service='whatsapp', boundary='personal:wa')], owner_emails=['robin@example.com'])
        app.store = main.Store(Path(folder.name) / 'test.sqlite')
        app.store.accounts = app.config['accounts']
        app.background_pause = lambda **kw: False
        app.own_loop = lambda: None
        app.page_ready = lambda node: None
        app.routine_spawn = lambda target, key: target(key)
        app.routine_trigger_model = self.answer
        self.plan, self.words, self.parts, self.wrong, self.called = {}, [], [], {}, ''

    def wish(self, n, who, words, account='wa', answered=False):
        page = [dict(account_id=account, source_id=f'{who}{i}', kind='whatsapp.message' if account == 'wa' else 'gmail.message', deleted=False, reviewed=True, occurred_at=f'2026-12-03T{8 + i:02d}:{n % 60:02d}:00+00:00', title=who, body=text,
                     metadata=dict(chat_id=who, from_me=mine, thread_id=who, **{'from': 'Robin <robin@example.com>' if mine else f'{who} <{who.split()[0].lower()}{n}@example.org>', 'labels': ['SENT'] if mine else []}))
                for i, (text, mine) in enumerate([(words, False), *([('Thank you!', True)] if answered else [])])]
        self.app.store.commit_page(account, {}, page)

    def answer(self, prompt):
        if prompt.startswith(page_fill.WORDS[:50]):
            return json.dumps(dict(words=self.words))
        if prompt.startswith(page_fill.FILL[:50]):
            found = json.loads(re.search(r'^MESSAGES (.*)$', prompt, re.M)[1])
            self.parts.append(len(found))
            return json.dumps(dict(rows=[dict(cells=[m['title'] if page_fill.EACH in prompt or not self.called else self.called, self.wrong.get(m['title'], '')], **{'from': [m['id']]}) for m in found if not m.get('mine')]))
        if prompt.startswith(page_shape.KEPT[:50]):
            return '{"none":true}'
        return json.dumps(self.plan)

    def page(self, **op):
        self.plan = dict(ops=[dict(op='add', type='table', title='Birthday wishes', find='birthday wishes', **{'from': [], 'terms': ['birthday'], 'columns': ['Person', 'Thanked'], 'replied': 'Thanked', **op})])
        node = self.app.living_action('living_page', dict(op='new'), True)['id']
        self.app.living_action('living_page', dict(op='shape', id=node, say='birthday wishes'), True)
        return self.app.living_action('living_page', dict(op='read', id=node), True)['page']['blocks'][0]

    def test_every_wish_in_every_language_with_who_was_thanked_and_how_many_came_by_which_app(self):
        for n in range(40):
            self.wish(n, f'Friend {n:02d}', 'Happy birthday!' if n % 2 else 'Joyeux anniversaire', 'wa' if n % 4 else 'work', answered=n % 5 == 0)
        block = self.page(per='channel', terms=['birthday', 'anniversaire'])
        self.assertEqual((block['total'], len(block['rows']), block['more'], block['unsure']), (40, page_shape.ROWS, 10, False))
        self.assertEqual({a['name']: a['value'] for a in block['answers']}, {'Thanked': '8', 'Thanked: not yet': '32', 'WhatsApp': '30', 'Gmail': '10'})
        self.assertGreater(len(self.parts), 1)  # side by side

    def test_paid_is_what_the_messages_say_never_whether_they_were_answered(self):
        self.wish(1, 'Ada Elm', 'Happy birthday! I paid the bill this morning')
        self.wrong = {'Ada Elm': 'Paid'}
        block = self.page(columns=['Person', 'Paid?'], replied=None)
        self.assertEqual((block['rows'], block.get('answers')), ([['Ada Elm', 'Paid']], None))

    def test_a_table_by_app_is_never_counted_by_its_rows(self):
        for n in range(3):
            self.wish(n, f'Friend {n}', 'Happy birthday!')
        self.called = 'WhatsApp'  # a model that gives the apps, until it is told to give the people
        block = self.page(per='channel', columns=['Channel', 'Wishes'], replied=None)
        self.assertEqual(({a['name']: a['value'] for a in block['answers']}, block['total']), ({'WhatsApp': '3'}, 3))

    def test_a_whole_column_of_the_days_messages_were_sent_is_that_one_such_day_is_not(self):
        self.wish(1, 'Friend 1', 'Happy birthday!')
        self.wrong = {f'Friend {n}': '2026-12-03' for n in range(1, 4)}
        self.assertEqual(self.page(columns=['Person', 'Date'], replied=None)['rows'], [])  # it may be meant as the day something is due
        self.wish(2, 'Friend 2', 'Happy birthday!')
        self.wish(3, 'Friend 3', 'Happy birthday!')
        self.assertEqual({r[1] for r in self.page(columns=['Person', 'Date'], replied=None)['rows']}, {'2026-12-03'})
        self.wrong['Friend 3'] = '2026-12-04'
        self.assertEqual(self.page(columns=['Person', 'Date'], replied=None)['rows'], [])

    def test_a_number_no_message_has_is_left_out_and_the_row_stays(self):
        self.wish(1, 'Ada Elm', 'Happy birthday!')
        self.wrong = {'Ada Elm': '€40'}
        self.assertEqual(self.page(columns=['Person', 'Gift'])['rows'], [])  # a row with nothing else to say
        self.wish(2, 'Bo Fern', 'Happy birthday, here is €40')
        self.wrong = {'Bo Fern': '€40'}
        self.assertIn(['Bo Fern', '€40'], self.page(columns=['Person', 'Gift'], answer=['total'])['rows'])


if __name__ == '__main__':
    unittest.main()
