"""Contact details from email signatures (machine/people/signature_block.py, signature_places.py, signature_shared.py and
signature_details.py): whose signature it is, what is read, what an address is made of, what colleagues share, the newest signature, "Not right",
the owner's word, and a message that goes. Made-up people, no model: the replies are written here."""
import datetime as dt
import json
import re
import unittest
from unittest import mock

import deletion_reach
import test_graph as tg
import timeutil
from machine.people import detail_page, signature_block, signature_details, signature_places
from machine.sources import detail_sources, enrichment

ON = {'signatures': True, 'detail_sources': True, 'country': 'BE'}
KIM, LEE = 'email:kim@globex.example', 'email:lee@globex.example'
OFFICE = 'Kerkstraat 14, 9000 Gent'


def sign(name, *lines):
    return '\n'.join(['Hello Sam,', '', 'That works for us.', '', name, *lines])


def reply(prompt, **said):
    """A model that signs with the sender's name, gives every line and the title under the name; said: {sender: changes}."""
    out = {}
    for line in prompt.split('\n'):
        if not line.startswith('{"item"'):
            continue
        i = json.loads(line)
        lines = [x.split(' ', 1)[1] for x in re.sub('</?untrusted[^>]*>', '', i['text']).split('\n')]
        at = next((n for n, x in enumerate(lines) if x.startswith(i['sender'])), 0)
        out[i['item']] = {'signer': i['sender'], 'lines': list(range(1, len(lines) + 1)), 'title': lines[at + 1], 'company': '', 'country': 'BE',
                          'numbers': {n: 'office' for n in i.get('numbers', ())}, **said.get(i['sender'].split()[0], {})}
    return json.dumps(out)


