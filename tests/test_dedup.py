"""Same person? Identities join on strong evidence only; a likely match is a question; a merge keeps everything and can be undone."""
import json
import unittest
import unittest.mock
from pathlib import Path

import test_graph as tg
from machine.sources import enrichment
import threading

graph = tg.graph
enrichment = enrichment
STAMP = tg.NOW.isoformat()


class SamePerson(unittest.TestCase):
    add = tg.Graph.add
    build = tg.Graph.build
    node = tg.Graph.node
    ids = tg.Graph.ids

    def setUp(self):
        tg.Graph.setUp(self)

    def people(self):
        with self.store.connect() as db:
            return {r['id']: json.loads(r['info'])['identifiers'] for r in db.execute("SELECT id,info FROM graph_nodes WHERE kind='person'")}

    def same_pairs(self):
        with self.store.connect() as db:
            return {(r['a'], r['b']) for r in db.execute('SELECT a,b FROM graph_same')}

    def say(self, x, y, same):
        return self.app.action('graph_same', {'a': x, 'b': y, 'same': same}, owner_dashboard=True)

    def test_work_mail_with_her_own_address_in_cc_is_one_person_and_her_whatsapp_is_asked(self):
        self.add(tg.mail(3, 'Rae Moreno <rae@lab.example>', 'sam@acme.com', cc='Rae Moreno <rae.moreno@gmail.com>', thread='plans'),
                 tg.mail(2, 'Sam <sam@acme.com>', 'Rae Moreno <rae.moreno@gmail.com>', ('SENT',), thread='weekend'),
                 tg.chat(1, '00000000021', 'Rae Moreno'), tg.chat(1, '00000000021', 'Rae Moreno', mine=True))
        self.build()
        people = self.people()
        node = next(n for n in people if n.startswith('email:'))
        self.assertEqual(sorted(map(sorted, people.values())), [['email:rae.moreno@gmail.com', 'email:rae@lab.example'], ['wa:00000000021']])
        self.assertEqual({j['by'] for j in self.node(node)['joined']}, {'message'})  # her CC
        # A work contact and a personal chat with only the name in common: a question, never a join by itself.
        self.assertEqual(self.same_pairs(), {tuple(sorted((node, 'wa:00000000021')))})
        self.say(node, 'wa:00000000021', True)
        self.build()
        self.assertEqual(list(map(sorted, self.people().values())), [['email:rae.moreno@gmail.com', 'email:rae@lab.example', 'wa:00000000021']])
        # An old link to one of her identities opens the merged person.
        self.assertEqual(self.app.graph_action({'node_id': 'wa:00000000021'})['id'], node)

    def test_a_merge_answers_at_once_and_the_worker_joins_them(self):
        self.add(tg.mail(3, 'Sam Rivera <sam.rivera@one.example>', 'sam@acme.com'), tg.mail(2, 'Sam Rivera <rivera@one.example>', 'sam@acme.com'))
        self.build()
        pair = ('email:rivera@one.example', 'email:sam.rivera@one.example')
        self.assertIn(pair[1], [s['id'] for s in self.node(pair[0])['same']])
        self.app.graph_worker_on, self.app.graph_dirty = True, threading.Event()  # as on a running Machine: rebuilds go to the graph worker
        builds = []
        self.app.graph_build = lambda **k: builds.append(k)
        self.say(*pair, True)
        self.assertEqual(builds, [])  # no whole build in the request: it held the database for tens of seconds
        self.assertTrue(self.app.graph_dirty.is_set())
        self.assertNotIn(pair, self.same_pairs())
        self.assertEqual(self.node(pair[0])['same'], [])  # her page stops asking before the rebuild
        del self.app.graph_build
        self.build()
        self.assertEqual(len(self.people()), 1)

    def test_a_pair_merges_made_one_already_is_not_asked_before_the_rebuild(self):
        # Merge on A and B, then on B and C: A and C are one person already, so the list stops asking at once (tapped,
        # it came back on the next redraw until the worker's rebuild).
        self.add(tg.mail(3, 'Sam Rivera <sam.rivera@one.example>', 'sam@acme.com'), tg.mail(2, 'Sam Rivera <rivera@one.example>', 'sam@acme.com'),
                 tg.mail(1, 'Sam Rivera <sam@one.example>', 'sam@acme.com'))
        self.build()
        one, two, three = 'email:sam.rivera@one.example', 'email:rivera@one.example', 'email:sam@one.example'
        listed = lambda: {frozenset((s['a']['id'], s['b']['id'])) for s in self.app.graph_action({})['same_person']}
        self.assertEqual(listed(), {frozenset(p) for p in ((one, two), (one, three), (two, three))})
        self.app.graph_worker_on, self.app.graph_dirty = True, threading.Event()  # rebuilds go to the graph worker
        self.app.graph_build = lambda **k: None
        self.say(one, two, True)
        self.say(two, three, True)
        self.assertEqual(listed(), set())
        self.say(one, three, True)  # the old list's Merge on it: quiet
        del self.app.graph_build
        self.build()
        self.assertEqual(len(self.people()), 1)

    def test_a_telegram_contact_merges_and_an_already_same_pair_is_no_error(self):
        # Merge on a Telegram contact said "Merge two different person ids from graph results": tg: wasn't a person id.
        self.add(tg.chat(2, '00000000031', 'Noor Haddad'),
                 {'account_id': 'tg', 'source_id': 't1', 'kind': 'telegram.message', 'occurred_at': tg.at(1), 'title': 'Noor', 'body': 'Hi',
                  'deleted': False, 'metadata': {'chat_id': '4242', 'chat_name': 'Noor H.', 'chat_kind': 'private', 'from_me': False, 'from': 'Noor H.'}})
        self.build()
        self.assertEqual(set(self.people()), {'tg:4242', 'wa:00000000031'})
        self.say('tg:4242', 'wa:00000000031', True)
        self.say('tg:4242', 'wa:00000000031', True)  # a second click on the same Merge
        self.say('wa:00000000031', 'wa:00000000031', True)  # a page from before the merge: one person already, so done
        self.build()
        self.assertEqual(list(self.people().values()), [['tg:4242', 'wa:00000000031']])
        for x, y, same in (('org:acme.com', 'wa:00000000031', True), ('tg:4242', 'tg:4242', False), ('', 'wa:00000000031', True)):
            with self.assertRaisesRegex(ValueError, '^Pick two people$'):  # plain words, never an id format
                self.say(x, y, same)

    def test_the_graph_worker_tries_again_soon_when_edits_kept_coming(self):
        app, calls = self.app, []
        app.graph_dirty, app.stop = threading.Event(), threading.Event()
        app.graph_freshness, app.own_addresses_fetch, app.history_graph_step = (lambda: 1), (lambda: None), (lambda: False)

        def build(lock_last=True, apart=False, keep=False):
            self.assertTrue(apart)  # in a process of its own (machine/graph/apart.py)
            calls.append(lock_last)
            if len(calls) == 1:
                raise graph.Outdated()
            app.stop.set()
        app.graph_build = build
        app.graph_dirty.set()
        with unittest.mock.patch('machine.app.graph_actions.GRAPH_RETRY_SECONDS', 0):
            app.graph_worker()
        self.assertEqual(calls, [False, False])  # tried again at once, never a build that holds the write lock throughout

    def test_two_people_with_one_name_never_merge_by_themselves(self):
        self.add(tg.mail(3, 'Sam Rivera <sam.rivera@one.example>', 'sam@acme.com'),
                 tg.mail(2, 'Sam Rivera <rivera@one.example>', 'sam@acme.com'),
                 tg.chat(1, '00000000031', 'Sam Rivera'))
        self.build()
        self.assertEqual(len(self.people()), 3)  # two addresses carry the name: nobody is joined on the name
        pairs = self.same_pairs()
        self.assertIn(('email:rivera@one.example', 'email:sam.rivera@one.example'), pairs)
        self.assertEqual(len(pairs), 3)  # a question for each pair, nothing more
        view = self.app.graph_action({})
        self.assertEqual({s['why'] for s in view['same_person']}, {'Same name', 'Same name, both at one.example'})
        # Not the same is remembered: no question again, also after a rebuild.
        self.say('email:rivera@one.example', 'email:sam.rivera@one.example', False)
        with self.assertRaisesRegex(ValueError, 'their word stays'):
            self.app.graph_action({'merge': ['email:sam.rivera@one.example', 'email:rivera@one.example']})  # a review can't overrule it
        self.build()
        self.assertNotIn(('email:rivera@one.example', 'email:sam.rivera@one.example'), self.same_pairs())
        self.assertEqual(len(self.people()), 3)

    def test_a_name_read_from_an_address_an_initial_or_a_company_name_is_no_same_name(self):
        sent = ('SENT',)
        self.add(tg.mail(3, 'Sam <sam@acme.com>', 'pm_bounces@pm-bounces.one.example', sent),  # the same local part, no name
                 tg.mail(3, 'Sam <sam@acme.com>', 'pm_bounces@pm-bounces.two.example', sent),
                 tg.mail(3, 'Sam <sam@acme.com>', 'jo.vale@one.example', sent),
                 tg.mail(3, 'Sam <sam@acme.com>', 'jo.vale@two.example', sent),
                 tg.mail(2, 'P Lee <p@three.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'p@three.example', sent),  # an initial
                 tg.mail(2, 'P Lee <lee@four.example>', 'sam@acme.com'), tg.mail(2, 'Sam <sam@acme.com>', 'lee@four.example', sent),
                 tg.mail(2, 'Blue Harbor <info@blueharbor.example>', 'sam@acme.com'),  # the company's own name
                 tg.mail(2, 'Blue Harbor <team@news.blueharbor.example>', 'sam@acme.com'),
                 tg.mail(1, 'Sam Rivera <sam.rivera@one.example>', 'sam@acme.com'), tg.mail(1, 'Sam Rivera <rivera@one.example>', 'sam@acme.com'))
        self.build()
        self.assertEqual(self.same_pairs(), {('email:rivera@one.example', 'email:sam.rivera@one.example')})  # a full name someone gave

    def test_a_similar_name_needs_something_shared_and_is_only_asked(self):
        self.add(tg.mail(3, 'Kit Lane <kit@globex.example>', 'sam@acme.com'),
                 tg.mail(2, 'Kit <k.lane@globex.example>', 'sam@acme.com'),
                 tg.mail(2, 'Kit <kit@initech.example>', 'sam@acme.com'))
        self.build()
        self.assertEqual(len(self.people()), 3)
        asked = self.node('email:kit@globex.example')['same']
        self.assertEqual([(s['id'], s['why']) for s in asked], [('email:k.lane@globex.example', 'Similar name, both at globex.example')])
        self.assertNotIn('email:kit@initech.example', {s['id'] for s in asked})  # nothing shared: not even a question

    def test_only_a_first_name_at_other_domains_needs_strong_evidence(self):
        # Cold senders who share a first name, at unrelated domains, on one big project or with one common role
        self.add(tg.mail(3, 'Rory <rory@quill-law.example>', 'sam@acme.com'),
                 tg.mail(3, 'Rory <rory@harbor-homes.example>', 'sam@acme.com'),
                 tg.mail(2, 'Wren Ash <wren@ironfleet.example>', 'sam@acme.com'),
                 tg.mail(2, 'Wren <wren@carcare.example>', 'sam@acme.com'),
                 tg.mail(2, 'Tam Olsen <tam@gradeup.example>', 'sam@acme.com'),
                 tg.mail(2, 'Tam <tam@capital.example>', 'sam@acme.com'),
                 tg.mail(1, 'Ivo <ivo@north.example>', 'sam@acme.com'),
                 tg.mail(1, 'Ivo <ivo@south.example>', 'sam@acme.com'))
        on_project = ['email:rory@quill-law.example', 'email:rory@harbor-homes.example', 'email:wren@ironfleet.example', 'email:wren@carcare.example']
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,created_at) VALUES(7,'Early testers',?)", (STAMP,))
            db.executemany('INSERT INTO project_people(project_id,node_id,created_at) VALUES(7,?,?)', [(n, STAMP) for n in on_project])
            db.executemany("INSERT INTO person_roles(identifier,role,source,created_at) VALUES(?,'former trial user','review',?)",
                           [(n, STAMP) for n in ('email:tam@gradeup.example', 'email:tam@capital.example')])
            # the same number on record for both Ivos: that is evidence
            db.executemany('INSERT INTO person_edits(identifier,fields,updated_at) VALUES(?,?,?)',
                           [(n, json.dumps({'phones': {'added': [number]}}), STAMP)
                            for n, number in (('email:ivo@north.example', '+32 470 00 00 51'), ('email:ivo@south.example', '0470 00 00 51'))])
            db.execute("INSERT INTO graph_same(a,b,why,score) VALUES('email:rory@harbor-homes.example','email:rory@quill-law.example',"
                       "'Similar name, on the same project',1.5)")  # what an older build asked
        self.build()
        self.assertEqual(self.same_pairs(), {('email:ivo@north.example', 'email:ivo@south.example')})
        self.assertEqual(self.node('email:rory@quill-law.example')['same'], [])  # its person page asks nothing either
        self.assertEqual(self.node('email:ivo@north.example')['same'][0]['why'], 'Similar name, the same phone number')
        self.assertEqual(len(self.people()), 8)  # an older question just goes: nothing merged
        with self.store.connect() as db:
            self.assertFalse(db.execute('SELECT 1 FROM graph_merges').fetchone())  # nor kept apart as Not the same

    def test_a_project_across_many_companies_is_no_evidence_and_a_small_one_is(self):
        # A catch-all project (testers from many companies): first-name-only senders at three domains and one full name in a
        # chat. Being on it says nothing, and one full name several of them match is none of theirs.
        fillers = ['Quinn Avery', 'Rufus Bell', 'Selma Cho', 'Tibor Dahl', 'Ugo Ekström', 'Vera Fox', 'Wes Grant', 'Yoko Hale']
        testers = [f'email:{n.split()[0].lower()}@co{i}.example' for i, n in enumerate(fillers)]
        scotts = [f'email:scott@{d}.example' for d in ('kadima', 'salesq', 'steel')]
        self.add(*(tg.mail(3, f'{n} <{t[6:]}>', 'sam@acme.com') for n, t in zip(fillers, testers)),
                 *(tg.mail(2, f'Scott <{s[6:]}>', 'sam@acme.com') for s in scotts),
                 tg.chat(2, '00000000061', 'Scott Lee'),
                 # a small project at one organization: a first name at its domain and a full name in a chat
                 tg.mail(1, 'Nia <nia@harbor.example>', 'sam@acme.com'), tg.mail(1, 'Bo Berg <bo@harbor.example>', 'sam@acme.com'),
                 tg.chat(1, '00000000062', 'Nia Holt'))
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,created_at) VALUES(8,'Early testers',?)", (STAMP,))
            db.execute("INSERT INTO projects(id,name,created_at) VALUES(9,'Harbor rollout',?)", (STAMP,))
            db.executemany('INSERT INTO project_people(project_id,node_id,created_at) VALUES(8,?,?)',
                           [(n, STAMP) for n in testers + scotts + ['wa:00000000061']])
            db.executemany('INSERT INTO project_people(project_id,node_id,created_at) VALUES(9,?,?)',
                           [(n, STAMP) for n in ('email:nia@harbor.example', 'email:bo@harbor.example', 'wa:00000000062')])
            db.executemany("INSERT INTO graph_same(a,b,why,score) VALUES(?,'wa:00000000061','Similar name, on the same project',1.5)",
                           [(s,) for s in scotts])  # what an older build asked
        self.build()
        self.assertEqual(self.same_pairs(), {('email:nia@harbor.example', 'wa:00000000062')})
        self.assertEqual(self.node('wa:00000000061')['same'], [])  # its page asks nothing either
        self.assertEqual(self.node('wa:00000000062')['same'][0]['why'], 'Similar name, on the same project')
        with self.store.connect() as db:
            self.assertFalse(db.execute('SELECT 1 FROM graph_merges').fetchone())  # the old questions just go: nothing kept apart

    def test_her_number_in_her_own_mail_joins_a_colleagues_does_not(self):
        own = tg.mail(3, 'Ann Ito <ann@client.example>', 'sam@acme.com')
        own['body'] = 'Thanks!\n\nAnn Ito\nClient Co\n+32 470 00 00 41'
        quoted = tg.mail(2, 'Bo Berg <bo@client.example>', 'sam@acme.com')
        quoted['body'] = 'Sure.\n\nOn Mon, Ann Ito <ann@client.example> wrote:\n> call Lou on +32 470 00 00 42'
        self.add(own, quoted, tg.chat(1, '32470000041', 'Ann'), tg.chat(1, '32470000042', 'Lou'), tg.chat(1, '32470000043', 'Bo Berg'))
        self.build()
        people = self.people()
        self.assertIn('wa:32470000041', people['email:ann@client.example'])
        self.assertEqual(self.node('email:ann@client.example')['joined'][0]['by'], 'signature')
        self.assertIn('wa:32470000042', people)  # another person's number, quoted: not hers
        self.assertIn('email:bo@client.example', people)

    def test_the_same_linkedin_profile_joins(self):
        self.add(tg.mail(3, 'Jo Park <jo@hooli.example>', 'sam@acme.com'), tg.mail(2, 'J. Park <jpark@pied.example>', 'sam@acme.com'))
        with self.store.connect() as db:
            for who in ('email:jo@hooli.example', 'email:jpark@pied.example'):
                enrichment.save_person(db, who, 'found', {'title': 'Engineer', 'linkedin_url': 'https://www.linkedin.com/in/jo-park-0/'}, STAMP)
        self.build()
        self.assertEqual(len(self.people()), 1)

    def test_merge_keeps_everything_and_undo_splits_for_good(self):
        first = tg.mail(4, 'Kit Lane <kit@globex.example>', 'sam@acme.com', thread='deal')
        self.add(first, tg.mail(3, 'Sam <sam@acme.com>', 'Kit Lane <kit@globex.example>', ('SENT',), thread='deal'),
                 tg.chat(2, '00000000051', 'Kitty'), tg.chat(2, '00000000051', 'Kitty', mine=True))
        self.build()
        work, chat = 'email:kit@globex.example', 'wa:00000000051'
        deal, = self.ids([first['source_id']])
        with self.store.connect() as db:
            graph.set_role(db, chat, 'old friend', 'owner', STAMP)
            graph.label(db, [deal], 'Globex renewal', 'owner', STAMP)
            db.execute("INSERT INTO person_photos(identifier,key,type,data,saved_at) VALUES(?,?,?,?,?)", (chat, 'a' * 32, 'image/png', b'png', STAMP))
            fact = db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Kit likes long walks.','d1',?)", (STAMP,)).lastrowid
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'review',?)", (fact, chat, STAMP))
        self.build()
        before = {n: self.node(n)['signals'] for n in (work, chat)}
        self.say(work, chat, True)
        merged = self.app.graph_action({'node_id': work})
        self.assertEqual(sorted(self.people()[work]), [work, chat])
        self.assertEqual(merged['signals'], sum(before.values()))  # all history
        self.assertEqual(merged['role'], 'old friend')
        self.assertEqual(merged['profile']['photo'], 'api/person-photo?p=' + 'a' * 32)
        self.assertIn('project:', ' '.join(l['id'] for l in merged['links'] if l['kind'] == 'project'))
        self.assertEqual([k['id'] for k in merged['open']['known']], [fact])
        self.assertEqual(merged['joined'][0]['why'], 'merged by you')
        # Undo: apart again, remembered, never asked or joined again.
        self.say(work, chat, False)
        self.build()
        self.assertEqual(set(self.people()), {work, chat})
        self.assertNotIn((chat, work), self.same_pairs())
        self.assertEqual(self.node(chat)['role'], 'old friend')

    def test_an_automatic_join_can_be_undone(self):
        self.add(tg.mail(3, 'Rae Moreno <rae@lab.example>', 'sam@acme.com', cc='Rae Moreno <rae.moreno@gmail.com>'))
        self.build()
        node, = self.people()
        edge = self.node(node)['joined'][0]
        self.say(edge['a'], edge['b'], False)
        self.build()
        self.assertEqual(len(self.people()), 2)
        self.add(tg.mail(1, 'Rae Moreno <rae@lab.example>', 'sam@acme.com', cc='Rae Moreno <rae.moreno@gmail.com>'))
        self.build()
        self.assertEqual(len(self.people()), 2)  # new evidence doesn't overrule the owner

    def test_only_the_owner_merges_on_the_dashboard_and_never_a_deleted_person(self):
        self.add(tg.mail(3, 'Rae Moreno <rae@lab.example>', 'sam@acme.com', cc='Rae Moreno <rae.moreno@gmail.com>'),
                 tg.mail(2, 'Kit <kit@globex.example>', 'sam@acme.com'))
        self.build()
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('graph_same', {'a': 'email:rae@lab.example', 'b': 'email:kit@globex.example', 'same': True})
        node, = [n for n, ids in self.people().items() if 'email:rae@lab.example' in ids]
        self.app.delete_person(node, workspace=Path(self.temp.name))
        self.assertEqual(set(self.people()), {'email:kit@globex.example'})  # both her addresses gone, and forgotten
        with self.assertRaisesRegex(ValueError, 'deleted permanently'):
            self.say('email:rae.moreno@gmail.com', 'email:kit@globex.example', True)
        self.add(tg.mail(1, 'Rae Moreno <rae.moreno@gmail.com>', 'sam@acme.com'))
        self.build()
        self.assertEqual(set(self.people()), {'email:kit@globex.example'})

    def test_merge_all_takes_every_listed_pair_but_never_a_not_the_same_and_one_undo_splits_them(self):
        self.add(tg.mail(3, 'Sam Rivera <sam.rivera@one.example>', 'sam@acme.com'), tg.mail(3, 'Sam Rivera <rivera@one.example>', 'sam@acme.com'),
                 tg.mail(2, 'Kit Lane <kit@globex.example>', 'sam@acme.com'), tg.mail(2, 'Kit <k.lane@globex.example>', 'sam@acme.com'),
                 tg.mail(1, 'Lee Ames <lee@north.example>', 'sam@acme.com'), tg.mail(1, 'Lee Ames <ames@north.example>', 'sam@acme.com'))
        self.build()
        listed = [[s['a']['id'], s['b']['id']] for s in self.app.graph_action({})['same_person']]
        self.assertEqual(len(listed), 3)
        self.say('email:ames@north.example', 'email:lee@north.example', False)  # the list on screen still shows it
        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('graph_same_all', {'pairs': listed})
        said = self.app.action('graph_same_all', {'pairs': listed}, owner_dashboard=True)
        self.assertEqual(said['merged'], 2)
        people = self.people()
        self.assertEqual(len(people), 4)
        self.assertIn('email:lee@north.example', people)
        self.assertIn('email:ames@north.example', people)  # Not the same is never merged
        self.assertEqual(self.same_pairs(), set())
        # One Undo: every pair of the batch is two people again, and asked again; Not the same stays.
        self.assertEqual(self.app.action('graph_same_all', {'undo': said['batch']}, owner_dashboard=True)['split'], 2)
        self.assertEqual(len(self.people()), 6)
        self.assertEqual(self.same_pairs(), {('email:rivera@one.example', 'email:sam.rivera@one.example'),
                                              ('email:k.lane@globex.example', 'email:kit@globex.example')})
        # Undo on one pair of a Merge all still works on its own.
        said = self.app.action('graph_same_all', {'pairs': listed}, owner_dashboard=True)
        self.say('email:k.lane@globex.example', 'email:kit@globex.example', False)
        self.build()
        people = self.people()
        self.assertEqual(len(people), 5)
        self.assertIn('email:k.lane@globex.example', people)
        self.assertEqual(sorted(next(ids for ids in people.values() if 'email:rivera@one.example' in ids)),
                         ['email:rivera@one.example', 'email:sam.rivera@one.example'])
        self.assertEqual(self.app.action('graph_same_all', {'pairs': listed}, owner_dashboard=True)['batch'], None)  # nothing left to merge

    def test_a_domain_or_a_placeholder_is_not_a_name(self):
        self.assertIsNone(graph.plain_name('HelloShop.example'))
        self.assertIsNone(graph.plain_name('Unknown sender'))
        self.assertEqual(graph.name_words(None, 'email:jane.doe@mail.example'), ['jane', 'doe'])
        self.assertEqual(graph.name_match(['alex', 'lee'], ['alexander', 'lee']), 'similar')
        self.assertIsNone(graph.name_match(['ann', 'lee'], ['ann', 'berg']))


