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
        recipe = dict(request='Maak een pagina tuinarchitecten')
        living_watch.look_for(type('A', (), {'config': {}, 'routine_trigger_ask': lambda *a: 'no'})(), recipe)
        self.assertEqual((recipe['terms'], recipe['services']), (['tuinarchitecten', 'pagina', 'maak'], []))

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
        # nothing valid left: one retry with a note on what was wrong, then the same message
        for bad, hint in [(dict(type='text', sources=[999]), 'Each block needs 1-5 numeric message IDs'),
                          (dict(type='html', sources=[1]), 'Use only the listed block types.')]:
            asked = []
            self.app.routine_trigger_model = lambda p: asked.append(p) or json.dumps(dict(title='X', watch=[], blocks=[
                dict(key='body', title='X', rows=[['X']], **bad)]))
            with self.assertLogs('personal-assistant', 'WARNING') as logs, self.assertRaises(ValueError) as error:
                self.create()
            self.assertEqual(str(error.exception), 'Could not build this page. Try a more specific request.')
            pages = [p for p in asked if not p.startswith(living_watch.TERMS)]
            self.assertEqual(len(pages), 2)
            self.assertIn('could not be used: No block was usable.', pages[1])
            self.assertEqual(len(logs.output), 2)
            self.assertIn('reason=no_blocks attempt=2', logs.output[1])
            self.assertIn(hint, pages[1])

    def test_one_slip_no_longer_loses_the_page(self):
        # realistic small-model output: a fenced reply, a text block's row as a plain string (the small model did this on
        # every try with the earlier prompt), one watch ID and one source it made up; the rest is kept
        def model(prompt):
            if prompt.startswith(living_watch.TERMS):
                return self.answer(prompt)
            page = json.loads(self.answer(prompt))
            page['watch'] = ['p_unknown']
            page['blocks'][1]['sources'].append(4242)
            page['blocks'][1]['rows'] = page['blocks'][1]['rows'][0]
            return '```JSON\n' + json.dumps(page, indent=2) + '\n```\nLet me know if you want more.'
        self.app.routine_trigger_model = model
        with self.assertLogs('personal-assistant', 'WARNING') as logs:
            node = self.create()
        self.assertEqual([b['key'] for b in self.app.note_page(node)['blocks']], ['firms', 'summary'])
        self.assertEqual(len(self.calls), 1)
        self.assertEqual(self.app.note_page(node)['blocks'][1]['rows'], [['Landscape quote1']])
        self.assertIn('fixed=plain_row:1,source:1,watch:1', logs.output[0])
        self.assertNotIn('Landscape', ''.join(logs.output))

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


