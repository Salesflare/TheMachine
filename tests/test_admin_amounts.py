"""Amounts on the Admin page (flag `admin`): one in a file another mail holds, one of nothing, one without a currency, one nobody can read, and what a
company bills in a year (machine/admin/papers.py, checks.py, late_files.py, lines.py, bills.py). Made-up mail only."""
import json
import unittest
import unittest.mock

import test_admin
import test_admin_names
import test_admin_payers
from machine.admin import bills, checks, currencies, late_files, papers, rates, rows, utilities, why

on = test_admin_payers.on
SHOP = 'Lampenhuis <winkel@lampenhuis.example>'


class Read(unittest.TestCase):
    """What the reader's answer may say, held against the mail."""

    def paper(self, body, file='', sender=SHOP, own='EUR', **said):
        m = {'id': 1, 'account': 'home', 'kind': 'gmail.message', 'at': '2026-06-03T10:00:00+00:00', 'title': 'Factuur', 'name': '', 'copies': [], 'sender': sender,
             'site': 'lampenhuis.example', 'body': body, 'own': own, 'file': file}
        words = checks.Text(m['title'], body, file, sender)
        return papers.checked({'role': 'invoice', 'about': 'purchase', 'supplier': 'Lampenhuis', **said}, m, words, 'Alex Owner') or {}

    def test_nothing_is_an_amount_and_nothing_left_to_pay_is_not(self):
        self.assertEqual(self.paper('Factuur 88121 Totaal € 0,00', invoice='88121', total='0.00', currency='EUR').get('total'), '0.00')
        self.assertIsNone(self.paper('Factuur 88121 Totaal € 49,00\nNog te betalen € 0,00', invoice='88121', total='0.00', currency='EUR').get('total'))

    def test_an_amount_copied_as_the_mail_writes_it(self):
        self.assertEqual(self.paper('Factuur 88121 Totaal 1.120,00 €', invoice='88121', total='1.120,00', currency='EUR').get('total'), '1120.00')
        self.assertIsNone(self.paper('Factuur 88121 Totaal 1.120,00 €', invoice='88121', total='1.129,00', currency='EUR').get('total'))

    def test_two_amounts_in_one_row(self):
        for body, currency, totals in (
                ('Kosten van het jaar 1.284,60 Nieuw maandbedrag 118,00\nBedragen in EUR', 'EUR', {'1284.60': '1284.60', '€ 1.284,60': '1284.60', '118.00': '118.00', '1402.60': None}),
                ('Total 312.40 Already paid 120.00\nCurrency: GBP', 'GBP', {'312.40': '312.40', '192.40': None}),
                ('Verbruik 212,40 kWh, 31,15 m³, 21,00 % btw, te betalen 208,15\nBedragen in EUR', 'EUR', {'208.15': '208.15', '212.40': None, '31.15': None, '21.00': None}),
                ('Total: 312.40 Paid: 120.00', '', {'312.40': '312.40'})):
            for total, want in totals.items():
                self.assertEqual(self.paper(body, invoice='88121', about='utility', total=total, currency=currency).get('total'), want, (body, total))

    def test_two_amounts_and_nothing_that_says_which_is_which(self):
        for body, want in (('Uw factuur staat klaar.\n\n€ 41,20\n€ 118,90\nBekijk uw factuur', None), ('Uw factuur staat klaar.\n€ 41,20 | € 118,90', None),
                           ('Uw factuur staat klaar.\n€ 41,20\nBekijk uw factuur', '41.20'), ('Totaal\n€ 41,20\n€ 118,90', '41.20'),
                           ('Uw factuur staat klaar.\n€ 41,20\n€ 118,90\nTotaal € 41,20', '41.20'), ('Uw factuur van € 41,20 staat klaar.\n€ 41,20\n€ 118,90', '41.20')):
            self.assertEqual(self.paper(body, invoice='88121', about='utility', total='41.20', currency='EUR').get('total'), want, body)

    def test_what_is_left_said_twice(self):
        got = self.paper('Nog te betalen: € 61,35\nMaandbedrag: € 97,00', invoice='88121', about='utility', total='61.35 €', left='€ 61,35', settlement=True)
        self.assertEqual((got['total'], got.get('left')), ('61.35', True))
        got = self.paper('Kosten: € 1.284,60\nNog te betalen: € 61,35', invoice='88121', about='utility', total='1284.60 €', left='€ 61,35', settlement=True)
        self.assertEqual((got['total'], got.get('left')), ('1284.60', None))

    def test_no_currency_is_the_sellers_country_or_none(self):
        for body, said, want in (
                ('Totaal: 80.35\nKerkstraat 4, 9000 Gent', {'seller_at': 'Kerkstraat 4, 9000 Gent', 'seller_in': 'BE'}, ('80.35', 'EUR')),
                ('Totaal: 80.35\nStorgata 4, 0155 Oslo', {'seller_at': 'Storgata 4, 0155 Oslo', 'seller_in': 'NO'}, ('80.35', '')),
                ('Totaal: 80.35\nBTW BE 0123.456.789', {'seller_at': 'BE 0123.456.789', 'seller_in': 'US'}, ('80.35', 'EUR')),
                ('Te betalen 51,00\nRekening BE68 5390 0754 7034', {}, ('51.00', 'EUR')),
                ('Te betalen 51,00\nRekening BE68 5390 0754 7035', {}, ('51.00', '')),
                ('Totaal: 80.35', {'seller_at': 'Kerkstraat 4, 9000 Gent', 'seller_in': 'BE'}, ('80.35', '')),
                ('Totaal: 80.35\nAlex Owner\nKerkstraat 4, 9000 Gent', {'seller_at': 'Kerkstraat 4, 9000 Gent', 'seller_in': 'BE'}, ('80.35', '')),
                ('Totaal: 80.35\nStorgata 4, 0155 Oslo\nRekening BE68 5390 0754 7034', {'seller_at': 'Storgata 4, 0155 Oslo', 'seller_in': 'NO'}, ('80.35', ''))):
            got = self.paper(body, total=said and '80.35' or '51.00', **said)
            self.assertEqual((got.get('total'), got.get('currency')), want, body)

    def test_the_dollar_of_a_seller_abroad_stays_a_dollar(self):
        said = {'total': '5.00', 'seller_at': '1 Lake Rd, Toronto, Canada', 'seller_in': 'CA'}
        body = 'Total $5.00\nBirch Software Ltd, 1 Lake Rd, Toronto, Canada'
        for text, own, want in ((body, 'EUR', '$'), (body, 'CAD', 'CAD'), (body.replace('$', 'CA$'), 'EUR', 'CAD'), (body.replace('5.00', '5.00 CAD'), 'EUR', 'CAD'), (body, '', '$'),
                                (body.replace('Toronto, Canada', 'Austin, USA'), 'EUR', 'USD'), (body.replace('$5.00', '499 kr'), 'EUR', None)):
            for model in ('$', 'CAD'):
                got = self.paper(text, own=own, currency=model, **{**said, **({'seller_at': '1 Lake Rd, Austin, USA', 'seller_in': 'US'} if 'USA' in text else {})})
                if want:
                    self.assertEqual(got.get('currency'), want, (text, own, model))
        self.assertEqual(self.paper(body + '\nAll prices in CAD', currency='CAD', **said).get('currency'), 'CAD', 'the mail says it another way')

    def test_a_foreign_currency_stands_beside_its_own_amount(self):
        for body, model, want in (
                ('Ouderbijdrage 30,00\nvr. 30 januari', 'CHF', ''), ('Fr. 30 januari: uitstap, 30,00', '', ''), ('Bijdrage 30,00\nPrijslijst Zürich in CHF', 'CHF', 'CHF'), ('Bijdrage 30,00\nCHF 12,00 korting in EUR', 'CHF', ''),
                ('Totaal CHF 30.00', 'CHF', 'CHF'), ('Total 30.00 CHF', '', 'CHF'), ('Total Fr. 30.00\nAlle Preise in CHF', '', 'CHF'),
                ('Uitstap 30,00 naar 12 Act 2600', 'AUD', ''), ('Total A$30.00', '', 'AUD'), ('Total AUD 30.00', '', 'AUD'), ('Total $30.00\nABC Pty Ltd, Sydney NSW 2000, Australia', 'AUD', '$'),
                ('Totaal € 30,00', '', 'EUR'), ('Total £30.00', '', 'GBP')):
            seller = {'seller_at': 'Sydney NSW 2000, Australia', 'seller_in': 'AU'} if 'Sydney' in body else {}
            self.assertEqual(self.paper(body, total='30.00', currency=model, **seller).get('currency'), want, (body, model))
        self.assertEqual(self.paper('Beitrag Fr. 30.00', own='CHF', total='30.00', currency='Fr.').get('currency'), 'CHF', 'someone in Switzerland')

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
        self.app.config[papers.attachment_passages.AGAIN] = False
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

    # --- a utility's bill with several amounts

    def energy(self, days, **said):
        return self.mail('Uw afrekening', f"Helderstroom klant 4471902 {' '.join('€ ' + said[k] for k in ('total', 'left', 'new_price') if said.get(k))} {days}",
                         {'role': 'invoice', 'about': 'utility', 'utility': 'energy', 'supplier': 'Helderstroom', 'customer': '4471902', 'currency': 'EUR', **said},
                         sender='Helderstroom <facturen@helderstroom.example>', on=on(-days))

    def costs(self):
        self.read()
        row, = self.subs()['rows']
        return row.get('price'), row.get('period'), row.get('change')

    def test_what_the_advances_left_is_not_what_it_costs_a_month(self):
        self.energy(9, left='61.35', period='month')
        self.assertEqual(self.costs(), ('61.35', None, None))

    def test_what_the_year_cost_goes_before_what_is_left(self):
        self.energy(9, total='1284.60', left='61.35', settlement=True)
        self.assertEqual(self.costs(), ('1284.60', None, None))

    def test_a_yearly_bill_that_sets_the_next_advance(self):
        self.energy(9, left='61.35', period='year', new_price='97.00')
        self.assertEqual(self.costs(), ('97.00', 'month', None), 'and it is no price that goes up')
        with self.store.connect() as db:
            self.assertEqual(utilities.due(db, on(0)), [])

    def test_the_monthly_bills_stay_the_price(self):
        for days in (70, 40, 10):
            self.energy(days, total='90.00', period='month', advance=True)
        self.energy(5, left='61.35', new_price='97.00')
        price, period, change = self.costs()
        self.assertEqual((price, period, change['price']), ('90.00', 'month', '97.00'))

    def test_why_counts_the_amounts_of_one_without(self):
        event = self.mail('Uw afrekening', 'Helderstroom klant 4471902 Kosten 1.284,60 Maandbedrag 118,00 in EUR', {'role': 'invoice', 'about': 'utility', 'supplier': 'Helderstroom', 'contract': '4471902'}, on=on(-9))
        self.read()
        with self.store.connect() as db:
            line, = why.why(db, 'Helderstroom', papers.areas(self.app.config['accounts']), on(0))['lines']
            self.assertEqual([(p['amount'], p['text'], p['file']['with_cents']) for p in line['papers']], [(False, {'with_currency': 0, 'with_cents': 2}, 0)])

    def test_the_mail_without_an_amount_is_read_once_more_within_its_share(self):
        def none(n, body, days):
            return self.mail('Uw afrekening', f'Helderstroom contract 44719{n:02d} {body}', {'role': 'invoice', 'about': 'utility', 'supplier': 'Helderstroom', 'contract': f'44719{n:02d}'}, on=on(-days))
        older = none(1, 'Kosten € 1.284,60 Maandbedrag € 118,00', 20)
        newer = none(2, 'Nog te betalen € 61,35 Maandbedrag € 97,00', 9)
        none(3, 'Uw factuur staat klaar', 5)
        self.read()
        later = papers.later(test_admin.NOW, late_files.SEVERAL_WAIT)
        waits = lambda db: [r[0] for r in db.execute('SELECT event_id FROM admin_queue WHERE done_at IS NULL ORDER BY event_id')]  # noqa: E731
        with self.store.connect() as db:
            self.assertEqual(late_files.again_counts(db)['done'], True, 'a new Machine has nothing to read again')
            papers.state(db, 'amounts-began', '1')
            found, tokens = late_files.again(db)
            self.assertEqual((found, tokens < 60_000), ([newer, older], True), 'the newest first, and not one whose text has no amount')
            with unittest.mock.patch.object(late_files, 'SEVERAL_TOKENS', tokens - 1):
                self.assertEqual(late_files.again(db)[0], [newer])
            papers.state(db, 'all', f'10 {papers.TOKENS_ALL - 1000}')
            self.assertEqual(late_files.again(db), ([], 0), 'new mail needs what is left')
            papers.state(db, 'all', '10 1000')
            late_files.once(db, test_admin.NOW)
            self.assertEqual((waits(db), late_files.again_counts(db)), ([], {'done': False, 'emails': 2, 'tokens_at_most': tokens, 'left_of_the_total': papers.TOKENS_ALL - 1000, 'starts': later}))
            late_files.once(db, later)
            self.assertEqual((waits(db), late_files.again_counts(db)['emails']), ([older, newer], 2))
            db.execute('UPDATE admin_queue SET done_at=?', (later,))
            late_files.once(db, papers.later(later, 48))
            self.assertEqual(waits(db), [], 'once')
        self.assertEqual(self.app.action('admin_again_counts', {})['done'], True)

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

    # --- another country's money, read before the owner's own country counted

    def test_amounts_read_before_are_put_right_without_a_model(self):
        self.app.config['timezone'] = 'Europe/Brussels'
        with unittest.mock.patch.object(checks.Text, 'vouched', lambda _, value, code, own='': code):
            events = [self.mail(title, body, {'role': 'invoice', 'supplier': name, 'total': total, 'currency': code, 'invoice': number}, sender=f'{name} <no-reply@{name.lower()}.example>', on=on(-5))
                      for title, name, body, total, code, number in (('Receipt 881', 'Birchly', 'Receipt 881 Birchly Total $5.00 Toronto, Canada', '5.00', 'CAD', '881'), ('Factuur 882', 'Lindeschool', 'Factuur 882 Lindeschool te betalen 30,00 vr. 30 januari', '30.00', 'CHF', '882'),
                                                                     ('Factuur 884', 'Bergschool', 'Factuur 884 Bergschool te betalen 30,00 vr. 30 januari BE68 5390 0754 7034', '30.00', 'CHF', '884'), ('Rechnung 883', 'Almhof', 'Rechnung 883 Almhof Total CHF 44.00', '44.00', 'CHF', '883'))]
            self.read()
        with self.store.connect() as db:
            for event, code in zip(events, ('CAD', 'CHF', 'CHF', 'CHF')):
                for p in db.execute('SELECT id FROM admin_papers WHERE event_id=?', (event,)).fetchall():
                    papers.note(db, [p[0]], {'currency': code})
            papers.forget(db, currencies.MARK)
        asked = len(self.asked)
        self.read()
        self.assertEqual({n: r['bills'][0].get('currency') for n, r in self.other()[0].items()}, {'Birchly': '$', 'Lindeschool': None, 'Bergschool': 'EUR', 'Almhof': 'CHF'})
        self.assertEqual(len(self.asked), asked, 'no mail was read again')
        with self.store.connect() as db:
            self.assertIsNone(currencies.look(db, 'EUR'), 'once')

    def test_a_dollar_counts_as_the_us_one(self):
        self.assertEqual([rates.counts_as(*x) for x in (('$', 'EUR'), ('$', 'CAD'), ('kr', 'EUR'), ('kr', 'SEK'), ('CHF', 'EUR'))], ['USD', 'CAD', 'kr', 'SEK', 'CHF'])
        self.assertEqual([currencies.lives({'timezone': z}) for z in ('Europe/Brussels', 'Europe/Zurich', 'America/New_York', 'Etc/UTC')], ['EUR', 'CHF', 'USD', ''])

    # --- who pays, in Other bills

    def sides(self, supplier=''):
        with self.store.connect() as db:
            return {r['side'] for x in db.execute('SELECT said FROM admin_buys') if (r := json.loads(x[0]))['supplier'].startswith(supplier)}

    def test_a_company_moves_whole_and_its_later_bills_follow(self):
        self.app.config['accounts'] = self.store.accounts = [{**a} for a in test_admin_payers.ACCOUNTS]
        self.bill(40, 'Tally', '20.00', invoice='T1')
        self.bill(9, 'Tally Accountants', '30.00', sender='Tally Accountants <x@tally.example>', invoice='T2')
        self.bill(8, 'Dentix', '50.00', invoice='D1')
        rows_, heads = self.other()
        row = next(r for n, r in rows_.items() if n.startswith('Tally'))
        self.assertEqual((row['payer'], row['n'], len(row['of']), heads['personal']['past']), ('personal', 2, 1, '100.00'))
        got = self.ask('payer', id=row['id'], of=row['of'], payer='work:Bluebird')
        rows_, heads = self.other()
        row = next(r for n, r in rows_.items() if n.startswith('Tally'))
        self.assertEqual((row['payer'], row['n'], heads['personal']['past'], heads['work:Bluebird']['past']), ('work:Bluebird', 2, '50.00', '50.00'))
        self.assertEqual(self.sides('Tally'), {'work'}, 'also for whoever reads the row elsewhere')
        self.bill(3, 'Tally Accountants Group', '10.00', sender='Tally Accountants Group <x@tally.example>', invoice='T3')
        self.assertEqual({r['payer'] for n, r in self.other()[0].items() if n.startswith('Tally')}, {'work:Bluebird'}, 'under one more name of it too')
        self.ask('undo', undo=got['undo'])
        rows_, heads = self.other()
        self.assertEqual((next(r['payer'] for n, r in rows_.items() if n.startswith('Tally')), list(heads), self.sides()), ('personal', ['personal'], {'personal'}))
        with self.assertRaises(ValueError):
            self.ask('payer', id=row['id'], payer='work:Elsewhere')
        with self.assertRaises(ValueError):
            self.ask('payer', id='b:gone', payer='personal')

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
            return {'names': {name}, 'sites': set(sites), 'firms': {firm} - {''}, 'bills': [name], 'ids': [name]}
        for one, two, same in ((unit('Ooststaat'), unit('Ooststaat Bank'), True),
                               (unit('Vael', 'vael.example'), unit('Sociaal Fonds Vael Noord', 'vael.example'), True),
                               (unit('Bank van het Oosten', 'bvho.example', firm='oost'), unit('Banque de l’Est', 'bvho.example', firm='oost'), True),
                               (unit('Telekabel', 'boekhoudpoort.example'), unit('Dakwerken Oost', 'boekhoudpoort.example'), False),
                               (unit('Boekhoudpoort', 'boekhoudpoort.example'), unit('Dakwerken Oost', 'boekhoudpoort.example'), False)):
            self.assertEqual(len(bills._companies([one, two])), 1 if same else 2, (one, two))


if __name__ == '__main__':
    unittest.main()
