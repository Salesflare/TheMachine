"""A page (machine/knowledge/page_gone.py) keeps nothing of a message or person that is deleted: not in its tables, not in what Undo brings back, not in a page that was
removed, whichever way it was deleted, and also after a restored backup applies the deletion. A real sealed store; all data is made up."""
import json
import tempfile
import timeutil
import unittest
from pathlib import Path

from machine.backup import core as backup
from machine.knowledge import living_pages, note_pages, page_gone, page_making
from machine.store import core as store_core
from machine.store import events as event_store
import test_living_pages
import test_page_making


class DeletedTests(test_living_pages.Living):
    """Tables read from messages: what is live for everyone with Pages on."""

    def setUp(self):
        super().setUp()
        self.mail(1, 'Quote from Oak', 'Our price is $3,200')
        self.mail(2, 'Quote from Fern', 'We ask $3,850')
        self.mail(3, 'Quote from Elm', 'For us $4,400')
        self.node = self.new()
        self.say(self.node, 'compare the garden quotes', dict(ops=[test_living_pages.FIND]))
        self.asked.clear()

    def change(self, **what):
        """The table as a run of our engine keeps it: each row with its messages."""
        with self.app.store.connect() as db:
            page = living_pages.kept(db, self.node)
            block = next(b for b in page['blocks'] if b.get('find'))
            block.update(dict(rows=[['Oak', '$3,200'], ['Fern', '$3,850'], ['Both', '$7,050']], columns=['Firm', 'Price'], rests=[[1], [2], [1, 2]], sources=[1, 2], used=[1, 2],
                              should=[1, 2], beside=[1], at=timeutil.now(), title='Garden quotes'), **what)
            living_pages.save(db, living_pages.changed(page, dict(page)))

    def stored(self):
        with self.app.store.connect() as db:
            return json.dumps([json.loads(r['data']) | {'title': r['title']} for r in note_pages.living_every(db)], ensure_ascii=False)

    def delete(self, i=1):
        with self.app.store.connect() as db:
            event, state = event_store.tombstone(db, 'work', f'gmail.message{i}'), store_core.checkpoint(db, 'work')
        self.app.store.commit_page('work', state, [event], record_sync=False)

    def test_a_message_deleted_at_its_source_takes_its_rows_along_also_from_undo(self):
        self.change()
        self.delete()
        self.assertNotIn('3,200', self.stored())
        self.assertNotIn('7,050', self.stored())  # rests on both: which words came from which isn't known
        self.assertEqual(self.blocks(self.node)[0]['rows'], [['Fern', '$3,850']])
        for _ in range(4):
            page = self.act('undo', id=self.node)['page']
            self.assertNotIn('3,200', json.dumps(page, ensure_ascii=False))

    def test_what_is_left_is_read_again_when_the_page_is_opened(self):
        self.change()
        self.delete()
        self.found = dict(test_living_pages.QUOTES, rows=[['Fern', '$3,850', ''], ['Elm', '$4,400', '']], sources=[2, 3])
        self.app.living_tick('')
        self.assertEqual(self.asked, [])  # never for a page nobody opens
        self.act('read', id=self.node)
        self.assertEqual(len(self.asked), 1)
        self.assertNotIn('$3,200', self.asked[0].replace('"$3,200"', ''))  # the prompt's own example has it once

    def test_one_left_without_rows_says_what_was_asked_for_and_keeps_no_name_from_the_message(self):
        self.change(rows=[['Oak', '$3,200']], rests=[[1]], sources=[1], used=[1], title='What Oak asks')
        self.delete()
        [block] = self.blocks(self.node)
        self.assertEqual((block['rows'], block['title'], block['missing']), ([], test_living_pages.FIND['find'], test_living_pages.FIND['find']))
        self.assertNotIn('What Oak asks', json.dumps(json.loads(self.stored())[0]['blocks']))

    def test_a_table_that_does_not_know_which_row_came_from_which_loses_all(self):
        for what in (dict(rests=[]), dict(rests=[[2], [2], [2]]), dict(rests=[[2], [2], [2]], sources=[2], used=None, read=dict(n=7))):
            with self.subTest(what):
                with self.app.store.connect() as db:
                    page = living_pages.kept(db, self.node)
                    block = dict(page['blocks'][0], rows=[['Oak', '$3,200']] * 3, sources=[1, 2], used=[1, 2], **{'read': None}) | what
                    if block['used'] is None:
                        block.pop('used')
                    page_gone.table(block, {1})
                self.assertEqual(block['rows'], [])

    def test_a_table_that_found_nothing_stays_as_it_is(self):
        block = dict(find='what the garden architects ask', title='Quotes', rows=[], sources=[], read=dict(n=7), missing='Quotes')  # n: what it looked in
        self.assertFalse(page_gone.table(block, {1}))
        self.assertEqual(block['title'], 'Quotes')

    def test_another_message_changes_nothing(self):
        self.change()
        before = self.stored()
        self.delete(3)
        self.assertEqual(self.stored(), before)

    def test_a_message_taken_out_and_one_gone_some_other_way(self):
        self.change()
        with self.app.store.connect() as db:
            store_core.exclude_sources(db, 'work', ['gmail.message1'])
        self.assertNotIn('3,200', self.stored())
        with self.app.store.connect() as db:
            db.execute('DELETE FROM events WHERE id=2')
        self.app.living_tick('')
        self.assertNotIn('3,850', self.stored())

    def test_a_removed_page_that_comes_back_has_none_of_it(self):
        self.change()
        self.act('drop', id=self.node)
        self.delete()
        self.act('back', id=self.node)
        self.assertEqual(self.blocks(self.node)[0]['rows'], [['Fern', '$3,850']])

    def test_a_correction_goes_with_its_row(self):
        self.change(fixed=[['Oak', 'Price', '$3,000'], ['Fern', 'Price', '$3,500']])
        self.delete()
        self.assertEqual(self.blocks(self.node)[0]['rows'], [['Fern', '$3,500']])
        self.assertNotIn('3,000', self.stored())

    def test_a_restored_backup_applies_a_later_deletion_to_its_pages(self):
        self.change()
        with tempfile.TemporaryDirectory() as folder:
            config = Path(folder) / 'config.json'
            config.write_text(json.dumps(dict(self.app.config, database=str(self.app.store.path))))
            with self.app.store.connect() as db:
                snapshot = [tuple(r) for r in db.execute('SELECT id,data FROM note_pages')]
                was = tuple(db.execute('SELECT title,body,metadata,content_hash FROM events WHERE id=1').fetchone())
            self.delete()
            with self.app.store.connect() as db:
                found = json.loads(json.dumps(backup.journal(db, timeutil.clock())))
                db.executemany('UPDATE note_pages SET data=? WHERE id=?', [(data, i) for i, data in snapshot])  # the snapshot, from before the deletion
                db.execute('UPDATE events SET deleted=0,title=?,body=?,metadata=?,content_hash=? WHERE id=1', was)
            self.assertIn('3,200', self.stored())
            self.assertEqual(backup.apply_journal(self.app.store, config, found, Path(folder) / 'workspace')['events'], 1)
        self.assertNotIn('3,200', self.stored())
        self.assertEqual(self.blocks(self.node)[0]['rows'], [['Fern', '$3,850']])

    def test_someone_deleted_permanently_goes_by_name(self):
        self.change(rows=[['Ada Stone', '$3,200'], ['Fern', '$3,850']], rests=[[2], [2]], sources=[2], used=[2], title='What Ada Stone and Fern ask')
        self.act('shape', id=self.node, ops=[dict(op='add', type='text', text='Call Ada Stone in January.')])
        names = lambda text: 'Ada Stone' in text  # noqa: E731
        with self.app.store.connect() as db:
            page_gone.person_gone(db, names, lambda text: text.replace('Ada Stone', 'someone'))
        self.assertNotIn('Ada Stone', self.stored())
        table, text = self.blocks(self.node)
        self.assertEqual((table['rows'], table['title'], text['text']), ([['Fern', '$3,850']], 'What someone and Fern ask', 'Call someone in January.'))


