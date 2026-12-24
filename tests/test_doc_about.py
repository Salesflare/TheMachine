"""Which records a kept document or note is about (machine/graph/about_rules.py, machine/graph/doc_about.py): by its own
words, on the record's side only, kept current in small steps and gone with its document. Made-up people and notes; how
often it is right is measured apart (evals/doc-about)."""
import datetime as dt
import sqlite3
import tempfile
import unittest
from unittest import mock
from pathlib import Path

import machine.main as machine_main
from machine import kinds, stamps
from machine.graph import about_rules, core as graph, doc_about, doc_links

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


if __name__ == '__main__':
    unittest.main()
