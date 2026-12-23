"""Who a to-do is about (machine/graph/card_lead.py about), and the chats only the phone's notifications show
(machine/sources/phone_chats.py). A to-do to meet a friend, from their chat app's notifications, showed a colleague with
photo and last contact: the review had added a work call that only said when, and that call was the only one of its events
the Graph knew anybody on. Made-up people; no live calls."""
import json
import unittest

import test_graph as tg
import machine.store.views as machine_store_views
from machine.graph import card_lead
from machine.graph import core as graph
from machine.sources import phone_chats
from machine.store.cards import own_life_evidence

ACCOUNTS = [{**tg.CONFIG['accounts'][0], 'boundary': 'work:Acme'}, {**tg.CONFIG['accounts'][1], 'boundary': 'personal:chat'},
            {**tg.CONFIG['accounts'][2], 'boundary': 'work:Acme'}, {'id': 'phone', 'service': 'android', 'boundary': 'personal:phone'}]
CONFIG = {**tg.CONFIG, 'accounts': ACCOUNTS, 'embeddings': {'url': 'http://embed.invalid', 'model': 'test', 'dims': 4}}
MESSENGER, INSTAGRAM, TEXTS = 'com.facebook.orca', 'com.instagram.android', 'com.google.android.apps.messaging'


def note(days_ago, title, text, package=MESSENGER, category='msg', **extra):
    n = next(tg.counter)
    return {'account_id': 'phone', 'source_id': f'n{n}', 'kind': 'android.notification', 'occurred_at': tg.at(days_ago), 'title': f'{title} - {text}',
            'body': f'{title} - {text}', 'deleted': False, 'metadata': {'package_name': package, 'transport': 'machine_app', 'category': category, **extra}}


def call(days_ago, *guests, title='Weekly call', **extra):
    n = next(tg.counter)
    return {'account_id': 'work', 'source_id': f'c{n}', 'kind': 'calendar.event', 'occurred_at': tg.at(days_ago), 'title': title, 'body': '', 'deleted': False,
            'metadata': {'attendees': [{'email': 'sam@acme.com', 'self': True}, *({'email': e, 'displayName': who} for who, e in guests)], 'recurring_event_id': 'r1', **extra}}


BEN = ('Ben Colley', 'ben@partner.example')


class Base(unittest.TestCase):
    add, ids, node = tg.Graph.add, tg.Graph.ids, tg.Graph.node

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = self.store.config = CONFIG
        self.store.accounts, self.store.owner_user_ids = ACCOUNTS, {'U0OWNER'}

    def build(self):
        with self.store.connect() as db:
            db.isolation_level = None
            return graph.build(db, CONFIG, tg.NOW.isoformat())

    def seen(self, *events):
        self.add(*events)
        return self.ids([e['source_id'] for e in events])

    def card(self, title, body, ids, build=True):
        if build:
            self.build()
        sid = self.store.suggest('t:' + title, title, body, ids)['id']
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())
            self.store.card_views(db, [row], jobs=False)
        return row

    def names(self, *args, **kwargs):
        return [p['name'] for p in self.card(*args, **kwargs)['people']]

    def people(self):
        with self.store.connect() as db:
            return {r['id']: json.loads(r['info'])['identifiers'] for r in db.execute("SELECT id,info FROM graph_nodes WHERE kind='person'")}


