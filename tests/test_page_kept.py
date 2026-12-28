"""What The Machine keeps about people, counted and listed for a page (machine/knowledge/page_kept.py, machine/graph/tally.py, machine/graph/positions.py): every count is of
the names behind it and they add up, a part says it is a part, and titles are read by meaning, once. A real store with made-up people; the model is made up."""
import datetime as dt
import json
import re
import unittest

from machine.knowledge import page_kept
from machine.graph import positions, tally
from machine.knowledge import living_pages, page_fill, page_shape, page_work
from machine.owner_error import OwnerError
from test_page_own import Boards

# name: (title, organization, country, days since the last contact)
PEOPLE = {'Ada Frost': ('Founder', 'Oak', 'be', 2), 'Bram Cole': ('Oprichter', 'Oak', 'be', 40), 'Cleo Marsh 🚀': ('Head of Sales', 'Fern Works', 'de', 5), 'Dario Lund | Speaker': ('Curious by nature', None, None, 200),
          'Elin Moss': (None, None, None, 400), 'Femi Reed': ('営業部長', 'OAK', 'jp', 100)}
KINDS = {'founder': 'founder', 'oprichter': 'founder', 'head of sales': 'sales', 'curious by nature': 'none', '営業部長': 'sales'}


class Kept(Boards):
    def setUp(self):
        super().setUp()
        self.titles, self.kinds = [], dict(KINDS)
        with self.app.store.connect() as db:
            for n, org in enumerate(('Oak', 'Fern Works')):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'org',?,?,?,1,'{}')", (f'org:{n}', org, 9 - n, self.ago(2)))
            for n, (name, (title, company, country, days)) in enumerate(PEOPLE.items()):
                profile = {k: v for k, v in dict(title=title, company=company, country=country).items() if v}
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person',?,?,?,1,?)",
                           (f'email:p{n}@example.com', name, 9 - n, self.ago(days), json.dumps({'profile': profile, 'tags': ['Investor'] if n == 1 else [], 'accounts': ['work']})))
            db.commit()

    def answer(self, prompt):
        if not prompt.startswith(positions.PROMPT[:40]):
            return super().answer(prompt)
        lines = re.findall(r'^(\d+) (.+)$', prompt.split('TITLES\n')[-1], re.M)
        self.titles.append([title for _, title in lines])
        return '\n'.join(f'{n} {self.kinds[title]}' for n, title in lines if title in self.kinds)

    def shown(self, table, by=None, say=None, **only):
        op = dict(op='add', type='table', table=table, **({'by': by} if by else {}), **({'only': only} if only else {}))
        node = self.act('new')['id']
        self.reply = dict(ops=[op])
        got = self.act('shape', id=node, say=say or 'the people I know')
        return node, got['page']['blocks'][0]

    def test_positions_are_read_by_meaning_once_and_every_count_opens_its_names(self):
        node, block = self.shown('own/people/count', 'position')
        counts = {c['name']: c['n'] for c in block['counts']}
        self.assertEqual(counts, {'Founders and CEOs': 2, 'Sales': 2, 'Position not known': 2})  # who has no title, and whose line names no job
        self.assertEqual(sum(counts.values()), len(PEOPLE))
        self.assertIn(str(len(PEOPLE)), block['what'])
        for count in block['counts']:
            got = self.act('who', id=node, key=block['key'], group=count['key'])
            self.assertEqual((len(got['rows']), got['total']), (count['n'], count['n']))
        self.assertEqual(sorted(self.titles[0]), sorted(KINDS))  # without names
        with self.app.store.connect() as db:
            rows = [tuple(r) for r in db.execute('SELECT title,kind FROM title_groups')]
        self.assertEqual((len(rows), [t for t, _ in rows if ' ' in t or t in KINDS]), (len(KINDS), []))  # and kept without its words
        self.shown('own/people/count', 'position')
        self.assertEqual(len(self.titles), 1)  # kept

    def test_a_title_that_could_not_be_read_is_counted_as_such(self):
        del self.kinds['営業部長']
        _, block = self.shown('own/people/count', 'position')
        self.assertEqual((sum(c['n'] for c in block['counts']), [c['n'] for c in block['counts'] if c['name'] == 'Not sorted yet']), (len(PEOPLE), [1]))

    def test_one_organization_written_two_ways_is_one_and_the_unknown_ones_are_counted(self):
        _, block = self.shown('own/people/count', 'organization')
        self.assertEqual({c['name']: c['n'] for c in block['counts']}, {'Oak': 3, 'Fern Works': 1, 'Organization not known': 2})

    def test_one_group_is_a_list_and_more_organizations_can_be_named(self):
        self.assertEqual(self.shown('own/people/count', 'country', country='be')[1]['total'], 2)
        self.assertEqual(self.shown('own/people/count', 'country', country='be')[1]['table'], 'own/people/list')
        _, block = self.shown('own/people/count', 'organization', organization='oak, fern works')
        self.assertEqual({c['name']: c['n'] for c in block['counts']}, {'Oak': 3, 'Fern Works': 1})

    def asked_for(self, **op):
        """A table as the model gives it, whatever it gives."""
        self.reply = dict(ops=[dict(op='add', type='table', **op)])
        return self.act('shape', id=self.act('new')['id'], say='the people I know')['page']['blocks'][0]

    def test_one_group_of_a_count_with_its_number_on_top(self):
        block = self.asked_for(table='own/people/count', by='organization', where=['Oak'], answer=[dict(how='count')])
        self.assertEqual(([(c['name'], c['n']) for c in block['counts']], [a['value'] for a in block['answers']]), ([('Oak', 3)], ['3']))
        self.assertIn(str(len(PEOPLE)), block['what'])  # of how many

    def test_the_unknown_ones_are_not_in_the_number(self):
        for how in ('count', 'total'):
            block = self.asked_for(table='own/people/count', by='organization', answer=[dict(how=how)])
            self.assertEqual([(a['value'], a['rests']) for a in block['answers']], [('4', '2 not known')])

    def test_who_nothing_is_known_of(self):
        block = self.asked_for(table='own/people/count', by='organization', where=['unknown'], answer=[dict(how='count')])
        self.assertEqual(([c['name'] for c in block['counts']], [a['value'] for a in block['answers']]), (['Organization not known'], ['2']))

    def test_a_name_that_is_not_there_is_said_next_to_the_ones_that_are(self):
        block = self.asked_for(table='own/people/count', by='organization', where=['Oak', 'Zebra'])
        self.assertEqual([c['name'] for c in block['counts']], ['Oak'])
        self.assertIn('Zebra', block['missing'])

    def test_a_filter_given_next_to_the_table_is_a_filter(self):
        self.assertEqual(self.asked_for(table='own/people/list', organization='Fern Works')['total'], 1)

    def test_a_filter_that_keeps_nothing_goes_back_once(self):
        for second, total in ((dict(organization='oak'), 3), (dict(organization='nobody'), 0)):  # another way to write it, or there is really none
            replies = [dict(ops=[dict(op='add', type='table', table='own/people/list', only=only)]) for only in (dict(organization='oak fern'), second)]
            self.app.routine_trigger_model = lambda prompt: '{}' if prompt.startswith(page_fill.WORDS[:60]) else self.asked.append(prompt) or json.dumps(replies.pop(0))
            got = self.act('shape', id=self.act('new')['id'], say='people at oak')
            self.assertEqual((got['page']['blocks'][0]['total'], replies), (total, []))
            self.assertIn('keeps nothing', self.asked[-1])

    def test_a_part_says_that_it_is_a_part(self):
        _, block = self.shown('own/people/list', quiet=90)
        self.assertEqual([page_shape.said(r[0]) for r in block['rows']], ['Femi Reed', 'Dario Lund', 'Elin Moss'])  # as people say their names, the latest contact first
        self.assertIn('no contact for more than 90 days', block['what'])
        with self.app.store.connect() as db:
            for n in range(60):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person',?,1,?,1,'{}')", (f'email:q{n}@example.com', f'Person {n}', self.ago(1)))
            db.commit()
        node, block = self.shown('own/people/list')
        self.assertEqual((len(block['rows']) + block['more'], block['total']), (66, 66))
        self.assertEqual(len(self.act('who', id=node, key=block['key'])['rows']), 66)

    def test_at_most_three_columns_and_a_filter_that_is_not_there_is_refused(self):
        with self.app.store.connect() as db:
            data = living_pages.sources(self.app, db)[0]
        for sid, service in data['services'].items():
            for table in service['tables']:
                try:
                    _, block = self.shown(table)
                except OwnerError:
                    continue  # needs a by, or has nothing
                self.assertLessEqual(len(block.get('columns') or ()), 3, table)
        with self.assertRaises(ValueError):
            self.page(dict(op='add', type='table', table='own/people/list', only=dict(position=['wizard'])))

    def test_who_asks_may_not_know_that_someone_is_there(self):
        with self.app.store.connect() as db:
            rows = tally.people(db, sees=lambda r: r['id'] != 'email:p0@example.com')
        self.assertEqual(dict(tally.count(rows, 'country', dt.date(2026, 11, 15)))['be'], 1)

    def test_a_meeting_by_what_it_is_called(self):
        for title, wanted, fits in (('Harbor Foods check-in', 'Harbor check-in, Hafen-Check-in', True), ('Morning run', 'run, hardlopen', True), ('Product talk', 'Harbor check-in', False), ('Brunch', 'run', False),
                                    ('商品会議', '会議', True)):
            self.assertEqual(bool(page_kept.titled(title, wanted)), fits, (title, wanted))

    def test_a_name_without_what_is_written_behind_it(self):
        for given, clean in (('Cleo Marsh 🚀', 'Cleo Marsh'), ('Dario Lund | Speaker', 'Dario Lund'), ('Anne-Marie Vale', 'Anne-Marie Vale'), ('🎉', '🎉'), ('山田 太郎', '山田 太郎'), ('José O’Neil', 'José O’Neil')):
            self.assertEqual(tally.clean_name(given), clean)


