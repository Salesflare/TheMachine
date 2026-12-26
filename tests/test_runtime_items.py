"""A to-do session as our own engine keeps it (machine/store/runtime_items.py): sealed on disk and opened for the next run,
its month after a closed to-do, and what a delete takes. Every owner delete against it: tests/test_kept_experience.py."""
import contextlib
import datetime as dt
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from machine import journal_scrub
from machine import message_seal
import retention
import test_journal_scrub as scrub_cases
from machine import timeutil
from machine.app import preparation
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
        kept.add([{'type': 'message', 'role': 'user', 'text': text}, {'type': 'thought'}])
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

    def test_only_a_runs_own_columns_change(self):
        with self.store.connect() as db:
            runtime_items.open_run(db, 'j' * 32, 's' * 32, 'preparation', None, None, ago(1))
            runtime_items.mark(db, 'j' * 32, status='ok')
            with self.assertRaises(ValueError):
                runtime_items.mark(db, 'j' * 32, session='another')
            found = runtime_items.run(db, 'j' * 32)
        self.assertEqual((found['status'], found['session']), ('ok', 's' * 32))

    def test_a_name_behind_an_escape(self):
        self.keep('s-1', ago(1), text='Nothing')
        self.keep('s-2', ago(1)).add([{'type': 'result', 'call': 'c', 'output': json.dumps({'from': 'Zoë Parker'})}])
        with self.store.connect() as db:
            runtime_items.forget_mentions(db, lambda text: 'Zoë Parker' in text)
        self.assertEqual(self.left(), {'s-1'})

    def test_a_delete_takes_a_kept_link(self):
        link = 'https://shop.example.com/confirm?token=' + 'Ab3' * 14
        self.keep('s-1', ago(1), text=f'Dana wrote: {link}')
        self.keep('s-2', ago(1), text='Nothing')
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM runtime_items WHERE item LIKE '%token=Ab3%'").fetchone()[0], 1)
            runtime_items.forget(db, ['s-1'])
        self.assertEqual(self.left(), {'s-2'})
        self.assertNotIn(b'token=Ab3', self.path.read_bytes())


class Cleaned(unittest.TestCase):
    """What a next turn can still read of an earlier one: links whole, no keys, no one-time codes."""
    LONG = 'Ab3' * 14

    def output(self, text):
        return runtime_items.cleaned({'type': 'result', 'call': 'c', 'output': text})['output']

    def test_links_stay_whole(self):
        for link in ('https://shop.example.com/confirm?token=' + self.LONG, 'https://files.example.com/a.pdf?X-Amz-Credential=k&X-Amz-Signature=' + self.LONG,
                     'https://example.com/cb?state=1&code=' + self.LONG, 'https://example.com/login?otp=482913&sig=' + self.LONG):
            for text in (link, f'Your order: {link}, or call us.', f'<a href="{link}">open</a>', json.dumps({'items': [{'text': f'See {link}'}]}),
                         json.dumps({'url': link, 'password': 'hunter2hunter2'}).replace('&', '\\u0026')):
                kept = self.output(text)
                self.assertIn(link, kept.replace('\\u0026', '&'))
                self.assertNotIn('hunter2', kept)

    def test_what_openclaw_takes_out_of_a_link_goes_here_too(self):
        for link in ('https://example.com/?access_token=' + self.LONG, 'https://example.com/?a=1&api_key=' + self.LONG, 'https://robin:' + self.LONG + '@example.com/',
                     'https://example.com/?t=gh' + 'p_' + self.LONG):
            self.assertNotIn(self.LONG, self.output(f'See {link} now'), link)

    def test_outside_a_link_all_goes_that_the_journal_drops(self):
        """journal_scrub's own examples: the same result as there, but for links and the words that stand for a code."""
        same = 0
        for value, part in (*scrub_cases.SECRETS, *scrub_cases.CODES):
            links = runtime_items.LINK.findall(value)
            if not links:
                want = journal_scrub.scrub(value, 'output', 1).replace(journal_scrub.mark(journal_scrub.CODE), runtime_items.CODE_GONE)
                self.assertEqual(self.output(value), want, value)
                self.assertNotIn(part, self.output(value), value)
                same += 1
            elif not any(part in link for link in links):
                self.assertNotIn(part, self.output(value), value)
        self.assertGreater(same, 40)
        for value in scrub_cases.ORDINARY:
            self.assertEqual(self.output(value), value)

    def test_a_code_goes_and_says_where_to_look(self):
        for text in ('Your verification code is 482913', json.dumps({'text': 'Your verification code is 482913. https://example.com/a?token=' + self.LONG})):
            kept = self.output(text)
            self.assertNotIn('482913', kept)
            self.assertIn(runtime_items.CODE_GONE, kept)
            self.assertEqual(self.output(kept), kept)

    def test_always_on(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = Store(Path(temp.name) / 'events.sqlite')

        @contextlib.contextmanager
        def off():
            with store.connect() as db:
                db.journal_scrub = False
                yield db
        kept = runtime_items.Record(off, 's', 's', lambda: ago(1))
        kept.add([{'type': 'call', 'id': 'c', 'name': 'exec', 'arguments': '{"command":"login --password hunter2hunter2"}'}])
        self.assertNotIn('hunter2', json.dumps(kept.items()))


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


class CameBack(unittest.TestCase):
    """What an older release deleted never comes back from our engine's own copy (runtime_items.came_back)."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / 'assistant.db'

    def start(self):
        store = Store(self.path)
        with store.connect() as db:
            return store, [json.loads(row[0])['text'] for row in db.execute('SELECT item FROM runtime_items')]

    def ran(self, store, version, ours=True):
        with store.connect() as db:
            if ours:
                preparation.retry_after_update(db, version)
            else:  # as a release from before our engine writes it
                db.execute("INSERT INTO milestones(name,at,detail) VALUES('preparation_version','2026-12-23',?) ON CONFLICT(name) DO UPDATE SET detail=excluded.detail", (version,))

    def test_only_an_older_release_in_between_empties_it(self):
        store, _ = self.start()
        self.ran(store, 'a:1')
        with store.connect() as db:
            runtime_items.open_run(db, 'j' * 32, 's' * 32, 'preparation', None, None, timeutil.now())
        runtime_items.Record(store.connect, 's' * 32, 'j' * 32, timeutil.now).add([{'type': 'message', 'role': 'user', 'text': 'Private message'}])
        self.assertEqual(self.start()[1], ['Private message'])  # a restart
        self.ran(store, 'b:1')
        self.assertEqual(self.start()[1], ['Private message'])  # an update
        self.ran(store, 'old:1', ours=False)
        store, kept = self.start()
        self.assertEqual(kept, [])
        with store.connect() as db:
            self.assertEqual(db.execute('SELECT gone FROM runtime_runs').fetchone()[0], 1)
        runtime_items.Record(store.connect, 't' * 32, 'k' * 32, timeutil.now).add([{'type': 'message', 'role': 'user', 'text': 'New'}])
        self.assertEqual(self.start()[1], ['New'])  # once, not at every start after it


if __name__ == '__main__':
    unittest.main()
