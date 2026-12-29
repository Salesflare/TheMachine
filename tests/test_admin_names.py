"""What stands on the Admin page and what it is called (flag `admin`; machine/admin/names.py, rates.py and the rules in rows.py): a line needs
proof that it repeats, one product is one line, its name is what people say, one amount in the owner's own currency, nothing from spam
or a sender that can't be who it says, and what can go back came first. Made-up mail in several languages, stand-in models, no call."""
import json
import unittest
from unittest import mock

from machine.admin import names, papers, payers, rates, rows
from tests import test_admin, test_admin_page, test_admin_payers

LIST = "<Cube time='2026-06-19'>" + ''.join(f"<Cube currency='{c}' rate='{r}'/>" for c, r in (('USD', '1.25'), ('GBP', '0.80'), ('SEK', '10.0'), ('JPY', '160'), ('PLN', '4.0'))) + '</Cube>'
on = test_admin_payers.on


class Sorted(unittest.TestCase):
    small, mail, step, read, contracts, confirm, ask, subs, routine_model, act, todos, view, add, paid = (
        getattr(test_admin_payers.Payers, k) for k in ('small', 'mail', 'step', 'read', 'contracts', 'confirm', 'ask', 'subs', 'routine_model', 'act', 'todos', 'view', 'add', 'paid'))
    buys = test_admin.Admin.buys

    def setUp(self):
        test_admin_payers.Payers.setUp(self)
        self.sorts, self.lines = {}, []  # {a word of the line: the answer}
        self.app.admin_rates_text = lambda: LIST

    def model(self, prompt, *_):
        if not prompt.startswith('These lines are on one person'):
            return test_admin.Admin.model(self, prompt)
        found = {}
        for line in prompt.split('<<<\n')[1].split('\n>>>')[0].splitlines():
            n, _, said = line.partition('. ')
            self.lines.append(said)
            found[n] = next((a(prompt) if callable(a) else a for word, a in self.sorts.items() if word in said), {})
        return json.dumps(found)

    def names(self):
        return sorted(r['name'] for r in self.subs()['rows'])

    # --- what repeats

    def test_a_loose_invoice_and_a_top_up_are_purchases(self):
        self.paid(9, 'Kabelo', '35.00', role='invoice')
        self.paid(5, 'Reisnetz', '12.00', plan='Datenpaket Japan 10 GB')
        self.paid(8, 'Papero', '5.00', period='month')
        self.read()
        self.assertEqual(self.names(), ['Papero'])
        self.assertEqual({r['supplier']: r['items'][0]['name'] if r.get('items') else None for r in self.buys()}, {'Kabelo': None, 'Reisnetz': 'Datenpaket Japan 10 GB'})

    def test_payments_at_a_regular_pace_prove_it(self):
        for days in (95, 65, 35, 5):
            self.paid(days, 'Chmurka', f'{20 + days}.10')
        for days in (35, 5):
            self.paid(days, 'Notatnik', '9.00')
        for days, total in ((40, '20.00'), (9, '35.00')):  # two bills that happen to be a month apart
            self.paid(days, 'Doladowanie', total)
        self.read()
        self.assertEqual(self.names(), ['Chmurka', 'Notatnik'])

    def test_what_the_model_calls_bought_once_leaves_unless_it_is_paid_at_a_pace(self):
        self.sorts = {'Esimo': {'name': 'Esimo', 'once': True}, 'Skylt': {'name': 'Skylt', 'once': True}}
        self.paid(5, 'Esimo', '12.00', ends=on(25), period='month')
        for days in (65, 35, 5):
            self.paid(days, 'Skylt', f'{days}.00', period='month')
        self.read()
        self.assertEqual(self.names(), ['Skylt'])
        self.assertEqual([r['supplier'] for r in self.buys()], ['Esimo'])

    def test_one_that_stopped_leaves_after_a_period_and_a_half(self):
        for days in (107, 77, 47):
            self.paid(days, 'Vecchio', period='month')
        for days in (101, 71, 41):
            self.paid(days, 'Nuovo', period='month')
        self.read()
        self.assertEqual(self.names(), ['Nuovo'])

    # --- one product, one line

    def test_bills_that_differ_make_no_new_lines(self):
        for days, total, plan in ((94, '10.00', 'Team'), (64, '10.00', 'Team'), (95, '30.00', 'Backup'), (65, '30.00', 'Backup')):
            self.paid(days, 'Hostello', total, period='month', plan=plan)
        for days, total in ((96, '4.10'), (66, '7.20'), (36, '5.30'), (6, '6.40')):
            self.paid(days, 'Hostello', total, period='month')
        self.read()
        self.assertEqual(len([r for r in self.contracts() if not r.get('plan')]), 1)

    def test_one_app_under_three_names_is_one_line_and_two_plans_stay_two(self):
        self.sorts = {'Appmarkt': {'name': 'Meditiva', 'through': 'Appmarkt', 'country': 'US'},
                      'Meditiva Wellness GmbH': lambda p: {'name': 'Meditiva'}, 'Tekla': {'name': 'Tekla'}}
        for days in (65, 35):
            self.paid(days, 'Appmarkt Commerce Limited', '4.99', plan='Meditiva Premium', period='month')
        self.paid(5, 'Meditiva Wellness GmbH', '4.99', period='month')
        for days in (35, 5):
            self.paid(days, 'Tekla', '10.00', plan='Tekla Solo', period='month')
            self.paid(days, 'Tekla', '25.00', plan='Tekla Studio', period='month')
        self.read(12)
        self.assertEqual(self.names(), ['Meditiva', 'Tekla Solo', 'Tekla Studio'])
        row = next(r for r in self.subs()['rows'] if r['name'] == 'Meditiva')
        self.assertEqual((row.get('through'), len(row['charges'])), ('Appmarkt', 3))

    def test_a_name_has_to_stand_in_the_line_and_loses_its_legal_form(self):
        self.sorts = {'Kern': {'name': 'Something Else'}, 'Lumen': {'name': 'Lumen Energia S.p.A.'}}
        self.paid(5, 'Kern Software S.r.l.', period='month')
        self.paid(5, 'Lumen Energia S.p.A.', '50.00', period='month')
        self.read()
        self.assertEqual(self.names(), ['Kern Software', 'Lumen Energia'])

    def test_each_line_is_asked_about_once_and_twice_at_most_without_an_answer(self):
        self.sorts = {'Nimbus': {'name': 'Nimbus'}}
        self.paid(35, period='month')
        self.paid(35, 'Stumm', period='month')
        self.read()
        self.sorts['Stumm'] = {}
        self.paid(5, period='month')
        self.read()
        self.assertEqual(len([x for x in self.lines if 'Nimbus' in x]), 1)
        with self.store.connect() as db:
            self.assertFalse(names.waits(db, test_admin.NOW))

    # --- mail that isn't what it says

    def test_mail_moved_to_spam_or_the_trash_later_takes_its_line_along_and_brings_it_back(self):
        event = self.paid(5, 'Schildo', period='year')
        self.read()
        self.assertEqual(self.names(), ['Schildo'])
        for label, want in (('SPAM', []), ('INBOX', ['Schildo']), ('TRASH', [])):
            with self.store.connect() as db:
                meta = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (event,)).fetchone()[0])
                db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**meta, 'labels': [label]}), event))
                papers.state(db, 'day', '')
            self.read()
            self.assertEqual(self.names(), want, label)

    def test_a_sender_that_cannot_be_the_company_is_left_out_and_one_that_fits_stays(self):
        self.sorts = {'Schildo': {'name': 'Schildo', 'fake': True}, 'Nimbus': {'name': 'Nimbus', 'fake': True}}
        self.mail('Renewal', 'Schildo Security EUR 399.00 a year', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Schildo Security', 'total': '399.00', 'currency': 'EUR', 'period': 'year'},
                  sender='Schildo Security <x@qwpromo.example>', on=on(-3))
        self.paid(5, period='month')  # the model says so too, but its site is its name
        self.read()
        self.assertEqual(self.names(), ['Nimbus'])
        self.assertEqual(self.buys(), [])

    def test_a_fake_in_a_real_company_s_name_leaves_the_real_ones_there(self):
        for days in (65, 35):
            self.paid(days, 'Filmo', period='month')
        self.sorts = {'secure-9921': {'name': 'Filmo', 'fake': True}, 'filmo.example': {'name': 'Filmo'}}
        self.mail('Suspended', 'Filmo EUR 13.99 a month', {'role': 'notice', 'about': 'subscription', 'supplier': 'Filmo', 'total': '13.99', 'currency': 'EUR', 'period': 'month'}, sender='Filmo <x@secure-9921.example>', on=on(-1))
        self.read(12)
        row, = self.subs()['rows']
        self.assertEqual((row['name'], row['price'], len(row['charges'])), ('Filmo', '9.00', 2))

    # --- vouchers

    def test_only_a_voucher_to_spend_stays(self):
        self.sorts = {'Boekenbon': {'voucher': 'spend'}, 'Lunchcheque': {'voucher': 'pay'}, 'Rekenkracht': {'voucher': 'credit'}, 'Bono': {'voucher': 'spend'}}
        for name, total in (('Boekenbon', '25.00'), ('Lunchcheque', '8.00'), ('Rekenkracht', '50.00'), ('Bono spa', '90.00')):
            self.mail(name, f'{name} EUR {total}', {'role': 'notice', 'about': 'voucher', 'supplier': name, 'plan': name, 'total': total, 'currency': 'EUR'}, sender=f"{name} <x@{name.split()[0].lower()}.example>", on=on(-9))
        self.read()
        self.assertEqual(sorted(r['name'] for r in self.ask()['docs']['rows']), ['Boekenbon', 'Bono spa'])
        self.assertEqual([r['supplier'] for r in self.buys()], ['Rekenkracht'])

    # --- one amount

    def group(self, area='personal'):
        g = next(g for g in self.subs()['groups'] if g['id'] == area)
        return g['currency'], g['yearly']

    def test_a_total_in_the_owners_currency_with_the_days_rates(self):
        self.sorts = {'Deskly': {'name': 'Deskly', 'country': 'US'}, 'Fjell': {'name': 'Fjell'}, 'Marea': {'name': 'Marea'}}
        self.mail('Bon', 'Winkel EUR 5.00', {'role': 'receipt', 'supplier': 'Winkel', 'total': '5.00', 'currency': 'EUR'}, sender='Winkel <x@winkel.example>', on=on(-9))
        self.paid(5, 'Deskly', '10.00', sign='$', period='month')
        self.paid(5, 'Fjell', '100.00', sign='SEK', period='month')
        self.paid(5, 'Marea', '7.00', sign='ARS', period='month')  # not on the list: its own amount only
        self.paid(5, 'Nimbus', '1.00', period='month')
        self.read()
        self.app.admin_rates_get()
        self.assertEqual({r['name']: r['currency'] for r in self.subs()['rows']}, {'Deskly': 'USD', 'Fjell': 'SEK', 'Marea': 'ARS', 'Nimbus': 'EUR'})
        self.assertEqual(self.group(), ('EUR', '228.00'))  # 96 + 120 + 12

    def test_the_rates_are_fetched_once_a_day_and_only_for_two_currencies(self):
        with self.store.connect() as db:
            self.assertFalse(rates.due(db, '2026-06-20', {'EUR'}))
            self.assertTrue(rates.due(db, '2026-06-20', {'EUR', 'USD'}))
            self.assertFalse(rates.due(db, '2026-06-20', {'EUR', 'USD'}))
            rates.keep(db, rates.parse(LIST))
            self.app.admin_rates_text = lambda: 'not the list'
        self.app.admin_rates_get()
        with self.store.connect() as db:
            self.assertEqual(rates.held(db)['USD'], '1.25')

    def test_what_was_paid_each_month_counts_an_invoice_and_its_receipt_once(self):
        for days in (155, 125, 95, 65, 35, 5):
            self.paid(days, total='10.00', period='month')
            self.paid(days, total='10.00', role='invoice', period='month')
        self.read()
        months = next(g['months'] for g in self.subs()['groups'] if g['id'] == 'personal')
        self.assertEqual((len(months), sum(float(v) for _, v in months)), (12, 60.0))
        self.assertEqual(months[-1][0], on(0)[:7])
        self.assertEqual(payers.months([], on(0), 'EUR', {}), [])

    def test_a_company_known_by_its_site_is_called_as_on_its_invoices(self):
        firm = {'id': 'work:Northwind', 'name': 'Northwind', 'domains': ['northwind.example']}
        self.assertEqual(payers.called('northwind.example', firm, [{'billed': 'Northwind Trading BV'}, {'billed': 'northwind.example'}]), 'Northwind Trading')
        self.assertEqual(payers.called('northwind.example', firm, []), 'Northwind')


