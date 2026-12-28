import http.client
from contextlib import closing
import json
import re
import sqlite3
import tempfile
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import assistant as a
from machine import busy_threads, timing
from machine.app import status
from machine.store import review
from seams import flag_off, patch_everywhere  # noqa: E402
import served  # noqa: E402
from machine import speed_days  # noqa: E402


# These reviews end without a word on each message: review_who_next has its own tests (test_review_no_todo.py)
setUpModule, tearDownModule = flag_off('review_who_next')


class SlowRequests(unittest.TestCase):
    """A request over SLOW_REQUEST_SECONDS is logged with its path, action and database time, never its query or body."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.app = object.__new__(a.App)
        self.app.store, self.app.token, self.app.stop = a.Store(Path(self.temp.name) / 's.sqlite'), 'test-token', threading.Event()
        self.app.graph_dirty = threading.Event()
        self.app.owner_token = 'owner-key'
        self.app.config = {'accounts': [], 'tailscale_owner': 'owner@example.com', 'dashboard_host': 'machine.example:8443', 'port': 0, 'http_timeout': 1}

    def serve(self):
        self.app.store.READY = 0  # each request opens its own, never one a start's step left: its count is in the lines
        return served.serve(self, a)

    def slow_action(self, *_args, **_kwargs):
        with self.app.store.connect() as db:
            db.execute('SELECT 1').fetchone()
            time.sleep(0.15)
        return {'ok': True}

    def test_slow_write_names_its_holder_and_counts_suppressed_warnings(self):
        with self.app.store.connect() as db:
            db.execute('CREATE TABLE slow_write(body TEXT)')

        def holding():
            with self.app.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                db.execute('INSERT INTO slow_write(body) VALUES(?)', ('non-loggable content',))

        with patch.object(timing, '_SLOW_WRITES', {}), patch.object(timing, 'time') as clock, self.assertLogs(a.LOG, 'WARNING') as lines:
            clock.monotonic.side_effect = [10, 16, 20, 60, 70, 77, 610, 616, 1300, 1306]
            clock.thread_time.side_effect = [1, 2, 3, 4, 5, 6, 7, 9, 9, 10]
            with self.app.store.connect() as db:
                db.execute('SELECT 1').fetchone()
            for _ in range(5):
                holding()
        prefix = f'slow database write holder=holding thread={threading.current_thread().name} held=6.000s'
        self.assertEqual([r.getMessage() for r in lines.records],
                         [f'{prefix} cpu=1.000s suppressed=0 longest=0.000s slowest=0.0s none -',
                          f'{prefix} cpu=2.000s suppressed=2 longest=40.000s slowest=0.0s none -',  # of the two not logged, not the last one's 7 s
                          f'{prefix} cpu=1.000s suppressed=0 longest=0.000s slowest=0.0s none -'])

    def test_a_long_write_says_which_stretch_of_it_was_slow(self):
        with self.app.store.connect() as db:
            db.execute('CREATE TABLE slow_write(body TEXT)')

        def query(db):
            db.execute('INSERT INTO slow_write VALUES(dawdle(0.3))')

        def code(db):
            time.sleep(0.3)
            db.execute("INSERT INTO slow_write VALUES('non-loggable')")
        for work, what in ((query, 'query'), (code, 'between')):
            with patch.object(timing, '_SLOW_WRITES', {}), patch.object(timing, 'SLOW_WRITE_SECONDS', 0.2), self.assertLogs(a.LOG, 'WARNING') as lines:
                with self.app.store.connect() as db:
                    db.create_function('dawdle', 1, lambda seconds: time.sleep(seconds) or 'non-loggable')
                    db.execute('BEGIN IMMEDIATE')
                    work(db)
            self.assertRegex(lines.records[0].getMessage(), rf' slowest=0\.[3-9]s {what} test_slow_requests\.{work.__name__}:\d+$')

    def test_a_short_write_stays_quiet_and_a_request_that_holds_the_lock_is_named(self):
        with self.app.store.connect() as db:
            db.execute('CREATE TABLE slow_write(n INTEGER)')

        def requested():
            with self.app.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                db.execute('INSERT INTO slow_write VALUES(2)')

        with patch.object(timing, '_SLOW_WRITES', {}), patch.object(timing, 'time') as clock, patch.object(timing.LOG, 'warning') as warning:
            clock.monotonic.side_effect = [10, 12]
            with self.app.store.connect() as db:
                db.execute('INSERT INTO slow_write VALUES(1)')
            self.assertEqual(clock.monotonic.call_count, 2)
            warning.assert_not_called()
            clock.monotonic.side_effect = [20, 22.5]
            clock.thread_time.side_effect = [1, 2]
            timing._REQUEST_TIMING.value = {'db_wait': 0.0, 'db_held': 0.0, 'db_connections': 0}
            try:
                requested()
            finally:
                timing.close_kept(timing._REQUEST_TIMING.value)
                timing._REQUEST_TIMING.value = None
        warning.assert_called_once()
        self.assertEqual(warning.call_args.args[1], 'requested')

    def test_temp_writes_do_not_wait_on_or_take_the_main_writer_lock(self):
        with self.app.store.connect() as owner, self.app.store.connect() as reader:
            reader.execute('PRAGMA busy_timeout=0')
            reader.execute('CREATE TEMP TABLE crm_pick(n INTEGER)')
            owner.execute('BEGIN IMMEDIATE')
            with patch.object(timing, 'time') as clock, patch.object(timing.LOG, 'warning') as warning:
                reader.execute('INSERT INTO temp.crm_pick VALUES(1)')
                reader.executemany('INSERT INTO temp.crm_pick VALUES(?)', [(2,), (3,)])
                self.assertEqual(reader.execute('SELECT sum(n) FROM temp.crm_pick').fetchone()[0], 6)
                reader.commit()
            warning.assert_not_called()
            clock.monotonic.assert_not_called()
            self.assertTrue(owner.in_transaction)

    def test_service_keeps_wal_between_steps_and_reopens_after_offline_replacement(self):
        path = self.app.store.path
        wal, shm = path.with_suffix('.sqlite-wal'), path.with_suffix('.sqlite-shm')
        self.app.config['database'] = str(path)
        self.app.reply_wakes = {}
        self.assertFalse(wal.exists())  # creating a Store alone doesn't keep a connection

        def first_run(_server, _workers):
            with self.app.store.connect() as db:
                db.execute('CREATE TABLE keeper_probe(body BLOB)')
                db.execute('INSERT INTO keeper_probe VALUES(?)', (b'autocheckpoint-probe',))
                db.execute('INSERT INTO keeper_probe VALUES(zeroblob(5 * 1024 * 1024))')
            # The writer's passive autocheckpoint already copied this transaction into the main file.
            self.assertIn(b'autocheckpoint-probe', path.read_bytes())
            wal_inode, shm_inode = wal.stat().st_ino, shm.stat().st_ino
            with self.app.store.connect() as db:
                self.assertEqual(db.execute('SELECT count(*) FROM keeper_probe').fetchone()[0], 2)
            self.assertEqual((wal.stat().st_ino, shm.stat().st_ino), (wal_inode, shm_inode))

        with patch.object(self.app, '_serve', side_effect=first_run):
            self.app.serve()
        self.assertTrue(self.app.stop.is_set())
        self.assertFalse(wal.exists())
        self.assertFalse(shm.exists())

        replacement = a.Store(path.with_name('replacement.sqlite'))
        with replacement.connect() as db:
            db.execute('CREATE TABLE replacement_probe(n INTEGER)')
            db.execute('INSERT INTO replacement_probe VALUES(1)')
        replacement.path.replace(path)  # the offline import boundary leaves no live connection on the old inode
        self.app.store = a.Store(path)
        self.app.stop.clear()

        def second_run(_server, _workers):
            with self.app.store.connect() as db:
                self.assertEqual(db.execute('SELECT n FROM replacement_probe').fetchone()[0], 1)
            self.assertTrue(wal.exists())
            self.assertTrue(shm.exists())

        with patch.object(self.app, '_serve', side_effect=second_run):
            self.app.serve()
        self.assertFalse(wal.exists())
        self.assertFalse(shm.exists())

    def test_a_persons_page_over_a_third_of_a_second_says_where_the_time_went_and_nothing_else(self):
        from machine import stamps
        from machine.web import graph_page
        port, seconds = self.serve(), [0.35]

        def page(app, node, source, whose):
            with timing.phase('graph_record'), app.store.connect() as db:
                stamps.Kept(word=True).get(('team records', node), ('file', 1), lambda: time.sleep(0.02))
                stamps.Kept().get((node, 'U0SECRET1'), ('file', 1), lambda: time.sleep(0.01))  # no word of its own: never its key
                time.sleep(seconds[0])
                timing.counted(todos_kept=3)
                timing.counted(todos_kept=2)
                return {'name': db.execute("SELECT 'Secret Name'").fetchone()[0], 'kind': 'person'}

        def ask():
            c = http.client.HTTPConnection('127.0.0.1', port, timeout=20)
            c.request('GET', '/api/graph?node=email:ann@client.example', headers={'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'})
            answer = c.getresponse()
            self.assertEqual((answer.status, json.loads(answer.read())['name']), (200, 'Secret Name'))
            c.close()
        with patch.object(graph_page, 'record', page), patch.object(type(self.app), 'about_you_node', lambda app, node: False):
            with self.assertLogs(a.LOG, 'INFO') as lines:
                ask()
                end = time.monotonic() + 5
                while not any('slow page' in line for line in lines.output) and time.monotonic() < end:
                    time.sleep(0.02)
            line = next(r.getMessage() for r in lines.records if 'slow page' in r.getMessage())
            self.assertRegex(line, r'^slow page view=person total=\d+\.\d\ds cpu=\d+\.\d\ds app_cpu=[\d.]+s core_wait=[\d.]+s db_open=[\d.]+s db_connections=1 '
                                   r'owner_check=[\d.]+s graph_record=\d+\.\d\ds todos_kept=5 made=(?:team_records|other):\d+\.\d\d,(?:team_records|other):\d+\.\d\d$')  # the longest first; a busy server decides which
            seconds[0] = 0
            with self.assertNoLogs(a.LOG, 'INFO'):
                ask()
                time.sleep(0.2)

    def test_people_and_organizations_on_team_have_their_line_too(self):
        from machine.web import graph_page
        port, seconds = self.serve(), [0.35]

        def ask(part):
            c = http.client.HTTPConnection('127.0.0.1', port, timeout=20)
            c.request('GET', '/api/graph?view=team' + part, headers={'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'})
            answer = c.getresponse()
            self.assertIn('Secret Name', answer.read().decode())
            self.assertEqual(answer.status, 200)
            c.close()
        with patch.object(graph_page, 'team', lambda app, lists: time.sleep(seconds[0]) or {'people': [{'id': 'a', 'name': 'Secret Name'}]}), \
                patch.object(self.app, 'fleet', object(), create=True):
            for part, view in (('&part=lists', 'team_lists'), ('', 'team')):
                with self.assertLogs(a.LOG, 'INFO') as lines:
                    ask(part)
                    end = time.monotonic() + 5
                    while not any('slow page' in line for line in lines.output) and time.monotonic() < end:
                        time.sleep(0.02)
                line = next(r.getMessage() for r in lines.records if 'slow page' in r.getMessage())
                self.assertRegex(line, rf'^slow page view={view} total=0\.\d\ds ')
                self.assertNotIn('Secret', line)

    def test_a_question_that_finds_the_database_busy_is_skipped_and_the_finish_goes_on(self):
        store, execute, waits = self.app.store, timing.StoreConnection.execute, []
        store.config = {**store.config, 'review_who_next': True}
        store.commit_page('test', {}, [{'account_id': 'test', 'kind': 'gmail.message', 'source_id': 'test',
                                        'occurred_at': a.now(), 'title': 'Fixture', 'body': 'Fixture', 'metadata': {}, 'deleted': False}])
        claim = store.begin_analysis(['test'])
        with closing(sqlite3.connect(store.path)) as holder:
            holder.execute('BEGIN IMMEDIATE')

            def one_wait(db, sql, *args):
                if sql == 'BEGIN IMMEDIATE':
                    waits.append(execute(db, 'PRAGMA busy_timeout').fetchone()[0])
                    if len(waits) == 1:
                        execute(db, 'PRAGMA busy_timeout=20')
                    else:
                        holder.rollback()
                return execute(db, sql, *args)

            with patch.object(timing.StoreConnection, 'execute', one_wait):
                self.assertEqual(store.finish_analysis(claim['analysis_id'], 'Fixture complete'), {'status': 'complete'})
        self.assertEqual(waits[0], 4000)

    def test_finish_analysis_commits_after_its_first_lock_timeout(self):
        store = self.app.store
        store.commit_page('test', {}, [{'account_id': 'test', 'kind': 'gmail.message', 'source_id': 'test',
                                        'occurred_at': a.now(), 'title': 'Fixture', 'body': 'Fixture', 'metadata': {}, 'deleted': False}])
        claim = store.begin_analysis(['test'])
        self.assertEqual(claim['claimed'], 1)
        with closing(sqlite3.connect(store.path)) as holder:
            holder.execute('BEGIN IMMEDIATE')
            execute = timing.StoreConnection.execute

            def short_wait(db, sql, *args):
                if sql == 'BEGIN IMMEDIATE':
                    execute(db, 'PRAGMA busy_timeout=20')
                return execute(db, sql, *args)

            def release(error):
                self.assertTrue(review_busy(error))
                self.assertTrue(holder.in_transaction)
                holder.rollback()  # only release once SQLite actually returned a busy error
                return True

            review_busy = review.db_busy
            with patch.object(timing.StoreConnection, 'execute', short_wait), patch.object(review, 'db_busy', side_effect=release) as busy:
                self.assertEqual(store.finish_analysis(claim['analysis_id'], 'Fixture complete'), {'status': 'complete'})
                busy.assert_called_once()
        with store.connect() as db:
            self.assertEqual(tuple(db.execute('SELECT status,summary FROM analyses').fetchone()), ('complete', 'Fixture complete'))
            self.assertEqual(tuple(db.execute('SELECT analyzed_version,version FROM events WHERE account_id=?', ('test',)).fetchone()), (1, 1))

    def post(self, port, action, args):
        conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
        conn.request('POST', '/api/action', body=json.dumps({'action': action, 'args': args}),
                     headers={'Content-Type': 'application/json', 'Authorization': 'Bearer test-token'})
        response = conn.getresponse(); response.read(); conn.close()
        return response.status

    def slow_line(self, logged, wanted):
        """The slow-request line is written after the answer went out (its total includes writing it), so the client can
        have its answer first: wait for the server thread's line before the log capture ends."""
        deadline = time.monotonic() + 5
        while not any(wanted in l for l in logged.output) and time.monotonic() < deadline:
            time.sleep(0.01)
        return next((l for l in logged.output if wanted in l), None)

    def test_a_slow_request_logs_its_path_action_and_database_time_only(self):
        port = self.serve()
        with patch_everywhere(a, 'SLOW_REQUEST_SECONDS', 0.1), patch.object(a.App, 'action', side_effect=self.slow_action), \
                self.assertLogs(a.LOG, 'WARNING') as logged:
            self.assertEqual(self.post(port, 'notify_active', {'client': 'secretclient', 'note': 'call sam@client.example'}), 200)
            line = self.slow_line(logged, 'slow request')
        self.assertIsNotNone(line, logged.output)
        self.assertIn('method=POST path=/api/action action=notify_active', line)
        self.assertEqual({what for _, what in speed_days._waiting}, {'slow_other'})  # for the health report: only which kind
        self.assertGreaterEqual(int(line.split('db_connections=')[1]), 1)
        held = float(line.split('db_held=')[1].split('s')[0])
        self.assertGreaterEqual(held, 0.1)
        cpu, total = float(line.split(' cpu=')[1].split('s')[0]), float(line.split('total=')[1].split('s')[0])
        self.assertLess(cpu, total)  # the action slept: its thread's CPU is apart from its total
        self.assertRegex(line, r' app_cpu=\d+\.\ds core_wait=\d+\.\ds ')  # the whole service's, and no processor free
        self.assertNotIn('sam@client.example', '\n'.join(logged.output))
        self.assertNotIn('secretclient', '\n'.join(logged.output))

    def test_a_busy_thread_gives_way_to_a_request_within_a_millisecond(self):
        before = sys.getswitchinterval()
        self.addCleanup(sys.setswitchinterval, before)
        sys.setswitchinterval(0.005)  # Python's own: a request's every database read waited that long beside a busy thread
        self.serve()
        until = time.monotonic() + 10  # its port is open a moment before
        while sys.getswitchinterval() > 0.004 and time.monotonic() < until:
            time.sleep(0.01)
        self.assertAlmostEqual(sys.getswitchinterval(), 0.001)

    def test_a_query_stays_out_of_the_log(self):
        port = self.serve()
        with patch_everywhere(a, 'SLOW_REQUEST_SECONDS', 0.1), patch.object(a.App, 'graph_find', side_effect=self.slow_action), \
                self.assertLogs(a.LOG, 'WARNING') as logged:
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
            conn.request('GET', '/api/graph?q=sam@client.example', headers={'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'})
            response = conn.getresponse(); response.read(); conn.close()
            line = self.slow_line(logged, 'slow request method=GET path=/api/graph action=-')
        self.assertEqual(response.status, 200)
        self.assertIsNotNone(line, logged.output)
        self.assertNotIn('sam@client.example', '\n'.join(logged.output))

    @unittest.skipUnless(Path('/proc/self/task').exists() and Path('/proc/self/schedstat').exists(), 'Linux counts it per thread')
    def test_a_slow_request_names_the_background_work_that_kept_the_service_busy(self):
        """A to-do list that needs 1.4 s took 18.5 s beside work nothing named. It is named by the word its thread was
        started with and a worker's step, never by the account it is for."""
        port, stop, steps = self.serve(), threading.Event(), timing.StepCpu('history')

        def busy_for(seconds):
            until = time.thread_time() + seconds
            while time.thread_time() < until:
                sum(range(500))

        def counting():
            steps.begin()
            while not stop.is_set():
                with steps.step('mail'):
                    busy_for(0.1)

        def collector(account):
            busy_for(0.2)
        threading.Thread(target=counting, name='history', daemon=True).start()
        self.addCleanup(stop.set)
        busy_threads._pictures.clear()

        def waits(*_args, **_kwargs):
            threading.Thread(target=collector, args=('sam@client.example',), daemon=True).start()
            time.sleep(1.5)
            return {'ok': True}
        with patch_everywhere(a, 'SLOW_REQUEST_SECONDS', 0.1), patch.object(a.App, 'action', side_effect=waits), self.assertLogs(a.LOG, 'WARNING') as logged:
            self.post(port, 'notify_active', {})
            line = self.slow_line(logged, 'slow request')
        busy = dict(x.rsplit(':', 1) for x in line.split(' busy=')[1].split(' ')[0].split(','))
        self.assertGreaterEqual(float(busy['history/mail']), 0.1, line)  # how much depends on the computer
        self.assertGreaterEqual(float(busy['ended']), 0.1, line)  # the collector is over by then
        self.assertRegex(line, r' read=\d+MB busy=\S+ app_wait=\d+\.\ds')
        self.assertNotIn('sam', line)

    def test_a_slow_list_says_which_part_took_what(self):
        """Beside its seconds: what it computed, read from the disk, had back from swap; never what was in it."""
        self.app.status_kept(20)
        with patch.object(status, 'LIST_SLOW', 0.2), patch.object(type(self.app.store), 'promises', side_effect=lambda *_: time.sleep(0.3) or []), \
                self.assertLogs(a.LOG, 'INFO') as logged:
            self.app.__dict__.pop('_status_kept', None)
            self.app.status_kept(20)
        line = next(x for x in logged.output if 'to-do list built slowly' in x)
        self.assertRegex(line, r'seconds=\d+\.\ds cpu=\d+\.\ds read=\d+MB faults=\d+ no_core=\d+\.\ds swapped=\d+MB parts=promises:0\.[3-9]/0\.\d/\d+/\d+,')

    @unittest.skipUnless(Path('/proc/self/task').exists() and Path('/proc/self/schedstat').exists(), 'Linux counts it per thread')
    def test_requests_answered_meanwhile_are_told_apart_from_other_work_that_ended(self):
        """A page's other requests and a job that finished both used to be one word, "ended"."""
        port = self.serve()

        def busy_for(seconds):
            until = time.thread_time() + seconds
            while time.thread_time() < until:
                sum(range(500))

        def action(name, *_args, **_kwargs):
            if name == 'notify_active':
                other = threading.Thread(target=self.post, args=(port, 'notify_seen', {}), daemon=True)
                job = threading.Thread(target=busy_for, args=(0.2,), daemon=True)
                other.start(); job.start(); other.join(); job.join()
                time.sleep(0.3)  # the other request's thread is over
            else:
                busy_for(0.4)
            return {'ok': True}
        busy_threads._pictures.clear()
        with patch_everywhere(a, 'SLOW_REQUEST_SECONDS', 0.1), patch.object(a.App, 'action', side_effect=action), self.assertLogs(a.LOG, 'WARNING') as logged:
            self.post(port, 'notify_active', {})
            deadline = time.time() + 10
            while not (lines := [x for x in logged.output if 'slow request' in x and 'notify_active' in x]) and time.time() < deadline:
                time.sleep(0.02)
        busy = dict(x.rsplit(':', 1) for x in lines[0].split(' busy=')[1].split(' ')[0].split(','))
        self.assertGreaterEqual(float(busy['ended/requests']), 0.35, lines[0])
        self.assertGreaterEqual(float(busy['ended']), 0.15, lines[0])
        self.assertLess(float(busy['ended']), 0.35, lines[0])

    def test_a_part_that_comes_twice_is_added_up_and_nothing_is_timed_outside(self):
        busy_threads.part('nobody times this')
        with busy_threads.Parts() as parts:
            for name in ('cards', 'rest', 'cards'):
                busy_threads.part(name); time.sleep(0.05)
        self.assertGreaterEqual(parts.took['cards'][0], 0.1)
        self.assertEqual(set(parts.took), {'start', 'cards', 'rest'})
        self.assertIsNone(busy_threads._parts.going)

    def test_a_thread_is_named_by_a_fixed_word(self):
        for name, word in {'Thread-12 (graph_worker)': 'graph_worker', 'history': 'history', 'Thread-3': 'thread', 'sync-17': 'sync', '9': 'other'}.items():
            self.assertEqual(busy_threads._word(name), word)

    def test_every_graph_request_is_named_by_a_fixed_word_and_the_first_after_a_start_or_a_build(self):
        """Eleven slow Graph requests within four seconds said nothing about which kind they were: a search, a dialog or the
        owner's own record."""
        port, own = self.serve(), 'secretclient'
        words = {f'/api/graph?q={own}&kind=org': 'search_page', f'/api/graph?q={own}': 'search', '/api/graph?view=projects': 'pick_project', '/api/graph?part=pick': 'pick_lists',
                 f'/api/graph?node=note:{own}': 'note', f'/api/graph?node=project:{own}': 'project', f'/api/graph?node=project:{own}&part=head': 'project_head',
                 f'/api/graph/timeline?node=org:{own}': 'org_timeline', '/api/graph/list?list=people': 'list_people', '/api/graph/list?list=projects_done&ids=1': 'list_projects_done_ids',
                 f'/api/graph/list?list={own}': 'list', '/api/graph?part=lists': 'mine_lists', '/api/graph': 'mine'}

        def line(path):
            with patch_everywhere(a, 'SLOW_REQUEST_SECONDS', 0), self.assertLogs(a.LOG, 'WARNING') as logged:
                conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
                conn.request('GET', path, headers={'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'})
                conn.getresponse().read(); conn.close()
                found = self.slow_line(logged, 'slow request method=GET path=/api/graph')
            self.assertNotIn(own, found)
            return re.search(r' view=(\S+)( first=\w+)?', found).groups()
        with patch.dict(timing._ANSWERED, clear=True), patch.object(a.App, 'about_you_node', return_value=False):
            for path, word in words.items():
                with self.subTest(word):
                    self.assertEqual([line(path), line(path)], [(word, ' first=start'), (word, None)])
            timing.graph_built()
            self.assertEqual([line('/api/graph'), line('/api/graph'), line('/api/graph?view=projects')],
                             [('mine', ' first=build'), ('mine', None), ('pick_project', ' first=build')])
        with patch.object(a.App, 'about_you_node', return_value=True), patch.object(a.App, 'about_you', return_value={}), patch.object(a.App, 'contact_shareable', return_value=False):
            self.assertEqual(line(f'/api/graph?node=email:{own}')[0], 'about_you')

    def test_a_slow_graph_page_says_which_kind_of_page_and_what_took_long_never_whose(self):
        port = self.serve()
        slow = lambda *args, **kwargs: time.sleep(0.15) or {'id': 'org:client.example', 'kind': 'org', 'recent': []}  # noqa: E731
        with patch_everywhere(a, 'SLOW_REQUEST_SECONDS', 0.1), patch.object(a.App, 'graph_action', side_effect=slow), \
                patch.object(a.App, 'about_you_node', return_value=False), self.assertLogs(a.LOG, 'WARNING') as logged:
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
            conn.request('GET', '/api/graph?node=org:client.example', headers={'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'})
            conn.getresponse().read(); conn.close()
            line = self.slow_line(logged, 'slow request method=GET path=/api/graph')
        self.assertRegex(line or '', r' view=org .*graph_record=0\.[1-9]s')
        self.assertNotIn('client.example', line)

    def test_a_fast_request_logs_nothing(self):
        port = self.serve()
        with patch.object(a.App, 'action', return_value={'ok': True}), patch.object(a.LOG, 'warning') as warning:
            self.assertEqual(self.post(port, 'notify_active', {}), 200)
        self.assertFalse([c for c in warning.call_args_list if 'slow request' in str(c)])

    def test_a_slow_list_names_the_explanations_check_and_roughly_what_it_loaded(self):
        from machine.graph import core as graph
        from machine.knowledge import core as knowledge
        from machine.store import card_explanations
        with self.app.store.connect() as db:
            graph.ensure(db)
            db.execute("INSERT INTO projects(id,name,visibility,created_at) VALUES(7,'Secret plan','only_you','2026-12-01')")
            db.executemany("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,7,'owner','2026-12-01')", [(n,) for n in range(1, 138)])

        def attach(store, cards):
            with store.connect() as db:
                self.assertTrue(knowledge.held_check(db, 'work', few=True)({'id': 5, 'kind': 'gmail.message', 'account_id': 'x', 'metadata': {}}))
            time.sleep(0.15)
        self.app.talk_ready = lambda: False
        self.addCleanup(speed_days._waiting.clear)  # the slow list it notes is this test's own
        port = self.serve()
        with patch_everywhere(a, 'SLOW_REQUEST_SECONDS', 0.1), patch.object(a.App, 'action', lambda *args, **k: {'suggestions': []}), \
                patch.object(card_explanations, 'attach', attach), self.assertLogs(a.LOG, 'WARNING') as logged:
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=20)
            conn.request('GET', '/api/status', headers={'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'})
            conn.getresponse().read(); conn.close()
            line = self.slow_line(logged, 'slow request method=GET path=/api/status') or ''
        self.assertRegex(line, r' status_explained=0\.[1-9]s .*only_you=100_1000 ')
        self.assertIn(' only_you_load=', line)
        self.assertNotIn('137', line)  # a class, never the number
        self.assertNotIn('Secret', line)

    def test_the_size_classes(self):
        for n, word in ((0, 'under_100'), (99, 'under_100'), (100, '100_1000'), (1000, '1000_10000'), (9999, '1000_10000'), (10_000, 'over_10000')):
            self.assertEqual(timing.sizes({'loaded': {'only_you': n}}), f' only_you={word}')
        self.assertEqual(timing.sizes({}), '')

    def test_warm_status_never_queues_behind_the_database_watch(self):
        from machine import timing
        port = self.serve()
        headers = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'}

        def poll(timeout=3):
            with closing(http.client.HTTPConnection('127.0.0.1', port, timeout=timeout)) as conn:
                conn.request('GET', '/api/status', headers=headers)
                return json.load(conn.getresponse())

        before = poll(timeout=30)  # the first, cold one builds the status in full: only the warm ones below are timed
        self.assertTrue(timing.aside_settled())
        seen, release = threading.Event(), threading.Event()
        mark = self.app.status_mark

        def hold_mark(*args):
            seen.set()
            release.wait(8)
            return mark(*args)

        with patch.object(self.app, 'status_mark', side_effect=hold_mark):
            try:
                self.assertEqual(poll()['suggestions'], before['suggestions'])
                self.assertTrue(seen.wait(5), 'the refresh checks the mark on the side')
                # Another tab opens while that check holds the condition, before the refresh even reaches the build.
                self.assertEqual(poll()['suggestions'], before['suggestions'])
            finally:
                release.set()
                self.assertTrue(timing.aside_settled())

    def test_a_request_reads_the_fleet_directory_once(self):
        """The Fleet tab asked for the Fleet directory some 400 times per answer, a database connection each (db_connections
        420 in the slow-request line, most of 10 s): once per request now, each caller with its own copy, and read again
        after this request saves a new one. Outside a request every read goes to the database, as before."""
        from machine.fleet import core as fleet
        box = object.__new__(fleet.Fleet)
        box.connect = self.app.store.connect
        with self.app.store.connect() as db:
            db.execute('CREATE TABLE IF NOT EXISTS fleet_meta(key TEXT PRIMARY KEY,value TEXT NOT NULL)')
        one = {'fleets': [{'id': 'f1', 'kind': 'work'}]}
        box.set_meta('directory', one)
        a._REQUEST_TIMING.value = timing = {'db_wait': 0.0, 'db_held': 0.0, 'db_connections': 0}
        self.addCleanup(setattr, a._REQUEST_TIMING, 'value', None)
        for _ in range(50):
            self.assertEqual(box.fleets(), {'f1': {'id': 'f1', 'kind': 'work'}})
        self.assertEqual(timing['db_connections'], 1)
        box.meta('directory')['fleets'].clear()  # a caller changing its copy changes nobody else's
        self.assertEqual(box.meta('directory'), one)
        two = {'fleets': [{'id': 'f1', 'kind': 'work'}, {'id': 'f2', 'kind': 'family'}]}
        box.set_meta('directory', two)
        self.assertEqual(box.meta('directory'), two)
        a._REQUEST_TIMING.value = None
        with self.app.store.connect() as db:
            db.execute("UPDATE fleet_meta SET value=? WHERE key='directory'", (json.dumps(one),))
        self.assertEqual(box.meta('directory'), one)

    def test_database_time_outside_a_request_is_not_counted(self):
        with self.app.store.connect() as db:
            db.execute('SELECT 1')
        self.assertIsNone(getattr(a._REQUEST_TIMING, 'value', None))


if __name__ == '__main__':
    unittest.main()
