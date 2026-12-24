"""Documents where they matter (machine/graph/doc_links.py, machine/sources/doc_pages.py `people`, graph.touches): a kept document is on the people
who own it and edited it last, so on their organization too; on a project whose message links it, or whose name is its
title; listed on those records' dashboard pages, on the record's side only; and read first by a to-do about them, in
the to-do's area only. Never across Work and Personal, never in an agent's record read. Made-up people and documents."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from machine.graph import doc_links
from machine.sources import doc_pages
from machine.graph import core as graph
import machine.main as machine_main

NOW = dt.datetime(2026, 12, 10, 12, tzinfo=dt.timezone.utc)
FILE_W, FILE_T, FILE_H, FILE_OLD, FILE_LATE = 'W' * 30, 'T' * 30, 'H' * 30, 'O' * 30, 'L' * 30
ANN = 'ann@client.example'
WMAIL = {'id': 'wmail', 'service': 'gmail', 'boundary': 'work:acme', 'email': 'sam@acme.example'}
HMAIL = {'id': 'hmail', 'service': 'gmail', 'boundary': 'personal:home', 'email': 'sam@home.example'}
WDOCS = {'id': 'wdocs', 'service': 'docs', 'boundary': 'work:acme', 'email': 'sam@acme.example'}
HDOCS = {'id': 'hdocs', 'service': 'docs', 'boundary': 'personal:home', 'email': 'sam@home.example'}
CONFIG = {'accounts': [WMAIL, HMAIL, WDOCS, HDOCS], 'owner_name': 'Sam Example'}


def at(days):
    return (NOW - dt.timedelta(days=days)).isoformat()


def mail(n, account, sender, title, body, days=1):
    return {'account_id': account, 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': at(days), 'title': title, 'body': body,
            'deleted': False, 'metadata': {'from': sender, 'to': 'sam@acme.example', 'cc': '', 'labels': ['INBOX'],
                                           'message-id': f'<m{n}@x>', 'thread_id': f't{n}'}}


def doc(account, file_id, title, days=2, people=()):
    link = f'https://docs.google.com/document/d/{file_id}/edit'
    return doc_pages.page(account, 'google', file_id, title, at(days), 'Some text.', link, True, people)


def link_to(file_id):
    return f'https://docs.google.com/document/d/{file_id}/edit'


class PeopleOnADocument(unittest.TestCase):
    def test_google_gives_its_owner_and_last_editor_never_the_owner_themself(self):
        info = {'owners': [{'emailAddress': 'Ann@Client.example', 'displayName': 'Ann Example'}, {'emailAddress': 'x@y.example'}],
                'lastModifyingUser': {'emailAddress': 'sam@acme.example', 'displayName': 'Sam', 'me': True}}
        self.assertEqual(doc_pages.google_people(info), [{'email': ANN, 'name': 'Ann Example', 'role': 'owner'}])
        info['lastModifyingUser'] = {'emailAddress': ANN, 'displayName': 'Ann Example'}
        self.assertEqual(len(doc_pages.google_people(info)), 1)  # each address once
        self.assertEqual(doc_pages.google_people({'owners': [{'displayName': 'No address'}]}), [])

    def test_word_gives_its_last_editor(self):
        item = {'lastModifiedBy': {'user': {'email': 'lee@partner.example', 'displayName': 'Lee Park'}}}
        self.assertEqual(doc_pages.microsoft_people(item), [{'email': 'lee@partner.example', 'name': 'Lee Park', 'role': 'editor'}])
        self.assertEqual(doc_pages.microsoft_people({'lastModifiedBy': {'user': {'displayName': 'Only a name'}}}), [])

    def test_a_document_touches_its_people_as_seen_never_the_owner(self):
        owner = graph.Owner({'accounts': [WDOCS]})
        people = [{'email': ANN, 'name': 'Ann Example', 'role': 'owner'}, {'email': 'sam@acme.example', 'name': 'Sam', 'role': 'editor'}]
        touches = graph.touches('docs.page', {'people': people}, owner, set())
        self.assertEqual(touches, [('email:' + ANN, 'Ann Example', 0.1, 'seen')])
        self.assertEqual(graph.touches('docs.page', {}, owner, set()), [])


class Base(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite', protect=True)
        ann = [{'email': ANN, 'name': 'Ann Example', 'role': 'editor'}]
        self.store.commit_page('wmail', {}, [
            mail(1, 'wmail', f'Ann Example <{ANN}>', 'Pilot plan', f'Here is the plan: {link_to(FILE_W)}'),
            mail(2, 'wmail', f'Ann Example <{ANN}>', 'Pilot dates', 'Can we start in March?'),
            mail(3, 'wmail', f'Ann Example <{ANN}>', 'Old deal', 'Thanks again.', days=40)])
        self.store.commit_page('hmail', {}, [mail(4, 'hmail', 'Kim Lane <kim@home.example>', 'Pilot', f'Our notes {link_to(FILE_H)}')])
        self.store.commit_page('wdocs', {}, [doc(WDOCS, FILE_W, 'Pilot plan', people=ann), doc(WDOCS, FILE_T, ' pilot ', days=3),
                                             doc(WDOCS, FILE_OLD, 'Old deal', days=4)])
        self.store.commit_page('hdocs', {}, [doc(HDOCS, FILE_H, 'Pilot', days=1, people=ann)])
        with self.store.connect() as db:
            self.pilot = graph.label(db, [self.id(db, 'm1'), self.id(db, 'm2')], 'Pilot', 'review', NOW.isoformat())
            self.old = graph.label(db, [self.id(db, 'm3')], 'Old deal', 'review', NOW.isoformat())
            db.execute('UPDATE projects SET closed_at=? WHERE id=?', (NOW.isoformat(), self.old))
            self.personal = graph.label(db, [self.id(db, 'm4')], 'Home move', 'review', NOW.isoformat())
        self.build()
        self.step()

    @staticmethod
    def id(db, source_id):
        return db.execute('SELECT id FROM events WHERE source_id=?', (source_id,)).fetchone()[0]

    def doc_id(self, file_id):
        with self.store.connect() as db:
            return self.id(db, 'page:' + file_id)

    def step(self):
        found = doc_links.step(self.store, CONFIG, NOW.isoformat())
        self.build()
        return found

    def build(self):
        with self.store.connect() as db:
            graph.build(db, CONFIG, NOW.isoformat())

    def links(self):
        with self.store.connect() as db:
            return {(r[0], r[1], r[2]) for r in db.execute(
                f"SELECT event_id,project_id,source FROM event_projects WHERE source IN ('{doc_links.DOC_LINK}','{doc_links.DOC_TITLE}')")}

    def listed(self, node):
        with self.store.connect() as db:
            return [d['title'] or 'In: ' + d['in'] for d in doc_links.for_record(db, node, CONFIG)]


class DocLinks(Base):

    def test_a_doc_linked_in_a_projects_message_or_named_like_it_goes_on_it_on_its_side_only(self):
        self.assertEqual(self.links(), {(self.doc_id(FILE_W), self.pilot, doc_links.DOC_LINK), (self.doc_id(FILE_T), self.pilot, doc_links.DOC_TITLE),
                                        (self.doc_id(FILE_H), self.personal, doc_links.DOC_LINK)})
        # the Personal "Pilot" doc is named like the Work project: not on it; a closed project takes no doc
        self.assertEqual(self.listed(f'project:{self.pilot}'), ['Pilot plan', 'pilot'])
        self.assertEqual(self.step()['linked'], 0)  # once

    def test_a_link_sent_before_its_doc_came_in_counts_once_it_does(self):
        self.store.commit_page('wmail', {}, [mail(5, 'wmail', f'Ann Example <{ANN}>', 'Pilot budget', f'Budget: {link_to(FILE_LATE)}')])
        with self.store.connect() as db:
            graph.label(db, [self.id(db, 'm5')], 'Pilot', 'review', NOW.isoformat())
        self.step()
        self.store.commit_page('wdocs', {}, [doc(WDOCS, FILE_LATE, 'Budget')])
        self.step()
        self.assertIn((self.doc_id(FILE_LATE), self.pilot, doc_links.DOC_LINK), self.links())

    def test_a_personal_message_linking_a_work_doc_never_puts_it_on_a_personal_project(self):
        self.store.commit_page('hmail', {}, [mail(6, 'hmail', 'Kim Lane <kim@home.example>', 'Move', f'See {link_to(FILE_W)}')])
        with self.store.connect() as db:
            graph.label(db, [self.id(db, 'm6')], 'Home move', 'review', NOW.isoformat())
        self.step()
        self.assertNotIn((self.doc_id(FILE_W), self.personal, doc_links.DOC_LINK), self.links())
        self.assertEqual(self.listed(f'project:{self.personal}'), ['In: Move', 'Pilot'])  # by its own mail, without the Work document's name

    def test_a_doc_leaves_a_project_with_the_last_message_that_linked_it(self):
        before = self.links()
        linked = {link for link in before if link[2] == doc_links.DOC_LINK}
        self.assertTrue(linked)
        with self.store.connect() as db:
            events = [r[0] for r in db.execute("SELECT DISTINCT m.event_id FROM doc_mentions m JOIN events e ON e.id=m.event_id WHERE m.file_id<>''")]
            db.executemany('UPDATE events SET deleted=1 WHERE id=?', [(i,) for i in events])
        self.step()
        self.assertEqual(self.links(), before - linked)  # one named like the project stays

    def test_a_person_and_their_organization_list_their_docs_on_their_side_only(self):
        with self.store.connect() as db:
            info = json.loads(graph.resolve(db, 'email:' + ANN)['info'])
            org = db.execute("SELECT b FROM graph_links WHERE a=? AND kind='member'", ('email:' + ANN,)).fetchone()
        self.assertEqual(info.get('side'), 'work')
        self.assertEqual(self.listed('email:' + ANN), ['Pilot plan'])  # her Personal doc stays off her Work page
        self.assertEqual(self.listed(org[0]), ['Pilot plan'])

    def test_an_agents_record_read_never_lists_a_doc(self):
        with self.store.connect() as db:
            found = graph.detail(db, 'email:' + ANN, events=50)
            project = graph.detail(db, f'project:{self.pilot}', events=50)
        docs = {self.doc_id(f) for f in (FILE_W, FILE_T, FILE_H)}
        self.assertFalse(docs & set(found['event_ids']))
        self.assertFalse(docs & set(project['event_ids']))

    def test_a_deleted_doc_leaves_every_list(self):
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.doc_id(FILE_W),))
        self.assertEqual(self.listed(f'project:{self.pilot}'), ['pilot'])


class DocsInPreparation(Base):
    """A to-do reads the docs on its people and project first, through the same area check as every note."""

    def setUp(self):
        super().setUp()
        self.app = object.__new__(machine_main.App)
        self.app.config, self.app.store = CONFIG, self.store
        with self.store.connect() as db:
            for sid, accounts, events, project in (('work1', ['wmail'], [self.id(db, 'm2')], None),
                                                   ('home1', ['hmail'], [self.id(db, 'm4')], None),
                                                   ('work2', ['wmail'], [], 'Pilot')):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,project,created_at) VALUES(?,?,?,?,?,?,?,?)",
                           (sid, sid, 'Book the venue', '', json.dumps(events), json.dumps(accounts), project, NOW.isoformat()))

    def notes(self, todo):
        from machine.app import recall
        return recall.recall(self.app, 'preparation', {'todo': todo}).text('notes')

    def test_a_work_to_do_reads_the_docs_on_its_people_and_project_and_never_a_personal_one(self):
        with self.store.connect() as db:
            self.assertIn(self.doc_id(FILE_W), doc_links.todo_docs(db, 'work1'))
            self.assertIn(self.doc_id(FILE_H), doc_links.todo_docs(db, 'work1'))  # on Ann too: the area check drops it
            self.assertEqual(set(doc_links.todo_docs(db, 'work2')), {self.doc_id(FILE_W), self.doc_id(FILE_T)})
        text = self.notes('work1')
        self.assertIn('on its people or project', text)
        self.assertIn('Pilot plan', text)
        self.assertNotIn(f'note {self.doc_id(FILE_H)} ', text)
        self.assertNotIn(f'note {self.doc_id(FILE_W)} ', self.notes('home1'))


if __name__ == '__main__':
    unittest.main()
