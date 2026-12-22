"""A to-do session as our own engine keeps it (machine/store/runtime_items.py): sealed on disk and opened for the next run,
its month after a closed to-do, and what a delete takes. Every owner delete against it: tests/test_kept_experience.py."""
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import message_seal
import retention
from machine.main import Store
from machine.store import runtime_items

NOW = dt.datetime(2026, 12, 22, 3, 30, tzinfo=dt.timezone.utc)
WORDS = 'Dana wants fourteen walnut chairs'


def ago(days):
    return (NOW - dt.timedelta(days=days)).isoformat()


class RuntimeItems(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = Store(self.path)

    def keep(self, session, at, run=None, text=WORDS):
        kept = runtime_items.Record(self.store.connect, session, run or session, lambda: at)
        kept.add([{'role': 'user', 'content': text}, {'type': 'reasoning', 'encrypted_content': 'thought'}])
        return kept

    def left(self):
        with self.store.connect() as db:
            return {r[0] for r in db.execute('SELECT DISTINCT session FROM runtime_items')}

    def test_the_nightly_pass(self):
        """A month after the last turn, once the to-do is closed; an open one keeps its session, however old."""
        with self.store.connect() as db:
            for card, status in (('open', 'pending'), ('closed', 'completed'), ('late', 'completed')):
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,'T','B','[]','[]',?,?)",
                           (card, card, status, ago(90)))
                db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at) VALUES(?,?,?,'ok',?,?)",
                           ('r-' + card, card, 's-' + card, ago(90), ago(90)))
        for session, at in (('s-open', ago(90)), ('s-closed', ago(31)), ('s-late', ago(90)), ('s-none', ago(31))):
            self.keep(session, at)
        self.keep('s-late', ago(29), 'r-chat')  # a note in its chat since
        report = retention.run(self.store.connect, str(self.path), now=NOW, rotate=False, busy=0, config={})
        self.assertEqual((report['runtime_items'], self.left()), (2, {'s-open', 's-late'}))

    def test_a_name_behind_an_escape(self):
        self.keep('s-1', ago(1), text='Nothing')
        self.keep('s-2', ago(1)).add([{'type': 'function_call_output', 'call_id': 'c', 'output': json.dumps({'from': 'Zoë Parker'})}])
        with self.store.connect() as db:
            runtime_items.forget_mentions(db, lambda text: 'Zoë Parker' in text)
        self.assertEqual(self.left(), {'s-1'})


class Sealed(unittest.TestCase):
    """On a protected database: nothing readable in the file, the same items back through the store."""

    def test_round_trip(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'events.sqlite'
        store = Store(path, protect=True)
        with store.connect() as db:
            self.assertTrue(message_seal.is_protected(db))
            self.assertIn('mc_runtime_items_item_insert', message_seal.triggers(db))
        kept = runtime_items.Record(store.connect, 's', 'r', lambda: ago(1))
        kept.add([{'role': 'user', 'content': WORDS}])
        kept.fold([{'role': 'user', 'content': WORDS + ' by Friday'}])
        self.assertEqual(kept.items(), [{'role': 'user', 'content': WORDS + ' by Friday'}])
        raw = sqlite3.connect(path)
        self.addCleanup(raw.close)
        stored = [r[0] for r in raw.execute('SELECT item FROM runtime_items')]
        self.assertEqual(len(stored), 2)
        self.assertNotIn('walnut', ' '.join(map(str, stored)))


if __name__ == '__main__':
    unittest.main()
