"""Charts, messages with marked words, and what changed in a text, under an answer in Chat (machine/app/answer_shown.py). Made-up messages."""
import datetime as dt
import unittest

from machine import locale_prefs
from machine.app import answer_parts as ap, answer_shown as shown
import test_answer_parts

MONTHS = (('2026-08', '$310'), ('2026-09', '$328'), ('2026-10', '$322'), ('2026-11', '$345'), ('2026-12', '$330'), ('2027-01', '$570'))


def load_tests(_loader, _tests, _pattern):
    return unittest.TestSuite([*(Shown(name) for name in Shown.__dict__ if name.startswith('test_')), *(Plain(name) for name in Plain.__dict__ if name.startswith('test_'))])


class Plain(unittest.TestCase):
    def test_amounts(self):
        for text, want in (('$1,250', (1250, 'usd')), ('USD 1,250', (1250, 'usd')), ('€1.250,50', (1250.5, 'eur')), ('1,5 %', (1.5, '%')), ('-3.25', (-3.25, '')), ('−€40', (-40, 'eur')), ('(120)', (-120, '')), ('12 to 14', None), ('none', None), ('1 250 kr', (1250, 'kr'))):
            self.assertEqual(shown.amount(text), want, text)

    def test_words_that_changed(self):
        self.assertEqual(shown.words('Notice is 30 days, in writing.', 'Notice is 90 days, in writing.'), [['', 'Notice is '], ['-', '30'], ['+', '90'], ['', ' days, in writing.']])
        self.assertEqual(shown.words('The rent for the year is due on the first', 'The rent for the year is due in two parts'), [['', 'The rent for the year is due '], ['-', 'on the first'], ['+', 'in two parts']])
        self.assertEqual(shown.words('All of this is gone', 'Something else entirely here'), [['-', 'All of this is gone'], ['+', 'Something else entirely here']])
        self.assertEqual(shown.words('', 'New line'), [['+', 'New line']])

    def test_what_is_beside_marked_words(self):
        text = shown.plain('First sentence here. ' * 9 + 'Mornings are best, and not on Wednesdays this month. ' + 'And so on it goes. ' * 9)
        before, mark, after = shown.around(text, *shown.place(text, 'not on  wednesdays'))
        self.assertEqual(mark, 'not on Wednesdays')
        self.assertTrue(before.endswith('Mornings are best, and ') and after.startswith(' this month.'))
        self.assertLess(len(before) + len(after), 2 * shown.BESIDE + 6)
        self.assertIsNone(shown.place(text, 'never on Sundays'))
        self.assertIsNone(shown.place(text, ' '))


