"""A kept document that names no project, on the one it is close to by meaning (machine/graph/doc_meaning.py, `docs_by_meaning`):
with why, off for good in one press, never over what the owner or a name says. Made-up people, notes and vectors; how often it
is right is measured apart (evals/doc-about)."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine import steps_apart
from machine.graph import core as graph, doc_about, doc_links, doc_meaning
from machine.projects import split
from machine.search import embeddings

NOW = dt.datetime.now(dt.timezone.utc)
STAMP = NOW.isoformat()
WMAIL = {'id': 'wmail', 'service': 'gmail', 'boundary': 'work:acme', 'email': 'sam@acme.example'}
WNOTES = {'id': 'wnotes', 'service': 'notion', 'boundary': 'work:acme'}
VAULT = {'id': 'vault', 'service': 'obsidian', 'boundary': 'personal:home'}
MEANING = {'url': 'http://127.0.0.1:1', 'model': 'made-up', 'dims': 4}
CONFIG = {'accounts': [WMAIL, WNOTES, VAULT], 'owner_name': 'Sam Example', 'docs_by_meaning': True, 'embeddings': MEANING}
KITCHEN, WEBSITE = (1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0)
TEXT = 'Ann measures the wall again on Saturday.\n\nThe oak sample looked warmer. Cabinets take six weeks.'
PEOPLE = {'ann': 'Ann Marsh', 'bo': 'Bo Lund'}


class ByMeaning(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store, self.n = machine_main.Store(Path(folder.name) / 'events.sqlite'), 0
        self.addCleanup(mock.patch.stopall)
        mock.patch.object(doc_meaning, 'quiet', return_value=False).start()
        self.messages = {}
        for who, project, vector in (('ann', 'Kitchen', KITCHEN), ('bo', 'Website', WEBSITE)):
            self.messages[project] = [self.mail(who, vector) for _ in range(4)]
            with self.store.connect() as db:
                graph.label(db, self.messages[project], project, 'owner', STAMP)
        with self.store.connect() as db:
            db.commit()
            graph.build(db, CONFIG, STAMP)
            self.kitchen, self.website = (f"project:{db.execute('SELECT id FROM projects WHERE name=?', (n,)).fetchone()[0]}" for n in ('Kitchen', 'Website'))

    def put(self, row, vector):
        self.store.commit_page(row['account_id'], {}, [row], record_sync=False)
        with self.store.connect() as db:
            r = db.execute('SELECT id,version FROM events WHERE account_id=? AND source_id=?', (row['account_id'], row['source_id'])).fetchone()
            if vector:
                embeddings.ensure(db)
                embeddings.save(db, MEANING, [dict(r)], [list(vector)])
            return r['id']

    def mail(self, who, vector):
        self.n += 1
        return self.put({'account_id': 'wmail', 'source_id': f'm{self.n}', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(days=self.n)).isoformat(),
                         'title': 'Hello', 'body': 'Hi', 'deleted': False,
                         'metadata': {'from': f'{PEOPLE[who]} <{who}@client.example>', 'to': 'sam@acme.example', 'cc': '', 'labels': ['INBOX'], 'message-id': f'<{self.n}@x>',
                                      'thread_id': f't{self.n}'}}, vector)

    def note(self, title='Saturday', body=TEXT, vector=KITCHEN, account='wnotes', kind='notion.page', key='a' * 32, **meta):
        return self.put({'account_id': account, 'source_id': key, 'kind': kind, 'occurred_at': STAMP, 'title': title, 'body': body, 'deleted': False, 'reviewed': True, 'metadata': meta}, vector)

    def step(self, config=CONFIG, look=doc_meaning.look_here, again=doc_meaning.again_here):
        doc_about.step(self.store, config, pause=0)
        return doc_meaning.step(self.store, config, look=look, again=again)

    def on(self, node, config=CONFIG):
        with self.store.connect() as db:
            return {d['id']: d.get('why') for d in doc_links.for_record(db, node, config)}

    def test_a_document_close_to_its_messages_with_why(self):
        note = self.note()
        self.assertEqual(self.on(self.kitchen), {})
        self.assertEqual(self.step(), 1)
        self.assertEqual(self.on(self.kitchen), {note: {'near': 3, 'names': ['Ann Marsh']}})
        self.assertEqual(self.on(self.website), {})
        self.assertEqual(self.step(), 0)  # only new and changed ones
        self.assertEqual(self.on(self.kitchen, {**CONFIG, 'docs_by_meaning': False}), {})

    def test_the_same_from_a_process_of_its_own(self):
        note = self.note()
        self.assertEqual(self.step(look=steps_apart.documents_meaning), 1)
        with self.store.connect() as db:
            db.execute('UPDATE doc_meaning_projects SET upto=9999')
        self.assertEqual(self.step(again=steps_apart.documents_again), 1)
        self.assertEqual(list(self.on(self.kitchen)), [note])

    def test_off_and_without_search_by_meaning_nothing_is_looked_at(self):
        self.note()
        for config in ({**CONFIG, 'docs_by_meaning': False}, {**CONFIG, 'embeddings': {}}, {k: v for k, v in CONFIG.items() if k != 'docs_by_meaning'}):
            self.assertEqual(self.step(config), 0)

    def test_nobody_named_between_two_and_far_away_are_left_out(self):
        for n, (body, vector) in enumerate(((TEXT.replace('Ann', 'She'), KITCHEN), (TEXT, (0.71, 0.70, 0.0, 0.0)), (TEXT, (0.4, 0.0, 0.0, 0.9165)))):
            self.note(body=body, vector=vector, key=f'{n:032x}')
        self.assertEqual(self.step(), 3)
        self.assertEqual(self.on(self.kitchen), {})

    def test_what_a_name_or_the_owner_says_goes_first(self):
        named, title, labeled = self.note(folder='Projects/Website', key='b' * 32), self.note('Ann Marsh', key='c' * 32), self.note(key='d' * 32)
        with self.store.connect() as db:
            graph.label(db, [labeled], 'Website', 'owner', STAMP)
        self.step()
        self.assertEqual(self.on(self.kitchen), {})
        self.assertIsNone(self.on(self.website)[named])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM doc_meaning WHERE event_id IN (?,?,?)', (named, title, labeled)).fetchone()[0], 0)

    def near(self, **cosines):
        return {k: v / 100 for k, v in cosines.items()}

    def test_what_decides(self):
        said = lambda near, teams, given=(), whose='', beside=(): doc_meaning.decide(self.near(**near), {**dict.fromkeys(near, set()), **teams}, set(given), whose, dict.fromkeys(beside, 1))  # noqa: E731
        ann, two = {'a': {'ann'}}, {'a': {'ann', 'bo'}}
        self.assertEqual(said({'a': 43, 'b': 30}, ann, ['ann']), ('a', False))
        self.assertIsNone(said({'a': 43, 'b': 41}, ann, ['ann']))           # another is as near
        self.assertEqual(said({'a': 38, 'b': 45}, two, ['ann', 'bo']), ('a', False))  # two of its people, nobody else
        self.assertIsNone(said({'a': 38, 'b': 45}, two, ['ann', 'bo', 'cy']))
        self.assertIsNone(said({'a': 36, 'b': 30}, two, ['ann', 'bo']))
        self.assertIsNone(said({'a': 38, 'b': 36}, {**two, 'b': {'ann', 'bo'}}, ['ann', 'bo']))  # the same people, two projects
        self.assertEqual(said({'a': 38, 'b': 37}, {}, beside=['a']), ('a', True))
        self.assertIsNone(said({'a': 38, 'b': 39}, {}, beside=['a']))
        self.assertIsNone(said({'a': 36, 'b': 30}, {}, beside=['a']))
        self.assertIsNone(said({'a': 38, 'b': 37}, {}, beside=['a', 'b']))
        self.assertIsNone(said({'a': 45, 'b': 30}, ann, ['ann', 'cy']))     # somebody from elsewhere: a meeting on many things
        self.assertEqual(said({'a': 49, 'b': 30}, ann, ['ann', 'cy']), ('a', False))
        self.assertIsNone(said({'a': 45, 'b': 30}, ann, ['ann'], 'only'))   # a note about the one person it names
        self.assertEqual(said({'a': 49, 'b': 30}, ann, ['ann'], 'only'), ('a', False))
        self.assertIsNone(said({'a': 60, 'b': 30}, ann, ['ann'], 'title'))
        self.assertIsNone(said({'b': 38}, {**two, 'b': set()}, ['ann', 'bo']))  # their project wasn't busy then

    def test_a_large_project_is_no_nearer_for_its_size(self):
        few = [.40, .38, .36, .30, .20]
        self.assertAlmostEqual(doc_meaning.closest(few), .38)
        self.assertLess(doc_meaning.closest([*few[:3], *[.2] * 297]), .3)
        self.assertAlmostEqual(doc_meaning.closest(few * 60), .40)

    def test_a_note_beside_one_that_is_on_it(self):
        far = (0.38, 0.0, 0.0, 0.925)
        sure = self.note('Kitchen', 'What we want.', folder='Home/Work', key='b' * 32)
        with self.store.connect() as db:
            graph.label(db, [sure], 'Kitchen', 'owner', STAMP)
        near = self.note('Measures', 'Wall 2.40, door 0.90.', far, folder='Home/Work', key='c' * 32)
        other = self.note('Playlist', 'Something without words.', (0.1, 0.0, 0.0, 0.995), folder='Home/Work', key='d' * 32)
        self.step()
        why = {'near': 3, 'names': [], 'beside': 'Kitchen', 'by': 'folder'}
        found = self.on(self.kitchen)
        self.assertEqual(found[near], why)
        self.assertNotIn(other, found)
        with self.store.connect() as db:  # the one beside it goes for good: so does this one, to be looked at again
            db.execute("DELETE FROM events WHERE title='Kitchen'")
        self.assertEqual(self.on(self.kitchen), {})
        self.assertEqual(self.step(), 1)

    def test_linked_and_numbered_notes_are_beside_each_other(self):
        row = lambda title, text: {'account_id': 'a', 'title': title, 'body': text, 'metadata': '{}'}  # noqa: E731
        self.assertEqual(doc_meaning.common(row('Budget', 'See [[Plans/Japan trip|the trip]].'), row('Japan trip', '')), 'link')
        self.assertEqual(doc_meaning.common(row('Japan trip', ''), row('Budget', '[[Japan trip]]')), 'link')
        self.assertEqual(doc_meaning.common(row('Shop log 2', ''), row('Shop log 11', '')), 'title')
        self.assertEqual(doc_meaning.common(row('2026-03-11', ''), row('2026-04-02', '')), '')  # daily notes
        self.assertEqual(doc_meaning.common(row('Budget', ''), row('Food', '')), '')

    def grows(self, project, who, vector, n):
        ids = [self.mail(who, vector) for _ in range(n)]
        with self.store.connect() as db:
            graph.label(db, ids, project, 'owner', STAMP)
        with self.store.connect() as db:
            graph.build(db, CONFIG, STAMP)

    def waiting(self):
        with self.store.connect() as db:
            settings = embeddings.settings(CONFIG)
            return {r[0] for r in db.execute(doc_meaning.WAITING, {'model': settings['model'], 'dims': 4, 'mark': doc_meaning.mark_of(settings), 'limit': 99})}

    def test_a_new_project_gets_the_older_documents_that_are_near(self):
        garden = (0.0, 0.0, 1.0, 0.0)
        near, far = self.note(vector=garden), self.note('Bread', 'Flour, water and salt.', KITCHEN, key='e' * 32)
        self.step()
        self.assertEqual(self.step(), 0)  # nothing grew: nothing is compared
        self.grows('Garden', 'ann', garden, 4)
        with self.store.connect() as db:
            node = f"project:{db.execute("SELECT id FROM projects WHERE name='Garden'").fetchone()[0]}"
        self.assertEqual(self.step(look=lambda *a: self.fail('not looked at yet')), 1)
        self.assertEqual(self.waiting(), {near})  # the far one stays as it was read
        self.assertEqual(self.step(), 1)
        self.assertEqual(list(self.on(node)), [near])
        self.assertEqual(self.step(), 0)
        self.assertTrue(far)

    def test_a_project_that_grew_a_little_waits_until_it_is_a_quarter(self):
        for _ in range(4):
            self.grows('Kitchen', 'ann', KITCHEN, 3)
        note = self.note()
        self.step()
        self.grows('Kitchen', 'ann', KITCHEN, 1)
        self.assertEqual((self.step(), self.waiting()), (0, set()))
        self.grows('Kitchen', 'ann', KITCHEN, 4)
        self.assertEqual((self.step(), self.waiting()), (1, {note}))

    def test_a_project_that_goes_on_takes_only_the_days_that_are_new(self):
        day = lambda n: (NOW - dt.timedelta(days=n)).date().isoformat()  # noqa: E731
        self.note()
        self.step()
        with self.store.connect() as db:
            db.execute('UPDATE doc_meaning_projects SET last=?,messages=3+messages WHERE node_id=?', (day(40), self.kitchen))
            self.assertEqual([(g[0], g[1], g[4]) for g in doc_meaning.grown(db)], [(self.kitchen, 7, day(40 - doc_meaning.MARGIN))])
            db.execute('UPDATE doc_meaning_projects SET last=? WHERE node_id=?', (day(3), self.kitchen))
            self.assertEqual(doc_meaning.grown(db), [])

    def test_many_documents_are_compared_a_round_at_a_time(self):
        notes = [self.note(key=f'{n:032x}') for n in range(3)]
        self.step()
        with self.store.connect() as db:
            db.execute('UPDATE doc_meaning_projects SET upto=9999 WHERE node_id=?', (self.kitchen,))
            node, found, upto = doc_meaning.again(db, CONFIG, 2)
            self.assertEqual((node, found, upto), (self.kitchen, notes[1:], notes[1]))
            db.execute('UPDATE doc_meaning_projects SET upto=? WHERE node_id=?', (upto, node))
            self.assertEqual(doc_meaning.again(db, CONFIG, 2), (self.kitchen, notes[:1], None))

    def test_only_a_project_that_was_busy_then(self):
        with self.store.connect() as db:
            projects = doc_meaning.Projects(db, embeddings.settings(CONFIG), {})
            self.assertTrue(projects.busy(self.kitchen, STAMP[:10]))
            self.assertFalse(projects.busy(self.kitchen, (NOW - dt.timedelta(days=60)).date().isoformat()))

    def test_never_across_work_and_personal(self):
        self.note(account='vault', kind='obsidian.note', key='note')
        self.assertEqual(self.step(), 1)
        self.assertEqual(self.on(self.kitchen), {})

    def counts(self):
        with self.store.connect() as db:
            return doc_meaning.counts(db, CONFIG)

    def test_a_personal_note_goes_on_a_personal_project(self):
        config = {**CONFIG, 'accounts': [{**WMAIL, 'boundary': 'personal:home'}, WNOTES, VAULT]}
        note = self.note(account='vault', kind='obsidian.note')
        self.assertEqual((self.step(config), list(self.on(self.kitchen, config))), (1, [note]))

    def test_why_not_is_counted_in_numbers_only(self):
        shared = [self.note(), self.note(body='A walk by the sea.', key='b' * 32), self.note(vector=(0.4, 0.3, 0.0, 0.866), key='c' * 32), self.note(folder='Projects/Website', key='d' * 32)]
        own = self.note(account='vault', kind='obsidian.note', key='e' * 32)
        doc_about.step(self.store, CONFIG, pause=0)
        self.assertEqual(self.counts()['waiting'], {'notion.page': 4, 'obsidian.note': 1})
        with self.assertLogs('personal-assistant', 'INFO') as said:
            self.assertEqual(self.step(), 5)
        self.assertEqual([m for m in said.output if 'by meaning' in m][0].split(':', 2)[2], 'documents by meaning looked=5 near=1 about=1 nobody=1 far=1 side=1 nearest=1.0')
        found = self.counts()
        self.assertEqual((found['looked'], found['waiting'], found['projects']), (5, {}, {'work': 2}))
        self.assertEqual([{k: v for k, v in d.items() if k != 'nearest'} for d in found['documents']], [
            {'kind': 'notion.page', 'side': 'work', 'looked': 4, 'became': {'near': 1, 'about': 1, 'nobody': 1, 'far': 1}},
            {'kind': 'obsidian.note', 'side': 'personal', 'looked': 1, 'became': {'side': 1}}])
        with self.store.connect() as db:
            db.execute('UPDATE doc_meaning_state SET why=NULL')  # looked at before this was kept: once more
        self.assertEqual((self.waiting(), self.step(), self.waiting()), ({*shared, own}, 5, set()))

    def test_shared_documents_come_before_the_owners_own_notes(self):
        page = self.note()
        self.note(account='vault', kind='obsidian.note', key='e' * 32)  # newer
        doc_about.step(self.store, CONFIG, pause=0)
        self.assertEqual(doc_meaning.step(self.store, CONFIG, 1), 1)
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute('SELECT event_id FROM doc_meaning_state')], [page])

    def test_a_personal_note_on_a_work_project_shows_in_the_counts(self):
        note = self.note(account='vault', kind='obsidian.note', key='e' * 32)
        with self.store.connect() as db:
            graph.label(db, [note], 'Kitchen', 'owner', STAMP)
        with self.store.connect() as db:
            graph.build(db, CONFIG, STAMP)
        self.note()
        self.step()
        self.assertEqual(self.counts()['projects'], {'both, by a document alone': 1, 'work': 1})
        self.assertEqual({d['kind']: d['became'].get('sides') for d in self.counts()['documents']}, {'notion.page': 1, 'obsidian.note': None})

    def test_taken_off_for_good(self):
        note = self.note()
        self.step()
        with self.store.connect() as db:
            doc_meaning.take_off(db, self.kitchen, note, STAMP)
        self.assertEqual(self.on(self.kitchen), {})
        self.note(body=TEXT + ' Ann agrees.')  # a new version
        self.assertEqual(self.step(), 1)
        self.assertEqual(self.on(self.kitchen), {})
        with self.store.connect() as db:
            doc_meaning.take_off(db, self.kitchen, note, STAMP, back=True)
            db.execute('DELETE FROM doc_meaning_state')
        self.step()
        self.assertEqual(list(self.on(self.kitchen)), [note])
        with self.store.connect() as db, self.assertRaises(ValueError):
            doc_meaning.take_off(db, self.website, note, STAMP)

    def test_taken_off_in_a_split_it_does_not_come_back_until_undo(self):
        note = self.note()
        with self.store.connect() as db:
            graph.label(db, [note], 'Kitchen', 'owner', STAMP)
        with self.store.connect() as db:
            _, found = split.items(db, self.kitchen)
            key = next(k for k, item in found.items() if note in item.get('events', ()))
            other = next(k for k, item in found.items() if item['kind'] == 'thread' and k != key)
            db.commit()
            db.execute('BEGIN IMMEDIATE')
            done = split.apply(db, self.kitchen, [{'name': 'Tiles', 'items': [other]}], [key], STAMP, None, CONFIG)
        self.step()
        self.assertEqual(self.on(self.kitchen), {})
        self.assertEqual(self.store_count('doc_off'), 1)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            split.undo(db, done['split_id'], STAMP, CONFIG)
        self.assertEqual(self.store_count('doc_off'), 0)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM event_projects WHERE event_id=?', (note,)).fetchone()[0], 1)  # the owner's own label again

    def test_undo_right_after_shows_it_again(self):
        note = self.note()
        self.step()
        with self.store.connect() as db:
            doc_meaning.take_off(db, self.kitchen, note, STAMP)
            doc_meaning.take_off(db, self.kitchen, note, STAMP, back=True)
        self.assertEqual(list(self.on(self.kitchen)), [note])

    def test_it_goes_with_its_document_its_messages_and_its_project(self):
        note = self.note()
        self.step()
        with self.store.connect() as db:  # its messages leave the project: gone from the page, and looked at again
            db.execute('DELETE FROM graph_events WHERE node_id=?', (self.kitchen,))
        self.assertEqual(self.on(self.kitchen), {})
        self.assertEqual(self.step(), 1)
        rows = lambda table: self.store_count(table)  # noqa: E731
        self.assertEqual(rows('doc_meaning'), 0)
        with self.store.connect() as db:
            db.execute('INSERT INTO doc_meaning(node_id,event_id,messages) VALUES(?,?,?)', (self.kitchen, note, json.dumps(self.messages['Kitchen'][:3])))
            db.execute('INSERT INTO doc_off VALUES(?,?,?)', (self.kitchen, note, STAMP))
            graph.delete_project(db, self.kitchen)
        self.assertEqual([rows(t) for t in ('doc_meaning', 'doc_meaning_state', 'doc_off')], [0, 0, 0])
        self.step()
        with self.store.connect() as db:
            db.execute('INSERT INTO doc_off VALUES(?,?,?)', (self.website, note, STAMP))
            db.execute('DELETE FROM events WHERE id=?', (note,))
        self.assertEqual([rows(t) for t in ('doc_meaning', 'doc_meaning_state', 'doc_off')], [0, 0, 0])

    def store_count(self, table):
        with self.store.connect() as db:
            return {'doc_meaning': db.execute('SELECT count(*) FROM doc_meaning'), 'doc_meaning_state': db.execute('SELECT count(*) FROM doc_meaning_state'),
                    'doc_off': db.execute('SELECT count(*) FROM doc_off')}[table].fetchone()[0]

    def test_the_night_is_left_alone(self):
        mock.patch.stopall()
        at = lambda text: dt.datetime.fromisoformat(f'2026-12-27T{text}:00+01:00')  # noqa: E731
        config = {'timezone': 'Europe/Brussels'}
        self.assertEqual([doc_meaning.quiet(config, at(t)) for t in ('01:29', '01:30', '03:29', '03:30')], [False, True, True, False])


if __name__ == '__main__':
    unittest.main()
