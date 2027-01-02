"""Whole conversations about amounts in Chat, typed and in a talk: asked for, put on a chart, made a table, turned into euros (machine/app/answer_parts.py).
Made-up payments, and a stand-in for the model."""
import json
import unittest
from unittest import mock

from machine import owner_tools, turn_steps
from machine.admin import rates
from machine.app import answer_parts as ap, answer_shown as shown, main_chat, main_chat_voice
from machine.store import main_chat as lines
import test_answer_parts

MONTHS = {'2026-09': '200.00', '2026-10': '0.00', '2026-11': '3804.39', '2026-12': '-12.50'}


def paid(months, code='USD'):
    return {'rows': [{'id': 'pay:' + m, 'kind': 'payments', 'name': m, 'amount': f'{code} {a}', 'of': ['p' + m], 'paid': True} for m, a in months.items()], 'currency': code, 'total': f'{code} 3991.89', 'complete': True}


def load_tests(_loader, _tests, _pattern):
    return unittest.TestSuite(Asked(name) for name in Asked.__dict__ if name.startswith('test_'))


class Asked(test_answer_parts.Parts):
    def setUp(self):
        super().setUp()
        self.found, self.looks, real = paid(MONTHS), [], owner_tools.call

        def call(app, surface, name, *a, **kw):
            self.looks.append(name)
            return self.found if name == 'add_up_payments' else real(app, surface, name, *a, **kw)
        patched = mock.patch.object(owner_tools, 'call', call)
        patched.start()
        self.addCleanup(patched.stop)

    def chart(self, *months, **more):
        return {'kind': 'chart', 'title': 'Hosting', 'rows': [{'from': 'pay:' + m} for m in months or self.found_months()], **more}

    def found_months(self):
        return [r['name'] for r in self.found['rows']]

    def ask(self, **found):
        if found:
            self.found = paid(**found)
        self.say('What did I pay for hosting?', {'is': 'question', 'calls': [{'tool': 'add_up_payments', 'args': {}}], 'shows': None}, {'answer': 'About $3,992 in four months.', 'shows': None})
        self.assertEqual(self.looks.count('add_up_payments'), 1)
        self.looks.clear()
        self.prompts.clear()

    def last(self):
        return self.view()['lines'][-1]

    def bars(self):
        return [(r['name'], r['cells'][0], r.get('exact')) for r in self.part()['rows']]

    def one(self, text, **part):
        """One message, one turn of the model, and no look at anything."""
        self.prompts.clear()
        self.say(text, {'is': 'question', 'answer': 'There it is.', 'part': part, 'shows': part['kind']})
        self.assertEqual((len(self.prompts), self.looks), (1, []))
        return self.part()

    def test_put_them_on_a_chart_is_one_turn_with_the_same_numbers(self):
        self.ask()
        part = self.one('Put them on a chart', **self.chart())
        self.assertIn('pay:2026-11', self.prompts[0], 'what the answer rested on is there')
        self.assertEqual(self.bars(), [('Sep 2026', '$200', None), ('Oct 2026', '$0', None), ('Nov 2026', '$3,804', '$3,804.39'), ('Dec 2026', '−$13', '−$12.50')])
        self.assertEqual((part['kind'], part['rows'][3]['value']), ('chart', -12.5))

    def test_a_table_the_last_two_euros_and_november(self):
        self.ask(months={'2026-09': '200.00', '2026-10': '1250.00'})
        number = self.one('Chart it', **self.chart())['id']
        table = self.one('Make it a table', kind='table', of=number)
        self.assertEqual(([r['name'] for r in table['rows']], [r['cells'] for r in table['rows']], table['cols']), (['Sep 2026', 'Oct 2026'], [['$200'], ['$1,250']], ['Month', 'Amount']))
        with self.store.connect() as db:
            rates.keep(db, {'EUR': '1', 'USD': '1.25'})
        euros = self.one('And in euros?', kind='chart', of=number, currency='EUR')
        self.assertEqual(([r['cells'][0] for r in euros['rows']], euros['about']), (['€160', '€1,000'], 'In EUR, at today’s exchange rate'))
        self.found = paid({'2026-11': '90.00'})
        self.say('Add November', {'is': 'question', 'calls': [{'tool': 'add_up_payments', 'args': {}}], 'shows': 'chart'}, {'answer': 'Added.', 'part': {'kind': 'chart', 'of': number, 'rows': [{'from': 'pay:2026-11'}]}, 'shows': 'chart'})
        self.assertEqual(self.bars(), [('Sep 2026', '$200', None), ('Oct 2026', '$1,250', None), ('Nov 2026', '$90', None)])
        self.say('Only the last two', {'is': 'question', 'calls': [{'tool': 'change_rows', 'args': {'do': 'period', 'rows': [2, 3]}}], 'shows': None})
        self.assertEqual([r['name'] for r in self.part()['rows']], ['Oct 2026', 'Nov 2026'])

    def test_no_least(self):
        for months in ({'2026-12': '40.00'}, {'2026-11': '10.00', '2026-12': '40.00'}):
            self.ask(months=months)
            self.assertEqual(len(self.one('Make a chart of it', **self.chart())['rows']), len(months))
            self.assertEqual(len(self.one('As a table', kind='table', of=self.part()['id'])['rows']), len(months))

    def test_two_years(self):
        self.ask(months={f'{2025 + m // 12}-{m % 12 + 1:02}': f'{100 + m}.25' for m in range(24)})
        part = self.one('Put them on a chart', **self.chart())
        self.assertEqual((len(part['rows']), part['spans'][-1]), (24, [1, '24 months']))

    def test_two_currencies(self):
        self.found = paid({'2026-11': '100.00', '2026-12': '200.00'})
        self.found['rows'][1]['amount'] = 'EUR 200.00'
        with self.store.connect() as db:
            rates.keep(db, {'EUR': '1', 'USD': '1.25'})
        self.ask()
        self.say('Chart them', {'is': 'question', 'answer': 'There.', 'part': self.chart(), 'shows': 'chart'}, {'answer': 'In euros.', 'part': self.chart(currency='EUR'), 'shows': 'chart'})
        self.assertIn('the same unit. Of different currencies', self.prompts[-1])
        self.assertEqual(([b[1] for b in self.bars()], self.part()['about']), (['€80', '€200'], 'In EUR, at today’s exchange rate'))
        with mock.patch.object(rates, 'held', lambda db: {}), mock.patch.object(rates, 'fetch', side_effect=OSError):
            self.assertIn('no exchange rate', shown.turned(self.app, ['USD 1'], 'EUR')[1])

    def test_converted_says_so(self):
        self.found = {**paid({'2026-11': '100.00', '2026-12': '200.00'}), 'converted': True}
        self.ask()
        part = self.one('Chart them', **self.chart(title='Hosting, USD'))
        self.assertEqual((part['name'], part['about']), ('Hosting', 'In USD, at today’s exchange rate'))

    def test_the_year_before(self):
        self.found = {'complete': True, 'year_before': paid({'2026-11': '100.00', '2026-12': '200.00'})}
        self.ask()
        self.assertEqual([r['cells'] for r in self.one('Chart them', **self.chart('2026-11', '2026-12'))['rows']], [['$100'], ['$200']])

    def test_i_dont_see_it(self):
        self.ask()
        number = self.one('Put them on a chart', **self.chart())['id']
        again = self.one("I don't see it", kind='chart', of=number)
        self.assertNotEqual(again['id'], number)
        self.assertEqual(len(again['rows']), 4)

    def test_never_told_of_what_is_not_there(self):
        self.ask()
        claims = {'is': 'question', 'answer': 'The bar chart shows four months.', 'shows': 'chart'}
        self.say('Put them on a chart', claims, {**claims, 'part': self.chart()})  # no part: once more
        self.assertEqual(self.part()['kind'], 'chart')
        self.assertIn('there is no "part"', self.prompts[-1])
        table = {'kind': 'table', 'cols': ['Month', 'Paid'], 'rows': [{'from': 'pay:2026-09', 'cells': ['2026-09', 'USD 200.00']}]}
        self.say('No, a chart', {**claims, 'part': table}, {**claims, 'part': self.chart()})  # another kind: never without a word
        self.assertIn('your "part" is a table', self.prompts[-1])
        self.say('And as a chart again', claims, claims, {'answer': 'That didn’t work: I have no amounts by week.', 'shows': None})
        self.assertEqual((self.last()['text'], 'part' in self.last()), ('That didn’t work: I have no amounts by week.', False))
        self.assertIn('Nothing new is on their screen', self.prompts[-1])
        self.say('Once more', claims, claims, claims)
        self.assertEqual(('part' in self.last(), 'bar chart' in self.last()['text'], 'on the screen' in self.last()['text']), (False, False, True))
        calls = {'is': 'question', 'calls': [{'tool': 'add_up_payments', 'args': {}}], 'shows': 'chart'}
        self.say('Again', calls, calls, calls, {**claims, 'part': {'kind': 'chart', 'rows': []}}, {**claims, 'part': self.chart()})  # wrong in its last round: one further
        self.assertEqual(self.part()['id'], self.last()['id'])

    def test_what_is_kept(self):
        self.ask()
        kept = lambda: [json.loads(r[0] or '{}').get('basis') for r in self.rows("SELECT data FROM main_chat WHERE who='machine' ORDER BY id")]  # noqa: E731
        self.assertEqual(kept()[0][0][0], 'add_up_payments')
        self.assertNotIn('basis', self.last(), 'not on the page')
        for n in range(ap.BACK + 2):
            self.say(f'Thanks {n}', {'is': 'question', 'answer': 'Sure.', 'shows': None})
        self.assertFalse(any(kept()))
        turn = ap.Turn(self.app, [{'id': 1}], 'chat')
        big = [('search_messages', {'messages': [{'id': n, 'text': f'{n} words ' * 40} for n in range(60)]}), ('add_up_payments', paid(MONTHS)), ('list_todos', {'todos': [1]}), ('ask', {'error': '1'})]
        self.assertEqual(turn.basis(big)[0][0], 'add_up_payments')
        self.assertLessEqual(sum(len(text) for _, text in turn.basis(big)), ap.KEPT_PAID)

    def test_amounts_as_the_owner_writes_them(self):
        value = {'kind': 'table', 'cols': ['Month', 'Paid in USD', 'Seats'], 'rows': [{'from': 'pay:2026-11', 'cells': ['2026-11', '3804.39', '4']}]}
        part, wrong = ap.check(self.app, value, [('add_up_payments', self.found), ('x', {'n': '4 seats'})])
        self.assertIsNone(wrong)
        self.assertEqual((part['cols'], part['rows'][0]['cells'][1:]), (['Month', 'Paid', 'Seats'], ['3804.39 USD', '4']))
        row = ap.texts(self.app, part)[1]
        self.assertEqual((row['name'], row['cells']), ('Nov 2026', ['$3,804.39', '4']))
        for text, want in (('You paid **USD 1,214.73** in all, and EUR 90.', 'You paid **$1,214.73** in all, and €90.'), ('1.214,50 EUR or -40 USD', '€1,214.50 or −$40'), ('ISO 9001, USD and CAD 3D', 'ISO 9001, USD and CAD 3D'), ('SKU-EUR 12-34', 'SKU-EUR 12-34')):
            self.assertEqual(shown.in_text(text), want)
        for cell, exact, bar in (('USD 1250.00', '$1,250', '$1,250'), ('-40.5 EUR', '−€40.50', '−€41'), ('0.49 USD', '$0.49', '$0.49'), ('12 days', '12 days', '12 days'), ('Included', 'Included', 'Included'), ('12345', '12,345', '12,345'), ('2026', '2,026', '2,026')):
            self.assertEqual((shown.shown_cell(cell), shown.shown_cell(cell, whole=True)), (exact, bar))

    def in_talk(self, text, *replies, chat=True):
        self.replies, self.number, self.steps = list(replies), self.number + 1, []
        found = {'chat': chat, 'at': 0, 'turn': {}, 'spans': {}}
        with self.store.connect() as db:
            row = lines.line(db, lines.add(db, f'talk-said-{self.number}', 'owner', text, via='voice'))
        real = turn_steps.showing

        def model(_config, prompt):
            if 'numbers in digits' not in prompt:  # Ask's own
                return '{}'
            self.prompts.append(prompt)
            return json.dumps(self.replies.pop(0))
        self.app.ask_model = model
        with mock.patch.object(turn_steps, 'showing', lambda show, *a, **kw: real(show and (lambda words, look: (self.steps.append(words), show(words, look))), *a, **kw)), \
                mock.patch.object(type(self.app), 'talk', mock.Mock(open={'t1': found}, get=lambda _: found, gone=lambda _: False)):
            return self.app.talk_chat(found, 't1', row, text, [])

    def test_in_a_talk(self):
        out = self.in_talk('What did I pay for hosting?', {'is': 'question', 'calls': [{'tool': 'add_up_payments', 'args': {}}], 'shows': None}, {'answer': 'About $3,992.', 'shows': None})
        self.assertEqual(out['say'], 'About $3,992.')
        self.assertFalse([s for s in self.steps if 'to-dos' in s], 'the pill says what it does, not the look at the list before it')
        self.assertIn('numbers in digits', self.prompts[-1])
        self.looks.clear()
        out = self.in_talk('Put them on a chart', {'is': 'question', 'answer': 'November stands out, about $3,800.', 'part': self.chart(), 'shows': 'chart'})
        self.assertEqual((out['say'], self.looks, len(self.bars())), ('November stands out, about $3,800.', ['list_todos'], 4))
        out = self.in_talk('Show me the chart', {'is': 'question', 'answer': 'Here it is.', 'part': self.chart(), 'shows': 'chart'}, chat=False)
        self.assertEqual(out['say'], 'I can only show that in Chat.')
        self.in_talk('Chart it again', {'is': 'question', 'calls': [{'tool': 'add_up_payments', 'args': {}}], 'shows': 'chart'}, {'answer': 'There.', 'part': self.chart(), 'shows': 'chart'})
        self.assertIn('Making the chart', self.steps)

    def test_numbers_said_in_words_read_as_digits(self):
        for said, written, want in (('November stands out, about three thousand eight hundred dollars.', 'November stands out, about $3,800.', 'November stands out, about $3,800.'),
                                    ('Je betaalde ongeveer drieduizend achthonderd euro in vier maanden.', 'Je betaalde ongeveer €\u00a03.800 in 4 maanden.', 'Je betaalde ongeveer €\u00a03.800 in 4 maanden.'),
                                    ('It was 3,804 dollars in all.', 'It was $3,804 in all.', 'It was 3,804 dollars in all.'), ('Shall I look at something else for you?', 'That was $40.', 'Shall I look at something else for you?'),
                                    ('One moment, November was the highest.', 'November was the highest.', 'One moment, November was the highest.')):
            self.assertEqual(main_chat_voice.in_digits(said, written), want)
        found = {'chat': True, 'main': True, 'turn': {'words': 'About $3,800 in November.'}}
        with self.store.connect() as db:
            for n, text in enumerate(('About three thousand', 'eight hundred dollars in November.')):
                db.execute('INSERT INTO talk_lines(suggestion_id,talk_id,role,text,at) VALUES(?,?,?,?,?)', ('', 't9', 'assistant', text, n))
                main_chat_voice.heard(db, found, 't9', 'assistant', text, turn=5)
            self.assertEqual([r[0] for r in db.execute("SELECT text FROM talk_lines WHERE talk_id='t9' ORDER BY id")][0], 'About three thousand')
        self.assertEqual(self.last()['text'], 'About $3,800 in November.')
