"""Which records a kept document or note is about (machine/graph/about_rules.py, machine/graph/doc_about.py): by its own
words, on the record's side only, kept current in small steps and gone with its document. Made-up people and notes; how
often it is right is measured apart (evals/doc-about)."""
import datetime as dt
import json
import random
import sqlite3
import tempfile
import unittest
from unittest import mock
from pathlib import Path

import machine.main as machine_main
from machine import kinds, stamps, steps_apart
from machine.graph import about_rules, core as graph, doc_about, doc_links, doc_names

NOW = dt.datetime.now(dt.timezone.utc)
ANN = 'ann.marsh@client.example'
WMAIL = {'id': 'wmail', 'service': 'gmail', 'boundary': 'work:acme', 'email': 'sam@acme.example'}
WNOTES = {'id': 'wnotes', 'service': 'notion', 'boundary': 'work:acme'}
VAULT = {'id': 'vault', 'service': 'obsidian', 'boundary': 'personal:home'}
CONFIG = {'accounts': [WMAIL, WNOTES, VAULT], 'owner_name': 'Sam Example'}
Record = about_rules.Record


def mail(n):
    return {'account_id': 'wmail', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(days=n)).isoformat(), 'title': 'Hello', 'body': 'Hi',
            'deleted': False, 'metadata': {'from': f'Ann Marsh <{ANN}>', 'to': 'sam@acme.example', 'cc': '', 'labels': ['INBOX'], 'message-id': f'<{n}@x>', 'thread_id': f't{n}'}}


def page(n, title, body='Some text.', account='wnotes', kind='notion.page', **meta):
    return {'account_id': account, 'source_id': f'{n:032x}', 'kind': kind, 'occurred_at': (NOW - dt.timedelta(days=n)).isoformat(), 'title': title, 'body': body, 'deleted': False,
            'reviewed': True, 'metadata': meta}


class Rules(unittest.TestCase):
    names = about_rules.Names([
        Record('ann', 'person', 'Ann Marsh', (ANN,), (), 'client'), Record('tom1', 'person', 'Tom Baker', (), (), 'client'), Record('tom2', 'person', 'Tom Baker', (), (), 'print'),
        Record('client', 'org', 'Client Clinics', (), ('client.example',)), Record('print', 'org', 'Harbor Print', (), ('harborprint.example',)),
        Record('site', 'project', 'Website', people=('ann',))])

    def about(self, title, text='', folder=''):
        return set(about_rules.judge(self.names, title, text, folder))

    def test_a_title_a_folder_and_a_text_that_keeps_coming_back_to_them(self):
        self.assertIn('ann', self.about('Ann Marsh, first call'))
        self.assertIn('ann', self.about('Tuesday', 'Not much.', 'People/Ann Marsh'))
        self.assertIn('ann', self.about('Tuesday', 'Ann Marsh wants an earlier start.\n\nAnn also asked for the floor plan.\n\nCall Ann on Friday.'))

    def test_a_mention_a_first_name_and_a_longer_name_are_not_about_them(self):
        for title, text in (('Soup', 'Fry the onion.\n\nAnn Marsh says to add lemon.'), ('Ann', 'Ann called. Ann will call back. Ann again.'), ('Ann Marsh-Ortega', ''),
                            ('Guests', '- Ann Marsh\n- Tom Baker\n- Kim Lane')):
            self.assertNotIn('ann', self.about(title, text), title)

    def test_a_projects_notes_are_not_about_who_does_the_work(self):
        text = '{}Ann Marsh measured the header.\n\nAnn sends two colors.\n\nAnn asks for a quote.'
        self.assertEqual(self.about('Website, first week', text.format('')), {'site'})
        self.assertEqual(self.about('First week', text.format('Website: ')), {'site'})
        self.assertIn('ann', self.about('First week', text.format('')))
        self.assertIn('ann', self.about('Ann Marsh and the Website', text.format('')))

    def test_two_people_with_one_name_never_mix(self):
        self.assertEqual(self.about('Tom Baker', 'Call him back.'), set())
        found = self.about('Tom Baker', 'Tom at Harbor Print has the proofs.')
        self.assertIn('tom2', found)
        self.assertNotIn('tom1', found)

    def test_a_one_word_name_needs_something_of_its_own_beside_it(self):
        self.assertNotIn('site', self.about('Website', 'Ideas for a blog about bread.'))
        self.assertIn('site', self.about('Website', 'Ann Marsh sends the pictures.'))