class About(Base):
    def meet(self):
        """A friend's chat on the phone, and the recurring call the text only mentions."""
        ids = self.seen(tg.mail(16, 'Ben Colley <ben@partner.example>', 'sam@acme.com'),
                        *(note(1, 'Ana Friend', f'shall we meet {n}?') for n in range(3)), call(0, BEN))[1:]
        return ids, ('Confirm where to meet Ana in Ghent', 'She is free after your 4 p.m. call with Ben ends.')

    def test_a_call_that_only_says_when_is_nobody_on_the_to_do(self):
        ids, words = self.meet()
        row = self.card(*words, ids)
        self.assertEqual([p['name'] for p in row['people']], ['Ana Friend'])
        self.assertNotIn('gap', row)
        with self.store.connect() as db:
            card = dict(row)
            self.assertIsNone(machine_store_views.area_hint(db, card, ACCOUNTS, 'personal'))
            self.assertFalse(own_life_evidence(db, ids, card))
            self.assertEqual(graph.open_between(db, 'email:ben@partner.example').get('cards', []), [])
            self.assertEqual([c['id'] for c in graph.open_between(db, 'app:messenger:ana-friend')['cards']], [row['id']])
            shown = {node: [i['id'] for i in graph.timeline(db, node)['items'] if i['type'] == 'card'] for node in ('email:ben@partner.example', 'app:messenger:ana-friend')}
        self.assertEqual(shown, {'email:ben@partner.example': [], 'app:messenger:ana-friend': [row['id']]})
        self.app.gbrain_lines = lambda db, ids: ''
        lines = self.app.graph_lines(row['id'])
        self.assertIn('- Ana Friend (Messenger)', lines)
        self.assertNotIn('- Ben Colley', lines)
        self.assertIn('Only background', lines)  # Do it still knows whose call it is
        self.assertIn('Ben Colley', lines.split('Only background')[1])
        self.assertNotIn('Ben', self.app.gap_lines(row['id']))

    def test_also_when_an_update_put_the_call_first(self):
        ids, words = self.meet()
        self.assertEqual(self.names(*words, [ids[-1], *ids[:-1]]), ['Ana Friend'])

    def test_a_chat_the_graph_has_nobody_for_shows_its_name_alone(self):
        ids = self.seen(note(1, 'Ana', 'shall we meet?'), call(0, BEN))
        row = self.card('Confirm where to meet Ana', 'After your call.', ids)
        self.assertEqual(row['people'], [{'name': 'Ana'}])
        self.assertNotIn('gap', row)

    def test_a_notice_nobody_wrote_with_a_call_names_nobody(self):
        ids = self.seen(note(1, 'Parcel', 'Your parcel is at the shop', 'com.parcel.app', None), call(0, BEN))
        self.assertEqual(self.names('Pick up your parcel', 'After your call with Ben.', ids), [])

    def test_two_people_really_meant_both_stay(self):
        ids = self.seen(tg.mail(2, 'Lena Ortiz <lena@client.example>', 'sam@acme.com'), tg.mail(1, 'Marco Bell <marco@other.example>', 'sam@acme.com'),
                        call(0, ('Cy Moss', 'cy@third.example')))
        self.assertEqual(self.names('Send Lena and Marco the deck', 'Both asked for it.', ids), ['Lena Ortiz', 'Marco Bell'])

    def test_whoever_wrote_their_own_message_stays_without_being_named(self):
        ids = self.seen(tg.mail(2, 'Alex Reed <alex@client.example>', 'sam@acme.com'), tg.mail(1, 'Rosa Lind <rosa@other.example>', 'sam@acme.com'), call(0, BEN))
        self.assertEqual(self.names('Send both clients the rollout checklist', 'They asked for it.', ids), ['Alex Reed', 'Rosa Lind'])
        chat = self.seen(tg.chat(1, '00000000031', 'Kai Moss'))
        self.assertEqual(self.names('Send the checklist', 'It is ready.', ids[:1] + chat), ['Alex Reed', 'Kai Moss'])

    def test_who_the_title_names_in_full_goes_before_whoever_wrote_last(self):
        ids = self.seen(note(0, 'Marco Bell', 'the price is fine'), tg.mail(2, 'Lena Ortiz <lena@client.example>', 'sam@acme.com'))
        self.assertEqual(self.names('Send Lena Ortiz the revised quote', 'The price is confirmed.', ids), ['Lena Ortiz', 'Marco Bell'])
        self.assertEqual(self.names('Send the revised quote', 'The price is confirmed.', ids), ['Marco Bell', 'Lena Ortiz'])
        self.assertEqual(self.names('Answer Marco on the quote for Lena Ortiz', 'He asked.', ids), ['Marco Bell', 'Lena Ortiz'])
        copied = self.seen(tg.mail(1, 'Marco Bell <marco@other.example>', 'sam@acme.com, Lena Ortiz <lena@client.example>', thread='q'))
        self.assertEqual(self.names('Send Lena Ortiz the final quote', 'It is confirmed.', copied)[0], 'Lena Ortiz')

    def test_a_group_chat_shows_who_asked_or_the_groups_name(self):
        group = [note(1, 'Team lunch', f'{who}: {text}') for who, text in (('Ana Friend', 'who books?'), ('Kai Moss', 'not me'), ('Ana', 'ok'), ('Ana Friend', 'fine'))]
        ids = self.seen(*group, call(0, BEN))
        self.assertEqual(self.names('Book the table', 'The group asked.', ids[:1] + ids[-1:]), ['Ana Friend'])
        self.assertEqual(self.names('Book the wine', 'The group asked.', [ids[2], ids[-1]]), ['Team lunch'])
        self.assertEqual(set(self.people()) - {'email:ben@partner.example'}, {'app:messenger:ana-friend', 'app:messenger:kai-moss'})  # never the group

    def test_a_forwarded_third_person_counts_only_when_named(self):
        ids = self.seen(tg.mail(2, 'Lena Ortiz <lena@client.example>', 'sam@acme.com', thread='fwd'),
                        tg.mail(3, 'Sam <sam@acme.com>', 'Marco Bell <marco@other.example>', ('SENT',)))  # what she forwarded: the owner's own mail to him
        self.assertEqual(self.names('Answer Lena on the contract', 'She forwarded a note.', ids), ['Lena Ortiz'])
        self.assertEqual(self.names('Answer on the contract', 'Lena forwarded what Marco wrote; he needs a date.', ids), ['Lena Ortiz', 'Marco Bell'])

    def test_a_meetings_own_to_do_keeps_its_guest(self):
        ids = self.seen(call(0, BEN), tg.mail(1, 'Lena Ortiz <lena@client.example>', 'sam@acme.com'))
        self.assertEqual(self.names('Prepare the slides for the weekly call', 'It is today.', ids[:1]), ['Ben Colley'])
        self.assertEqual(self.names('Prepare the call with Ben', 'It is today.', ids), ['Ben Colley', 'Lena Ortiz'])  # she wrote on it
        self.assertEqual(self.names('Send Ben the agenda', 'Lena asked for it.', ids[::-1]), ['Lena Ortiz', 'Ben Colley'])

    def test_two_with_one_first_name_need_the_full_one(self):
        ids = self.seen(tg.mail(2, 'Ben Ortiz <ben@client.example>', 'sam@acme.com'), call(0, BEN))
        self.assertEqual(self.names('Answer Ben', 'He asked.', ids), ['Ben Ortiz'])
        self.assertEqual(self.names('Answer Ben Ortiz before Ben Colley calls', 'He asked.', ids), ['Ben Ortiz', 'Ben Colley'])

    def test_a_project_of_the_background_is_not_the_to_dos(self):
        ids, words = self.meet()
        self.build()
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,created_at) VALUES(7,'Rollout',?)", (tg.at(5),))
            db.execute('INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,7,?,?)', (ids[-1], 'owner', tg.at(5)))
            self.assertEqual(graph.card_project_guess(db, ids), 'Rollout')
            self.assertIsNone(graph.card_project_guess(db, ids, {'title': words[0], 'body': words[1]}))

    def test_a_list_reads_its_evidence_once_and_a_lookup_uses_an_index(self):
        ids, words = self.meet()
        self.card(*words, ids)
        with self.store.connect() as db:
            for sql in ("SELECT id FROM events WHERE id IN (SELECT value FROM json_each('[1]'))",
                        "SELECT n.id FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id WHERE g.event_id IN (SELECT value FROM json_each('[1]'))",
                        "SELECT node_id FROM graph_identifiers WHERE identifier='app:messenger:ana-friend'"):
                plan = ' '.join(r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql))
                for table in ('events', 'g', 'n', 'graph_identifiers'):
                    self.assertNotRegex(plan, rf'SCAN {table}\b')


