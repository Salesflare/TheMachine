"""Ordinary to-dos with a stand-in preparation agent and a stubbed Shop MCP. No real carts or payments."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from connectors import shop
from machine.owner_error import OwnerError


CHECKOUT = 'https://supply.example/checkouts/fixture?key=fixture'
SEARCH = {'query': 'black ink cartridge compatible with DeskJet 4100', 'country': 'CA', 'currency': 'CAD', 'max_price': 6000}


def product(number, title, price=2599, available=True):
    return {'title': title, 'description': {'plain': '<p>Black, compatible with DeskJet 4100.</p>'}, 'variants': [{
        'id': f'gid://shopify/ProductVariant/{number}', 'seller': {'domain': 'supplies.myshopify.com',
            'name': 'Supply Store', 'url': 'https://supply.example'},
        'price': {'amount': price, 'currency': 'CAD'}, 'availability': {'available': available},
        'options': [{'name': 'Color', 'label': 'Black'}],
        'media': [{'type': 'image', 'url': f'https://cdn.shopify.com/s/files/fixture/{number}.png'}],
    }]}


class ShoppingTodo(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.app.config = {'accounts': [{'id': 'mail', 'service': 'gmail', 'boundary': 'personal:me'}],
                           'openclaw_workspace': temp.name}
        self.store.accounts = self.app.config['accounts']
        self.app.background_pause = lambda **_: None
        self.calls, self.catalog, self.changed_price = [], [], False
        patcher = patch.object(shop, 'request', side_effect=self.mcp)
        self.network = patcher.start()
        self.addCleanup(patcher.stop)

    def mcp(self, host, path, body, headers):
        name, args = headers['Mcp-Name'], json.loads(body)['params']['arguments']
        self.assertEqual((host, path), ('mcp.shop.com', '/'))
        self.calls.append((name, args, 'Authorization' in headers))
        variant = 'gid://shopify/ProductVariant/2'
        price = 3999 if self.changed_price else 3099
        line = {'currency': 'CAD', 'line_items': [{'quantity': 1, 'item': {'id': variant, 'price': price}}]}
        if name == 'search_catalog':
            self.assertNotIn('Authorization', headers)
            result = {'products': self.catalog}
        elif name == 'create_cart':
            self.assertEqual(args['shop'], 'supplies.myshopify.com')
            self.assertEqual(args['cart']['line_items'], [{'quantity': 1, 'item': {'id': variant}}])
            result = {'id': 'cart-fixture', **line}
        elif name == 'create_checkout':
            self.assertEqual(args['checkout'], {'cart_id': 'cart-fixture', 'line_items': [], 'context': {'reviewer': 'human'}})
            result = {'id': 'checkout-fixture', 'status': 'incomplete', 'continue_url': CHECKOUT, **line,
                      'fulfillment': {'methods': [{'type': 'shipping'}]}}
        elif name == 'get_account':
            result = {'preferred_address_id': 'home', 'addresses': [{'id': 'home', 'address_country': 'CA'}]}
        elif name == 'update_checkout':
            self.assertEqual(args['checkout']['fulfillment']['methods'][0]['selected_destination_id'], 'home')
            self.assertNotIn('payment', args['checkout'])
            result = args['checkout']
        else:
            self.fail(f'Unexpected Shop call: {name}')
        return 200, {'result': {'structuredContent': result}}

    def run_todo(self, title, body):
        sid = self.app.action('card_new', {'text': title + '\n' + body, 'scope': 'personal'}, owner_dashboard=True)['id']
        self.store.decide(sid, 'accept', '', 'tap-do-it', 'dashboard')
        starts = []
        self.app.preparation_step(lambda run: starts.append(run) or {'status': 'admitted'})
        job = next(s for s in starts if s['action'] == 'start')
        self.assertIn('judge that by what the owner needs done', job['message'])
        return sid, job['job_id']

    def result(self, sid):
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())
            return row, self.store.suggestion_result(row, db)

    def buy(self):
        sid, job = self.run_todo('Replace the cartridge in the desk printer', 'Get black ink for the DeskJet 4100, up to 60 CAD.')
        candidates = self.app.action('shop_search', {'_prep_run': job, **SEARCH})['candidates']
        self.app.action('prepare', {'suggestion_id': sid, 'job_id': job, 'shop_picks': [c['number'] for c in candidates]})
        return sid, job, candidates

    def test_buying_todo_presents_products_and_only_owner_pick_creates_checkout(self):
        self.catalog = [product(1, 'Black Ink'), product(2, 'Black Ink XL', 3099), product(3, 'Over budget', 6500),
                        product(4, 'Unavailable', available=False)]
        sid, job, candidates = self.buy()
        self.assertEqual([c['title'] for c in candidates], ['Black Ink', 'Black Ink XL'])
        self.assertEqual(self.calls, [('search_catalog', {'catalog': {'query': SEARCH['query'], 'pagination': {'limit': 12},
            'context': {'address_country': 'CA', 'currency': 'CAD'}, 'filters': {'price': {'max': 6000}}}}, False)])
        row, view = self.result(sid)
        self.assertEqual(row['status'], 'prepared')
        result, = view['next_actions']
        self.assertEqual((result['kind'], result['revision']), ('shop', job))
        self.assertEqual([(p['store'], p['amount'], p['currency'], p['image']) for p in result['items']], [
            ('Supply Store', 2599, 'CAD', 'https://cdn.shopify.com/s/files/fixture/1.png'),
            ('Supply Store', 3099, 'CAD', 'https://cdn.shopify.com/s/files/fixture/2.png')])
        pick = {'suggestion_id': sid, 'revision': job, 'number': 2}
        with self.assertRaises(OwnerError):
            self.app.action('shop_pick', pick)
        with self.assertRaises(OwnerError):
            self.app.action('shop_pick', {**pick, 'revision': 'stale'}, owner_dashboard=True)
        self.assertEqual(len(self.calls), 1)
        self.assertEqual(self.app.action('shop_pick', pick, owner_dashboard=True), {'kind': 'checkout', 'url': CHECKOUT})
        self.assertEqual([n for n, _, _ in self.calls], ['search_catalog', 'create_cart', 'create_checkout'])
        self.assertEqual(self.result(sid)[0]['status'], 'prepared')
        with self.store.connect() as db:
            record = db.execute("SELECT params,result FROM preparation_calls WHERE job_id=? AND tool='shop_pick'", (job,)).fetchone()
            self.assertEqual(json.loads(record['params'])['number'], 2)
            self.assertEqual(json.loads(record['result']), {'handoff': True})

    def test_no_good_matches_saves_no_products(self):
        self.catalog = [product(1, 'Wrong printer model')]
        sid, job = self.run_todo('Order new printer ink', 'Only cartridges known to fit the desk printer.')
        search = self.app.action('shop_search', {'_prep_run': job, **SEARCH})
        self.assertEqual(len(search['candidates']), 1)  # catalog returned something; the agent doesn't pad the result
        self.app.action('prepare', {'suggestion_id': sid, 'job_id': job, 'shop_picks': []})
        row, view = self.result(sid)
        self.assertIn('couldn’t find enough good matches', row['body'])
        self.assertFalse(view.get('next_actions'))
        self.assertEqual([n for n, _, _ in self.calls], ['search_catalog'])

    def test_non_buying_todo_uses_normal_preparation_without_shop(self):
        sid, job = self.run_todo('File the invoice for the ink order', 'It was already purchased. Find the invoice and file it.')
        self.app.action('prepare', {'suggestion_id': sid, 'job_id': job, 'body': 'Filed the invoice.', 'outcome': 'done'})
        self.assertFalse(self.result(sid)[1].get('next_actions'))
        self.network.assert_not_called()

    def test_signed_pick_uses_existing_handoff_and_does_not_pay(self):
        self.catalog = [product(1, 'Black Ink'), product(2, 'Black Ink XL', 3099)]
        self.app.config['shop_signin'] = True
        self.app.config['accounts'].append({'id': 'fixture-shop', 'service': 'shop', 'boundary': 'personal:me'})
        sid, job, _ = self.buy()
        grant = {'access_token': 'fixture-grant', 'scope': 'personal_agent', 'expires_at': 4102444800}
        with patch.object(shop, 'read_grant', return_value=grant):
            self.assertEqual(self.app.action('shop_pick', {'suggestion_id': sid, 'revision': job, 'number': 2},
                                             owner_dashboard=True)['url'], CHECKOUT)
        self.assertEqual([(n, signed) for n, _, signed in self.calls], [
            ('search_catalog', False), ('create_cart', True), ('create_checkout', True), ('get_account', True), ('update_checkout', True)])

    def test_pick_refuses_price_changes_and_search_cannot_run_outside_preparation(self):
        with self.assertRaises(OwnerError):
            self.app.action('shop_search', SEARCH)
        self.network.assert_not_called()
        self.catalog = [product(1, 'Black Ink'), product(2, 'Black Ink XL', 3099)]
        sid, job, _ = self.buy()
        self.changed_price = True
        with self.assertRaisesRegex(OwnerError, 'price or availability'):
            self.app.action('shop_pick', {'suggestion_id': sid, 'revision': job, 'number': 2}, owner_dashboard=True)
        self.assertEqual([n for n, _, _ in self.calls], ['search_catalog', 'create_cart'])
