"""Another customer's news never closes this customer's to-do (machine/store/whose_matter.py): "Timo settled Ashgrove's
dispute" is no proof for Pinewood's. A colleague who names the customer, a second address of the same organization, a
bank with only the reference and a signing service still are. Every way a review closes a to-do is checked, also with
sealed messages, and it never rewrites this customer's to-do either: it gets its own. The frozen sets of evals/payment-alerts are the cases. Made-up names, no live calls."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


a = load('whose_matter_assistant', 'assistant.py')
from machine.store import whose_matter  # noqa: E402, once assistant.py has set the path
alerts = load('whose_matter_alerts', 'evals/payment-alerts/run.py')
SETS = [json.loads(p.read_text()) for p in sorted((ROOT / 'evals/payment-alerts').glob('*/held-out/*.json'))]


def row(m, machine):
    """One signal of the frozen sets as its connector stores it."""
    plain = lambda m, machine: {'account_id': m['account'], 'source_id': m['key'], 'kind': m['kind'], 'occurred_at': m['at'], 'title': m['subject'], 'body': m['body'],
                                'deleted': False, 'metadata': {'from': m['from'], 'to': m['to'], 'thread_id': m['thread'], **({'labels': ['SENT']} if m.get('from_me') else {})}}
    return {**alerts.stripe_row(m, machine, plain), 'account_id': m['account']}


class WhoseMatter(unittest.TestCase):
    def machine(self, m, protect=False):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        app = object.__new__(a.App)
        app.store = a.Store(Path(temp.name) / 'e.sqlite', protect=protect)
        app.config = {'accounts': m['accounts'], 'prepare_ahead': False, 'database': str(Path(temp.name) / 'e.sqlite'), 'openclaw_config': str(Path(temp.name) / 'openclaw.json')}
        app.store.config = app.config
        ids = {}
        for signal in [*m['prior'], *m['signals']]:
            app.store.commit_page(signal['account'], {}, [row(signal, m)])
            with app.store.connect() as db:
                ids[signal['key']] = db.execute('SELECT max(id) FROM events').fetchone()[0]
        cards = {t['key']: app.store.suggest(t['key'], t['title'], t['body'], [ids[k] for k in t['evidence']])['id'] for t in m['todos']}
        return app, ids, cards

    def close(self, app, card, ids, **more):
        return app.action('looks_handled', {'suggestion_id': card, 'reason': 'It was settled today', 'event_ids': ids, **more})

    def test_every_real_close_of_the_frozen_sets_still_counts(self):
        for protect in (False, True):
            for m in SETS:
                app, ids, cards = self.machine(m, protect)
                for item in m['items']:
                    if item['outcome'] == 'handled':
                        with self.subTest(machine=m['machine'], item=item['id'], protect=protect):
                            self.assertTrue(self.close(app, cards[item['card']], [ids[k] for k in item['signals']]).get('saved'))

    def test_another_customers_news_closes_nothing(self):
        wrong = {'v1': [('T1', 'S2'), ('T1', 'S1 S2')], 'v2': [('T1', 'S1'), ('T3', 'S5')], 'v3': [('T1', 'S1'), ('T4', 'S4')], 'r1': [('T1', 'S7'), ('T1', 'S6 S7')]}  # S1 of v1: the same amount
        for protect in (False, True):
            for m in SETS:
                if m['machine'] in wrong:
                    app, ids, cards = self.machine(m, protect)
                    for card, signal in wrong[m['machine']]:
                        for way in ({}, {'plan_changed': True}, {'paid': True}):
                            with self.subTest(machine=m['machine'], card=card, protect=protect, way=way), self.assertRaisesRegex(ValueError, 'someone else'):
                                self.close(app, cards[card], [ids[k] for k in signal.split()], **way)

    def test_a_project_counts_only_when_the_review_did_not_just_make_the_link(self):
        app, ids, cards = self.machine(next(m for m in SETS if m['machine'] == 'v1'))
        with app.store.connect() as db:
            db.execute("UPDATE suggestions SET project='Disputes' WHERE id=?", (cards['T1'],))
            a.graph.label(db, [ids['S2']], 'Disputes', 'agent', a.now())
        with app.store.connect() as db:
            a.graph.build(db, app.config, a.now())
        with self.assertRaisesRegex(ValueError, 'someone else'):
            self.close(app, cards['T1'], [ids['S2']])
        with app.store.connect() as db:
            db.execute("UPDATE event_projects SET created_at='2026-01-01T00:00:00+00:00'")
        self.assertTrue(self.close(app, cards['T1'], [ids['S2']]).get('saved'))

    def shop(self, protect=False):
        """A Machine with Stripe, a mailbox and Slack, and nothing on it yet."""
        return self.machine({'accounts': [{'id': 'pay', 'provider': 'stripe', 'boundary': 'work:shop'}, {'id': 'mail', 'provider': 'google', 'email': 'ann@shop.example', 'boundary': 'work:shop'},
                                          {'id': 'chat', 'provider': 'slack', 'boundary': 'work:shop'}], 'prior': [], 'signals': [], 'todos': []}, protect)[0]

    def stripe(self, app, key, customer, name, about, source=None):
        """One dispute on this customer, as connectors/stripe.py stores it. (event id)"""
        email = f'billing@{name.split()[0].lower()}.example' if name else ''
        return self.signal(app, {'account_id': 'pay', 'source_id': source or 'evt_' + key, 'kind': 'stripe.event', 'title': f"Dispute: {name or 'a customer'}, 310 EUR",
                                 'body': f"Dispute: {name or 'a customer'}, 310 EUR. Reason: fraud. {about}",
                                 'metadata': {'type': 'charge.dispute.created', 'customer_id': customer, 'from': email, 'customer_name': name or 'a customer',
                                              'source_url': 'https://dashboard.stripe.com/disputes/' + key}})

    def mail(self, app, key, who, subject, body, thread=None):
        return self.signal(app, {'account_id': 'mail', 'source_id': key, 'kind': 'gmail.message', 'title': subject, 'body': body,
                                 'metadata': {'from': who, 'to': 'ann@shop.example', 'thread_id': thread or key, 'labels': ['INBOX']}})

    def signal(self, app, event):
        self.minute = getattr(self, 'minute', 0) + 1
        app.store.commit_page(event['account_id'], {}, [{'occurred_at': f'2026-12-23T10:{self.minute:02}:00+00:00', 'deleted': False, **event}])
        with app.store.connect() as db:
            return db.execute('SELECT max(id) FROM events').fetchone()[0]

    def suggest(self, app, title, ids, **more):
        with app.store.connect() as db:  # what came after its evidence is another rule's (newer_unchecked)
            every = [r[0] for r in db.execute('SELECT id FROM events')]
        return app.action('suggest', {'title': title, 'body': title + ', evidence is due soon.', 'event_ids': ids, 'newer_checked': every, **more})

    def todos(self, app):
        with app.store.connect() as db:
            return {r['id']: (r['title'], sorted(json.loads(r['event_ids']))) for r in db.execute('SELECT id,title,event_ids FROM suggestions')}

    def test_another_stripe_customers_event_gets_a_todo_of_its_own(self):
        for protect in (False, True):
            with self.subTest(protect=protect):
                app = self.shop(protect)
                first, second = self.stripe(app, 'd1', 'cus_1', 'Linden Books', ''), self.stripe(app, 'd2', 'cus_2', 'Alder Toys', '')  # the same amount
                old = self.suggest(app, "Respond to Linden Books' dispute", [first])['id']
                for ids in ([second], [second, first]):  # also when it names the old message along
                    saved = self.suggest(app, "Respond to Alder Toys' dispute", ids, card_id=old)
                    self.assertNotEqual(saved['id'], old)
                self.assertEqual(self.todos(app), {old: ("Respond to Linden Books' dispute", [first]), saved['id']: ("Respond to Alder Toys' dispute", [second])})

    def test_the_same_key_for_another_customer_rewrites_nothing(self):
        app = self.shop()
        first, second = self.stripe(app, 'd1', 'cus_1', 'Linden Books', ''), self.stripe(app, 'd2', 'cus_2', 'Alder Toys', '')
        old = self.suggest(app, 'Respond to the dispute', [first], dedupe_key='stripe-dispute')['id']
        self.assertNotEqual(self.suggest(app, 'Respond to the dispute', [second], dedupe_key='stripe-dispute')['id'], old)
        self.assertEqual(self.todos(app)[old][1], [first])

    def test_a_closed_todo_takes_in_no_other_customers_event(self):
        app = self.shop()
        first, second = self.stripe(app, 'd1', 'cus_1', 'Linden Books', ''), self.stripe(app, 'd2', 'cus_2', 'Alder Toys', '')
        old = self.suggest(app, "Respond to Linden Books' dispute", [first])['id']
        with app.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (old,))
        self.assertNotEqual(self.suggest(app, "Respond to Alder Toys' dispute", [second], card_id=old)['id'], old)

    def test_the_same_customers_next_payment_updates_its_todo(self):
        app = self.shop()
        first, second = self.stripe(app, 'd1', 'cus_1', 'Linden Books', ''), self.stripe(app, 'd2', 'cus_1', 'Linden Books', '')
        old = self.suggest(app, "Respond to Linden Books' dispute", [first])['id']
        self.assertTrue(self.suggest(app, "Respond to Linden Books' two disputes", [second], card_id=old).get('updated'))
        self.assertEqual(self.todos(app), {old: ("Respond to Linden Books' two disputes", [first, second])})

    def test_one_dispute_reported_twice_is_one_todo(self):
        for customer, name in (('cus_1', 'Linden Books'), (None, '')):  # also when nobody is named
            with self.subTest(customer=customer):
                app = self.shop()
                first = self.stripe(app, 'd1', customer, name, '')
                again = self.stripe(app, 'd1', customer, name, '', source='evt_again')
                old = self.suggest(app, 'Respond to the dispute', [first])['id']
                self.assertEqual(self.suggest(app, 'Respond to the dispute today', [again], card_id=old)['id'], old)
                self.assertEqual(len(self.todos(app)), 1)

    def test_a_todo_whose_stripe_customer_is_unknown_is_left_alone(self):
        app = self.shop()
        nobody, letter = self.stripe(app, 'd1', None, '', ''), self.mail(app, 'm1', 'Lin <lin@alder.example>', 'Our order', 'When does it ship?')
        news = self.stripe(app, 'd2', 'cus_2', 'Alder Toys', '')
        for title, ids in (('Respond to the dispute', [nobody]), ('Tell Lin when it ships', [letter])):
            old = self.suggest(app, title, ids)['id']
            before = self.todos(app)[old]
            saved = self.suggest(app, "Respond to Alder Toys' dispute", [news], card_id=old, separate=True)
            self.assertNotEqual(saved['id'], old)
            self.assertEqual(self.todos(app)[old], before)

    def test_events_of_several_customers_on_one_customers_todo_are_told_back(self):
        app = self.shop()
        first, second, other = (self.stripe(app, 'd1', 'cus_1', 'Linden Books', ''), self.stripe(app, 'd2', 'cus_1', 'Linden Books', ''),
                                self.stripe(app, 'd3', 'cus_2', 'Alder Toys', ''))
        old = self.suggest(app, "Respond to Linden Books' dispute", [first])['id']
        with self.assertRaisesRegex(ValueError, 'several customers'):
            self.suggest(app, 'Respond to both disputes', [second, other], card_id=old)
        self.assertEqual(self.todos(app), {old: ("Respond to Linden Books' dispute", [first])})

    def test_small_payments_of_several_customers_may_still_start_as_one_todo(self):
        app = self.shop()
        ids = [self.stripe(app, f'd{n}', f'cus_{n}', name, '') for n, name in enumerate(('Linden Books', 'Alder Toys', 'Birch Cafe'))]
        self.suggest(app, 'Look at three disputes', ids)
        self.assertEqual([t[1] for t in self.todos(app).values()], [ids])

    def test_an_invoice_order_or_question_of_someone_else_gets_its_own_todo_too(self):
        app = self.shop()
        old_mail = self.mail(app, 'm1', 'Lin <lin@alder.example>', 'Invoice 4471', 'Invoice 4471 is wrong, can you correct it?')
        other = self.mail(app, 'm2', 'Tom <tom@birch.example>', 'Our delivery', 'Where is our delivery? It should be here by now.')
        same = self.mail(app, 'm3', 'Accounts <accounts@alder.example>', 'Purchase order', 'Please put our order number on it.')
        old = self.suggest(app, 'Correct invoice 4471 for Lin', [old_mail])['id']
        saved = self.suggest(app, 'Tell Tom where the delivery is', [other], card_id=old)
        self.assertNotEqual(saved['id'], old)
        self.assertIn('stays as it is', saved['own_todo'])
        self.assertEqual(self.todos(app)[old], ('Correct invoice 4471 for Lin', [old_mail]))
        self.assertEqual(self.suggest(app, 'Correct invoice 4471 with the order number', [same], card_id=old)['id'], old)  # the same organization

    def test_names_are_compared_whole(self):
        for one, other, same in (('Unit 7', 'Unit 67', False), ('Lena B', 'Lena K', False), ('Lena B', 'Lena Berg', True), ('L. Frisk', 'Lena Frisk', True), ('Lena', 'Lena Frisk', True),
                                 ('Lena M. Frisk', 'Lena Frisk', True), ('Jan de Berg', 'Jan Berg', True), ('Lena Frisk', 'Lena Holm', False)):
            with self.subTest(one=one, other=other):
                self.assertEqual((whose_matter.alike(one, other), whose_matter.alike(other, one)), (same, same))

    def test_a_first_name_at_another_organization_is_someone_else_and_a_full_name_is_not(self):
        for one, other, own in (('Unit 7 <u7@alder.example>', 'Unit 67 <u67@birch.example>', True), ('Support <help@alder.example>', 'Support <help@birch.example>', True),
                                ('Lena <lena@alder.example>', 'Lena <lena@birch.example>', True), ('Lena Frisk <lena@alder.example>', 'Lena Frisk <lena@birch.example>', False),
                                ('Lena Frisk <lena@alder.example>', 'Lena <lena.frisk@gmail.com>', False), ('Lena <lena@alder.example>', 'Tom <tom@alder.example>', False)):
            with self.subTest(one=one, other=other):
                app = self.shop()
                first, second = (self.mail(app, f'm{n}', who, 'A question', 'Which day can you come by?') for n, who in enumerate((one, other)))
                old = self.suggest(app, 'Pick a day to come by', [first])['id']
                self.assertEqual(self.suggest(app, 'Pick a day for the visit', [second], card_id=old)['id'] != old, own)

    def test_the_old_customers_words_make_no_todo_for_another_customers_messages(self):
        app = self.shop()
        asked = self.mail(app, 'm1', 'Person 207 <p207@group207.example>', 'Plinth', 'What does the plinth cost?')
        notes = self.mail(app, 'm2', 'Person 497 <p497@group497.example>', 'Notes of group 497: rails', 'For your information, the notes of group 497.')
        disputes = self.stripe(app, 'd1', 'cus_1', 'Linden Books', ''), self.stripe(app, 'd2', 'cus_2', 'Alder Toys', '')
        for title, held, news in (('Send the plinth price to group 207', asked, notes), ("Respond to Linden Books' dispute", *disputes)):
            old = self.suggest(app, title, [held])['id']
            before = self.todos(app)
            with self.subTest(title=title), self.assertRaisesRegex(ValueError, 'still about that one'):
                self.suggest(app, title, [news], card_id=old)
            self.assertEqual(self.todos(app), before)
            with app.store.connect() as db:  # a step of the review, not a failed save
                self.assertFalse(db.execute("SELECT count(*) FROM sqlite_master WHERE name='review_save_failures'").fetchone()[0]
                                 and db.execute('SELECT count(*) FROM review_save_failures').fetchone()[0])

    def test_words_about_another_customer_never_go_over_a_right_todo(self):
        app = self.shop()
        for n, thing in ((237, 'plinth'), (437, 'rail')):
            asked = self.mail(app, f'm{n}', f'Person {n} <p{n}@group{n}.example>', f'Notes of group {n}', f'Which color should the {thing} be? Then I can order it.')
            right = self.suggest(app, f'Confirm the {thing} color with Group {n}', [asked], dedupe_key=f'color-{n}')['id']
        before = self.todos(app)
        for more in ({'dedupe_key': 'other'}, {'dedupe_key': 'other', 'card_id': right}, {'dedupe_key': 'other', 'card_id': right, 'waiting_on': 'Group 237 to say which color'}):
            with self.subTest(more=more), self.assertRaisesRegex(ValueError, "about someone else than the title and body.*stays as it is"):
                self.suggest(app, 'Confirm the plinth color with Group 237', [asked], **more)
            self.assertEqual(self.todos(app), before)
        self.suggest(app, 'Send Group 437 the rail color', [asked], dedupe_key='other')
        self.assertEqual(self.todos(app)[right][0], 'Send Group 437 the rail color')

    def test_a_review_that_is_silent_after_a_refused_save_is_asked(self):
        app = self.shop()
        app.config['review_who_next'] = True
        first = self.mail(app, 'm1', 'Person 207 <p207@group207.example>', 'Notes', 'What does the plinth cost?')
        old = self.suggest(app, 'Send Group 207 the plinth price', [first])['id']
        begin = lambda: app.store.begin_analysis(['mail'], 120, 's', 'r')
        end = lambda claim, ids, **more: app.store.finish_analysis(claim['analysis_id'], 'Reviewed', 's', 'r', ids, **more)
        end(begin(), [first])
        for n, answer in ((267, 'suggest'), (268, 'nobody'), (269, 'silent')):
            with self.subTest(answer=answer):
                asked = self.mail(app, f'm{n}', f'Person {n} <p{n}@group{n}.example>', 'Notes', 'What does the plinth cost?')
                claim = begin()
                with self.assertRaisesRegex(ValueError, 'someone else'):
                    self.suggest(app, 'Send Group 207 the plinth price', [asked], card_id=old)
                with self.assertRaisesRegex(ValueError, 'your save for it was refused.*Notes'):
                    end(claim, [asked])
                if answer == 'suggest':
                    self.suggest(app, f'Send Group {n} the plinth price', [asked])
                self.assertEqual(end(claim, [asked], no_todo=[{'event_id': asked, 'why': 'Nothing asked', 'next': 'nobody'}] if answer == 'nobody' else None)['status'], 'complete')

    def test_new_words_that_name_others_with_a_reason_are_saved(self):
        app = self.shop()
        lin = self.mail(app, 'm1', 'Lin Alder <lin@alder.example>', 'Our order', 'When does it ship?')
        self.suggest(app, 'Tell Lin when it ships', [lin])
        # their own message speaks of that person; the words name nobody; the words name both
        for n, (body, title) in enumerate((('Lin asks me when it ships.', 'Give Lin the shipping date'), ('It is late.', 'Answer about the delay'), ('It is late.', 'Tell Tom and Lin about the delay'))):
            with self.subTest(title=title):
                tom = self.mail(app, f't{n}', f'Tom Birch{n} <tom@birch{n}.example>', 'The delivery', body)
                card = self.suggest(app, 'Look at the delivery', [tom])['id']
                self.suggest(app, title, [tom], card_id=card, dedupe_key=f'new-{n}')
                self.assertEqual(self.todos(app)[card][0], title)

    def test_a_project_the_review_says_they_share_counts_unless_it_is_the_first_customers(self):
        for project, own in (('Kitchen renovation', False), ('Alder', True)):
            with self.subTest(project=project):
                app = self.shop()
                first = self.mail(app, 'm1', 'Lin <lin@alder.example>', 'The quote', 'Here is the quote.')
                second = self.mail(app, 'm2', 'Tom <tom@birch.example>', 'The loan', 'The loan is approved.')
                old = self.suggest(app, 'Answer the quote', [first], project=project)['id']
                saved = self.suggest(app, 'Sign the quote now the loan is there', [second], project=project, card_id=old)
                self.assertEqual(saved['id'] != old, own)

    def test_a_colleague_on_slack_still_updates_the_todo(self):
        app = self.shop()
        asked = self.mail(app, 'm1', 'Lin <lin@alder.example>', 'Our order', 'When does it ship?')
        note = self.signal(app, {'account_id': 'chat', 'source_id': 's1', 'kind': 'slack.message', 'title': 'Bo in #orders', 'body': 'It leaves on Friday after all.',
                                 'metadata': {'channel_id': 'C1', 'ts': '1.1', 'user_id': 'U7', 'user_name': 'Bo'}})
        old = self.suggest(app, 'Tell Lin when it ships', [asked])['id']
        with app.store.connect() as db:
            card = db.execute('SELECT * FROM suggestions WHERE id=?', (old,)).fetchone()
            sender = next(i for i, *_ in a.graph.touches('slack.message', {'channel_id': 'C1', 'ts': '1.1', 'user_id': 'U7', 'user_name': 'Bo'}, a.graph.Owner(app.config, db), set()))
            self.assertEqual(whose_matter.apart(db, card, [note], app.config), [note])  # nobody knows who that is
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:bo@shop.example','person','Bo',1,1,'{}')")
            db.execute("INSERT INTO graph_identifiers(identifier,node_id) VALUES(?,'email:bo@shop.example')", (sender,))
            self.assertEqual(whose_matter.apart(db, card, [note], app.config), [])

    def test_every_real_update_of_the_frozen_sets_still_updates(self):
        for protect in (False, True):
            for m in SETS:
                app, ids, cards = self.machine(m, protect)
                for item in m['items']:
                    if item['outcome'] == 'update':
                        with self.subTest(machine=m['machine'], item=item['id'], protect=protect), app.store.connect() as db:
                            card = db.execute('SELECT * FROM suggestions WHERE id=?', (cards[item['card']],)).fetchone()
                            self.assertEqual(whose_matter.apart(db, card, [ids[k] for k in item['signals']], app.config), [])


if __name__ == '__main__':
    unittest.main()