class CanGoBack(unittest.TestCase):
    setUp, small, model, mail, step, read, buys, ask, order, way, came, names = (
        getattr(test_admin_page.Page, k) for k in ('setUp', 'small', 'model', 'mail', 'step', 'read', 'buys', 'ask', 'order', 'way', 'came', 'names'))

    def back(self):
        self.read()
        return self.names(self.ask()['back'])

    def test_only_what_came_and_did_not_go_back_already(self):
        self.order(return_days=30, return_from='order')
        self.way(expected='2026-06-25')
        self.assertEqual(self.back(), [])
        self.came()
        self.assertEqual(self.back(), ['Wool coat'])
        self.mail('Your return', 'Fjordline order FX-1001: your return label', {'role': 'return', 'supplier': 'Fjordline', 'order': 'FX-1001', 'items': [{'name': 'label'}]}, sender='Fjordline <shop@fjordline.example>', on='2026-06-14')
        self.assertEqual(self.back(), [])

    def test_a_part_paid_back_and_one_without_a_name_are_not_on_it(self):
        self.order(return_days=30, return_from='order')
        self.came()
        self.mail('Refund', 'Fjordline order FX-1001: €12.00 refunded', {'role': 'refund', 'supplier': 'Fjordline', 'order': 'FX-1001', 'total': '12.00', 'currency': 'EUR'}, sender='Fjordline <shop@fjordline.example>', on='2026-06-14')
        self.order('', 'HX-1001', 'Holm', return_days=30, return_from='order')
        self.came('HX-1001', 'Holm')
        self.assertEqual(self.back(), [])

    def test_the_same_order_told_twice_once_without_its_number_is_one(self):
        self.order('Waschstreifen', return_days=30, return_from='order')
        self.mail('Danke', 'Fjordline\nWaschstreifen €189.00\nTotal €189.00', {'role': 'order', 'supplier': 'Fjordline', 'total': '189.00', 'currency': 'EUR', 'items': [{'name': 'Waschstreifen'}]},
                  sender='Fjordline <shop@fjordline.example>', on='2026-06-11')
        self.read()
        self.assertEqual(len(self.buys()), 1)

    def test_nothing_says_reading_while_only_mail_that_waits_for_its_file_is_left(self):
        from machine.admin import pace
        event = self.mail('Invoice', 'Invoice 77120', sender='Holm <x@holm.example>', attachments=[{'name': 'invoice.pdf', 'part': '2', 'mime': 'application/pdf', 'size': 9}])
        with self.store.connect() as db:
            for name, value in (('top', '50'), ('bottom', '1'), ('began', test_admin.NOW)):
                papers.state(db, name, value)
        with self.store.connect() as db:
            db.execute("INSERT INTO admin_queue(event_id,occurred_at,since,sure) VALUES(?,'2026-06-03T10:00:00+00:00',?,2)", (event, test_admin.NOW))
            pace.note(db, test_admin.NOW, pace.look(db, '2025-06-01'), False)
        self.assertIsNone(self.ask()['reading'])