for name in dir(test_living_pages.Living):  # its helpers, not its tests again
    if name.startswith('test_'):
        setattr(DeletedTests, name, None)


class MadeTests(test_page_making.PageMakingTests):
    """A page made with queries (pages_by_queries, off): its totals rest on all it read."""

    def test_deleted_after_it_was_made(self):
        node = self.made()
        self.call(3, 'hand_in', test_page_making.PAGE)
        self.act('shape', id=node, ops=[dict(op='add', type='text', text='Mine')])
        with self.app.store.connect() as db:
            page = living_pages.kept(db, node)
            for state in (page, *page['past']):  # what Undo brings back was made from the same messages
                state['made']['read'] = [7]
            living_pages.save(db, page)
            page_gone.gone(db, [7])
        page = self.act('read', id=node)['page']
        self.assertEqual([b.get('text') for b in page['blocks']], ['Mine'])
        self.assertEqual((page['work']['state'], page['work']['why'], page['work']['say']), ('part', 'gone', 'my open to-dos'))
        with self.app.store.connect() as db:
            self.assertNotIn('Call the plumber', json.dumps(living_pages.kept(db, node)))
        self.act('shape', id=node, say='only the plumber')  # what they asked before goes along
        self.assertIn('my open to-dos', self.loop.asked[-1]['message'])
        self.assertIn('only the plumber', self.loop.asked[-1]['message'])

    def test_a_run_that_fails_after_a_deletion_leaves_a_way_on(self):
        node = self.made()
        self.call(3, 'hand_in', test_page_making.PAGE)
        with self.app.store.connect() as db:
            page = living_pages.kept(db, node)
            page['made']['read'] = [7]
            page['making'] = dict(job='again', asked=['my open to-dos'], quiet=True)
            living_pages.save(db, page)
            page_gone.gone(db, [7])
        page_making.stopped(self.app, node, 'again', 'failed')
        with self.app.store.connect() as db:
            page = living_pages.kept(db, node)
        self.assertEqual((page['blocks'], page['making']['why'], page['making']['job']), ([], 'gone', None))

    def test_deleted_while_it_is_being_made(self):
        node = self.made()
        job = self.loop.asked[-1]['job_id']
        page_making.NOW[job]['made'].desk.db.execute("INSERT INTO message(id,day) VALUES(99,'2026-11-15')")
        self.call(3, 'hand_in', test_page_making.PAGE)
        page = self.act('read', id=node)['page']
        self.assertEqual((page['blocks'], page['work']['why']), ([], 'gone'))


for name in dir(test_page_making.PageMakingTests):
    if name.startswith('test_'):
        setattr(MadeTests, name, None)
del name


if __name__ == '__main__':
    unittest.main()
