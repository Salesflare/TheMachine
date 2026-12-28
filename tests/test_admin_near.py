"""The quiet lines over the to-dos for what comes near in Admin (machine/admin/near.py). Made-up mail; no model call, no send."""
import unittest

from machine.admin import near, papers
from tests import test_admin


class Near(unittest.TestCase):
    setUp, small, model, mail, step, read = (getattr(test_admin.Admin, k) for k in ('setUp', 'small', 'model', 'mail', 'step', 'read'))

    def shown(self, today, seen=True):
        with self.store.connect() as db:
            near.pick(db, today)
            got = near.view(db, today)
            if seen:
                near.seen(db, today)
        return [(x['kind'], x['name'], x['day']) for x in got]

    def paper(self, about, supplier, day, **said):
        self.mail(f'Bericht {supplier}', f'{supplier} ZZ-{supplier}1 {" ".join(str(v) for v in said.values())} € 80,00 {int(day[8:])} {day[:4]}', {'role': 'notice', 'about': about, 'supplier': supplier, 'contract': f'ZZ-{supplier}1', 'ends': day, **said},
                  sender=f'{supplier} <hello@{supplier.lower()}.example>', on='2026-06-10')

    def test_two_a_day_the_nearest_first_and_never_twice(self):
        self.paper('voucher', 'Harbor', '2026-07-01', total='50.00', currency='EUR')
        self.paper('inspection', 'Morel', '2026-07-05')
        self.paper('inspection', 'Zuid', '2026-07-08')
        self.paper('voucher', 'Later', '2026-08-20', total='20.00', currency='EUR')
        self.paper('certificate', 'Aid', '2026-06-25')
        self.read()
        self.assertEqual(self.shown('2026-06-20'), [('voucher', 'Harbor', '2026-07-01'), ('inspection', 'Morel', '2026-07-05')])
        self.assertEqual(len(self.shown('2026-06-20')), 2, 'they stay for the day')
        self.assertEqual(self.shown('2026-06-21', seen=False), [('inspection', 'Zuid', '2026-07-08')])
        self.assertEqual(self.shown('2026-06-22'), [('inspection', 'Zuid', '2026-07-08')], 'nobody saw it yesterday')
        self.assertEqual(self.shown('2026-06-23'), [])

    def test_closed_is_closed_and_what_is_over_leaves(self):
        self.paper('voucher', 'Harbor', '2026-07-01', total='50.00', currency='EUR')
        self.read()
        self.assertEqual(len(self.shown('2026-06-20', seen=False)), 1)
        with self.store.connect() as db:
            row = near.view(db, '2026-06-20')[0]['id']
        self.app.admin_action('admin_page', {'op': 'close', 'id': row, 'kind': 'voucher'}, True)
        self.assertEqual(self.shown('2026-06-20'), [])
        self.assertEqual(self.shown('2026-06-21'), [])
        self.assertEqual(self.app.admin_near('2026-06-21T09:00:00+00:00'), [])

    def test_the_last_day_to_cancel_until_they_chose(self):
        self.mail('Polis', 'Atlas polis AT-771820 € 60,00 per jaar, opzeggen kan tot 1 juli 2026', {'role': 'contract', 'about': 'subscription', 'supplier': 'Atlas', 'contract': 'AT-771820', 'total': '60.00', 'currency': 'EUR', 'period': 'year',
                                                                                                         'notice_by': '2026-07-01'}, sender='Atlas <klant@atlas.example>', on='2026-06-10')
        self.read()
        self.assertEqual(self.shown('2026-06-20', seen=False), [('notice', 'Atlas', '2026-07-01')])
        with self.store.connect() as db:
            row = near.view(db, '2026-06-20')[0]['id']
        self.app.admin_action('admin_page', {'op': 'choose', 'id': row, 'choice': 'keep'}, True)
        self.assertEqual(self.shown('2026-06-20'), [])

    def test_a_return_three_days_before_and_a_warranty_only_with_something_open(self):
        said = {'role': 'order', 'about': 'purchase', 'supplier': 'Volt', 'order': 'VO-1001', 'total': '99.00', 'currency': 'EUR', 'date': '2026-06-10', 'items': [{'name': 'Coffee grinder'}]}
        event = self.mail('Order VO-1001', 'Volt order VO-1001 Coffee grinder € 99,00. Return it until 22 June 2026. Warranty until 1 July 2026.', {**said, 'return_by': '2026-06-22', 'warranty_until': '2026-07-01'},
                          sender='Volt <orders@volt.example>', on='2026-06-10')
        self.read()
        self.assertEqual(self.shown('2026-06-18', seen=False), [])
        self.assertEqual(self.shown('2026-06-19'), [('return', 'Coffee grinder', '2026-06-22')])
        self.assertEqual(self.shown('2026-06-21'), [])
        self.store.suggest('open-1', 'Ask Volt about the noise', 'It grinds unevenly.', [event], 'now')
        self.assertEqual(self.shown('2026-06-22'), [('warranty', 'Coffee grinder', '2026-07-01')])

    def test_the_state_has_no_words(self):
        self.paper('voucher', 'Harbor', '2026-07-01', total='50.00', currency='EUR')
        self.read()
        self.shown('2026-06-20')
        with self.store.connect() as db:
            self.assertNotIn('Harbor', papers.state(db, 'near-lines') + papers.state(db, 'near-said'))


if __name__ == '__main__':
    unittest.main()