class Kept(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)
        self.store.commit_page('wmail', {}, [mail(n) for n in (1, 2, 3)])
        self.store.commit_page('wnotes', {}, [page(4, 'Ann Marsh', source_url='https://www.notion.so/x'), page(5, 'Bread')])
        self.store.commit_page('vault', {}, [page(6, 'Ann Marsh birthday', account='vault', kind='obsidian.note', folder='')])
        with self.store.connect() as db:
            graph.build(db, CONFIG, NOW.isoformat())
        self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 3)

    def listed(self):
        with self.store.connect() as db:
            return [d['title'] for d in doc_links.for_record(db, 'email:' + ANN, CONFIG)]

    def test_the_kinds_are_every_note_kind(self):
        self.assertEqual(sorted(doc_about.KINDS), sorted(kinds.of(flag='notes')))
        for kind in doc_about.KINDS:
            self.assertIn(f"kind='{kind}'", doc_about.FIRST)
            self.assertEqual(sum(f"'{kind}'" in sql for sql in doc_about.SCHEMA), 2)

    def test_what_waits_is_found_by_index_and_never_while_a_run_goes(self):
        with self.store.connect() as db:
            for sql, given in ((doc_about.WAITING, (5,)), (doc_about.OLDEST, ('2030', 'x', 5))):
                plan = ' '.join(r['detail'] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, given))
                self.assertIn('SEARCH', plan)
                self.assertIn('COVERING INDEX doc_about_state_read', plan)
                self.assertNotIn('TEMP B-TREE', plan)
        self.store.commit_page('wnotes', {}, [page(8, 'Another')])
        with mock.patch.object(doc_about.apart, 'running', return_value=True):
            self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 0)
        self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 1)

    def test_documents_kept_before_the_tables_wait_too(self):
        with self.store.connect() as db:
            db.execute('DROP TABLE doc_about_state')
            doc_about.ensure(db)
        self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 3)

    def test_with_nothing_changed_the_names_are_not_worked_out_again(self):
        def looked():
            """What a step with the notes read long ago does: how many it read, and whether it worked out the names."""
            with mock.patch.object(doc_about, 'records', wraps=doc_about.records) as records:
                return doc_about.step(self.store, CONFIG, pause=0), records.call_count

        def old():
            with self.store.connect() as db:
                db.execute("UPDATE doc_about_state SET read_at='2020-01-01'")
        old()
        self.assertEqual([looked(), looked()], [(0, 1)] * 2)  # tables without their counters: worked out each time
        with self.store.connect() as db:
            stamps.watch(db, ('projects', 'project_people'))
            stamps.watch_graph_who(db)
            stamps.watch_graph_shared(db)
        self.assertEqual([looked(), looked()], [(0, 1), (0, 0)])
        changes = ("UPDATE graph_nodes SET name='Ann Marshall' WHERE id='email:%s'" % ANN,
                   "INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES('email:new@harbor.example','person','Nora Quist','{}',1,1)",
                   "INSERT INTO projects(name,created_at) VALUES('Harbor rollout','2026-12-01')")
        for change in changes:
            with self.store.connect() as db:
                db.execute(change)
            self.assertEqual(looked()[1], 1, change)
            old()
            looked()
        self.assertEqual(looked(), (0, 0))
        with self.store.connect() as db:  # one read against older names comes of age, nothing else changed
            db.execute("UPDATE doc_about_state SET names_hash='older' WHERE event_id=(SELECT min(event_id) FROM doc_about_state)")
        self.assertEqual(looked(), (1, 1))
        old()
        looked()
        with mock.patch.object(doc_about, 'LOOK_AGAIN', 0):
            self.assertEqual(looked(), (0, 1))

    def test_a_document_changed_while_it_is_read_is_read_again(self):
        self.store.commit_page('wnotes', {}, [page(5, 'Bread for Ann Marsh')])
        read = doc_about.read

        def meanwhile(names, row):
            self.store.commit_page('wnotes', {}, [page(5, 'Bread')])
            return read(names, row)
        with mock.patch.object(doc_about, 'read', meanwhile):
            doc_about.step(self.store, CONFIG, pause=0)
        self.assertEqual(self.listed(), ['Ann Marsh'])
        self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 1)

    def test_a_work_page_lists_work_documents_only(self):
        self.assertEqual(self.listed(), ['Ann Marsh'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM doc_about WHERE node_id=?', ('email:' + ANN,)).fetchone()[0], 2)  # the Personal note is hers too, on neither

    def test_read_once_and_again_only_when_it_changed(self):
        self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 0)
        self.store.commit_page('wnotes', {}, [page(5, 'Bread with Ann Marsh')])
        self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 1)
        self.assertEqual(self.listed(), ['Ann Marsh', 'Bread with Ann Marsh'])

    def test_read_again_after_a_while_when_the_graph_has_other_names(self):
        with self.store.connect() as db:
            db.execute("UPDATE doc_about_state SET read_at='2020-01-01'")
        self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 0)
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET name='Ann Marsh-Ortega' WHERE id=?", ('email:' + ANN,))
        self.assertEqual(doc_about.step(self.store, CONFIG, limit=2, pause=0), 2)
        self.assertEqual(doc_about.step(self.store, CONFIG, limit=2, pause=0), 1)
        self.assertEqual(self.listed(), [])

    def test_gone_with_its_document(self):
        self.store.commit_page('wnotes', {}, [{**page(4, ''), 'deleted': True}])
        self.assertEqual(self.listed(), [])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM doc_about_state').fetchone()[0], 2)

    def test_an_agents_record_read_never_lists_them(self):
        with self.store.connect() as db:
            found = graph.detail(db, 'email:' + ANN, events=50)
            notes = {r[0] for r in db.execute("SELECT id FROM events WHERE kind<>'gmail.message'")}
        self.assertFalse(notes & set(found['event_ids']))


