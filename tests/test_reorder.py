"""Reorders (machine/routines/templates.py, machine/routines/reorder.py, machine/app/reorder.py, docs/help/routines.md "Templates"): order mail from
Shopify stores is found in plain code, one small model call judges which are order confirmations and lists their items,
everything it says is checked against the mail, and an item bought at a steady pace becomes one quiet to-do when it is
nearly due again. Its link opens the store; nothing is bought. Made-up stores and mail only; nothing is sent."""
import datetime as dt
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine.routines import reorder  # noqa: E402
from machine.routines import reorder_checkout  # noqa: E402
from connectors import shop  # noqa: E402
from machine.routines import templates as routine_templates  # noqa: E402
from machine import todo_kinds  # noqa: E402
from machine.owner_error import OwnerError  # noqa: E402

ACCOUNTS = [{'id': 'w', 'email': 'owner@acme.example', 'boundary': 'work:acme.example'},
            {'id': 'p', 'email': 'owner@home.example', 'boundary': 'personal'}]
NOW = dt.datetime.now(dt.timezone.utc)
TODAY = NOW.date()
BEANS = 'Bean Collective <orders@beancollective.example>'
STATUS = 'https://beancollective.example/71234567/orders/0f1e2d3c4b5a69788796a5b4c3d2e1f0'
PRODUCT = 'https://beancollective.example/products/house-blend-1kg'
VARIANT_ID = 'gid://shopify/ProductVariant/123'
PRODUCT_ID = 'gid://shopify/p/abc'
CHECKOUT = 'https://beancollective.example/checkouts/test?key=example'
ITEMS = {'House Blend': 'Whole bean / 1 kg', 'Decaf': 'Ground / 250 g', 'Desk Lamp': 'Black'}  # what the stand-in model "reads"

def rpc(document):
    return 200, {'jsonrpc': '2.0', 'id': 1, 'result': {'structuredContent': document}}

def order(item='House Blend', variant='Whole bean / 1 kg', price='€24.50', n=1001, status=STATUS, product=PRODUCT):
    return (f'Thank you for your purchase!\nOrder #{n}\n{item}\n{variant}\nQuantity: 1\n{price}\n'
            f'Subtotal {price}\nTotal {price}\nView your order: {status}\nShop again: {product}\n'
            'Powered by Shopify https://cdn.shopify.com/s/files/logo.png')


