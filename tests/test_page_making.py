"""Pages made with queries of their own (machine/knowledge/page_making.py, page_query.py): the run of the engine's kind `pagemaker` around them, without a model."""
import json
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path

import model_service
import timeutil
import machine.main as main
from machine.knowledge import living_pages, page_making, page_query

QUERY = {'queries': [{'name': 'todos', 'title': 'Open', 'sql': "SELECT title,coalesce(due,'no date') AS due FROM todo WHERE state='open' ORDER BY title"}]}
PAGE = {'title': 'Open to-dos', 'blocks': [{'title': 'To do', 'from': 'todos', 'columns': [{'name': 'What', 'show': '{title}'}, {'name': 'Due', 'show': '{due}'}]}],
        'parts': [{'asked': 'open to-dos', 'missing': ''}], 'may_miss': ''}


class Loop:
    """Our engine as the app sees it: it takes every run and keeps what it was asked."""

    def __init__(self):
        self.asked = []

    def takes(self, request):
        return True


class PageMakingTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.app, self.loop = object.__new__(main.App), Loop()
        self.app.config = dict(living_pages=True, pages_by_queries=True, accounts=[dict(id='work', service='gmail', boundary='work:Example')])
        self.app.store = main.Store(Path(folder.name) / 'test.sqlite')
        self.app.store.accounts = self.app.config['accounts']
        self.app.own_loop = lambda: self.loop
        self.app.background_pause = lambda **k: None
        self.app.routine_spawn = lambda job, key=None: job(key)
        self.app.preparation_gateway = lambda request: self.loop.asked.append(request) or {'status': 'admitted'}
        self.app.routine_trigger_model = lambda prompt: '{"over": {}}'
        self.looked = []
        was = model_service.run
        model_service.run = lambda config, text, *a, **k: self.looked.append(text) or '{"wrong": []}'
        self.addCleanup(setattr, model_service, 'run', was)
        self.addCleanup(page_making.NOW.clear)
        now = timeutil.now()
        with self.app.store.connect() as db:
            for title in ('Call the plumber', 'Pay the school trip'):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES(?,?,?,'','[]','[]',?)", (title, title, title, now))

    def act(self, op, **args):
        return living_pages.act(self.app, {'op': op, **args})

    def call(self, turn, tool, given):
        job = self.loop.asked[-1]['job_id']
        return self.app.page_make_action('page_make', {'_page_run': job, 'turn': turn, 'tool': tool, 'arguments': json.dumps(given)})

    def made(self, say='my open to-dos'):
        node = self.act('new')['id']
        first = self.act('shape', id=node, say=say)['page']
        self.assertTrue(first['work']['fast'])
        self.call(1, 'query', QUERY)
        self.call(2, 'query', {'queries': [{'name': 'n', 'sql': 'SELECT count(*) AS n FROM todo'}]})
        return node

    def test_a_page_is_made_and_kept(self):
        node = self.made()
        look = self.act('read', id=node)['page']
        self.assertEqual([b['title'] for b in look['blocks']], ['Open'])  # already on screen while it is being made
        self.assertTrue(self.call(3, 'hand_in', PAGE)['over'])
        page = self.act('read', id=node)['page']
        self.assertIsNone(page['work'])
        self.assertEqual(page['title'], 'Open to-dos')
        self.assertEqual([r[0] for r in page['blocks'][0]['rows']], ['Call the plumber', 'Pay the school trip'])
        self.assertEqual(len(self.looked), 1)

    def test_a_sentence_about_a_page_makes_it_again_and_undo_brings_it_back(self):
        node = self.made()
        self.call(3, 'hand_in', PAGE)
        self.act('shape', id=node, say='only the plumber')
        self.assertIn('only the plumber', self.loop.asked[-1]['message'])
        self.assertIn('my open to-dos', self.loop.asked[-1]['message'])
        self.assertEqual(len(self.act('read', id=node)['page']['blocks'][0]['rows']), 2)  # what was there stays on screen
        self.call(1, 'query', {'queries': [{'name': 'todos', 'sql': "SELECT title,coalesce(due,'no date') AS due FROM todo WHERE has(title,'plumber')"}]})
        self.call(2, 'hand_in', PAGE)
        self.assertEqual(len(self.act('read', id=node)['page']['blocks'][0]['rows']), 1)
        self.assertEqual(len(self.act('undo', id=node)['page']['blocks'][0]['rows']), 2)

    def other_way(self):
        said = []
        was = living_pages.say
        living_pages.say = lambda app, node, request, waited=False: said.append((node, request, waited))
        self.addCleanup(setattr, living_pages, 'say', was)
        return said

    def test_stop_and_go_on(self):
        node = self.made()
        self.act('stop', id=node)
        self.assertEqual(self.act('read', id=node)['page']['work']['why'], 'stopped')
        self.act('go', id=node)
        self.assertIn('my open to-dos', self.loop.asked[-1]['message'])

    def test_a_new_page_whose_run_fails_is_made_the_other_way(self):
        said, node = self.other_way(), self.made()
        page_making.over(self.app, self.loop.asked[-1]['job_id'])
        self.assertEqual(said, [(node, 'my open to-dos', True)])
        page = self.act('read', id=node)['page']
        self.assertIsNone(page['work'])
        self.assertEqual(page['wants']['why'], 'working')

    def test_a_run_of_before_a_restart_or_too_long_is_made_the_other_way(self):
        said, node = self.other_way(), self.made()
        self.loop.asked, first = [*self.loop.asked], self.loop.asked[-1]['job_id']
        page_making.NOW[first]['at'] -= page_making.MOST + 61
        page_making.lost(self.app)
        self.assertEqual([x[0] for x in said], [node])
        self.assertTrue(self.app.page_make_action('page_make', {'_page_run': first, 'turn': 3, 'tool': 'hand_in', 'arguments': json.dumps(PAGE)})['over'])  # too late
        self.assertEqual(self.act('read', id=node)['page']['blocks'], [])

    def test_a_run_that_ends_after_its_page_was_handed_in_keeps_it(self):
        node = self.made()
        model_service.run = lambda *a, **k: '{"wrong": ["The due day is missing."]}'
        self.assertFalse(self.call(3, 'hand_in', PAGE)['over'])
        page_making.over(self.app, self.loop.asked[-1]['job_id'])
        page = self.act('read', id=node)['page']
        self.assertEqual((page['work'], len(page['blocks'])), (None, 1))

    def test_a_page_that_was_there_stays_when_a_change_fails(self):
        said, node = self.other_way(), self.made()
        self.call(3, 'hand_in', PAGE)
        self.act('shape', id=node, say='only the plumber')
        page_making.over(self.app, self.loop.asked[-1]['job_id'])
        page = self.act('read', id=node)['page']
        self.assertEqual((page['work']['why'], len(page['blocks'][0]['rows']), said), ('failed', 2, []))

    def test_the_list_keeps_a_page_that_is_being_made(self):
        node = self.act('new')['id']
        self.act('shape', id=node, say='my open to-dos')
        self.assertEqual([(i['id'], i['name'], i['making']) for i in self.act('list')['items']], [(node, 'my open to-dos', True)])
        self.act('read', id=node)

    def test_the_page_says_what_is_being_done(self):
        node = self.made()
        doing = lambda: self.act('read', id=node)['page']['work']['doing']  # noqa: E731
        self.assertEqual(doing(), {'do': 'data'})
        self.call(3, 'find', {'searches': [{'what': 'bills for energy'}]})
        self.assertEqual(doing(), {'do': 'look'})

    def test_an_old_page_is_made_again_when_opened(self):
        node = self.made()
        self.call(3, 'hand_in', PAGE)
        n = len(self.loop.asked)
        self.act('read', id=node)
        self.assertEqual(len(self.loop.asked), n)
        with self.app.store.connect() as db:
            page = living_pages.kept(db, node)
            page['made']['at'] = (timeutil.clock() - timedelta(days=2)).isoformat()
            living_pages.save(db, page)
        page = self.act('read', id=node)['page']
        self.assertEqual(len(self.loop.asked), n + 1)
        self.assertEqual(len(page['blocks']), 1)

    def test_only_selects_over_the_views(self):
        desk = page_query.Desk(self.app, 'x')
        for sql in ("ATTACH 'x.db' AS x", 'SELECT * FROM sqlite_master', 'DELETE FROM person', 'SELECT 1; SELECT 2', "SELECT readfile('/etc/passwd')", "SELECT load_extension('x')",
                    'PRAGMA table_info(person)', 'WITH x AS (SELECT 1) DELETE FROM person', "SELECT date('now')", 'WITH RECURSIVE x(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM x) SELECT count(*) FROM x'):
            with self.subTest(sql), self.assertRaises(page_query.Off):
                desk.query(sql)
        self.assertEqual(desk.query('SELECT count(*) AS n FROM todo')['rows'], [(2,)])


if __name__ == '__main__':
    unittest.main()
