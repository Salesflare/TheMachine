"""Background writes on a slow disk (machine/write_turns.py): a write that keeps waiting is taken back whole and lets others in,
and a Graph build stopped halfway its publish leaves the Graph as it was, whole."""
import contextlib
import json
import shutil
import signal
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import test_graph as tg
from test_graph import NOW, graph, mail
from machine import timing, write_turns
from machine.graph import publish
from machine.people import crm
from machine.store import events

TABLES = ('graph_nodes', 'graph_links', 'graph_events', 'graph_same', 'graph_history_events', 'graph_probable', 'graph_unnamed')


def all_rows(db):
    return {t: sorted(map(repr, map(tuple, db.execute(f'SELECT * FROM {t}')))) for t in TABLES}


class SlowClock:
    """Waiting for the disk, made up: each look at the clock is so much later."""

    def __init__(self, step):
        self.at, self.step = 0.0, step

    def __call__(self):
        self.at += self.step
        return self.at


class Turns(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / 'x.sqlite'
        self.db = sqlite3.connect(self.path, isolation_level=None)
        self.addCleanup(self.db.close)
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.execute('CREATE TABLE t(a INTEGER PRIMARY KEY)')
        patch = mock.patch.object(write_turns, 'BREATH', 0)
        patch.start()
        self.addCleanup(patch.stop)

    def fill(self, db):
        self.tries += 1
        db.executemany('INSERT INTO t(a) VALUES(?)', ((i,) for i in range(5000)))
        return 'done'

    def run_turns(self, step, **how):
        self.tries = 0
        with mock.patch.object(write_turns, 'waited', SlowClock(step)):
            return write_turns.turns(write_turns.begun(self.db), self.fill, **how)

    def test_a_quick_write_takes_one_turn(self):
        self.assertEqual(self.run_turns(0), 'done')
        self.assertEqual((self.tries, self.db.in_transaction), (1, True))

    def test_past_its_limits_nothing_is_written_and_nothing_stays_locked(self):
        with self.assertRaises(write_turns.TooSlow):
            self.run_turns(1, last=False)
        self.assertEqual((self.tries, self.db.in_transaction), (len(write_turns.LIMITS), False))
        self.assertEqual(self.db.execute('SELECT count(*) FROM t').fetchone()[0], 0)
        with contextlib.closing(sqlite3.connect(self.path, timeout=0)) as other:
            other.execute('BEGIN IMMEDIATE')

    def test_the_last_turn_takes_as_long_as_it_takes_and_writes_everything_once(self):
        self.assertEqual(self.run_turns(1), 'done')
        self.db.execute('COMMIT')
        self.assertEqual((self.tries, self.db.execute('SELECT count(*) FROM t').fetchone()[0]), (len(write_turns.LIMITS) + 1, 5000))

    def test_a_stop_taken_for_another_error_is_still_a_stop(self):
        def act(db):
            with contextlib.suppress(sqlite3.Error):
                db.execute('WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM n WHERE i<100000) SELECT max(i) FROM n').fetchall()
        with mock.patch.object(write_turns, 'waited', SlowClock(9)), self.assertRaises(write_turns.TooSlow):
            write_turns.turns(write_turns.begun(self.db), act, last=False)

    def test_another_error_goes_to_the_caller_with_nothing_open(self):
        with self.assertRaises(sqlite3.OperationalError):
            write_turns.turns(write_turns.begun(self.db), lambda db: db.execute('SELECT nope FROM t'))
        self.assertFalse(self.db.in_transaction)

    def test_computing_is_no_waiting(self):
        before, until = write_turns.waited(), time.monotonic() + 0.3
        while time.monotonic() < until:
            pass
        self.assertLess(write_turns.waited() - before, 0.25)

    def test_unsynced_only_inside_its_block_also_after_an_error(self):
        level = lambda: self.db.execute('PRAGMA synchronous').fetchone()[0]
        self.assertEqual(level(), 2)
        with self.assertRaises(KeyError), write_turns.unsynced(self.db):
            self.assertEqual(level(), 1)
            raise KeyError
        self.assertEqual(level(), 2)


KILLED = '''
import json, os, signal, sys
sys.path[:0] = json.loads(sys.argv[1])
from machine.graph import apart, core as graph, publish
at, writes = int(sys.argv[3]), [0]
db = apart._connect(sys.argv[2], None, False)
def count(statement):
    if statement.lstrip()[:6].upper() in ('INSERT', 'UPDATE', 'DELETE') and 'temp.staged' not in statement.split('SELECT')[0]:
        writes[0] += 1
        if publishing and writes[0] >= at:
            os.kill(os.getpid(), signal.SIGKILL)
publishing = []
real = publish.publish
def publish_now(*args):
    publishing.append(1); writes[0] = 0
    return real(*args)
publish.publish = publish_now
db.set_trace_callback(count)
graph.build(db, json.loads(sys.argv[4]), sys.argv[5], history=True, lists=False)
print('whole', writes[0])
'''


class Publish(unittest.TestCase):
    setUp_graph, add, build = tg.Graph.setUp, tg.Graph.add, tg.Graph.build

    def setUp(self):
        self.setUp_graph()
        people = [f'Kim{i} Lee{i} <kim{i}@initech{i % 7}.example>' for i in range(40)]
        self.people = people
        self.add(*(m for p in people for m in (mail(3, p, 'sam@acme.com'), mail(2, 'Sam <sam@acme.com>', p, ('SENT',)))))
        self.build()

    def more(self):
        self.add(*(mail(1, p, 'sam@acme.com') for p in self.people), mail(1, 'New One <new@one.example>', 'sam@acme.com'))

    def rows(self):
        with contextlib.closing(sqlite3.connect(self.store.path)) as db:
            return all_rows(db)

    def test_a_publish_that_waits_too_long_leaves_the_graph_and_another_turn_makes_the_same_one(self):
        before = self.rows()
        self.more()
        real, looks = write_turns.waited, []
        with self.store.connect() as db, mock.patch.object(write_turns, 'BREATH', 0), \
                mock.patch.object(write_turns, 'waited', SlowClock(50)), mock.patch.object(write_turns, 'CHECK', 1):
            db.isolation_level = None
            with self.assertRaises(graph.TooSlow):
                graph.build(db, tg.CONFIG, NOW.isoformat(), history=True, lock_last=False, lists=False)
        self.assertEqual(self.rows(), before)
        published = publish.publish

        def one_slow_turn(db, *args):
            out = published(db, *args)
            looks.append(1)
            if len(looks) == 1:
                raise write_turns.TooSlow  # everything written, nothing committed
            return out
        with mock.patch.object(publish, 'publish', one_slow_turn), mock.patch.object(write_turns, 'BREATH', 0):
            self.build()
        self.assertEqual(len(looks), 2)
        after = self.rows()
        self.assertNotEqual(after, before)
        with self.store.connect() as db:  # from nothing, in one turn: the same Graph
            for table in TABLES:
                db.execute(f'DELETE FROM {table}')
        self.assertIs(write_turns.waited, real)
        self.build()
        self.assertEqual(self.rows(), after)


    def killed(self, path, at):
        root = str(Path(graph.__file__).resolve().parents[2])
        return subprocess.run([sys.executable, '-W', 'ignore', '-c', KILLED, json.dumps([root, str(Path(root) / 'tests')]), str(path), str(at),
                               json.dumps(tg.CONFIG, default=str), NOW.isoformat()], capture_output=True, text=True, timeout=120)

    def test_a_publish_killed_anywhere_leaves_one_whole_graph(self):
        """kill -9 at many places of a publish: a reader, then and after the next start, sees the old Graph whole or the new one whole."""
        before = self.rows()
        self.more()
        with contextlib.closing(sqlite3.connect(self.store.path)) as db:
            db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
        with tempfile.TemporaryDirectory() as folder:
            copy = lambda n: shutil.copy(self.store.path, Path(folder) / f'{n}.sqlite')
            whole = copy('whole')
            done = self.killed(whole, 10 ** 9)
            self.assertEqual(done.returncode, 0, done.stderr[-2000:])
            count = int(done.stdout.split()[-1])
            self.assertGreater(count, 50)
            with contextlib.closing(sqlite3.connect(whole)) as db:
                after = all_rows(db)
            self.assertNotEqual(after, before)
            for at in sorted({1, 2, count // 4, count // 2, count * 3 // 4, count - 1, count}):
                path = copy(at)
                self.assertEqual(self.killed(path, at).returncode, -signal.SIGKILL, at)
                with contextlib.closing(sqlite3.connect(path)) as db:
                    self.assertEqual(all_rows(db), before, at)
                    self.assertEqual(db.execute('PRAGMA quick_check').fetchone()[0], 'ok')
                self.assertEqual(self.killed(path, 10 ** 9).returncode, 0)  # the next build finishes the work
                with contextlib.closing(sqlite3.connect(path)) as db:
                    self.assertEqual(all_rows(db), after, at)


class Commits(unittest.TestCase):
    setUp_graph = tg.Graph.setUp

    def test_what_a_connection_kept_of_an_undone_turn_goes_with_it(self):
        self.setUp_graph()
        seen = []

        def act(db):
            seen.append(crm.aliases(db))
            if len(seen) == 1:
                db.execute("INSERT INTO org_aliases(alias,target,created_at) VALUES('org:a','org:b','x')")
                self.assertEqual(crm.aliases(db), {'org:a': 'org:b'})
                raise write_turns.TooSlow
        with mock.patch.object(write_turns, 'BREATH', 0), self.store.connect() as db:
            crm.ensure(db)
            db.commit()
            write_turns.turns(write_turns.begun(db), act)
        self.assertEqual(seen, [{}, {}])

    def test_a_history_page_does_not_wait_for_the_disk_and_a_live_one_does(self):
        self.setUp_graph()
        for history, level in ((True, 1), (False, 2)):
            seen = []
            self.store.commit_page('work', None, [mail(400, 'Kim <kim@initech.example>', 'sam@acme.com')], history=history,
                                   after=lambda db, *_: seen.append(db.execute('PRAGMA synchronous').fetchone()[0]))
            self.assertEqual(seen, [level])
        with self.store.connect() as db:  # a connection that is used again waits as before
            self.assertEqual(db.execute('PRAGMA synchronous').fetchone()[0], 2)

    def test_a_renamed_chat_on_a_slow_disk_has_every_message_renamed_and_counted_once(self):
        self.setUp_graph()
        self.store.commit_page('phone', {}, [{'account_id': 'phone', 'source_id': f'w{i}', 'kind': 'whatsapp.message', 'occurred_at': f'2026-07-01T10:{i:02}:00+00:00', 'title': '15550100', 'body': 'Hi',
                                              'deleted': False, 'metadata': {'chat_id': 'c1', 'chat_name': '15550100', 'from': '15550100'}} for i in range(9)])
        turns, act = [], self.store._same_reading

        def slow(db, *args, **more):
            act(db, *args, **more)
            turns.append(1)
            if len(turns) == 3:  # two messages in, nothing committed
                raise write_turns.TooSlow
        with mock.patch.object(events, 'RENAMED_AT_ONCE', 4), mock.patch.object(self.store, '_same_reading', slow), mock.patch.object(write_turns, 'BREATH', 0):
            self.assertEqual(self.store.rename_chat('phone', 'c1', 'Kim Lee'), 9)
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute("SELECT DISTINCT title FROM events WHERE kind='whatsapp.message'")], ['Kim Lee'])
            self.assertEqual(db.execute('PRAGMA synchronous').fetchone()[0], 2)

    def test_the_log_names_who_held_the_lock(self):
        self.setUp_graph()
        with mock.patch.object(timing, 'SLOW_WRITE_SECONDS', -1), mock.patch.object(timing, 'SLOW_WRITE_WINDOW', 0), \
                self.assertLogs(timing.LOG, 'WARNING') as said:
            self.store.commit_page('work', None, [mail(400, 'Kim <kim@initech.example>', 'sam@acme.com')], history=True)
            self.store.rename_chat('work', 'nobody', 'Kim')
            tg.Graph.build(self)
        for holder in ('commit_page', 'rename_chat', '_build_in'):
            self.assertTrue(any(f'holder={holder} ' in line for line in said.output), holder)


if __name__ == '__main__':
    unittest.main()
