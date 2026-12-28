"""Find the manual on the Admin page (flag `admin`; machine/admin/manuals.py): only when asked, only the thing's name goes out, only
the maker's own site counts, kept with the purchase. A stand-in search and stand-in pages: nothing goes on the web."""
import json
import time
import unittest
from unittest import mock

from machine import openclaw_cli
from machine.admin import manuals
from machine.app import admin as app_admin
from machine.app.discoveries import DiscoverTemplate
from tests import test_admin

STAMP = '2026-12-10T09:00:00+00:00'
GOOD = {'url': 'https://support.voltaro.com/p9/user-manual.pdf', 'title': 'Voltaro P9 user manual'}


class Rules(unittest.TestCase):
    item = {'name': 'Phone, Voltaro P9', 'is': 'phone, telefoon'}

    def urls(self, *found, item=None):
        return [m['url'] for m in manuals.best(item or self.item, found)]

    def test_only_the_makers_own_site_with_the_model_counts(self):
        self.assertEqual(self.urls(GOOD), [GOOD['url']])
        for url in ('https://voltaro-manuals.com/p9.pdf', 'https://manualslib.example/voltaro/p9.pdf', 'https://phone.com/p9.pdf', 'https://voltaro.com.evil.example/p9.pdf',
                    'http://voltaro.com/p9.pdf', 'https://voltaro.com@evil.example/p9.pdf', 'https://evil.example/voltaro.com/p9.pdf', 'https://xn--voltar-pxa.com/p9.pdf',
                    'https://voltaro.com:8443/p9.pdf', 'javascript:alert(1)', 'https://voltaro.github.io/p9.pdf'):
            self.assertEqual(self.urls({'url': url, 'title': 'Voltaro P9 manual'}), [], url)
        self.assertEqual(self.urls({'url': 'https://voltaro.com/p8/manual.pdf', 'title': 'Voltaro P8 manual'}), [])

    def test_the_manual_comes_before_the_product_page(self):
        page = {'url': 'https://www.voltaro.com/phones/p9', 'title': 'Voltaro P9'}
        self.assertEqual(self.urls(page, GOOD), [GOOD['url'], page['url']])
        self.assertTrue(manuals.best(self.item, [page])[0]['page'])

    def test_no_button_without_a_model(self):
        for name in ('Kettle', 'Set of 12 glasses', 'Towel 30 cm', ''):
            self.assertEqual(manuals.query({'name': name}), '', name)

    def test_the_query_is_the_name_alone(self):
        self.assertEqual(manuals.query({'name': 'Voltaro P9 "site:evil.example" <b>', 'price': '700.00'}), 'Voltaro P9 site evil.example b manual')

    def test_a_page_that_moved_off_the_makers_site_or_to_its_home_is_none(self):
        for end, there in ((GOOD['url'], True), ('https://www.voltaro.com/p9/m.pdf', True), ('https://www.voltaro.com/', False), ('https://cdn.example/p9.pdf', False), (None, False)):
            self.assertEqual(manuals.there(self.item, GOOD['url'], lambda url: end), there, end)