class Bills(unittest.TestCase):
    small, mail, step, read, ask, buys, paid, model, setUp, confirm, contracts, routine_model, act, todos, view, add = (
        getattr(Sorted, k) for k in ('small', 'mail', 'step', 'read', 'ask', 'buys', 'paid', 'model', 'setUp', 'confirm', 'contracts', 'routine_model', 'act', 'todos', 'view', 'add'))

    def bill(self, days, supplier, total='89.00', account='home', role='invoice', **said):
        return self.mail('Factuur', f"{supplier} EUR {total} {' '.join(str(i['name']) for i in said.get('items', ()))} {said.get('billed', '')} {days}", {'role': role, 'supplier': supplier, 'total': total, 'currency': 'EUR', **said},
                         sender=f"{supplier} <x@{supplier.lower().replace(' ', '')}.example>", on=on(-days), account=account)

    def page(self):
        self.read()
        got = self.ask()
        return [r['supplier'] for r in got['all']['rows']], {g['id']: {c['name']: c['n'] for c in got['bills']['rows'] if c['payer'] == g['id']} for g in got['bills']['groups']}, got

    def test_a_bill_leaves_the_purchases_and_a_named_thing_an_order_or_a_parcel_stays(self):
        with mock.patch.object(rows, '_new_sender', lambda *_: False):
            self.bill(9, 'Tally', account='north')
            self.bill(40, 'Tally', account='north')
            self.bill(8, 'Druk')
            self.bill(7, 'Kassa', role='receipt', items=[{'name': 'Theepot'}])
            self.bill(6, 'Winkel', role='order')
            listed, bills, got = self.page()
        self.assertEqual((sorted(listed), bills, got['bills']['n']), (['Kassa', 'Winkel'], {'work:Northwind': {'Tally': 2}, 'personal': {'Druk': 1}}, 2))
        self.assertEqual(len(self.ask('search', text='tally')['rows']), 2)

    def test_a_bill_of_a_company_under_subscriptions_stands_in_its_line(self):
        with mock.patch.object(rows, '_new_sender', lambda *_: False):
            for days in (35, 5):
                self.paid(days, period='month')
            self.bill(20, 'Nimbus', '45.00')
            _, bills, got = self.page()
        self.assertEqual((bills, [b['total'] for b in got['subs']['rows'][0]['bills']]), ({}, ['45.00']))


    def months(self, got):
        return {g['id']: dict(g['months']) for g in got['subs']['groups'] if g['n']}

    def test_the_months_add_up_to_what_the_lines_list_and_nothing_counts_twice(self):
        self.app.admin_rates_text = lambda: LIST
        self.app.admin_rates_get()
        with mock.patch.object(rows, '_new_sender', lambda *_: False):
            for days in (215, 185, 155, 125, 65, 35, 5):  # nothing in one month
                self.paid(days, total='10.00', period='month')
                self.paid(days, total='10.00', role='invoice', period='month')
            for days in (65, 35, 5):
                self.paid(days, 'Deskly', '5.00', sign='USD', period='month')
                self.paid(days, 'Marea', '700.00', sign='ARS', period='month')  # no rate: not in it
            self.bill(20, 'Nimbus', '45.00')
            self.bill(33, 'Nimbus', '10.00')  # the bill of a payment that is there
            self.bill(213, 'Nimbus', '10.00')  # of one the line doesn't show any more
            _, bills, got = self.page()
        months, lines = self.months(got)['personal'], {r['name']: r for r in got['subs']['rows']}
        self.assertEqual((bills, [b['total'] for b in lines['Nimbus']['bills']], len(months)), ({}, ['45.00'], 12))
        want = {}
        for on_, total in [*((on(-days), 10.0) for days in (215, 185, 155, 125, 65, 35, 5)), *((b['at'], float(b['total'])) for b in lines['Nimbus']['bills']), *((c['on'], float(c['total']) / 1.25) for c in lines['Deskly']['charges'])]:
            want[on_[:7]] = want.get(on_[:7], 0) + total
        self.assertEqual({m: float(v) for m, v in months.items() if float(v)}, {m: round(v, 2) for m, v in want.items()})
        self.assertEqual(round(sum(map(float, months.values())), 2), 127.0)  # 7 x 10, 45 and 3 x 4
        self.assertIn('0.00', months.values())
        group = next(g for g in got['subs']['groups'] if g['id'] == 'personal')
        first = min(m for m, v in months.items() if float(v))
        finished = [float(v) for m, v in months.items() if m >= first and m != max(months)]
        self.assertEqual((group['past'], group['monthly']), ('127.00', format(sum(finished) / len(finished), '.2f')), 'the line over the graph is what its bars come to')

    def test_no_months_with_fewer_than_six_that_have_a_payment(self):
        for days in (125, 95, 65, 35, 5):
            self.paid(days, period='month')
        _, _, got = self.page()
        self.assertEqual(self.months(got), {'personal': {}})
        self.assertNotIn('past', got['subs']['groups'][-1], 'no graph: what the lines come to')


if __name__ == '__main__':
    unittest.main()
