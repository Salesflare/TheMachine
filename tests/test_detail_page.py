"""How do you know this? on someone's page (machine/people/detail_page.py), "Not right" (graph.not_right), and the rules
(machine/sources/detail_rules.py) choosing the value that counts, through rebuilds and merges. Made-up people, no model."""
import json
import unittest
from unittest.mock import patch

import test_birthdays as tb
import test_graph as tg
import timeutil
from machine.people import detail_page, person_birthday
from machine.sources import detail_sources, enrichment
from machine.web import graph_page
from timeutil import local_tz

graph = tg.graph
IVY, WORK, HOME = 'email:ivy@globex.example', 'email:ivy@globex.example', 'email:ivy.park@mail.example'
RECORD, STATED = enrichment.RECORD, enrichment.STATED


class DetailPage(unittest.TestCase):
    add, build = tg.Graph.add, tg.Graph.build

    def setUp(self):
        tg.Graph.setUp(self)
        self.add(tg.mail(3, 'Ivy Park <ivy@globex.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Ivy Park <ivy@globex.example>', ('SENT',)))
        self.on()

    def on(self, on=True):
        enrichment.detail_sources_step(self.store.connect, {'detail_sources': on, 'country': 'BE'}, '2026-06-01T08:00:00+00:00')

    def says(self, source, fields, rank=RECORD, day=1, who=IVY, ref=None, **more):
        with self.store.connect() as db:
            enrichment.offer_facts(db, [([who], fields, rank, ref)], source, f'2026-06-{day:02d}T09:00:00+00:00', **more)

    def act(self, action, **args):
        return self.app.action(action, args, owner_dashboard=True)

    def ask(self, field, value=None, node=IVY):
        return self.act('graph_detail', node_id=node, field=field, value=value)

    def said(self, field, value=None, node=IVY):
        return [(s['source'], v['value']) for v in self.ask(field, value, node)['values'] for s in v['said']]

    def page(self, node=IVY):
        with self.store.connect() as db:
            row = graph.resolve(db, node)
            found = {'id': row['id'], 'kind': row['kind'], **json.loads(row['info'])}
            return {**found, **detail_page.page(db, found)}

    def title(self, node=IVY):
        return (self.page(node).get('profile') or {}).get('title')

    def test_who_says_it_who_agrees_and_what_it_was_before(self):
        self.says('linkedin', {'title': 'Sales Lead'}, STATED, 1)
        self.says('linkedin', {'title': 'Head of Sales'}, STATED, 5)
        self.says('google', {'title': 'head of sales'}, RECORD, 6)
        self.says('salesforce', {'title': 'Account Executive'}, RECORD, 7)
        self.build()
        got = self.ask('title')
        self.assertEqual(got['value'], 'Head of Sales')
        self.assertEqual([(v['value'], v['agrees'], [(s['source'], s['at']) for s in v['said']]) for v in got['values']],
                         [('Head of Sales', True, [('linkedin', '2026-06-05'), ('google', '2026-06-06')]), ('Account Executive', False, [('salesforce', '2026-06-07')])])
        self.assertEqual(got['before'], [{'value': 'Sales Lead', 'source': 'linkedin', 'until': '2026-06-05'}])
        self.assertTrue(got['can_say_not_right'])

    def test_not_right_holds_whoever_repeats_it_through_a_rebuild_and_can_be_undone(self):
        self.says('linkedin', {'title': 'Head of Sales'}, STATED, 1)
        self.says('google', {'title': 'Account Executive'}, RECORD, 1)
        self.build()
        self.act('graph_not_right', node_id=IVY, field='title', value='Head of Sales')
        self.assertEqual(self.title(), 'Account Executive')  # at once, before the build
        self.says('slack', {'title': 'Head of sales'}, STATED, 9)
        self.build()
        self.assertEqual(self.title(), 'Account Executive')
        self.assertNotIn('not_right', self.page()['edited'])
        self.says('slack', {'title': 'Partner'}, STATED, 10)  # something else is welcome
        self.build()
        self.assertEqual(self.title(), 'Partner')
        self.act('graph_not_right', node_id=IVY, field='title', value='Head of Sales', undo=True)
        self.says('slack', {'title': 'Head of Sales'}, STATED, 11)
        self.build()
        self.assertEqual(self.title(), 'Head of Sales')

    def test_after_not_right_nothing_older_comes_up_and_edit_still_says_what_there_is(self):
        self.says('salesforce', {'title': 'Account Executive', 'phone': '+32470000051'}, RECORD, 2)
        self.says('linkedin', {'title': 'Sales Lead', 'phone': '+32470000052'}, STATED, 3)
        self.says('linkedin', {'title': 'Head of Sales'}, STATED, 20)
        with self.store.connect() as db:  # a look-up doesn't say how old it is
            db.execute("INSERT INTO person_profiles(identifier,status,profile,fetched_at) VALUES(?,'found',?,?)", (IVY, json.dumps({'title': 'Sales'}), tg.NOW.isoformat()))
        self.build()
        self.act('graph_not_right', node_id=IVY, field='title', value='Head of Sales')
        for _ in range(2):
            self.assertEqual((self.title(), self.page()['details']['hidden']), (None, ['title']))
            self.assertIn(('salesforce', 'Account Executive'), self.said('title'))
            self.build()
        self.says('linkedin', {'title': ''}, STATED, 21)  # the wrong one goes at its source: what is older stays away
        self.build()
        self.assertIsNone(self.title())
        self.says('salesforce', {'title': 'Partner'}, RECORD, 22)
        self.build()
        self.assertEqual((self.title(), self.page()['details']['hidden']), ('Partner', []))

    def test_not_right_on_a_look_up_and_with_the_flag_off_again(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO person_profiles(identifier,status,profile,fetched_at) VALUES(?,'found',?,?)",
                       (IVY, json.dumps({'title': 'Sales', 'city': 'Springfield', 'country': 'US'}), tg.NOW.isoformat()))
        self.build()
        self.assertEqual(self.said('location'), [('lookup', 'Springfield')])
        self.act('graph_not_right', node_id=IVY, field='location', value='Springfield')
        self.act('graph_person_edit', node_id=IVY, fields={'title': ''})  # emptied in Edit: the same
        for _ in range(2):
            self.build()
            profile = self.page().get('profile') or {}
            self.assertEqual((profile.get('title'), profile.get('city'), profile.get('country')), (None, None, None))
            self.on(False)
        self.assertNotIn('details', self.page())
        self.assertEqual(self.ask('title')['values'], [])

    def test_the_owners_own_value_wins_and_takes_not_right_back(self):
        self.says('linkedin', {'title': 'Head of Sales'}, STATED, 1)
        self.build()
        self.act('graph_not_right', node_id=IVY, field='title', value='Head of Sales')
        self.act('graph_person_edit', node_id=IVY, fields={'title': 'Head of Sales'})
        self.build()
        got = self.ask('title')
        self.assertEqual((self.title(), got['own'], got['can_say_not_right'], got['values'][0]['said'][0]['source']), ('Head of Sales', True, False, 'owner'))
        with self.store.connect() as db:
            self.assertNotIn('not_right', graph.person_edits_for(db, [IVY]))

    def test_two_identities_are_judged_together_and_a_merge_keeps_not_right(self):
        self.add(tg.mail(4, 'Ivy P <ivy.park@mail.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Ivy P <ivy.park@mail.example>', ('SENT',)))
        self.says('google', {'title': 'Sales Lead'}, RECORD, 2, HOME)
        self.says('linkedin', {'title': 'Head of Sales'}, STATED, 2, WORK)
        self.build()
        self.act('graph_not_right', node_id=WORK, field='title', value='Head of Sales')
        self.act('graph_same', a=WORK, b=HOME, same=True)
        self.build()
        node = self.page(WORK)['id']
        self.assertEqual(self.title(node), 'Sales Lead')
        self.assertEqual(self.said('title', node=node), [('google', 'Sales Lead')])

    def test_numbers_and_addresses_only_a_source_has(self):
        self.says('google', {'phones': [('+32470000051', 'work'), ('0470 00 00 52', 'home')], 'addresses': [(detail_sources.address('Kouter 12, 9000 Gent, Belgium'), 'work')]}, account='home', ref='c1')
        self.build()
        details = self.page()['details']
        self.assertIn('work', [p['place'] for p in details['phones']] + list(details['places'].values()))
        self.assertEqual([(a['line'], a['place']) for a in details['addresses']], [('Kouter 12, 9000 Gent, Belgium', 'work')])
        address, phone = details['addresses'][0]['value'], details['phones'][0]['value']
        self.assertEqual(self.said('address', address), [('google', 'Kouter 12, 9000 Gent, Belgium')])
        self.act('graph_not_right', node_id=IVY, field='address', value=address)
        self.act('graph_not_right', node_id=IVY, field='phone', value=phone)
        self.build()
        details = self.page()['details']
        self.assertEqual((details['addresses'], phone in [p['value'] for p in details['phones'] + self.page()['phones']]), ([], False))

    def test_a_build_reads_only_so_it_runs_once(self):
        self.add(tg.mail(4, 'Ivy P <ivy.park@mail.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'Ivy P <ivy.park@mail.example>', ('SENT',)))
        self.says('google', {'title': 'Sales Lead'}, RECORD, 1, HOME)
        self.says('linkedin', {'title': 'Head of Sales'}, STATED, 2, WORK)
        self.build()
        self.act('graph_same', a=WORK, b=HOME, same=True)
        with patch.object(graph, '_build', wraps=graph._build) as tries:
            self.build()
        self.assertEqual(tries.call_count, 1)
        self.assertEqual(self.title(self.page(WORK)['id']), 'Head of Sales')

    def test_two_titles_nobody_can_choose_between_show_both(self):
        self.says('google', {'title': 'Sales Lead'}, RECORD, 1)
        self.says('outlook', {'title': 'Buyer'}, RECORD, 1)
        self.build()
        either = self.page()['details']['either'].get('title')
        self.assertEqual({(e['value'], e['source']) for e in either or ()}, {('Sales Lead', 'google'), ('Buyer', 'outlook')})
        self.act('graph_person_edit', node_id=IVY, fields={'title': 'Buyer'})
        self.build()
        self.assertEqual((self.title(), self.page()['details']['either']), ('Buyer', {}))

    def test_a_name_and_an_organization_say_where_they_come_from(self):
        self.says('google', {'name': 'Ivy P. Park'}, RECORD, 1)
        self.build()
        self.assertEqual(self.said('name'), [('messages', 'Ivy Park'), ('google', 'Ivy P. Park')])
        self.assertEqual(self.said('company')[0][0], 'address')
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO org_profiles(domain,status,profile,fetched_at) VALUES('globex.example','found',?,?)",
                       (json.dumps({'about': 'Makes pumps.', 'linkedin_url': 'https://www.linkedin.com/company/globex'}), tg.NOW.isoformat()))
        self.build()
        org = 'org:globex.example'
        self.assertEqual(self.said('about', node=org), [('lookup', 'Makes pumps.')])
        self.act('graph_not_right', node_id=org, field='about', value='Makes pumps.')
        self.build()
        page = self.page(org)
        self.assertEqual((page['profile'].get('about'), page['profile']['linkedin_url'], page['edited']), (None, 'https://www.linkedin.com/company/globex', []))

    def test_only_the_owner_asks_and_nothing_of_it_is_kept_in_the_graph(self):
        self.says('google', {'title': 'Sales Lead'}, RECORD, 1)
        self.build()
        for action in ('graph_detail', 'graph_not_right'):
            with self.assertRaisesRegex(ValueError, 'Only the owner'):
                self.app.action(action, {'node_id': IVY, 'field': 'title', 'value': 'Sales Lead'}, owner_dashboard=False)
        with self.assertRaisesRegex(ValueError, 'Not a detail'):
            self.ask('notes')
        with self.store.connect() as db:
            self.assertNotIn('details', json.loads(graph.resolve(db, IVY)['info']))
            self.assertEqual(detail_page.page(db, {'id': IVY, 'kind': 'person', 'team_only': True}), {})


class TwoBirthdays(unittest.TestCase):
    graph_call, event, person, mail, morning = tb.Birthdays.graph_call, tb.Birthdays.event, tb.Birthdays.person, tb.Birthdays.mail, tb.Birthdays.morning
    SAM = 'email:sam@mail.example'

    def setUp(self):
        tb.Birthdays.setUp(self)
        self.today = timeutil.clock(local_tz()).date()
        self.person(self.SAM, 'Sam Rivera', 3.4, events=[self.mail('sam@mail.example', True, 3)])
        enrichment.detail_sources_step(self.store.connect, {'detail_sources': True}, tb.ago(4))

    def test_both_are_named_on_the_first_and_one_press_settles_it(self):
        later = self.today + tb.dt.timedelta(days=30)
        with self.store.connect() as db:
            for source, day in (('google', self.today), ('facebook', later)):
                enrichment.offer_facts(db, [([self.SAM], {'birthday': f'--{day:%m-%d}'}, RECORD)], source, tb.ago(2))
            got = person_birthday.get(db, self.SAM)
            self.assertEqual({e['source'] for e in got['either']}, {'google', 'facebook'})
            first, second = (tb.birthdays.today(db, d, local_tz()) for d in (self.today, later))
        self.assertEqual(([(p['name'], len(p['either'])) for p in first], second), ([('Sam Rivera', 2)], []))
        todos, run = self.morning()
        self.assertEqual(todos, [])
        self.assertRegex(json.dumps(run, ensure_ascii=False, default=str), r'Sam Rivera’s birthday is .+ \(Google contacts\) or .+ \(Facebook\)\. Pick the right one')
        self.app.action('graph_birthday', {'node_id': self.SAM, 'month': later.month, 'day': later.day, 'year': ''}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertNotIn('either', person_birthday.get(db, self.SAM))
            self.assertEqual([[p['name'] for p in tb.birthdays.today(db, d, local_tz())] for d in (self.today, later)], [[], ['Sam Rivera']])


if __name__ == '__main__':
    unittest.main()
