"""Money that moved after a matter of the look back (machine/routines/money_lines.py): which lines code lays beside it, which never, and that the judges have them
whatever the small model picks. Made-up data on a sealed database, stand-ins for the models."""
import datetime as dt
import unittest
from unittest import mock

import test_finding_gate as gate
import test_handled_first as handled
from machine.routines import finding_gate, money_lines

NOW = dt.datetime(2026, 10, 19, 9, tzinfo=dt.timezone.utc)


class MoneyLines(gate.Judged):
    def setUp(self):
        super().setUp()
        self.app.config = {'accounts': [*self.app.config['accounts'], {**handled.GMAIL, 'id': 'bank', 'email': 'bank@example.com'}, {'id': 'phone', 'service': 'android', 'boundary': 'work:Example'}]}
        self.app.finding_reader = lambda config, text: '{}'  # the small model points nothing out
        self.put('work', 'deposit', '2026-08-03', 'The car is back. We send you the deposit of 300 euros.', title='Your car', who='Car Hire Delta <info@carhiredelta.example>')

    def put(self, account, name, at, body, title='Payment', who='Bank <no-reply@bank.example>', side='work', kind='gmail.message'):
        row = handled.email(name, at + 'T08:00:00+00:00', thread=name, title=title, body=body)
        self.store.commit_page(account, None, [{**row, 'account_id': account, 'kind': kind, 'metadata': {**row['metadata'], 'from': who}}], record_sync=False, history=True)
        with self.store.connect() as db:
            db.execute('UPDATE events SET side=? WHERE source_id=?', (side, name))

    def line(self, name, at, body, side='work'):
        self.put('phone', name, at, body, title='Bank', side=side, kind='android.notification')

    def lines(self, name='deposit', area='work'):
        with self.store.connect() as db:
            events = [dict(e) for e in db.execute('SELECT * FROM events WHERE source_id=?', (name,))]
            accounts = [a['id'] for a in self.app.finding_sides()['work']]
            named = dict(db.execute('SELECT id,source_id FROM events').fetchall())
            return [(named[e['id']], kind) for e, kind in money_lines.find(db, area, accounts, events, {'owner@example.com'}, NOW, finding_gate.all_of)]

    def test_a_party_as_a_bank_writes_it(self):
        names = [['car', 'hire', 'delta'], ['carhiredelta']]
        for text in ('CAR HIRE DELT BV +300', 'CARHIREDELTA GMBH', 'Card payment Delta Car Hire', 'Càr Hire Delta SAS'):
            self.assertTrue(money_lines.same_party(names, text), text)
        for text in ('CAR WASH DELTA', 'HIRE 300', 'DELTA AIR', ''):
            self.assertFalse(money_lines.same_party(names, text), text)
        self.assertEqual(money_lines.exact('1.815,00 € and 218,40 EUR, 64 euros, 2 400 kr, $4.99'), {'1815.00', '218.40', '64.00', '2400.00', '4.99'})

    def test_the_party_or_the_very_same_amount_after_it(self):
        self.line('before', '2026-08-01', 'CAR HIRE DELTA -300,00 EUR')
        self.line('party', '2026-08-10', 'CAR HIRE DELT BV +280,00 EUR')
        self.line('amount', '2026-08-11', 'Received 300,00 EUR from J. SMITS')
        self.line('near', '2026-08-12', 'Received 301,00 EUR from somebody')
        self.line('no money', '2026-08-13', 'Car Hire Delta: rate your trip')
        self.line('private', '2026-08-14', 'CAR HIRE DELTA +300,00 EUR', side='personal')
        self.put('bank', 'mail', '2026-08-15', 'You got EUR 300.00 from CARHIREDELTA SAS.')
        self.put('bank', 'person', '2026-08-16', 'I paid Car Hire Delta 300 euros too.', who='Kim <kim@other.example>')
        self.assertEqual(self.lines(), [('party', 'party'), ('amount', 'amount'), ('mail', 'party')])
        self.assertEqual(self.lines(area='personal'), [('private', 'party')])  # each area sees its own

    def test_a_monthly_fee_does_not_fill_the_page(self):
        for month in range(8, 11):
            for day in ('05', '12'):
                self.line(f'{month}-{day}', f'2026-{month:02}-{day}', 'CAR HIRE DELTA -29,90 EUR')
        self.line('back', '2026-10-14', 'CAR HIRE DELTA +300,00 EUR')
        self.assertEqual([n for n, _ in self.lines()], ['8-05', '8-12', 'back'])

    def test_a_phone_with_more_than_is_read(self):
        with mock.patch.object(money_lines, 'SCAN', 2):
            for day in range(10, 14):
                self.line(f'app {day}', f'2026-08-{day}', 'Your parcel is near')
            self.line('back', '2026-09-20', 'CAR HIRE DELTA BV +280,00 EUR')
            self.line('same', '2026-09-21', 'Received 300,00 EUR from J. SMITS')
            self.assertEqual(self.lines(), [('back', 'party'), ('same', 'amount')])

    def test_the_judges_have_it_whatever_the_small_model_picks(self):
        self.line('back', '2026-08-10', 'CAR HIRE DELT BV +300,00 EUR')
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='deposit'").fetchone()[0]
        fid = self.finding(event, quote='We send you the deposit of 300 euros')
        self.says = [{'open': False, 'because': 'solved'}]
        self.assertEqual(finding_gate.passes(self.app, fid)['reason'], 'solved')
        self.assertIn('CAR HIRE DELT BV +300,00 EUR', self.asked[-1])
        self.assertIn('with the same party)', self.asked[-1])
        self.assertIn(finding_gate.MONEY, self.asked[-1])


if __name__ == '__main__':
    unittest.main()
