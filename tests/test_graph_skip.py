"""A graph build only when something it reads changed (graph_setup.unchanged, App.graph_build keep), and a setup that writes,
and takes the write lock, only for what changed: the graph comes out the same as a full build's, row for row."""
import re
import sqlite3
import time
import unittest
from unittest.mock import patch

from machine.graph import core as graph
import graph_golden
import machine.app.graph_actions as graph_actions
import machine.main as machine_main
from machine.graph import follow, setup as graph_setup
import test_graph as tg
from test_graph import CONFIG, NOW, chat, mail

SETTINGS = {**CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'test', 'dims': 4}}
# What a build may read without a counter of its own: SQLite's and JSON's own, the counters themselves, and events,
# counted by events_shared (what a message shows, not the review's bookkeeping on it)
UNCOUNTED = {'sqlite_master', 'json_each', 'json_tree', 'pragma_table_info', 'data_stamps', 'graph_edits', 'events',
             'graph_identifiers',  # derived from graph_nodes by its triggers
             'graph_parted', 'graph_lists', 'graph_who_due', 'graph_about'}  # what a build left, and what changed since the last build (machine/graph/part.py): follows the inputs' own changes


def meeting(days_ago, *emails):
    n = next(tg.counter)
    return {'account_id': 'work', 'source_id': f'c{n}', 'kind': 'calendar.event', 'occurred_at': tg.at(days_ago), 'title': 'Planning',
            'body': '', 'deleted': False, 'metadata': {'attendees': [{'email': 'sam@acme.com', 'self': True},
                                                                    *({'email': e, 'displayName': e.split('@')[0].title()} for e in emails)]}}


