"""A parcel finds its order (machine/admin/same.py, _order_of), and a search leaves out what says nothing (page._blank). Made-up shops and parcel companies."""
import json
import unittest

from machine.admin import papers, same
from tests import test_admin, test_admin_page


class Parcel(unittest.TestCase):
    setUp, small, mail, step, ask = (getattr(test_admin_page.Page, k) for k in ('setUp', 'small', 'mail', 'step', 'ask'))
    model = test_admin.Admin.model

    def told(self, title, on, sender, text='', **said):
        return self.mail(title, f'{title} {json.dumps(said)} {text}', said, sender=sender, on=on)

    def order(self, number, on='2026-06-02', shop='Lampado', site='lampado.example', thing='Desk lamp oak', **more):
        return self.told(f'Order {number}', on, f'{shop} <orders@{site}>', role='order', supplier=shop, order=number, items=[{'name': thing}], total='40.00', currency='EUR', **more)

    def parcel(self, number='3SKHNO123456789', on='2026-06-04', name='LAMPADO BE', state='shipped', sender='PostNL <noreply@postnl.nl>'):
        return self.told(f'Parcel {number} {state}', on, sender, role='parcel', **({'supplier': name} if name else {}), parcels=[{'number': number, 'state': state}])

    def read(self, rounds=10):
        for _ in range(rounds):
            self.step()
        with self.store.connect() as db:
            return {(row.get('number') or '-'): [i.get('number') for i in row.get('parcels', ()) if i.get('number')] for (said,) in db.execute('SELECT said FROM admin_buys ORDER BY id') for row in [json.loads(said)]}

    def test_the_one_order_of_the_shop(self):
        self.order('LA-100200')
        self.order('NX-700800', shop='Nordlys', site='nordlys.example', thing='Wool coat')
        self.parcel()
        self.parcel(on='2026-06-05', state='delivered')
        self.assertEqual(self.read(), {'LA-100200': ['3SKHNO123456789'], 'NX-700800': []})

    def test_of_a_sister_site(self):
        self.order('LA-100200', shop='Lampado.de', site='lampado.de')
        self.told('Sent', '2026-06-04', 'Lampado.com.be <send@lampado.com>', role='parcel', supplier='Lampado.com.be', parcels=[{'number': '3SKHNO123456789', 'state': 'shipped'}])
        self.assertEqual(self.read(), {'LA-100200': ['3SKHNO123456789']})

    def test_two_it_can_be_is_no_guess(self):
        self.order('LA-100200')
        self.order('LA-300400', on='2026-06-03', thing='Floor rug')
        self.parcel()
        self.assertEqual(self.read(), {'LA-100200': [], 'LA-300400': [], '-': ['3SKHNO123456789']})

    def test_two_parcels_for_one_order_is_no_guess(self):
        self.order('LA-100200')
        self.parcel()
        self.parcel('3SKHNO555666777', on='2026-06-05')
        self.assertEqual(self.read()['LA-100200'], [])

    def test_an_order_with_its_own_parcel_is_not_free(self):
        self.order('LA-100200')
        self.told('Sent LA-100200', '2026-06-03', 'Lampado <orders@lampado.example>', role='parcel', supplier='Lampado', order='LA-100200', parcels=[{'number': '3SKHNO555666777', 'state': 'shipped'}])
        self.order('LA-300400', on='2026-06-03', thing='Floor rug')
        self.parcel()
        self.assertEqual(self.read(), {'LA-100200': ['3SKHNO555666777'], 'LA-300400': ['3SKHNO123456789']})

    def test_the_shops_mail_has_both_numbers(self):
        self.order('LA-100200')
        self.order('LA-300400', on='2026-06-03', thing='Floor rug')
        self.told('On its way', '2026-06-04', 'Lampado <news@lampado.example>', text='Order LA-300400, parcel 3SKHNO 123456789', role='notice')
        self.parcel()
        self.assertEqual(self.read(), {'LA-100200': [], 'LA-300400': ['3SKHNO123456789']})

    def test_and_what_one_has_leaves_the_other_one_free(self):
        self.test_the_shops_mail_has_both_numbers()
        self.parcel('3SKHNO555666777', on='2026-06-05')
        self.assertEqual(self.read(), {'LA-100200': ['3SKHNO555666777'], 'LA-300400': ['3SKHNO123456789']})

    def came(self, number, on, thing):
        self.order(number, thing=thing)
        self.told(f'Delivered {number}', on, 'Lampado <orders@lampado.example>', role='parcel', supplier='Lampado', order=number, parcels=[{'state': 'delivered'}])

    def test_the_shop_says_which_came_that_day(self):
        self.came('LA-100200', '2026-06-05', 'Desk lamp oak')
        self.came('LA-300400', '2026-06-08', 'Floor rug')
        self.parcel(on='2026-06-05', state='delivered')
        self.parcel('3SKHNO555666777', on='2026-06-08', state='delivered')
        self.assertEqual(self.read(), {'LA-100200': ['3SKHNO123456789'], 'LA-300400': ['3SKHNO555666777']})

    def test_not_an_order_after_it_nor_long_before(self):
        self.order('LA-300400', on='2026-06-06', thing='Floor rug')
        self.order('LA-100200', on='2026-05-01')
        self.parcel()
        self.assertEqual(self.read(), {'LA-100200': [], 'LA-300400': [], '-': ['3SKHNO123456789']})

    def test_an_order_read_later_takes_it(self):
        self.parcel()
        self.assertEqual(self.read(), {'-': ['3SKHNO123456789']})
        self.order('LA-100200')
        self.assertEqual(self.read(), {'LA-100200': ['3SKHNO123456789']})

    def test_the_ones_there_before_are_looked_at_once(self):
        self.order('LA-100200')
        self.parcel()
        self.app.admin_same = lambda: False
        self.assertEqual(self.read()['LA-100200'], [])
        with self.store.connect() as db:
            db.execute("DELETE FROM admin_state WHERE name GLOB 'same-look:*' OR name='parcels-began'")
            papers.state(db, 'same-began', '1')
            same.begin(db)
        del self.app.admin_same
        self.assertEqual(self.read()['LA-100200'], ['3SKHNO123456789'])

    def found(self, text):
        return [r.get('number') or '-' for r in self.ask('search', text=text)['rows']]

    def test_search_leaves_out_a_bare_parcel_that_came(self):
        self.parcel(state='delivered')
        self.order('LA-300400', on='2026-06-06', thing='Floor rug')
        self.read()
        self.assertEqual(self.found('lampado'), ['LA-300400'])
        self.assertEqual((self.found('3SKHNO123456789'), self.found('postnl')), (['-'], ['-']))

    def test_and_keeps_one_on_its_way(self):
        self.parcel()
        self.read()
        self.assertEqual(self.found('lampado'), ['-'])

    def test_and_a_loose_notice_without_a_name_or_amount(self):
        self.told('Return LAMPADO 2026', '2026-06-04', 'Lampado <orders@lampado.example>', role='return', supplier='Lampado')
        self.told('Refund LAMPADO 2026', '2026-06-20', 'Lampado <orders@lampado.example>', role='refund', supplier='Lampado', total='12.00', currency='EUR', text='EUR 12.00')
        self.read()
        self.assertEqual(len(self.found('lampado')), 1)


if __name__ == '__main__':
    unittest.main()
