"""One line per thing on the Admin page (flag `admin`; machine/admin/alike.py, rows.py, late_files.py): a portal that mails the invoices of many suppliers
to several companies, one plan written two ways, a bill of another amount each month, and an amount that stands only in the PDF. Made-up
companies and mail in several languages, stand-in models, no call."""
import datetime as dt
import json
import time
import unittest
import unittest.mock

from machine.admin import alike, checks, late_files, papers, payers, rows, subs
from tests import test_admin_names, test_admin_payers, test_admin_subs

on = test_admin_payers.on
PORTAL = 'Boekhoudpoort <melding@boekhoudpoort.example>'


class Alike(unittest.TestCase):
    def test_a_companys_name_with_more_behind_it(self):
        for a, b, same in (('Nimbus', 'Nimbus Ireland Ltd', True), ('Loonbureau Vael NV', 'Loonbureau Vael', True), ('Telekabel', 'Loonbureau Vael', False), ('株式会社ソラ', '株式会社ソラ', True), ('', 'Nimbus', False)):
            self.assertEqual(alike.same_name(a, b), same, (a, b))

    def test_a_site_that_can_be_the_suppliers_own(self):
        for site, name, own in (('nimbus.example', 'Nimbus Cloud Ltd', True), ('nimbuscloud.example', 'Nimbus', True), ('boekhoudpoort.example', 'Telekabel', False), ('x.example', 'Xylo', False)):
            self.assertEqual(alike.own_site(site, name), own, (site, name))

    def test_one_plan_written_two_ways_and_two_plans(self):
        plan = lambda text, **k: {'supplier': 'Statwise', 'plan': text, **k}  # noqa: E731
        for a, b, same in (('Statwise Pro 100 M events per month', 'Statwise Pro 100M - Monthly', True), ('Pro 100M', 'Pro 200M', False), ('Pro', 'Basic', False), ('Équipe 10 postes', 'Équipe (10 postes) mensuel', True),
                           ('Verlängerung orchard-lane.example', 'Verlängerung maple-hill.example', False), ('', 'Pro', True), ('プロ 100', 'プロ 100 月額', True)):
            self.assertEqual(alike.same_thing(plan(a), plan(b)), same, (a, b))

    def test_the_suppliers_own_site_is_no_domain_of_the_owner(self):
        self.assertEqual(alike.domains({'supplier': 'Rooster.example BV', 'plan': 'Rooster.example Premium'}), set())
        self.assertEqual(alike.domains({'supplier': 'Naamhuis', 'plan': 'Domain renewal', 'items': [{'name': 'maple-hill.example, 1 jaar'}]}), {'maple-hill.example'})


