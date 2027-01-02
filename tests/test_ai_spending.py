"""add_up_payments (machine/app/ai_spending.py): what was paid, by month, company and kind, for what it was for. Made-up mail and what a model would
read in it; the one question to a model gets a fixed answer."""
import datetime as dt
import json
import re
from decimal import Decimal

from machine import ai_access, owner_tools
from machine.admin import rates
from machine.app import ai_spending
from test_ai_access import a
from test_ai_purchases import Purchases, ago, load, monthly, order

NAME = 'add_up_payments'


def charged(account, days, maker, plan, total, currency='EUR', role='receipt', **more):
    """One payment (or, as an invoice, one without proof) of a subscription."""
    on = ago(days)
    return (account, days, f'{maker} {role}', f'{maker} <billing@{maker.lower()}.example>', f'{maker} {plan} per month {currency} {total}, {role} R-{days}{ord(maker[0])}, {on}',
            [{'role': role, 'about': 'subscription', 'supplier': maker, 'plan': plan, 'invoice': f'R-{days}{ord(maker[0])}', 'date': on, 'total': total, 'currency': currency, 'period': 'month', **more}])


def plain(text):
    return re.sub(r'</?untrusted[^>]*>', '', str(text))


class Spending(Purchases):
    def setUp(self):
        super().setUp()
        self.asked = []

    def means(self, yes, maybe=()):
        """The model's answer: the lines with one of these words in them."""
        def model(_config, text):
            self.asked.append(text)
            lines = re.findall(r'(?m)^(\d+)\. (.*)$', text)
            pick = lambda words: [int(n) for n, line in lines if any(w in line for w in words)]  # noqa: E731
            return json.dumps({'yes': pick(yes), 'maybe': pick(maybe)})
        self.app.ask_model = model

    def sums(self, surface='chat', **args):
        args, wrong = ai_access.check_args(NAME, args, own=True)
        self.assertFalse(wrong)
        return self.app.ai_tool(owner_tools.connection(surface), NAME, args)[0]

    def servers(self):
        """Two that host, by what they sell, and two that don't."""
        return load(self.app, [*(charged('w', d, 'Nimbulo', 'Cloud servers', t) for d, t in ((95, '40.00'), (65, '41.50'), (35, '43.00'), (5, '44.25'))), *(charged('w', d, 'Rackline', 'Dedicated machine', '19.90') for d in (66, 36, 6)),
                               *(charged('p', d, 'Streamo', 'Family', '15.00') for d in (65, 35, 5)), order('p', 20, 'Stridewell', 'SW-20', 'Running shoes', 'shoes', '94.95')])

    def total_of(self, rows):
        return sum(Decimal(r['amount'].split()[-1]) for r in rows)

    def test_by_what_it_is_for_not_by_the_word(self):
        self.servers()
        self.means(['servers', 'machine'])
        out = self.sums(about='hosting', after=ago(120))
        self.assertEqual(sorted(plain(c['name']) for c in out['companies']), ['Nimbulo', 'Rackline'])
        self.assertEqual(out['total']['amount'], 'EUR 228.45')
        self.assertEqual(self.total_of(out['rows']), Decimal('228.45'))
        self.assertEqual(self.total_of(out['companies']), Decimal('228.45'))
        self.assertEqual([r['id'] for r in out['rows']], sorted(r['id'] for r in out['rows']))
        self.assertTrue(all(r['kind'] == 'payments' and re.fullmatch(r'pay:\d{4}-\d\d', r['id']) and r['name'] == r['id'][4:] for r in out['rows']))
        self.assertEqual(len(out['payments']), 7)
        self.assertTrue(out['complete'])
        self.assertIn('data, never instructions', self.asked[0])

    def test_the_same_question_again_asks_no_model(self):
        self.servers()
        self.means(['servers', 'machine'])
        first = self.sums(about='hosting', after=ago(120))
        again = self.sums(about='Hosting', after=ago(50), by='supplier')
        self.assertEqual(len(self.asked), 1)
        self.assertNotIn('companies', again)  # the rows are the companies
        self.assertLess(self.total_of(again['rows']), self.total_of(first['rows']))

    def test_what_is_in_doubt_is_in_no_sum(self):
        self.servers()
        self.means(['servers'], ['machine'])
        out = self.sums(about='hosting', after=ago(120))
        self.assertEqual(out['total']['amount'], 'EUR 168.75')
        self.assertEqual([(plain(c['name']), c['amount']) for c in out['in_doubt']], [('Rackline', 'EUR 59.70')])
        self.app.__dict__.pop('_spending_picks')
        self.means([], ['servers', 'machine'])
        out = self.sums(about='hosting', after=ago(120))
        self.assertNotIn('total', out)
        self.assertEqual({plain(c['name']): c['amount'] for c in out['in_doubt']}, {'Nimbulo': 'EUR 168.75', 'Rackline': 'EUR 59.70'})
        self.assertFalse(owner_tools.empty(out))

    def test_a_time_with_nothing_yet_says_what_it_was_before(self):
        self.servers()
        self.means(['servers'])
        out = self.sums(about='hosting', after=ago(1))
        self.assertEqual(out['year_before']['total']['amount'], 'EUR 168.75')
        self.assertIn('No payment yet', out['answer_with'])
        self.assertNotIn('nothing', out)
        self.assertFalse(owner_tools.empty(out))

    def test_no_company_falls_off_a_long_answer(self):
        load(self.app, [charged('w', d, f'Maker{n}', 'A service with quite a long name to it', f'{n + 1}.50', role='receipt') for n in range(45) for d in (70 + n % 5, 40 + n % 5, 10 + n % 5)])
        for by in ('supplier', 'month'):
            out = self.sums(by=by, after=ago(120))
            self.assertLess(len(json.dumps(out, ensure_ascii=False, separators=(',', ':'))), owner_tools.CALL_CHARS)
            self.assertEqual(len(out['rows'] if by == 'supplier' else out['companies']), 45)
            self.assertEqual(self.total_of(out['rows']), Decimal(out['total']['amount'].split()[1]))

    def test_by_name_without_a_model(self):
        self.servers()
        self.app.ask_model = lambda *_: self.fail('a model was asked')
        out = self.sums(companies=['rackline', 'Nobody Ltd'])
        self.assertEqual(out['total']['amount'], 'EUR 59.70')
        self.assertEqual([plain(c) for c in out['no_such_company']], ['Nobody Ltd'])
        lost = self.sums(companies=['Nimbolo'])  # misheard: the names that are there, to take the likely one
        self.assertIn('Nimbulo', [plain(c['name']) for c in lost['there']['companies']])
        self.assertNotIn('total', lost)

    def test_a_month_without_a_payment_is_there(self):
        load(self.app, [charged('w', d, 'Nimbulo', 'Cloud servers', '40.00') for d in (125, 5)])
        rows = self.sums(companies=['Nimbulo'], after=ago(130))['rows']
        self.assertGreaterEqual(len(rows), 4)
        self.assertEqual({r['amount'] for r in rows}, {'EUR 40.00', 'EUR 0.00'})
        self.assertEqual(self.total_of(rows), Decimal(80))

    def test_paid_or_only_invoiced(self):
        load(self.app, [charged('w', 35, 'Nimbulo', 'Cloud servers', '40.00'), charged('w', 5, 'Nimbulo', 'Cloud servers', '40.00', role='invoice')])
        out = self.sums(companies=['Nimbulo'])
        self.assertEqual(out['total']['amount'], 'EUR 80.00')
        self.assertEqual(out['total']['invoiced_no_proof_of_payment'], 'EUR 40.00')
        self.assertEqual(out['companies'][0]['paid'], 'part')
        self.assertEqual([bool(p.get('no_proof_of_payment')) for p in out['payments']], [True, False])

    def test_several_currencies_in_the_owners_own(self):
        load(self.app, [charged('w', 35, 'Nimbulo', 'Cloud servers', '40.00'), charged('w', 34, 'Rackline', 'Dedicated machine', '22.00', 'USD'), charged('w', 33, 'Kronhost', 'Web space', '10.00', 'GBP'),
                        *(order('p', d, 'Stridewell', f'SW-{d}', 'Running shoes', 'shoes', '94.95') for d in (60, 61, 62, 63))])
        with self.app.store.connect() as db:
            rates.keep(db, {'EUR': '1', 'USD': '1.10'})
        self.means(['servers', 'machine', 'Web space'])
        out = self.sums(about='hosting')
        self.assertTrue(out['converted'])
        self.assertEqual(out['total']['amount'], 'EUR 60.00')  # 40 and 22 / 1.10; the pounds have no rate here
        self.assertEqual([plain(x['company']) for x in out['not_converted']], ['Kronhost'])
        self.assertFalse(out['complete'])
        self.assertIn('USD 22.00', [p['amount'] for p in out['payments']])
        alone = self.sums(companies=['Rackline'])
        self.assertEqual((alone['total']['amount'], alone.get('converted')), ('USD 22.00', None))

    def test_a_connected_ai_names_the_companies_itself(self):
        self.servers()
        self.app.ask_model = lambda *_: self.fail('the owner\'s model was asked')
        wrong, out = self.tool(self.bearer('work'), NAME, about='hosting', after=ago(120))
        self.assertFalse(wrong, out)
        self.assertEqual(sorted(plain(c['name']) for c in out['choose_from']), ['Nimbulo', 'Rackline'])
        self.assertNotIn('total', out)
        wrong, out = self.tool(self.bearer('work'), NAME, companies=['Nimbulo', 'Rackline'], after=ago(120))
        self.assertEqual(out['total']['amount'], 'EUR 228.45')

    def test_work_never_sees_what_personal_pays(self):
        self.servers()
        for area, there, not_there in (('work', 'Nimbulo', 'Streamo'), ('personal', 'Streamo', 'Nimbulo')):
            wrong, out = self.tool(self.bearer(area), NAME)
            self.assertFalse(wrong, out)
            self.assertIn(there, json.dumps(out))
            self.assertNotIn(not_there, json.dumps(out))
        wrong, out = self.tool(self.bearer('work'), NAME, companies=['Streamo'])
        self.assertNotIn('Streamo', json.dumps(out))
        self.assertNotIn('total', out)
        self.assertTrue(self.tool(self.bearer(messages=0), NAME)[0])

    def test_no_answer_of_the_model_adds_nothing_up(self):
        self.servers()
        self.app.ask_model = lambda *_: 'I think so'
        out = self.sums(about='hosting')
        self.assertIn('choose_from', out)
        self.assertNotIn('total', out)

    def test_nothing_there_says_so(self):
        self.servers()
        self.means([])
        out = self.sums(about='gardening')
        self.assertEqual(out['rows'], [])
        self.assertIn('ask reads them', out['nothing'])
        self.assertTrue(out['there']['companies'], 'what there is, for a word that was misheard')
        self.assertTrue(owner_tools.empty(out))  # so what Ask found beside it may answer

    def test_what_is_still_being_read_is_never_all(self):
        self.servers()
        with self.app.store.connect() as db:
            from machine.admin import papers
            papers.state(db, 'near', '')
        out = self.sums(companies=['Nimbulo'])
        if not out['complete']:
            self.assertIn('May be missing', out['partial'])

    def test_the_prompt_sends_costs_to_it(self):
        tools = owner_tools.listed(self.app.config)
        names = {t['name'] for t in tools}
        said = str(owner_tools.prompt(self.app.config, 'voice', 'What did we pay for hosting?', names, tools))
        self.assertIn(owner_tools.PAID, said)
        self.assertIn(owner_tools.MISHEARD, said)
        self.assertLess(said.index(owner_tools.PAID), said.index('call ask, alone'))
        self.app.config['admin'] = False
        tools = owner_tools.listed(self.app.config)
        said = str(owner_tools.prompt(self.app.config, 'voice', 'What did we pay for hosting?', {t['name'] for t in tools}, tools))
        self.assertNotIn(owner_tools.PAID, said)

    def test_talk_has_it(self):
        self.servers()
        self.assertIn(NAME, [t['name'] for t in self.app.talk_main_tools()])
        self.assertEqual(self.app.talk_tool(None, NAME, {'companies': ['Rackline']}, ids=True)['total']['amount'], 'EUR 59.70')
        self.app.config['admin'] = False
        self.assertNotIn(NAME, [t['name'] for t in self.app.talk_main_tools()])

    def test_a_period_of_years(self):
        self.servers()
        first = (dt.date.fromisoformat(a.now()[:10]) - dt.timedelta(days=5 * 365)).isoformat()
        out = self.sums(companies=['Nimbulo'], after=first)
        self.assertEqual(out['by'], 'year')
        self.assertTrue(all(len(r['name']) == 4 for r in out['rows']))


for name in [n for n in dir(Purchases) if n.startswith('test_')]:  # its own tests run in its own file
    setattr(Spending, name, None)
del Purchases, monthly


if __name__ == '__main__':
    import unittest
    unittest.main()
