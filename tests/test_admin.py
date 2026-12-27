"""Admin (flag `admin`): what the owner bought and pays for, from papers in their mail (machine/admin, machine/app/admin.py).
Made-up mail in a sealed store and a stand-in model: no model call, no send."""
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine.admin import carriers, checks, find, papers, rows
from machine.app import admin as app_admin
from machine.search import ask as search_ask

HOME = {'id': 'home', 'service': 'gmail', 'email': 'alex@home.example', 'boundary': 'personal'}
WORK = {'id': 'work', 'service': 'gmail', 'email': 'alex@acme.example', 'boundary': 'work:acme.example'}
NOW = '2026-06-20T09:00:00+00:00'
SHOP = 'Brightshop <orders@brightshop.example>'


class Checks(unittest.TestCase):
    def test_amounts_in_every_way_of_writing(self):
        for text, value in (('Totaal € 1.234,50', '1234.50'), ('Total $1,234.50', '1234.50'), ('Summe 1 234,50 €', '1234.50'), ("CHF 1'234.50", '1234.50'),
                            ('合計 ¥12,800', '12800'), ('Razem 99,9 zł', '99.9'), ('2 24,50 €', '24.50'), ('المجموع ١٢٣٫٤٥ د.إ', '123.45')):
            self.assertEqual(checks.Text(text).amount(value), f'{float(value):.2f}', text)
        self.assertIsNone(checks.Text('Total €24.50').amount('42.50'))
        self.assertIsNone(checks.Text('Total €24.50').amount('NaN'))

    def test_a_currency_counts_only_when_the_mail_shows_it(self):
        for text, code in (('99 kr', 'SEK'), ('99 Kč', 'CZK'), ('$ 9', 'USD'), ('EUR 9', 'EUR'), ('9,00 zł', 'PLN'), ('1200円', 'JPY')):
            self.assertEqual(checks.Text(text).currency(code), code, text)
        self.assertIsNone(checks.Text('€ 9').currency('USD'))
        self.assertIsNone(checks.Text('Krista bought 9').currency('SEK'))

    def test_a_day_a_number_and_a_name_are_in_the_mail(self):
        said = checks.Text('Bestelling BR-2026/114 van 3 juni 2026 bij Brightshop', '納期 6月14日')
        sent = dt.date(2026, 6, 3)
        self.assertEqual(said.day('2026-06-03', sent), '2026-06-03')
        self.assertEqual(said.day('2026-06-14', sent), '2026-06-14')
        self.assertIsNone(said.day('2026-06-18', sent))
        self.assertEqual(said.day('2026-06-05', sent, soon=7), '2026-06-05')  # "overmorgen"
        self.assertIsNone(said.day('2036-06-03', sent))
        self.assertEqual(said.reference('BR 2026-114'), 'BR 2026-114')
        self.assertIsNone(said.reference('BR-2026/115'))
        self.assertEqual(said.name('brightshop'), 'brightshop')
        self.assertIsNone(said.name('Darkshop'))

    def test_months_end_on_a_day_that_exists(self):
        self.assertEqual(checks.months_on(dt.date(2026, 1, 31), 1), dt.date(2026, 2, 28))
        self.assertEqual(checks.months_on(dt.date(2026, 6, 3), 24), dt.date(2028, 6, 3))


class Carriers(unittest.TestCase):
    def test_a_link_needs_the_shape_and_the_sender(self):
        ups = '1Z999AA10123456784'
        self.assertEqual(carriers.carrier(ups, 'ups.com'), 'UPS')
        self.assertEqual(carriers.carrier(ups, 'brightshop.example', 'Shipped with UPS'), 'UPS')
        self.assertEqual(carriers.carrier(ups, 'brightshop.example', 'Your order is on its way'), '')
        self.assertEqual(carriers.carrier('12345678901234', 'ups.com'), '')  # not a number of theirs
        self.assertEqual(carriers.carrier('01234567890123', 'x.example', 'DPD of GLS bezorgt'), 'DPD')
        self.assertEqual(carriers.carrier('123456789012', 'x.example', 'GLS or FedEx'), '')  # it could be either
        self.assertEqual(carriers.link('UPS', '1z 999 aa1 01 2345 6784'), 'https://www.ups.com/track?tracknum=1Z999AA10123456784')
        self.assertEqual(carriers.link('PostNL', '3SABCD1234567'), '')  # its page asks for the postcode too
        self.assertEqual(carriers.link('', ups), '')


