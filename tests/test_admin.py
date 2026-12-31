"""Admin (flag `admin`): what the owner bought and pays for, from papers in their mail (machine/admin, machine/app/admin.py).
Made-up mail in a sealed store and a stand-in model: no model call, no send."""
import datetime as dt
import json
import re
import sqlite3
import tempfile
import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from io import StringIO
from pathlib import Path
from unittest import mock

import cli
import machine.main as machine_main
from machine.admin import carriers, checks, find, lines, papers, rows, sieve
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
        for text, code in (('99 SEK', 'SEK'), ('99 Kč', 'CZK'), ('US$ 9', 'USD'), ('EUR 9', 'EUR'), ('9,00 zł', 'PLN'), ('1200円', 'JPY')):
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
        self.assertEqual(carriers.link('DPD', '0522 5678 9012 34', 'dpd.nl'), 'https://www.dpdgroup.com/nl/mydpd/my-parcels/search?lang=en&parcelNumber=05225678901234')
        self.assertEqual(carriers.link('DPD', '05225678901234', 'shop.example'), '')
        self.assertEqual(carriers.link('UPS', ups, 'ups.com'), '')  # no page of theirs gives a link's form
        self.assertEqual(carriers.link('PostNL', '3SABCD1234567'), '')  # its page asks for the postcode too
        self.assertEqual(carriers.link('', ups), '')


