"""A search typed over stops on the server too: the Graph's, the Inbox's and Done's (machine/web/newest.py, word_ranking.look)."""
import http.client
import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

import assistant as a
import served
from machine.app import inbox_search
from machine.graph import core as graph
from machine.search import word_ranking
from test_inbox import NOW
from test_inbox_search import setup

HOST = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'}


class Over:
    """Typed over from the n-th look on."""
    def __init__(self, n):
        self.n, self.looks = n, 0

    def __call__(self):
        self.looks += 1
        return self.looks > self.n


class Served(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.app = app = object.__new__(a.App)
        app.store, app.token, app.owner_token = a.Store(Path(folder.name) / 's.sqlite'), 'test-token', 'owner-key'
        app.stop, app.graph_dirty = threading.Event(), threading.Event()
        app.config = {'accounts': [], 'tailscale_owner': 'owner@example.com', 'dashboard_host': 'machine.example:8443', 'port': 0, 'http_timeout': 5}
        with app.store.connect() as db:
            graph.build(db, app.config, NOW.isoformat())
            db.executemany("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,quiet,info) VALUES(?,'person',?,?,?,1,0,'{}')",
                           [(f'email:person{n}@x.example', f'Person {n:04d}', 1 - n / 9999, NOW.isoformat()) for n in range(3000)])

    def get(self, port, path):
        conn = http.client.HTTPConnection('127.0.0.1', port, timeout=30)
        self.addCleanup(conn.close)
        conn.request('GET', path, headers=HOST)
        answer = conn.getresponse()
        return answer.status, json.loads(answer.read())

    def test_the_graphs_search_stops_midway_and_the_next_one_is_whole(self):
        whole = self.app.graph_find('person')
        for looks in (0, 1, 3):  # in the names, then between two people
            over = Over(looks)
            with self.subTest(looks), self.assertRaises(word_ranking.TypedOver), word_ranking.stopping(over):
                self.app.graph_find('person')
            self.assertGreater(over.looks, looks)
        with word_ranking.stopping(lambda: False):
            self.assertEqual(self.app.graph_find('person'), whole)
        self.assertEqual(self.app.graph_find('person'), whole)

    def test_a_search_waits_for_its_pages_own_and_a_typed_over_one_is_no_empty_answer(self):
        port, started, free, asked, answers = served.serve(self, a), threading.Event(), threading.Event(), [], {}
        self.addCleanup(free.set)

        def find(_app, query, *_, **__):
            asked.append(query)
            if query == 'a':
                started.set()
                free.wait(20)
                word_ranking.look()
            return {'found': [{'id': query}], 'next': None}

        def ask(query, n):
            answers[query] = self.get(port, f'/api/graph?q={query}&turn=abcd1234g.{n}')
        with patch.object(a.App, 'graph_find', find):
            threads = [threading.Thread(target=ask, args=('a', 1), daemon=True)]
            threads[0].start()
            self.assertTrue(started.wait(20))
            for n, query in enumerate(('an', 'ann', 'anna'), 2):
                threads.append(threading.Thread(target=ask, args=(query, n), daemon=True))
                threads[-1].start()
            threads[-1].join(.2)
            self.assertEqual(asked, ['a'], 'one at a time')
            self.assertEqual(self.get(port, '/api/graph?q=else')[0], 200, 'a page without a turn never waits')
            free.set()
            for thread in threads:
                thread.join(20)
        self.assertEqual(answers['anna'], (200, {'found': [{'id': 'anna'}], 'next': None}))
        self.assertEqual(answers['a'], (409, {'error': 'Typed over'}), 'never "nothing found"')

    def test_done_and_the_inbox_take_a_turn_and_answer_as_without_one(self):
        port = served.serve(self, a)
        for path in ('/api/cards/done?limit=8&q=x', '/api/inbox?q=x&channel=&area='):
            plain = self.get(port, path)
            self.assertEqual(plain[0], 200)
            self.assertEqual(self.get(port, path + '&turn=abcd1234.2'), plain)
            self.assertEqual(self.get(port, path + '&turn=abcd1234.1')[0], 409, 'an older one that comes late')
        self.app.config['inbox'] = False
        self.assertEqual(self.get(port, '/api/inbox?q=x')[0], 404)


class Inbox(unittest.TestCase):
    def test_it_stops_after_the_names_which_the_next_letters_use(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        with patch('timeutil.clock', return_value=NOW):
            app, _ = setup(a.Store(Path(folder.name) / 'events.sqlite', protect=True))
            whole = app.inbox_page({'q': 'jujube'})
            self.assertTrue(whole['names'] and whole['messages'])
            app._inbox_search_names.clear()
            with patch.object(inbox_search, 'newest_heads', wraps=inbox_search.newest_heads) as heads:
                for looks in range(5):  # at every place it looks
                    with self.subTest(looks), self.assertRaises(word_ranking.TypedOver), word_ranking.stopping(Over(looks)):
                        app.inbox_page({'q': 'jujube'})
                self.assertEqual(app.inbox_page({'q': 'jujube'}), whole)
                self.assertEqual(heads.call_count, 1, 'the names are read once for all the letters')


if __name__ == '__main__':
    unittest.main()
