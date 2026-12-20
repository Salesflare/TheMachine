"""A press on a to-do never fails behind the history import: the import keeps its write transactions short
(machine/app/history.py history_keep, HISTORY_WRITE events each, HISTORY_YIELD between them), so a decide waits a
moment for the lock, never past its busy timeout. Every source is faked; the slowness of a large, busy database is
simulated per event, inside the import's write transaction."""
import datetime as dt
import importlib.util
from pathlib import Path
import sqlite3
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('assistant_history_lock', Path(__file__).parent.parent / 'assistant.py')
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
from machine.app import history as app_history  # noqa: E402
from machine.store import events as store_events  # noqa: E402

NOW = '2026-11-06T09:00:00+00:00'
MAIL = {'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'}
PAGE = 20  # app_history.MAIL_PAGE: one history page of mail
PER_EVENT = 0.08  # seconds each event takes under the lock (a large database read from a busy disk)
BUSY = 1.0  # the press's busy timeout here, well under the page's time in one transaction (PAGE * PER_EVENT)


def mail(n):
    at = dt.datetime(2026, 2, 1, 10, tzinfo=dt.timezone.utc) - dt.timedelta(hours=n)
    return {'id': f'm{n}', 'threadId': f't{n}', 'internalDate': str(int(at.timestamp() * 1000)), 'labelIds': ['INBOX'],
            'payload': {'mimeType': 'text/plain', 'headers': [{'name': 'Subject', 'value': 'Quarterly numbers'},
                                                              {'name': 'From', 'value': 'Sam <sam@example.org>'},
                                                              {'name': 'To', 'value': 'owner@example.com'}],
                        'body': {'data': a.base64.urlsafe_b64encode(b'Here are the numbers.').decode()}}}


class PressDuringImport(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.store = a.Store(Path(tmp.name) / 'events.sqlite')
        self.store.BUSY_TIMEOUT = BUSY
        clock = patch_everywhere(a, 'now', return_value=NOW); clock.start(); self.addCleanup(clock.stop)
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.config = {'accounts': [MAIL], 'database': str(self.store.path)}
        self.events = [a.message_event(MAIL, mail(n)) for n in range(PAGE)]
        with self.store.connect() as db:
            event_id = db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at) "
                                  "VALUES('work','live','gmail.message',?,'Example','','{}',0,'fixture',?)", (NOW, NOW)).lastrowid
        self.card = self.store.suggest('reply-sam', 'Reply to Sam', 'Answer about the numbers', [event_id])['id']

    def import_and_press(self):
        """The page kept as history on its own thread; while its first write transaction holds the lock, a Snooze on
        the to-do. (the press's error or None, how long each of the import's transactions took)."""
        holds, locked, seen = [], threading.Event(), [0]
        digest, commit = store_events.mail_digest_event, self.store.commit_page

        def slow_digest(event):  # called per event inside commit_page; from the second one on its write lock is held
            seen[0] += 1
            if seen[0] == 2:
                locked.set()
            time.sleep(PER_EVENT)
            return digest(event)

        def timed_commit(*args, **kwargs):
            started = time.monotonic()
            try:
                return commit(*args, **kwargs)
            finally:
                holds.append(time.monotonic() - started)

        error = None
        with mock.patch.object(store_events, 'mail_digest_event', slow_digest), mock.patch.object(self.store, 'commit_page', timed_commit):
            worker = threading.Thread(target=self.app.history_keep, args=(MAIL, self.events))
            worker.start()
            self.assertTrue(locked.wait(10))
            try:
                self.store.decide(self.card, 'snooze', '', 'snooze-1', 'dashboard')
            except sqlite3.OperationalError as failed:
                error = failed
            worker.join(30)
        return error, holds

    def test_a_snooze_goes_through_while_history_is_kept(self):
        error, holds = self.import_and_press()
        self.assertIsNone(error)
        self.assertEqual(len(holds), PAGE // app_history.HISTORY_WRITE)  # the page in short transactions
        self.assertLess(max(holds), BUSY)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (self.card,)).fetchone()[0], 'snoozed')
            self.assertEqual(db.execute('SELECT count(*) FROM events WHERE history=1').fetchone()[0], PAGE)  # all of it kept

    def test_the_page_in_one_transaction_made_the_press_fail(self):
        # as it was: the whole page in one write transaction held the lock past the press's busy timeout
        with mock.patch.object(app_history, 'HISTORY_WRITE', PAGE):
            error, holds = self.import_and_press()
        self.assertIsInstance(error, sqlite3.OperationalError)
        self.assertEqual(len(holds), 1)
        self.assertGreater(holds[0], BUSY)


if __name__ == '__main__':
    unittest.main()
