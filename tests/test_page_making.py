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

    def test_a_run_that_stops_says_so_and_goes_on(self):
        node = self.made()
        page_making.over(self.app, self.loop.asked[-1]['job_id'])
        self.assertEqual(self.act('read', id=node)['page']['work']['why'], 'failed')
        self.act('go', id=node)
        self.assertIn('my open to-dos', self.loop.asked[-1]['message'])
        self.act('stop', id=node)
        self.assertEqual(self.act('read', id=node)['page']['work']['why'], 'stopped')

    def test_a_run_of_before_a_restart_is_said_to_have_stopped(self):
        node = self.made()
        page_making.NOW.clear()
        page_making.lost(self.app)
        self.assertEqual(self.act('read', id=node)['page']['work']['why'], 'failed')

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