class Find(unittest.TestCase):
    small, model, mail, step, read, buys = (getattr(test_admin.Admin, k) for k in ('small', 'model', 'mail', 'step', 'read', 'buys'))

    def setUp(self):
        test_admin.Admin.setUp(self)
        clock = mock.patch.object(app_admin, 'now', lambda: STAMP)
        clock.start(); self.addCleanup(clock.stop)
        self.searched, self.found, self.lack, self.gate = [], [GOOD], '', None
        self.app.admin_page_there = lambda url: url
        for name, value in (('discover_missing', lambda t: self.lack), ('discover_search', lambda t, query: self.search(query))):
            p = mock.patch.object(DiscoverTemplate, name, value); p.start(); self.addCleanup(p.stop)
        self.mail('Your order 88123', 'Order 88123: Voltaro P9 for € 699.00', {'role': 'order', 'about': 'purchase', 'supplier': 'Shoply', 'order': '88123', 'total': '699.00', 'currency': 'EUR',
                  'items': [{'name': 'Voltaro P9', 'is': 'phone', 'qty': 1, 'price': '699.00'}]}, sender='Shoply <orders@shoply.example>', on='2026-12-01')
        self.read()
        self.id = self.buys()[0]['id']

    def search(self, query):
        self.searched.append(query)
        if isinstance(self.found, Exception):
            raise self.found
        return self.found

    def ask(self, op, **args):
        return self.app.admin_action('admin_page', {'op': op, 'id': self.id, **args}, True)

    def find(self):
        got = self.ask('manual', n=0)
        until = time.monotonic() + 20
        while got.get('looking') and time.monotonic() < until:
            time.sleep(.02)
            got = self.ask('manual', n=0, wait=True)
        return got

    def test_one_kept_while_the_page_asks_is_shown(self):
        with self.store.connect() as db:
            stale = manuals.item_of(db, self.id, 0)
        self.app.admin_looks = {(self.id, stale['name']): ''}
        with mock.patch.object(manuals, 'item_of', side_effect=[stale, {**stale, 'manual': {'url': GOOD['url']}}]):
            self.assertEqual(self.ask('manual', n=0, wait=True)['manual'], {'url': GOOD['url']})

    def test_nothing_is_looked_up_until_asked_then_once_and_kept(self):
        self.assertEqual((self.ask('files')['manuals'], self.searched), ([0], []))
        self.assertEqual(self.find()['manual'], {'url': GOOD['url'], 'title': GOOD['title']})
        self.assertEqual(self.searched, ['Voltaro P9 manual'])
        self.assertEqual((self.ask('files')['manuals'], self.find()['manual']['url'], len(self.searched)), ([], GOOD['url'], 1))
        self.mail('Shipped', 'Order 88123 is shipped', {'role': 'parcel', 'about': 'purchase', 'supplier': 'Shoply', 'order': '88123'}, sender='Shoply <orders@shoply.example>', on='2026-12-05')
        self.read()  # worked out again
        self.assertEqual(self.buys()[0]['items'][0]['manual']['url'], GOOD['url'])
        self.assertNotIn('manual', self.buys()[0].get('set', ()))

    def test_no_sure_one_is_said_and_not_asked_again_for_a_while(self):
        self.found = [{'url': 'https://manualslib.example/p9.pdf', 'title': 'Voltaro P9'}]
        self.assertEqual(self.find()['manual'], {'none': '2026-12-10'})
        self.assertEqual((self.ask('files')['manuals'], self.find()['manual'], len(self.searched)), ([], {'none': '2026-12-10'}, 1))
        self.assertTrue(manuals.asks(self.buys()[0]['items'][0], '2027-01-20T00:00:00+00:00'))

    def test_a_page_that_is_not_there_is_no_manual(self):
        self.app.admin_page_there = lambda url: None
        self.assertEqual(self.find()['manual'], {'none': '2026-12-10'})

    def test_a_search_that_fails_or_cannot_run_keeps_nothing(self):
        for self.found, why in ((None, 'search'), (openclaw_cli.SlotBusy('x', 1), 'busy')):
            self.assertEqual(self.find(), {'missing': why})
        self.lack = 'lookups'
        self.assertEqual(self.find(), {'missing': 'search'})
        self.assertNotIn('manual', self.buys()[0]['items'][0])

    def test_so_many_a_day(self):
        with self.store.connect() as db:
            self.assertEqual([manuals.reserve(db, STAMP) for _ in range(manuals.DAY + 1)], [True] * manuals.DAY + [False])
            self.assertTrue(manuals.reserve(db, '2026-12-11T00:00:00+00:00'))
        self.assertEqual(self.searched, [])

    def test_a_deleted_mail_takes_the_manual_along(self):
        self.find()
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1')
            self.assertEqual(db.execute('SELECT count(*) FROM admin_said').fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
