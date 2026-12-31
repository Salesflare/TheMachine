"""Amounts on the Admin page (flag `admin`): one in a file another mail holds, one of nothing, one without a currency, one nobody can read, and what a
company bills in a year (machine/admin/papers.py, checks.py, late_files.py, lines.py, bills.py). Made-up mail only."""
import json
import unittest
import unittest.mock

import test_admin
import test_admin_names
import test_admin_payers
from machine.admin import bills, checks, late_files, papers, rows

on = test_admin_payers.on
SHOP = 'Lampenhuis <winkel@lampenhuis.example>'


class Read(unittest.TestCase):
    """What the reader's answer may say, held against the mail."""

    def paper(self, body, file='', sender=SHOP, **said):
        m = {'id': 1, 'account': 'home', 'kind': 'gmail.message', 'at': '2026-06-03T10:00:00+00:00', 'title': 'Factuur', 'name': '', 'copies': [], 'sender': sender,
             'site': 'lampenhuis.example', 'body': body, 'file': file}
        words = checks.Text(m['title'], body, file, sender)
        return papers.checked({'role': 'invoice', 'about': 'purchase', 'supplier': 'Lampenhuis', **said}, m, words, 'Alex Owner') or {}

    def test_nothing_is_an_amount_and_nothing_left_to_pay_is_not(self):
        self.assertEqual(self.paper('Factuur 88121 Totaal € 0,00', invoice='88121', total='0.00', currency='EUR').get('total'), '0.00')
        self.assertIsNone(self.paper('Factuur 88121 Totaal € 49,00\nNog te betalen € 0,00', invoice='88121', total='0.00', currency='EUR').get('total'))

    def test_an_amount_copied_as_the_mail_writes_it(self):
        self.assertEqual(self.paper('Factuur 88121 Totaal 1.120,00 €', invoice='88121', total='1.120,00', currency='EUR').get('total'), '1120.00')
        self.assertIsNone(self.paper('Factuur 88121 Totaal 1.120,00 €', invoice='88121', total='1.129,00', currency='EUR').get('total'))

    def test_no_currency_is_the_sellers_country_or_none(self):
        for body, said, want in (
                ('Totaal: 80.35\nKerkstraat 4, 9000 Gent', {'seller_at': 'Kerkstraat 4, 9000 Gent', 'seller_in': 'BE'}, ('80.35', 'EUR')),
                ('Totaal: 80.35\nStorgata 4, 0155 Oslo', {'seller_at': 'Storgata 4, 0155 Oslo', 'seller_in': 'NO'}, ('80.35', 'NOK')),
                ('Totaal: 80.35\nBTW BE 0123.456.789', {'seller_at': 'BE 0123.456.789', 'seller_in': 'US'}, ('80.35', 'EUR')),
                ('Te betalen 51,00\nRekening BE68 5390 0754 7034', {}, ('51.00', 'EUR')),
                ('Te betalen 51,00\nRekening BE68 5390 0754 7035', {}, ('51.00', '')),
                ('Totaal: 80.35', {'seller_at': 'Kerkstraat 4, 9000 Gent', 'seller_in': 'BE'}, ('80.35', '')),
                ('Totaal: 80.35\nAlex Owner\nKerkstraat 4, 9000 Gent', {'seller_at': 'Kerkstraat 4, 9000 Gent', 'seller_in': 'BE'}, ('80.35', '')),
                ('Totaal: 80.35\nStorgata 4, 0155 Oslo\nRekening BE68 5390 0754 7034', {'seller_at': 'Storgata 4, 0155 Oslo', 'seller_in': 'NO'}, ('80.35', ''))):
            got = self.paper(body, total=said and '80.35' or '51.00', **said)
            self.assertEqual((got.get('total'), got.get('currency')), want, body)

    def test_a_country_with_two_currencies_says_nothing(self):
        self.assertEqual((checks.paid_in('be'), checks.paid_in('EL'), checks.paid_in('PA'), checks.paid_in('??'), checks.paid_in(None)), ('EUR', 'EUR', None, None, None))


