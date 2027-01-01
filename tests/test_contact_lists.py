"""The phones and emails on a person's page, and what a save or another way in may change of them: only what was added or
taken away, never a number nobody was shown (graph._list_edit). Made-up people, no model."""
import json
import unittest

import test_detail_page as td
import test_graph as tg
from machine import phone_numbers
from machine.ai import records
from machine.people import contact_facts
from machine.people.contact_share import ContactShare

graph = tg.graph
IVY, CHAT = td.IVY, 'wa:32470000061'
SOURCES = ['+32 470 00 00 62', '+32 470 00 00 63', '+32 470 00 00 64', '+32 9 000 00 65']


class ContactLists(unittest.TestCase):
    add, build, says, act, page, on = (getattr(td.DetailPage, k) for k in ('add', 'build', 'says', 'act', 'page', 'on'))

    def setUp(self):
        td.DetailPage.setUp(self)
        self.add(tg.chat(2, CHAT[3:], 'Ivy P'), tg.chat(1, CHAT[3:], 'Ivy P', mine=True))
        self.build()
        self.act('graph_same', a=IVY, b=CHAT, same=True)
        self.save([CHAT_NUMBER, '+32 470 00 00 66'])  # one the owner wrote
        self.says('google', {'phones': [(v, 'mobile') for v in SOURCES[:3]]}, day=2, ref='c1')
        self.says('outlook', {'phones': [(SOURCES[3], 'work')]}, day=5)
        self.build()

    def save(self, phones, kind='phones'):
        return self.act('graph_person_edit', node_id=self.page()['id'], fields={kind: phones})

    def listed(self):
        """What the form lists: the messages' and the owner's, which pages from before this knew only."""
        return [p['value'] for p in self.page()['phones']]

    def shown(self):
        """Every number on their page, as it shows them."""
        page = self.page()
        return [p['value'] for p in page['phones'] + page['details']['phones']]

    def kept(self, kind='phones'):
        with self.store.connect() as db:
            return graph.person_edits_for(db, [IVY, CHAT]).get(kind) or {}

    def test_the_page_has_them_all_the_messages_first_then_the_newest_source(self):
        shown = self.shown()
        self.assertEqual(shown[:3], [CHAT_NUMBER, '+32 470 00 00 66', SOURCES[3]])
        self.assertEqual(sorted(shown[3:]), SOURCES[:3])
        self.says('leaddelta', {'phone': '+32 470 00 00 67'}, day=9)
        self.says('facebook', {'phone': '+32 470 00 00 68'}, day=8)
        self.assertEqual([p['by'] for p in self.page()['details']['phones']], ['leaddelta', 'facebook', 'google', 'google', 'google'])

    def test_taking_one_away_takes_away_only_that_one(self):
        for gone in (SOURCES[1], CHAT_NUMBER, '+32 470 00 00 66'):
            before = self.shown()
            self.save({'remove': [gone]})
            self.assertEqual(self.shown(), [v for v in before if v != gone])
            self.build()
            self.assertEqual(self.shown(), [v for v in before if v != gone])

    def test_a_page_from_before_sends_its_list_and_what_it_did_not_list_stays(self):
        listed = self.listed()
        self.save(listed[1:])
        self.assertEqual(sorted(self.shown()), sorted([*listed[1:], *SOURCES[:3]]))
        self.save([*listed[1:], '+32 470 00 00 67'])
        self.save([])
        self.assertEqual(sorted(self.shown()), SOURCES[:3])

    def test_adding_one_only_adds_and_brings_back_one_taken_away(self):
        before = self.shown()
        self.save({'add': ['+32 470 00 00 67']})
        self.assertEqual(sorted(self.shown()), sorted([*before, '+32 470 00 00 67']))
        self.save({'remove': [SOURCES[0], CHAT_NUMBER]})
        self.save({'add': [SOURCES[0], '0470 00 00 61']})  # typed as at home
        self.assertEqual(sorted(self.shown()), sorted([*before, '+32 470 00 00 67']))
        self.assertEqual(self.kept()['removed'], [])

    def test_one_written_in_another_way_replaces_it_and_shows_once(self):
        self.save({'remove': [CHAT_NUMBER], 'add': ['0470 00 00 61']})
        self.assertEqual(self.listed(), ['+32 470 00 00 66', '0470 00 00 61', SOURCES[3]])
        self.assertNotIn(CHAT_NUMBER, self.shown())
        self.save({'add': ['0032 470 00 00 66']})
        self.assertEqual(len(self.shown()), 6)

    def test_a_number_taken_away_is_kept_once(self):
        for day, source in enumerate(('leaddelta', 'salesflare', 'facebook'), 6):
            self.says(source, {'phone': '0470 00 00 61'}, day=day)
            self.says(source, {'phone': '+32470000061'}, day=day, who='wa:32470000061')
        self.build()
        self.save({'remove': [CHAT_NUMBER]})
        self.save({'remove': [CHAT_NUMBER]})
        self.assertEqual(self.kept()['removed'], [CHAT_NUMBER])

    def test_more_than_ten_shown_can_still_be_taken_away(self):
        self.says('google', {'phones': [(f'+32 470 00 01 {n}', None) for n in range(10, 25)]}, day=3, ref='c1')
        self.build()
        before = self.shown()
        self.assertGreater(len(before), 15)
        self.save({'remove': ['+32 470 00 01 12']})
        self.assertEqual(len(self.shown()), len(before) - 1)
        with self.assertRaisesRegex(ValueError, 'Up to 10 phones'):
            self.save({'add': [f'+32 470 00 02 {n}' for n in range(10, 22)]})

    def test_a_detail_from_a_to_do_an_import_and_a_shared_contact_only_add(self):
        node = self.page()['id']
        before = self.shown()
        with self.store.connect() as db:
            self.assertTrue(contact_facts.add(db, node, 'phones', '+32 470 00 00 71', tg.NOW.isoformat()))
            self.assertFalse(contact_facts.add(db, node, 'phones', '0470 00 00 61', tg.NOW.isoformat()))  # theirs already
        self.build()
        self.assertEqual(sorted(self.shown()), sorted([*before, '+32 470 00 00 71']))
        self.act('graph_import_run', kind='person', text='Name,Email,Phone\nIvy Park,ivy@globex.example,+32 470 00 00 72\n')
        self.build()
        self.assertEqual(sorted(self.shown()), sorted([*before, '+32 470 00 00 71', '+32 470 00 00 72']))
        emails = [e['value'] for e in self.page()['emails']]
        with self.store.connect() as db:
            ContactShare._merge(db, node, {'phones': ['+32 470 00 00 73', '0470 00 00 61'], 'emails': ['ivy@third.example']}, tg.NOW.isoformat())
        self.build()
        self.assertEqual(sorted(self.shown()), sorted([*before, *(f'+32 470 00 00 7{n}' for n in (1, 2, 3))]))
        self.assertEqual([e['value'] for e in self.page()['emails']], [*emails, 'ivy@third.example'])

    def test_a_correction_and_a_connected_ai_change_no_number(self):
        before = self.shown()
        self.assertFalse({'phones', 'emails'} & set(records.DETAILS['person']))  # not something a connected AI can send
        with self.store.connect() as db:
            graph.person_edit(db, self.page()['id'], {'title': 'Buyer', 'location': 'Ghent'}, tg.NOW.isoformat())
        self.build()
        self.assertEqual(self.shown(), before)

    def test_an_address_that_came_while_the_form_was_open_stays(self):
        self.save({'add': ['ivy@second.example']}, 'emails')
        self.add(tg.mail(1, 'Ivy Park <ivy@globex.example>', 'sam@acme.com', cc='Ivy Park <ivy@globex2.example>'))
        self.build()
        before = [e['value'] for e in self.page()['emails']]
        self.save({'remove': ['ivy@second.example']}, 'emails')
        self.assertEqual([e['value'] for e in self.page()['emails']], [v for v in before if v != 'ivy@second.example'])

    def test_one_number_in_many_ways(self):
        belgian = ('+32 470 00 00 61', '0032 470 00 00 61', '0470/00.00.61', '+32 (0)470 00 00 61', '470 00 00 61', '32470000061')
        brazilian = ('+55 11 90000-0061', '0055 11 90000 0061', '(11) 90000-0061', '011 90000-0061', '5511900000061')
        for numbers, home in ((belgian, '32'), (brazilian, '55')):
            for code in (home, None):  # None: the home country isn't known
                for a in numbers:
                    for b in numbers:
                        self.assertTrue(phone_numbers.same(a, b, code), (a, b, code))
        for a, b, code in (('+32 470 00 00 61', '+32 470 00 00 62', None), ('0470 00 00 61', '0470 00 00 62', None), ('(11) 90000-0061', '(21) 90000-0061', None),
                           ('+31 6 00000061', '06 00000061', '32'), ('+32 9 000 00 65', '000 00 65', None)):
            self.assertFalse(phone_numbers.same(a, b, code), (a, b, code))

    def test_the_same_number_shows_once_without_a_home_country(self):
        with self.store.connect() as db:
            td.enrichment.set_pref(db, 'detail_code', '')
        self.says('leaddelta', {'phone': '0470 00 00 61'}, day=7)
        self.says('facebook', {'phone': '0470 00 00 62'}, day=8)
        self.build()
        self.assertEqual(len(self.shown()), 6)
        self.save({'remove': [SOURCES[0]]})
        self.assertEqual([v for v in self.shown() if v.endswith('62')], [])


CHAT_NUMBER = '+32470000061'

if __name__ == '__main__':
    unittest.main()
