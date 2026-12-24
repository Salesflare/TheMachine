"""Gmail read every minute (machine/app/sync.py gmail_pace): a read is one history.list from the stored cursor and the
identity check, nothing fetched when nothing changed. Every poll_seconds as before after failed reads in a row, while
the night pause holds and when the account sets its own poll_seconds; Outlook and IMAP keep their pace. A made-up Gmail
answers on this computer; no Google API is reached."""
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.app.sync as machine_app_sync
import machine.main as machine_main
import machine.sources.gmail as machine_sources_gmail
from seams import patch_everywhere
from machine.sources import reading as sources

ACCOUNT = {'id': 'work-gmail', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@example.com'}


class FakeGoogle:
    """Gmail's reads as gog_read makes them: a mailbox with nothing new. Counts the calls by method."""

    def __init__(self):
        self.calls = {}

    def __call__(self, config, account, api, version, method, params, scope):
        self.calls[method] = self.calls.get(method, 0) + 1
        if method == 'gmail.users.getProfile':
            return {'emailAddress': account['email'], 'historyId': '500'}
        if method == 'gmail.users.history.list':
            return {'historyId': params['startHistoryId']}
        raise AssertionError(f'{method} on a mailbox with nothing new')


class Pace(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.app = object.__new__(machine_main.App)
        self.app.config, self.app.store, self.app.stop = {'accounts': [], 'poll_seconds': 300}, self.store, threading.Event()
        self.store.commit_page(ACCOUNT['id'], {'mode': 'incremental', 'history_id': '500', 'after': 0}, [])

    def rest_after_one_read(self, account, night=None):
        """The wait the collector takes after one read that worked."""
        rests = []
        def rest(account_id, seconds):
            rests.append(seconds)
            self.app.stop.set()
        with patch.object(self.app, 'resume_wait', return_value=0), patch.object(self.app, 'collector_rest', rest), \
                patch.object(self.app, 'night_hold', return_value=night), \
                patch_everywhere(machine_app_sync, 'sync_source', return_value={'mode': 'incremental', 'events': 0}):
            self.app.collector(account)
        self.app.stop.clear()
        return rests[0]

    def test_gmail_every_minute_others_and_set_paces_as_they_were(self):
        self.assertEqual(self.rest_after_one_read(dict(ACCOUNT)), 60)
        self.assertEqual(self.rest_after_one_read({**ACCOUNT, 'poll_seconds': 600}), 600)  # set by hand: kept
        for other in ({**ACCOUNT, 'service': 'outlook', 'id': 'o'}, {**ACCOUNT, 'service': 'imap', 'id': 'i'}):
            self.assertEqual(self.rest_after_one_read(other), 300)

    def test_back_to_five_minutes_after_failures_and_at_night(self):
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET failures=2 WHERE account_id='work-gmail'")
        self.assertEqual(self.rest_after_one_read(dict(ACCOUNT)), 300)  # the read after failed ones: slow for a round
        self.store.commit_page(ACCOUNT['id'], {'mode': 'incremental', 'history_id': '500', 'after': 0}, [])  # as that read leaves it
        self.assertEqual(self.rest_after_one_read(dict(ACCOUNT)), 60)  # it worked: every minute again
        self.assertEqual(self.rest_after_one_read(dict(ACCOUNT), night=object()), 300)

    def test_an_empty_read_is_two_calls_and_fetches_nothing(self):
        google = FakeGoogle()
        with self.store.connect() as db:
            checked = db.execute("SELECT last_success FROM checkpoints WHERE account_id='work-gmail'").fetchone()[0]
        with patch_everywhere(sources, 'gog_read', google):
            started = time.process_time()
            for _ in range(60):  # an hour at one a minute
                result = machine_sources_gmail.sync_gmail(self.store, {}, ACCOUNT)
            cpu = time.process_time() - started
        self.assertEqual(result, {'mode': 'incremental', 'events': 0, 'filtered': 0, 'skipped': 0})
        self.assertEqual(google.calls, {'gmail.users.getProfile': 60, 'gmail.users.history.list': 60})
        with self.store.connect() as db:  # no Recent syncs row per empty read: the last check is last_success, in place
            self.assertEqual(db.execute("SELECT count(*) FROM sync_activity WHERE account_id='work-gmail' AND at>?",
                                        (checked,)).fetchone()[0], 0)
            self.assertGreater(db.execute("SELECT last_success FROM checkpoints WHERE account_id='work-gmail'").fetchone()[0], checked)
        mail = {'id': 'new', 'threadId': 'new', 'internalDate': '1791540000000', 'labelIds': ['INBOX'], 'snippet': 'Hi',
                'payload': {'headers': [{'name': 'From', 'value': 'a@example.net'}, {'name': 'Subject', 'value': 'Hi'}],
                            'mimeType': 'text/plain', 'body': {'data': 'SGk='}}}
        def brings_one(config, account, api, version, method, params, scope):
            if method == 'gmail.users.history.list':
                return {'historyId': '501', 'history': [{'messagesAdded': [{'message': {'id': 'new', 'labelIds': ['INBOX']}}]}]}
            return mail if method == 'gmail.users.messages.get' else google(config, account, api, version, method, params, scope)
        with patch_everywhere(sources, 'gog_read', brings_one):
            self.assertEqual(machine_sources_gmail.sync_gmail(self.store, {}, ACCOUNT)['events'], 1)
        with self.store.connect() as db:  # a read that brought something keeps its row
            self.assertEqual(db.execute("SELECT signals FROM sync_activity WHERE account_id='work-gmail' AND at>? AND status='success'",
                                        (checked,)).fetchall()[0][0], 1)
        print(f'\ngmail pace: 60 empty reads, {sum(google.calls.values())} calls (~180 quota units), {cpu:.2f} s CPU in this process')


if __name__ == '__main__':
    unittest.main()