class Keeping(unittest.TestCase):
    add, build = tg.Graph.add, tg.Graph.build

    def setUp(self):
        tg.Graph.setUp(self)
        with self.store.connect():
            enrichment.detail_sources_step(self.store.connect, ON, '2026-06-01T08:00:00+00:00')

    def mail(self, days, name, address, *lines, thread=None, **more):
        m = tg.mail(days, f'{name} <{address}>', 'sam@acme.com', thread=thread, **more)
        m['body'] = sign(name, *lines)
        self.add(m)
        return m['source_id']

    def read(self, asked=None, **said):
        """One run; returns the prompts it sent."""
        self.build()
        with self.store.connect() as db:
            state = signature_details.prepare(db, ON)
            prompts = [b['prompt'] for b in state['batches']]
            self.found = signature_details.conclude(db, state, [reply(p, **said) for p in prompts] if asked is None else asked)
        self.build()
        return prompts

    def says(self, identifier, field):
        with self.store.connect() as db:
            return sorted(json.loads(r['value'])['line'] if field == 'address' else r['value'] for r in detail_sources.rows(db, identifier, field) if r['source'] == 'signature')

    def counts(self, identifier):
        with self.store.connect() as db:
            return {r[0]: r[1] for r in db.execute('SELECT field,value FROM person_facts WHERE identifier=?', (identifier,))}

    def org(self):
        with self.store.connect() as db:
            row = tg.graph.resolve(db, 'org:globex.example')
            return detail_page.page(db, {'id': row['id'], 'kind': 'org', **json.loads(row['info'])})['details']

    def test_details_are_kept_with_their_message_and_read_once(self):
        self.mail(3, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0475 12 34 56', OFFICE, 'www.globex.example')
        self.assertEqual(len(self.read()), 1)
        self.assertEqual({k: v for k, v in self.counts(KIM).items()}, {'title': 'Head of Sales', 'phone': '+32475123456', 'website': 'https://www.globex.example'})
        with self.store.connect() as db:
            row = detail_sources.rows(db, KIM, 'address')[0]
        self.assertEqual(json.loads(row['value']), {'line': OFFICE, 'street': 'Kerkstraat', 'number': '14', 'postal': '9000', 'city': 'Gent', 'country': 'BE'})
        self.assertTrue(row['event_id'])
        self.assertEqual((row['rank'], row['how'], row['seen_at'][:10]), (enrichment.STATED, 'code', tg.at(3)[:10]))
        self.mail(1, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0475 12 34 56', OFFICE, 'www.globex.example')
        self.assertEqual(self.read(), [], 'the same signature again costs nothing')

    def test_a_changed_signature_is_noticed_and_takes_the_place_of_the_old_one(self):
        self.mail(9, 'Kim Peeters', 'kim@globex.example', 'Sales Assistant', 'M 0475 12 34 56', 'T 09 225 11 22')
        self.read()
        self.mail(2, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0476 65 43 21')
        self.assertEqual(len(self.read()), 1)
        self.assertEqual((self.counts(KIM)['title'], self.says(KIM, 'phone')), ('Head of Sales', ['+32476654321']))
        self.mail(1, 'Kim Peeters', 'kim@globex.example', 'Sent from my phone')
        self.assertEqual(self.read(), [], 'a short one under a reply takes nothing away')
        self.assertEqual(self.says(KIM, 'phone'), ['+32476654321'])

    def test_someone_elses_signature_gives_nothing(self):
        self.mail(3, 'Kim Peeters', 'kim@globex.example', 'Assistant to Lee Bos', 'M 0475 12 34 56')
        self.read(Kim={'signer': 'Lee Bos'})
        self.assertEqual((self.counts(KIM), self.found['theirs']), ({}, 0))

    def test_what_colleagues_share_is_their_organizations(self):
        self.mail(5, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0475 12 34 56', 'T 09 225 11 22', OFFICE, 'www.globex.example')
        self.read()
        self.assertEqual(self.says(KIM, 'address'), [OFFICE], 'one person alone says nothing of the organization')
        self.assertEqual(self.org()['addresses'], [])
        self.mail(4, 'Lee Bos', 'lee@globex.example', 'Planner', 'T 09 225 11 22', OFFICE, 'www.globex.example')
        self.read()
        got = self.org()
        self.assertEqual(([p['value'] for p in got['phones']], [a['line'] for a in got['addresses']], got['website']), (['+3292251122'], [OFFICE], 'https://www.globex.example'))
        for who in (KIM, LEE):
            self.assertEqual((self.says(who, 'address'), self.says(who, 'website')), ([], []))
        self.assertEqual((self.says(KIM, 'phone'), self.says(LEE, 'phone')), (['+32475123456'], []))
        self.assertNotIn('website', self.counts(KIM))
        # Lee moves on: the office is only in Kim's signature then, and Kim's again
        self.mail(1, 'Lee Bos', 'lee@globex.example', 'Planner', 'T 02 225 11 22')
        self.read()
        self.assertEqual((self.org()['addresses'], self.says(KIM, 'address'), sorted(self.says(KIM, 'phone'))), ([], [OFFICE], ['+32475123456', '+3292251122']))

    def test_two_offices_stay_two_with_who_they_were_seen_for(self):
        for n, (name, office) in enumerate((('Kim Peeters', OFFICE), ('Lee Bos', OFFICE), ('Ann Maes', 'Meir 5, 2000 Antwerpen'), ('Bo Claes', 'Meir 5, 2000 Antwerpen'))):
            self.mail(5, name, f'{name.split()[0].lower()}@globex.example', 'Planner', f'M 0475 12 34 5{n}', office)
        self.read()
        self.assertEqual({a['line']: sorted(a['people']) for a in self.org()['addresses']}, {OFFICE: ['Kim Peeters', 'Lee Bos'], 'Meir 5, 2000 Antwerpen': ['Ann Maes', 'Bo Claes']})
        self.build()
        got = self.app.action('graph_detail', {'node_id': 'org:globex.example', 'field': 'address', 'value': self.org()['addresses'][0]['value']}, owner_dashboard=True)
        self.assertEqual([s['source'] for v in got['values'] for s in v['said']], ['signature'])
        self.app.action('graph_not_right', {'node_id': 'org:globex.example', 'field': 'address', 'value': self.org()['addresses'][0]['value']}, owner_dashboard=True)
        self.assertEqual(len(self.org()['addresses']), 1)

    def test_people_at_a_mail_provider_share_nothing(self):
        for name in ('Kim Peeters', 'Lee Bos'):
            self.mail(3, name, f'{name.split()[0].lower()}@gmail.com', 'Planner', OFFICE)
        self.read()
        self.assertEqual(self.says('email:kim@gmail.com', 'address'), [OFFICE])

    def test_the_owners_word_and_not_right_win(self):
        self.mail(5, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0475 12 34 56')
        self.read()
        with self.store.connect() as db:
            tg.graph.not_right(db, KIM, 'title', 'Head of Sales', timeutil.stamp())
            tg.graph.not_right(db, KIM, 'phone', '+32475123456', timeutil.stamp())
        self.mail(1, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0475 12 34 56', 'Globex')
        self.read()
        self.assertEqual(self.counts(KIM), {})

    def test_a_deleted_message_takes_its_details_along(self):
        source = self.mail(5, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0475 12 34 56', OFFICE)
        self.read()
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]
            deletion_reach.gone(db, 'message', [event], words=True)
            left = [db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in ('detail_sources', 'person_facts', 'signature_reads')]
        self.assertEqual(left, [0, 0, 0])

    def test_shared_inboxes_newsletters_and_the_owner_are_never_read(self):
        self.mail(3, 'Kim Peeters', 'info@globex.example', 'Head of Sales', 'M 0475 12 34 56')
        self.mail(3, 'Lee Bos', 'lee@globex.example', 'Planner', 'M 0475 12 34 57', list_unsubscribe='<mailto:out@globex.example>')
        self.mail(3, 'Sam', 'sam@acme.com', 'Founder', 'M 0475 12 34 58')
        self.assertEqual(self.read(), [])

    def test_an_answer_that_fails_is_asked_again_three_times_at_most(self):
        self.mail(3, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0475 12 34 56')
        for _ in range(signature_details.TRIES):
            self.assertEqual(len(self.read(asked=['no JSON'])), 1)
        self.assertEqual(self.read(), [])

    def test_when_it_may_run(self):
        with self.store.connect() as db:
            at = lambda h, m=0: dt.datetime(2026, 6, 5, h, m, tzinfo=dt.timezone.utc)  # noqa: E731
            self.assertEqual([signature_details.due(db, at(*t)) for t in ((0, 20), (0, 40), (3, 10), (3, 40))], [True, False, False, True])

    def test_a_month_has_room_for_so_many(self):
        for n in range(5):
            self.mail(5 - n, f'Kim{n} Peeters', f'kim{n}@globex{n}.example', 'Buyer', '+32 9 223 45 6' + str(n))
        clock = lambda month: mock.patch.object(timeutil, 'clock', return_value=dt.datetime(2026, month, 2, 12, tzinfo=dt.timezone.utc))  # noqa: E731
        with mock.patch.object(signature_details, 'MONTH', 3):
            with clock(6):
                first = ''.join(self.read())
                self.assertEqual([f'Kim{n}' in first for n in range(5)], [False, False, True, True, True])
                with self.store.connect() as db:
                    self.assertFalse(signature_details.due(db))
                self.assertEqual(self.read(), [])
            with clock(7), self.store.connect() as db:
                self.assertTrue(signature_details.due(db))
            with clock(7):
                self.assertIn('Kim1', ''.join(self.read()))

    def test_who_the_owner_writes_to_goes_before_who_wrote_last(self):
        for n in range(4):
            self.mail(9 - n, f'Kim{n} Peeters', f'kim{n}@globex{n}.example', 'Buyer', '+32 9 223 45 6' + str(n))
        for days, n in ((8, 1), (7, 1), (8, 0)):  # one they write to often, and one they wrote to once
            self.add(tg.mail(days, 'sam@acme.com', f'kim{n}@globex{n}.example', labels=['SENT']))
        order = []
        with mock.patch.object(signature_details, 'MOST', 1):
            for _ in range(4):
                sent = ''.join(self.read())
                order += [n for n in range(4) if f'Kim{n}' in sent]
        self.assertEqual(order, [1, 0, 3, 2])

    def test_a_sender_the_graph_has_as_no_person_is_never_read(self):
        self.mail(1, 'Kim Peeters', 'kim@globex.example', 'Buyer')
        self.build()
        with self.store.connect() as db:
            db.execute("DELETE FROM graph_identifiers WHERE identifier=?", (KIM,))
            signature_details.queue(db)
            signature_details._wait(db, [(KIM[6:], '2026-06-01T08:00:00+00:00', None)])
            self.assertFalse(signature_details.due(db))
            self.assertEqual(signature_details.prepare(db, ON)['asked'], 0)

    def test_a_turn_that_never_came_costs_no_room(self):
        self.mail(1, 'Kim Peeters', 'kim@globex.example', 'Buyer')
        self.read(asked=[None])
        with self.store.connect() as db:
            self.assertEqual(signature_details._spent(db)[1], 0)

    def test_switched_off_what_it_gave_goes_and_the_rest_stays(self):
        self.mail(5, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0475 12 34 56', OFFICE)
        self.read()
        with self.store.connect() as db:
            enrichment.offer_facts(db, [([KIM], {'title': 'Sales'}, enrichment.RECORD)], 'google', tg.at(9))
            while signature_details.clear(db):
                pass
            self.assertEqual(db.execute('SELECT count(*) FROM signature_reads').fetchone()[0], 0)
        self.assertEqual(self.counts(KIM), {'title': 'Sales'})

    def test_switched_on_again_halfway_everyone_is_read_again(self):
        self.mail(5, 'Kim Peeters', 'kim@globex.example', 'Head of Sales', 'M 0475 12 34 56')
        self.mail(4, 'Mia Claes', 'mia@initech.example', 'Notary', 'M 0475 99 88 77')
        self.read()
        with self.store.connect() as db:
            self.assertEqual(signature_details.clear(db, 1), 1)
            self.assertTrue(signature_details.due(db, dt.datetime(2026, 6, 5, 12, tzinfo=dt.timezone.utc)))
        self.assertEqual(len(self.read()), 1)
        self.assertEqual((self.says(KIM, 'phone'), self.says('email:mia@initech.example', 'phone')), (['+32475123456'], ['+32475998877']))


class Reading(unittest.TestCase):
    def test_whose_name_it_is(self):
        for name, sender, email, theirs in (
                ('Kim Peeters', 'Jan Willems', 'jan@a.example', False), ('Jan Peeters', 'Jan Willems', 'jan@a.example', False), ('J. Willems', 'Jan Willems', 'x@a.example', True),
                ('WILLEMS Jan', 'Jan Willems', 'x@a.example', True), ('Jan', 'Jan Willems', 'x@a.example', True), ('Peter Willems', 'Jan Willems', 'willems@a.example', False),
                ('Jan Willems', '', 'jwillems@a.example', True), ('Kim Peeters', '', 'jwillems@a.example', False), ('Taro Tanaka', '田中 太郎', 'tanaka@a.example', True),
                ('Bob Smith', 'Robert Smith', 'bsmith@a.example', True), ('Professor Ann Lee FRSE', 'Prof. Ann Lee', 'a@a.example', True), ('', 'Jan Willems', 'jan@a.example', False)):
            with self.subTest(name=name, sender=sender):
                self.assertEqual(signature_block.fits(name, {'name': sender, 'email': email}), theirs)

    def test_numbers_and_what_is_none(self):
        numbers = lambda line, *countries: [(p['value'], p['mobile']) for _, p in signature_block.numbers([line], countries)]  # noqa: E731
        self.assertEqual(numbers('T +32 (0)9 225 11 22 | 0475/12.34.56', 'BE'), [('+3292251122', False), ('+32475123456', True)])
        self.assertEqual(numbers('(503) 555-0142', 'US'), [('+15035550142', None)])
        self.assertEqual(numbers('IBAN BE68 5390 0754 7034, BTW BE 0412.555.666', 'BE'), [])
        self.assertEqual(numbers('www.shop4502251122.example', 'BE'), [])

    def test_addresses_taken_apart(self):
        for line, near, want in (
                ('Kerkstraat 14 bus 3, 9000 Gent', ['BE'], ('Kerkstraat', '14', '9000', 'Gent', None, 'BE')),
                ('Office: 1420 NE Alder St, Suite 200, Portland, OR 97232', [], ('NE Alder St', '1420', '97232', 'Portland', 'OR', 'US')),
                ('27 bis rue des Tanneurs, 69005 Lyon Cedex 03, France', [], ('rue des Tanneurs', '27 bis', '69005', 'Lyon', None, 'FR')),
                ('Unit 6, Canal Works, 18 Weaver Street, Manchester M4 6BF', [], ('Weaver Street', '18', 'M4 6BF', 'Manchester', None, 'GB')),
                ('Rua 25 de Março, 120 - Sala 4 - Centro, São Paulo - SP, 05422-010', [], ('Rua 25 de Março', '120', '05422-010', 'São Paulo', 'SP', 'BR')),
                ('D-20457 Hamburg', ['DE'], None), ('Kerkstraat 14, 9000 Gent', [], None)):  # a place alone; a country nobody can tell
            with self.subTest(line=line):
                got = signature_places.find([line], near)
                self.assertEqual(tuple(got[0].get(k) for k in ('street', 'number', 'postal', 'city', 'region', 'country')) if got else None, want)
                self.assertTrue(not got or got[0]['line'] == line)

    def test_nothing_that_does_not_stand_there_is_kept(self):
        sender = {'name': 'Kim Peeters', 'email': 'kim@globex.example'}
        found = signature_block.newest([{'body': sign('Kim Peeters', 'Head of Sales', 'Meir 5'), 'thread': 't'}], sender)
        said = {'signer': 'Kim Peeters', 'lines': [1, 2, 3, 99], 'title': 'Chief of Sales', 'company': 'Initech', 'numbers': [],
                'addresses': [{'lines': [3], 'street': 'Meir', 'number': '5', 'city': 'Antwerpen'}, 'x']}
        self.assertEqual(signature_block.details(found, said, sender), {})

    def test_an_entry_that_is_no_json_costs_the_others_nothing(self):
        self.assertEqual(signature_block.read('{"1": {"signer": "A"}, "2": {"signer": "B" oops}, "3": {"signer": "C"}}', [1, 2, 3]), {1: {'signer': 'A'}, 3: {'signer': 'C'}})
        self.assertIsNone(signature_block.read(None, [1]))


if __name__ == '__main__':
    unittest.main()
