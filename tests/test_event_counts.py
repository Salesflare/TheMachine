"""Each connection's messages, counted on as they come in (machine/store/event_counts.py), are always what counting them
all gives: whatever is added, deleted, moved or put in under an earlier id, by whichever connection."""
import collections
import contextlib
import itertools
import os
import random
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine.store import event_counts, review_last_look

ROW = ("INSERT INTO events(id,account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at,history) "
       "VALUES(?,?,?,'gmail.message','2026-06-01T00:00:00+00:00','Hi','Hello','{}','h','2026-06-01T00:00:00+00:00',?)")


class EventCounts(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'c.sqlite'
        self.store = machine_main.Store(self.path)
        self.n = 0
        full = event_counts._counted
        self.whole = []
        spy = patch.object(event_counts, '_counted', lambda db, after=0, last=None: (after or self.whole.append(1)) and None or full(db, after, last))
        spy.start(); self.addCleanup(spy.stop)

    def add(self, db, account='a', history=0, id=None):
        self.n += 1
        return db.execute(ROW, (id, account, f's{self.n}', history)).lastrowid

    def check(self, db, said=''):
        count = lambda where: {r[0]: r[1] for r in db.execute(f'SELECT account_id,count(*) FROM events WHERE {where} GROUP BY 1')}
        self.assertEqual(tuple(map(dict, event_counts.by_account(db))), (count('1'), count('history=0')), said)

    def test_new_messages_are_added_and_nothing_is_counted_again(self):
        with self.store.connect() as db:
            self.add(db)
        with self.store.connect() as db:
            self.check(db)
        self.whole.clear()
        for n in range(6):
            with self.store.connect() as db:
                self.add(db, 'ab'[n % 2], n % 3 == 0)
            with self.store.connect() as db:
                db.execute("UPDATE events SET analyzed_version=version,title='Changed'")  # a review, an edit: no other number
            with self.store.connect() as db:
                self.check(db, n)
        self.assertEqual(self.whole, [])

    def test_whatever_happens_the_numbers_are_the_counted_ones(self):
        pick, seen = random.Random(7), collections.Counter()
        reader = sqlite3.connect(self.path); self.addCleanup(reader.close)
        with self.store.connect() as db:
            for _ in range(30):
                self.add(db, pick.choice('abc'), pick.random() < .4)
        for step in range(150):
            with self.store.connect() as db:
                for _ in range(pick.randint(1, 3)):
                    what, one = pick.choice(('add', 'add', 'delete last', 'delete', 'move', 'history', 'earlier id', 'other id', 'undone')), "(SELECT id FROM events ORDER BY random() LIMIT 1)"
                    seen[what] += 1
                    if what == 'add':
                        self.add(db, pick.choice('abc'), pick.random() < .4)
                    elif what == 'delete last':
                        db.execute('DELETE FROM events WHERE id=(SELECT max(id) FROM events)')
                    elif what == 'delete':
                        db.execute(f'DELETE FROM events WHERE id={one}')
                    elif what == 'move':
                        db.execute(f"UPDATE events SET account_id=? WHERE id={one}", (pick.choice('abc'),))
                    elif what == 'history':
                        db.execute(f'UPDATE events SET history=1-history WHERE id={one}')
                    elif what == 'other id':
                        db.execute(f'UPDATE events SET id=(SELECT max(id)+5 FROM events) WHERE id={one}')
                    elif what == 'earlier id':
                        free = db.execute('SELECT min(id)-1 FROM events').fetchone()[0]
                        self.add(db, pick.choice('abc'), 0, free)
                    self.check(db, 'inside its own changes')
                if what == 'undone':
                    self.add(db); self.check(db); db.rollback()
            self.check(reader, (step, what))
        self.assertGreater(min(seen.values()), 5)
        self.assertEqual(len(seen), 8)

    def test_a_backup_put_back_while_the_service_runs_is_counted_again(self):
        """In the same file (sqlite's backup) and as another file in its place, with as many changes after the backup
        as before it was put back, and as many messages or more."""
        other = Path(self.temp.name) / 'backup.sqlite'
        with self.store.connect() as db:
            for _ in range(10):
                self.add(db)
        for way, moves, first, then in itertools.product(('same file', 'another file'), (0, 1), (0, 5), (0, 5, 8)):
            other.unlink(missing_ok=True)
            with contextlib.closing(sqlite3.connect(self.path)) as live, contextlib.closing(sqlite3.connect(other)) as copy:
                live.backup(copy)
            self.change(first, moves and 'DELETE FROM events WHERE id=(SELECT min(id) FROM events)', (way, moves, first, then))
            if way == 'same file':
                with contextlib.closing(sqlite3.connect(other)) as copy, contextlib.closing(sqlite3.connect(self.path)) as live:
                    copy.backup(live)
            else:
                with contextlib.closing(sqlite3.connect(self.path)) as live:
                    live.execute('PRAGMA wal_checkpoint(TRUNCATE)')
                for end in ('-wal', '-shm'):
                    Path(str(self.path) + end).unlink(missing_ok=True)
                os.replace(shutil.copy2(other, str(other) + '.in'), self.path)
            self.change(then, moves and 'UPDATE events SET history=1 WHERE id=(SELECT min(id) FROM events WHERE history=0)', (way, moves, first, then, 'after'))

    def change(self, new, moved, said):
        with self.store.connect() as db:
            for _ in range(new):
                self.add(db, 'abc'[self.n % 3])
            if moved:
                db.execute(moved)
        with self.store.connect() as db:
            self.check(db, said)

    def test_a_database_without_the_counter_is_counted_each_time(self):
        with self.store.connect() as db:
            self.add(db)
            db.execute('DROP TRIGGER stamp_events_moved_delete')
        for _ in range(2):
            with self.store.connect() as db:
                self.check(db)
        self.assertEqual(len(self.whole), 2)

    def test_the_list_of_set_aside_messages_reads_only_what_it_shows(self):
        with self.store.connect() as db:
            for _ in range(30):
                self.add(db)
            db.execute('UPDATE events SET deferrals=?', (review_last_look.CLOSED_AFTER,))
            rows = review_last_look.set_aside_rows(db, closed=True)
            self.assertEqual(len(rows), 30)
            self.assertEqual(review_last_look.set_aside_rows(db, closed=True, limit=review_last_look.LISTED), rows[:review_last_look.LISTED])
            self.assertEqual([r['id'] for r in review_last_look.listing(self.store, db)], [r['id'] for r in rows[:review_last_look.LISTED]])


if __name__ == '__main__':
    unittest.main()