class Lines(unittest.TestCase):
    small, names, mail, step, read, ask, buys, paid, model, setUp, confirm, contracts, routine_model, act, todos, view, add, subs = (
        getattr(test_admin_names.Sorted, k) for k in ('small', 'names', 'mail', 'step', 'read', 'ask', 'buys', 'paid', 'model', 'setUp', 'confirm', 'contracts', 'routine_model', 'act', 'todos', 'view', 'add', 'subs'))

    def portal(self, days, supplier, total, billed, number, sign='EUR', words='Er staat een nieuwe factuur van {} klaar voor {}. Factuurnummer {}, totaal {} {} per maand', **said):
        return self.mail('Nieuwe factuur', words.format(supplier, billed, number, total, sign), {'role': 'invoice', 'about': 'subscription', 'supplier': supplier, 'total': total, 'currency': sign,
                         'invoice': number, 'billed': billed, 'company': True, 'period': 'month', **said}, sender=PORTAL, on=on(-days), account='north')

    def many(self):
        n = 1000
        for days in (65, 35, 5):
            for supplier, total, billed in (('Loonbureau Vael', '10269.67', 'Northwind BV'), ('Loonbureau Vael', '4097.50', 'Bluebird BV'), ('Sociaal Fonds Oost', '409.30', 'Northwind BV'), ('Telekabel', '30.17', 'Bluebird BV')):
                n += 1
                self.portal(days, supplier, total, billed, f'F-{n}')

    def rows_(self):
        return sorted((r['supplier'], r['payer'].removeprefix('work:'), r.get('price'), len(r['charges'])) for r in self.subs()['rows'])

    def test_a_portal_with_the_invoices_of_many_suppliers_for_two_companies(self):
        self.many()
        self.read()
        self.assertEqual(self.rows_(), [('Loonbureau Vael', 'Bluebird', '4097.50', 3), ('Loonbureau Vael', 'Northwind', '10269.67', 3), ('Sociaal Fonds Oost', 'Northwind', '409.30', 3), ('Telekabel', 'Bluebird', '30.17', 3)])
        yearly = {g['id'].removeprefix('work:'): g['yearly'] for g in self.subs()['groups'] if g['n']}
        self.assertEqual(yearly, {'Northwind': format(12 * (10269.67 + 409.30), '.2f'), 'Bluebird': format(12 * (4097.50 + 30.17), '.2f')})

    def test_the_same_in_german_and_japanese(self):
        for words, one, two in (('Neue Rechnung von {} für {}. Rechnungsnummer {}, Betrag {} {} im Monat', 'Lohnkontor Süd', 'Netzwerk Nord'), ('{} から {} 宛の新しい請求書 {}、合計 {} {} 月額', '給与サービス', '通信サービス')):
            for n, days in enumerate((35, 5)):
                self.portal(days, one, '900.00', 'Northwind BV', f'{len(one)}{n}77', words=words)
                self.portal(days, two, '20.00', 'Northwind BV', f'{len(two)}{n}88', words=words)
        self.read()
        self.assertEqual(sorted(r[2] for r in self.rows_()), ['20.00', '20.00', '900.00', '900.00'])

    def test_a_loose_invoice_in_a_portal_becomes_a_bill_of_its_own_supplier(self):
        for days in (65, 35, 5):
            self.portal(days, 'Telekabel', '30.17', 'Bluebird BV', f'T-{days}00')
        self.portal(4, 'Dakwerken Oost', '901.61', 'Northwind BV', 'D-9001', about='purchase', period=None)
        self.read()
        self.assertEqual([r[:2] for r in self.rows_()], [('Telekabel', 'Bluebird')])
        self.assertEqual([(b['name'], b['payer']) for b in self.ask()['bills']['rows']], [('Dakwerken Oost', 'work:Northwind')])

    def test_a_line_that_held_them_all_sorts_itself_again_and_is_asked_about_once(self):
        self.many()
        self.read()
        with self.store.connect() as db:  # as version 35 left it: one row over all of them, named after one
            ids = [r[0] for r in db.execute('SELECT id FROM admin_papers')]
            events = [r[0] for r in db.execute('SELECT event_id FROM admin_papers')]
            db.execute('DELETE FROM admin_uses')
            papers.note(db, ids, {'named': 1, 'product': 'Telekabel', 'tied': 1})
            db.execute("INSERT INTO admin_contracts(id,kind,said) VALUES('c:old','subscription',?)", (json.dumps({'supplier': 'Telekabel', 'of': ids, 'papers': []}),))
            db.executemany("INSERT INTO admin_uses(event_id,row_id) VALUES(?,'c:old')", [(e,) for e in events])
            db.execute("DELETE FROM admin_state WHERE name='lines-began' OR name GLOB 'again:*'")
        asked, self.lines = len(self.asked), []
        self.read()
        self.assertEqual([r[:3] for r in self.rows_()], [('Loonbureau Vael', 'Bluebird', '4097.50'), ('Loonbureau Vael', 'Northwind', '10269.67'), ('Sociaal Fonds Oost', 'Northwind', '409.30'), ('Telekabel', 'Bluebird', '30.17')])
        self.assertFalse([p for p in self.asked[asked:] if '<<<MAIL' in p], 'no mail is read again')
        self.assertEqual(len(self.lines), 4, 'each new line once')

    def test_a_payment_far_above_the_others_is_asked_about(self):
        for days in (95, 65, 35):
            self.paid(days, 'Nimbus', '30.00', period='month')
        self.paid(5, 'Nimbus', '901.61', period='month')
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual({c['total'] for c in row['charges']}, {'30.00'})
        (odd,) = [r for r in self.ask()['all']['rows'] if r.get('unconfirmed')]
        self.assertEqual((odd['total'], odd['odd']), ('901.61', True))

    def test_a_price_that_grew_is_no_odd_one(self):
        for days, total in ((125, '3.00'), (95, '4.00'), (65, '500.00'), (35, '610.00'), (5, '580.00')):
            self.paid(days, 'Adreach', total, period='month')
        self.read()
        self.assertEqual(len(self.subs()['rows'][0]['charges']), 5)

    # --- duplicates

    def test_one_plan_written_two_ways_with_the_same_next_day(self):
        self.paid(35, 'Statwise', '49.00', plan='Statwise Pro 100 M events per month', period='month', next=on(25))
        self.paid(5, 'Statwise', '49.00', plan='Statwise Pro 100M - Monthly', next=on(25))
        self.read()
        self.assertEqual(len(self.subs()['rows']), 1)

    def test_a_months_receipt_with_a_line_of_its_own_joins(self):
        for days in (95, 65, 35):
            self.paid(days, 'Kalendra', '12.00', plan='Équipe 10 postes', period='month')
        self.paid(5, 'Kalendra', '12.00', plan='Équipe (10 postes) mensuel', period='month')
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((len(row['charges']), row['next']['day'] > on(20)), (4, True))

    def test_a_sign_and_its_code_are_one_currency(self):
        for days, sign in ((95, 'USD'), (65, 'USD'), (35, '$'), (5, 'US$')):
            self.paid(days, 'Kalendra', '12.00', plan='Team', sign=sign, period='month')
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((row['currency'], len(row['charges'])), ('USD', 4))

    def test_two_paid_side_by_side_stay_two(self):
        for days in (65, 35, 5):
            self.paid(days, 'Kalendra', '12.00', plan='Team', customer='K-10001', period='month')
        for days in (50, 20):
            self.paid(days, 'Kalendra', '12.00', plan='Team', customer='K-20002', period='month')
        self.read()
        self.assertEqual(len(self.subs()['rows']), 2)

    def test_a_bill_of_another_amount_each_month_is_one_line(self):
        for n, (days, total) in enumerate(((155, '66.10'), (125, '98.20'), (94, '71.35'), (64, '80.05'), (34, '90.90'), (4, '77.70'))):
            self.paid(days, 'Serverio', total, plan=f'Utilisation {n + 1}/2026', contract=f'SV-{n}7{n}31', next=on(-days + 20))
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((row['period'], len(row['charges']), row['varies']), ('month', 6, True))

    def test_domain_names_stay_apart_and_are_called_by_their_name(self):
        for n, name in enumerate(('maple-hill.example', 'orchard-lane.example', 'pine-road.example')):
            self.paid(95 - 30 * n, 'Naamhuis', '14.00', plan=f'Verlenging {name}', period='year')
        self.paid(35, 'Naamhuis', '14.00', plan='Verlenging river-bend.example', period='year')  # the same day as another
        self.sorts = {'Naamhuis': {'name': 'Naamhuis'}}
        self.read()
        self.assertEqual(sorted(r['name'] for r in self.subs()['rows']), ['maple-hill.example', 'orchard-lane.example', 'pine-road.example', 'river-bend.example'])

    def test_policies_of_one_insurer_stay_apart(self):
        for n, days in enumerate((95, 65, 35, 5)):
            self.paid(days, 'Assura Nord', f'{120 + 9 * n}.00', contract=f'P-{n}5510', period='year')
        self.read()
        self.assertEqual(len(self.subs()['rows']), 4)

    # --- the amount in the PDF

    def file(self, event, text):
        with self.store.connect() as db:
            for n, part in enumerate(text):
                db.execute("INSERT INTO doc_passages(event_id,seq,head,spot,text,hwords,words) VALUES(?,?,'','{}',?,'','')", (event, n, part))

    def late(self, days=5):
        """An invoice whose amount is only in its PDF, read before that file was."""
        event = self.mail('Uw factuur', 'Wolkenhuis: de factuur is bijgevoegd als pdf. maand', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Wolkenhuis', 'plan': 'factuur', 'period': 'month'},
                          sender='Wolkenhuis <facturen@wolkenhuis.example>', on=on(-days), attachments=[{'name': 'factuur.pdf', 'mime': 'application/pdf', 'size': 40000, 'part': '2'}])
        with self.store.connect() as db:
            db.execute("UPDATE admin_queue SET since='2026-01-01T00:00:00+00:00'")
        self.step()
        with self.store.connect() as db:
            db.execute("UPDATE admin_queue SET since='2026-01-01T00:00:00+00:00'")
        self.read(4)
        return event

    def test_a_file_that_comes_after_the_day_gets_its_mail_one_more_look(self):
        event = self.late()
        self.assertEqual((self.subs()['rows'], self.all_()), ([], ['Wolkenhuis factuur']))
        asked = len(self.asked)
        self.read(3)
        self.assertEqual(len(self.asked), asked, 'nothing is asked while the file is not there')
        self.file(event, ['Factuur W-2026', 'Totaal te betalen € 41,00'])
        self.says[event] = [{'role': 'invoice', 'about': 'subscription', 'supplier': 'Wolkenhuis', 'period': 'month', 'total': '41.00', 'currency': 'EUR'}]
        self.read(4)
        self.assertEqual(self.subs()['rows'][0]['price'], '41.00')
        again = len([p for p in self.asked if '<<<MAIL' in p])
        self.read(3)
        self.assertEqual(len([p for p in self.asked if '<<<MAIL' in p]), again, 'once')

    def test_pdfs_read_again_ask_nothing_of_mail_whose_amount_is_known(self):
        event = self.mail('Uw factuur', 'Wolkenhuis: factuur W-2026, totaal € 41,00', {'role': 'invoice', 'supplier': 'Wolkenhuis', 'invoice': 'W-2026', 'total': '41.00', 'currency': 'EUR'},
                          sender='Wolkenhuis <facturen@wolkenhuis.example>', on=on(-5), attachments=[{'name': 'factuur.pdf', 'mime': 'application/pdf', 'size': 40000, 'part': '2'}])
        with self.store.connect() as db:
            db.execute("UPDATE admin_queue SET since='2026-01-01T00:00:00+00:00'")
        self.read(2)
        with self.store.connect() as db:
            db.execute("UPDATE admin_queue SET since='2026-01-01T00:00:00+00:00'")
        self.read(4)
        asked = len([p for p in self.asked if '<<<MAIL' in p])
        self.assertEqual(asked, 1)
        with self.store.connect() as db:
            papers.attachment_passages.ask_again(db, event, 'home')
        self.read(2)
        self.file(event, ['Factuur W-2026', 'Totaal te betalen € 41,00'])
        with self.store.connect() as db:
            db.execute('UPDATE attachment_files SET held=1')
        self.read(4)
        self.assertEqual(len([p for p in self.asked if '<<<MAIL' in p]), asked)

    def test_new_mail_that_said_nothing_without_its_file(self):
        with self.store.connect() as db:
            papers.state(db, 'began', '2026-01-01')
        event = self.late()
        with self.store.connect() as db:
            db.execute('DELETE FROM admin_papers WHERE event_id=?', (event,))
            m = {'id': event, 'file': '', 'at': on(-5)}
            self.assertTrue(late_files.better(db, m, []))
            db.execute("INSERT INTO doc_passages(event_id,seq,head,spot,text,hwords,words) VALUES(?,0,'','{}','Totaal € 41,00','','')", (event,))
            self.assertEqual(late_files.ready(db), [event])
            db.execute("DELETE FROM admin_state WHERE name GLOB 'file-*'")
            late_files.better(db, {**m, 'at': '2025-06-01'}, [])
            self.assertEqual(late_files.ready(db), [], 'not the mail from before')

    def all_(self):
        return [r.get('name') or r['supplier'] for r in self.ask()['all']['rows']]

    def test_a_line_with_nothing_to_pay_is_under_all_until_a_payment_comes(self):
        self.mail('Abonnement', 'Nimbus Pro abonnement K-44101 EUR 5,00, proef gestart', {'role': 'contract', 'about': 'subscription', 'supplier': 'Nimbus', 'plan': 'Pro', 'trial': True, 'customer': 'K-44101'}, sender='Nimbus <hi@nimbus.example>', on=on(-90))
        self.mail('Abonnement', f'Kalendra abonnement EUR 5,00, essai fin {on(9)}', {'role': 'contract', 'about': 'subscription', 'supplier': 'Kalendra', 'trial': True, 'ends': on(9)}, sender='Kalendra <hi@kalendra.example>', on=on(-5))
        self.mail('Vertrag', 'Assura Nord Vertrag P-55102', {'role': 'contract', 'about': 'subscription', 'supplier': 'Assura Nord', 'contract': 'P-55102'}, sender='Assura <hi@assuranord.example>', on=on(-200))
        for days in range(215, 5, -30):
            self.mail('Invoice 請求書', 'Tegami invoice 請求書の準備ができました 月 EUR 5,00', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Tegami', 'period': 'month', 'plan': 'Tegami'}, sender='Tegami <hi@tegami.example>', on=on(-days))
        self.mail('Factuur', 'Papero factuur maand EUR 5,00', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Papero', 'plan': 'Papero', 'period': 'month'}, sender='Papero <hi@papero.example>', on=on(-20))
        self.read()
        self.assertEqual(self.names(), ['Assura Nord', 'Kalendra', 'Tegami'])
        self.assertEqual(self.all_(), ['Papero', 'Nimbus Pro'], self.contracts())
        self.assertEqual([r['name'] for r in self.ask('search', text='pape')['rows']], ['Papero'])
        self.assertEqual(self.ask('list', after=[on(-21), 'x'])['rows'][0]['name'], 'Nimbus Pro')
        self.assertEqual(self.ask('list', after=[on(-91), 'x'])['rows'], [])
        self.paid(2, 'Papero', '6.00', plan='Papero', period='month')
        self.read()
        self.assertIn('Papero', self.names())
        self.assertEqual(self.all_(), ['Nimbus Pro'])

    def test_one_the_owner_kept_or_changed_stays_and_remove_under_all_takes_it_off(self):
        for name in ('Papero', 'Tegami', 'Deskly'):
            self.mail('Factuur', f'{name} factuur maand EUR 5,00', {'role': 'invoice', 'about': 'subscription', 'supplier': name, 'plan': name, 'period': 'month'}, sender=f'{name} <hi@{name.lower()}.example>', on=on(-20))
        self.read()
        ids = {r['name']: r['id'] for r in self.ask()['all']['rows']}
        self.assertEqual((self.subs()['rows'], sorted(ids)), ([], ['Deskly', 'Papero', 'Tegami']))
        self.ask('choose', id=ids['Papero'], choice='keep')
        self.ask('correct', id=ids['Tegami'], supplier='Tegami', plan='Letters')
        undo = self.ask('off', id=ids['Deskly'], kind='all')['undo']
        self.assertEqual((self.names(), self.all_()), (['Letters', 'Papero'], []))
        self.ask('undo', undo=undo)
        self.assertEqual(self.all_(), ['Deskly'])

    # --- canceled already

    def monthly(self, *days, name='Tegami', total='6.00', **said):
        for d in days:
            self.paid(d, name, total, plan=name, **{'period': 'month', **said})
        self.read()

    def cancel(self, name='Tegami'):
        self.ask('choose', id=next(r['id'] for r in self.subs()['rows'] if r['name'] == name), choice='canceled')
        return next((r for r in self.subs()['rows'] if r['name'] == name), None)

    def yearly(self):
        return [g['yearly'] for g in self.subs()['groups'] if g['n'] and g['yearly']]

    def test_canceled_already_runs_until_the_paid_day_and_costs_nothing_more(self):
        self.monthly(70, 40, 10)
        due = self.subs()['rows'][0]['next']['day']
        months = [g['months'] for g in self.subs()['groups'] if g['n']]
        row = self.cancel()
        self.assertEqual((row['choice'], row['canceled_on'], row['ends'], row.get('next'), row.get('notice_by'), row.get('look')), ('canceled', on(0), due, None, None, None))
        self.assertEqual((self.yearly(), [g['months'] for g in self.subs()['groups'] if g['n']]), ([], months), 'what was paid stays')
        self.ask('choose', id=row['id'], choice='')
        self.assertEqual((self.subs()['rows'][0]['next']['day'], self.yearly()), (due, ['72.00']))

    def test_canceled_already_without_a_known_day_is_under_all_and_back_with_undo(self):
        self.mail('Factuur', 'Papero factuur maand EUR 5,00', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Papero', 'plan': 'Papero', 'period': 'month'}, sender='Papero <hi@papero.example>', on=on(-20))
        self.read()
        row, = self.ask()['all']['rows']
        self.ask('choose', id=row['id'], choice='canceled')
        row, = self.ask()['all']['rows']
        self.assertEqual((self.names(), row['name'], row['canceled'], row['canceled_on'], row['bought_on']), ([], 'Papero', True, on(0), on(0)))
        self.assertEqual(len(self.ask('search', text='papero')['rows']), 1)
        self.ask('choose', id=row['id'], choice='')
        self.assertNotIn('canceled', self.ask()['all']['rows'][0])

    def test_what_is_a_charge_after_canceling(self):
        """The renewal's own day is one too many; before it, or the bill of the time that ran, isn't."""
        line = lambda **row: {'price': '6.00', 'currency': 'EUR', 'papers': [{'event': 1, 'at': '2026-03-04'}], 'charges': [], **row}  # noqa: E731
        paid = lambda *days, totals=(): [{'on': d, 'total': totals[n] if totals else '6.00', 'currency': 'EUR', 'event': n} for n, d in enumerate(days)]  # noqa: E731
        due = {'next': {'day': '2026-04-04'}, 'period': 'month'}
        uses = paid('2026-01-04', '2026-02-04', '2026-03-04', totals=('6.00', '19.00', '41.00'))
        for why, row, day, later, found in (
                ('renewed on its day', line(**due), '2026-03-20', paid('2026-04-04'), '2026-04-04'),
                ('renewed a day early', line(**due), '2026-03-20', paid('2026-04-03'), '2026-04-03'),
                ('something in the period that was paid', line(**due), '2026-03-20', paid('2026-03-25'), None),
                ('the day it was canceled itself', line(**due), '2026-04-04', paid('2026-04-04'), None),
                ('the payment that was late', line(), '2026-03-20', paid('2026-03-23'), None),
                ('the one after that', line(), '2026-03-20', paid('2026-03-23', '2026-04-23'), '2026-04-23'),
                ('a first one long after', line(), '2026-03-20', paid('2026-06-01'), '2026-06-01'),
                ('the bill of what was used', line(**due, charges=uses), '2026-03-20', paid('2026-04-04'), None),
                ('and the next', line(**due, charges=uses), '2026-03-20', paid('2026-04-04', '2026-05-04'), '2026-05-04'),
                ('a trial that charges', line(trial=True, ends='2026-04-04'), '2026-03-20', paid('2026-04-04'), '2026-04-04'),
                ('a term whose last day is the day before', line(renews=True, ends='2026-04-03', **due), '2026-03-20', paid('2026-04-04'), '2026-04-04'),
                ('a contract pays to its end', line(ends='2026-09-30', **due), '2026-03-20', paid('2026-04-04', '2026-09-04', '2026-10-20'), None),
                ('and not after its last bill', line(ends='2026-09-30', **due), '2026-03-20', paid('2026-12-01'), '2026-12-01'),
                ('nothing charged', line(**due), '2026-03-20', paid('2026-04-04', totals=('0.00',)), None)):
            with self.subTest(why):
                got = subs._charged_after({**row, 'charges': [*row['charges'], *later]}, subs.ended(row, day))
                self.assertEqual(got and got['on'], found)

    def test_charged_after_canceling_is_back_on_top(self):
        self.monthly(70, 40, 10)
        self.monthly(12, name='Papero', total='99.00', ends=on(5))
        row = self.cancel()
        with self.store.connect() as db:  # as if it was canceled before the last payment
            was = subs.ended
        subs.ended = lambda row_, day: was({**row_, 'next': {'day': on(-10)}}, on(-25))
        self.addCleanup(setattr, subs, 'ended', was)
        self.ask('choose', id=row['id'], choice='canceled')
        row = self.subs()['rows'][0]
        self.assertEqual((row['name'], row['after']['on'], row['after']['total'], row['look'], row.get('canceled'), bool(row['next'])), ('Tegami', on(-10), '6.00', True, None, True))
        self.assertEqual(self.yearly(), ['1260.00'], 'it is paid again: 12 times 6 and 99')
        subs.ended = was
        self.assertTrue(self.cancel()['canceled'], 'and canceled once more')

    def test_an_open_to_do_closes_and_it_is_not_asked_about_again(self):
        self.monthly(40, 10)
        self.add()
        todo, = self.todos()
        row = self.cancel()
        self.assertEqual([t['status'] for t in self.todos()], ['completed'])
        self.assertEqual([r['choice'] for r in self.view(todo['id'])[1]['subs']['rows']], ['canceled'])
        self.assertEqual(self.app.template('subscriptions').subs_found(), [])
        self.ask('choose', id=row['id'], choice='')
        self.assertEqual(len(self.app.template('subscriptions').subs_found()), 1)

    def test_a_routines_row_is_canceled_the_same_way(self):
        test_admin_subs.Subs.receipts(self)
        self.add()
        row, = self.subs()['rows']
        self.assertEqual(row['id'][:2], 'r:')
        due = row['next']['day']
        self.ask('choose', id=row['id'], choice='canceled')
        row, = self.subs()['rows']
        self.assertEqual((row['canceled_on'], row['ends'], self.yearly(), self.app.template('subscriptions').subs_found()), (on(0), due, [], []))

    def test_one_number_and_one_day_are_said_once(self):
        self.monthly(40, 10, contract='NL-88 12', customer='NL8812')
        due = self.subs()['rows'][0]['next']['day']
        self.assertEqual(len(self.subs()['rows'][0]['numbers']), 1)
        was = subs.known
        for more, keep in (({'renews': True}, 'next'), ({'trial': True}, 'ends'), ({}, 'ends')):
            with unittest.mock.patch.object(subs, 'known', lambda db: [{**r, 'row': {**r['row'], 'ends': due, **more}} for r in was(db)]):
                self.assertEqual([k for k in ('next', 'ends') if self.subs()['rows'][0].get(k)], [keep], more)

    def test_a_second_look_without_an_amount_takes_nothing_away(self):
        event = self.late()
        self.file(event, ['scan'])
        self.says[event] = []
        self.read(4)
        self.assertEqual(self.subs()['rows'], [])
        self.assertEqual(self.all_(), ['Wolkenhuis factuur'], 'one mail without its amount, and nothing ahead')
        with self.store.connect() as db:
            self.assertFalse(late_files.ready(db))

    def test_mail_read_before_this_was_here(self):
        event = self.late()
        with self.store.connect() as db:
            db.execute("DELETE FROM admin_state WHERE name='lines-began' OR name GLOB 'file-*'")
        self.file(event, ['Totaal € 41,00'])
        self.says[event] = [{'role': 'invoice', 'about': 'subscription', 'supplier': 'Wolkenhuis', 'period': 'month', 'total': '41.00', 'currency': 'EUR'}]
        self.read(5)
        self.assertEqual(self.subs()['rows'][0]['price'], '41.00')

    def test_a_long_file_shows_its_start_and_the_lines_around_the_total(self):
        event = self.late()
        text_ = [f'Regel {n} dienst nummer {n} zonder bedrag' for n in range(400)]
        self.file(event, ['Factuur W-2026\n' + '\n'.join(text_[:200]), '\n'.join(text_[200:]) + '\nBTW 21%\n€ 860,00\nTotaal te betalen\n€ 4.955,00\nVoorwaarden'])
        with self.store.connect() as db:
            text = papers._files(db, event)
        self.assertLessEqual(len(text), papers.FILE)
        self.assertIn('Totaal te betalen\n€ 4.955,00', text)
        self.assertTrue(text.startswith('Factuur W-2026'))

    def test_the_owners_own_company_is_a_cost_only_of_another_of_theirs(self):
        for days in (35, 5):
            for billed, total in (('Bluebird', '300.00'), ('Müller Kunde GmbH', '400.00')):
                self.paid(days, 'Bluebird', total, 'north', role='invoice', period='month', billed=billed, company=True)
        self.read()
        self.assertEqual(self.subs()['rows'], [], 'made out to itself, or to a customer')
        for days in (35, 5):
            self.paid(days, 'Bluebird', '500.00', 'north', role='invoice', period='month', billed='Northwind', company=True)
        self.read()
        self.assertEqual([(r['supplier'], r['price']) for r in self.subs()['rows']], [('Bluebird', '500.00')])

    # --- sorted again after an update

    def again(self, version='1'):
        """As the version before left it: everything is to be sorted once more."""
        with self.store.connect() as db:
            papers.state(db, 'lines-began', version)
            late_files.begin(db)

    def left(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute(rows.WAITING, (999,))]

    def test_what_a_portal_ties_together_is_worked_out_once_and_subscriptions_come_first(self):
        self.many()
        for n in range(3):
            self.paid(9 + n, f'Winkel{n}', '35.00', role='order', about='purchase', order=f'W-{n}771')
        self.read()
        self.again()
        with self.store.connect() as db:
            contracts = {papers.hashed(db, 's', papers.supplier_key(n)) for n in ('Loonbureau Vael', 'Sociaal Fonds Oost', 'Telekabel')} | {papers.hashed(db, 's', 'boekhoudpoort.example')}
        waiting = self.left()
        self.assertEqual({n[6:] for n in waiting[:len(contracts)]}, contracts)
        self.assertTrue(self.ask()['reading'].get('sorts'), 'the page says so')
        accounts = self.app.config['accounts']
        self.assertGreaterEqual(rows.settle(self.store, accounts, on(0), limit=1), len(contracts), 'one round does all that the portal ties')
        while rows.settle(self.store, accounts, on(0)):
            pass
        self.assertEqual(self.left(), [])
        self.assertFalse((self.ask()['reading'] or {}).get('sorts'))
        self.assertEqual(len(self.rows_()), 4)

    def test_it_goes_on_between_two_steps_and_gives_way(self):
        self.many()
        self.read()
        self.again()
        self.app.admin_at, self.app._admin_thread = time.monotonic(), None
        self.app.admin_sorts = time.monotonic()
        self.assertFalse(self.app.admin_step())
        self.assertTrue(self.left(), 'not within the minute')
        self.app.admin_sorts -= 61
        self.app.admin_gives_way = lambda since: since or time.monotonic()
        self.app.admin_step()
        self.assertTrue(self.left(), 'a person works beside it')
        self.app.admin_gives_way = lambda since: None
        self.app.admin_step()
        self.assertEqual(self.left(), [])
        self.assertIsNone(self.app.admin_sorts)

    # --- one thing under two names

    def test_a_brand_and_the_company_behind_it_that_names_it(self):
        for days in (65, 35, 5):
            self.paid(days, 'Klarnote', '14.50', period='month')
            self.paid(days, 'Hafenlicht Software GmbH', '14.50', plan='Klarnote Pro', period='month')
            self.paid(days, 'Andere Dienste', '14.50', plan='Basis', period='month')
        self.read()
        self.assertEqual(len(self.subs()['rows']), 2)
        self.assertEqual([g['yearly'] for g in self.subs()['groups'] if g['n']], ['348.00'])

    def test_the_same_plan_under_the_brand_and_the_company_for_a_year(self):
        today = self.day()
        start = today.year * 12 + today.month - 1 - (today.day < 13)
        for n in range(13):  # once in each calendar month: every 30 days can be twice in one, and which of the two lines stays decides the day
            days = (today - today.replace(year=(start - n) // 12, month=(start - n) % 12 + 1, day=12)).days
            if n != 4:
                self.paid(days, 'Statwise', '49.00', plan='Statwise Pro 100 M events per month', customer='ST-88120', period='month')
            if n != 9:
                self.paid(days - 1, 'Kvarn Analytics Ltd', '49.00', plan='Statwise Pro 100M - Monthly', customer='cus-55211')
        self.sorts = {'Kvarn': {}, 'Statwise': {}}  # no help from the question
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual([g['yearly'] for g in self.subs()['groups'] if g['n']], ['588.00'])
        self.assertEqual({v for g in self.subs()['groups'] for _, v in g['months']} - {'0.00'}, {'49.00'})

    def collected(self, days, supplier, total, sign, **said):
        """The same payment as the service that collects for the seller confirms it."""
        return self.mail('Your receipt', f'{supplier} {sign} {total} {" ".join(str(v) for v in said.values())}', {'role': 'receipt', 'about': 'subscription', 'supplier': supplier, 'total': total, 'currency': sign, **said},
                         sender=f'{supplier} <receipts@stripe.com>', on=on(-days))

    def twofold(self, legal='Hafenlicht Holdings Inc', sign='$'):
        for n, days in enumerate((155, 125, 95, 65, 35, 5)):
            self.paid(days, 'Klarnote', '14.50', sign=sign, customer='KN-88120', period='month')
            self.collected(days, legal, '14.50', 'USD', customer='cus-55211', period='month')
        self.sorts = {'Klarnote': {}, 'Hafenlicht': {}}

    def test_a_dollar_sign_and_usd_on_the_same_days_are_one_line_in_usd(self):
        for legal in ('Hafenlicht Holdings Inc', 'Klarnote Inc'):
            with self.subTest(legal):
                self.setUp()
                self.twofold(legal)
                self.read()
                (row,) = self.subs()['rows']
                self.assertEqual((row['currency'], {c['currency'] for c in row['charges']}, row['yearly']['currency']), ('USD', {'USD'}, 'USD'))

    def test_keep_on_either_half_counts_and_undo_takes_it_off_both(self):
        for half in (0, 1):
            with self.subTest(half):
                self.setUp()
                self.twofold()
                self.read()
                with self.store.connect() as db:
                    ids = sorted((r['id'] for r in subs.known(db)), key=lambda i: i != self.subs()['rows'][0]['id'])
                    subs.note(db, ids[half], 'keep', '14.50', 'USD', on(-1) + 'T09:00:00+00:00')
                self.assertEqual(len(ids), 2)
                self.read()
                (row,) = self.subs()['rows']
                self.assertEqual(row.get('choice'), 'keep')
                self.ask('choose', id=row['id'], choice='')
                self.read()
                self.assertFalse(self.subs()['rows'][0].get('choice'))

    def shown(self):
        return [(r['name'], r['payer']) for r in self.subs()['rows']]

    def test_remove_edit_and_paid_by_count_for_both_halves_and_undo_brings_both_back(self):
        self.twofold()
        self.read()
        before, (row,) = self.shown(), self.subs()['rows']
        for name, args in (('remove', {'op': 'off', 'kind': 'subs'}), ('edit', {'op': 'correct', 'supplier': 'Hafenlicht', 'plan': 'Notes', 'total': '16.00', 'currency': 'USD'}), ('paid by', {'op': 'payer', 'payer': 'work:Northwind'})):
            with self.subTest(name):
                done = self.ask(args['op'], id=row['id'], **{k: v for k, v in args.items() if k != 'op'})
                self.read()
                self.assertEqual(len(self.shown()), 0 if name == 'remove' else 1)
                self.assertNotEqual(self.shown(), before)
                with self.store.connect() as db:  # each half says it by itself, so it stays when they come apart
                    halves = [r['row'] | {'group': payers.Payers(db, self.app.config['accounts']).group(r)} for r in subs._held(db)]
                self.assertEqual(len(halves), 2)
                for half in halves:
                    self.assertTrue({'remove': 'subs' in half.get('hide', ()), 'edit': (half.get('plan'), half['price']) == ('Notes', '16.00'), 'paid by': half['group'] == 'work:Northwind'}[name])
                self.ask('undo', undo=done['undo'])
                self.read()
                self.assertEqual(self.shown(), before)

    def test_an_edit_that_leaves_the_price_alone_does_not_fix_it(self):
        self.twofold()
        self.read()
        (row,) = self.subs()['rows']
        self.ask('correct', id=row['id'], supplier=row['supplier'], plan='Notes', total=row['price'], currency=row['currency'])
        with self.store.connect() as db:
            self.assertFalse([r for r in subs._held(db) if {'price', 'currency'} & set(r['row'].get('set', ()))])

    def test_what_was_said_of_one_half_before_they_were_one_line_counts_for_the_line(self):
        for half in ('Klarnote', 'Hafenlicht Holdings Inc'):
            for name, args in (('remove', {'op': 'off', 'kind': 'subs'}), ('edit', {'op': 'correct', 'plan': 'Notes', 'total': '16.00', 'currency': 'USD'}), ('paid by', {'op': 'payer', 'payer': 'work:Northwind'})):
                with self.subTest((half, name)):
                    self.setUp()
                    self.sorts = {'Klarnote': {}, 'Hafenlicht': {}}
                    pay = {'Klarnote': lambda d: self.paid(d, 'Klarnote', '14.50', sign='USD', customer='KN-88120', period='month'),
                           'Hafenlicht Holdings Inc': lambda d: self.collected(d, 'Hafenlicht Holdings Inc', '14.50', 'USD', customer='cus-55211', period='month')}
                    days = (155, 125, 95, 65, 35, 5)
                    for d in days:
                        pay[half](d)
                    self.read()
                    self.ask(args['op'], id=self.subs()['rows'][0]['id'], **{k: v for k, v in args.items() if k != 'op'})
                    for d in days:
                        next(v for k, v in pay.items() if k != half)(d)
                    self.read()
                    got = self.subs()['rows']
                    self.assertEqual(len(got), 0 if name == 'remove' else 1)
                    if name == 'edit':
                        self.assertEqual((got[0]['plan'], got[0]['price']), ('Notes', '16.00'))
                    if name == 'paid by':
                        self.assertEqual(got[0]['payer'], 'work:Northwind')

    def test_two_that_a_service_collects_or_that_differ_a_day_too_often_stay_two(self):
        for days in (95, 65, 35, 5):
            self.collected(days, 'Aarde', '9.00', 'EUR', period='month')
            self.collected(days, 'Zonnig', '9.00', 'EUR', period='month')
            self.paid(days - 3, 'Midden', '9.00', period='month')
        self.read()
        self.assertEqual(len(self.subs()['rows']), 3)

    # --- two bills a month

    def two_a_month(self, numbers=(None, None)):
        """The 22nd to 27th and the 25th; the last month is over. Late in
        the month: at the end of the next one the last bill is still less than a period and a half ago (rows.stopped)."""
        last = self.day().year * 12 + self.day().month - 1
        for n, m in enumerate(f'{(last - back) // 12}-{(last - back) % 12 + 1:02d}' for back in (4, 3, 2, 1)):
            for day, total, number, who in (((22, 27, 23, 24)[n], f'{300 + 10 * n}.00', f'A-{m}1', numbers[0]), (25, f'{40 + n}.50', f'B-{m}2', numbers[1])):
                self.paid((self.day() - self.date(f'{m}-{day}')).days, 'Wolkenhuis', total, role='invoice', invoice=number, period='month', **({'customer': who} if who else {}))

    def date(self, text):
        return dt.date.fromisoformat(text)

    def day(self):
        return self.date(on(0)[:10])

    def test_two_bills_a_month_are_one_amount_a_month(self):
        self.two_a_month()
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((row['price'], row['before']['price'], len(row['charges']), row['period'], row['varies']), ('373.50', '362.50', 6, 'month', True))
        self.assertEqual([g['yearly'] for g in self.subs()['groups'] if g['n']], ['4284.00'], 'their average')

    def test_a_month_that_has_only_its_first_bill_yet_waits_for_the_other(self):
        self.two_a_month()
        with self.subTest('by itself'):
            charges = [{'on': d, 'total': t, 'currency': 'EUR', 'event': 1} for d, t in (('2026-03-12', '30.00'), ('2026-03-15', '5.00'), ('2026-04-12', '31.00'), ('2026-04-15', '5.00'), ('2026-05-13', '32.00'))]
            sums, coming = payers.by_month(charges)
            self.assertEqual(([c['total'] for c in sums], coming), (['35.00', '36.00'], '2026-04-15'))
            self.assertEqual(payers.by_month(charges[:1] + charges[2:3])[0], [], 'one a month')
            self.assertEqual(payers.by_month([{'on': d, 'total': '9.00', 'currency': 'EUR', 'event': 1} for d in ('2026-01-01', '2026-01-31', '2026-03-02', '2026-04-01', '2026-05-01')])[0], [], 'every 30 days')

    def test_two_customer_numbers_are_two_lines(self):
        self.two_a_month(('KL-10001', 'KL-20002'))
        self.read()
        self.assertEqual(sorted(r['price'] for r in self.subs()['rows']), ['330.00', '43.50'])

    def test_a_bill_sent_again_counts_once(self):
        for days in (65, 35, 5):
            self.paid(days, 'Wolkenhuis', '80.00', role='invoice', invoice=f'W-{days}01', period='month')
            self.paid(days - 3, 'Wolkenhuis', '80.00', role='invoice', period='month')
        self.paid(20, 'Wolkenhuis', '80.00', role='invoice', invoice='W-3501', period='month')
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((len(row['charges']), row['price'], row['yearly']['total']), (3, '80.00', '960.00'))

    # --- an invoice and its payment weeks later

    def back(self, months, day):
        """The day that many months before this one, as days ago."""
        n = self.day().year * 12 + self.day().month - 1 - months
        last = (dt.date((n + 1) // 12, (n + 1) % 12 + 1, 1) - dt.timedelta(days=1)).day
        return (self.day() - dt.date(n // 12, n % 12 + 1, min(day, last))).days

    def invoice(self, back, total, number, **said):
        self.paid(self.back(*back), 'Wolkenhuis', total, role='invoice', period='month', **({'invoice': number} if number else {}), **said)

    def receipt(self, back, total, **said):
        self.paid(self.back(*back), 'Wolkenhuis', total, period='month', **said)

    def months(self):
        got = self.subs()
        return next(([v for _, v in g['months']] for g in got['groups'] if g['n']), [])

    def test_a_payment_weeks_after_its_invoice_is_that_months_only(self):
        amounts = ['210.40', '233.15', '198.90', '251.75', '240.10', '262.35', '229.80']  # of seven months ago to last month
        for n, total in enumerate(amounts):
            self.invoice((7 - n, 31), total, f'WH-{7001 + n}')
            if n < 5:
                self.receipt((6 - n, 9 if n % 2 else 28), total, **({'invoice': f'RC-{n}991'} if n % 3 else {}))
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((row['price'], row['before']['price'], row['varies']), ('229.80', '262.35', True))
        self.assertEqual([v for v in self.months() if v != '0.00'], amounts)

    def test_a_payment_whose_invoice_says_no_amount_or_is_not_there(self):
        amounts = {7: '210.40', 6: '233.15', 5: '198.90', 4: '251.75', 3: '240.10', 2: '262.35', 1: '229.80'}
        for m, total in amounts.items():
            if m == 5:
                self.mail('Invoice', 'Wolkenhuis: your invoice WH-7005 is ready, customer KL-7781234', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Wolkenhuis', 'invoice': 'WH-7005'},
                          sender='Wolkenhuis <billing@wolkenhuis.example>', on=on(-self.back(m, 28)))
            elif m != 4:
                self.invoice((m, 28), total, f'WH-700{m}')
            self.receipt((m - 1, 9), total) if m > 1 else None
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual(row['price'], '229.80')
        self.assertEqual([v for v in self.months() if v != '0.00'], list(amounts.values()))

    def test_one_price_every_month_keeps_each_payment(self):
        for m in range(6, -1, -1):  # an invoice one month, a receipt the next
            (self.invoice((m, 5), '12.00', f'WH-700{m}') if m % 2 else self.receipt((m, 5), '12.00'))
        self.read()
        self.assertEqual([v for v in self.months() if v != '0.00'], ['12.00'] * 7)

    def test_one_price_paid_three_weeks_later_counts_once(self):
        for m in range(7, 0, -1):
            self.invoice((m, 28), '12.00', f'WH-700{m}')
            self.receipt((m - 1, 18), '12.00') if m > 1 else None
        self.read()
        self.assertEqual([v for v in self.months() if v != '0.00'], ['12.00'] * 7)

    def test_two_invoices_a_month_paid_later_are_still_a_sum(self):
        late = self.day().day > 25  # last month's are a period and a half old by the 31st, and the line is rightly gone: then this month has its own
        for m in range(4, 0, -1):
            self.invoice((m - late, 12), f'30{m}.00', f'A-700{m}')
            self.invoice((m - late, 15), f'4{m}.50', f'B-700{m}')
            if m > 1:
                self.receipt((m - 1 - late, 3), f'30{m}.00')
                self.receipt((m - 1 - late, 4), f'4{m}.50')
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((row['price'], row['before']['price'], len(row['charges'])), ('342.50', '344.50', 6))

    def test_a_bill_a_day_after_with_no_number_or_only_a_sign_is_one(self):
        for m in range(2, -1, -1):
            self.invoice((m, 1), '4.20', f'WH-700{m}', sign='USD')
            self.paid(self.back(m, 2), 'Wolkenhuis', '4.20', role='invoice', period='month', sign='$')
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((len(row['charges']), {c['currency'] for c in row['charges']}), (3, {'USD'}))

    def test_two_receipts_on_a_day_after_a_month_without_one(self):
        for m in (4, 3, 2, 0, 0):
            self.receipt((m, 5), '12.00', invoice=f'RC-{len(self.says)}991')
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((row['price'], len(row['charges'])), ('12.00', 5))
        self.assertEqual({c['on'] for c in row['charges'][-2:]}, {on(-self.back(0, 5))}, 'the day it was paid shows')
        with self.store.connect() as db:
            every = next(r for r in subs.known(db))['row']['charges']
        self.assertEqual(len({c['on'][:7] for c in every}), 5)

    # --- no amount, nothing to end

    def dues(self, days, supplier, text, **said):
        self.mail('Bericht', f'{supplier}: {text}', {'role': 'notice', 'about': 'subscription', 'supplier': supplier, **said}, sender=f"{supplier} <info@{supplier.lower().replace(' ', '')}.example>", on=on(-days), account='north')

    def test_what_says_no_amount_and_nothing_to_end_is_no_line(self):
        self.dues(95, 'Sociaal Fonds Oost', 'uw kwartaalbijdrage klant SF-7781234', period='quarter', customer='SF-7781234')
        self.dues(5, 'Sociaal Fonds Oost', 'uw kwartaalbijdrage klant SF-7781234', period='quarter', customer='SF-7781234')
        self.dues(20, 'Krankenkasse Vael', 'Ihr Jahresbeitrag KV-5512345', period='year', customer='KV-5512345')
        self.dues(20, 'Deskly', 'Team renews each year KL-7781999', period='year', plan='Team', renews=True, customer='KL-7781999')
        self.read()
        self.assertEqual([r['supplier'] for r in self.subs()['rows']], ['Deskly'])
        self.assertEqual((self.ask()['bills']['rows'], self.all_()), ([], []), 'word of a bill is no bill')
        self.assertEqual([r['supplier'] for r in self.ask('search', text='Krankenkasse')['rows']], ['Krankenkasse Vael'])

    def test_a_part_of_the_companys_own_name_is_no_product(self):
        for days, total in ((370, '88.20'), (5, '91.00')):
            self.paid(days, 'Onderlinge Krankenkasse Vael Noord', total, role='invoice', period='year', invoice=f'KV-{days}77')
            self.paid(days, 'Kladblok Studio BV', '3' + total, role='invoice', period='year', invoice=f'KS-{days}77', plan='Schetsboek jaar')
        self.sorts = {'Onderlinge': {'name': 'Krankenkasse Vael'}, 'Kladblok': {'name': 'Schetsboek'}}
        self.read()
        self.assertEqual(self.names(), ['Schetsboek'])
        self.assertEqual([b['name'] for b in self.ask()['bills']['rows']], ['Onderlinge Krankenkasse Vael Noord'])

    def fund_and_plan(self):
        """A health fund's contribution and a yearly subscription, whose invoices say just the same."""
        for days, total in ((370, '88.20'), (5, '91.00')):
            for supplier, plan in (('Onderlinge Krankenkasse Vael', 'Lidmaatschap gezin'), ('Deskly', 'Team')):
                self.paid(days, supplier, total if plan != 'Team' else '1' + total, role='invoice', period='year', plan=plan, next=on(360), invoice=f'{supplier[:2].upper()}-{days}77')

    def test_what_the_law_asks_is_a_bill_with_a_plan_and_a_next_day_and_a_yearly_subscription_stays(self):
        self.fund_and_plan()
        self.sorts = {'Krankenkasse': {'name': 'Krankenkasse Vael', 'kind': 'law'}, 'Deskly': {'name': 'Deskly'}}
        self.read()
        self.assertEqual(self.names(), ['Deskly'])
        self.assertEqual([(b['name'], [x['total'] for x in b['bills']]) for b in self.ask()['bills']['rows']], [('Onderlinge Krankenkasse Vael', ['91.00', '88.20'])])

    def test_a_yearly_line_is_asked_once_more_whether_the_law_says_so_and_keeps_its_name(self):
        self.fund_and_plan()
        for days in (65, 35, 5):
            self.paid(days, 'Papero', '5.00', role='invoice', period='month')
        self.paid(8, 'Tegami', '9.00', period='year')  # a receipt
        self.sorts = {'Krankenkasse': {'name': 'Krankenkasse Vael'}, 'Deskly': {'name': 'Deskly'}}
        self.read()
        self.assertEqual(self.names(), ['Deskly', 'Krankenkasse Vael', 'Papero', 'Tegami'])
        with self.store.connect() as db:  # as before the update
            papers.forget(db, 'law-began')
            read = db.execute('SELECT count(*) FROM admin_queue WHERE done_at IS NULL').fetchone()[0]
        self.lines.clear()
        self.sorts = {'Krankenkasse': {'name': 'Other', 'kind': 'law'}, 'Deskly': {'name': 'Vael'}}
        self.read()
        self.assertEqual(sorted(x.split(' | ')[0] for x in self.lines), ['(subscription) company: Deskly', '(subscription) company: Onderlinge Krankenkasse Vael'])
        self.assertEqual((self.names(), read), (['Deskly', 'Papero', 'Tegami'], 0))
        self.assertEqual([b['name'] for b in self.ask()['bills']['rows']], ['Onderlinge Krankenkasse Vael'])
        self.lines.clear()
        self.read()
        self.assertEqual(self.lines, [], 'once')

    def test_no_answer_twice_leaves_the_line_as_it_is(self):
        self.fund_and_plan()
        self.sorts = {'Krankenkasse': {'name': 'Krankenkasse Vael'}, 'Deskly': {'name': 'Deskly'}}
        self.read()
        with self.store.connect() as db:
            papers.forget(db, 'law-began')
        asked = []
        with unittest.mock.patch.object(self.app, 'admin_ask', lambda text, *_, **k: asked.append(text) or '{}'):
            self.read()
        self.assertEqual((len(asked), self.names()), (2, ['Deskly', 'Krankenkasse Vael']))

    def test_what_keeps_a_line_is_said_without_names_or_amounts(self):
        for days, total in ((370, '88.20'), (5, '91.00')):
            for supplier, said in (('Krankenkasse Vael', {'items': [{'name': 'Krankenkasse Vael Beitrag'}]}), ('Deskly', {'plan': 'Team', 'renews': True})):
                self.paid(days, supplier, total, role='invoice', period='year', invoice=f'{supplier[:2].upper()}-{days}77', **said)
        self.dues(20, 'Sociaal Fonds Oost', 'uw bijdrage klant SF-7781234', period='year', customer='SF-7781234')
        self.read()
        ask = lambda line: self.app.action('admin_why', {'line': line})  # noqa: E731
        with self.store.connect() as db:
            before = list(db.iterdump())
        fund, desk = ask('Krankenkasse Vael'), ask('Deskly')
        with self.store.connect() as db:
            self.assertEqual(list(db.iterdump()), before, 'it only reads')
        paper = {'role': 'invoice', 'amount': True, 'tells': ['period'], 'items': True, 'plan': False, 'product': False, 'domains': False}
        self.assertEqual(fund, {'lines': [{'kept_by': ['items'], 'waiting': False, 'papers': [paper] * 2}]})
        self.assertEqual(desk['lines'][0]['kept_by'], ['plan', 'says renews'])
        self.assertFalse([w for w in ('Vael', 'Deskly', 'Team', '88', '91', 'KR-') if w in json.dumps([fund, desk])])
        self.assertEqual(ask('Sociaal Fonds Oost'), {'lines': []}, 'a bill already')
        with self.assertRaises(ValueError):
            ask(' ')

    def test_a_payment_at_the_end_of_a_month_whose_invoice_comes_in_the_next(self):
        for m in (5, 4, 3, 2, 1, 0):
            if m == 3:
                self.receipt((3, 31), '12.00')
                self.invoice((2, 2), '12.00', 'WH-7003')
            else:
                self.invoice((m, 28), '12.00', f'WH-700{m}')
        self.read()
        self.assertEqual([v for v in self.months() if v != '0.00'], ['12.00'] * 6)

    def test_a_yearly_invoice_that_names_nothing_is_a_bill_and_a_domain_a_policy_and_software_are_not(self):
        for days, total in ((370, '88.20'), (5, '91.00')):
            for n, (supplier, said) in enumerate((('Krankenkasse Vael', {'customer': 'KV-5512345'}), ('Naamhuis', {'plan': 'Domein maple-hill.example'}), ('Deskly', {'plan': 'Team'}), ('Papero', {'renews': True}),
                                   ('Assura Nord', {'contract': 'P-775510'}), ('Zekerheid Zuid', {'ends': on(360)}), ('Kladblok', {'items': [{'name': 'Kladblok Studio licentie'}]}))):
                self.paid(days, supplier, f'{n or ""}{total}', role='invoice', period='year', invoice=f'{supplier[:2].upper()}-{days}77', **said)
        self.paid(370, 'Tegami', '8.20', period='year')  # receipts: something they pay for themselves
        self.paid(5, 'Tegami', '9.00', period='year')
        self.read()
        self.assertEqual(sorted(r['supplier'] for r in self.subs()['rows']), ['Assura Nord', 'Deskly', 'Kladblok', 'Naamhuis', 'Papero', 'Tegami', 'Zekerheid Zuid'])
        (bill,) = self.ask()['bills']['rows']
        self.assertEqual((bill['name'], sorted(b['total'] for b in bill['bills'])), ('Krankenkasse Vael', ['88.20', '91.00']))

    def test_a_notice_every_month_without_an_amount_stays(self):
        for days in range(5, 245, 30):
            self.dues(days, 'Wolkenhuis', 'uw factuur staat klaar KL-7781234', customer='KL-7781234', period='month')
        self.read()
        self.assertEqual([r['supplier'] for r in self.subs()['rows']], ['Wolkenhuis'])

    # --- after the update

    def test_the_lines_that_are_there_are_sorted_once_more_and_nothing_is_asked(self):
        self.two_a_month()
        self.read()
        with self.store.connect() as db:
            papers.state(db, 'lines-began', '2')
            for r in db.execute('SELECT id,said FROM admin_contracts').fetchall():
                said = {k: v for k, v in json.loads(r['said']).items() if k != 'sums'} | {'price': '43.50'}
                db.execute('UPDATE admin_contracts SET said=? WHERE id=?', (json.dumps(said), r['id']))
        asked = len(self.asked)
        self.read()
        self.assertEqual((self.subs()['rows'][0]['price'], len(self.asked)), ('373.50', asked))

    def test_a_law_line_without_an_amount_is_with_its_others(self):
        for days in (95, 5):
            self.paid(days, 'Sociaal Fonds Oost', '409.30', 'north', role='invoice', period='quarter')
        self.sorts = {'Sociaal Fonds': {'name': 'Sociaal Fonds Oost', 'kind': 'law'}}
        self.read()
        self.sorts = {'Sociaal Fonds': {}}
        self.mail('Bericht', 'Sociaal Fonds Oost: uw bijdrage, klant SF-7781234 kwartaal', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Sociaal Fonds Oost', 'period': 'quarter', 'customer': 'SF-7781234', 'currency': 'IDR'},
                  sender='Sociaal Fonds Oost <info@sociaalfondsoost.example>', on=on(-3), account='north')
        self.read()
        self.assertEqual(self.subs()['rows'], [])
        self.assertEqual([b['name'] for b in self.ask()['bills']['rows']], ['Sociaal Fonds Oost'])

    def test_a_currency_without_an_amount_is_not_said(self):
        self.mail('Bericht', 'Wolkenhuis: uw rekening staat klaar maand klant KL-7781234, ' + on(9), {'next': on(9), 'customer': 'KL-7781234', 'role': 'invoice', 'about': 'subscription', 'supplier': 'Wolkenhuis', 'period': 'month', 'currency': 'IDR'}, sender='Wolkenhuis <info@wolkenhuis.example>', on=on(-3))
        self.read()
        (row,) = self.subs()['rows']
        self.assertNotIn('currency', row)

    # --- a name of another line

    def three(self):
        n = 5000
        for days in (65, 35, 5):
            for supplier, total in (('Telekabel', '30.17'), ('Statwise', '49.00'), ('Loonbureau Vael', '410.00')):
                n += 1
                self.portal(days, supplier, total, 'Northwind BV', f'P-{n}')

    def test_each_company_in_a_portal_keeps_its_own_name_whatever_the_answer_says(self):
        self.three()
        self.sorts = {'Statwise': {'name': 'Statwise'}, 'Telekabel': {'name': 'Statwise', 'same': 2}, 'Loonbureau': {'name': 'Loonbureau Vael'}}
        self.read()
        self.assertEqual(self.names(), ['Loonbureau Vael', 'Statwise', 'Telekabel'])
        self.paid(4, 'Kabelnet', '12.00', 'north', period='month')
        self.sorts['Kabelnet'] = {'name': 'Statwise'}  # a name of the list
        self.read()
        self.assertEqual(self.names(), ['Kabelnet', 'Loonbureau Vael', 'Statwise', 'Telekabel'])

    def test_a_name_from_when_they_were_one_line_goes_and_is_asked_again(self):
        self.three()
        self.sorts = {k: {'name': k} for k in ('Statwise', 'Telekabel', 'Loonbureau Vael')}
        self.read()
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute('SELECT id FROM admin_papers')]
        for asked in ({'asked': 'Statwise', 'tied': None}, {'asked': None, 'tied': 1}):  # as the versions with and without that note left it
            with self.store.connect() as db:
                papers.note(db, ids, {'named': 1, 'product': 'Statwise', **asked})
            self.lines = []
            if not asked['asked']:
                while rows.settle(self.store, self.app.config['accounts'], on(0)):
                    pass
                self.assertEqual(self.names().count('Telekabel'), 0, 'the wrong name is there')
                self.again()
            self.read()
            self.assertEqual(self.names(), ['Loonbureau Vael', 'Statwise', 'Telekabel'])
            self.assertTrue([x for x in self.lines if 'company: Telekabel' in x])

    def test_the_name_the_owner_gave_stays(self):
        self.three()
        self.sorts = {k: {'name': k} for k in ('Statwise', 'Telekabel', 'Loonbureau Vael')}
        self.read()
        row = next(r for r in self.subs()['rows'] if r['name'] == 'Telekabel')
        self.ask('correct', id=row['id'], plan='Internet kantoor')
        self.again()
        self.read()
        self.assertIn('Internet kantoor', self.names())

    def test_two_names_whose_amounts_changed_on_the_same_day(self):
        for days, total in ((125, '20.00'), (95, '20.00'), (65, '24.00'), (35, '24.00'), (5, '24.00')):
            self.paid(days, 'Tegami', total, period='month')
            self.paid(days - 1, '青空ソフト', total, period='month')
        self.read()
        self.assertEqual(len(self.subs()['rows']), 1)

    def test_two_that_only_cost_the_same_are_asked_about_beside_each_other(self):
        for days in (65, 35, 5):
            self.paid(days, 'Aarde', '14.50', period='month')
            self.paid(days, 'Midden', '3.00', period='month')
            self.paid(days, 'Zonnig', '14.50', period='month')
        self.read()
        self.assertEqual(len(self.subs()['rows']), 3)
        said = [x.split('company: ')[1].split(' |')[0] for x in self.lines if 'company: ' in x][:3]
        self.assertEqual(abs(said.index('Aarde') - said.index('Zonnig')), 1, said)

    def test_an_invoice_and_its_receipt_on_one_day_are_one_payment(self):
        for days in (65, 35, 5):
            self.paid(days, 'Kalendra', '12.00', role='invoice', invoice=f'INV-{days}01', period='month')
            self.paid(days, 'Kalendra', '12.00', role='receipt', invoice=f'RCP-{days}99', period='month')
            self.paid(days, 'Kalendra', '12.00', role='receipt', period='month')
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual(len(row['charges']), 3)
        self.assertEqual({v for g in self.subs()['groups'] for _, v in g['months']} - {'0.00', '12.00'}, set())

    # --- names

    def test_a_mailing_list_and_a_break_in_a_word(self):
        for name, want in (("'Statwise' via info@northwind.example readers", 'Statwise'), ('"Équipe Bleue" via Liste Achats', 'Équipe Bleue'), ("Rock 'n' Roll Records", "Rock 'n' Roll Records"), ("'t Hoekje", "'t Hoekje"), ('Nimbus', 'Nimbus')):
            self.assertEqual(checks.unlisted(name), want)
        for name, seen, want in (('Suite W orkspace', '', 'Suite Workspace'), ('Suite T eams', ' suite teams ', 'Suite Teams'), ('Plan A basic', ' plan basic ', 'Plan A basic'), ('Vitamin C complex', '', 'Vitamin C complex')):
            self.assertEqual(checks.mended(name, seen), want)

    def test_mail_through_a_list_joins_the_same_company_also_when_it_was_read_before(self):
        for days in (95, 65, 35):
            self.paid(days, 'Statwise', '49.00', plan='W orkspace Pro', period='month')
        event = self.paid(5, 'Statwise', '49.00', period='month')
        self.read()
        with self.store.connect() as db:
            (paper,) = [r[0] for r in db.execute('SELECT id FROM admin_papers WHERE event_id=?', (event,))]
            papers.note(db, [paper], {'supplier': "'Statwise' via info@northwind.example readers"})
            db.execute("DELETE FROM admin_refs WHERE paper_id=? AND ref_key GLOB 's:*'", (paper,))
        self.again()
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((row['name'], len(row['charges'])), ('Statwise Workspace Pro', 4))

    def test_a_store_is_never_in_front_of_what_it_sells(self):
        for days in (35, 5):
            self.paid(days, 'Appmarkt Commerce', '4.99', plan='Calmora Premium', period='month')
            self.paid(days, 'Appmarkt Commerce', '2.99', plan='Vélocarte', period='month')
        self.sorts = {'Calmora': {'name': 'Appmarkt Calmora', 'through': 'Appmarkt Commerce'}}
        self.read()
        self.assertEqual(self.names(), ['Calmora Premium', 'Vélocarte'])
        self.assertEqual(subs._title({'product': 'Appmarkt Calmora', 'through': 'Appmarkt', 'supplier': 'Calmora Labs'}), 'Calmora')

    def test_a_plan_that_names_the_product_stands_alone(self):
        for row, want in (({'supplier': 'Nimbus Cloud EMEA Ltd', 'plan': 'Nimbus Workspace Starter'}, 'Nimbus Workspace Starter'), ({'supplier': 'Hafenlicht', 'plan': 'Klarnote Pro', 'known': True}, 'Klarnote Pro'),
                          ({'supplier': 'Kalendra', 'plan': 'Team'}, 'Kalendra Team')):
            self.assertEqual(subs._title(row), want)

    # --- a host

    def test_a_hosts_bills_for_several_domains_are_one_line_under_its_own_name(self):
        for n, (days, total, sign) in enumerate(((305, '66.10', '$'), (275, '98.20', 'USD'), (244, '71.35', 'USD'), (214, '80.05', '$'), (183, '90.90', 'USD'), (153, '77.70', '$'), (122, '60.10', 'USD'), (92, '61.20', 'USD'),
                                                 (61, '70.80', '$'), (31, '75.00', 'USD'), (1, '99.10', '$'))):
            names = 'maple-hill.example pine-road.example' if n % 2 else 'maple-hill.example'
            self.paid(days, 'Serverio', total, sign=sign, role='invoice', plan=f'Hosting {names}', contract=f'SV-{n}7{n}31')
        self.sorts = {'Serverio': {'name': 'maple-hill.example'}}
        self.read()
        (row,) = self.subs()['rows']
        self.assertEqual((row['name'], row['period'], row['currency'], len(row['every']) if 'every' in row else len(row['charges'])), ('Serverio', 'month', 'USD', 6))

    def test_a_domain_in_capitals_is_the_same_domain(self):
        self.paid(370, 'Naamhuis', '14.00', plan='Verlenging MAPLE-HILL.EXAMPLE', period='year')
        self.paid(5, 'Naamhuis', '15.00', plan='Domein maple-hill.example 1 jaar', period='year')
        self.paid(5, 'Naamhuis', '60.00', plan='Hosting maple-hill.example', period='year')
        self.read()
        self.assertEqual(sorted(len(r['charges']) for r in self.subs()['rows']), [1, 2])

    # --- no subscription

    def test_a_payout_a_payment_services_own_bill_and_what_the_law_asks(self):
        for days in (65, 35, 5):
            self.paid(days, 'Partnerly', '310.00', 'north', period='month')
            self.paid(days, 'Kassadienst', '21.10', 'north', role='invoice', period='month')
            self.paid(days, 'Sociaal Fonds Oost', '409.30', 'north', role='invoice', period='quarter')
            self.mail('Invoice', f'Stripe EUR 18.{days} month', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Stripe', 'total': f'18.{days:02d}', 'currency': 'EUR', 'period': 'month'}, sender='Stripe <invoices@stripe.com>', on=on(-days), account='north')
        self.sorts = {'Partnerly': {'name': 'Partnerly', 'kind': 'income'}, 'Kassadienst': {'name': 'Kassadienst', 'kind': 'handling'}, 'Sociaal Fonds': {'name': 'Sociaal Fonds Oost', 'kind': 'law'}}
        self.read()
        self.assertEqual(self.subs()['rows'], [])
        self.assertEqual(sorted(b['name'] for b in self.ask()['bills']['rows']), ['Kassadienst', 'Sociaal Fonds Oost'])
        self.assertEqual({b['supplier'] for b in self.buys()}, {'Kassadienst', 'Sociaal Fonds Oost', 'Stripe'}, 'a payout is no cost')


if __name__ == '__main__':
    unittest.main()
