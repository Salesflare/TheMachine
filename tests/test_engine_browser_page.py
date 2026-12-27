"""View in Machine browser after runs of our own engine: which page a to-do's steps lead back to. The real tool in a headless
Chromium of its own (tests/engine_pages.py), through the gate, into the to-do's own recorded steps."""
import datetime as dt
import itertools
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]

import machine.browser as app_browser  # noqa: E402
import machine.main as machine_main  # noqa: E402
import test_engine_browser as engine  # noqa: E402
import timeutil  # noqa: E402
from machine.engine import tools  # noqa: E402
from machine.engine.tools import browser, browser_owner, browser_start  # noqa: E402
from machine.runs import preparation_state  # noqa: E402


class PageOfATodo(unittest.TestCase):
    setUpClass, tearDownClass = classmethod(engine.Pages.setUpClass.__func__), classmethod(engine.Pages.tearDownClass.__func__)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, {'accounts': [], 'browser_cdp_url': self.place.base}
        self.sid, self.clock, self.calls = self.todo('one'), itertools.count(1), itertools.count(1)
        for patch in (mock.patch.object(tools, 'MODULES', [browser]), mock.patch.object(browser_start, 'place', lambda config: self.place),
                      mock.patch.object(browser_owner, 'Owner', lambda config: lambda: False)):
            patch.start()
            self.addCleanup(patch.stop)
        self.addCleanup(self.close_all)

    def close_all(self):
        for target, url in browser_start.browser_cdp.pages(self.place.base):
            if self.origin in url:
                browser_start.browser_cdp.close_tab(self.place.base, target)

    def todo(self, name):
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': name, 'kind': 'gmail.message', 'occurred_at': timeutil.now(), 'title': name, 'body': name, 'metadata': {}, 'deleted': False}])
        with self.store.connect() as db:
            event = db.execute('SELECT max(id) FROM events').fetchone()[0]
        return self.store.suggest('task', 'Do ' + name, 'I can.', [event])['id']

    def stamp(self):
        return (dt.datetime(2026, 12, 27, 14, 0, tzinfo=dt.timezone.utc) + dt.timedelta(seconds=next(self.clock))).isoformat()

    def act(self, name, args):
        with self.store.connect() as db:
            return {'preparation_tool_intent': preparation_state.insert_call, 'preparation_tool_result': preparation_state.tool_result}[name](db, args, self.stamp()) and {'active': True}

    def run_of(self, sid=None):
        """A run of the to-do, going on in the session of the ones before."""
        sid = sid or self.sid
        with self.store.connect() as db:
            before = db.execute('SELECT session_job_id FROM preparation_runs WHERE suggestion_id=?', (sid,)).fetchone()
            job = f'{next(self.calls):032x}'
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'running',?)", (job, sid, before[0] if before else job, self.stamp()))
        return SimpleNamespace(job=job, session=job, kind=SimpleNamespace(name='preparation', session='s-', tools=('browser',)), config={'openclaw': '/nowhere/openclaw', 'own_loop_browser': True,
                               'browser_downloads': str(self.files)}, config_path='', stopped=False, connect=self.store.connect, act=self.act,
                               told=tuple(self.origin + path for path in ('/form', '/files', '/next', '/plain', '/draft', '/tabs', '/big')))

    def do(self, run, **args):
        said = tools.call(run, f'c{next(self.calls)}', 'browser', json.dumps({k: v for k, v in args.items() if v is not None}))
        self.assertNotIn('"error"', said[:9])
        return said

    def other(self, run, tool):
        step = {'job_id': run.job, 'call_id': f'c{next(self.calls)}'}
        self.act('preparation_tool_intent', {**step, 'tool': tool, 'params': {'action': 'x'}})
        self.act('preparation_tool_result', {**step, 'result': {'content': [{'type': 'text', 'text': 'words'}]}})

    def end(self, run, status='ok'):
        browser.over(run, blocked=status == 'blocked').join(20)
        with self.store.connect() as db:
            db.execute('UPDATE preparation_runs SET status=?,finished_at=? WHERE job_id=?', (status, self.stamp(), run.job))

    def page(self, sid=None):
        with self.store.connect() as db:
            return app_browser.task_page(db, sid or self.sid)

    def live(self, run):
        with self.store.connect() as db:
            return app_browser.run_tab(db, run.job)

    def show(self, sid=None):
        """What View in Machine browser brings to the front: (its answer, the tab)."""
        with mock.patch.object(machine_main.App, 'signin_tabs', lambda app: [{'id': i, 'url': u} for i, u in browser_start.browser_cdp.pages(self.place.base)]), \
                mock.patch('browser_viewer.focus', return_value='https://x') as focus:
            said = self.app.browser_show(sid or self.sid)
        return said, focus.call_args and focus.call_args.kwargs['target']

    def ref(self, run, words):
        return engine.Pages.ref(SimpleNamespace(b=run.browser, fail=self.fail), words)

    def worked(self):
        """The first run: it filled in a form, whose tab stays."""
        run = self.run_of()
        self.do(run, action='open', url=self.origin + '/form')
        self.do(run, action='act', kind='type', ref=self.ref(run, '"Full name"'), text='Ada')
        tab = run.browser.tab.target
        self.end(run)
        return tab

    def test_a_second_run_that_ends_with_a_look_elsewhere(self):
        for name in ('its id', 'its short name', None):  # how the model names the tab it goes on in
            with self.subTest(name=name):
                self.sid = self.todo(f'todo {name}')
                first = self.worked()
                run = self.run_of()
                self.other(run, 'read')
                self.do(run, action='snapshot', targetId=first)
                named = {'its id': first, 'its short name': 't1'}.get(name)
                self.do(run, action='navigate', url=self.origin + '/files', targetId=named)
                self.do(run, action='download', ref=self.ref(run, 'Get the report'), targetId=named)
                self.do(run, action='snapshot', targetId=named)
                self.do(run, action='tabs')
                self.do(run, action='act', kind='click', ref=self.ref(run, 'Add a file'), targetId=named)
                for fn in ('() => 1', '() => document.title'):
                    self.do(run, action='act', kind='evaluate', fn=fn, targetId=named)
                self.do(run, action='act', kind='batch', actions=[{'kind': 'wait', 'timeMs': 50}, {'kind': 'press', 'key': 'End'}], targetId=named)
                self.other(run, 'memory_search')
                self.assertEqual(self.live(run)[0], first)
                self.do(run, action='open', url=self.origin + '/next')
                self.assertEqual(self.page()['url'], self.origin + '/next')  # while it works: where it is
                self.assertEqual(self.live(run)[0], run.browser.tab.target)
                self.other(run, 'assistant_signals')
                self.end(run)
                page = self.page()  # what it only read is closed; what it worked in is there, as it left it
                self.assertEqual((page['target'], page['url'], page['worked']), (first, self.origin + '/files', True))
                self.assertEqual(self.show(), ({'shown': True, 'opened': False, 'site': mock.ANY, 'view': None}, first))
                self.close_all()

    def test_short_names_are_of_one_run_only(self):
        one = self.run_of()
        self.do(one, action='open', url=self.origin + '/form')  # t1 there
        self.do(one, action='act', kind='type', ref=self.ref(one, '"Full name"'), text='Ada')
        self.do(one, action='open', url=self.origin + '/draft')  # t2 there
        self.do(one, action='act', kind='evaluate', fn='() => 1')
        draft = one.browser.tab.target
        self.end(one)
        two = self.run_of()
        self.do(two, action='snapshot', targetId=draft)  # t1 here
        self.do(two, action='act', kind='evaluate', fn='() => 2', targetId='t1')
        self.assertEqual(self.live(two)[0], draft)
        self.end(two)
        self.assertEqual((self.page()['target'], self.page()['url']), (draft, self.origin + '/draft'))

    def test_a_run_that_never_got_to_its_page_leaves_the_one_before(self):
        first = self.worked()
        run = self.run_of()
        self.assertIn('is not a tab this task opened', self.do(run, action='snapshot', targetId='t1'))  # the name it read in its history
        self.assertEqual((self.page()['target'], self.page()['url']), (first, self.origin + '/form'))
        self.act('preparation_tool_intent', {'job_id': run.job, 'call_id': 'open now', 'tool': 'browser', 'params': {'action': 'snapshot', 'targetId': first}})  # no answer yet
        self.assertEqual(self.show()[1], first)

    def test_a_long_page_and_a_tab_the_page_opened(self):
        run = self.run_of()
        self.do(run, action='open', url=self.origin + '/tabs')
        self.do(run, action='act', kind='click', ref=self.ref(run, 'Pop up'))
        pop = run.browser.tab.target
        self.do(run, action='act', kind='click', ref=self.ref(run, 'Press'))
        self.assertEqual(self.live(run)[0], pop)
        with mock.patch('machine.engine.gate.JOURNAL', 300):  # its words don't fit in the to-do's steps
            self.do(run, action='navigate', url=self.origin + '/big')
        self.end(run, 'blocked')
        self.assertEqual((self.page()['target'], self.page()['url']), (pop, self.origin + '/big'))
        again = self.run_of()
        self.assertIn('# Big', self.do(again, action='snapshot', targetId=pop))  # the next run may go on in it
        self.end(again)

    def test_a_click_that_opened_a_tab_before_the_page_was_read(self):
        run = self.run_of()
        self.do(run, action='open', url=self.origin + '/tabs')
        self.do(run, action='act', kind='evaluate', fn='() => 1')
        first = run.browser.tab.target
        self.end(run)
        run = self.run_of()
        for args in ({'action': 'snapshot', 'targetId': 't1'}, {'action': 'navigate', 'url': 'back', 'targetId': 't1'}, {'action': 'tabs'}):
            self.do(run, **args)
        self.do(run, action='act', kind='click', name='Pop up', targetId='t1')
        pop = run.browser.tab.target
        self.assertNotEqual(pop, first)
        for _ in range(2):
            self.do(run, action='act', kind='evaluate', fn='() => 1')
        self.do(run, action='open', url=self.origin + '/next')
        self.end(run)
        self.assertEqual((self.page() or {}).get('target'), pop)

    def test_never_another_tab_on_that_address(self):
        run = self.run_of()
        self.do(run, action='open', url=self.origin + '/next')
        own = run.browser.tab.target
        self.end(run)  # only read, so closed
        theirs = browser_start.browser_cdp.open_tab(self.place.base, self.origin + '/next')  # the owner's, or another task's
        for _ in range(100):
            if any(target == theirs and url == self.origin + '/next' for target, url in browser_start.browser_cdp.pages(self.place.base)):
                break
            timeutil.time.sleep(0.05)
        said, tab = self.show()
        self.assertTrue(said['opened'])
        self.assertNotIn(tab, (theirs, own))
        said, again = self.show()
        self.assertEqual((said['opened'], again), (False, tab))  # not one more each time

    def test_what_is_kept_beside_the_words(self):
        first = self.worked()
        run = self.run_of()
        self.do(run, action='snapshot', targetId=first)
        with self.store.connect() as db:
            rows = db.execute("SELECT * FROM preparation_calls WHERE job_id=? AND tool='browser'", (run.job,)).fetchall()
            self.assertEqual(json.loads(rows[0]['result'])['stands'], {'tab': {'targetId': first, 'url': self.origin + '/form', 'title': 'Form', 'worked': False, 'stays': True}, 'open': [first]})
            self.assertNotIn('stands', preparation_state.result_shown(dict(rows[0])))  # nor in what the next run reads
        self.end(run)


class BeforeTheEngineSaidSo(unittest.TestCase):
    """Runs recorded by an app before this one."""
    def test_an_answer_with_two_tabs_names_the_new_one(self):
        said = 'Done.\nIt opened a new tab, t2:\n---\n{"targetId": "B", "url": "https://a.example/2"}\n<<<END\nwords\n---\n{"targetId": "A", "url": "https://a.example/1"}\n<<<END'
        self.assertEqual(app_browser.browser_result({'tool': 'browser', 'result': json.dumps({'content': [{'type': 'text', 'text': said}]})})['targetId'], 'B')


if __name__ == '__main__':
    unittest.main()