def papers_waiting(store):
    with store.connect() as db:
        return papers.waiting(db)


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
        self.app.admin_fast = lambda: False  # the pace of a key paid per use; test_admin_reading.py has the other
        self.app.first_look_over = lambda db: True
        self.app.background_started = lambda: None
        self.asked, self.says, self.n = [], {}, 0
        self.questions, self.lines, self.no, self.running = [], [], set(), set()
        self.app.admin_model = self.model
        self.app.admin_small = self.small
        clock = mock.patch.object(app_admin, 'now', lambda: NOW)
        clock.start()
        self.addCleanup(clock.stop)

    def small(self, prompt):
        """The stand-in for the first question: all of them, but the ones with a subject in self.no."""
        self.questions.append(prompt)
        lines = re.findall(r'(?m)^(\d+)\. (.*?) \| ', prompt)
        self.lines += [title for _, title in lines]
        return json.dumps({'yes': [int(n) for n, title in lines if title not in self.no], 'running': [int(n) for n, title in lines if title in self.running]})

    def model(self, prompt, *_):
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
        way = self.mail('Je pakket is onderweg', 'Bestelling BR-1001 is verzonden met UPS: 1Z999AA10123456784. Verwacht op 8 juni. Volg het: https://www.ups.com/track?tracknum=1Z999AA10123456784 .',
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
        waits.append(self.mail('Your code', 'Use 482913 to sign in', sender='Bank <no-reply@bank.example>'))  # only asked about
        self.mail('Invoice', 'Invoice 7001 €12', sender='Alex <alex@home.example>', labels=['SENT'])
        self.mail('Invoice', 'Invoice 7001 €12', on='2025-01-02')  # older than thirteen months
        self.mail('', 'See you at 8', sender='Kim', kind='android.notification')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for _ in range(3):
                sieve.collect(db, sieve.look(db, '2025-05-16'), NOW)
            self.assertEqual(sorted(r[0] for r in db.execute('SELECT event_id FROM admin_queue')), waits)

    def test_the_newest_two_months_are_looked_at_and_read_first(self):
        """Ids are not by day after an import: an old mail may have the highest one."""
        order = self.mail('Order 5551', 'Total €20.00', on='2026-06-18')
        parcel = self.mail('Uw pakket', 'Pakket JJD000390007812345678', sender='DHL <info@dhl.com>', on='2026-05-20')
        old = [self.mail('Your parcel', f'Parcel JJD00039000781234567{n}', sender='DHL <info@dhl.com>', on='2026-01-10') for n in range(4)]
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')

            def look():
                sieve.collect(db, sieve.look(db, '2025-05-16', 2, '2026-04-21', ['home', 'work']), NOW)
                return {r[0]: r[1] for r in db.execute('SELECT event_id,sure FROM admin_queue')}
            self.assertEqual(look(), {order: 0, parcel: sieve.NEAR_PARCEL})
            db.execute('UPDATE admin_queue SET sure=? WHERE event_id=?', (sieve.NEAR, order))  # the first question said yes
            for _ in range(5):
                held = look()
            self.assertEqual(held, {order: sieve.NEAR, parcel: sieve.NEAR_PARCEL, **dict.fromkeys(old, sieve.OLD_PARCEL)})
            mails, _ = papers.pending(db, NOW, {})
            self.assertEqual([m['id'] for m in mails][:2], [parcel, order])
            self.assertEqual(papers.state(db, 'near'), 'done')

    def test_an_amount_with_its_currency_in_one_field_and_a_day_alone_count(self):
        self.mail('Order 5551 confirmed', 'Order 5551 total GBP 1,020.00, arrives 21 June', {'role': 'order', 'supplier': 'Brightshop', 'order': '5551', 'total': '1020.00 GBP', 'parcels': [{'expected': '2026-06-21'}]})
        self.read()
        row, = self.buys()
        self.assertEqual((row['total'], row['currency'], row['parcels'][0]['expected']), ('1020.00', 'GBP', '2026-06-21'))
        self.assertTrue(carriers.tells('DPD Je pakket 05212345678901 wordt vandaag bezorgd'))
        self.assertFalse(carriers.tells('Je code is 05212345678901'))

    def test_a_mails_own_link_counts_only_on_the_carriers_site(self):
        ups = '1Z999AA10123456784'
        good = f'https://www.ups.com/track?loc=en_US&tracknum={ups}'
        self.assertEqual(carriers.in_mail(f'Follow it: <{good}>.').get(ups), ('UPS', good))
        for bad in (f'https://ups.com.track-parcel.example/{ups}', f'https://www.ups.com@evil.example/{ups}', f'http://www.ups.com/track?tracknum={ups}',
                    f'https://notups.com/{ups}', f'https://click.shop.example/?to=https://www.ups.com/{ups}', f'https://www.ups.com:8443/{ups}'):
            self.assertIsNone(carriers.in_mail(f'See {bad} now').get(ups), bad)
        self.assertIsNone(carriers.in_mail('https://www.ups.com/track?tracknum=1Z999AA10999999999').get(ups))

    def test_a_shared_sign_is_a_currency_only_when_the_mail_says_so(self):
        for body, model, seller, want in (
                ('Total $24.00', 'USD', '', '$'), ('Total $24.00', '', '', '$'), ('Total $24.00', '$', '', '$'), ('Totalt 499 kr', 'SEK', '', 'kr'),
                ('Total $24.00 (USD)', 'USD', '', 'USD'), ('Total $24.00, tax CAD 2.00', '$', '', 'CAD'), ('Total US$24.00', '$', '', 'USD'), ('Total US$24.00', 'USD', '', 'USD'),
                ('Total $24.00. Birch Ltd, 1 Lake Rd, Toronto, Canada', '$', '1 Lake Rd, Toronto, Canada', 'CAD'),
                ('Totalt 499 kr. Org VAT SE556677889901', 'kr', 'SE556677889901', 'SEK'),
                ('Total $24.00. Ship to Alex Owner, 2 Elm St, Toronto, Canada', '$', '2 Elm St, Toronto, Canada', '$'),  # the owner's own address
                ('Total $24.00', '$', 'Toronto, Canada', '$'),  # not in the mail
                ('Total R$ 24,00', 'BRL', '', 'BRL'), ('Total 24,00 €', '', '', 'EUR'), ('Total £24.00', 'USD', '', None), ('Total 24.00', 'USD', '', None)):
            self.assertEqual(checks.Text(body).currency(model, seller, ('Alex Owner',), own='CAD'), want, (body, model, seller))
        body = 'Total $24.00. Birch Ltd, 1 Lake Rd, Toronto, Canada'
        self.assertEqual(checks.Text(body).currency('$', '1 Lake Rd, Toronto, Canada', ('Alex Owner',), own='EUR'), '$', 'to a customer abroad it is most likely the US one')

    def test_a_currency_written_as_a_name_counts_beside_its_amount(self):
        for body, value, model, want in (
                ('รวมทั้งสิ้น 1,590.00 บาท', '1590.00', 'THB', ('1590.00', 'THB')), ('Total: 1,590 baht', '1590', 'baht', ('1590.00', 'THB')),
                ('المجموع: ١٬٢٥٠٫٠٠ درهم إماراتي', '1250.00', 'درهم إماراتي', ('1250.00', 'AED')), ('Totaal 1.250,00 VAE-dirham', '1250.00', '', ('1250.00', 'AED')),
                ('Платено: 23,47 € (45,90 лв.)', '23.47', '€', ('23.47', 'EUR')), ('Платено: 23,47 € (45,90 лв.)', '45.90', '', ('45.90', 'BGN')), ('Итого 4 990 рублей', '4990', '', None),
                ('Total: 1,250.00 dirham', '1250.00', 'AED', None),  # the Emirates' or Morocco's
                ('Total: 1,590 baht', '1590', 'USD', None), ('Total 1,590. All prices in baht', '1590', 'THB', None),  # not beside it
                ('Fee 20 baht 1590', '1590', '', None), ('Total 1590 baht or 1590 yen', '1590', '', None), ('Order 1590 baht', '1590', '', None),
                ('You bought 1590 real tickets', '1590', 'USD', None), ('Total 12,500 dinar', '12.500', 'KWD', None)):
            self.assertEqual(checks.Text(body).named(value, model, ['1590'] if 'Order' in body else ()), want, (body, value, model))
        self.mail('Order 5551 confirmed', 'Order 5551 total 1,590.00 baht', {'role': 'order', 'supplier': 'Brightshop', 'order': '5551', 'total': '1590.00 baht'})
        self.read()
        self.assertEqual((self.buys()[0]['total'], self.buys()[0]['currency']), ('1590.00', 'THB'))

    def test_an_unclear_dollar_is_never_added_to_usd(self):
        for n, (body, currency) in enumerate((('total USD 10.00', 'USD'), ('total $24.00', 'USD'), ('total $6.00', '$'))):
            shop = 'Brightshop' if n else 'Fairgoods'  # another shop: Brightshop's own USD order would say which dollar it is
            self.mail(f'Order 700{n} confirmed', f'Order 700{n} {body}', {'role': 'order', 'supplier': shop, 'order': f'700{n}', 'total': body.split()[-1].strip('$'), 'currency': currency},
                      sender=f'{shop} <orders@{shop.lower()}.example>')
        self.read()
        with self.store.connect() as db:
            found, total = find.search(db, {'kind': 'purchase', 'words': []}, set)
        self.assertEqual(total['spent'], {'USD': Decimal('10.00'), '$': Decimal('30.00')})
        self.assertIn('USD 10.00 and apart from that "$" 30.00 in messages that do not say which currency', find.sum_line(found, total))

    def test_a_receipt_without_a_total_is_kept(self):
        self.mail('Your receipt 44710093', 'Thank you for your payment on June 2.', {'role': 'receipt', 'supplier': 'Brightshop', 'date': '2026-06-02'})
        self.read()
        row, = self.buys()
        self.assertNotIn('total', row)
        self.assertNotIn('only_parcel', row)
        self.assertTrue(row['paid'])

    def test_the_count_is_numbers_only_and_changes_nothing(self):
        self.mail('Order 5551 confirmed', 'Order 5551 total EUR 20.00')
        self.mail('Lunch?', 'Are you free on Friday?')
        with self.store.connect() as db:
            before = db.total_changes
            self.assertEqual(sieve.count(db, '2025-06-01'), {'since': '2025-06-01', 'messages': 2, 'read': 0, 'ask': 1, 'senders': 1, 'done': 0, 'tokens': [80, 1380], 'most': 3_500_000, 'days': [1, 1]})
            self.assertEqual(db.total_changes, before)
            self.assertEqual(db.execute('SELECT count(*) FROM admin_queue').fetchone()[0], 0)
        out = StringIO()
        with mock.patch.object(cli, 'load_config', return_value=self.app.config), redirect_stdout(out):
            cli.main(['admin', 'count'])
        self.assertIn('Of 2 messages', out.getvalue())
        self.assertNotIn('Brightshop', out.getvalue())
        self.assertEqual(self.asked, [])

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
        self.no = {self.mail('Iets voor jou', 'Bedrag € 31,00', sender='New <x@new.example>')}
        self.read()
        self.assertIn(f'<<<MAIL {later}\n', self.asked[-1])
        self.assertEqual(self.asked[-1].count('<<<MAIL'), 1)

    def test_the_day_has_a_cap_and_a_failed_mail_is_passed(self):
        for n in range(3):
            self.mail(f'Order 90{n}1', f'Order 90{n}1 total €{n + 5}.00', on=f'2026-06-1{n}')
        self.app.admin_model = lambda prompt: self.asked.append(prompt) or 'Sorry, no.'
        self.read(8)
        self.assertEqual(len(self.asked), papers.TRIES // papers.BAD)
        with self.store.connect() as db:
            self.assertFalse(papers.waiting(db))
            papers.state(db, 'calls', f'{NOW[:10]} {papers.HELD_CALLS_DAY}')
        self.mail('Order 9099', 'Order 9099 total €8.00')
        self.read(3)
        self.assertEqual(len(self.asked), papers.TRIES // papers.BAD)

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

    def test_mails_that_wait_for_their_file_hold_nothing_up(self):
        for n in range(40):  # newer than the others, and more than are taken in one go
            self.mail(f'Invoice 70{n:02d}', f'See the file. Invoice 70{n:02d}', on='2026-06-10', attachments=[{'name': 'invoice.pdf', 'size': n + 9, 'mime': 'application/pdf'}])
        for n in range(3):
            self.mail(f'Order 60{n:02d}', f'Order 60{n:02d} total €2{n}.00', on='2026-06-01')
        self.read(1)
        self.assertEqual([f'Order 60{n:02d}' in ' '.join(self.asked) for n in range(3)], [True] * 3)
        self.assertNotIn('Invoice 70', ' '.join(self.asked))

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

    def test_a_refund_said_twice_is_one_and_all_of_it_back_means_nothing_comes(self):
        self.buy('5001', '20.00', '2026-06-01')
        self.mail('Sent', 'Brightshop order 5001 has shipped', {'role': 'parcel', 'supplier': 'Brightshop', 'order': '5001', 'parcels': [{'state': 'shipped'}]}, on='2026-06-02')
        said = {'role': 'refund', 'supplier': 'Brightshop', 'order': '5001', 'currency': 'EUR'}
        for n, title in enumerate(('We got your return', 'Your refund')):
            self.mail(title, 'Brightshop refunds €10.00 for order 5001', {**said, 'total': '10.00'}, on=f'2026-06-1{n}')
        self.read()
        row, = self.buys()
        self.assertEqual([r['total'] for r in row['refunds']], ['10.00'])
        self.assertTrue(lines.coming(row))
        self.mail('Your refund', 'Brightshop refunds the other €10.00, €20.00 in all, for order 5001', {**said, 'total': '20.00'}, on='2026-06-12')
        self.read()
        self.assertEqual(lines.coming(self.buys()[0]), [])

    def test_a_credit_note_is_money_back(self):
        self.buy('5001', '20.00', '2026-06-01')
        self.mail('Credit note 77', 'Credit note 2026-77 for order 5001. Total -8.00 EUR', {'role': 'invoice', 'supplier': 'Brightshop', 'order': '5001', 'invoice': '2026-77', 'total': '-8.00', 'currency': 'EUR'}, on='2026-06-10')
        self.read()
        row, = self.buys()
        self.assertEqual((row['total'], [r['total'] for r in row['refunds']]), ('20.00', ['8.00']))

    def test_an_invoice_is_not_a_payment_and_one_from_nowhere_is_not_confirmed(self):
        self.mail('Invoice 9', 'Invoice 9009 €950.00', {'role': 'invoice', 'supplier': 'Domain Desk', 'invoice': '9009', 'total': '950.00', 'currency': 'EUR'}, sender='Domain Desk <x@domains.example>')
        self.read()
        row, = self.buys()
        self.assertTrue(row['unconfirmed'])
        self.assertNotIn('paid', row)

    def test_an_invoice_from_a_supplier_that_wrote_before_is_no_new_sender(self):
        def invoice(n, on):
            self.mail(f'Invoice {n}', f'Invoice {n} €950.00', {'role': 'invoice', 'supplier': 'Ledger Office', 'invoice': n, 'total': '950.00', 'currency': 'EUR'}, sender='Ledger Office <x@ledger.example>', on=on)
        invoice('9009', '2026-04-03')
        invoice('9010', '2026-04-08')  # as close as a reminder
        self.read()
        self.assertEqual([r.get('unconfirmed') for r in self.buys()], [True, True])
        invoice('9041', '2026-05-03')
        self.read()
        self.assertEqual([r.get('unconfirmed') for r in self.buys()], [None, None, None])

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
        rows.settle(self.store, self.app.config['accounts'], NOW[:10])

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

    # --- what the review of the reader asked for ----------------------------------------------------------------------------

    def state(self, name, value=None):
        with self.store.connect() as db:
            return papers.state(db, name, value)

    def table(self, name):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(f'SELECT * FROM {name}')]

    def test_an_amount_stands_where_money_is_written(self):
        for body, value, refs, want in (
                ('Order 5551\nLamp\nTotal EUR 20.00', '5551', (), None), ('Order 250, total $250.00', '250', ('250',), '250.00'), ('Order 250, total $20.00', '250', ('250',), None),
                ('TOTAL\n45.00\nEUR', '45.00', (), '45.00'), ('Totaal (EUR)   45,00', '45.00', (), '45.00'), ('2 x lamp 9.00 18.00\nAll in EUR', '18.00', (), None),
                ('合計 13,350円(税込)', '13350', (), '13350.00'), ('결제금액 45,900원', '45900', (), '45900.00'), ('Totalt 1 358 kr', '1358', (), '1358.00'), ('€ 25,-', '25', (), '25.00')):
            self.assertEqual(checks.Text(body).money(value, refs), want, (body, value))

    def test_a_dot_before_three_digits_is_read_as_this_mail_writes_numbers(self):
        for body, want in (('3.420 kWh, 1.248,30 €', '3420'), ('3.420 kWh, €1,248.30', '3.42'), ('3.420 kWh', None), ('3.420 kWh from 12.05', None)):
            self.assertEqual(checks.Text(body).number('3.420'), want, body)
            self.assertEqual(checks.Text(body).number('3420'), '3420', body)
        self.assertEqual(checks.Text('Total 1.250 €, deposit 12,50 €').money('1.250'), '1250.00')
        for body, said, want in (('Tổng cộng 680.000 ₫', '680.000', '680000.00'), ('Kaina 59,99 €', '59,99', '59.99'), ('Total 1.250 €', '1.250', '1250.00'), ('Total 12.500 KWD', '12.500', None)):
            self.assertEqual(checks.Text(body).money(papers._apart(said)[0]), want, body)
        for usage in ('3420 kWh', {'value': 3420, 'unit': 'kWh'}):
            self.mail('Afrekening 88123', f'Wattly afrekening 88123 klant 771200: 3.420 kWh, € 95,00 {len(str(usage))}', {'role': 'invoice', 'about': 'utility', 'utility': 'electricity', 'supplier': 'Wattly',
                      'customer': '771200', 'total': '95.00', 'currency': 'EUR', 'usage': usage}, sender='Wattly <f@wattly.example>')
        self.read()
        self.assertEqual({(p['usage'], p['unit']) for p in map(json.loads, (r[-1] for r in self.table('admin_papers')))}, {('3420', 'kWh')})

    def test_a_day_nobody_wrote_counts_only_for_a_parcel(self):
        self.mail('Invoice INV-31', 'Invoice INV-31 from Nimbus EUR 9.00, contract C-77120, taken soon', {'role': 'invoice', 'about': 'subscription', 'contract': 'C-77120', 'supplier': 'Nimbus', 'invoice': 'INV-31', 'total': '9.00', 'currency': 'EUR',
                  'next': '2026-06-05', 'ends': '2026-06-06', 'notice_by': '2026-06-07'}, sender='Nimbus <billing@nimbus.example>')
        self.mail('Order 5001 sent', 'Order 5001 comes tomorrow', {'role': 'parcel', 'supplier': 'Brightshop', 'order': '5001', 'parcels': [{'expected': '2026-06-04'}]})
        self.read()
        row, = self.contracts()
        self.assertEqual(row.keys() & {'next', 'ends', 'notice_by'}, set())
        self.assertEqual(self.buys()[0]['parcels'][0]['expected'], '2026-06-04')

    def test_the_day_of_the_mail_is_said_as_that(self):
        self.buy('5001', '20.00', '2026-06-01', role='receipt')
        self.read()
        found, _ = self.find('purchase')
        self.assertIn('email of 2026-06-01, at Brightshop', find.line(found[0]))
        self.assertIn('paid, email of 2026-06-01', find.line(found[0]))

    def test_personal_and_work_never_meet(self):
        self.mail('Order 5001', 'Brightshop order 5001 total €20.00', {'role': 'order', 'supplier': 'Brightshop', 'order': '5001', 'total': '20.00', 'currency': 'EUR'}, account='work')
        self.mail('Receipt 5001', 'Brightshop paid order 5001 €20.00', {'role': 'receipt', 'supplier': 'Brightshop', 'order': '5001', 'total': '20.00', 'currency': 'EUR'}, account='home')
        self.read()
        self.assertEqual(sorted((r['side'], 'paid' in r) for r in self.buys()), [('personal', True), ('work', False)])

    def test_ask_looks_at_every_message_a_row_rests_on(self):
        with mock.patch.object(papers, 'CALLS_DAY', 99):
            first = self.mail('Receipt 0', 'Nimbus paid €9.00 meter 541448820000123456', {'role': 'receipt', 'about': 'utility', 'supplier': 'Nimbus', 'total': '9.00', 'currency': 'EUR',
                              'meter': '541448820000123456'}, sender='Nimbus <billing@nimbus.example>', on='2025-07-01')
            for n in range(1, 64):
                on = (dt.date(2025, 7, 1) + dt.timedelta(days=5 * n)).isoformat()
                self.mail(f'Receipt {n}', f'Nimbus paid €9.00, no {n}', {'role': 'receipt', 'about': 'utility', 'supplier': 'Nimbus', 'total': '9.00', 'currency': 'EUR'}, sender='Nimbus <billing@nimbus.example>', on=on)
            self.read(14)
        row, = self.contracts()
        self.assertNotIn(first, [p['event'] for p in row['papers']])
        self.assertEqual(row['meter'], '541448820000123456')
        with self.store.connect() as db:
            self.assertEqual(find.search(db, {'kind': 'utility', 'words': []}, lambda events: set(events) - {first})[0], [])
            self.assertEqual(len(find.search(db, {'kind': 'utility', 'words': []}, set)[0]), 1)

    def test_a_receipt_proves_a_payment_only_from_the_shop_or_a_payment_service(self):
        paid = {'role': 'receipt', 'supplier': 'Brightshop', 'order': '5001', 'total': '20.00', 'currency': 'EUR'}
        self.buy('5001', '20.00', '2026-06-01')
        self.mail('Receipt 5001', 'Brightshop order 5001 paid €20.00', paid, sender='Brightshop <pay@bright-shop.example>', on='2026-06-02')
        self.read()
        row, = self.buys()
        self.assertNotIn('paid', row)
        self.mail('Receipt 5001', 'Brightshop order 5001 paid €20.00.', paid, sender='Brightshop <pay@stripe.com>', on='2026-06-03')
        self.read()
        self.assertEqual(self.buys()[0]['paid']['on'], '2026-06-03')

    def test_meters_and_invoice_numbers_stay_apart(self):
        watt = {'about': 'utility', 'utility': 'electricity', 'supplier': 'Wattly', 'customer': '771200', 'currency': 'EUR', 'role': 'invoice', 'total': '95.00'}
        for n, meter in enumerate(('541448820000123456', '541448820000999999')):
            self.mail(f'Factuur 881{n}', f'Wattly klant 771200 factuur 881{n} meter {meter} € 95,00', {**watt, 'meter': meter, 'invoice': f'881{n}'}, sender='Wattly <f@wattly.example>')
        self.mail('Invoice INV-71', 'Nimbus Max invoice INV-71 €9.00', {'role': 'invoice', 'about': 'subscription', 'supplier': 'Nimbus', 'invoice': 'INV-71', 'total': '9.00', 'currency': 'EUR'}, sender='N <b@nimbus.example>', on='2026-05-03')
        self.mail('Receipt INV-72', 'Nimbus Max paid INV-72 €9.00', {'role': 'receipt', 'about': 'subscription', 'supplier': 'Nimbus', 'invoice': 'INV-72', 'total': '9.00', 'currency': 'EUR'}, sender='N <b@nimbus.example>')
        self.buy(None, '20.00', '2026-06-01', role='invoice', invoice='INV-1', words='INV-1')
        self.buy(None, '20.00', '2026-06-02', role='receipt', invoice='INV-2', words='INV-2')
        self.read()
        self.assertEqual(sorted(r['meter'] for r in self.contracts() if r['kind'] == 'utility'), ['541448820000123456', '541448820000999999'])
        self.assertEqual([len(r['charges']) for r in self.contracts() if r['kind'] == 'subscription'], [2])
        self.assertEqual(len(self.buys()), 2)

    def test_put_together_stays_together_when_one_side_gets_mail(self):
        self.buy('5001', '20.00', '2026-06-01')
        other = self.mail('Order 77001', 'Otherplace order 77001 €8.00', {'role': 'order', 'supplier': 'Otherplace', 'order': '77001', 'total': '8.00', 'currency': 'EUR'}, sender='O <o@otherplace.example>')
        self.read()
        self.correct(next(r['id'] for r in self.buys() if r['number'] == '5001'), 'with', {'event': other})
        self.assertEqual(len(self.buys()), 1)
        for sender, number, who in ((SHOP, '5001', 'Brightshop'), ('O <o@otherplace.example>', '77001', 'Otherplace')):
            self.mail(f'Order {number} sent', f'{who} order {number} is on its way', {'role': 'parcel', 'supplier': who, 'order': number, 'parcels': [{'state': 'shipped'}]}, sender=sender, on='2026-06-05')
            self.read(2)
            self.assertEqual(len(self.buys()), 1, who)

    def test_a_copy_is_passed_only_after_the_first_was_read(self):
        said = {'role': 'invoice', 'supplier': 'Brightshop', 'invoice': 'INV-1', 'total': '20.00', 'currency': 'EUR'}
        body = 'Brightshop invoice INV-1 €20.00'
        file = lambda size: {'attachments': [{'name': 'invoice.png', 'size': size, 'mime': 'image/png'}]}  # noqa: E731
        one = self.mail('Invoice', body, said, **file(9), **{'message-id': '<a@x>'})
        self.mail('Invoice', body, said, **file(9), **{'message-id': '<a@x>'})
        other = self.mail('Invoice', body, said, **file(12), **{'message-id': '<b@x>'})
        self.app.admin_model = lambda prompt: self.asked.append(prompt) or 'no'
        self.read(1)
        self.assertEqual(self.asked[0].count('<<<MAIL'), 2)  # the copy waits, the other file is another invoice
        self.assertFalse(any(r[5] for r in self.table('admin_queue')))
        self.app.admin_model = self.model
        self.read(3)
        copies = [r for r in self.table('admin_queue') if r[5]]
        self.assertEqual(len(copies), 1)
        read = {r[1] for r in self.table('admin_papers')}
        self.assertEqual(len(read), 2)
        self.assertIn(other, read)
        first = copies[0][5]
        self.assertIn(first, read)
        with self.store.connect() as db:  # the one that was read goes: its copy is read after all
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (first,))
        self.read(2)
        self.assertIn(copies[0][0], {r[1] for r in self.table('admin_papers')})
        self.assertIn(one, {first, copies[0][0]})

    def test_the_total_is_a_hard_stop_by_the_providers_own_count(self):
        def answer(prompt, usage=None, small=False):
            if usage is not None:
                usage.append({'input': 1000, 'cached': 200, 'output': 300})
            return self.model(prompt)
        self.app.admin_ask = answer
        real = sieve.seen
        known = mock.patch.object(sieve, 'seen', lambda *a: {**real(*a), 'way': 'read'})  # no first question here
        known.start()
        self.addCleanup(known.stop)
        passed = mock.patch.object(sieve, 'stop')  # what is left is passed then: not here
        passed.start()
        self.addCleanup(passed.stop)
        for n in range(3):
            self.mail(f'Order 90{n}1', f'Order 90{n}1 total €{n + 5}.00', on=f'2026-06-1{n}')
        with mock.patch.object(papers, 'MAILS', 1), mock.patch.object(papers.pending, '__defaults__', (1, ())):
            self.read(1)
            self.assertEqual(self.state('all'), '1 1500')
            with mock.patch.object(papers, 'TOKENS_ALL', 1500 + papers.ANSWER):  # not enough for the next one
                self.read(3)
                self.assertEqual(len(self.asked), 1)
            with mock.patch.object(papers, 'CALLS_ALL', 1):
                self.read(3)
                self.assertEqual(len(self.asked), 1)
            self.read(1)
        self.assertEqual(self.state('all'), '2 3000')

    def test_a_try_is_written_down_before_it_goes(self):
        self.mail('Order 9001', 'Order 9001 total €5.00')
        seen = []

        def crash(prompt, usage=None, small=False):
            seen.append((self.table('admin_queue')[0][3], self.state('asks'), self.state('all').split()[0]))
            raise SystemExit
        self.app.admin_ask = crash
        with self.assertRaises(SystemExit):
            self.app.admin_at = -10 ** 9
            with mock.patch.object(app_admin.threading, 'Thread', lambda target, **_: mock.Mock(start=target)):
                self.app.admin_step()
        self.assertEqual(seen, [(1, f'{NOW[:10]} 1', '1')])

    def test_no_answer_rests_and_stays_counted(self):
        from machine.help import chat as help_chat
        self.mail('Order 9001', 'Order 9001 total €5.00')
        self.app.admin_model = lambda prompt: self.asked.append(prompt) or (_ for _ in ()).throw(help_chat.Unavailable('no'))
        self.read(4)
        self.assertEqual((len(self.asked), self.state('calls'), self.table('admin_queue')[0][3]), (1, f'{NOW[:10]} 1', 1))

    def test_a_clock_that_goes_back_gives_nothing_new(self):
        with self.store.connect() as db:
            papers.state(db, 'calls', f'2026-08-01 {papers.HELD_CALLS_DAY}')
            self.assertFalse(papers.room(db, NOW))
            papers.new_day(db, NOW[:10])
            self.assertFalse(papers.room(db, NOW))
            self.assertTrue(papers.room(db, '2026-06-21T09:00:00+00:00'))  # and tomorrow has its own again

    def test_turned_off_while_it_reads_keeps_nothing(self):
        self.mail('Order 9001', 'Order 9001 total €5.00', {'role': 'order', 'supplier': 'Brightshop', 'order': '9001'})
        self.app.admin_model = lambda prompt: self.app.config.update(admin=False) or self.model(prompt)
        self.read(1)
        self.assertEqual((len(self.asked), self.table('admin_papers')), (1, []))
        self.app.admin_read()
        self.assertEqual(len(self.asked), 1)

    def test_what_was_paid_counts_canceled_ones_and_says_when_it_is_not_all(self):
        for month in (2, 3, 4):
            self.mail('Receipt', f'Nimbus paid €9.00 in month {month}, 4471', {'role': 'receipt', 'about': 'subscription', 'supplier': 'Nimbus', 'total': '9.00', 'currency': 'EUR', 'period': 'month'},
                      sender='N <b@nimbus.example>', on=f'2026-0{month}-05')
        self.read()  # the supplier is known from here on
        self.mail('Your subscription is canceled', 'Sorry to see you go', {'role': 'canceled', 'about': 'subscription', 'supplier': 'Nimbus'}, sender='Nimbus <b@nimbus.example>', on='2026-04-20')
        self.read()
        self.assertTrue(self.contracts()[0]['canceled'])
        year = ('2026-01-01', '2026-12-31')
        self.assertEqual(find.sum_line(*self.find('subscription', days=year)), 'paid in that time: EUR 27.00')
        with mock.patch.object(rows, 'CHARGES', 2):
            self.mail('Canceled 4471', 'Nimbus canceled it, 4471', {'role': 'canceled', 'about': 'subscription', 'supplier': 'Nimbus', 'plan': 'Nimbus'}, sender='N <b@nimbus.example>', on='2026-04-21')
            self.read()
        self.assertEqual(find.sum_line(*self.find('subscription', days=year)), 'paid in that time: at least EUR 18.00')
        self.buy('5001', '20.00', '2026-06-01')
        self.buy('5002', '20.00', '2026-06-02')
        self.read()
        with mock.patch.object(find, 'READ', 1):
            self.assertIn('at least', find.sum_line(*self.find('purchase')))

    def test_working_out_writes_only_what_changed_and_never_over_a_change(self):
        self.buy('5001', '20.00', '2026-06-01')
        self.buy('5002', '30.00', '2026-06-02')
        self.read()
        writes, real = [], rows._write
        with mock.patch.object(rows, '_write', lambda db, r: writes.append(r['row']['number']) or real(db, r)):
            self.buy('5002', '30.00', '2026-06-03', role='receipt')
            self.read(1)
            self.assertEqual(writes, ['5002'])
            self.state('again:' + self.table('admin_refs')[0][0], '1')
            with mock.patch.object(rows, '_differences', lambda db, *a: self.state('change', '999') and ([], [])):
                self.assertEqual(rows.settle(self.store, self.app.config['accounts'], NOW[:10]), 0)
        self.assertEqual(len(self.buys()), 2)

    def test_leaving_a_work_fleet_takes_the_purchases_along(self):
        from machine import work_removal
        side = {'id': 'side', 'service': 'gmail', 'email': 'alex@side.example', 'boundary': WORK['boundary']}
        self.app.config['accounts'].append(side)
        said = {'supplier': 'Brightshop', 'order': '5001', 'total': '20.00', 'currency': 'EUR'}
        self.mail('Order 5001', 'Brightshop order 5001 €20.00', {'role': 'order', **said}, account='work')
        kept = self.mail('Receipt 5001', 'Brightshop order 5001 paid €20.00', {'role': 'receipt', **said}, account='side')
        self.buy('5002', '30.00', '2026-06-02')
        self.read()
        self.assertEqual(len(self.buys()), 2)
        with mock.patch.object(work_removal, '_store', return_value=self.store):
            work_removal.purge(self.app.config, ['work'], self.store)
        self.assertEqual([r['number'] for r in self.buys()], ['5002'])
        self.assertEqual({r[1] for r in self.table('admin_papers')} & {kept}, {kept})
        rows.settle(self.store, self.app.config['accounts'], NOW[:10])
        self.assertEqual([[p['event'] for p in r['papers']] for r in self.buys() if r['number'] == '5001'], [[kept]])
        refs = {r[1] for r in self.table('admin_refs')}
        self.assertEqual(refs, {r[0] for r in self.table('admin_papers')})

    def test_an_export_carries_the_papers_and_another_machine_finds_them(self):
        from machine import message_seal
        from machine.store import seal_all
        self.phone()
        self.read()
        self.correct(self.buys()[0]['id'], 'set', {'note': 'for Robin'})
        before = {r[0] for r in self.table('admin_refs')}
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            seal_all.unprotect(db)
            self.assertEqual(db.execute('SELECT count(*) FROM admin_buys').fetchone()[0], 0)
            own = db.sealer
            message_seal.attach(db, message_seal.Sealer(b'9' * 32))  # the other Machine's own key
            seal_all.protect(db)
            self.assertFalse(before & {r[0] for r in db.execute('SELECT ref_key FROM admin_refs')})
            seal_all.unprotect(db)  # and back, for this store to open it
            message_seal.attach(db, own)
            seal_all.protect(db)
        while rows.settle(self.store, self.app.config['accounts'], NOW[:10]):
            pass
        self.assertEqual({r[0] for r in self.table('admin_refs')}, before)
        found, _ = self.find('purchase', 'phone')
        self.assertEqual([(r['row']['number'], r['row']['note']) for r in found], [('BR-1001', 'for Robin')])

    # --- which mail ---------------------------------------------------------------------------------------------------------

    def judged(self, title, body, sender=SHOP, **meta):
        event = self.mail(title, body, sender=sender, **meta)
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM events WHERE id=?', (event,)).fetchone()
            return sieve.judge(db, row, set())

    def test_no_language_is_needed_to_be_asked_about(self):
        for title, body in (('Tellimus 77104', 'Kokku 19,90 €'), ('Pöntun 88417 staðfest', 'Samtals 20.100 kr.'), ('Возстановена сума', '42,50 € на 20.05.2026'), ('Garantija', 'Sērijas numurs AQW7-0038842'),
                            ('ご注文ありがとうございます', '合計 13,350円'), ('الطلب', 'رقم 5520191')):
            self.assertEqual(self.judged(title, body), 'ask', title)
        self.assertEqual(self.judged('Dein Vertrag', 'Schön, dass du da bist.', auto_submitted=True), 'ask')  # no amount, no number
        self.assertEqual(self.judged('Garantie', 'Siehe Anhang', attachments=[{'name': 'garantie.pdf', 'mime': 'application/pdf', 'size': 9}]), 'ask')

    def test_a_long_mail_shows_its_later_lines_with_an_amount(self):
        body = 'Welkom\n' * 600 + 'Totaal 1.234,56 €\n' + 'Groeten\n' * 50 + 'Bestelnummer 5520191\nTot ziens\n'
        shown = papers.shown(body)
        self.assertIn('Totaal 1.234,56 €', shown)
        self.assertIn('Bestelnummer 5520191', shown)
        self.assertNotIn('Tot ziens', shown)

    def test_what_is_surely_none_is_never_asked_about(self):
        self.assertIsNone(self.judged('Team lunch', 'See you on 12.05.2026 at 12:30 in room 204'))
        self.assertIsNone(self.judged('Sale', '-25%, now €19.90', labels=['INBOX', 'CATEGORY_PROMOTIONS']))
        self.assertEqual(self.judged('Order 88417', 'Total €19.90', labels=['INBOX', 'CATEGORY_PROMOTIONS']), 'ask')  # Gmail sorts some shops there
        self.assertIsNone(self.judged('Re: numbers', 'It was 5520191', sender='Robin <robin@gmail.com>'))
        self.assertIsNone(self.judged('Dinner', 'It was €19.90 each', sender='Robin <robin@gmail.com>'))
        self.assertEqual(self.judged('Invoice 88417', 'It comes to €190.00', sender='Robin <robin@gmail.com>'), 'ask')
        scan = {'attachments': [{'name': 'factuur.pdf', 'mime': 'application/pdf', 'size': 9}]}
        self.assertIsNone(self.judged('The photos', 'See the file', sender='Robin <robin@gmail.com>', **scan))
        with mock.patch.object(papers, '_files', lambda *_: 'Totaal € 190,00'):
            self.assertEqual(self.judged('Factuur', 'Zie bijlage', sender='Robin <robin@gmail.com>', **scan), 'ask')
        self.assertIsNone(self.judged('Order 88417', 'Total €19.90', labels=['SENT']))

    def test_the_first_question_lets_a_yes_through_and_leaves_a_no(self):
        yes, no = self.mail('Order 5551', 'Total €20.00'), self.mail('An offer 88417', 'Only €19.90 ' * 40)
        self.no = {'An offer 88417'}
        self.read(2)
        self.assertEqual((len(self.questions), len(self.asked)), (1, 1))
        self.assertEqual(self.questions[0].count('<<<FROM'), 1)  # one sender, two of its subjects
        self.assertIn(f'<<<MAIL {yes}\n', self.asked[0])
        self.assertNotIn(f'<<<MAIL {no}\n', self.asked[0])
        self.assertLess(max(map(len, self.questions[0].split('<<<FROM')[1].splitlines())), 400)
        self.assertEqual((self.state('asks'), self.state('calls'), self.state('all').split()[0]), (f'{NOW[:10]} 1', f'{NOW[:10]} 1', '2'))

    def test_a_question_nobody_answers_leaves_nothing_out(self):
        self.mail('Order 5551', 'Total €20.00')
        self.app.admin_small = lambda prompt: self.questions.append(prompt) or 'Sure!'
        self.read(4)
        self.assertEqual((len(self.questions), len(self.asked)), (2, 1))

    def test_the_first_question_has_a_day_cap_of_its_own(self):
        for title in ('Order', 'Invoice', 'Receipt', 'Refund'):
            self.mail(f'{title} 5551', 'Total €20.00')
        with mock.patch.object(sieve, 'ASK_LINES', 1), mock.patch.object(sieve.unsure, '__defaults__', (1, 1)), mock.patch.object(papers, 'HELD_CALLS_DAY', 2):
            self.read(6)
        self.assertEqual(len(self.questions), 2)

    def test_a_subject_is_asked_about_once_and_its_answer_holds(self):
        kept = [self.mail(f'Order {n}', f'Total €{n}.00') for n in (5551, 6212, 7733)]
        self.mail('An offer 88417', 'Only €19.90')
        self.no = {'An offer 88417'}
        self.read(2)
        kept.append(self.mail('Order 9001', 'Total €9.00', on='2026-06-19'))
        left = self.mail('An offer 90210', 'Only €21.90', on='2026-06-19')
        self.read(3)
        self.assertEqual(len(self.lines), 2)
        read = ''.join(self.asked)
        self.assertEqual([f'<<<MAIL {n}\n' in read for n in (*kept, left)], [True] * 4 + [False])

    def test_a_sender_that_never_sells_is_done(self):
        words = 'one two three four five six seven eight nine ten eleven twelve'.split()
        self.no = {f'All about {w}' for w in words} | {f'Issue 77{n}10 about {w}' for n, w in enumerate(words)}
        for w in words:
            self.mail(f'All about {w}', 'Tickets €12.00', sender='News <news@letter.example>', list_unsubscribe='<https://letter.example>')
        self.read(6)
        self.assertEqual(len(self.lines), sieve.LINES)
        self.assertFalse(papers_waiting(self.store))
        bill = self.mail('Your invoice 99120', 'Total €12.00', sender='News <news@letter.example>', on='2026-06-19')  # the first time it bills
        self.mail('All about winter', 'Nothing here', sender='News <news@letter.example>', list_unsubscribe='<https://letter.example>', on='2026-06-19')
        self.read(3)
        self.assertEqual(self.lines[sieve.LINES:], ['Your invoice 99120'])
        self.assertIn(f'<<<MAIL {bill}\n', self.asked[-1])

    def test_new_mail_of_a_known_seller_goes_straight_to_the_reader(self):
        self.mail('Order 5551', 'Total €20.00')
        self.read(2)
        later = self.mail('Payment for 5551', 'Paid €20.00, order 5551', on='2026-06-21')
        canceled = self.mail('Sorry to see you go', 'It stops at the end of the month.', on='2026-06-21', auto_submitted=True)
        self.read(3)
        self.assertEqual(self.lines, ['Order 5551', 'Sorry to see you go'])
        self.assertTrue(all(any(f'<<<MAIL {n}\n' in x for x in self.asked) for n in (later, canceled)))

    def test_what_runs_is_read_before_older_purchases(self):
        old = self.mail('Order 5551', 'Total €20.00', on='2026-03-20')
        runs = self.mail('Your plan 88417 renews', 'Total €9.00', on='2025-09-01', sender='Nimbus <billing@nimbus.example>')
        new = self.mail('Order 6212', 'Total €30.00', on='2026-06-10', sender='Fair <orders@fair.example>')
        self.running = {'Your plan 88417 renews'}
        with mock.patch.object(papers.pending, '__defaults__', (1, ())):
            self.read(5)
        self.assertEqual([int(x.split('<<<MAIL ')[1].split()[0]) for x in self.asked], [new, runs, old])

    def test_what_was_asked_and_read_before_senders_is_not_asked_again(self):
        read, left, waits = self.mail('Order 5551', 'Total €20.00'), self.mail('An offer 88417', 'Only €19.90'), self.mail('Order 6212', 'Total €21.00')
        lunch = self.mail('Dinner', 'It was €19.90 each', sender='Robin <robin@gmail.com>')
        with self.store.connect() as db:  # as version 30 left it
            db.executemany("INSERT INTO admin_queue(event_id,occurred_at,since,sure,done_at) VALUES(?,'2026-06-03T10:00:00+00:00',?,?,?)",
                           [(read, NOW, 1, NOW), (left, NOW, 0, NOW), (waits, NOW, 0, None), (lunch, NOW, 0, None)])
            top = db.execute('SELECT max(id) FROM events').fetchone()[0] + 1
            papers.state(db, 'top', top), papers.state(db, 'bottom', '1'), papers.state(db, 'near', 'done')
        self.mail('An offer 90210', 'Only €21.90', on='2026-06-19')
        self.read(3)
        self.assertEqual(self.lines, [])  # both subjects were answered
        self.assertEqual([x.count('<<<MAIL ') for x in self.asked], [1])
        self.assertIn(f'<<<MAIL {waits}\n', self.asked[0])
        self.assertFalse(papers_waiting(self.store))

    def test_the_held_mail_has_its_tokens_a_day_and_new_mail_goes_on_after_the_total(self):
        for n in range(3):
            self.mail(f'Order 555{n}', f'Total €2{n}.00', on='2026-03-20')
        with mock.patch.object(papers, 'HELD_TOKENS_DAY', 10):
            self.read(3)
        self.assertEqual((self.questions, self.asked), ([], []))
        with mock.patch.object(papers, 'TOKENS_ALL', 10):
            self.step()
            self.assertFalse(papers_waiting(self.store))  # the held mail is passed
            new = self.mail('Order 9001', 'Total €9.00', on='2026-06-21')
            self.read(3)
        self.assertEqual(len(self.asked), 1)
        self.assertIn(f'<<<MAIL {new}\n', self.asked[0])

    def test_a_rest_of_the_total_too_small_for_a_call_holds_nothing_up(self):
        real = sieve.seen
        known = mock.patch.object(sieve, 'seen', lambda *a: {**real(*a), 'way': 'read'})  # no first question here
        known.start()
        self.addCleanup(known.stop)
        for n in range(3):
            self.mail(f'Order 555{n}', f'Total €2{n}.00 ' + 'я' * 2500, on='2026-03-20')
        with mock.patch.object(papers, 'TOKENS_ALL', 2 * papers.ANSWER + 10):  # room for one, by the least a call takes
            self.read(4)
            self.assertFalse(papers_waiting(self.store))
            new = self.mail('Order 9001', 'Total €9.00', on='2026-06-21')
            self.read(3)
        self.assertIn(f'<<<MAIL {new}\n', self.asked[-1])

    # --- Shop ---------------------------------------------------------------------------------------------------------------

    def shop_says(self, *orders, days=1):
        """A day's look at Shop with these orders; how many calls it made."""
        from connectors import shop
        self.app.config['shop_signin'] = True
        if not any(a['id'] == 'shop' for a in self.app.config['accounts']):
            self.app.config['accounts'] = [*self.app.config['accounts'], {'id': 'shop', 'service': 'shop', 'boundary': 'personal:me'}]
        with mock.patch.object(shop, 'read_grant', return_value={'access_token': 'made-up'}), \
                mock.patch.object(shop.Client, 'call', return_value={'orders': list(orders)}) as call, \
                mock.patch.object(app_admin.threading, 'Thread', lambda target, args=(), **_: mock.Mock(start=lambda: target(*args), is_alive=lambda: False)):
            for _ in range(days):
                self.app.admin_at = -10 ** 9
                self.app.admin_step()
        self.shop_calls = call.call_args_list
        return call.call_count

    def shop_order(self, *events, label='#5001', says=None, **more):
        return {'id': 'made-up-1', 'label': label, 'placed_at': '2026-06-10T09:00:00-04:00', 'currency': 'EUR', 'status': 'open',
                'seller': {'name': 'Brightshop', 'domain': 'brightshop.myshopify.com', 'url': 'https://brightshop.example'},
                'line_items': [{'id': 'l1', 'item': {'title': 'Lamp', 'price': 2000}, 'quantity': {'original': 1, 'total': 1}}],
                'fulfillment': {'expectations': [{'id': 'x', 'method_type': 'shipping', 'fulfillable_on': '2026-06-12T00:00:00Z', 'description': says,
                                                  'destination': {'first_name': 'Jane', 'street_address': '123 Main Street', 'postal_code': '11201'}}],
                                'events': [{'id': f'e{n}', 'occurred_at': at, 'type': kind, 'status': status, 'tracking_number': number, 'carrier': 'UPS',
                                            'tracking_url': 'https://track.example/private'} for n, (at, kind, status, number) in enumerate(events)]}, **more}

    def test_shop_says_where_a_parcel_is_and_the_later_word_wins(self):
        self.buy('5001', '20.00', '2026-06-10')
        self.read()
        track = '1Z999AA10123456784'
        self.assertEqual(self.shop_says(self.shop_order(('2026-06-11T08:00:00-04:00', 'shipped', 'LABEL_PRINTED', track), says='Arrives in 2-3 business days'), days=3), 1)  # once a day
        self.assertEqual(self.shop_calls[0].args[1]['orders']['filters']['date']['from'], '2026-06-10')
        row, = self.buys()
        self.assertNotIn('state', row['parcels'][0])  # a label is no parcel on its way
        self.assertNotIn('expected', row['parcels'][0])
        self.assertIn('the shop says: "Arrives in 2-3 business days"', find.line(self.find('purchase')[0][0]))
        self.state('shop', '')
        self.shop_says(self.shop_order(('2026-06-12T08:00:00-04:00', 'in_transit', 'OUT_FOR_DELIVERY', track)))
        row, = self.buys()
        self.assertEqual((row['parcels'][0]['state'], row['parcels'][0]['number'], row['parcels'][0]['carrier'], row['total']), ('out', track, 'UPS', '20.00'))
        self.mail(f'Parcel {track}', f'Delayed: {track}', {'role': 'parcel', 'parcels': [{'number': track, 'state': 'delayed'}]}, sender='UPS <info@ups.com>', on='2026-06-13')
        self.read()
        self.assertEqual(self.buys()[0]['parcels'][0]['state'], 'delayed')
        self.state('shop', '')
        self.shop_says(self.shop_order(('2026-06-12T08:00:00-04:00', 'in_transit', 'OUT_FOR_DELIVERY', track)))
        self.assertEqual(self.buys()[0]['parcels'][0]['state'], 'delayed')  # an older word of Shop's
        self.state('shop', '')
        self.shop_says(self.shop_order(('2026-06-14T23:30:00-04:00', 'delivered', 'delivered', track)))
        self.assertEqual((len(self.buys()), self.buys()[0]['parcels'][0]['state']), (1, 'delivered'))
        self.state('shop', '')
        self.assertEqual(self.shop_says(), 0)  # nothing on its way: Shop isn't asked
        with self.store.connect() as db:
            held = json.dumps([[str(v) for v in r] for t in ('admin_papers', 'admin_buys', 'events') for r in db.execute(f'SELECT * FROM {t}')])
        for private in ('Main Street', 'Jane', '11201', 'track.example'):
            self.assertNotIn(private, held)

    def test_shop_and_mail_meet_by_tracking_number_when_the_order_is_written_another_way(self):
        self.mail('Order BR-77', 'Brightshop order BR-77 €20.00 is sent with 1Z999AA10123456784', {'role': 'order', 'supplier': 'Brightshop', 'order': 'BR-77', 'total': '20.00', 'currency': 'EUR',
                  'parcels': [{'number': '1Z999AA10123456784', 'state': 'shipped'}]}, on='2026-06-10')
        self.read()
        self.shop_says(self.shop_order(('2026-06-12T08:00:00-04:00', 'delivered', None, '1Z999AA10123456784')))
        self.assertEqual([(r['number'], r['parcels'][0]['state']) for r in self.buys()], [('BR-77', 'delivered')])

    def test_an_order_shop_alone_knows_without_a_price(self):
        self.buy('7001', '9.00', '2026-06-09')
        self.read()
        order = self.shop_order(('2026-06-12T08:00:00-04:00', 'shipped', None, '1Z999AA10123456784'), label='#9009', currency='XXX')
        del order['line_items'][0]['item']['price']
        self.shop_says(order)
        row = next(r for r in self.buys() if r['number'] == '9009')
        self.assertEqual((row['bought_on'], row['side'], row['parcels'][0]['state'], 'total' in row, 'bought_by' in row), ('2026-06-10', 'personal', 'shipped', False, False))

    def test_shop_is_left_alone_without_the_flag(self):
        self.buy('5001', '20.00', '2026-06-10')
        self.read()
        self.app.config['admin'] = False
        self.assertEqual(self.shop_says(self.shop_order()), 0)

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
        self.assertEqual(find.sum_line(found, total), '4 together: EUR 50.30 and apart from that "$" 7.00 in messages that do not say which currency "$" is; '
                         'refunded: EUR 5.00; 1 without a known amount are not in it')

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