class Skip(unittest.TestCase):
    setUp, add, build, node = tg.Graph.setUp, tg.Graph.add, tg.Graph.build, tg.Graph.node

    def fixture(self):
        self.add(mail(30, 'Kim Lee (Initech) <kim@initech.example>', 'sam@acme.com', thread='deal'),
                 mail(29, 'Sam <sam@acme.com>', 'Kim Lee <kim@initech.example>, Bo Park <bo@initech.example>', ('SENT',), thread='deal'),
                 mail(12, 'Ann Bell <ann@client.example>', 'Sam <sam@acme.com>', cc='Kim Lee <kim@initech.example>'),
                 mail(11, 'Sam Owner <sam@home.example>', 'ann@client.example', ('SENT',)),  # an alias the owner sends from
                 mail(5, 'News <newsletter@shop.example>', 'sam@acme.com', ('CATEGORY_PROMOTIONS', 'INBOX')),
                 chat(4, '00000000002', 'Pat Moss'), chat(3, '00000000002', 'Pat Moss', mine=True),
                 meeting(2, 'kim@initech.example', 'ann@client.example'))

    def traced(self, db, run):
        """run() with every statement on db: (its result, the statements)."""
        sql = []
        db.set_trace_callback(sql.append)
        try:
            return run(), sql
        finally:
            db.set_trace_callback(None)

    def copy(self):
        """The database as it is now, in a second file (a full build runs there)."""
        path = self.store.path.with_name('full.sqlite')
        with self.store.connect() as db, sqlite3.connect(path) as out:
            db.backup(out)
        self.addCleanup(lambda: path.unlink(missing_ok=True))
        return path

    def rows(self, path):
        with sqlite3.connect(path) as db:
            found = graph_golden.rows(db)
            found['own_addresses'] = sorted(db.execute('SELECT address,sources,state,reason FROM own_addresses').fetchall())
            found['graph_state'] = [r[:1] for r in db.execute('SELECT built_at FROM graph_state')]
        return found

    def full_and_incremental(self):
        """The same database built both ways: a full build (the setup's checks and writes under the write lock throughout,
        as every build once was) in a copy, and the build as the worker runs it here. Their rows."""
        full = self.copy()
        with machine_main.Store(full).connect() as db:
            db.isolation_level = None
            graph._build(db, SETTINGS, NOW.isoformat(), locked=True)
        summary = self.build()
        self.assertEqual(self.rows(full), self.rows(self.store.path))
        return summary

    def test_a_full_build_and_the_incremental_path_make_the_same_graph(self):
        self.fixture()
        self.build()
        self.full_and_incremental()  # nothing changed
        # new mail, a new address the owner sends from (their addresses change), a name the owner gave someone
        self.add(mail(1, 'Sam Lee <sam@side.example>', 'bo@initech.example', ('SENT',)), mail(0, 'Bo Park <bo@initech.example>', 'sam@acme.com'))
        with self.store.connect() as db:
            graph.rename(db, 'email:ann@client.example', 'Ann Bell-Moss', NOW.isoformat())
        self.full_and_incremental()

    def test_a_build_with_nothing_to_set_up_takes_the_write_lock_only_to_publish(self):
        self.fixture()
        self.build()
        with self.store.connect() as db:
            db.isolation_level = None
            _, sql = self.traced(db, lambda: graph.build(db, SETTINGS, NOW.isoformat()))
        self.assertEqual([s for s in sql if s.startswith('BEGIN IMMEDIATE')], ['BEGIN IMMEDIATE'])
        self.assertFalse([s for s in sql[:sql.index('BEGIN IMMEDIATE')]  # its own temp tables are no write to the store
                          if re.match(r'\s*(INSERT|UPDATE|DELETE|REPLACE|CREATE TRIGGER)', s, re.I)
                          and not re.match(r'\s*(INSERT(\s+OR\s+\w+)?\s+INTO|UPDATE|DELETE\s+FROM|REPLACE\s+INTO)\s+temp\.', s, re.I)])

    def test_a_build_reads_only_what_its_mark_counts(self):
        self.fixture()
        self.build()
        with self.store.connect() as db:
            db.isolation_level = None
            _, sql = self.traced(db, lambda: graph.build(db, SETTINGS, NOW.isoformat()))
        read = {t.lower() for s in sql for t in re.findall(r'\b(?:FROM|JOIN)\s+(?!temp\.)([A-Za-z_]\w*)', s)}  # temp.x: the build's own scratch, no input
        self.assertGreater(len(read), 10, 'the tables a build reads')
        self.assertEqual(read - set(graph_setup.GRAPH_INPUTS) - UNCOUNTED, set(), 'add these to graph_setup.GRAPH_INPUTS')

    def test_unchanged_until_something_a_build_reads_changes(self):
        self.fixture()
        mark = self.build()['mark']
        with self.store.connect() as db:
            self.assertTrue(graph_setup.unchanged(db, mark))
            db.execute('UPDATE events SET ingested_at=ingested_at')  # the review's bookkeeping on a message: not read by a build
            db.commit()
            self.assertTrue(graph_setup.unchanged(db, mark))
            self.assertFalse(graph_setup.unchanged(db, None))
        self.add(mail(0, 'Kim Lee <kim@initech.example>', 'sam@acme.com'))  # a new message
        with self.store.connect() as db:
            self.assertFalse(graph_setup.unchanged(db, mark))
        mark = self.build()['mark']
        with self.store.connect() as db:
            self.assertTrue(graph_setup.unchanged(db, mark))
            graph.rename(db, 'email:kim@initech.example', 'Kimberly Lee', NOW.isoformat())  # the owner's edit
            db.commit()
            self.assertFalse(graph_setup.unchanged(db, mark))

    def test_a_mail_that_comes_in_while_the_signals_are_read_is_never_counted_as_read(self):
        self.fixture()
        real = graph._signals

        def signals(db, horizon, *rest):
            found = real(db, horizon, *rest)
            self.add(mail(0, 'Kim Lee <kim@initech.example>', 'sam@acme.com'))  # after the read, before the build's snapshot
            return found
        for first in (True, False):  # the first build ever (its counters made only now) and a later one
            with patch.object(graph, '_signals', signals):
                mark = self.build()['mark']
            with self.store.connect() as db:
                self.assertFalse(graph_setup.unchanged(db, mark), first)  # the next build reads it, not skips it
        mark = self.build()['mark']
        with self.store.connect() as db:
            self.assertTrue(graph_setup.unchanged(db, mark))

    def test_the_worker_skips_a_timed_build_only_while_nothing_changed(self):
        self.fixture()
        self.app.config = SETTINGS
        built = self.app.graph_build()
        self.assertIn('people', built)
        self.assertEqual(self.app.graph_build(keep=True), {'skipped': True})
        self.assertIn('people', self.app.graph_build())  # an edit's build (no keep) always builds
        self.add(mail(0, 'Kim Lee <kim@initech.example>', 'sam@acme.com'))
        self.assertIn('people', self.app.graph_build(keep=True))  # new mail
        self.assertEqual(self.app.graph_build(keep=True), {'skipped': True})
        self.app.config = {**SETTINGS, 'owner_name': 'Sam Owner'}  # a setting
        self.assertIn('people', self.app.graph_build(keep=True))
        later = time.monotonic() + graph_actions.GRAPH_KEEP_SECONDS + 1
        with patch.object(graph_actions.time, 'monotonic', return_value=later):  # an hour on: time alone changes a graph
            self.assertIn('people', self.app.graph_build(keep=True))

    def test_new_profiles_are_built_by_the_timed_rebuild(self):
        self.fixture()
        self.app.config = SETTINGS
        self.app.graph_build()
        self.assertEqual(self.app.graph_build(keep=True), {'skipped': True})
        with self.store.connect() as db:
            graph.enrichment.save(db, 'initech.example', 'found', {'name': 'Initech', 'industry': 'Software'}, NOW.isoformat())
        self.assertIn('people', self.app.graph_build(keep=True))  # the enrichment worker no longer asks: the timed one shows it
        self.assertEqual(self.node('org:initech.example')['about'].split(',')[0], 'Software')

    def test_the_worker_builds_every_half_hour_and_at_once_after_an_edit(self):
        """Timed rebuilds GRAPH_EVERY_SECONDS apart, whatever profiles come in meanwhile; an owner's edit (graph_dirty)
        builds within the minute's check, never kept."""
        clock, builds, edit_at = [0.0], [], 700

        class Dirty:  # graph_dirty, on a clock that moves on by each wait
            flag = False
            def wait(self, timeout):
                clock[0] += max(timeout, 1)
                if clock[0] >= edit_at and not any(not k for _, k in builds):
                    self.flag = True  # the owner edits a person at about 12 minutes
                return self.flag
            def set(self): self.flag = True
            def clear(self): self.flag = False
            def is_set(self): return self.flag
            def is_set(self): return self.flag

        app = self.app
        app.graph_dirty, app.stop = Dirty(), type('S', (), {'is_set': lambda s: clock[0] > 2 * graph_actions.GRAPH_EVERY_SECONDS + 200,
                                                             'wait': lambda s, t: False})()
        app.graph_freshness, app.own_addresses_fetch, app.history_graph_step = (lambda: 1), (lambda: None), (lambda: False)
        app.graph_build = lambda lock_last=True, apart=False, keep=False: builds.append((clock[0], keep)) or {'people': 0}
        with patch.object(graph_actions.time, 'monotonic', lambda: clock[0]), patch.object(graph_actions.work_removal, 'prune', lambda config: None):
            app.graph_worker()
        # the first build half a minute after the start, the edit's at the next minute's check, then half an hour on
        self.assertEqual(builds, [(30, True), (750, False), (750 + graph_actions.GRAPH_EVERY_SECONDS, True)])
        self.assertEqual(graph_actions.GRAPH_EVERY_SECONDS, 1800)


    def test_back_on_everyone_nothing_is_noted_any_more(self):
        """The first moment after a start, and within a minute of the setting changed, also while no build is due."""
        self.fixture()
        app, there = self.app, []

        def follows():
            with self.store.connect() as db:
                db.commit()
                follow.follow(db)

        class Dirty:
            def wait(self, timeout):
                with app.store.connect() as db:
                    there.append(follow.following(db))
                app.config['graph_lists'] = 'changed' if len(there) == 1 else 'on'
                if len(there) in (1, 2):
                    follows()
                return False
            def set(self): pass
            def clear(self): pass
        follows()
        app.config = {**app.config, 'graph_lists': 'on'}
        app.graph_dirty, app.stop = Dirty(), type('S', (), {'is_set': lambda s: len(there) == 4, 'wait': lambda s, t: False})()
        app.graph_freshness, app.graph_fill = (lambda: 1), (lambda: None)
        app.graph_resumed = lambda: 1700  # nothing to build for half an hour
        app.graph_build = lambda **_: self.fail('built')
        with patch.object(graph_actions.work_removal, 'prune', lambda config: None):
            app.graph_worker()
        self.assertEqual(there, [False, True, False, False])

    def test_a_slow_build_says_what_started_it(self):
        clock, builds, fleets, app = [0.0], [], [1], self.app

        class Dirty:
            flag = False
            def wait(self, timeout):
                clock[0] += 0 if self.flag else timeout
                return self.flag
            def set(self): self.flag = True
            def clear(self): self.flag = False
            def is_set(self): return self.flag

        def build(**_):
            builds.append(clock[0])
            if len(builds) in (1, 2):
                app.graph_dirty.set()  # the owner's edits during these builds
            if len(builds) == 3:
                raise graph.Outdated()  # it met one on the way
            return {'took_ms': 20_000}

        def step():  # after a build: a Fleet changes after the fourth, history comes in after the fifth
            fleets[0] += len(builds) == 4
            return len(builds) == 5

        app.graph_dirty, app.stop = Dirty(), type('S', (), {'is_set': lambda s: len(builds) == 7, 'wait': lambda s, t: False})()
        app.graph_freshness, app.own_addresses_fetch, app.history_graph_step, app.graph_build = (lambda: fleets[0]), (lambda: None), step, build
        with patch.object(graph_actions.time, 'monotonic', lambda: clock[0]), patch.object(graph_actions.work_removal, 'prune', lambda config: None), \
                self.assertLogs(graph_actions.LOG, 'INFO') as logs:
            app.graph_worker()
        self.assertEqual([line.split('why=')[1].split()[0] for line in logs.output if 'graph build' in line], ['start', 'change', 'retry', 'fleets', 'history', 'timed'])

    def test_a_slow_build_says_who_asked_and_what_it_waited_for(self):
        clock, tries, app = [0.0], [], self.app

        def edit():
            app.graph_dirty.set()

        def build(**_):
            tries.append(clock[0])
            clock[0] += 14
            if len(tries) == 1:
                edit()  # during this one: the next one's
                raise graph_actions.graph_apart.Busy('openclaw', 0)
            if len(tries) == 3:
                app.stop.over = True
            if len(tries) == 2:
                app.graph_later()
            return {'took_ms': 20_000}
        app.graph_dirty = graph_actions.graph_asked.Asked()
        app.stop = type('S', (), {'over': False, 'is_set': lambda s: s.over, 'wait': lambda s, t: False})()
        app.graph_freshness, app.own_addresses_fetch, app.history_graph_step, app.graph_build = (lambda: 1), (lambda: None), (lambda: False), build
        app.graph_ready = lambda: None
        edit(); edit()
        with patch.object(graph_actions.time, 'monotonic', lambda: clock[0]), patch.object(graph_actions.work_removal, 'prune', lambda config: None), \
                patch.object(graph_actions.peak_work, 'programs', lambda: ['fleet_graph']), self.assertLogs(graph_actions.LOG, 'INFO') as logs:
            app.graph_worker()
        said = [line.split('graph build slow ')[1].split(' total_ms')[0] for line in logs.output if 'graph build slow' in line]
        self.assertEqual(said, ['why=retry asked=edit:3 waited=14s for=fleet_graph', 'why=change asked=build'])


if __name__ == '__main__':
    unittest.main()