class Changed(unittest.TestCase):
    """Names in the Graph change: only documents with the words of one that did are read again, and what is kept is what
    reading every one of them again gives."""
    FIRST, LAST = ('Ann', 'Tom', 'José', 'Mia', 'Ørsted', 'Анна', 'Front'), ('Marsh', 'Baker', 'Ortega', 'Marsh-Ortega', 'Quist', 'Лебедева')
    ORGS = (('Fernhill Clinics', 'fernhill.example'), ('Harbor Print', 'harborprint.example'), ('Front', 'front.example'), ('Oakline Logistics', 'oakline.example'))
    SEEDS = range(4)
    PROJECTS = ('Website', 'Fernhill rollout', 'Harbor Print brochure', 'Annual report')

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)

    def do(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args).fetchall()]

    def person(self, email, name, org=None, also=()):
        self.do('INSERT OR REPLACE INTO graph_nodes(id,kind,name,info,strength,signals) VALUES(?,?,?,?,1,1)', 'email:' + email, 'person', name,
                json.dumps({'identifiers': ['email:' + email, *also]}))
        self.do("DELETE FROM graph_links WHERE a=? AND kind='member'", 'email:' + email)
        if org:
            self.do("INSERT INTO graph_links(a,b,kind,strength) VALUES(?,?,'member',1)", 'email:' + email, 'org:' + org)

    def notes(self, *texts):
        self.store.commit_page('wnotes', {}, [page(n, title, body, folder=folder) for n, (title, body, folder) in enumerate(texts, 1)])

    def step(self):
        """One look at every document, all of them due: the titles that were read."""
        self.do("UPDATE doc_about_state SET read_at='2020-01-01' WHERE read_at>''")
        with mock.patch.object(doc_about, 'read', wraps=doc_about.read) as read:
            doc_about.step(self.store, CONFIG, limit=10_000, pause=0)
        return sorted(c.args[1]['title'] for c in read.call_args_list)

    def kept(self):
        return sorted(self.do('SELECT node_id,event_id FROM doc_about'))

    def full(self):
        """What reading every document again gives, kept nowhere."""
        with self.store.connect() as db:
            found, stands = doc_about.records(db, CONFIG)
            names = about_rules.Names(found)
            rows = db.execute("SELECT id,title,body,metadata FROM events WHERE deleted=0 AND kind='notion.page'").fetchall()
            return sorted({(i, r['id']) for r in rows for record in doc_about.read(names, r) for i in stands[record]})

    def start(self):
        self.person(ANN, 'Ann Marsh')
        self.person('tom@client.example', 'Tom Baker')
        self.notes(('Ann Marsh', 'First call.', ''), ('Tom Baker', 'Proofs.', ''), ('Mia Quist', 'Lunch.', ''), ('Bread', 'Flour and water.', ''), ('Garden', 'Roses.', ''))
        self.assertEqual(len(self.step()), 5)
        self.assertEqual(self.step(), [])
        self.assertEqual({e for e, _ in self.kept()}, {'email:' + ANN, 'email:tom@client.example'})

    def test_a_renamed_person(self):
        self.start()
        self.person(ANN, 'Mia Quist')
        self.assertEqual(self.step(), ['Ann Marsh', 'Mia Quist'])
        self.assertEqual([i for e, i in self.kept() if e == 'email:' + ANN], [3])  # the third note's, "Mia Quist"
        self.assertEqual(self.kept(), self.full())

    def test_a_merged_person(self):
        self.start()
        self.do("DELETE FROM graph_nodes WHERE id='email:tom@client.example'")
        self.person(ANN, 'Ann Marsh', also=('email:tom@client.example',))
        self.assertEqual(self.step(), ['Tom Baker'])  # hers says the same without him: no address of his is in it
        self.assertEqual({e for e, _ in self.kept()}, {'email:' + ANN})
        self.assertEqual(self.kept(), self.full())

    def test_a_new_name_that_is_in_old_documents(self):
        self.start()
        self.person('mia@quist.example', 'Mia Quist')
        self.assertEqual(self.step(), ['Mia Quist'])
        self.assertIn('email:mia@quist.example', {e for e, _ in self.kept()})
        self.assertEqual(self.kept(), self.full())

    def test_a_name_that_went_and_came_back(self):
        self.start()
        self.do('DELETE FROM graph_nodes WHERE id=?', 'email:' + ANN)
        self.assertEqual(self.step(), ['Ann Marsh'])
        self.assertEqual({e for e, _ in self.kept()}, {'email:tom@client.example'})
        self.assertEqual(self.step(), [])
        self.assertEqual(self.do("SELECT count(*) FROM doc_about_names WHERE look='' AND at<(SELECT max(at) FROM doc_about_names)"), [(0,)])
        self.person(ANN, 'Ann Marsh')
        self.assertEqual(self.step(), ['Ann Marsh'])
        self.assertEqual(self.kept(), self.full())

    def test_a_document_that_missed_several_changes_is_held_against_all_of_them(self):
        self.start()
        self.person('mia@quist.example', 'Mia Quist')
        self.do("UPDATE doc_about_state SET read_at='2099-01-01' WHERE event_id<>4")
        self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 1)  # only the bread is due: the change is noted
        self.person('rose@garden.example', 'Rose Garden')
        self.assertEqual(self.step(), ['Mia Quist'])
        self.assertEqual(self.kept(), self.full())

    def org(self, domain, name):
        self.do("INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES(?,'org',?,'{}',1,1)", 'org:' + domain, name)

    def test_a_first_name_somebody_has_now(self):
        self.person(ANN, 'Ann Marsh')
        self.notes(('Tuesday', 'Ann Marsh called.\n\nAnn asks Mia.\n\nAnn agrees, Mia not.', ''), ('Bread', 'Flour.', ''))
        self.step()
        self.assertEqual(len(self.kept()), 1)
        self.person('mia@quist.example', 'Mia Quist')  # a meeting of two people now, and her full name is nowhere in it
        self.assertEqual(self.step(), ['Tuesday'])
        self.assertEqual((self.kept(), self.full()), ([], []))

    def test_a_first_name_that_only_began_an_organizations_name(self):
        self.org('mia.example', 'Mia Clinics')
        self.test_a_first_name_somebody_has_now()

    def test_somebody_who_joins_a_project(self):
        self.do("INSERT INTO projects(id,name,created_at) VALUES(1,'Website','2026-12-01')")
        self.do("INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES('project:1','project','Website','{}',1,1)")
        self.person(ANN, 'Ann Marsh')
        self.notes(('Website', 'Ann Marsh sends the pictures.', ''), ('Ann Marsh', 'First call.', ''))
        self.step()
        self.assertNotIn(('project:1', 1), self.kept())
        self.do("INSERT INTO project_people(project_id,node_id,created_at) VALUES(1,?,'2026-12-01')", 'email:' + ANN)
        self.assertEqual(self.step(), ['Website'])
        self.assertIn(('project:1', 1), self.kept())
        self.assertEqual(self.kept(), self.full())

    def test_another_one_of_that_first_name_on_a_project(self):
        self.do("INSERT INTO projects(id,name,created_at) VALUES(1,'Website','2026-12-01')")
        self.do("INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES('project:1','project','Website','{}',1,1)")
        self.person('tom@client.example', 'Tom Baker')
        self.person('tom@quist.example', 'Tom Quist')
        self.do("INSERT INTO project_people(project_id,node_id,created_at) VALUES(1,'email:tom@client.example','2026-12-01')")
        self.notes(('Website', 'Tom Quist sends the pictures.', ''), ('Bread', 'Flour.', ''))
        self.step()
        self.assertNotIn(('project:1', 1), self.kept())
        self.do("UPDATE project_people SET node_id='email:tom@quist.example'")
        self.assertEqual(self.step(), ['Website'])
        self.assertIn(('project:1', 1), self.kept())
        self.assertEqual(self.kept(), self.full())

    def test_somebody_who_works_elsewhere_now(self):
        self.org('harborprint.example', 'Harbor Print')
        self.person('tom@client.example', 'Tom Baker')
        self.person('tom@mail.example', 'Tom Baker')
        self.notes(('Tom Baker', 'Harbor Print has the proofs.', ''), ('Harbor Print', 'Prices.', ''))
        self.step()
        self.assertFalse([r for r in self.kept() if r[0].startswith('email:')])
        self.person('tom@mail.example', 'Tom Baker', 'harborprint.example')
        self.assertEqual(self.step(), ['Tom Baker'])
        self.assertIn(('email:tom@mail.example', 1), self.kept())
        self.assertEqual(self.kept(), self.full())

    def test_one_person_known_by_a_second_address(self):
        self.person(ANN, 'Ann Marsh', 'client.example')
        self.notes(('Ann Marsh', 'First call.', ''), ('Bread', 'Flour.', ''))
        self.step()
        self.person('marsh@client.example', 'Ann Marsh', 'client.example')
        self.assertEqual(self.step(), ['Ann Marsh'])
        self.assertEqual({e for e, _ in self.kept()}, {'email:' + ANN, 'email:marsh@client.example'})
        self.assertEqual(self.kept(), self.full())

    def test_a_name_that_makes_another_one_longer(self):
        self.person(ANN, 'Ann Marsh')
        self.notes(('Ann Marsh Fernhill', 'First call.', ''), ('Bread', 'Flour.', ''))
        self.step()
        self.assertEqual(self.kept(), [])  # "Ann Marsh Fernhill" is someone else
        self.org('fernhill.example', 'Fernhill Clinics')
        self.assertEqual(self.step(), ['Ann Marsh Fernhill'])
        self.assertIn(('email:' + ANN, 1), self.kept())
        self.assertEqual(self.kept(), self.full())

    def test_an_organization_whose_domain_tells_two_people_apart(self):
        self.person('tom@client.example', 'Tom Baker', 'client.example')
        self.person('tom@harborprint.example', 'Tom Baker', 'harborprint.example')
        self.notes(('Tom Baker', 'See harborprint.example for the proofs.', ''), ('Bread', 'Flour.', ''))
        self.step()
        self.assertEqual(self.kept(), [])
        self.org('harborprint.example', 'Harbor Print')
        self.assertEqual(self.step(), ['Tom Baker'])
        self.assertEqual({e for e, _ in self.kept()}, {'email:tom@harborprint.example'})
        self.assertEqual(self.kept(), self.full())

    def test_an_address_that_is_someone_elses_now(self):
        self.do("INSERT INTO projects(id,name,created_at) VALUES(1,'Website','2026-12-01')")
        self.do("INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES('project:1','project','Website','{}',1,1)")
        self.do("INSERT INTO project_people(project_id,node_id,created_at) VALUES(1,?,'2026-12-01')", 'email:' + ANN)
        self.person(ANN, 'Ann Marsh', also=('email:desk@client.example',))
        self.notes(('Website', 'Write to desk@client.example.', ''), ('Bread', 'Flour.', ''))
        self.step()
        self.assertEqual({e for e, _ in self.kept()}, {'project:1'})
        self.person(ANN, 'Ann Marsh')
        self.person('mia@quist.example', 'Mia Quist', also=('email:desk@client.example',))
        self.assertEqual(self.step(), ['Website'])
        self.assertEqual((self.kept(), self.full()), ([], []))

    def test_in_a_process_of_its_own_the_same_and_never_here(self):
        self.start()
        self.person(ANN, 'Mia Quist')
        self.person('jose@client.example', 'Jos\u00e9 Ortega')
        self.notes(*((t, 'Mia Quist called. ' * 3, '') for t in ('Ann Marsh', 'Tom Baker', 'Mia Quist', 'Bread', 'Garden', 'Jos\u00e9 Ortega')))
        with mock.patch.object(doc_about, 'look', side_effect=AssertionError('in the service itself')):
            self.do("UPDATE doc_about_state SET read_at='2020-01-01' WHERE read_at>''")
            self.assertEqual(doc_about.step(self.store, CONFIG, pause=0, look=steps_apart.documents_about), 6)
            self.assertEqual(doc_about.step(self.store, CONFIG, pause=0, look=steps_apart.documents_about), 0)
        self.assertEqual(self.kept(), self.full())
        self.assertGreater(len(self.kept()), 3)

    def test_without_a_free_slot_or_stopped_the_documents_wait(self):
        self.start()
        self.notes(('Ann Marsh', 'Second call.', ''))
        waiting = "SELECT count(*) FROM doc_about_state WHERE read_at=''"
        for stop in (steps_apart.Busy('openclaw', 0), steps_apart.Killed(9)):
            with mock.patch.object(steps_apart, 'run', side_effect=stop), mock.patch.object(doc_about, 'look', side_effect=AssertionError):
                self.assertEqual(doc_about.step(self.store, CONFIG, pause=0, look=steps_apart.documents_about), 0)
            self.assertEqual(self.do(waiting), [(1,)])
        with mock.patch.object(steps_apart, 'run', return_value=None):  # no child can run: here
            self.assertEqual(doc_about.step(self.store, CONFIG, pause=0, look=steps_apart.documents_about), 1)
        self.assertEqual((self.do(waiting), self.kept()), ([(0,)], self.full()))

    def test_without_a_slot_round_after_round_one_waits_for_it_and_the_line_counts(self):
        self.start()
        self.notes(('Ann Marsh', 'Second call.', ''))
        look = lambda: doc_about.step(self.store, CONFIG, pause=0, look=steps_apart.documents_about)
        busy = steps_apart.Busy('openclaw', 0)
        with mock.patch.object(steps_apart, 'run', side_effect=busy), mock.patch.object(steps_apart.time, 'sleep') as slept, \
                self.assertLogs('personal-assistant', 'INFO') as log:
            self.assertEqual([look() for _ in range(steps_apart.PATIENT)], [0] * steps_apart.PATIENT)
            slept.assert_not_called()
        self.assertEqual([line.rsplit('=', 1)[1] for line in log.output], ['1', '2', '3'])
        with mock.patch.object(steps_apart, 'run', side_effect=[busy, busy, None]), mock.patch.object(steps_apart.time, 'sleep') as slept:
            self.assertEqual(look(), 1)
        self.assertEqual(slept.call_args_list.count(mock.call(1)), 2)
        self.assertEqual((steps_apart._missed, self.kept()), ({}, self.full()))

    def test_it_makes_way_for_a_do_it_and_goes_on_later(self):
        self.start()
        self.notes(*((f'Ann Marsh {n}', '', '') for n in range(5)))
        with mock.patch.object(doc_about, 'PART', 2), mock.patch.object(doc_about.apart, 'running', side_effect=[False, False, True]):
            self.assertEqual(doc_about.step(self.store, CONFIG, pause=0), 4)
        self.assertEqual(len(self.step()), 1)
        self.assertEqual(self.kept(), self.full())

    def test_cut_short_while_the_names_are_written(self):
        self.start()
        self.person(ANN, 'Mia Quist')
        connect, left = self.store.connect, [4]

        def cut(*args, **kwargs):
            left[0] -= 1
            if not left[0]:
                raise sqlite3.OperationalError('database is locked')
            return connect(*args, **kwargs)
        self.do("UPDATE doc_about_state SET read_at='2020-01-01'")
        with mock.patch.object(doc_names, 'WRITE', 1), mock.patch.object(self.store, 'connect', cut), self.assertRaises(sqlite3.OperationalError):
            doc_about.step(self.store, CONFIG, pause=0)
        self.assertEqual(self.step(), ['Ann Marsh', 'Mia Quist'])
        self.assertEqual(self.kept(), self.full())

    def test_what_was_read_before_the_names_were_kept_or_by_other_rules_is_read_once_more(self):
        self.start()
        self.do("UPDATE doc_about_state SET names_hash='0f3a99aa01bc2d4e' WHERE event_id=1")
        self.assertEqual(self.step(), ['Ann Marsh'])
        with mock.patch.object(doc_about, 'RULES', '2'):
            self.assertEqual(len(self.step()), 5)

    def test_what_changed_since_is_found_by_index(self):
        plan = ' '.join(r[3] for r in self.do('EXPLAIN QUERY PLAN ' + doc_names.SINCE, 5))
        self.assertIn('SEARCH', plan)

    def test_the_same_as_reading_them_all_over_random_changes(self):
        read = due = 0
        for seed in self.SEEDS:
            rnd = random.Random(seed)
            temp = tempfile.TemporaryDirectory()
            self.addCleanup(temp.cleanup)
            self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)
            name = lambda: f'{rnd.choice(self.FIRST)} {rnd.choice(self.LAST)}'
            mails = [f'p{n}@{rnd.choice(self.ORGS)[1]}' for n in range(14)]
            for title, domain in self.ORGS:
                self.do('INSERT INTO graph_nodes(id,kind,name,info,strength,signals) VALUES(?,?,?,?,1,1)', 'org:' + domain, 'org', title, '{}')
            for title in self.PROJECTS:
                self.do('INSERT INTO projects(name,created_at,org) VALUES(?,?,?)', title, '2026-12-01', rnd.choice([None, *(d for _, d in self.ORGS)]))
                self.do("INSERT INTO graph_nodes(id,kind,name,info,strength,signals) SELECT 'project:'||id,'project',name,'{}',1,1 FROM projects WHERE name=?", title)
            for m in mails[:7]:
                self.person(m, name(), rnd.choice([None, m.split('@')[1]]))

            def words():
                pool = [name(), name().split()[0], rnd.choice(self.ORGS)[0], rnd.choice(self.ORGS)[0].split()[0], rnd.choice(self.ORGS)[1], rnd.choice(mails),
                        rnd.choice(self.PROJECTS), 'the website', 'Grace', 'bread and water', 'calls back.']
                return ' '.join(rnd.choice(pool) for _ in range(rnd.randint(1, 5)))
            self.notes(*((words(), '\n\n'.join(words() for _ in range(rnd.randint(0, 5))), rnd.choice(('', words()))) for _ in range(60)))
            self.step()
            self.assertEqual(self.kept(), self.full(), seed)

            def merge():
                a, b = rnd.sample(mails, 2)
                self.do('DELETE FROM graph_nodes WHERE id=?', 'email:' + b)
                self.person(a, name(), also=('email:' + b,))

            def team():
                if rnd.random() < .5:
                    self.do('DELETE FROM project_people WHERE rowid=(SELECT min(rowid) FROM project_people)')
                else:
                    self.do("INSERT OR REPLACE INTO project_people(project_id,node_id,created_at) SELECT id,?,'2026-12-01' FROM projects WHERE name=?", 'email:' + rnd.choice(mails), rnd.choice(self.PROJECTS))
            changes = (lambda: self.person(m := rnd.choice(mails), name(), rnd.choice([None, m.split('@')[1]])), merge, team,
                       lambda: self.do('DELETE FROM graph_nodes WHERE id=?', 'email:' + rnd.choice(mails)),
                       lambda: self.do("UPDATE graph_nodes SET name=? WHERE id=?", rnd.choice(self.ORGS)[0], 'org:' + rnd.choice(self.ORGS)[1]),
                       lambda: self.do('UPDATE projects SET org=? WHERE name=?', rnd.choice([None, *(d for _, d in self.ORGS)]), rnd.choice(self.PROJECTS)),
                       lambda: self.do("UPDATE graph_nodes SET name=? WHERE id='project:'||(SELECT id FROM projects WHERE name=?)", rnd.choice(self.PROJECTS), rnd.choice(self.PROJECTS)))
            changes += (lambda: self.do('DELETE FROM graph_nodes WHERE id=?', 'org:' + rnd.choice(self.ORGS)[1]),
                        lambda: self.do("INSERT OR REPLACE INTO graph_nodes(id,kind,name,info,strength,signals) VALUES(?,'org',?,'{}',1,1)", 'org:' + (o := rnd.choice(self.ORGS))[1], o[0]))
            for turn in range(15):
                rnd.choice(changes)()
                if rnd.random() < .3:
                    continue  # two changes before the next look
                read, due = read + len(self.step()), due + 60
                self.assertEqual(self.kept(), self.full(), (seed, turn))
        self.assertLess(read, due * .8)  # and it did leave many alone, in documents made of little but names


if __name__ == '__main__':
    unittest.main()