class InPlaceOfNothing(Boards):
    def test_a_page_looks_at_what_is_kept_before_it_says_nothing_was_found(self):
        find = dict(ops=[dict(op='add', type='table', title='Testers', find='who tests', terms=['tester'])])
        replies = [find, dict(table=self.board + '/each')]
        self.app.routine_trigger_model = lambda prompt: json.dumps(replies.pop(0) if replies and not prompt.startswith((page_fill.WORDS[:60], page_fill.FILL[:60])) else {})
        self.app.routine_spawn = lambda target, key: target(key)
        node = self.act('new')['id']
        self.act('shape', id=node, say='who tests for us')
        [block] = self.act('read', id=node)['page']['blocks']
        self.assertEqual((block.get('missing'), len(block['rows'])), (None, 6))


class WhatIsMissing(unittest.TestCase):
    def test_amounts_of_one_column_are_written_alike(self):
        self.assertEqual(page_work.one_way([['Oak', '€14,250', '1.250'], ['Elm', '€12.480', '2,300'], ['Fern', '€1.300,50 fitted', ''], ['Moss', '€16,900.00', '']]),
                         [['Oak', '€14,250', '1.250'], ['Elm', '€12,480', '2,300'], ['Fern', '€1,300.50 fitted', ''], ['Moss', '€16,900.00', '']])
        self.assertEqual(page_work.one_way([['Oak', '€14.250'], ['Elm', '€12.480 until 14.02.2027']]), [['Oak', '€14.250'], ['Elm', '€12.480 until 14.02.2027']])

    def test_the_owner_is_no_row_and_a_name_is_one_persons(self):
        mail = lambda who, title='Hello', body='Happy birthday': dict(title=title, body=body, metadata={'from': who})  # noqa: E731
        for name, given, fine in (('Cleo Yarrow', [mail('Cleo Yarrow <c@example.com>')], True), ('Cleo Vance', [mail('Cleo Yarrow <c@example.com>')], False), ('Cleo', [mail('Cleo Yarrow')], True),
                                  ('Cleo Vance', [mail('Cleo Yarrow', body='Married now: Cleo Vance')], True), ('Robin Vale', [mail('Robin Vale')], False), ('Garden Quote', [mail('Oak Studio')], True)):
            with self.subTest(name=name, given=given):
                try:
                    page_work.named(name, given, {'robin vale'})
                    self.assertTrue(fine)
                except ValueError:
                    self.assertFalse(fine)

    def test_only_what_they_asked_for(self):
        page = dict(title='Energy bills', work=dict(asked=['my energy bills this year and the quote of Oak']), blocks=[dict(find='energy bills per month')])
        for said, kept in (('December', 'December'), ('dezember', 'dezember'), ('the quote of Oak', 'the quote of Oak'), ('December, no other messages reviewed', 'December'), ('currency not confirmed', ''),
                           ('Some matches may be unreviewed.', '')):
            self.assertEqual(page_work.asked_for(said, page), kept, said)


if __name__ == '__main__':
    unittest.main()
