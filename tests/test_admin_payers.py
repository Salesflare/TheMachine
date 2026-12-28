"""Who pays for a subscription on the Admin page (flag `admin`; machine/admin/payers.py): each of the owner's companies and
Personal with its own yearly total, one move that is remembered for the supplier, and what doesn't belong in a total. Made-up
mail and stand-in models: no model call, no send."""
import datetime as dt
import unittest

from machine.admin import payers
from tests import test_admin, test_admin_subs

TODAY = test_admin_subs.TODAY
ACCOUNTS = [{'id': 'home', 'boundary': 'personal', 'service': 'gmail', 'email': 'me@home.example'},
            {'id': 'north', 'boundary': 'work:Northwind', 'service': 'gmail', 'email': 'me@northwind.example'},
            {'id': 'blue', 'boundary': 'work:Bluebird', 'service': 'gmail', 'email': 'me@bluebird.example'}]


def on(n):
    return (TODAY + dt.timedelta(days=n)).isoformat()


class Payers(unittest.TestCase):
    small, model, mail, step, read, contracts, confirm, ask, subs, receipts, routine_model, act, todos, view, add = (
        getattr(test_admin_subs.Subs, k) for k in ('small', 'model', 'mail', 'step', 'read', 'contracts', 'confirm', 'ask', 'subs', 'receipts', 'routine_model', 'act', 'todos', 'view', 'add'))

    def setUp(self):
        test_admin_subs.Subs.setUp(self)
        self.app.config['accounts'] = self.store.accounts = [{**a} for a in ACCOUNTS]

    def paid(self, days, supplier='Nimbus', total='9.00', account='home', sign='EUR', role='receipt', **said):
        shown = ' '.join(str(v) for v in said.values())
        return self.mail('Betaling', f'{supplier} {sign} {total} maand jaar {shown}', {'role': role, 'about': 'subscription', 'supplier': supplier, 'total': total, 'currency': sign, **said},
                         sender=f"{supplier} <billing@{supplier.lower().replace(' ', '')}.example>", on=on(-days), account=account)

    def groups(self):
        got = self.subs()
        return {g['id'].removeprefix('work:'): (g['n'], g['yearly'], g['vary'], g['out']) for g in got['groups'] if g['n']}, {r['supplier']: r for r in got['rows']}

    def test_the_company_on_the_invoice_comes_before_the_mailbox(self):
        self.paid(5, 'Nimbus', period='month')
        self.paid(5, 'Deskly', account='north', period='month')
        self.paid(5, 'Cloudo', account='north', period='month', billed='Bluebird Europe BV', company=True)
        self.paid(5, 'Papero', period='year', total='60.00', billed='Northwind Inc', company=True)
        self.read()
        groups, rows = self.groups()
        self.assertEqual({k: r['payer'] for k, r in rows.items()}, {'Nimbus': 'personal', 'Deskly': 'work:Northwind', 'Cloudo': 'work:Bluebird', 'Papero': 'work:Northwind'})
        self.assertEqual(groups, {'Northwind': (2, [['EUR', '168.00']], 0, 0), 'Bluebird': (1, [['EUR', '108.00']], 0, 0), 'personal': (1, [['EUR', '108.00']], 0, 0)})

    def test_one_side_only_is_one_group(self):
        self.app.config['accounts'] = self.store.accounts = [dict(ACCOUNTS[0])]
        self.paid(5, period='month')
        self.read()
        self.assertEqual([g['id'] for g in self.subs()['groups']], ['personal'])

    def test_a_move_stays_for_the_supplier_and_undo_takes_it_back(self):
        self.paid(35, account='north', period='month')
        self.read()
        row = self.groups()[1]['Nimbus']
        got = self.ask('payer', id=row['id'], payer='personal')
        self.assertEqual(self.groups()[1]['Nimbus']['payer'], 'personal')
        (kept,) = self.contracts()
        self.assertEqual(kept['side'], 'personal', 'also for whoever reads the row elsewhere')
        self.paid(4, account='north', period='month')
        self.paid(3, account='blue', period='month', contract='B-77120')
        self.read()
        self.assertEqual({r['payer'] for r in self.subs()['rows']}, {'personal'}, 'what the supplier sends later too')
        self.ask('undo', undo=got['undo'])
        self.assertNotIn('personal', {r['payer'] for r in self.subs()['rows']})

    def test_only_one_of_the_owners_own_groups_can_be_picked(self):
        self.paid(5, period='month')
        self.read()
        with self.assertRaises(ValueError):
            self.ask('payer', id=self.groups()[1]['Nimbus']['id'], payer='work:Elsewhere')

    def test_the_company_name_is_not_kept_in_the_open(self):
        self.paid(5, period='month')
        self.read()
        self.ask('payer', id=self.groups()[1]['Nimbus']['id'], payer='work:Bluebird')
        with self.store.connect() as db:
            self.assertFalse([tuple(r) for r in db.execute("SELECT name,value FROM admin_state WHERE name||value LIKE '%bluebird%' OR name||value LIKE '%nimbus%'")])

    def test_bills_that_change_each_time_are_no_price(self):
        for days, total in ((95, '410.20'), (65, '1220.75'), (35, '873.10'), (5, '1502.00')):
            self.paid(days, 'Adreach', total, 'north', period='month')
        for days, total in ((65, '10.00'), (35, '10.00'), (5, '12.00')):
            self.paid(days, 'Deskly', total, 'north', period='month')
        for days, total in ((65, '1.00'), (35, '20.00'), (5, '20.00')):
            self.paid(days, 'Startly', total, 'north', period='month')
        self.read()
        groups, rows = self.groups()
        self.assertEqual(groups['Northwind'], (3, [['EUR', '384.00']], 1, 0))
        self.assertEqual({k for k, r in rows.items() if r.get('varies')}, {'Adreach'})

    def test_a_yearly_amount_read_as_monthly_is_left_out(self):
        for days in (370, 5):
            self.paid(days, 'Domainly', '1200.00', period='month')
        self.read()
        self.assertEqual(self.groups()[0]['personal'], (1, [], 0, 1))

    def test_an_invoice_the_owner_sent_is_no_cost_but_one_between_their_companies_is(self):
        self.paid(5, 'Northwind', '4000.00', 'north', role='invoice', period='month', billed='Some Customer Ltd', company=True)
        self.paid(5, 'Bluebird', '500.00', 'north', role='invoice', period='month', billed='Northwind', company=True)
        self.read()
        self.assertEqual(self.groups()[0], {'Northwind': (1, [['EUR', '6000.00']], 0, 0)})

    def test_one_dollar_for_the_sign_and_its_code(self):
        self.paid(5, 'Nimbus', '10.00', sign='USD', period='month')
        self.paid(5, 'Deskly', '5.00', sign='$', period='month')
        self.read()
        self.assertEqual(self.groups()[0]['personal'], (2, [['USD', '180.00']], 0, 0))

    def row(self, n, supplier='Nimbus', days=(35, 5), price='9.00', **said):
        return {'id': f'c:{n}', 'row': {'supplier': supplier, 'price': price, 'currency': 'EUR', 'period': 'month', 'charges': [{'on': on(-d), 'total': price, 'currency': 'EUR'} for d in days],
                                        'papers': [{}] * n, **said}}

    def test_the_same_line_twice_counts_once_and_two_contracts_twice(self):
        a, b = self.row(2), self.row(1, 'Nimbus BV', (34, 5))
        self.assertEqual(payers.twice([a, b]), {'c:1'})
        self.assertEqual(payers.twice([a, self.row(1, days=(20,))]), set(), 'paid on other days')
        a['row']['numbers'], b['row']['numbers'] = {'contract': '1'}, {'contract': '2'}
        self.assertEqual(payers.twice([a, b]), set())

    def test_what_needs_a_look_stands_first(self):
        self.paid(5, 'Aarde', period='month')
        self.paid(345, 'Zonnig', '80.00', period='year')
        self.read()
        self.assertEqual([(r['supplier'], r.get('look', False)) for r in self.subs()['rows']], [('Zonnig', True), ('Aarde', False)])


if __name__ == '__main__':
    unittest.main()