class PhoneChats(Base):
    def test_the_full_name_that_fits_one_person_is_them(self):
        self.add(tg.chat(3, '00000000021', 'Ana Friend'), tg.chat(2, '00000000021', 'Ana Friend', mine=True),
                 note(1, 'Ana Friend', 'hi'), note(1, 'Ana Friend', 'hello', INSTAGRAM))
        self.build()
        self.assertEqual(self.people(), {'wa:00000000021': ['app:instagram:ana-friend', 'app:messenger:ana-friend', 'wa:00000000021']})
        self.assertEqual(self.node('wa:00000000021')['last_at'][:10], tg.at(1)[:10])  # and it counts as contact

    def test_nobody_or_several_keeps_it_a_chat_of_its_own_until_the_owner_merges(self):
        self.add(note(1, 'Ana Friend', 'hi'))
        self.build()
        self.assertEqual(self.people(), {'app:messenger:ana-friend': ['app:messenger:ana-friend']})
        self.assertEqual(self.node('app:messenger:ana-friend')['ids'], ['Messenger'])
        self.add(tg.chat(3, '00000000021', 'Ana Friend'), tg.chat(3, '00000000022', 'Ana Friend'))
        self.build()
        self.assertEqual(set(self.people()), {'app:messenger:ana-friend', 'wa:00000000021', 'wa:00000000022'})
        self.app.action('graph_same', {'a': 'app:messenger:ana-friend', 'b': 'wa:00000000022', 'same': True}, owner_dashboard=True)
        self.build()
        self.assertEqual(self.people()['wa:00000000022'], ['app:messenger:ana-friend', 'wa:00000000022'])

    def test_a_first_name_a_handle_or_a_shops_text_is_nobody(self):
        self.add(tg.chat(3, '00000000021', 'Ana Friend'), note(1, 'Ana', 'hi'), note(1, 'ana_friend', 'hi', INSTAGRAM), note(1, 'Parcel Express', 'on its way', TEXTS))
        self.build()
        self.assertEqual(self.people(), {'wa:00000000021': ['wa:00000000021']})
        self.add(note(1, 'Ana Friend', 'a text', TEXTS))
        self.build()
        self.assertEqual(self.people(), {'wa:00000000021': ['app:sms:ana-friend', 'wa:00000000021']})

    def test_a_work_contact_with_only_the_name_in_common_is_asked(self):
        self.add(tg.mail(3, 'Ana Friend <ana@client.example>', 'sam@acme.com'), note(1, 'Ana Friend', 'hi'))
        self.build()
        self.assertEqual(set(self.people()), {'email:ana@client.example', 'app:messenger:ana-friend'})
        with self.store.connect() as db:
            self.assertEqual([(r['a'], r['b']) for r in db.execute('SELECT a,b FROM graph_same')], [('app:messenger:ana-friend', 'email:ana@client.example')])

    def test_what_is_no_message_from_them(self):
        read = lambda title, text, package=MESSENGER, category='msg': phone_chats.chat(  # noqa: E731
            {'package_name': package, 'transport': 'machine_app', 'category': category}, f'{title} - {text}')
        self.assertFalse(read('Ana Friend', 'Ana reacted to your photo')['said'])
        self.assertTrue(read('Ana Friend', 'see you at 5')['said'])
        self.assertTrue(read('Ana Friend', 'Ana Friend: see you at 5')['said'])
        self.assertIsNone(read('Ana Friend', 'is live now', INSTAGRAM, 'social'))
        self.assertIsNone(read('ana_friend', 'liked your photo', INSTAGRAM, None))
        self.assertIsNone(read('Messenger', 'You have new messages'))
        self.assertIsNone(read('+32 470 00 00 00', 'hi', TEXTS))
        self.assertIsNone(read('Ana Friend', 'hi', 'com.some.game'))
        self.assertEqual({k: read('Team lunch: Ana Friend', 'who books?')[k] for k in ('chat', 'name', 'group')},
                         {'chat': 'Team lunch', 'name': 'Ana Friend', 'group': True})
        self.add(note(1, 'Ana Friend', 'Ana reacted to your photo'))
        self.build()
        self.assertTrue(self.node('app:messenger:ana-friend')['seen_only'])

    def test_words_before_a_colon_are_a_sender_only_when_something_says_so(self):
        def read(*rows, known=()):
            found = [phone_chats.chat({'package_name': MESSENGER, 'transport': 'machine_app'}, f'{a} - {b}') for a, b in rows]
            phone_chats.settle(found, lambda names: [n for n in names if n in known])
            return [(c['name'], c['group']) for c in found]
        ask = ('Ana Friend', 'Quick question: can we meet at 5?')
        self.assertEqual(read(ask), [('', False)])  # with nothing to tell: nobody
        self.assertEqual(read(ask, ('Ana Friend', 'or 6')), [('Ana Friend', False)] * 2)  # her own words
        self.assertEqual(read(('Team lunch', 'Kai Moss: hi'), known=['Kai Moss']), [('Kai Moss', True)])
        self.assertEqual(read(('Team lunch', 'Kai Moss: hi'), ('Team lunch', 'Kai Moss: ho'), ('Team lunch', 'Ana Friend: hey')),
                         [('Kai Moss', True)] * 2 + [('Ana Friend', True)])
        ids = self.seen(note(1, *ask))
        row = self.card('Answer on the time', 'She asked.', ids)
        self.assertEqual((row['people'], self.people()), ([{'name': 'Ana Friend'}], {}))
        self.add(note(0, 'Ana Friend', 'or 6'))
        self.build()
        self.assertEqual(set(self.people()), {'app:messenger:ana-friend'})

    def test_a_name_two_known_people_have_links_to_neither(self):
        self.add(tg.chat(3, '00000000021', 'Ana Friend'), tg.mail(3, 'Ana Friend <ana@client.example>', 'sam@acme.com'), note(1, 'Ana Friend', 'hi'))
        self.build()
        self.assertEqual(set(self.people()), {'wa:00000000021', 'email:ana@client.example', 'app:messenger:ana-friend'})

    def test_a_group_is_told_by_most_of_its_messages_in_any_order(self):
        rows = [('Team lunch', 'Ana Friend: who books?'), ('Team lunch', 'Ana Friend: anyone?'), ('Team lunch', 'Kai sent a photo'), ('Ana Friend', 'Note: bring shoes'), ('Ana Friend', 'ok'), ('Ana Friend', 'bye')]
        for order in (rows, rows[::-1]):
            found = [phone_chats.chat({'package_name': MESSENGER, 'transport': 'machine_app'}, f'{a} - {b}') for a, b in order]
            phone_chats.settle(found)
            self.assertEqual({(c['chat'], bool(c['group'] and not c['name'])) for c in found if 'photo' in str(order) and c['chat'] == 'Team lunch'},
                             {('Team lunch', True), ('Team lunch', False)})
            self.assertEqual(sum(c['name'] == 'Ana Friend' and not c['group'] for c in found), 3)  # "Note: bring shoes" is hers

    def test_an_app_with_its_own_connection_is_left_to_that(self):
        self.assertNotIn('com.whatsapp', phone_chats.apps(CONFIG))
        self.assertIn(MESSENGER, phone_chats.apps(CONFIG))
        self.assertIn('com.whatsapp', phone_chats.apps({'accounts': [ACCOUNTS[0]]}))

    def test_nothing_since_is_never_said_of_a_chat_whose_answers_are_not_seen(self):
        ids = self.seen(tg.chat(40, '00000000021', 'Ana Friend'), note(20, 'Ana Friend', 'shall we meet?'))
        row = self.card('Answer Ana', 'She asked to meet.', ids[1:])
        self.assertEqual([p['id'] for p in row['people']], ['wa:00000000021'])
        self.assertNotIn('gap', row)
        lines = self.app.gap_lines(row['id'])
        self.assertIn('by Messenger, seen only as a phone notification: whether the owner answered there is not known', lines)

    def test_a_deleted_person_stays_away_by_that_name(self):
        self.add(tg.chat(3, '00000000021', 'Ana Friend'), note(1, 'Ana Friend', 'hi'), note(1, 'Kai Moss', 'hi'))
        self.build()
        with self.store.connect() as db:
            graph.delete_person(db, 'wa:00000000021', CONFIG, tg.NOW.isoformat())
            left = [r[0] for r in db.execute("SELECT title FROM events WHERE kind='android.notification'")]
        self.assertEqual(left, ['Kai Moss - hi'])
        self.add(note(0, 'Ana Friend', 'hi again'))
        self.build()
        self.assertEqual(set(self.people()), {'app:messenger:kai-moss'})

    def test_never_shared_with_a_team(self):
        from machine.shared_graph import core as shared_graph
        self.assertNotIn(phone_chats.KIND, graph.MESSAGE_KINDS)
        self.assertNotIn(phone_chats.KIND, shared_graph.ITEM_KINDS)

    def test_evidence_is_judged_by_the_first_events_only(self):
        self.assertEqual(card_lead.EVIDENCE, 40)


if __name__ == '__main__':
    unittest.main()
