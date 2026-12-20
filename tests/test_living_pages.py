"""Private pages with a controlled routine model and a real sealed store."""
import json
import tempfile
import unittest
from pathlib import Path

import living_watch
import machine.main as main
from machine.app import preparation
import timeutil
from machine import actions
from pinned import pinned


class Living(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.clock = self.enterContext(pinned('2026-11-15T09:00:00+00:00'))
        app = self.app = object.__new__(main.App)
        app.config = dict(living_pages=True, accounts=[dict(id='work', service='gmail', boundary='work:Example')])
        app.store = main.Store(Path(folder.name) / 'test.sqlite')
        app.store.accounts = app.config['accounts']
        app.background_pause = lambda **kw: False
        app.routine_trigger_model = self.answer
        self.calls, self.asked = [], []
        self.mail(1)

    def mail(self, i, text='Landscape quote', days=0):
        self.app.store.commit_page('work', {}, [dict(account_id='work', source_id=str(i), kind='gmail.message', deleted=False,
            occurred_at=(self.clock.at - living_watch.dt.timedelta(days=days)).isoformat(), title=text, body=text + str(i),
            metadata={'thread_id': str(i)})])

    def answer(self, prompt):
        if prompt.startswith(living_watch.TERMS):  # the search terms, read once when a page is made
            self.asked.append(prompt)
            return json.dumps(dict(terms=['landscape']))
        self.calls.append(prompt)
        self.assertIn('tracking the landscape architects', prompt)
        event = json.loads(prompt.split(living_watch.pages.PROMPT)[1])['messages'][0]
        return json.dumps(dict(title='Garden', watch=[], blocks=[
            dict(key='firms', type='comparison', title='Firms', columns=['Cost', 'Oak'], rows=[['Quote', event['body']]], sources=[event['id']]),
            dict(key='summary', type='text', title='Latest', rows=[[event['body']]], sources=[event['id']])]))

    def create(self):
        return self.app.living_action('living_page', dict(op='create', request='Make me a page tracking the landscape architects'), True)['id']

    def test_a_request_in_any_language(self):
        # the small model reads what to look for, whatever the language; the page still gets the request as written
        dutch = 'Maak een pagina die de tuinarchitecten bijhoudt'
        self.app.routine_trigger_model = lambda prompt: self.answer(
            prompt if prompt.startswith(living_watch.TERMS) else prompt.replace(dutch, 'tracking the landscape architects'))
        node = self.app.living_action('living_page', dict(op='create', request=dutch), True)['id']
        self.assertIn(dutch, self.asked[0])
        page = self.app.note_page(node)
        self.assertEqual(page['sources'][1]['title'], 'Landscape quote')
        # no usable answer: the request's longest words
        self.assertEqual(living_watch.search_terms(type('A', (), {'routine_trigger_ask': lambda *a: 'no'})(), dict(request='Maak een pagina tuinarchitecten')),
                         ['tuinarchitecten', 'pagina', 'maak'])

    def test_the_chat_agent_asks_for_a_page(self):
        # assistant page-new: not an owner action (the CLI may call it), refused with Pages off, and only in the owner's chat prompt then
        self.assertNotIn('page_request', actions.OWNER_ACTIONS)
        self.app.routine_spawn = lambda target, key: target(key)
        said = self.app.action('page_request', dict(request='Make me a page tracking the landscape architects'))
        self.assertIn('Pages', said['said'])
        with self.app.store.connect() as db:
            self.assertEqual([x['name'] for x in living_watch.index(db)['items']], ['Garden'])
        self.assertIn('assistant page-new', preparation.pages_prompt(self.app.config))
        del self.app.config['living_pages']
        self.assertEqual(preparation.pages_prompt(self.app.config), '')
        with self.assertRaises(ValueError):
            self.app.action('page_request', dict(request='Make me a page tracking the landscape architects'))

    def test_owner_only_and_off(self):
        self.assertIn('living_page', actions.DASHBOARD_ACTIONS)
        self.assertIn('living_page', actions.OWNER_ACTIONS)
        node = self.create()
        with self.assertRaises(ValueError):
            self.app.living_action('living_page', {}, False)
        del self.app.config['living_pages']
        with self.assertRaises(ValueError):
            self.create()
        with self.assertRaises(ValueError):
            self.app.note_page(node)
        self.app.routine_spawn = lambda *a: self.fail('disabled watcher')
        with self.app.store.connect() as db:
            self.app.routines_watch_due(db)

    def test_pin_batch_refresh_cap(self):
        node = self.create()
        page = self.app.note_page(node)
        b = page['blocks'][0]
        self.assertEqual(b['type'], 'comparison')
        self.assertEqual(page['sources'][1]['title'], 'Landscape quote')
        self.app.living_action('living_page', dict(b, id=node, op='edit', rows=[['Quote', 'Mine']]), True)
        self.mail(2, 'Unrelated')
        self.app.living_tick('')
        self.clock.move(minutes=12)
        self.app.living_tick('')
        self.assertEqual(len(self.calls), 1)
        for i in range(5):
            self.mail(i*2+3)
            self.app.living_tick('')
            self.clock.move(minutes=9)
            self.mail(i*2+4)
            self.app.living_tick('')
            self.clock.move(minutes=9)
            self.app.living_tick('')
            self.assertEqual(len(self.calls), 1+i)
            self.clock.move(minutes=2)
            self.app.living_tick('')
        self.assertEqual(len(self.calls), 5)
        first, second = self.app.note_page(node)['blocks']
        self.assertEqual(first['rows'][0][1], 'Mine')
        self.assertTrue(first['pinned'])
        self.assertEqual(second['rows'], [['Landscape quote10']])
        self.assertEqual(second['sources'], [10])

    def test_thread_reply_and_live_todo(self):
        with self.app.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) "
                       "VALUES('task','k','Review','','[1]',?,'pending',?)", (json.dumps(['work']), timeutil.now()))
        def model(prompt):
            if prompt.startswith(living_watch.TERMS):
                return self.answer(prompt)
            result = json.loads(self.answer(prompt))
            result['blocks'][1]['refs'] = ['todo:task']
            return json.dumps(result)
        self.app.routine_trigger_model = model
        node = self.create()
        self.assertEqual(self.app.note_page(node)['statuses']['task'], 'pending')
        with self.app.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed' WHERE id='task'")
        self.assertEqual(self.app.note_page(node)['statuses']['task'], 'completed')
        self.app.living_tick('')
        self.clock.move(minutes=11)
        self.app.living_tick('')
        self.assertIn('completed', self.calls[-1])
        self.app.store.commit_page('work', {}, [dict(account_id='work', source_id='reply', kind='gmail.message', deleted=False,
            occurred_at=timeutil.now(), title='Re', body='Friday works', metadata={'thread_id': '1'})])
        self.app.living_tick('')
        self.clock.move(minutes=11)
        self.app.living_tick('')
        self.assertIn('Friday works', self.calls[-1])

    def test_bad_source_and_markup_blocks_refused(self):
        for bad in [dict(type='text', sources=[999]), dict(type='html', sources=[1])]:
            self.app.routine_trigger_model = lambda p: json.dumps(dict(title='X', watch=[], blocks=[
                dict(key='body', title='X', rows=[['X']], **bad)]))
            with self.assertRaises(ValueError):
                self.create()

    def test_only_one_project_suggestion_a_week(self):
        for i in range(2, 13):
            self.mail(i, days=i*2)
        with self.app.store.connect() as db:
            self.assertIsNone(living_watch.offer(db, []))
            for name in ['Garden', 'Paint']:
                pid = db.execute("INSERT INTO projects(name,created_at) VALUES(?,'2026-10-01')", (name,)).lastrowid
                db.execute("INSERT INTO event_projects SELECT id,?,'review',? FROM events", (pid, timeutil.now()))
            self.assertEqual(living_watch.offer(db, []), 'Paint')
            self.clock.move(days=6)
            self.assertIsNone(living_watch.offer(db, []))
            self.clock.move(days=1)
            self.assertEqual(living_watch.offer(db, []), 'Garden')
