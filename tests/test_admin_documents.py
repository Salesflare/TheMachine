"""Vouchers, inspections and certificates on the Admin page, and contracts whose end and last day to cancel are worked out from
their terms (flag `admin`; machine/admin/documents.py, rows.py). Made-up mail and a stand-in model: no model call, no send."""
import unittest

from machine.admin import documents, find, papers, rows, sieve, subs
from tests import test_admin


class Documents(unittest.TestCase):
    setUp, small, model, mail, step, read, contracts = (getattr(test_admin.Admin, k) for k in ('setUp', 'small', 'model', 'mail', 'step', 'read', 'contracts'))

    def paper(self, body, on, said, title='Bericht', sender='Atlas <klant@atlas.example>'):
        event = self.mail(title, body, said, sender=sender, on=on)
        self.read()
        return event

    def runs(self, today, *said, period='year'):
        return {k: v for k, v in rows._runs([{'role': 'contract', 'at': x.get('at', '2026-01-10'), **x} for x in said], period, today).items() if v}

    def docs(self, today='2026-06-20'):
        with self.store.connect() as db:
            return documents.section(db, today, 50)['rows']

    def test_worked_out_from_the_terms(self):
        self.assertEqual(self.runs('2026-06-20', {'starts': '2026-05-01', 'term_months': 12, 'notice_months': 1}),
                         {'ends': '2027-04-30', 'notice_by': '2027-03-31', 'notice': {'months': 1}, 'worked': ['ends', 'notice_by']})
        got = self.runs('2026-06-20', {'ends': '2027-01-31', 'notice_months': 2, 'renews': True})
        self.assertEqual((got['ends'], got['notice_by'], got['worked']), ('2027-01-31', '2026-11-30', ['notice_by']))
        # what a message says stays what it says
        self.assertEqual(self.runs('2026-06-20', {'ends': '2027-01-31', 'notice_by': '2026-12-15', 'notice_months': 2}).get('worked'), None)
        # it renewed: the term it is in now; without that, the end stays past
        self.assertEqual(self.runs('2026-06-20', {'ends': '2026-02-28', 'renews': True, 'notice_days': 30})['ends'], '2027-02-28')
        self.assertEqual(self.runs('2026-06-20', {'ends': '2026-02-28'})['ends'], '2026-02-28')
        # past a minimum term it goes on, with no end to name
        self.assertEqual(self.runs('2026-06-20', {'starts': '2024-01-01', 'term_months': 24, 'notice_months': 1}), {'notice': {'months': 1}, 'worked': ['ends']})

    def test_read_from_words_in_any_language_and_never_from_nothing(self):
        said = lambda **x: {'role': 'contract', 'about': 'subscription', 'supplier': 'Atlas', 'contract': 'AT-771820', 'total': '612.40', 'currency': 'EUR', 'period': 'year', **x}  # noqa: E731
        self.paper('Polis AT-771820, € 612,40 per jaar, tot 31 januari 2027. Opzeggen kan tot twee maanden voor de einddatum.', '2026-06-12',
                   said(ends='2027-01-31', notice={'months': 2, 'says': 'twee maanden'}, renews=True))
        (row,) = self.contracts()
        self.assertEqual((row['ends'], row['notice_by'], row['worked']), ('2027-01-31', '2026-11-30', ['notice_by']))
        with self.store.connect() as db:
            self.assertIn('renews after 2027-01-31, cancel by 2026-11-30 (worked out by The Machine)', find.line(find._rows(db, [db.execute('SELECT id FROM admin_contracts').fetchone()[0]])[0]))
            self.assertEqual([r['row']['supplier'] for r in subs.running(db, '2026-06-20')], ['Atlas'])
            self.assertEqual(papers._term({'months': 3, 'says': 'drie maanden'}, 'notice', papers.Text('x', 'y', 'opzeggen kan altijd', ''), 12), {})

    def test_a_voucher_is_worth_money_and_leaves_when_it_is_used(self):
        self.paper('Waarde: € 50,00. Code: LNT-4471-8820. Geldig tot en met 3 maart 2028.', '2026-06-10',
                   {'role': 'notice', 'about': 'document', 'document': 'voucher', 'supplier': 'De Lantaarn', 'contract': 'LNT-4471-8820', 'total': '50.00', 'currency': 'EUR', 'ends': '2028-03-03'},
                   sender='De Lantaarn <winkel@delantaarn.example>')
        self.paper('Goedgekeurd. Keuringsbewijs ZP-2026-118204. Volgende keuring voor 14 april 2027.', '2026-06-11',
                   {'role': 'notice', 'about': 'document', 'document': 'inspection', 'supplier': 'Zuidpoort', 'plan': 'Keuringsbewijs', 'contract': 'ZP-2026-118204', 'ends': '2027-04-14'},
                   sender='Zuidpoort <keuring@zuidpoort.example>')
        check, voucher = self.docs()
        self.assertEqual((check['document'], check['name'], check['ends']), ('inspection', 'Keuringsbewijs', '2027-04-14'))
        self.assertEqual((voucher['name'], voucher['price'], voucher['number']), ('De Lantaarn', '50.00', 'LNT-4471-8820'))
        self.assertEqual([x['id'] for x in self.docs('2027-05-01')], [voucher['id']])
        with self.store.connect() as db:
            self.assertEqual(subs.running(db, '2026-06-20'), [], 'nothing it pays for again')
            found, total = find.search(db, {'kind': 'document', 'words': ['cadeaubon']}, lambda ids: ids)[:2]
            self.assertEqual((len(found), dict(total['spent']), total['contracts']), (2, {}, 0))
        got = self.app.admin_action('admin_page', {'op': 'off', 'kind': 'docs', 'id': voucher['id']}, True)
        self.assertEqual([x['id'] for x in self.docs()], [check['id']])
        self.app.admin_action('admin_page', {'op': 'undo', 'undo': got['undo']}, True)
        self.assertEqual(len(self.docs()), 2)

    def test_two_mails_about_one_certificate_and_a_kind_nobody_named(self):
        said = {'role': 'notice', 'about': 'document', 'document': 'certificate', 'supplier': 'Riverside', 'contract': 'RFA-66120', 'ends': '2029-02-09'}
        for n in (10, 12):
            self.paper(f'Certificate RFA-66120, valid until 9 February 2029. Copy {n}.', f'2026-06-{n}', said, sender='Riverside <training@riverside.example>')
        self.assertEqual([len(x['papers']) for x in self.docs()], [2])
        self.paper('Certificate QQ-1200, valid until 9 February 2029.', '2026-06-13', {**said, 'document': 'diploma', 'contract': 'QQ-1200'}, sender='Riverside <training@riverside.example>')
        self.assertEqual(len(self.docs()), 1)

    def test_a_number_in_fours_is_a_number_and_a_phone_number_is_not(self):
        self.assertIn('number', sieve.signs('Your certificate', 'Test number: 4471 2093 8816', {}))
        self.assertNotIn('number', sieve.signs('Hello', 'Call me on +32 475 12 34 56 or 0475 123 456', {}))


if __name__ == '__main__':
    unittest.main()
