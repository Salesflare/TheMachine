"""Connected AIs, list_purchases and get_purchase (docs/ai-connections.md, Purchases and bills), and `ask` on the same: what Admin worked out of
the owner's mail, per item only what this connection may read and what its side pays. Made-up mail and what a model would read in it; no model call."""
import datetime as dt
import json
import re
from unittest import mock

from machine import ai_access, owner_tools
from machine.admin import by_hand, find, lines, papers, payers, rows, sieve, subs
from machine.app import ai_purchases
from machine.search import ask as search_ask
from test_ai_access import LISTED, Base, a

TOOLS = ('list_purchases', 'get_purchase')
IBAN, CARD = 'BE68 5390 0754 7034', '4111 1111 1111 1111'


def load(app, found):
    """[(account, days ago, subject, sender, body, papers)] read as machine/app/admin.py does. The ids of the mails."""
    stamp, accounts, ids = a.now(), app.config['accounts'], []
    today = a.local_day_text(stamp) if hasattr(a, 'local_day_text') else stamp[:10]
    for account, ago, title, sender, body, _ in found:
        with app.store.connect() as db:
            key = f"buy{db.execute('SELECT count(*) FROM events').fetchone()[0]}"
        at = (dt.datetime.fromisoformat(stamp) - dt.timedelta(days=ago)).isoformat()
        app.store.commit_page(account, {}, [{'account_id': account, 'source_id': key, 'kind': 'gmail.message', 'occurred_at': at, 'title': title, 'body': body, 'deleted': False,
                                             'metadata': {'from': sender, 'labels': ['INBOX'], 'thread_id': key}}], record_sync=False)
        with app.store.connect() as db:
            ids.append(db.execute('SELECT id FROM events WHERE source_id=?', (key,)).fetchone()[0])
    reply = {i: x[5] for i, x in zip(ids, found)}
    with app.store.connect() as db:
        papers.ensure(db)
        days = db.execute('SELECT id,occurred_at FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),)).fetchall()
        sieve.collect(db, ({'top': max(ids) + 1, 'bottom': 1, 'near': 'done', 'day': today, 'shop': today}, [(r[0], r[1], 1) for r in days]), stamp)
        while lines.fill(db):
            pass
    while True:
        with app.store.connect() as db:
            mails, _ = papers.pending(db, stamp, papers.areas(accounts))
            if not mails:
                break
            kept = papers.answered(db, mails, papers.parse(json.dumps({str(m['id']): reply[m['id']] for m in mails}), mails, ''), stamp)
        assert kept == len(mails), 'a made-up paper did not hold up against its mail'
    settle(app)
    return ids


def settle(app):
    while rows.settle(app.store, app.config['accounts'], a.now()[:10]):
        pass


def ago(days):
    return (dt.datetime.fromisoformat(a.now()) - dt.timedelta(days=days)).date().isoformat()


def order(account, days, shop, number, thing, kind, total, extra='', **more):
    on = ago(days)
    return (account, days, f'Your order {number}', f'{shop} <orders@{shop.lower()}.example>', f'{shop} order {number}, {on}\n{thing} €{total}\nTotal €{total}{extra}',
            [{'role': 'order', 'about': 'purchase', 'supplier': shop, 'order': number, 'date': on, 'total': total, 'currency': 'EUR', 'items': [{'name': thing, 'is': kind, 'qty': 1}], **more}])


def monthly(account, days, maker, plan, total, about='subscription', **more):
    billed = f"\nBilled to {more['billed']}" if more.get('billed') else ''
    return (account, days, f'{maker} invoice', f'{maker} <billing@{maker.lower()}.example>', f'{maker} {plan} per month €{total}, invoice R-{days}{ord(maker[0])}{billed}',
            [{'role': 'invoice', 'about': about, 'supplier': maker, 'plan': plan, 'invoice': f'R-{days}{ord(maker[0])}', 'total': total, 'currency': 'EUR', 'period': 'month', **more}])


def invoice(account, days, maker, total, site='', box='billing', title='', extra='', **more):
    return (account, days, title or f'{maker} invoice', f'{maker} <{box}@{site or maker.lower()}.example>', f'{maker} invoice V-{days}77\nTotal €{total}{extra}',
            [{'role': 'invoice', 'about': 'purchase', 'supplier': maker, 'invoice': f'V-{days}77', 'total': total, 'currency': 'EUR', **more}])


class Purchases(Base):
    def setUp(self):
        super().setUp()
        self.app.config.update(admin=True, owner_name='Pat Owner')
        search_ask._asked.clear()

    def bearer(self, area='both', messages=1):
        token = self.signed_in('read', area)[1]['access_token']
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=? WHERE id=(SELECT id FROM ai_connections ORDER BY rowid DESC LIMIT 1)', (messages,))
        return token

    def listed(self, area='both', **args):
        wrong, out = self.tool(self.bearer(area), 'list_purchases', **args)
        self.assertFalse(wrong, out)
        return out

    def names(self, out):
        return sorted(re.sub(r'</?untrusted[^>]*>', '', (i.get('things') or [i.get('name') or i.get('company')])[0]) for i in out['items'])

    def household(self):
        parcel = ('p', 1, 'Order SW-20: ready', 'Stridewell <orders@stridewell.example>', f'Stridewell order SW-20\nReady to pick up. Pickup point: Corner Kiosk. Code 4821. Pick it up by {ago(-5)}.',
                  [{'role': 'parcel', 'supplier': 'Stridewell', 'order': 'SW-20', 'parcels': [{'state': 'pickup', 'place': 'Corner Kiosk', 'code': '4821', 'until': ago(-5)}]}])
        return load(self.app, [order('p', 200, 'Voltaro', 'VO-1', 'Voltaro P9', 'phone', '699.00'), order('p', 5, 'Stridewell', 'SW-20', 'Running shoes', 'shoes', '94.95'), parcel,
                               order('w', 9, 'Deskly', 'DE-7', 'Desk chair', 'chair', '249.00', '\nBilled to Acme', billed='Acme', company=True),
                               *(monthly('p', d, 'Streamo', 'Family', '15.00') for d in (65, 35, 5)), *(monthly('w', d, 'Cloudry', 'Team', '40.00', billed='Acme', company=True) for d in (64, 34, 4))])

    # --- what goes out ----------------------------------------------------------------------------------------------

    def test_what_was_bought_with_its_total(self):
        self.household()
        out = self.listed()
        self.assertEqual(self.names(out), ['Desk chair', 'Running shoes', 'Voltaro P9'])
        self.assertEqual(out['totals']['purchases']['count'], 3)
        self.assertEqual(out['totals']['purchases']['total'], ['EUR 1042.95'])
        self.assertIn('never add amounts up yourself', out['note'])
        few = self.listed(limit=1)
        self.assertEqual((len(few['items']), few['found'], few['next_offset'], few['totals']), (1, 3, 1, out['totals']))  # over all of them, not only the one shown
        self.assertEqual(self.names(self.listed(after=ago(30))), ['Desk chair', 'Running shoes'])

    def test_a_thing_is_found_by_what_it_is(self):
        self.household()
        found = self.listed(query='phone')['items']
        self.assertEqual([(i['total'], i['kind']) for i in found], [('EUR 699.00', 'purchase')])
        self.assertIn('Voltaro P9', found[0]['things'][0])

    def test_what_subscriptions_cost_a_year_by_who_pays(self):
        self.household()
        out = self.listed(kind='subscription')
        self.assertEqual({s['paid_by']: s['a_year'] for s in out['totals']['subscriptions']}, {'Personal': 'EUR 180.00', 'Acme': 'EUR 480.00'})
        self.assertEqual(self.names(self.listed(kind='subscription', paid_by='personal')), ['Streamo Family'])
        self.assertEqual(self.names(self.listed(kind='subscription', paid_by='acme')), ['Cloudry Team'])

    def test_a_parcel_without_its_pickup_code(self):
        self.household()
        out = self.listed(kind='parcel')
        parcel, = out['items'][0]['parcels']
        self.assertIn('Corner Kiosk', parcel['pick_up_at'])
        for said in (out, self.tool(self.bearer(), 'get_purchase', id=out['items'][0]['id'])[1]):
            self.assertNotIn('4821', json.dumps(said))

    def test_what_can_go_back_also_without_word_that_it_came(self):
        arrived = ('p', 6, 'Order NL-3: delivered', 'Nordlight <orders@nordlight.example>', 'Nordlight order NL-3\nYour parcel was delivered.', [{'role': 'parcel', 'supplier': 'Nordlight', 'order': 'NL-3', 'parcels': [{'state': 'delivered'}]}])
        terms = dict(extra='\nReturns: within 30 days of your order.', return_days=30, return_from='order')
        load(self.app, [order('p', 9, 'Nordlight', 'NL-3', 'Floor lamp', 'lamp', '79.00', **terms), arrived, order('p', 12, 'Fjordline', 'FL-5', 'Wool coat', 'coat', '189.00', **terms),
                        order('p', 60, 'Tern', 'TT-4', 'Drill', 'drill', '134.50', **terms)])
        items = self.listed(kind='return')['items']
        self.assertEqual([(i['return_by']['day'], i.get('arrived')) for i in items], [(ago(-18), 'no email says so yet'), (ago(-21), None)])  # the first to end on top

    def test_one_with_the_ids_of_its_emails(self):
        ids = self.household()
        token = self.bearer()
        item = self.tool(token, 'list_purchases', query='running shoes')[1]['items'][0]
        wrong, one = self.tool(token, 'get_purchase', id=item['id'])
        self.assertFalse(wrong, one)
        self.assertEqual({e['id'] for e in one['emails']}, {ids[1], ids[2]})
        self.assertEqual(one['proof_of_payment'], 'none seen')
        self.assertFalse(self.tool(token, 'read_thread', id=one['emails'][0]['id'])[0])
        sub = self.tool(token, 'list_purchases', query='streamo')[1]['items'][0]
        self.assertEqual(len(self.tool(token, 'get_purchase', id=sub['id'])[1]['invoices_no_proof_of_payment']), 3)
        self.assertTrue(self.tool(token, 'get_purchase', id='nothing')[0])

    def test_no_bank_or_card_number_and_others_words_marked(self):
        name = f'Lamp {IBAN} {CARD}'
        load(self.app, [order('p', 3, 'Nordlight', 'NL-3', name, 'lamp', '79.00')])
        out = self.listed()
        for said in (out, self.tool(self.bearer(), 'get_purchase', id=out['items'][0]['id'])[1]):
            for number in (IBAN, CARD, IBAN[-9:], CARD[-9:]):
                self.assertNotIn(number, json.dumps(said))
        self.assertTrue(out['items'][0]['things'][0].startswith('<untrusted source="messages">Lamp'))

    # --- who may have what ------------------------------------------------------------------------------------------

    def test_work_gets_nothing_personal(self):
        ids = self.household()
        token = self.bearer('work')
        said = [self.tool(token, 'list_purchases', **args)[1] for args in ({}, {'kind': 'subscription'}, {'kind': 'parcel'}, {'kind': 'bill'}, {'kind': 'voucher'}, {'kind': 'return'}, {'query': 'phone'}, {'query': 'streamo'}, {'query': 'shoes'})]
        for word in ('Voltaro', 'Stridewell', 'Streamo', 'shoes', '699', '180.00'):
            self.assertNotIn(word, json.dumps([{k: v for k, v in x.items() if k != 'note'} for x in said]), word)
        self.assertEqual((self.names(said[0]), self.names(said[1])), (['Desk chair'], ['Cloudry Team']))
        self.assertEqual(said[0]['totals']['purchases']['total'], ['EUR 249.00'])
        for item in self.listed('personal')['items']:
            self.assertTrue(self.tool(token, 'get_purchase', id=item['id'])[0])  # also by its id
        self.assertTrue(self.tool(token, 'list_purchases', area='personal')[0])
        self.assertTrue(self.tool(token, 'read_thread', id=ids[0])[0])

    def test_personal_gets_nothing_of_work(self):
        self.household()
        self.assertEqual(self.names(self.listed('personal')), ['Running shoes', 'Voltaro P9'])
        self.assertEqual(self.names(self.tool(self.bearer(), 'list_purchases', area='personal')[1]), ['Running shoes', 'Voltaro P9'])

    def test_a_personal_purchase_in_a_work_mailbox_stays_personal(self):
        load(self.app, [order('w', 9, 'Deskly', 'DE-7', 'Desk chair', 'chair', '249.00'), order('w', 6, 'Tandartspraktijk', 'TP-1', 'Behandeling', 'dental care', '180.00')])
        self.assertEqual(self.names(self.listed('work')), ['Desk chair'])  # nobody said whose the dentist is: not Work's
        with self.db() as db:
            payers.pin(db, 'Deskly', payers.PERSONAL)
        self.assertEqual(self.listed('work')['found'], 0)
        self.assertEqual(self.names(self.listed('both')), ['Behandeling', 'Desk chair'])

    def test_other_bills_go_by_who_pays_them(self):
        load(self.app, [invoice('p', 9, 'Townhall', '210.00'), invoice('p', 70, 'Townhall', '90.00'), invoice('w', 8, 'Ledgerly', '350.00'), invoice('w', 40, 'Ledgerly', '150.00')])
        work, home = self.listed('work', kind='bill'), self.listed('personal', kind='bill')
        self.assertEqual((self.names(work), self.names(home)), (['Ledgerly'], ['Townhall']))
        self.assertEqual((work['totals']['bills']['invoiced_past_year'], home['totals']['bills']['invoiced_past_year']), (['EUR 500.00'], ['EUR 300.00']))
        self.assertEqual(self.listed('work', kind='bill', after=ago(20))['totals']['bills']['invoiced_in_that_time'], ['EUR 350.00'])
        bill = self.tool(self.bearer(), 'get_purchase', id=work['items'][0]['id'])[1]
        self.assertEqual(len([b['email'] for b in bill['bills']]), 2)
        with self.db() as db:
            payers.pin(db, 'Ledgerly', payers.PERSONAL)
        self.assertEqual(self.listed('work', kind='bill')['found'], 0)

    def test_a_company_moved_by_hand_leaves_work_under_all_its_names(self):
        """Also when nothing of the name it was moved under may be seen there, for the list, a single one and Ask."""
        found = [(8, 'Ledgerly', '350.00', 'one'), (40, 'Ledgerly', '150.00', 'one'), (12, 'Ledgerly Books', '75.00', 'two'), (50, 'Ledgerly Books', '70.00', 'two')]
        load(self.app, [invoice('w', d, name, total, 'ledgerly', box) for d, name, total, box in found])
        next(x for x in self.app.config['accounts'] if x['id'] == 'w')['exclude'] = [{'senders': ['one@ledgerly.example']}]
        line, = self.listed('work', kind='bill')['items']  # the other name alone
        self.assertEqual(line['invoiced_past_year']['total'], 'EUR 145.00')
        self.assertIn('145.00', self.asks('work', 'Ledgerly'))
        with self.db() as db:
            first = next(r[0] for r in db.execute('SELECT id,said FROM admin_buys') if json.loads(r[1])['supplier'] == 'Ledgerly')
            subs.move(db, first, payers.PERSONAL, self.app.config['accounts'], a.now())
        settle(self.app)
        self.assertEqual((self.listed('work', kind='bill')['found'], self.listed('work', query='ledgerly')['found']), (0, 0))
        self.assertTrue(self.tool(self.bearer('work'), 'get_purchase', id=line['id'])[0])
        self.assertNotIn('145.00', self.asks('work', 'Ledgerly'))
        self.assertEqual(self.listed(kind='bill', paid_by='personal')['found'], 1)

    def asks(self, area, *words):
        """What Ask's block of this has for a connection."""
        with self.db() as db:
            seen = ai_purchases.Seen(self.app, db, {'id': 'c', 'level': 'read', 'area': area, 'messages': 1})
            rows_, total = find.search(db, {'words': list(words)}, None, None, seen.among)
        return json.dumps([rows_, total], default=str)

    def test_a_health_bill_stays_out_of_work_also_when_the_employer_pays(self):
        load(self.app, [order('w', 6, 'Tandartspraktijk', 'TP-1', 'Behandeling', 'dental care', '180.00', '\nBilled to Acme', billed='Acme', company=True),
                        order('w', 9, 'Deskly', 'DE-7', 'Desk chair', 'chair', '249.00', '\nBilled to Acme', billed='Acme', company=True)])
        self.assertEqual(self.names(self.listed('work')), ['Desk chair'])
        self.assertNotIn('180.00', self.asks('work', 'Tandartspraktijk'))
        with self.db() as db:
            payers.pin(db, 'Tandartspraktijk', payers.WORK)  # the owner's own word
        self.assertEqual(self.names(self.listed('work')), ['Behandeling', 'Desk chair'])

    def test_no_file_names_and_no_long_numbers_in_a_subject(self):
        for number in ('1234567890', '123-4567890-12', '12.34.56.78.90', '1234 5678', '12–34–56–78'):
            self.assertNotRegex(ai_purchases._mark(f'Invoice {number} due'), r'\d')
        self.assertIn('Nova 9 128 GB', ai_purchases._mark('Nova 9 128 GB'))
        event, = load(self.app, [order('p', 3, 'Nordlight', 'NL-3', 'Floor lamp', 'lamp', '79.00')])
        with self.db() as db:
            db.execute("UPDATE events SET title='Pay to 123-4567890-12',metadata=json_set(metadata,'$.attachments',json('[{\"name\":\"account 1234567890.pdf\"}]')) WHERE id=?", (event,))
        one = json.dumps(self.tool(self.bearer(), 'get_purchase', id=self.listed()['items'][0]['id'])[1])
        self.assertIn('Pay to', one)
        for kept in ('4567890', '1234567890', '.pdf'):
            self.assertNotIn(kept, one)

    def test_what_is_hidden_never_decides_what_is_found(self):
        load(self.app, [order('w', 9, 'Deskly', 'DE-7', 'Desk chair', 'chair', '249.00'), order('p', 5, 'Homely', 'HO-7', 'Ergonomic office chairs', 'ergonomic office chair', '349.00')])
        self.assertEqual(self.names(self.listed('both', query='ergonomic office chairs')), ['Ergonomic office chairs'])
        self.assertEqual(self.names(self.listed('work', query='ergonomic office chairs')), ['Desk chair'])
        found = self.asks('work', 'ergonomic', 'office', 'chairs')
        self.assertIn('Desk chair', found)
        self.assertNotIn('349.00', found)

    def test_only_what_may_be_seen_counts_toward_the_most_and_the_rest_is_told(self):
        load(self.app, [*(order('p', d, 'Homely', f'HO-{d}', f'Mug {d}', 'mug', '9.00') for d in (1, 2, 3)), *(order('w', d, 'Deskly', f'DE-{d}', f'Chair {d}', 'chair', '20.00') for d in (4, 5, 6))])
        with mock.patch.object(ai_purchases, 'ALL', 2), mock.patch.object(ai_purchases, 'READ', 1):
            work = self.listed('work')
        self.assertEqual((self.names(work), work['totals']['purchases']['total']), (['Chair 4', 'Chair 5'], ['EUR 40.00']))
        self.assertIn(ago(5), work['partial'])
        self.assertNotIn('partial', self.listed('work'))
        with self.db() as db, mock.patch.object(find, '_cut', lambda held, among, most=0, cut=find._cut: cut(held, among, 2)):
            seen = ai_purchases.Seen(self.app, db, {'id': 'c', 'level': 'read', 'area': 'work', 'messages': 1})
            rows_, total = find.search(db, {'kind': 'purchase'}, None, None, seen.among)
        self.assertEqual(([r['row']['items'][0]['name'] for r in rows_], total['partial']), (['Chair 4', 'Chair 5'], True))

    def test_paid_and_invoiced_are_two_things(self):
        paid = ('p', 20, 'Payment received', 'PayFast <receipt@paypal.com>', f'We received your payment of €15.00 to Streamo on {ago(20)} for invoice R-3583',
                [{'role': 'receipt', 'about': 'subscription', 'supplier': 'Streamo', 'invoice': 'R-3583', 'date': ago(20), 'total': '15.00', 'currency': 'EUR'}])
        load(self.app, [*(monthly('p', d, 'Streamo', 'Family', '15.00') for d in (65, 35, 5)), paid])
        time = lambda first, last: self.listed(kind='subscription', after=ago(first), before=ago(last))
        self.assertEqual(time(40, 30)['found'], 1)  # invoiced then, and paid later
        self.assertEqual(time(40, 30)['totals']['subscriptions_in_that_time'], 'no payment or invoice seen')
        self.assertEqual(time(25, 15)['totals']['subscriptions_in_that_time'], {'paid': ['EUR 15.00']})
        out = time(10, 0)
        self.assertEqual(out['totals']['subscriptions_in_that_time'], {'invoiced_no_proof_of_payment': ['EUR 15.00']})
        self.assertEqual(out['items'][0]['in_that_time'], {'invoiced_no_proof_of_payment': ['EUR 15.00']})
        one = self.tool(self.bearer(), 'get_purchase', id=out['items'][0]['id'])[1]
        self.assertEqual([p['paid_on'] for p in one['payments']], [ago(20)])
        with self.db() as db:
            seen = ai_purchases.Seen(self.app, db, {'id': 'c', 'level': 'read', 'area': 'both', 'messages': 1})
            for (first, last), there in (((40, 30), {}), ((25, 15), {'EUR': 15})):
                self.assertEqual(find.search(db, {'words': ['Streamo']}, None, (ago(first), ago(last)), seen.among)[1]['spent'], there)
        self.assertEqual([p['day'] for p in one['invoices_no_proof_of_payment']], [ago(5), ago(65)])

    def test_a_reading_that_has_not_begun_is_told(self):
        load(self.app, [order('p', 3, 'Nordlight', 'NL-3', 'Floor lamp', 'lamp', '79.00')])
        for starts, words in (({'starts': True}, 'not begun'), ({'to': ago(60)}, ago(60)), ({}, 'older mail')):
            with mock.patch.object(ai_purchases.page, 'reading', return_value=starts):
                self.assertIn(words, self.listed()['still_reading'])

    def test_every_bill_counts_not_only_those_on_show(self):
        load(self.app, [invoice('p', 10 + 20 * n, 'Townhall', '10.00') for n in range(15)])
        oldest = self.listed(kind='bill', after=ago(295), before=ago(285))
        self.assertEqual((oldest['found'], oldest['totals']['bills']['invoiced_in_that_time'], [b['day'] for b in oldest['items'][0]['bills']]), (1, ['EUR 10.00'], [ago(290)]))
        most = self.listed(kind='bill', after=ago(400))
        self.assertEqual((most['totals']['bills']['invoiced_in_that_time'], most['totals']['bills']['paid_in_that_time']), (['EUR 150.00'], 'no proof of payment seen'))
        self.assertEqual(most['items'][0]['bills_not_shown'], 11)

    def test_an_item_with_a_message_kept_from_it_is_not_there(self):
        ids = self.household()
        self.assertEqual(self.listed(query='running shoes')['found'], 1)
        with self.db() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (ids[2],))
        self.assertEqual(self.listed(query='running shoes')['found'], 0)
        self.assertEqual(self.listed()['totals']['purchases']['total'], ['EUR 948.00'])

    def test_messages_off_gives_nothing_and_says_where_to_turn_it_on(self):
        self.household()
        token = self.bearer(messages=0)
        for name, args in (('list_purchases', {}), ('get_purchase', {'id': 'x'})):
            wrong, said = self.tool(token, name, **args)
            self.assertTrue(wrong)
            self.assertIn('Messages', said if isinstance(said, str) else json.dumps(said))
            self.assertNotIn('Voltaro', json.dumps(said))

    def test_typed_in_by_hand_is_told_not_given(self):
        load(self.app, [order('p', 3, 'Nordlight', 'NL-3', 'Floor lamp', 'lamp', '79.00')])
        stamp = a.now()
        with self.db() as db:
            read = {'role': 'receipt', 'about': 'purchase', 'supplier': 'Flea market', 'date': ago(2), 'total': '30.00', 'currency': 'EUR', 'items': [{'name': 'Old radio', 'is': 'radio', 'qty': 1}]}
            by_hand.add(db, {'name': 'Old radio', 'supplier': 'Flea market', 'on': ago(2), 'total': '30', 'currency': 'EUR', 'side': 'personal'}, read, self.app.config['accounts'], stamp)
        settle(self.app)
        out = self.listed()
        self.assertEqual(self.names(out), ['Floor lamp'])
        self.assertIn('typed in themselves', out['note'])
        self.assertNotIn('radio', json.dumps(out))
        self.assertNotIn('typed in themselves', self.listed('work')['note'])  # nothing said of the other side
        mine = self.app.ai_tool(owner_tools.connection('slack'), 'list_purchases', {})[0]
        self.assertEqual(self.names(mine), ['Floor lamp', 'Old radio'])

    # --- the flag, and ask --------------------------------------------------------------------------------------------

    def test_off_is_as_before(self):
        flags = ai_access.flags_on(self.app.config)
        self.assertTrue(set(TOOLS) <= set(flags))
        self.app.config['admin'] = False
        self.assertEqual([t['name'] for t in self.call(self.bearer(), 'tools/list')[2]['result']['tools']], LISTED)
        self.assertTrue(self.call(self.bearer(), params={'name': 'list_purchases', 'arguments': {}})[2].get('error') or self.tool(self.bearer(), 'list_purchases')[0])

    def ask(self, area='both', messages=1):
        shown = []

        def model(_config, text):
            shown.append(text)
            return json.dumps({'question': True, 'person': '', 'called': 'name', 'said_by': 'both', 'from': None, 'to': None, 'about': 'phone',
                               'bought': {'kind': 'purchase', 'words': ['phone']}}) if text.startswith('Someone typed this') else 'It cost EUR 699 [B1].'
        self.app.ask_model = model
        self.app.mailbox_find = lambda *_: self.fail('a mailbox was searched')
        return self.tool(self.bearer(area, messages), 'ask', question='What did my phone cost?'), '\n'.join(shown[1:])

    def test_ask_reads_it_too_within_the_same_limits(self):
        self.household()
        (wrong, out), shown = self.ask()
        self.assertFalse(wrong, out)
        self.assertIn('EUR 699.00', shown)
        source = next(s for s in out['sources'] if s['type'] == 'purchase')
        self.assertEqual(source['read'], 'get_purchase')
        self.assertFalse(self.tool(self.bearer(), 'get_purchase', id=source['id'])[0])
        for area, messages in (('work', 1), ('both', 0)):
            _, shown = self.ask(area, messages)
            self.assertNotIn('699', shown)