class Repairs(unittest.TestCase):
    """Each repair on its own: what is unsafe is left out, the rest of the page stays."""
    CONTEXT = dict(messages=[dict(id=1), dict(id=2)], records={'p_1': 'Oak'}, todos={'todo:t1': ['Call', 'pending']})
    RECIPE = dict(request='Track the quotes')

    def block(self, **kw):
        return dict(dict(key='quotes', type='text', title='Quotes', rows=[['Oak sent one']], sources=[1]), **kw)

    def repair(self, blocks, **page):
        reply = json.dumps(dict(dict(title='Quotes', watch=[], blocks=blocks), **page))
        return living_watch.pages.repair(reply, self.RECIPE, self.CONTEXT, [])

    def test_fences_and_prose_around_the_json(self):
        page = json.dumps(dict(title='Quotes', watch=[], blocks=[self.block()]))
        for reply in ['```json\n%s\n```', '```JSON %s```', '``` \n%s', 'Here is the page {as asked}:\n%s\nDone.', ' %s ']:
            self.assertEqual(living_watch.pages.repair(reply % page, self.RECIPE, self.CONTEXT, [])[0]['blocks'][0]['key'], 'quotes')
        for reply in ['', 'no page today', '[1, 2]', 'x' * 12001]:
            with self.assertRaises(living_watch.pages.Unusable):
                living_watch.pages.repair(reply, self.RECIPE, self.CONTEXT, [])

    def test_unknown_watch_ids_dropped(self):
        page, dropped = self.repair([self.block()], watch=['p_1', 'p_made_up', 'todo:t1', ['x'], 'p_1'])
        self.assertEqual(page['watch'], ['p_1'])
        self.assertEqual(dropped['watch'], 4)

    def test_bad_sources_dropped_and_a_block_without_any_left_out(self):
        page, dropped = self.repair([self.block(sources=[1, 99, '2', True, 2, 1]), self.block(key='other', sources=[77])])
        self.assertEqual([(b['key'], b['sources']) for b in page['blocks']], [('quotes', [1, 2])])
        self.assertEqual(dropped['block_sources'], 1)
        self.assertEqual(self.repair([self.block(sources=[1, 2, 1, 2] + [1] * 9)])[0]['blocks'][0]['sources'], [1, 2])

    def test_refs_only_to_own_records_and_links_never_free_form(self):
        rows = [['Oak'], ['Site'], ['Call'], ['Mail']]
        page, dropped = self.repair([self.block(rows=rows, refs=['p_1', 'https://evil.example', 'todo:t1', 'event:2']),
                                     self.block(key='go', type='links', rows=rows, refs=['p_1', 'https://evil.example', '', 'event:9'])])
        text, links = page['blocks']
        self.assertEqual(text['refs'], ['p_1', '', 'todo:t1', 'event:2'])
        self.assertEqual((links['rows'], links['refs']), ([['Oak']], ['p_1']))
        self.assertEqual(dropped['link'], 3)
        self.assertNotIn('https://evil.example', json.dumps(page))
        # refs that don't line up with the rows are left out, the rows stay
        self.assertNotIn('refs', self.repair([self.block(refs=['p_1', 'p_1'])])[0]['blocks'][0])

    def test_clipped_to_the_limits(self):
        blocks = [self.block(key=f'b{i}', rows=[[f'row {r}'] for r in range(20)]) for i in range(15)]
        page, dropped = self.repair(blocks, title='T' * 300)
        self.assertEqual((len(page['blocks']), len(page['blocks'][0]['rows']), len(page['title'])), (12, 16, 120))
        self.assertEqual(dropped['blocks_over'], 3)
        long = self.repair([self.block(title='Q' * 200, rows=[['x' * 900]], columns=[])])[0]['blocks'][0]
        self.assertEqual((len(long['title']), len(long['rows'][0][0])), (100, 600))

    def test_duplicate_and_odd_keys(self):
        page = self.repair([self.block(), self.block(), self.block(key='Next Steps!')])[0]
        self.assertEqual([b['key'] for b in page['blocks']], ['quotes', 'quotes-2', 'next-steps'])

    def test_plain_rows_and_numbers_read_as_cells(self):
        page = self.repair([self.block(rows=['Oak sent one', 'Elm too']),
                            self.block(key='cost', type='bar', rows=[['Oak', 1200], ['Elm', 'about 900']])])[0]
        self.assertEqual(page['blocks'][0]['rows'], [['Oak sent one'], ['Elm too']])
        self.assertEqual(page['blocks'][1]['rows'], [['Oak', '1200']])

    def test_unknown_fields_and_markup_types_left_out(self):
        page = self.repair([self.block(pinned=True, checked=[0], html='<b>x</b>'), self.block(key='raw', type='html')], extra=1)[0]
        self.assertEqual(set(page), {'title', 'watch', 'blocks'})
        self.assertEqual(set(page['blocks'][0]), {'key', 'type', 'title', 'rows', 'sources'})
        self.assertEqual(len(page['blocks']), 1)

    def test_nothing_valid_left_fails(self):
        with self.assertRaises(living_watch.pages.Unusable) as error:
            self.repair([self.block(sources=[99]), self.block(type='html'), 'text', self.block(rows=[])])
        self.assertEqual(str(error.exception), 'no_blocks')
        self.assertEqual(error.exception.fixed, dict(block_not_object=1, block_no_rows=1, block_sources=1, block_type=1, source=1))
        with self.assertRaises(living_watch.pages.Unusable):
            self.repair('not a list')

    def test_retry_once_then_the_page(self):
        replies = ['Sorry, here it is: {"title": ', json.dumps(dict(title='Quotes', watch=[], blocks=[self.block()]))]
        asked = []
        app = type('A', (), {'routine_trigger_ask': lambda s, p, r: asked.append(p) or replies[len(asked) - 1]})()
        with self.assertLogs('personal-assistant', 'WARNING') as logs:
            page = living_watch.pages.generate(app, self.RECIPE, self.CONTEXT, [])
        self.assertEqual(page['blocks'][0]['key'], 'quotes')
        self.assertIn('The reply had no JSON object.', asked[1])
        self.assertIn('reason=no_json attempt=1', logs.output[0])