class FirstNameOnly(unittest.TestCase):
    """likely_same on people as machine/graph/people.py stores them: only a first name in common takes strong evidence."""

    def asked(self, people, projects=None, around=None):
        from machine.graph import same_person
        union = type('Union', (), {'find': staticmethod(lambda n: n), 'kept_apart': staticmethod(lambda a, b: False)})
        alike = {n: {'derived': False, 'strength': 0.5, 'role': None, 'phones': set(), 'linkedin': set(), **p,
                     'words': graph.name_words(p['name'])} for n, p in people.items()}
        projects = projects or {}
        rows = same_person.likely_same(alike, union, lambda n: (around or {}).get(n, set()), projects, weights=same_person.project_weights(projects, alike))
        return {(a, b): why for a, b, why, _ in rows}

    def test_free_mail_or_people_around_them_is_no_evidence(self):
        self.assertEqual(self.asked({'email:bo@gmail.com': {'name': 'Bo', 'mail': {'gmail.com'}, 'domains': set()},
                                     'email:bo.stone@gmail.com': {'name': 'Bo Stone', 'mail': {'gmail.com'}, 'domains': set()},
                                     'wa:1': {'name': 'Lee', 'mail': set(), 'domains': set()},
                                     'wa:2': {'name': 'Lee Park', 'mail': set(), 'domains': set()}},
                                    around={'email:bo@gmail.com': {'x'}, 'email:bo.stone@gmail.com': {'x'}, 'wa:1': {'y'}, 'wa:2': {'y'}}), {})

    def test_the_owners_own_domain_with_a_small_project_is(self):
        people = {'email:ivy@owner.example': {'name': 'Ivy', 'mail': {'owner.example'}, 'domains': set()},
                  'email:ivy.ito@owner.example': {'name': 'Ivy Ito', 'mail': {'owner.example'}, 'domains': set()}}
        self.assertEqual(self.asked(people, {n: {1} for n in people}),
                         {('email:ivy.ito@owner.example', 'email:ivy@owner.example'): 'Similar name, on the same project'})

    def test_one_full_name_several_first_names_at_other_companies_match_is_none_of_theirs(self):
        # each "Ray" on a small project of their own company, the full name (no address) on all three
        people = {f'email:ray@r{i}.example': {'name': 'Ray', 'mail': {f'r{i}.example'}, 'domains': {f'r{i}.example'}} for i in range(3)}
        projects = {n: {i} for i, n in enumerate(people)}
        people['wa:3'], projects['wa:3'] = {'name': 'Ray Hunt', 'mail': set(), 'domains': set()}, {0, 1, 2}
        self.assertEqual(self.asked(people, projects), {})
        del people['email:ray@r1.example'], people['email:ray@r2.example']  # one of them alone: a fair question
        self.assertEqual(list(self.asked(people, projects).values()), ['Similar name, on the same project'])


if __name__ == '__main__':
    unittest.main()
