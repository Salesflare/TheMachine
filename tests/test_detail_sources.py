"""Where each detail about someone comes from (machine/sources/detail_sources.py): every source's own value is kept, and the
one the table would pick is the one kept today. Made-up people only, no model call."""
import collections
import datetime as dt
import json
import random
import sqlite3
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.app import workers
from machine.graph import core as graph
from machine.sources import connectors, detail_sources, enrichment

ON = {'detail_sources': True}
LEE = 'email:lee@globex.example'
RECORD, STATED = enrichment.RECORD, enrichment.STATED
PNG = b'\x89PNG\r\n\x1a\n' + b'0' * 40


def at(hour):
    return (dt.datetime(2026, 10, 1, tzinfo=dt.timezone.utc) + dt.timedelta(hours=hour)).isoformat()

OFF = {'detail_sources': False}


class DetailSources(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path)

    def turn(self, on, now=at(0)):
        return enrichment.detail_sources_step(self.store.connect, ON if on else OFF, now)

    def offer(self, source, fields, rank, now, who=LEE, **more):
        with self.store.connect() as db:
            return enrichment.offer_facts(db, [([who], fields, rank)], source, now, **more)

    def rows(self, field, who=LEE):
        with self.store.connect() as db:
            return detail_sources.rows(db, who, field)

    def says(self, field, who=LEE):
        return {(r['source'], r['value']) for r in self.rows(field, who)}

    def assertPicksTheSame(self, people, note=None):
        """The value kept today has its row, for each of them, and nothing counts where nothing is kept."""
        with self.store.connect() as db:
            kept = {(r[0], r[1]): (r[2], r[3]) for r in db.execute('SELECT identifier,field,value,source FROM person_facts')}
            for who in people:
                for field in ('title', 'company'):
                    row = detail_sources.chosen(detail_sources.rows(db, who, field), kept.get((who, field)))
                    self.assertEqual(row and (row['value'], row['source']), kept.get((who, field)), (note, who, field))

    def test_off_keeps_nothing(self):
        self.turn(False)
        self.offer('google', {'title': 'Sales Lead', 'phones': [('+32470000001', 'work')]}, RECORD, at(1))
        self.assertEqual((self.rows('title'), self.rows('phone')), ([], []))

    def test_what_lost_is_kept_beside_what_counts(self):
        self.turn(True)
        self.offer('slack', {'title': 'Head of Sales'}, STATED, at(1), account='work-slack')
        self.offer('google', {'title': 'Sales Lead'}, RECORD, at(2), account='home')  # refused: a record under their own words
        self.offer('linkedin', {'title': 'VP Sales'}, STATED, at(3))
        self.assertEqual(self.says('title'), {('slack', 'Head of Sales'), ('google', 'Sales Lead'), ('linkedin', 'VP Sales')})
        self.assertEqual({r['source']: r['account_id'] for r in self.rows('title')}, {'slack': 'work-slack', 'google': 'home', 'linkedin': None})
        self.assertPicksTheSame([LEE])
        self.offer('linkedin', {'title': ''}, STATED, at(4))  # cleared there: today nothing is left until the next read
        self.assertPicksTheSame([LEE])
        self.assertEqual({r['source'] for r in self.rows('title')}, {'slack', 'google'})

    def test_a_source_that_agrees_and_goes_back_is_kept_as_today(self):
        self.turn(True)
        for hour, (source, title) in enumerate((('google', 'Engineer'), ('outlook', 'Manager'), ('google', 'Manager'), ('google', 'Engineer'))):
            self.offer(source, {'title': title}, RECORD, at(hour))
            self.assertPicksTheSame([LEE], hour)
        with self.store.connect() as db:
            self.assertEqual(enrichment.people_facts(db, ids=[LEE])[LEE]['title'][0], 'Engineer')  # Google changed its own last
        dice = random.Random(7)
        for seed in range(60):
            for n in range(25):
                self.offer(dice.choice(('google', 'outlook', 'salesflare')), {'title': dice.choice(('Engineer', 'Manager', 'Partner', ''))}, RECORD, at(n), who=f'email:s{seed}@globex.example')
            self.assertPicksTheSame([f'email:s{seed}@globex.example'], seed)

    def test_thirty_days_of_the_same_say_nothing_new(self):
        self.turn(True)
        for day in range(30):
            for hour, source, title in ((1, 'google', 'Sales Lead'), (2, 'leaddelta', 'Head of Sales'), (3, 'leaddelta', 'Head of Sales')):
                self.offer(source, {'title': title}, RECORD, at(24 * day + hour))
        rows = {r['source']: r for r in self.rows('title')}
        self.assertEqual({s: (r['first_at'], r['changed_at'], r['seen_at'][:10], r['days']) for s, r in rows.items()},
                         {'google': (at(1), at(1), '2026-10-30', 30), 'leaddelta': (at(2), at(2), '2026-10-30', 30)})
        self.assertPicksTheSame([LEE])

    def play(self, seed, people, steps, hour):
        """Sources that agree, disagree, repeat themselves and bring something new, at one or two ranks."""
        dice, last = random.Random(seed), collections.defaultdict(dict)
        ranks = {'slack': STATED, 'linkedin': STATED, 'google': RECORD, 'leaddelta': RECORD, 'salesflare': RECORD}
        with self.store.connect() as db:
            for n in range(steps):
                who, field, source = dice.choice(people), dice.choice(('title', 'company')), dice.choice(sorted(ranks))
                mine, said = last[who, field].get(source), dice.random()
                kept = db.execute('SELECT value,rank FROM person_facts WHERE identifier=? AND field=?', (who, field)).fetchone()
                if mine and said < .6:
                    value = mine
                elif kept and kept[1] == ranks[source] and said < .8:
                    value = kept[0]  # the same as what counts now
                else:
                    value = f'New {seed}-{hour + n}'
                last[who, field][source] = value
                enrichment.offer_facts(db, [([who], {field: value}, ranks[source])], source, at(hour + n))
        return hour + steps

    def test_the_table_picks_what_is_kept_today_whatever_comes_in(self):
        self.turn(True)
        hour = 0
        for seed in range(25):
            people = [f'email:p{seed}-{n}@globex.example' for n in range(4)]
            for _ in range(4):
                hour = self.play(seed, people, 30, hour)
                self.assertPicksTheSame(people, seed)

    def test_what_was_kept_before_is_filled_and_goes_on_the_same(self):
        hour, everyone = 0, []
        for seed in range(12):
            people = [f'email:q{seed}-{n}@globex.example' for n in range(4)]
            everyone += people
            hour = self.play(seed, people, 80, hour)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM detail_sources').fetchone()[0], 0)
            facts, replaced = (db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in ('person_facts', 'changes'))
        self.assertEqual(enrichment.detail_sources_step(self.store.connect, ON, at(hour), batch=20), 3)
        self.assertPicksTheSame(everyone)
        with self.store.connect() as db:
            rows = [tuple(r) for r in db.execute('SELECT * FROM detail_sources ORDER BY id')]
            self.assertGreater(len(rows), facts)  # the values that lost, from the changes
            self.assertLess(len(rows), facts + replaced)
        self.assertEqual(self.turn(True), 0)
        with self.store.connect() as db:  # tried again after a stop: nothing twice, nothing of a source's own changed
            enrichment.set_pref(db, 'detail_sources', 'fill:')
        self.turn(True)
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM detail_sources ORDER BY id')], rows)
        self.turn(False)  # off: emptied, and on again the same as the first time
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM detail_sources').fetchone()[0], 0)
        self.turn(True)
        with self.store.connect() as db:
            self.assertEqual([tuple(r)[1:] for r in db.execute('SELECT * FROM detail_sources ORDER BY id')], [r[1:] for r in rows])
        self.offer('slack', {'title': 'While it was on'}, STATED, at(hour + 1), who=everyone[0])
        self.assertPicksTheSame(everyone)
        self.turn(False)
        self.offer('slack', {'title': 'While it was off'}, STATED, at(hour + 2), who=everyone[0])
        self.turn(True, at(hour + 3))
        self.assertPicksTheSame(everyone)

    def test_the_fill_only_adds_and_brings_nobody_back(self):
        self.offer('google', {'title': 'Sales Lead'}, RECORD, at(1))
        with self.store.connect() as db:
            enrichment.set_pref(db, 'detail_sources', 'fill:')  # just switched on: a read comes before its batch
        self.offer('google', {'title': 'Head of Sales'}, RECORD, at(2), account='home')
        live = self.rows('title')
        self.turn(True, at(3))
        self.assertEqual([r for r in self.rows('title') if r['id'] == live[0]['id']], live)
        begun = []
        with self.store.connect() as db:
            detail_sources.fill(db, '', 10)
            begun.append(db.in_transaction)  # its reads are in the write too: a deletion waits, or came first
        self.assertEqual(begun, [True])

    def test_a_detail_read_in_a_message_goes_with_it(self):
        self.turn(True)
        page = {'account_id': 'crm', 'source_id': 't1', 'kind': 'salesforce.activity', 'occurred_at': at(1), 'title': 'Call', 'body': '', 'deleted': False,
                'metadata': {'contacts': [{'email': 'lee@globex.example', 'role': 'Buyer'}]}}
        self.store.commit_page('crm', {'cursor': '1'}, [page])
        connectors.remember_profiles(self.store, 'salesforce', [{'ids': [LEE], 'facts': {'title': 'Buyer'}, 'rank': 1, 'event': 't1'}], account='crm')
        self.offer('slack', {'title': 'Head of Buying'}, STATED, at(1), account='work-slack')
        [row] = [r for r in self.rows('title') if r['source'] == 'salesforce']
        self.assertTrue(row['event_id'])
        self.store.commit_page('crm', {'cursor': '2'}, [{**page, 'title': '', 'deleted': True, 'gone': 'deleted', 'metadata': {}}])
        self.assertEqual([r['source'] for r in self.rows('title')], ['slack'])

    def test_signals_read_before_say_which_message(self):
        self.turn(True)
        self.store.commit_page('crm', {'cursor': '1'}, [{
            'account_id': 'crm', 'source_id': 'e1', 'kind': 'salesflare.email', 'occurred_at': at(1), 'title': 'Hello', 'body': '', 'deleted': False,
            'metadata': {'contacts': [{'email': 'lee@globex.example', 'role': 'Buyer'}]}}])
        self.assertEqual(enrichment.facts_from_signals(self.store.connect, at(2)), 1)
        [row] = self.rows('title')
        with self.store.connect() as db:
            self.assertEqual((row['account_id'], row['event_id']), tuple(db.execute("SELECT account_id,id FROM events WHERE source_id='e1'").fetchone()))

    def test_the_owner_s_word_and_an_undo(self):
        self.turn(True)
        with self.store.connect() as db:
            enrichment.offer_facts(db, [([LEE], {'birthday': '--03-04'}, RECORD)], 'google', at(1))
            enrichment.put_fact(db, LEE, 'birthday', '--04-03', 3, 'owner', at(2))
            self.assertEqual(detail_sources.chosen(detail_sources.rows(db, LEE, 'birthday'), ('--04-03', 'owner'))['how'], 'owner')
            enrichment.drop_facts(db, [LEE], 'birthday', 'owner')
            self.assertEqual([r['source'] for r in detail_sources.rows(db, LEE, 'birthday')], ['google'])
            self.assertFalse(enrichment.add_fact(db, 'email:kim@globex.example', 'birthday', 'someday', 2, 'notes', at(3)))
            enrichment.add_fact(db, 'email:kim@globex.example', 'birthday', '--05-06', 2, 'notes', at(3))
            self.assertEqual([r['how'] for r in detail_sources.rows(db, 'email:kim@globex.example', 'birthday')], ['ai'])
            enrichment.drop_fact(db, 'email:kim@globex.example', 'birthday', 'notes', '--05-06')
            self.assertEqual(detail_sources.rows(db, 'email:kim@globex.example', 'birthday'), [])

    def test_google_gives_every_number_and_address_and_which_contact(self):
        contact = {'resourceName': 'people/c1', 'emailAddresses': [{'value': 'lee@globex.example'}],
                   'phoneNumbers': [{'canonicalForm': '+32470000001', 'type': 'mobile'}, {'value': '02 555 00 01', 'type': "Lee's desk"}],
                   'addresses': [{'formattedValue': 'Harbor Street 1\n1000 Brussels\nBelgium', 'streetAddress': 'Harbor Street 1', 'postalCode': '1000',
                                  'city': 'Brussels', 'countryCode': 'BE', 'type': 'home'}]}
        double = {'resourceName': 'people/c2', 'emailAddresses': [{'value': 'lee@globex.example'}], 'phoneNumbers': [{'canonicalForm': '+32470000009'}]}
        asked = {}

        def read(config, account, api, version, method, params, scope):
            asked[method] = (params.get('personFields') or params.get('readMask'), scope)
            return {'connections': [contact, double]} if method == 'people.connections.list' else {}

        def daily(now):
            facts = []
            workers.google_photo_offers(ON, {'id': 'home', 'email': 'sam@acme.example'}, read=read, facts=facts)
            with self.store.connect() as db:
                enrichment.offer_facts(db, facts, 'google', now, account='home')

        self.turn(True)
        for day in range(3):
            daily(at(24 * day))
        self.assertEqual({(r['value'], r['place'], r['ref'], r['account_id'], r['days']) for r in self.rows('phone')},
                         {('+32470000001', 'mobile', 'people/c1', 'home', 3), ('02 555 00 01', None, 'people/c1', 'home', 3),
                          ('+32470000009', None, 'people/c2', 'home', 3)})
        [row] = self.rows('address')
        self.assertEqual((json.loads(row['value']), row['place']), (
            {'line': 'Harbor Street 1, 1000 Brussels, Belgium', 'street': 'Harbor Street 1', 'postal': '1000', 'city': 'Brussels', 'country': 'BE'}, 'home'))
        # Addresses only from the owner's own contacts, with the permission already there
        self.assertEqual([m for m, (fields, _) in asked.items() if 'addresses' in fields.lower().replace('emailaddresses', '')], ['people.connections.list'])
        self.assertEqual([s for _, s in asked.values()], [s for _, _, s, _ in workers.GOOGLE_PHOTO_LISTS])
        contact['phoneNumbers'].pop()  # a number taken off the contact
        daily(at(72))
        self.assertEqual({r['value'] for r in self.rows('phone')}, {'+32470000001', '+32470000009'})
        del contact['addresses'], contact['phoneNumbers']  # the last ones: read, and empty now
        daily(at(96))
        self.assertEqual((self.rows('address'), [r['ref'] for r in self.rows('phone')]), ([], ['people/c2']))
        with self.store.connect() as db:  # the other contact's number still counts
            self.assertEqual(enrichment.people_facts(db, ids=[LEE])[LEE]['phone'][0], '+32470000009')
        # Off: nothing more is asked, and the pages give what they gave before
        plain = []
        workers.google_photo_offers(OFF, {'id': 'home', 'email': 'sam@acme.example'}, read=read, facts=plain)
        self.assertEqual(plain, [([LEE], {'phone': '+32470000009'}, RECORD, 'people/c2')])
        self.assertNotIn('addresses', asked['people.connections.list'][0].split(','))

    def test_whose_a_picture_is(self):
        links = {'google': 'https://lh3.googleusercontent.com/a/lee=s160-c', 'slack': 'https://avatars.slack-edge.com/lee_192.png'}
        with self.store.connect() as db:
            for who in (LEE, 'email:kim@globex.example', 'email:ann@globex.example'):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person','Made Up',1,?,1,?)",
                           (who, at(0), json.dumps({'identifiers': [who]})))
            enrichment.offer_photos(db, [(['email:kim@globex.example'], links['google'], False)], 'google', at(1))
        self.assertEqual(enrichment.contact_photos_step(self.store.connect, at(2), fetch=lambda url: (PNG, 'image/png')), 1)
        with self.store.connect() as db:
            enrichment.keep_photo(db, 'email:ann@globex.example', (PNG, 'image/png'), at(2), 'facebook')
        self.turn(True, at(3))
        self.assertEqual([(r['source'], r['value']) for r in self.rows('picture', 'email:kim@globex.example')], [('google', detail_sources.fingerprint(PNG))])
        self.assertEqual([r['source'] for r in self.rows('picture', 'email:ann@globex.example')], ['unknown'])  # never a guess
        with self.store.connect() as db:
            for source, chosen in (('google', False), ('slack', True), ('google', False)):
                enrichment.offer_photos(db, [([LEE], links[source] + '?e=' + source, chosen, source + '-1')], source, at(4), account='their-' + source)
        self.assertEqual({r['source'] for r in self.rows('picture_link')}, {'google', 'slack'})  # one link is kept today
        self.assertEqual(enrichment.contact_photos_step(self.store.connect, at(5), fetch=lambda url: (PNG, 'image/png')), 1)
        self.assertEqual([(r['source'], r['rank'], r['account_id'], r['ref']) for r in self.rows('picture')], [('slack', STATED, 'their-slack', 'slack-1')])
        with self.store.connect() as db:  # the contact has no picture any more
            enrichment.offer_photos(db, [([LEE], '', False, 'google-1')], 'google', at(6), account='their-google')
        self.assertEqual({r['source'] for r in self.rows('picture_link')}, {'slack'})

    def test_what_is_deleted_is_gone_from_the_file(self):
        self.turn(True)
        self.store.commit_page('acme-gmail', {'cursor': '1'}, [{
            'account_id': 'acme-gmail', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': at(1), 'title': 'Hello', 'body': 'Lee', 'deleted': False,
            'metadata': {'from': 'Lee <lee@globex.example>', 'to': 'sam@acme.example', 'thread_id': 't1', 'labels': ['INBOX']}}])
        self.offer('slack', {'title': 'Head of Sales'}, STATED, at(1))
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='m1'").fetchone()[0]
            db.execute("INSERT INTO detail_sources(identifier,field,value,rank,source,event_id,how,first_at,seen_at) VALUES(?,'phone','+32470000001',2,'mail',?,'code',?,?)",
                       (LEE, event, at(1), at(1)))
        self.store.commit_page('acme-gmail', {'cursor': '2'}, [{
            'account_id': 'acme-gmail', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': at(1), 'title': '', 'body': '', 'deleted': True, 'gone': 'deleted', 'metadata': {}}])
        self.assertEqual((self.rows('phone'), len(self.rows('title'))), ([], 1))
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person','Lee Parker',1,?,1,?)",
                       (LEE, at(1), json.dumps({'identifiers': [LEE]})))
            graph.delete_person(db, LEE, {}, at(2))
            enrichment.offer_facts(db, [([LEE], {'title': 'CEO', 'phones': ['+32470000001', '+32470000002']}, STATED)], 'slack', at(3))
            enrichment.offer_photos(db, [([LEE], 'https://avatars.slack-edge.com/lee_192.png', True)], 'slack', at(3), known_only=False)
        self.assertEqual([self.rows(f) for f in ('title', 'phone', 'picture_link')], [[], [], []])

    def test_values_are_sealed_and_the_rest_is_readable(self):
        self.store.message_protection(True)
        self.turn(True)
        self.offer('slack', {'title': 'Head of Sales'}, STATED, at(1))
        with sqlite3.connect(self.path) as db:
            source, value = db.execute('SELECT source,value FROM detail_sources').fetchone()
        self.assertEqual((source, isinstance(value, bytes)), ('slack', True))


if __name__ == '__main__':
    unittest.main()