class Admin(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': [HOME, WORK], 'database': str(self.store.path), 'owner_name': 'Alex Owner', 'admin': True}
        self.app.background_pause = lambda **_: None
        self.app.background_spaced = lambda: True
        self.app.background_started = lambda: None
        self.asked, self.says, self.n = [], {}, 0
        self.app.admin_model = self.model
        clock = mock.patch.object(app_admin, 'now', lambda: NOW)
        clock.start()
        self.addCleanup(clock.stop)

    def model(self, prompt):
        self.asked.append(prompt)
        ids = [x.split()[0] for x in prompt.split('<<<MAIL ')[1:]]
        return json.dumps({i: self.says.get(int(i), []) for i in ids})

    def mail(self, title, body, *said, sender=SHOP, on='2026-06-03', account='home', kind='gmail.message', **meta):
        """A message and what the stand-in model reads in it."""
        self.n += 1
        source = f'm{self.n}'
        self.store.commit_page(account, None, [{'account_id': account, 'source_id': source, 'kind': kind, 'occurred_at': f'{on}T10:{self.n:02d}:00+00:00',
                                                'title': title, 'body': body, 'deleted': False,
                                                'metadata': {'from': sender, 'labels': ['INBOX'], 'thread_id': f't{self.n}', **meta}}], record_sync=False)
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]
        self.says[event] = list(said)
        return event

    def step(self):
        self.app.admin_at = -10 ** 9
        started = self.app.admin_step()
        if started:
            self.app._admin_thread.join()
        return started

    def read(self, rounds=8):
        for _ in range(rounds):
            self.step()

    def buys(self):
        with self.store.connect() as db:
            return [{'id': r['id'], **json.loads(r['said'])} for r in db.execute('SELECT * FROM admin_buys ORDER BY bought_on,id')]

    def contracts(self):
        with self.store.connect() as db:
            return [{'id': r['id'], 'kind': r['kind'], **json.loads(r['said'])} for r in db.execute('SELECT * FROM admin_contracts ORDER BY id')]

    def phone(self):
        """One purchase over five mails, in Dutch and English."""
        order = self.mail('Bestelling BR-1001 bevestigd', 'Brightshop\nBestelnummer BR-1001, 3 juni 2026\nNova 9 telefoon € 699,00\nVerzending € 5,95\nTotaal € 704,95\nRetour binnen 30 dagen na levering',
                          {'role': 'order', 'supplier': 'Brightshop', 'order': 'BR-1001', 'date': '2026-06-03', 'total': '704.95', 'currency': 'EUR',
                           'items': [{'name': 'Nova 9 telefoon', 'is': 'phone, telefoon', 'qty': 1, 'price': '699.00'}], 'return_days': 30, 'return_from': 'delivery'})
        paid = self.mail('Payment received', 'We received your payment of €704.95 to Brightshop on 3 June 2026', {'role': 'receipt', 'supplier': 'Brightshop', 'date': '2026-06-03', 'total': '704.95', 'currency': 'EUR'},
                         sender='PayFast <receipt@paypal.com>')
        invoice = self.mail('Factuur 2026-88', 'Factuur 2026-88 voor bestelling BR-1001. Totaal € 704,95. IMEI 356938035643809. Garantie: 2 jaar',
                            {'role': 'invoice', 'supplier': 'Brightshop', 'order': 'BR-1001', 'invoice': '2026-88', 'total': '704.95', 'currency': 'EUR', 'warranty_months': 24, 'warranty_from': 'delivery',
                             'items': [{'name': 'IMEI', 'serial': '356938035643809'}]}, on='2026-06-04')
        way = self.mail('Je pakket is onderweg', 'Bestelling BR-1001 is verzonden met UPS: 1Z999AA10123456784. Verwacht op 8 juni.',
                        {'role': 'parcel', 'supplier': 'Brightshop', 'order': 'BR-1001', 'parcels': [{'number': '1Z999AA10123456784', 'state': 'shipped', 'expected': '2026-06-08'}]}, on='2026-06-05')
        there = self.mail('Delivered', 'Your parcel 1Z999AA10123456784 was delivered', {'role': 'parcel', 'parcels': [{'number': '1Z999AA10123456784', 'state': 'delivered'}]},
                          sender='UPS <info@ups.com>', on='2026-06-09')
        return order, paid, invoice, way, there

    # --- the reading ------------------------------------------------------------------------------------------------

    def test_off_reads_nothing(self):
        self.phone()
        self.app.config['admin'] = False
        self.assertFalse(self.step())
        self.assertEqual(self.asked, [])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM admin_queue').fetchone()[0], 0)

    def test_one_purchase_from_five_mails(self):
        order, paid, invoice, way, there = self.phone()
        self.read()
        buys = self.buys()
        self.assertEqual(len(buys), 1, buys)
        row = buys[0]
        self.assertEqual((row['supplier'], row['number'], row['bought_on'], row['total'], row['currency']), ('Brightshop', 'BR-1001', '2026-06-03', '704.95', 'EUR'))
        self.assertEqual(row['paid'], {'on': '2026-06-03', 'event': paid})
        self.assertEqual([p['event'] for p in row['papers']], [order, paid, invoice, way, there])
        parcel, = row['parcels']
        self.assertEqual((parcel['state'], parcel['carrier'], parcel['delivered_on'], parcel['expected']), ('delivered', 'UPS', '2026-06-09', '2026-06-08'))
        self.assertEqual(parcel['link'], 'https://www.ups.com/track?tracknum=1Z999AA10123456784')
        self.assertEqual((row['return']['day'], row['return']['how']), ('2026-07-09', 'worked out'))
        self.assertEqual((row['warranty']['day'], row['warranty']['how']), ('2028-06-09', 'worked out'))
        self.assertEqual(row['items'][0]['serial'], '356938035643809')
        self.assertEqual((row['side'], row['side_by']), ('personal', 'mailbox'))

    def test_what_the_mail_does_not_say_is_left_out(self):
        self.mail('Order 5551 confirmed', 'Order 5551\nDesk lamp €20.00\nTotal €20.00',
                  {'role': 'order', 'supplier': 'Someone Else', 'order': '5559', 'total': '25.00', 'currency': 'EUR', 'items': [{'name': 'Desk lamp', 'price': '20.00', 'serial': 'SN-99999'}, {'name': 'Gold bar'}],
                   'return_days': 30, 'parcels': [{'number': '1Z999AA10123456784', 'state': 'shipped'}]})
        self.read()
        row, = self.buys()
        self.assertEqual(row['supplier'], 'Brightshop')  # the sender's own name instead
        self.assertEqual(row['items'], [{'name': 'Desk lamp', 'price': '20.00'}])
        for gone in ('total', 'number', 'return', 'link'):
            self.assertNotIn(gone, row)
        self.assertNotIn('1Z999AA10123456784', json.dumps(row))

    def test_which_mail_waits(self):
        waits = [self.mail('Ihre Rechnung', 'Betrag 12,00 €'), self.mail('ご注文の確認', '合計 1200円', sender='店 <a@mise.example>'),
                 self.mail('', 'Ihr Paket JJD000390007812345678 kommt heute', sender='DHL', kind='android.notification', account='home')]
        self.mail('Lunch?', 'Shall we meet at 12?', sender='Kim <kim@friend.example>')
        self.mail('Your code', 'Use 482913 to sign in', sender='Bank <no-reply@bank.example>')
        self.mail('Invoice', 'Invoice 7001 €12', sender='Alex <alex@home.example>', labels=['SENT'])
        self.mail('Invoice', 'Invoice 7001 €12', on='2025-01-02')  # older than thirteen months
        self.mail('', 'See you at 8', sender='Kim', kind='android.notification')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for _ in range(3):
                papers.collect(db, papers.look(db, '2025-05-16'), NOW)
            self.assertEqual(sorted(r[0] for r in db.execute('SELECT event_id FROM admin_queue')), waits)

    def test_an_amount_with_its_currency_in_one_field_and_a_day_alone_count(self):
        self.mail('Order 5551 confirmed', 'Order 5551 total GBP 1,020.00, arrives 21 June', {'role': 'order', 'supplier': 'Brightshop', 'order': '5551', 'total': '1020.00 GBP', 'parcels': [{'expected': '2026-06-21'}]})
        self.read()
        row, = self.buys()
        self.assertEqual((row['total'], row['currency'], row['parcels'][0]['expected']), ('1020.00', 'GBP', '2026-06-21'))
        self.assertTrue(carriers.tells('DPD Je pakket 05212345678901 wordt vandaag bezorgd'))
        self.assertFalse(carriers.tells('Je code is 05212345678901'))

    def test_a_reply_that_names_its_mails_another_way_is_read(self):
        mail = {'id': 18, 'account': 'home', 'kind': 'gmail.message', 'at': '2026-06-01T10:00:00+00:00', 'title': 'Order 5551', 'name': 'Brightshop', 'sender': 'Brightshop',
                'site': 'brightshop.example', 'body': 'Order 5551, total EUR 20.00, arrives June 4, 2026', 'file': ''}
        paper = {'role': 'order', 'supplier': 'Brightshop', 'order': '5551', 'total': '20.00', 'currency': 'EUR', 'expected': '2026-06-04'}
        for key in ('18', 'MAIL 18', '#18'):
            read = papers.parse(json.dumps({key: [paper]}), [mail])
            self.assertEqual(read[18][0]['parcels'], [{'expected': '2026-06-04'}], key)
        self.assertIsNone(papers.parse(json.dumps({'MAIL 19': [paper]}), [mail]))

    def test_a_supplier_known_before_needs_no_word(self):
        self.mail('Order 5551 confirmed', 'Order 5551 total €20.00', {'role': 'order', 'supplier': 'Brightshop', 'order': '5551', 'total': '20.00', 'currency': 'EUR'})
        self.read()
        later = self.mail('Iets voor jou', 'Bedrag € 31,00')
        self.mail('Iets voor jou', 'Bedrag € 31,00', sender='New <x@new.example>')
        self.read()
        self.assertIn(f'<<<MAIL {later}\n', self.asked[-1])
        self.assertEqual(self.asked[-1].count('<<<MAIL'), 1)

    def test_the_day_has_a_cap_and_a_failed_mail_is_passed(self):
        for n in range(3):
            self.mail(f'Order 90{n}1', f'Order 90{n}1 total €{n + 5}.00', on=f'2026-06-1{n}')
        self.app.admin_model = lambda prompt: self.asked.append(prompt) or 'Sorry, no.'
        self.read(8)
        self.assertEqual(len(self.asked), papers.TRIES)
        with self.store.connect() as db:
            self.assertFalse(papers.waiting(db))
            papers.state(db, 'calls', f'{NOW[:10]} {papers.CALLS_DAY}')
        self.mail('Order 9099', 'Order 9099 total €8.00')
        self.read(3)
        self.assertEqual(len(self.asked), papers.TRIES)

    def test_it_waits_when_the_plan_is_short(self):
        self.mail('Order 9099', 'Order 9099 total €8.00')
        self.app.background_pause = lambda **_: {'window': 'week'}
        self.read(3)
        self.assertEqual(self.asked, [])

    def test_a_mail_waits_a_day_for_its_file(self):
        event = self.mail('Invoice 7001', 'See the file. Invoice 7001', attachments=[{'name': 'invoice.pdf', 'size': 9, 'mime': 'application/pdf'}])
        self.read(3)
        self.assertEqual(self.asked, [])
        with self.store.connect() as db:
            db.execute("INSERT INTO doc_passages(event_id,seq,head,spot,text,hwords,words) VALUES(?,0,'','{}','Total due 41.00 EUR','','')", (event,))
        self.read(1)
        self.assertIn('Attached file:\nTotal due 41.00 EUR', self.asked[0])

    # --- what belongs together ---------------------------------------------------------------------------------------

    def buy(self, number, total, on, role='order', words='', **more):
        said = {'role': role, 'supplier': 'Brightshop', 'total': total, 'currency': 'EUR', **({'order': number} if number else {}), **more}
        return self.mail(f'Order {number or ""}'.strip(), f'Brightshop order {number or ""} total €{total} {words}', said, on=on)

    def test_two_orders_stay_two(self):
        self.buy('5001', '20.00', '2026-06-01')
        self.buy('5002', '20.00', '2026-06-02')
        self.buy(None, '20.00', '2026-06-03', role='receipt')  # it could be either: not guessed
        self.read()
        self.assertEqual(sorted(r.get('number', '') for r in self.buys()), ['', '5001', '5002'])
        self.assertEqual([r.get('paid') is not None for r in self.buys() if r.get('number')], [False, False])

    def test_two_coffees_without_a_number_stay_two(self):
        self.buy(None, '4.50', '2026-06-01', role='receipt')
        self.buy(None, '4.50', '2026-06-02', role='receipt')
        self.read()
        self.assertEqual(len(self.buys()), 2)

    def test_the_same_amount_in_another_currency_is_another_purchase(self):
        self.buy('5001', '20.00', '2026-06-01')
        self.mail('Payment', 'Brightshop paid $20.00', {'role': 'receipt', 'supplier': 'Brightshop', 'total': '20.00', 'currency': 'USD'}, on='2026-06-01')
        self.read()
        self.assertEqual(len(self.buys()), 2)

    def test_an_invoice_that_comes_last_ties_an_order_and_a_receipt(self):
        self.buy('5001', '20.00', '2026-06-01')
        self.mail('Receipt INV-77', 'Receipt INV-77 paid €21.00', {'role': 'receipt', 'supplier': 'Brightshop', 'invoice': 'INV-77', 'total': '21.00', 'currency': 'EUR'}, on='2026-06-02')
        self.read()
        self.assertEqual(len(self.buys()), 2)
        self.mail('Invoice INV-77', 'Invoice INV-77 for order 5001 €21.00', {'role': 'invoice', 'supplier': 'Brightshop', 'invoice': 'INV-77', 'order': '5001', 'total': '21.00', 'currency': 'EUR'}, on='2026-06-03')
        self.read()
        row, = self.buys()
        self.assertEqual((row['number'], row['paid']['on']), ('5001', '2026-06-02'))

    def test_a_refund_is_its_own_amount(self):
        self.buy('5001', '20.00', '2026-06-01')
        self.mail('Refund', 'Brightshop refunded €8.00 for order 5001', {'role': 'refund', 'supplier': 'Brightshop', 'order': '5001', 'total': '8.00', 'currency': 'EUR'}, on='2026-06-10')
        self.read()
        row, = self.buys()
        self.assertEqual((row['total'], [r['total'] for r in row['refunds']]), ('20.00', ['8.00']))

    def test_an_invoice_is_not_a_payment_and_one_from_nowhere_is_not_confirmed(self):
        self.mail('Invoice 9', 'Invoice 9009 €950.00', {'role': 'invoice', 'supplier': 'Domain Desk', 'invoice': '9009', 'total': '950.00', 'currency': 'EUR'}, sender='Domain Desk <x@domains.example>')
        self.read()
        row, = self.buys()
        self.assertTrue(row['unconfirmed'])
        self.assertNotIn('paid', row)

    def test_a_parcel_over_several_messages_and_languages(self):
        number = 'JJD000390007812345678'
        steps = (('2026-06-10', 'Ihr Paket {} ist unterwegs', 'shipped', {'expected': '2026-06-12'}), ('2026-06-11', 'Votre colis {} est retardé, prévu le 15', 'delayed', {'expected': '2026-06-15'}),
                 ('2026-06-15', '{} waits at Corner Kiosk, code 48-13, until 22 June', 'pickup', {'code': '48-13', 'until': '2026-06-22', 'place': 'Corner Kiosk'}))
        for on, text, state, more in steps:
            self.mail('DHL', text.format(number), {'role': 'parcel', 'parcels': [{'number': number, 'state': state, **more}]}, sender='DHL <noreply@dhl.com>', on=on)
        self.read()
        row, = self.buys()
        self.assertTrue(row['only_parcel'])
        parcel, = row['parcels']
        self.assertEqual((parcel['state'], parcel['expected'], parcel['code'], parcel['until'], parcel['place']), ('pickup', '2026-06-15', '48-13', '2026-06-22', 'Corner Kiosk'))
        self.mail('', f'Paket {number} zugestellt', {'role': 'parcel', 'parcels': [{'number': number, 'state': 'delivered'}]}, sender='DHL', kind='android.notification', on='2026-06-16')
        self.mail('Order 5001 sent', f'Brightshop order 5001 went with DHL {number}', {'role': 'parcel', 'supplier': 'Brightshop', 'order': '5001', 'parcels': [{'number': number, 'state': 'shipped'}]}, on='2026-06-17')
        self.read()
        row, = self.buys()
        self.assertEqual((row['number'], row['parcels'][0]['state']), ('5001', 'delivered'))  # delivered stays
        self.assertNotIn('only_parcel', row)

    def test_billed_to_a_company_is_work(self):
        self.buy('5001', '20.00', '2026-06-01', words='Billed to Acme Ltd', billed='Acme Ltd', company=True)
        self.read()
        self.assertEqual((self.buys()[0]['side'], self.buys()[0]['side_by']), ('work', 'billed'))

    # --- subscriptions and utilities -------------------------------------------------------------------------------------

    def test_two_plans_at_one_company_and_a_price_change(self):
        for on in ('2026-04-05', '2026-05-05', '2026-06-05'):
            for plan, total in (('Cloud Mini', '3.00'), ('Cloud Max', '9.00')):
                self.mail('Your receipt', f'Nimbus {plan} paid €{total}', {'role': 'receipt', 'about': 'subscription', 'supplier': 'Nimbus', 'plan': plan, 'total': total, 'currency': 'EUR'},
                          sender='Nimbus <billing@nimbus.example>', on=on)
        self.mail('New price', 'Nimbus Cloud Max goes to €11.00 on 5 August 2026', {'role': 'notice', 'about': 'subscription', 'supplier': 'Nimbus', 'plan': 'Cloud Max', 'new_price': '11.00', 'currency': 'EUR',
                                                                                    'new_from': '2026-08-05'}, sender='Nimbus <billing@nimbus.example>', on='2026-06-08')
        self.read()
        found = {r['plan']: r for r in self.contracts()}
        self.assertEqual(sorted(found), ['Cloud Max', 'Cloud Mini'])
        big = found['Cloud Max']
        self.assertEqual((big['period'], big['period_by'], big['next'], len(big['charges'])), ('month', 'worked out', {'day': '2026-07-05', 'how': 'worked out'}, 3))
        self.assertEqual((big['yearly']['total'], big['change']['price']), ('108.00', '11.00'))
        self.assertNotIn('change', found['Cloud Mini'])

    def test_a_utility_costs_its_yearly_bill_not_its_advances(self):
        watt = dict(sender='Wattly <facturen@wattly.example>')
        base = {'about': 'utility', 'utility': 'electricity', 'supplier': 'Wattly', 'customer': '771200', 'currency': 'EUR'}
        self.mail('Voorschot', 'Wattly klant 771200 voorschot € 95,00 per maand', {**base, 'role': 'invoice', 'total': '95.00', 'advance': True, 'period': 'month'}, on='2026-05-01', **watt)
        self.mail('Jaarafrekening', 'Wattly klant 771200, EAN 541448820000123456, van 01/05/2025 tot 30/04/2026: 3.150 kWh, totaal € 1.187,20. Lindelaan 4, Gent',
                  {**base, 'role': 'invoice', 'total': '1187.20', 'settlement': True, 'usage': '3150', 'unit': 'kWh', 'usage_from': '2025-05-01', 'usage_to': '2026-04-30', 'meter': '541448820000123456',
                   'address': 'Lindelaan 4, Gent'}, on='2026-05-15', **watt)
        self.read()
        row, = self.contracts()
        self.assertEqual((row['kind'], row['yearly']['total'], row['yearly']['how']), ('utility', '1187.20', 'settlement'))
        self.assertEqual((row['usage'], row['meter'], row['address']), ({'usage': '3150', 'unit': 'kWh', 'usage_from': '2025-05-01', 'usage_to': '2026-04-30'}, '541448820000123456', 'Lindelaan 4, Gent'))
        self.assertEqual((row['price'], row['period']), ('95.00', 'month'))

    def test_a_trial_and_the_last_day_to_cancel(self):
        self.mail('Your trial', 'Your Nimbus trial ends on 28 June 2026. Cancel by 27 June, then €9.00 a month', {'role': 'notice', 'about': 'subscription', 'supplier': 'Nimbus', 'ends': '2026-06-28', 'trial': True,
                  'notice_by': '2026-06-27', 'period': 'month', 'new_price': '9.00', 'currency': 'EUR'}, sender='Nimbus <billing@nimbus.example>', on='2026-06-14')
        self.read()
        row, = self.contracts()
        self.assertEqual((row['ends'], row['trial'], row['notice_by']), ('2026-06-28', True, '2026-06-27'))

    # --- corrections and deletes ---------------------------------------------------------------------------------------

    def correct(self, row_id, kind, said):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            self.assertTrue(rows.correct(db, row_id, kind, said, NOW))
            rows.settle(db, self.app.config['accounts'], NOW[:10])

    def test_a_correction_wins_over_what_comes_later(self):
        self.buy('5001', '20.00', '2026-06-01')
        self.read()
        self.correct(self.buys()[0]['id'], 'set', {'total': '18.00', 'side': 'work'})
        self.mail('Invoice INV-1', 'Invoice INV-1 order 5001 €20.00', {'role': 'invoice', 'supplier': 'Brightshop', 'order': '5001', 'invoice': 'INV-1', 'total': '20.00', 'currency': 'EUR'}, on='2026-06-02')
        self.read()
        row, = self.buys()
        self.assertEqual((row['total'], row['side'], row['side_by'], row['set']), ('18.00', 'work', 'owner', ['side', 'total']))
        self.correct(row['id'], 'not', {})
        self.assertEqual(self.buys(), [])
        self.mail('Refund', 'Refund €5.00 order 5001', {'role': 'refund', 'supplier': 'Brightshop', 'order': '5001', 'total': '5.00', 'currency': 'EUR'}, on='2026-06-12')
        self.read()
        self.assertEqual(self.buys(), [])

    def test_apart_and_together(self):
        one = self.buy('5001', '20.00', '2026-06-01')
        other = self.mail('Paid', 'Brightshop paid €20.00', {'role': 'receipt', 'supplier': 'Brightshop', 'total': '20.00', 'currency': 'EUR'}, on='2026-06-02')
        self.read()
        row, = self.buys()
        self.correct(row['id'], 'apart', {'event': other})
        self.assertEqual(len(self.buys()), 2)
        third = self.buy('5003', '31.00', '2026-06-05')
        self.read()
        self.correct(next(r['id'] for r in self.buys() if r.get('number') == '5001'), 'with', {'event': third})
        self.assertEqual(sorted(len(r['papers']) for r in self.buys()), [1, 2])
        self.assertIn(one, [p['event'] for r in self.buys() for p in r['papers']])

    def test_a_deleted_mail_takes_its_words_along_at_once(self):
        order, paid, invoice, way, there = self.phone()
        self.read()
        self.correct(self.buys()[0]['id'], 'set', {'note': 'for Robin'})
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (invoice,))
            self.assertEqual(db.execute('SELECT count(*) FROM admin_buys').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM admin_papers WHERE event_id=?', (invoice,)).fetchone()[0], 0)
        self.read(1)
        row, = self.buys()
        self.assertEqual((row['number'], row['note']), ('BR-1001', 'for Robin'))
        self.assertNotIn('356938035643809', json.dumps(row))
        self.assertNotIn('warranty', row)
        with self.store.connect() as db:
            db.execute('DELETE FROM events')
            for table in ('admin_papers', 'admin_refs', 'admin_buys', 'admin_uses', 'admin_said', 'admin_queue'):
                self.assertEqual(db.execute(f'SELECT count(*) FROM {table}').fetchone()[0], 0, table)
        self.read(1)
        self.assertEqual(self.buys(), [])

    def test_the_words_are_sealed(self):
        self.phone()
        self.read()
        self.correct(self.buys()[0]['id'], 'set', {'note': 'for Robin'})
        with sqlite3.connect(self.store.path) as db:
            for table in ('admin_papers', 'admin_buys', 'admin_said', 'admin_refs', 'admin_state', 'admin_uses', 'admin_queue'):
                text = json.dumps([list(map(str, r)) for r in db.execute(f'SELECT * FROM {table}')]).casefold()
                for word in ('brightshop', 'br-1001', 'br1001', '704.95', 'telefoon', '1z999aa10123456784', 'robin'):
                    self.assertNotIn(word, text, table)

    # --- questions ----------------------------------------------------------------------------------------------------------

    def find(self, kind, *words, days=None):
        with self.store.connect() as db:
            return find.search(db, {'kind': kind, 'words': list(words)}, lambda events: set(events), days)

    def test_words_find_the_phone_and_open_its_invoice(self):
        order, paid, invoice, way, there = self.phone()
        self.buy('5002', '20.00', '2026-06-02', items=[{'name': 'order', 'is': 'lamp'}])
        self.read()
        found, _ = self.find('purchase', 'phone', 'gsm')
        self.assertEqual([r['row']['number'] for r in found], ['BR-1001'])
        self.assertEqual(find.cites(found[0], {'kind': 'purchase'}), invoice)
        text = find.line(found[0])
        for said in ('2026-06-03 at Brightshop', 'total EUR 704.95', 'paid 2026-06-03', 'warranty until 2028-06-09 (worked out by The Machine)', 'serial number 356938035643809'):
            self.assertIn(said, text)
        self.assertEqual(self.find('purchase', 'bicycle')[0], [])

    def test_sums_keep_currencies_apart_and_count_what_they_miss(self):
        self.buy('5001', '20.10', '2026-06-01')
        self.buy('5002', '30.20', '2026-06-02')
        self.mail('Order 5003', 'Brightshop order 5003 $7.00', {'role': 'order', 'supplier': 'Brightshop', 'order': '5003', 'total': '7.00', 'currency': 'USD'})
        self.mail('Order 5004', 'Brightshop order 5004', {'role': 'order', 'supplier': 'Brightshop', 'order': '5004'})
        self.mail('Refund', 'Refund €5.00 order 5002', {'role': 'refund', 'supplier': 'Brightshop', 'order': '5002', 'total': '5.00', 'currency': 'EUR'}, on='2026-06-12')
        self.buy('4001', '99.00', '2026-02-01')
        self.read()
        found, total = self.find('purchase', days=('2026-06-01', '2026-06-30'))
        self.assertEqual(len(found), 4)
        self.assertEqual(find.sum_line(found, total), '4 together: EUR 50.30 and USD 7.00; refunded: EUR 5.00; 1 without a known amount are not in it')

    def test_a_row_shows_only_when_all_its_messages_may(self):
        order, *_ = self.phone()
        self.read()
        with self.store.connect() as db:
            found, _ = find.search(db, {'kind': 'purchase', 'words': ['phone']}, lambda events: set(events) - {order})
        self.assertEqual(found, [])

    def test_ask_reads_the_rows_only_with_the_flag_and_in_its_area(self):
        order, paid, invoice, way, there = self.phone()
        self.read()
        about = {'accounts': {'home'}, 'question': 'What did my phone cost?', 'bought': {'kind': 'purchase', 'words': ['phone']}, 'keep': lambda found: found}
        lines, entries = app_admin.block(self.app, about, 1600)
        self.assertIn('EUR 704.95', lines[1])
        self.assertEqual((entries[0]['tag'], entries[0]['id']), ('B1', invoice))
        self.assertEqual(app_admin.block(self.app, {**about, 'accounts': {'work'}}, 1600), ([], []))
        self.assertEqual(app_admin.block(self.app, {**about, 'bought': None}, 1600), ([], []))
        self.app.config['admin'] = False
        self.assertEqual(app_admin.block(self.app, about, 1600), ([], []))

    def test_the_first_turn_asks_for_it_only_with_the_flag(self):
        day = dt.date(2026, 6, 20)
        self.assertNotIn('bought', search_ask.plan_prompt('q', day))
        self.assertIn('- bought:', search_ask.plan_prompt('q', day, admin=True))
        self.assertEqual(search_ask.parse_plan('{"question": true, "bought": {"kind": "purchase", "words": ["phone", 3]}}')['bought'], {'kind': 'purchase', 'words': ['phone']})
        self.assertNotIn('bought', search_ask.parse_plan('{"question": true, "bought": {"kind": "everything"}}'))
        cited = search_ask.parse('It was €704.95 [B1].', [], {'B1': {'tag': 'B1', 'type': 'document', 'id': 4}})
        self.assertEqual((cited['answer'], cited['memory']), ('It was €704.95.', [{'type': 'document', 'id': 4}]))


if __name__ == '__main__':
    unittest.main()
