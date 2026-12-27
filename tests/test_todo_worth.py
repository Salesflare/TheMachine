"""Worth it per week, by source and by maker (machine/runs/todo_worth.py): the same count as Learning's, numbers only."""
import contextlib
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import machine.main as a
from machine.app.settings_actions import activity_report, todo_worth_report
from machine.runs import todo_worth
from timeutil import now


class TodoWorthTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = a.Store(self.path)
        self.n = 0

    def todo(self, kind, key, *choices):
        self.n += 1
        with self.store.connect() as db:
            event = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES('work-secret',?,?,?,?,?,'{}',?,?)",
                               (f's{self.n}', kind, now(), 'Private title', 'Body', str(self.n), now())).lastrowid
        sid = self.store.suggest(key + str(self.n), 'Private title', 'Body', [event])['id']
        for choice in choices:
            self.store.decide(sid, choice, '', f'd{self.n}{choice}', 'dashboard')
        return sid

    def rows(self):
        with contextlib.closing(sqlite3.connect(self.path)) as db:
            return todo_worth.report(db, dt.timezone.utc, now())

    def test_it_counts_as_learning_does_per_source_and_maker(self):
        self.todo('gmail.message', 'work-secret:t:', 'complete')
        self.todo('gmail.message', 'work-secret:t:', 'reject')
        self.todo('machine.system_log', 'syslog:', 'reject')
        self.todo('my-bank.message', 'work-secret:t:')
        gone = self.todo('gmail.message', 'work-secret:t:')
        with self.store.connect() as db:  # it closed by itself: in neither
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('expired:x',?,'reject','','system',?)", (gone, now()))
            db.execute("UPDATE suggestions SET status='rejected' WHERE id=?", (gone,))
        rows = {r['what']: r for r in self.rows()}
        count = lambda what: tuple(rows[what][k] for k in todo_worth.COUNTS)  # noqa: E731
        self.assertEqual({w: count(w) for w in rows}, {'all': (4, 1, 2), 'from:gmail.message': (2, 1, 1), 'from:machine.system_log': (1, 0, 1), 'from:other': (1, 0, 0),
                                                       'by:review': (3, 1, 1), 'by:computer_logs': (1, 0, 1)})
        # Not needed, but not by the owner: a teammate, a connected AI, a follow-up the app closed, a merge
        for n, (choice, source, actor) in enumerate((('reject', 'fleet', 'teammate'), ('reject', 'ai:1', 'ai:1'), ('reject', 'assistant', 'machine-rule'), ('merge', 'dashboard', 'owner'))):
            sid = self.todo('gmail.message', 'work-secret:t:')
            with self.store.connect() as db:
                db.execute('INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at,actor) VALUES(?,?,?,?,?,?,?)', (f'other{n}', sid, choice, '', source, now(), actor))
                db.execute("UPDATE suggestions SET status='rejected' WHERE id=?", (sid,))
        self.assertEqual({r['what']: tuple(r[k] for k in todo_worth.COUNTS) for r in self.rows()}, {w: count(w) for w in rows})
        learning = self.store.quality(7)
        self.assertEqual((learning['cards'], learning['worth_it'], learning['dismissed']), count('all'))
        self.assertEqual(todo_worth.share(rows['all']), 33)

    def test_numbers_and_known_names_only_and_only_when_asked(self):
        self.todo('my-bank.message', 'work-secret:t:', 'reject')
        with contextlib.closing(sqlite3.connect(self.path)) as db:
            sent = todo_worth_report(db, 'UTC', now())
            self.assertNotIn('todo_worth', activity_report(db, 'UTC', now()))
        self.assertEqual({k for r in sent for k in r}, {'week', 'what', *todo_worth.COUNTS})
        for word in ('Private', 'secret', 'bank'):
            self.assertNotIn(word, json.dumps(sent))

    def test_an_empty_store_and_the_text(self):
        self.assertEqual(todo_worth.lines(self.rows()), [])
        self.todo('gmail.message', 'work-secret:t:', 'complete')
        self.assertIn('100% (1)', '\n'.join(todo_worth.lines(self.rows())))

    def test_a_fall_is_told_with_where_it_is_and_chance_is_not(self):
        week = lambda day, what, good, bad: {'week': day, 'what': what, 'made': good + bad, 'worth_it': good, 'dismissed': bad}  # noqa: E731
        before = [week(d, w, 95, 5) for d in ('2026-11-09', '2026-11-16', '2026-11-23', '2026-11-30') for w in ('all', 'from:gmail.message')]
        now_ = [week('2026-12-07', 'all', 87, 13), week('2026-12-07', 'from:gmail.message', 85, 5), week('2026-12-07', 'by:computer_logs', 2, 8)]
        told = todo_worth.fell(before + now_, dt.date(2026, 12, 17))
        self.assertIn('87% in the week of 2026-12-07, 95% in the 4 weeks before', told)
        self.assertIn('by:computer_logs 8 of 10', told)
        self.assertNotIn('gmail', told)
        self.assertIsNone(todo_worth.fell(before + now_, dt.date(2026, 12, 16)))  # that week ended two days ago: not settled
        self.assertIsNone(todo_worth.fell(before + [week('2026-12-07', 'all', 91, 9)], dt.date(2026, 12, 17)))  # 4 points
        self.assertIsNone(todo_worth.fell(before + [week('2026-12-07', 'all', 28, 4)], dt.date(2026, 12, 17)))  # 7 points of 32: chance
        self.assertIsNone(todo_worth.fell([], dt.date(2026, 12, 17)))


if __name__ == '__main__':
    unittest.main()
