"""A page opens at once with its numbers as they were last drawn (machine/knowledge/page_drawn.py, living_pages.first): nothing on it is gone or hidden since, nothing is read
or written for it, and neither opening nor reading it again waits for somebody who writes. A real sealed store; all data is made up."""
import datetime as dt
import json
import sqlite3
import unittest
from unittest import mock

from machine import forgotten_people
from machine.app import page_own
from machine.graph import core as graph
from machine.knowledge import living_pages, note_pages, page_drawn, page_figures, page_gone, page_kept
from machine.store import core as store_core
from machine.store import events as event_store
from test_page_own import Boards


def table(name, **more):
    return dict(op='add', type='table', table=name, **more)


class Drawn(Boards):
    def setUp(self):
        super().setUp()
        self.app.config['accounts'].append(dict(id='cal', service='calendar', boundary='work:Example'))
        with self.app.store.connect() as db:
            for n, (name, country) in enumerate({'Ada Frost': 'be', 'Bram Cole': 'de'}.items()):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person',?,?,?,1,?)", (f'email:p{n}@example.com', name, 9 - n, self.ago(2), json.dumps({'profile': {'country': country, 'company': 'Oak'}})))

    def event(self, i, title, ahead=2, account='cal', kind='calendar.event', **meta):
        at = self.clock.at + dt.timedelta(days=ahead)
        meta = dict(end_at=(at + dt.timedelta(hours=1)).isoformat(), attendees=[dict(email='p0@example.com', displayName='Ada Frost')]) if kind == 'calendar.event' else meta
        self.app.store.commit_page(account, {}, [dict(account_id=account, source_id=f'{kind}{i}', kind=kind, deleted=False, reviewed=True, occurred_at=at.isoformat(), title=title, body='', metadata=meta)])
        with self.app.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (f'{kind}{i}',)).fetchone()[0]

    def first(self, node):
        return self.act('read', id=node, first=1)['page']

    def words(self, node):
        return json.dumps(self.first(node)['blocks'], ensure_ascii=False)

    def kept(self, node):
        with self.app.store.connect() as db:
            return note_pages.drawn(db, note_pages.parse_id(node))['drawn'] or ''

    def test_it_opens_as_it_was_last_drawn_without_reading_anything(self):
        node, page = self.page(*self.whole(self.board), dict(op='add', type='text', text='Ask them in January.'))
        with self.app.store.connect() as db:
            graph.set_stage(db, f"project:{graph.project_id(db, 'Birch 365', self.ago(0))}", 'Testing', 'owner', self.ago(0), board='Alpha testers')
        with mock.patch.object(living_pages, 'sources', side_effect=AssertionError('read')), mock.patch.object(note_pages, 'save_drawn', side_effect=AssertionError('written')):
            first = self.first(node)
        self.assertEqual([{k: v for k, v in b.items()} for b in first['blocks']], json.loads(json.dumps(page['blocks'])))
        self.assertTrue(first['first'])
        self.assertEqual((first['title'], first['services'], first['boards'], first['timed']), (page['title'], page['services'], page['boards'], True))
        again = self.act('read', id=node)['page']  # and then what is so now
        self.assertNotIn('first', again)
        self.assertEqual(again['blocks'][0]['tiles'][1]['value'], page['blocks'][0]['tiles'][1]['value'] + 1)
        self.assertEqual(json.loads(json.dumps(again['blocks'])), self.first(node)['blocks'])

    def test_kept_sealed_and_gone_with_the_page(self):
        self.app.store.message_protection(True)
        node, _ = self.page(table(self.board + '/each'))
        self.assertIn('Oak Studio', self.kept(node))
        raw = sqlite3.connect(self.app.store.path)
        self.addCleanup(raw.close)
        self.assertNotIn('Oak Studio', str(raw.execute('SELECT drawn FROM note_pages').fetchall()))
        self.act('drop', id=node)
        self.assertEqual(raw.execute('SELECT count(*) FROM note_pages WHERE drawn IS NOT NULL').fetchone()[0], 0)

    def test_a_part_with_something_that_is_gone_waits(self):
        node, _ = self.page(table(self.board + '/each'), table(self.board + '/stages'), table(self.other + '/each'))
        with self.app.store.connect() as db:
            db.execute("DELETE FROM project_moves WHERE project_id=(SELECT id FROM projects WHERE name='Oak Studio')")
            db.execute("DELETE FROM projects WHERE name='Oak Studio'")
        self.assertNotIn('Oak Studio', self.words(node))
        self.assertEqual([bool(b.get('soon')) for b in self.first(node)['blocks']], [True, False, False])
        with self.app.store.connect() as db:
            db.execute('DELETE FROM project_moves')
            db.execute('DELETE FROM projects')
            db.execute('DELETE FROM boards')
        self.assertEqual([bool(b.get('soon')) for b in self.first(node)['blocks']], [True] * 3)

    def test_a_meeting_deleted_is_not_shown_and_not_kept(self):
        event = self.event(1, 'Surprise for Ada')
        node, page = self.page(table('own/calendar/meetings'), table(self.board + '/stages'))
        self.assertIn('Surprise', json.dumps(page))
        self.assertIn('Surprise', self.words(node))
        with self.app.store.connect() as db:  # deleted by a way that tells nobody
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))
        self.assertNotIn('Surprise', self.words(node))
        with self.app.store.connect() as db:
            kept = self.kept(node)
            page_drawn.sweep(self.app, db)  # on the routine clock, also when nobody opens it
        self.assertEqual((bool(kept), self.kept(node)), (True, ''))
        with self.app.store.connect() as db:
            note_pages.save_drawn(db, note_pages.parse_id(node), kept)
            db.execute('UPDATE events SET deleted=0 WHERE id=?', (event,))
            gone, state = event_store.tombstone(db, 'cal', 'calendar.event1'), store_core.checkpoint(db, 'cal')
        self.app.store.commit_page('cal', state, [gone], record_sync=False)
        self.assertEqual(self.kept(node), '')

    def test_deleted_while_it_is_read_is_not_kept(self):
        event, node = self.event(1, 'Surprise for Ada'), self.act('new')['id']
        real = page_drawn.keep

        def late(*args):
            with self.app.store.connect() as db:
                db.execute('UPDATE events SET deleted=1 WHERE id=?', (event,))
            real(*args)
        with mock.patch.object(page_drawn, 'keep', late):
            self.act('shape', id=node, ops=[table('own/calendar/meetings')])
        self.assertEqual(self.kept(node), '')

    def test_someone_deleted_permanently_or_an_account_that_left(self):
        node, _ = self.page(table('own/people/list'))
        self.assertIn('Ada Frost', self.words(node))
        with self.app.store.connect() as db:
            forgotten_people.ensure(db)
            forgotten_people.remember(db, ['email:p0@example.com'], self.ago(0))
        self.assertNotIn('Ada Frost', self.words(node))
        with self.app.store.connect() as db:
            page_gone.person_gone(db, lambda text: 'Ada' in text, lambda text: text)
        self.assertEqual(self.kept(node), '')
        self.act('read', id=node)
        self.assertIn('Bram Cole', self.words(node))
        self.app.config['accounts'].pop()
        self.assertNotIn('Bram Cole', self.words(node))

    def test_a_row_from_a_message_that_is_withheld_now_is_not_shown(self):
        one, two = self.event(1, 'Quote', -1, 'work', 'gmail.message', thread_id='a'), self.event(2, 'Quote', -1, 'work', 'gmail.message', thread_id='b')
        node, _ = self.page(dict(op='rename', title='Quotes'))
        with self.app.store.connect() as db:
            page = living_pages.kept(db, node)
            page['blocks'] = [dict(key='b1', type='table', title='Quotes', find='quotes', terms=[], columns=['Firm', 'Fee'], rows=[['Oak', '$1'], ['Fern', '$2']], rests=[[one], [two]], sources=[one, two], used=[one, two],
                                   at=self.ago(0), mark='', beside=[], fixed=[], missing='', wait=False)]
            living_pages.save(db, page)
        self.assertEqual([r[0] for r in self.first(node)['blocks'][0]['rows']], ['Oak', 'Fern'])
        with self.app.store.connect() as db:
            db.execute("CREATE TABLE IF NOT EXISTS share_threads(thread TEXT PRIMARY KEY,verdict TEXT,hand TEXT)")
            columns = [r[1] for r in db.execute('PRAGMA table_info(share_threads)')]
            kind, meta = db.execute('SELECT kind,metadata FROM events WHERE id=?', (one,)).fetchone()
            from machine.shared_graph import core as shared_graph
            row = dict.fromkeys(columns, '') | dict(thread=shared_graph.thread_of(kind, json.loads(meta), one), verdict='sensitive', hand=None)
            db.execute(f"INSERT INTO share_threads({','.join(columns)}) VALUES({','.join('?' * len(columns))})", [row[c] for c in columns])
        self.assertEqual([r[0] for r in self.first(node)['blocks'][0]['rows']], ['Fern'])

    def test_what_is_named_without_its_id_is_never_kept(self):
        with self.app.store.connect() as db:
            db.execute("INSERT INTO promises(direction,who,what,status,event_id,account_id,check_at,created_at,updated_at) VALUES('mine','Ada Frost','Send the plan','open',1,'work',?,?,?)", (self.ago(-1), self.ago(1), self.ago(1)))
        node, page = self.page(table('own/promises/mine'), table('own/people/count', by='organization'), table('own/people/count', by='country'))
        self.assertIn('Send the plan', json.dumps(page))
        self.assertNotIn('Send the plan', self.kept(node))
        self.assertEqual([bool(b.get('soon')) for b in self.first(node)['blocks']], [True, True, False])

    def test_a_part_that_was_changed_waits_and_the_others_do_not(self):
        node, _ = self.page(table(self.board + '/stages'), table(self.board + '/moves'))
        with self.app.store.connect() as db:
            page = living_pages.kept(db, node)
            page['blocks'][0]['table'] = self.other + '/stages'
            living_pages.save(db, page)
        self.assertEqual([bool(b.get('soon')) for b in self.first(node)['blocks']], [True, False])

    def test_opening_and_reading_wait_for_nobody_who_writes(self):
        node, _ = self.page(*self.whole(self.board))
        with self.app.store.connect() as writer:
            writer.execute('BEGIN IMMEDIATE')
            writer.execute("UPDATE boards SET about='x'")
            with mock.patch.object(living_pages.timing, 'aside', lambda *args: None):  # keeping it is done after, on the side
                self.assertEqual(len(self.first(node)['blocks']), len(self.act('read', id=node)['page']['blocks']))

    def test_a_change_reads_before_it_takes_the_page_and_draws_after(self):
        node, _ = self.page(table(self.board + '/stages'))
        real = living_pages.sources

        def free(*args, **more):
            with self.app.store.connect() as other:  # somebody else can write meanwhile
                other.execute('PRAGMA busy_timeout=50')
                other.execute('BEGIN IMMEDIATE')
                other.rollback()
            return real(*args, **more)
        with mock.patch.object(living_pages, 'sources', free):
            self.act('shape', id=node, ops=[dict(op='rename', title='Who tries it')])
            self.assertEqual(self.act('undo', id=node)['page']['title'], '')

    def test_only_what_a_page_uses_is_read(self):
        node, _ = self.page(table(self.board + '/stages'))
        self.app.config['accounts'].append(dict(id='rank', service='rankshift', boundary='work:Example'))
        making = self.act('new')['id']
        with self.app.store.connect() as db:
            living_pages.save(db, dict(living_pages.kept(db, making), making=dict(job='x', asked=['Who is moving'])))
        with mock.patch.object(page_figures, 'stored', side_effect=AssertionError('numbers')), mock.patch.object(page_kept, 'shared', side_effect=AssertionError('documents')):
            self.act('read', id=node)
            self.assertEqual(self.act('read', id=making)['page']['blocks'], [])

    def test_a_machine_without_a_documents_connection_reads_no_message_to_find_none(self):
        asked = []
        with self.app.store.connect() as db:
            db.set_trace_callback(asked.append)
            self.assertIsNone(page_kept.documents(self.app, db))
            db.set_trace_callback(None)
        self.assertEqual(asked, [])

    def test_the_last_message_of_each_project_is_the_same_both_ways(self):
        ids = [self.event(i, 'Note', -i, 'work', 'gmail.message', thread_id=str(i)) for i in range(1, 9)]
        with self.app.store.connect() as db:
            projects = [r[0] for r in db.execute('SELECT id FROM projects ORDER BY id LIMIT 3')]
            db.executemany("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,'x',?)", [(e, projects[n % 3], self.ago(0)) for n, e in enumerate(ids)])
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (ids[0],))
            whole = page_own.last_messages(db)
            db.execute("INSERT INTO events(id,account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(100000,'work','far','gmail.message',?,'','','{}','',?)", (self.ago(0), self.ago(0)))  # few of all messages
            other = page_own.last_messages(db)
            each = {p: max(r[0] for r in db.execute('SELECT occurred_at FROM events e JOIN event_projects x ON x.event_id=e.id WHERE x.project_id=? AND e.deleted=0', (p,))) for p in projects}
        self.assertEqual((whole, other), (each, each))


if __name__ == '__main__':
    unittest.main()