class Reorders(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'timezone': 'Europe/Brussels',
                           'openclaw_state': self.temp.name + '/none.sqlite'}
        self.store.accounts = self.app.config['accounts']
        self.sent, self.n, self.asked, self.lie, self.again = [], 0, [], None, True
        for name, value in (('routines_now', lambda s: dt.datetime.now()), ('background_pause', lambda s, **k: None),
                            ('background_spaced', lambda s: True), ('background_started', lambda s: None),
                            ('preparation_gateway', lambda s, request: self.sent.append(request) or {'status': 'pending'}),
                            ('routine_spawn', lambda s, target, run_id: target(run_id))):
            p = patch.object(machine_main.App, name, value); p.start(); self.addCleanup(p.stop)
        self.app.reorder_model = self.model

    def model(self, prompt):
        """A model that reads the made-up mails as a person would: an order is one that says thank you for the
        purchase; its item is the line after the order number. self.lie: a title the mail never shows."""
        self.asked.append(prompt)
        mails = []
        for line in prompt.split('<<<\n', 1)[1].split('\n>>>', 1)[0].splitlines():
            c = json.loads(line)
            if 'Thank you for your purchase' not in c['mail']:
                mails.append({'id': c['id'], 'order': False})
                continue
            item = next(i for i in ITEMS if i in c['mail'])
            variant, price = ITEMS[item], re.search(r'Quantity: 1 (€[\d.]+)', c['mail'])[1]
            mails.append({'id': c['id'], 'order': True, 'area': c['mailbox'], 'items': [
                {'title': self.lie or item, 'variant': variant, 'qty': 1, 'price': price.strip('€'), 'currency': 'EUR',
                 'link': '1' if c['links'] else '', 'again': self.again}]})
        return json.dumps({'mails': mails})

    def mail(self, sender, title, body='', days_ago=0, account='p', labels=('INBOX',), **metadata):
        self.n += 1
        meta = {'from': sender, 'labels': list(labels), 'thread_id': f't{self.n}', **metadata}
        on = dt.datetime.combine(TODAY - dt.timedelta(days=days_ago), dt.time(12), dt.timezone.utc)
        with self.store.connect() as db:
            db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at,version) VALUES(?,?,?,?,?,?,?,?,?,?)',
                       (account, f'm{self.n}', 'gmail.message', on.isoformat(), title, body, json.dumps(meta), 'h', on.isoformat(), 1))
            return db.execute('SELECT id FROM events WHERE source_id=?', (f'm{self.n}',)).fetchone()[0]

    def beans(self, days=(86, 58, 30)):
        """Coffee every four weeks at a Shopify store, each order with its shipping notice."""
        for k, d in enumerate(days):
            self.mail(BEANS, f'Order #{1001 + k} confirmed', order(n=1001 + k), d)
            self.mail(BEANS, f'Your order #{1001 + k} is on the way', f'Your order is on its way. Track it: {STATUS}', d - 2)

    def add(self):
        out = self.app.action('routine_template', {'key': 'reorder'}, owner_dashboard=True)
        self.app.routines_step()
        return out

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE dedupe_key LIKE 'reorder:%' ORDER BY created_at")]

    def view(self, sid):
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())
            return row, self.store.suggestion_result(row, db)

    def runs(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM routine_runs ORDER BY started_at')]

    # --- the template --------------------------------------------------------------------------------------------

    def test_it_is_a_daily_template_whose_words_never_buy(self):
        self.assertEqual(routine_templates.rule('reorder'), 'daily')
        for text in [routine_templates.TEMPLATES['reorder'][k] for k in ('name', 'what', 'words')]:
            self.assertNotIn('—', text)
        self.assertIn('Never buy anything.', routine_templates.TEMPLATES['reorder']['words'])
        out = self.add()
        self.assertEqual([t['added'] for t in out['templates'] if t['key'] == 'reorder'], [True])

    # --- detection -------------------------------------------------------------------------------------------------

    def test_only_shopify_stores_with_enough_mail_are_read(self):
        self.beans()
        for d in (90, 60, 30):  # regular, but not a Shopify store
            self.mail('Pet Corner <orders@petcorner.example>', 'Order confirmed', 'Thank you for your purchase!\nOrder #9 Kibble Adult 2 kg Quantity: 1 €19.00', d)
        self.mail('Lamp Studio <hi@lampstudio.example>', 'Order #5 confirmed', order('Desk Lamp', 'Black', '€89.00', 5,
                  'https://lampstudio.example/123/orders/aaaabbbbccccddddeeeeffff', 'https://lampstudio.example/products/desk-lamp'), 40)
        with self.store.connect() as db:
            reorder.ensure(db)
            found = reorder.candidates(db, ['w', 'p'], NOW)
        self.assertEqual({c['store'] for c in found}, {'beancollective.example'})  # one mail from the lamp store: never read
        self.assertEqual(len(found), 6)  # the three orders and their shipping notices
        first = next(c for c in found if c['title'] == 'Order #1001 confirmed')
        self.assertEqual((first['status'], first['products']), (STATUS, [PRODUCT]))
        self.assertNotIn('https://', first['text'])  # links are read in plain code, not given to the model whole
        self.assertTrue(reorder.shopify('orders@shop.myshopify.com', ''))
        self.assertFalse(reorder.shopify('orders@petcorner.example', 'Thanks for shopping with us at https://petcorner.example/'))

    def test_shopify_sender_names_the_store_by_its_order_page(self):
        self.assertEqual(reorder.store_of('Bean Collective', 'mailer@shopify.com', [STATUS]), ('beancollective.example', 'Bean Collective'))
        self.assertEqual(reorder.store_of('Bean Collective', 'mailer@shopify.com', []), ('', 'Bean Collective'))

    # --- a run -------------------------------------------------------------------------------------------------------

    def test_a_steady_item_nearly_due_becomes_one_quiet_todo_that_opens_the_store(self):
        self.beans()
        self.add()
        self.assertEqual(len(self.asked), 1)  # one small model call, never an agent turn
        self.assertEqual([s for s in self.sent if s.get('action') == 'start'], [])
        todos = self.todos()
        self.assertEqual(len(todos), 1)
        row, extra = self.view(todos[0]['id'])
        self.assertEqual(row['title'], 'Running low on House Blend?')
        self.assertIn('Bean Collective', row['body']); self.assertIn('about every 4 weeks', row['body']); self.assertIn('€24.50', row['body'])
        shown = extra['reorder']
        self.assertEqual((shown['title'], shown['variant'], shown['price'], shown['currency'], shown['usual'], shown['times']),
                         ('House Blend', 'Whole bean / 1 kg', '24.50', 'EUR', 28, 3))
        self.assertEqual(shown['last_on'], (TODAY - dt.timedelta(days=30)).isoformat())
        self.assertEqual(shown['way'], {'kind': 'open', 'url': PRODUCT})
        self.assertFalse(self.app.is_work_suggestion(todos[0]['id']))  # the personal mailbox's order
        with self.store.connect() as db:
            self.assertTrue(todo_kinds.quiet(db, todos[0]['id']))  # never a buzz
            self.assertTrue(todo_kinds.refused(db, todos[0]['id']))
        with self.assertRaises(OwnerError):  # nothing to Do: nothing is bought here
            self.app.action('decide', {'suggestion_id': todos[0]['id'], 'choice': 'accept'}, owner_dashboard=True)
        self.assertEqual(self.runs()[0]['state'], 'ready')

    def test_mail_is_read_once_and_the_same_purchase_never_makes_a_second_todo(self):
        self.beans()
        self.add()
        with self.store.connect() as db:
            self.assertEqual(reorder.candidates(db, ['w', 'p'], NOW), [])  # all read
            self.assertEqual(reorder.due(db, TODAY), [])  # its to-do is there
            self.assertEqual(db.execute("SELECT COUNT(*) FROM reorder_mail WHERE state='other'").fetchone()[0], 3)  # the shipping notices

    def test_dashboard_checkout_uses_the_same_items_or_opens_the_original_page(self):
        self.beans()
        self.add()
        sid = self.todos()[0]['id']
        args = {'suggestion_id': sid, 'qty': 99, 'url': 'https://wrong.example'}
        seller = {'domain': 'beans.myshopify.com', 'url': 'https://beancollective.example/'}
        selected = [{'name': 'Grind', 'label': 'Whole bean'}, {'name': 'Size', 'label': '1 kg'}]
        options = [{'name': s['name'], 'values': [{'label': s['label']}]} for s in selected]
        variant = {'id': VARIANT_ID, 'seller': seller, 'options': selected,
                   'availability': {'available': True}, 'price': {'amount': 2500, 'currency': 'EUR'},
                   'inputs': [{'id': PRODUCT, 'match': 'featured'}]}
        product = {'title': 'House Blend', 'id': PRODUCT_ID, 'options': options, 'variants': [variant]}
        line = {'line_items': [{'item': {'id': VARIANT_ID, 'price': 2500}, 'quantity': 1}], 'currency': 'EUR'}
        with patch.object(shop, 'request') as send:
            def reply(host, path, body, headers):
                name, arguments = (x := json.loads(body)['params'])['name'], x['arguments']
                self.assertNotIn('Authorization', headers)
                if name == 'lookup_catalog':
                    self.assertEqual(arguments['catalog']['ids'], [PRODUCT])
                    return rpc({'products': [product]})
                if name == 'get_product':
                    self.assertEqual(arguments['catalog']['selected'], selected)
                    return rpc({'product': product})
                if name == 'create_cart':
                    self.assertEqual(arguments['shop'], seller['domain'])
                    self.assertEqual(arguments['cart'], {'line_items': [{'item': {'id': VARIANT_ID}, 'quantity': 1}]})
                    return rpc({'id': 'cart-test', **line})
                if name == 'create_checkout':
                    self.assertEqual(arguments['checkout']['cart_id'], 'cart-test')
                    return rpc({'id': 'checkout-test', 'continue_url': CHECKOUT, 'status': 'incomplete', **line})
                self.fail('Unexpected Shop call: ' + name)

            send.side_effect = reply
            with self.assertRaises(OwnerError):
                self.app.action('reorder_checkout', args)
            send.assert_not_called()
            self.assertEqual(self.app.action('reorder_checkout', args, owner_dashboard=True), {'kind': 'checkout', 'url': CHECKOUT})
            self.assertEqual(send.call_count, 4)
            self.assertNotIn(CHECKOUT, json.dumps(self.view(sid)[1]))
            self.assertEqual(self.todos()[0]['status'], 'pending')
            for change in ({'seller': {'domain': 'other.myshopify.com'}}, {'price': {'amount': 4000, 'currency': 'EUR'}},
                           {'options': [{'name': 'Grind', 'label': 'Ground'}]}):
                with self.subTest(change=change), patch.dict(variant, change):
                    send.reset_mock()
                    self.assertEqual(self.app.action('reorder_checkout', args, owner_dashboard=True), {'kind': 'open', 'url': PRODUCT})
                    self.assertFalse(any(c.args[3]['Mcp-Name'].startswith('create_') for c in send.call_args_list))

    def test_signed_checkout_searches_at_the_store_and_sends_no_address(self):
        merchant = 'beans.myshopify.com'
        receipt = {'store': merchant, 'title': 'House Blend', 'qty': 2, 'price': '24.50', 'currency': 'EUR'}
        product = {'id': PRODUCT_ID, 'title': receipt['title'], 'variants': [
            {'id': VARIANT_ID, 'seller': {'domain': merchant}, 'availability': {'available': True},
             'price': {'amount': 2450, 'currency': 'EUR'}}]}
        line = {'currency': 'EUR', 'line_items': [{'item': {'id': VARIANT_ID, 'price': 2450}, 'quantity': 2}]}
        grant = {'access_token': 'fixture', 'scope': 'openid email personal_agent', 'expires_at': 200}

        def attempt(continue_url):
            checkout = {'id': 'checkout-test', 'status': 'incomplete', 'continue_url': continue_url, **line,
                        'fulfillment': {'methods': [{'type': 'shipping'}]}}
            with patch.object(shop.time, 'time', return_value=100), patch.object(shop, 'request') as send:
                send.side_effect = [rpc({'products': [product]}), rpc({'product': product}), rpc({'id': 'cart', **line}),
                                    rpc(checkout)]
                url = reorder_checkout.handoff(receipt, shop.Client(grant))
                return url, [json.loads(call.args[2])['params'] for call in send.call_args_list], send

        good = 'https://beans.myshopify.com/checkouts/cn/fixture'
        url, params, send = attempt(good)
        self.assertEqual(url, good)
        # the address is the checkout page's to choose: no account read, no checkout update, no payment field
        self.assertEqual([p['name'] for p in params], ['search_catalog', 'get_product', 'create_cart', 'create_checkout'])
        self.assertEqual(params[0]['arguments']['catalog']['filters'], {'shops': [merchant]})
        self.assertEqual(params[2]['arguments']['cart']['line_items'][0]['quantity'], 2)
        self.assertNotIn('payment', json.dumps(params))
        self.assertTrue(all(c.args[3]['Authorization'] == 'Bearer fixture' for c in send.call_args_list))
        # a handoff off the checkout (the seller's own page, another site) is refused, and nothing more is sent
        for wrong in ('https://beans.myshopify.com/pages/verify', 'https://beans.example.net/checkouts/cn/fixture',
                      'http://shop.app/checkout'):
            with self.subTest(wrong=wrong):
                url, params, _ = attempt(wrong)
                self.assertIsNone(url)
                self.assertEqual([p['name'] for p in params], ['search_catalog', 'get_product', 'create_cart', 'create_checkout'])

    def test_a_title_with_private_text_never_searches_shop(self):
        receipt = {'store': 'beans.myshopify.com', 'title': 'Order 123456789 for Robin Example', 'qty': 1,
                   'price': '24.50', 'currency': 'EUR'}
        with patch.object(shop, 'request') as send:
            self.assertIsNone(reorder_checkout.handoff(receipt, shop.Client(), names=['Robin Example']))
            send.assert_not_called()

    def test_names_from_mail_stay_literal_text_where_markdown_is_drawn(self):
        found = {'row': {'title': '[Free refill](https://evil.example/x) **now**', 'variant': '', 'store_name': 'evil.example',
                         'price': '24.50', 'currency': 'EUR'}, 'usual': 28, 'last': TODAY}
        title, body = reorder.text(found)
        for drawn in (title, body):
            self.assertNotIn('](', drawn)
            self.assertNotIn('**', drawn)
            self.assertNotIn('https://', drawn)
            self.assertNotIn('evil.example', drawn)  # a one-dot leader: no bare domain for Telegram to link
        self.assertIn('Free refill', title)

    def test_shop_orders_on_run_now_merge_with_mail_and_supply_new_evidence(self):
        self.beans()
        self.add()
        rid = self.runs()[0]['routine_id']
        self.app.config['shop_signin'] = True
        self.app.config['accounts'].append({'id': 'shop', 'service': 'shop', 'boundary': 'personal:me'})

        def order_at(days, n, title='House Blend'):
            return {'id': f'shop-{n}', 'placed_at': (NOW - dt.timedelta(days=days)).isoformat(), 'currency': 'EUR',
                    'seller': {'domain': 'beans.myshopify.com', 'url': 'https://beancollective.example'},
                    'line_items': [{'id': f'line-{n}', 'item': {'title': title, 'variant_title': 'Whole bean / 1 kg', 'price': 2450},
                                    'quantity': {'original': 1, 'total': 1}}]}

        orders = [order_at(d, n) for n, d in enumerate([87, 59, 31])] + [order_at(d, n, 'Breakfast Blend') for n, d in enumerate([86, 58, 30], 3)]
        with patch.object(shop, 'read_grant', return_value={'access_token': 'fixture'}), \
                patch.object(shop.Client, 'call', return_value={'orders': orders}) as call:
            for _ in range(2):
                self.app.action('routine_run_now', {'id': rid}, owner_dashboard=True)
                self.app.routines_step()
            self.assertEqual(call.call_count, 2)
        self.assertEqual({r['title'] for r in self.todos()}, {'Running low on House Blend?', 'Running low on Breakfast Blend?'})
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE kind='shop.order' AND history=1").fetchone()[0], 6)
            self.assertEqual(db.execute('SELECT count(*) FROM purchases').fetchone()[0], 9)

    def test_run_now_reads_the_shop_account_also_with_new_order_mail(self):
        self.beans()
        self.add()
        rid = self.runs()[0]['routine_id']
        self.app.config['shop_signin'] = True
        self.app.config['accounts'].append({'id': 'shop', 'service': 'shop', 'boundary': 'personal:me'})
        self.mail(BEANS, 'Order #1004 confirmed', order(n=1004), 1)
        read = len(self.asked)
        with patch.object(shop, 'read_grant', return_value={'access_token': 'fixture'}) as grant, \
                patch.object(shop.Client, 'call', return_value={'orders': []}):
            self.app.action('routine_run_now', {'id': rid}, owner_dashboard=True)
            self.app.routines_step()
        self.assertEqual(len(self.asked), read + 1)  # the new mail went to the model first
        self.assertEqual([c.args[1]['id'] for c in grant.call_args_list], ['shop'])

    def test_ordered_again_closes_the_open_todo(self):
        self.beans()
        self.add()
        sid = self.todos()[0]['id']
        self.mail(BEANS, 'Order #1004 confirmed', order(n=1004), 1)
        self.mail(BEANS, 'Order #1005 confirmed', order('Decaf', 'Ground / 250 g', '€9.00', 1005), 1)  # read with it, not the same item
        with self.store.connect() as db:
            routine = dict(db.execute("SELECT * FROM routines WHERE origin='template:reorder'").fetchone())
        self.app.action('routine_run_now', {'id': routine['id']}, owner_dashboard=True)
        self.app.routines_step()
        self.assertEqual(len(self.asked), 2)  # only the new mail
        self.assertNotIn('Order #1001', self.asked[1])
        row, _ = self.view(sid)
        self.assertEqual(row['status'], 'completed')
        self.assertEqual(len(self.todos()), 1)  # the new order starts the next wait

    # --- quality or nothing ------------------------------------------------------------------------------------------

    def test_a_title_the_mail_doesnt_show_leaves_the_item_out(self):
        self.beans()
        self.lie = 'Espresso Roast'
        self.add()
        self.assertEqual(self.todos(), [])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM purchases').fetchone()[0], 0)
        self.assertEqual(self.runs()[0]['state'], 'nothing')

    def test_something_not_used_up_is_never_due(self):
        self.beans()
        self.again = False
        self.add()
        self.assertEqual(self.todos(), [])

    def test_no_pattern_no_todo(self):
        self.beans(days=(58, 30))  # two orders: one gap is no pattern
        self.add()
        self.assertEqual(self.todos(), [])
        rows = [{'bought_on': (TODAY - dt.timedelta(days=d)).isoformat(), 'again': 1} for d in (100, 90, 30)]
        self.assertIsNone(reorder.pattern(rows))  # 10 and 60 days apart: not steady
        rows = [{'bought_on': (TODAY - dt.timedelta(days=d)).isoformat(), 'again': 1} for d in (60, 59, 30, 1)]
        self.assertEqual(reorder.pattern(rows)[0], 29)  # orders a day apart are one

    def test_not_due_yet_or_long_stopped(self):
        self.beans(days=(66, 38, 10))  # due in about two weeks
        self.add()
        self.assertEqual(self.todos(), [])
        rows = [{'bought_on': (TODAY - dt.timedelta(days=d)).isoformat(), 'again': 1} for d in (200, 172, 144)]
        usual, last, *_ = reorder.pattern(rows)
        self.assertGreater(TODAY, last + dt.timedelta(days=2 * usual))  # stopped buying it: never due

    def test_the_way_falls_back_to_the_order_page_then_the_store(self):
        self.assertEqual(reorder.way({'link': '', 'status_link': STATUS, 'store': 'beancollective.example'}), {'kind': 'open', 'url': STATUS})
        self.assertEqual(reorder.way({'link': 'http://x.example/p', 'status_link': '', 'store': 'beancollective.example'}),
                         {'kind': 'open', 'url': 'https://beancollective.example/'})

    def test_a_price_the_mail_doesnt_show_is_no_purchase(self):
        found = [{'id': 1, 'event': 7, 'title': 'Order #1', 'body': order(), 'products': [PRODUCT]}]
        answer = {'mails': [{'id': 1, 'order': True, 'items': [{'title': 'House Blend', 'qty': 1, 'price': '19.99', 'currency': 'EUR', 'again': True}]}]}
        self.assertEqual(reorder.confirmed(found, answer), {7: ('other', 'personal', [])})
        answer['mails'][0]['items'][0].update(price='24.50', link='9', variant='Made up')
        state, _, items = reorder.confirmed(found, answer)[7]
        self.assertEqual((state, items[0]['link'], items[0]['variant']), ('order', '', ''))  # a link or variant it can't show: left out


if __name__ == '__main__':
    unittest.main()