class Shown(test_answer_parts.Parts):
    def mail(self, body, title='Hosting', source='m1', who='Robin Vale <robin@vale.example>'):
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': source, 'kind': 'gmail.message', 'occurred_at': '2026-12-29T09:00:00+00:00', 'title': title, 'body': body, 'deleted': False,
                                              'metadata': {'from': who, 'to': 'pat@acme.example'}}])
        return self.rows('SELECT id FROM events WHERE source_id=?', source)[0][0]

    def check(self, part, *found):
        return ap.check(self.app, part, [('search_messages', {'messages': [{'id': i, 'text': t} for i, t in found]})])

    def put(self, part, *found):
        """An answer with this part, as the model would give it."""
        from machine.store import main_chat
        made, wrong = self.check(part, *found)
        self.assertIsNone(wrong)
        with self.store.connect() as db:
            return main_chat.add(db, f"said-{part['kind']}", 'machine', 'Here.', data={'part': made})

    def chart(self, rows=MONTHS):
        n = self.mail(' '.join(f'{m} {v}' for m, v in rows))
        return {'kind': 'chart', 'title': 'Hosting costs', 'rows': [{'from': str(n), 'cells': [m, v]} for m, v in rows]}, (n, ' '.join(v for _, v in rows))

    def test_a_chart_and_its_period(self):
        part, found = self.chart()
        number = self.put({**part, 'rows': part['rows'][::-1]}, found)  # the oldest comes first, however it was given
        part = self.part()
        self.assertEqual([(r['name'], r['value']) for r in part['rows']][-2:], [('Dec 2026', 330), ('Jan 2027', 570)])
        self.assertEqual([(r['short'], r['year']) for r in part['rows'] if r.get('year')], [('Aug', 2026), ('Jan', 2027)])
        self.assertEqual((part['spans'], part['span']), ([[4, 'Last 3 months'], [1, '6 months']], 1))
        self.assertNotIn('picks', part)
        self.act('main_chat_part', id=number, do='period', rows=[4, 6])
        self.assertEqual((self.nrs(), self.part()['undo']), ([4, 5, 6], 'Nov 2026 to Jan 2027'))
        self.assertEqual(self.part()['span'], 4)
        self.act('main_chat_part', id=number, do='period', rows=[2, 6])  # further back again
        self.assertEqual(self.nrs(), [2, 3, 4, 5, 6])
        self.assertEqual(self.part()['spans'][0], [0, 'Sep 2026 to Jan 2027'])
        self.act('main_chat_part', id=number, do='undo')
        self.assertEqual(self.nrs(), [4, 5, 6])
        for rows in ([6, 4], [4], [1, 9]):
            with self.assertRaises(ValueError):
                ap.change(self.app, number, 'period', rows)

    def test_an_amount_at_the_wrong_bar(self):
        ids = [self.mail(f'Invoice for {m}: {v}', source=m) for m, v in MONTHS]
        rows = [{'from': str(i), 'cells': [m, v]} for i, (m, v) in zip(ids, MONTHS)]
        found = [(i, v) for i, (_, v) in zip(ids, MONTHS)]
        self.assertIsNone(self.check({'kind': 'chart', 'rows': rows}, *found)[1])
        rows[0]['cells'][1], rows[1]['cells'][1] = rows[1]['cells'][1], rows[0]['cells'][1]
        self.assertIn('rests on', self.check({'kind': 'chart', 'rows': rows}, *found)[1])

    def test_what_the_bars_stand_for(self):
        rows = lambda *dates: [{'cells': [d, '1']} for d in dates]  # noqa: E731
        for dates, unit in ((('2024', '2025', '2026'), 'year'), (('2027-01-04', '2027-01-11', '2027-01-25'), 'week'), (('2027-01-04', '2027-01-05'), 'day'), (('Aster', 'Birch', 'Cedar'), None),
                            (('2026-13', '2026-12'), None), (('2026-12', '2026-12'), None), (('2026-12', 'Birch'), None)):
            self.assertEqual(shown.dated(rows(*dates))[1], unit, dates)
        self.put(*self.chart((('Aster', '€12'), ('Birch', '€10'), ('Cedar', '€14'), ('Dune', '€9'))))  # no dates: no period, and the order they came in
        part = self.part()
        self.assertEqual(([r['name'] for r in part['rows']], 'spans' in part, part['years']), (['Aster', 'Birch', 'Cedar', 'Dune'], False, False))

    def test_months_called_by_their_names(self):
        def made(names, source=None, bodies='', on='2026-12-29'):
            self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': (source or 'names') + on, 'kind': 'gmail.message', 'occurred_at': f'{on}T09:00:00+00:00', 'title': 'Visitors', 'body': f'Visitors by month. {bodies}',
                                                  'deleted': False, 'metadata': {'from': 'Robin Vale <robin@vale.example>', 'to': 'pat@acme.example'}}])
            n = self.rows('SELECT id FROM events WHERE source_id=?', (source or 'names') + on)[0][0]
            rows, unit = shown.dated(shown.by_month(self.app, [{'ref': {'event': n}, 'cells': [x, str(k)]} for k, x in enumerate(names)]))
            return [r['cells'][0] for r in rows], unit
        year = ['2026-10', '2026-11', '2026-12']
        for names in (('October', 'November', 'December'), ('okt.', 'nov', 'dec'), ('octobre', 'novembre', 'décembre'), ('10月', '11月', '12月'), ('10월', '11월', '12월'), ('октябрь', 'ноябрь', 'декабрь'),
                      ('outubro de 2026', 'novembro', 'dezembro'), ("Oct '26", 'Nov', 'Dec'), ('December', 'November', 'October')):
            self.assertEqual(made(names), (year, 'month'), names)
        self.assertEqual(made(('Nov', 'Dec', 'Jan'), on='2027-01-02')[0], ['2026-11', '2026-12', '2027-01'])
        self.assertEqual(made(('January', 'July', 'December'), on='2026-11-02')[0], ['2026-01', '2026-07', '2026-12'], 'a budget for the year')
        for names, bodies in ((('October', 'November', 'Christmas'), ''), (('Ann', 'May', 'June'), ''), (('May', 'June', 'July'), 'These are of 2023.')):
            self.assertEqual(made(names, bodies=bodies, source=bodies), (list(names), None), names)

    def test_each_change_has_its_own_row(self):
        pairs = lambda a, b: shown.paired(a.split('|'), b.split('|'))  # noqa: E731
        self.assertEqual(pairs('Main: salmon or risotto.|It is €38 each.', 'Main: chicken or risotto.|It is €42 each.|Drinks are not included.'),
                         [('Main: salmon or risotto.', 'Main: chicken or risotto.'), ('It is €38 each.', 'It is €42 each.'), ('', 'Drinks are not included.')])
        self.assertEqual(pairs('No bikes in the hall.|The gate closes at 20:00.', 'The gate closes at 22:00.'), [('No bikes in the hall.', ''), ('The gate closes at 20:00.', 'The gate closes at 22:00.')])
        self.assertEqual(pairs('会議は10時に始まります。', '会議は11時に始まります。|昼食が出ます。'), [('会議は10時に始まります。', '会議は11時に始まります。'), ('', '昼食が出ます。')])
        self.assertEqual(shown.lines_of('We open at 9. Lunch is at 12, e.g. soup. Bring €5.\nBye'), ['We open at 9.', 'Lunch is at 12, e.g. soup.', 'Bring €5.', 'Bye'])

    def test_what_changed_is_found_by_its_words(self):
        n = self.mail('Terms\nNotice is 30 days.', title='Lease of the studio')
        found = shown.what_changed(self.app, {'about': 'lease studio'})
        self.assertEqual(([x['id'] for x in found['found']], found['found'][0]['earlier']), ([n], False))
        self.mail('Terms\nNotice is 90 days.', title='Lease of the studio')
        found = shown.what_changed(self.app, {'about': 'lease studio'})
        self.assertEqual((found['ids'], found['changes']), ([n], 1))
        self.assertNotIn('30', str(found))
        a, b = (self.mail(f'Price list\nA box of paper is {x}.\nTape is €4.', t, t, 'Ann <ann@aster.example>') for t, x in (('Price list', '€21'), ('New price list', '€24')))
        self.assertEqual(shown.what_changed(self.app, {'about': 'price list'})['ids'], sorted([a, b]))
        self.assertIn('nothing found', shown.what_changed(self.app, {'about': 'submarine'})['error'])

    def test_the_words_come_along_with_an_answer(self):
        n = self.mail('Visitors park behind the building.')
        source = {'type': 'message', 'id': n, 'read': 'read_thread'}
        turn = ap.Turn(self.app, [{'id': 1}], 'chat')
        found, on = turn.looked({'answer': 'Behind it.', 'sources': [source]}, True)
        self.assertTrue(on and 'Visitors park behind' in found['sources'][0]['words'] and 'earlier' not in found['sources'][0])
        self.assertEqual(turn.looked({'answer': 'Behind it.', 'sources': [source]}, False), ({'answer': 'Behind it.', 'sources': [source]}, False))
        self.assertFalse(turn.looked({'answer': 'Behind it, no word on a change.', 'sources': [source], 'partly': True}, False)[1])
        self.mail('Visitors park in front of the building.')  # it said something else before, which Ask doesn't see
        found, on = turn.looked({'answer': 'In front, no word on a change.', 'sources': [source], 'partly': True}, False)
        self.assertTrue(on and found['sources'][0]['earlier'])

    def test_a_month_in_their_language(self):
        for lang, want in (('nl', 'aug 2025'), ('ja', '2025年8月'), ('en', 'Aug 2025')):
            locale_prefs._current.update(language=lang)
            self.assertEqual(shown.date_name(dt.date(2025, 8, 1), 'month', True), want)

    def test_the_amounts_the_answer_names(self):
        from machine.store import main_chat
        made, _ = self.check(*self.chart())
        with self.store.connect() as db:
            main_chat.add(db, 'said-two', 'machine', '$570 in January, against $330 in December.', data={'part': made})
        self.assertEqual([r['n'] for r in self.part()['rows'] if r.get('said')], [5, 6])

    def test_a_chart_only_of_amounts_that_are_there(self):
        part, found = self.chart()
        self.assertIn('is in none of the results', self.check({**part, 'rows': [*part['rows'][:5], {**part['rows'][5], 'cells': ['Jan', '$999']}]}, found)[1])
        self.assertIn('same unit', self.check({**part, 'rows': [*part['rows'][:5], {**part['rows'][5], 'cells': ['Jan', '€570']}]}, found)[1])
        self.assertIn('not one amount', self.check({**part, 'rows': [*part['rows'][:5], {**part['rows'][5], 'cells': ['Jan', '']}]}, found)[1])
        for n in (1, 2):  # asked for, so there is no least
            self.assertIsNone(self.check({**part, 'rows': part['rows'][:n]}, found)[1])
        self.assertIn(f'at most {shown.POINTS}', shown.chart([{'cells': ['x', '$1']}] * (shown.POINTS + 1)))

    def test_messages_with_the_words_that_count(self):
        n = self.mail('Hi Pat,\n\nMornings are best, and not on\nWednesdays this month.\n\nRobin')
        one = lambda quote, i=n: self.check({'kind': 'messages', 'rows': [{'id': str(i), 'quote': quote}]}, (n, ''))  # noqa: E731
        self.assertIn('is not in message', one('never on Wednesdays')[1])
        self.assertIn('no message with the id', one('Mornings', n + 50)[1])
        self.put({'kind': 'messages', 'rows': [{'id': str(n), 'quote': 'not on Wednesdays'}]}, (n, ''))
        row = self.part()['rows'][0]
        self.assertEqual((row['name'], row['line'], row['quote'][1]), ('Robin Vale', 'Dec 29, 2026 · Gmail', 'not on Wednesdays'))
        self.assertEqual(row['event'], n)
        self.mail('Any day is fine.')  # edited since: the words aren't there any more
        self.assertTrue(self.part()['rows'][0]['gone'])

    def test_what_changed_since_an_earlier_reading(self):
        n = self.mail('Terms\nNotice is 30 days.\nRent is due on the first.', title='Lease')
        self.assertIn('no earlier reading', shown.what_changed(self.app, {'ids': [n]})['error'])
        self.mail('Terms\nNotice is 90 days.\nRent is due on the first.\nNo pets.', title='Lease')
        found = shown.what_changed(self.app, {'ids': [n]})
        self.assertEqual(found['changes'], 2)
        self.assertNotIn('30', str(found), 'what it said before goes to no model')
        number = self.put({'kind': 'differences', 'title': 'Lease', 'rows': [{'id': str(n)}]}, (n, ''))
        part = self.part()
        self.assertEqual(part['rows'][0]['marks'], [['', 'Notice is '], ['-', '30'], ['+', '90'], ['', ' days.']])
        self.assertEqual(part['rows'][1]['marks'], [['+', 'No pets.']])
        self.assertTrue(part['about'].startswith('Since '))
        with self.store.connect() as db:
            from machine.store import main_chat
            line = main_chat.line(db, number)
        text = ap.as_text(self.app, line['data']['part'])
        self.assertEqual(text, '1. Notice is 90 days.\n2. No pets.', 'nor to another app')
        self.assertNotIn('30', str(ap.told(self.app, [{'answers': [line]}])))
        with self.store.connect() as db:  # cleared at its source: nothing of it is left here
            db.execute("UPDATE event_versions SET body='',state='cleared'")
        self.assertTrue(all(r['gone'] for r in self.part()['rows']))

    def test_between_two_texts(self):
        a, b = self.mail('Price: €990\nDelivery in 21 days', 'Offer', 'a'), self.mail('Price: €940\nDelivery in 21 days', 'New offer', 'b')
        self.put({'kind': 'differences', 'rows': [{'id': str(a)}, {'id': str(b)}]}, (a, ''), (b, ''))
        part = self.part()
        self.assertEqual((part['name'], part['about'], len(part['rows'])), ('What changed', 'Offer and New offer', 1))
        self.assertIn('say so in the answer', self.check({'kind': 'differences', 'rows': [{'id': str(a)}, {'id': str(a)}]}, (a, ''))[1] or '')

    def test_only_what_the_chat_may_read(self):
        n = self.mail('Terms', source='kept')
        self.app.ai_messages = lambda *a, **kw: ([], [])
        self.assertEqual(shown.what_changed(self.app, {'ids': [n]}), {'error': 'ids are one or two ids that the results gave'})
        self.assertIn('can\'t be read', self.check({'kind': 'messages', 'rows': [{'id': str(n), 'quote': 'Terms'}]}, (n, ''))[1])
