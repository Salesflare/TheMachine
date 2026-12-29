"""One line per thing on the Admin page (flag `admin`; machine/admin/alike.py, rows.py, late_files.py): a portal that mails the invoices of many suppliers
to several companies, one plan written two ways, a bill of another amount each month, and an amount that stands only in the PDF. Made-up
companies and mail in several languages, stand-in models, no call."""
import json
import unittest

from machine.admin import alike, late_files, papers
from tests import test_admin_names, test_admin_payers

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
    small, mail, step, read, ask, buys, paid, model, setUp, confirm, contracts, routine_model, act, todos, view, add, subs = (
        getattr(test_admin_names.Sorted, k) for k in ('small', 'mail', 'step', 'read', 'ask', 'buys', 'paid', 'model', 'setUp', 'confirm', 'contracts', 'routine_model', 'act', 'todos', 'view', 'add', 'subs'))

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
        self.assertNotIn('price', self.subs()['rows'][0])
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

    def test_a_second_look_without_an_amount_takes_nothing_away(self):
        event = self.late()
        self.file(event, ['scan'])
        self.says[event] = []
        self.read(4)
        (row,) = self.subs()['rows']
        self.assertEqual(row['supplier'], 'Wolkenhuis')
        self.assertFalse(row.get('waits'))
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
        rows = [f'Regel {n} dienst nummer {n} zonder bedrag' for n in range(400)]
        self.file(event, ['Factuur W-2026\n' + '\n'.join(rows[:200]), '\n'.join(rows[200:]) + '\nBTW 21%\n€ 860,00\nTotaal te betalen\n€ 4.955,00\nVoorwaarden'])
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


if __name__ == '__main__':
    unittest.main()