class Page(unittest.TestCase):
    small, names, mail, step, read, ask, buys, paid, model, confirm, contracts, routine_model, act, todos, view, add, subs = (
        getattr(test_admin_names.Sorted, k) for k in ('small', 'names', 'mail', 'step', 'read', 'ask', 'buys', 'paid', 'model', 'confirm', 'contracts', 'routine_model', 'act', 'todos', 'view', 'add', 'subs'))

    def setUp(self):
        test_admin_names.Sorted.setUp(self)
        known = unittest.mock.patch.object(rows, '_new_sender', lambda *_: False)
        known.start()
        self.addCleanup(known.stop)

    def all_(self):
        self.read()
        return {(r.get('items') or [{'name': r.get('supplier')}])[0]['name']: r for r in self.ask()['all']['rows']}

    def bill(self, days, supplier='Tally', total='89.00', sign='EUR', sender='', account='home', **said):
        amount = {'total': total, 'currency': sign} if total else {}
        return self.mail(f"Factuur {said.get('invoice', '')}", f"{supplier} {sign} {total} {said.get('invoice', '')} {' '.join(i['name'] for i in said.get('items', ()))} {days}", {'role': 'invoice', 'supplier': supplier, **amount, **said},
                         sender=sender or f"{supplier} <x@{supplier.lower().replace(' ', '')}.example>", on=on(-days), account=account)

    def other(self):
        self.read()
        got = self.ask()['bills']
        return {r['name']: r for r in got['rows']}, {g['id']: g for g in got['groups']}

    # --- a file another mail holds

    def held(self, event, holder, name='factuur.pdf', text='Totaal te betalen € 41,00', account='home'):
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO attachment_files(event_id,account_id,digest,held) VALUES(?,'home','d1',0)", (event,))
            db.execute("INSERT OR REPLACE INTO attachment_files(event_id,account_id,digest,held) VALUES(?,?,'d1',1)", (holder, account))
            db.execute("INSERT INTO doc_passages(event_id,seq,head,spot,text,hwords,words) VALUES(?,0,'',?,?,'','')", (holder, json.dumps({'file': name}), text))

    def forwarded(self):
        """An invoice with its amount in a PDF only, which was sent on later."""
        file = {'attachments': [{'name': 'factuur.pdf', 'mime': 'application/pdf', 'size': 4000, 'part': '2'}]}
        event = self.mail('Uw factuur', 'Wolkenhuis: de factuur W-20261 is bijgevoegd', {'role': 'invoice', 'supplier': 'Wolkenhuis', 'invoice': 'W-20261', 'items': [{'name': 'factuur'}]}, sender='Wolkenhuis <x@wolkenhuis.example>', on=on(-6), **file)
        holder = self.mail('Fwd: Uw factuur', 'Zie bijlage', sender='Alex Owner <alex@home.example>', on=on(-5), **file)
        for _ in range(2):
            with self.store.connect() as db:
                db.execute("UPDATE admin_queue SET since='2026-01-01T00:00:00+00:00'")
            self.read(3)
        return event, holder

    def test_the_text_of_a_file_a_later_mail_holds(self):
        event, holder = self.forwarded()
        with self.store.connect() as db:
            self.assertEqual(late_files.ready(db), [])
        self.held(event, holder)
        self.says[event] = [{'role': 'invoice', 'supplier': 'Wolkenhuis', 'invoice': 'W-20261', 'total': '41.00', 'currency': 'EUR'}]
        self.read(4)
        self.assertIn('41.00', [b.get('total') for b in self.buys()])
        with self.store.connect() as db:
            self.assertEqual((late_files.ready(db), db.execute("SELECT count(*) FROM admin_state WHERE name GLOB 'file-*'").fetchone()[0]), ([], 0))

    def test_never_another_mailboxs_or_another_file_of_that_mail(self):
        event, holder = self.forwarded()
        self.held(event, holder, account='north')
        with self.store.connect() as db:
            self.assertEqual((papers._files(db, event), late_files.ready(db)), ('', []))
            db.execute('DELETE FROM doc_passages')
        self.held(event, holder, name='loonbrief.pdf', text='Loon € 9.999,00')
        with self.store.connect() as db:
            self.assertEqual(papers._files(db, event), '')

    def test_mail_kept_before_its_files_were_noted_is_asked_for_them_once(self):
        event = self.bill(5, total='', invoice='T-2026-11')
        self.read()
        with self.store.connect() as db:
            db.execute("DELETE FROM admin_state WHERE name='amounts-began'")
            late_files.once(db, test_admin.NOW)
            self.assertEqual([tuple(r) for r in db.execute('SELECT event_id,digest,held FROM attachment_files')], [(event, '', None)])
            self.assertEqual((late_files.ready(db), late_files.waiting(db)), ([], {event}))
            db.execute('DELETE FROM attachment_files')
            self.assertEqual(late_files.ready(db), [event], 'it turned out to have none')
            late_files.put_back(db, [event], test_admin.NOW)
            self.assertEqual(db.execute("SELECT count(*) FROM admin_state WHERE name GLOB 'file-*'").fetchone()[0], 0, 'and the reader is not asked for nothing')
            late_files.once(db, test_admin.NOW)
            self.assertEqual(db.execute('SELECT count(*) FROM attachment_files').fetchone()[0], 0, 'once')

    # --- a file the reader of PDFs can read now

    def again(self, event, text, was=''):
        """Its PDF is asked for once more, and read with this text."""
        with self.store.connect() as db:
            db.execute("DELETE FROM admin_state WHERE name GLOB 'pdfs-began*'")
            if was:
                db.execute("INSERT INTO doc_passages(event_id,seq,head,spot,text,hwords,words) VALUES(?,0,'','{}',?,'','')", (event, was))
            self.assertEqual([e for e, _, files in late_files.unsaid(db) if files == 1], [event])
            late_files.pdfs(db)
            self.assertEqual([tuple(r) for r in db.execute('SELECT event_id,digest,held FROM attachment_files WHERE held IS NULL')], [(event, '', None)])
            self.assertEqual((late_files.ready(db), late_files.waiting(db)), ([], {event}))
            db.execute('DELETE FROM attachment_files')
            db.execute('DELETE FROM doc_passages')
            if text:
                db.execute("INSERT INTO doc_passages(event_id,seq,head,spot,text,hwords,words) VALUES(?,0,'','{}',?,'','')", (event, text))

    def without(self):
        files = {'attachments': [{'name': 'factuur.pdf', 'type': 'application/pdf'}]}
        event = self.mail('Uw factuur', 'Wolkenhuis: de factuur W-20261 is bijgevoegd', {'role': 'invoice', 'supplier': 'Wolkenhuis', 'invoice': 'W-20261'},
                          sender='Wolkenhuis <x@wolkenhuis.example>', on=on(-6), **files)
        for _ in range(2):
            with self.store.connect() as db:
                db.execute("UPDATE admin_queue SET since='2026-01-01T00:00:00+00:00'")
            self.read(3)
        return event

    def test_a_pdf_that_can_be_read_now_brings_its_amount(self):
        for was, sum_ in (('', '41'), ('Totaal te betalen', '42')):  # no text, or without what stood in a template
            with self.subTest(was=was):
                event = self.without()
                self.again(event, f'Totaal te betalen € {sum_},00', was)
                self.says[event] = [{'role': 'invoice', 'supplier': 'Wolkenhuis', 'invoice': 'W-20261', 'total': f'{sum_}.00', 'currency': 'EUR'}]
                self.read(4)
                self.assertIn(f'{sum_}.00', [b.get('total') for b in self.buys()])
                with self.store.connect() as db:
                    db.execute('UPDATE events SET deleted=1')
                    db.execute('DELETE FROM doc_passages')

    def test_and_the_reader_is_not_asked_when_it_reads_no_better(self):
        for text in ('', 'Algemene voorwaarden'):
            event = self.without()
            with self.store.connect() as db:
                self.assertEqual(papers.state(db, f'pdfs-began:{papers.attachment_passages.READER}'), '1' if text else '', 'only with the setting pdf_again')
            asked = len(self.asked)
            self.again(event, text, text)
            self.read(3)
            self.assertEqual(len(self.asked), asked)
            with self.store.connect() as db:
                self.assertEqual(db.execute("SELECT count(*) FROM admin_state WHERE name GLOB 'file-*:*'").fetchone()[0], 0)
                late_files.pdfs(db)
                self.assertEqual(db.execute('SELECT count(*) FROM attachment_files').fetchone()[0], 0, 'once')
                db.execute('UPDATE events SET deleted=1')
                db.execute('DELETE FROM doc_passages')

    # --- nothing, unknown, no currency

    def test_an_invoice_of_nothing_is_no_line_until_one_costs_something(self):
        for days in (65, 35, 5):
            self.bill(days, 'Wolkbron', '0.00', about='subscription', period='month', invoice=f'W-10{days}')
        self.assertEqual((self.all_(), self.subs()['rows'], self.ask()['bills']['n']), ({}, [], 0))
        self.assertTrue(self.ask('search', text='Wolkbron')['rows'], 'search still has it')
        for days in (3, 2):
            self.bill(days, 'Wolkbron', '7.00', about='subscription', period='month', invoice=f'W-20{days}')
        self.read()
        self.assertEqual([r['price'] for r in self.subs()['rows']], ['7.00'])

    def test_an_amount_without_a_currency_takes_the_shops_or_stays_a_number(self):
        self.bill(40, 'Bistro Linde', '30.00', items=[{'name': 'Lunch'}], order='L-10021')
        self.bill(20, 'Bistro Linde', '80.35', '', items=[{'name': 'Diner'}], order='L-10022')
        self.bill(10, 'Eethuis Noord', '51.00', '', items=[{'name': 'Soep'}], invoice='E-10023')
        got = self.all_()
        self.assertEqual({k: (r.get('total'), r.get('currency')) for k, r in got.items()}, {'Lunch': ('30.00', 'EUR'), 'Diner': ('80.35', 'EUR'), 'Soep': ('51.00', None)})

    def test_an_amount_without_a_currency_is_in_no_sum(self):
        self.bill(20, 'Dorpsschool', '51.00', '', invoice='D-77121')
        self.bill(9, 'Tally', '89.00')
        of, groups = self.other()
        self.assertEqual((of['Dorpsschool'].get('total'), of['Dorpsschool']['missing'], groups['personal']['past'], groups['personal']['missing']), (None, 1, '89.00', 1))

    # --- a marketplace purchase and its refund

    def market(self, days, *said, sender='Ruilplein <x@ruilplein.example>'):
        return self.mail('Bericht', ' '.join(str(v) for p in said for v in (p.get('supplier'), p.get('order'), p.get('total'), 'EUR', *(i['name'] for i in p['items']))), *said, sender=sender, on=on(-days))

    def test_a_refund_with_only_the_things_name_joins_the_one_order_of_it(self):
        lamp = [{'name': 'Bureaulamp messing'}]
        self.market(30, {'role': 'order', 'supplier': 'jan_1988', 'order': '4411-77120', 'items': lamp, 'total': '25.00', 'currency': 'EUR'})
        self.market(12, {'role': 'canceled', 'supplier': 'jan_1988', 'order': '4411-77120', 'items': lamp})
        self.market(10, {'role': 'refund', 'supplier': 'Ruilplein', 'items': lamp})
        self.read()
        row, = self.buys()
        self.assertEqual((row['canceled'], row['refunded'], row['total']), (True, True, '25.00'))

    def test_not_when_two_of_the_same_were_bought(self):
        lamp = [{'name': 'Bureaulamp messing'}]
        for n in (1, 2):
            self.market(30 - n, {'role': 'order', 'supplier': f'verkoper_{n}', 'order': f'4411-7712{n}', 'items': lamp, 'total': '25.00', 'currency': 'EUR'})
        self.market(10, {'role': 'refund', 'supplier': 'Ruilplein', 'items': lamp})
        self.read()
        self.assertEqual([r.get('refunded') for r in self.buys() if r.get('number')], [None, None])
        self.assertEqual(len(self.ask()['all']['rows']), 2, 'one that names neither an amount nor an order is no line of its own')

    # --- what a company bills in a year

    def test_a_companys_line_has_its_year_and_the_group_only_what_is_known(self):
        for days, total in ((9, ''), (200, '100.00'), (100, '120.50')):
            self.bill(days, total=total, invoice=f'T-{days}000')
        self.bill(400)
        self.bill(3, 'Vael Advies', '40.00', 'USD')
        of, groups = self.other()
        self.assertEqual((of['Tally']['n'], of['Tally']['total'], of['Tally']['missing'], of['Tally']['bills'][0]['at']), (3, '220.50', 1, on(-9)))
        self.assertEqual((of['Vael Advies']['total'], of['Vael Advies']['currency']), ('40.00', 'USD'))
        self.assertEqual((groups['personal']['past'], groups['personal']['missing']), ('220.50', 2), 'no rate for the dollars')
        self.assertEqual([r['name'] for r in self.ask()['bills']['rows']], ['Vael Advies', 'Tally'], 'the newest first')

    def test_word_of_a_bill_without_amount_number_or_file_is_none(self):
        self.bill(5, 'Betaaldienst', '')
        self.bill(4, 'Tally', '', invoice='T-9000')
        self.bill(30, 'Tally', invoice='T-3000')
        of, _ = self.other()
        self.assertEqual({k: (r['n'], r['missing']) for k, r in of.items()}, {'Tally': (2, 1)})

    def test_what_the_owners_ai_knows_of_a_bill(self):
        for n, (name, total) in enumerate((('Hotel Duin', '180.00'), ('Uitbetaler', '900.00'), ('Tally', '89.00'), ('Bankkantoor', ''))):
            self.bill(9 - n, name, total, invoice=f'Z-{n}001')
        self.sorts = {'Hotel Duin': {'name': 'Hotel Duin', 'kind': 'bought'}, 'Uitbetaler': {'kind': 'income'}, 'Bankkantoor': {'kind': 'notice'}, 'Tally': {'kind': 'notice'}}
        of, _ = self.other()
        self.assertEqual(list(of), ['Tally'], 'one with an amount is never only a notice')
        self.assertEqual([r['supplier'] for r in self.ask()['all']['rows']], ['Hotel Duin'])

    def test_one_company_under_several_names(self):
        def unit(name, *sites, firm=''):
            return {'names': {name}, 'sites': set(sites), 'firms': {firm} - {''}, 'bills': [name]}
        for one, two, same in ((unit('Ooststaat'), unit('Ooststaat Bank'), True),
                               (unit('Vael', 'vael.example'), unit('Sociaal Fonds Vael Noord', 'vael.example'), True),
                               (unit('Bank van het Oosten', 'bvho.example', firm='oost'), unit('Banque de l’Est', 'bvho.example', firm='oost'), True),
                               (unit('Telekabel', 'boekhoudpoort.example'), unit('Dakwerken Oost', 'boekhoudpoort.example'), False),
                               (unit('Boekhoudpoort', 'boekhoudpoort.example'), unit('Dakwerken Oost', 'boekhoudpoort.example'), False)):
            self.assertEqual(len(bills._companies([one, two])), 1 if same else 2, (one, two))


if __name__ == '__main__':
    unittest.main()
