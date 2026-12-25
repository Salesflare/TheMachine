"""The owner withdrew The Machine's access in their Google or Microsoft account: one known state that asks to connect it again.
It is told apart from a 401 that is the broker's own trouble by what the broker says, tried again every few hours, at once
after signing in again (also when the service restarted in between), logged once and never in the error reports."""
import datetime as dt
import io
import json
import logging
import re
import tempfile
import threading
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

import assistant
from machine import config as machine_config
from machine import connection_state
from machine.app import sync
from machine.sources import google_api, mail_grants, ms_graph, reading
from machine.sources.connectors import CONNECTOR_HELPERS, load_connector

REVOKED = {'error': 'access was revoked; connect the account again'}
MOVED = {'error': 'this Machine has no sign-in for that account; connect it again'}
UNKNOWN = {'error': 'unknown machine'}
GMAIL = {'id': 'acme-gmail', 'service': 'gmail', 'transport': 'broker', 'email': 'sam@acme.example', 'boundary': 'work:Acme'}
CALENDAR = {**GMAIL, 'id': 'acme-calendar', 'service': 'calendar', 'calendar_id': 'primary'}
MAIL_READ = 'https://www.googleapis.com/auth/gmail.readonly'


class Base(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        (root / 'token').write_text('machine-token')
        self.config = {'database': str(root / 'events.sqlite'), 'accounts': [GMAIL, CALENDAR],
                       'credentials': {p + '-broker': str(root / 'token') for p in ('google', 'google_meet', 'google_tasks', 'microsoft')},
                       **{p + '_broker': {'url': f'https://cloud.example/{p}'} for p in ('google', 'google_meet', 'google_tasks', 'microsoft')}}
        self.answer, self.asked = (401, REVOKED), 0
        google_api._tokens.clear()
        ms_graph._tokens.clear()
        for module in (google_api, ms_graph):
            fake = mock.patch.object(module.urllib.request, 'urlopen', self.broker)
            fake.start()
            self.addCleanup(fake.stop)

    def broker(self, request, timeout=None):
        self.asked += 1
        status, said = self.answer
        raise urllib.error.HTTPError(request.full_url, status, 'no', {}, io.BytesIO(json.dumps(said).encode() if isinstance(said, dict) else said))

    def read(self, account):
        with self.assertRaises(reading.SourceError) as caught:
            if account['service'] == 'gmail':
                reading.gog_read(self.config, account, 'gmail', 'v1', 'gmail.users.getProfile', {'userId': 'me'}, MAIL_READ)
            else:
                reading.gog_read(self.config, account, 'calendar', 'v3', 'calendar.events.list', {'calendarId': 'primary'},
                                 'https://www.googleapis.com/auth/calendar.readonly')
        return caught.exception

    def connector(self, service, method, params):
        account = {'id': 'acme-' + service, 'service': service, 'transport': 'broker', 'email': 'sam@acme.example', 'boundary': 'work:Acme'}
        with self.assertRaises(reading.SourceError) as caught:
            source = load_connector(service).Source(self.config, account, CONNECTOR_HELPERS)
            getattr(source, 'get' if service == 'google_meet' else 'call')(method, params)
        return caught.exception


class WhatTheBrokerSays(Base):
    def test_withdrawn_is_its_own_state(self):
        for said in (REVOKED, MOVED):
            self.answer = (401, said)
            for account in (GMAIL, CALENDAR):
                error = self.read(account)
                self.assertEqual((str(error), error.retry_after), (account['service'] + ':google_signin_expired', 3 * 3600))

    def test_any_other_401_is_not(self):
        for said in (UNKNOWN, {}, b'<html>', b''):
            self.answer = (401, said)
            error = self.read(GMAIL)
            self.assertEqual((str(error), reading.signin_ended(error), reading.transient(error)), ('google_broker_unreachable', False, True))
            self.assertFalse(connection_state.HELP.search(str(error)))  # "Reconnecting automatically", never "Needs your help"

    def test_meet_tasks_and_to_do_say_the_same(self):
        for service, method, params in (('google_meet', 'meet.conferenceRecords.list', {}), ('google_tasks', 'tasks.tasklists.list', {}), ('ms_todo', 'me', {})):
            self.answer = (401, REVOKED)
            error = self.connector(service, method, params)
            self.assertEqual((error.category, error.retry_after), (service + '_signin_expired', 3 * 3600))
            self.assertTrue(reading.signin_ended(error))
            self.assertRegex(str(error), machine_config.SIGNIN_ERROR)
            self.answer = (401, UNKNOWN)
            self.assertFalse(reading.signin_ended(self.connector(service, method, params)), service)


class Collector(Base):
    """The account's own loop (App.collector) over a day, with a made-up clock: only its waits pass time."""

    def setUp(self):
        super().setUp()
        self.store = assistant.Store(Path(self.config['database']))
        self.app = object.__new__(assistant.App)
        self.app.config, self.app.store, self.app.stop = self.config, self.store, threading.Event()

    def row(self, account):
        with self.store.connect() as db:
            return db.execute('SELECT retry_at,error,error_at,failures FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()

    def test_signing_in_again_reads_at_once_also_after_a_restart(self):
        self.store.failed(GMAIL['id'], self.read(GMAIL), 'gmail')
        since = self.row(GMAIL)['error_at']
        self.assertFalse(reading.gog_signed_in_since(self.config, GMAIL, since))
        mail_grants.put(self.config, 'google', 'kim@acme.example', 'made-up-token')
        self.assertFalse(reading.gog_signed_in_since(self.config, GMAIL, since))  # someone else's
        before = (dt.datetime.fromisoformat(since) - dt.timedelta(seconds=5)).isoformat()
        mail_grants.put(self.config, 'google', GMAIL['email'], 'made-up-token')
        self.assertTrue(reading.gog_signed_in_since(self.config, GMAIL, before))
        with self.store.connect() as db:
            db.execute('UPDATE checkpoints SET error_at=? WHERE account_id=?', (before, GMAIL['id']))
        self.assertFalse(self.app.wait_for_retry(GMAIL, self.row(GMAIL)))  # no wait
        self.assertIsNone(self.row(GMAIL)['retry_at'])

    def test_one_line_in_the_log_and_a_try_every_three_hours(self):
        waits = []

        def wait(account, row):  # three waits, each to its end
            waits.append((dt.datetime.fromisoformat(row['retry_at']) - dt.datetime.fromisoformat(row['error_at'])).total_seconds())
            return len(waits) > 3
        self.app.wait_for_retry = wait
        self.app.resume_wait = lambda *a: 0
        self.app.sync_retrying = lambda account, *a, **k: (_ for _ in ()).throw(self.read(account))
        with self.assertLogs(sync.LOG, logging.INFO) as logged:
            self.app.collector(GMAIL)
        about = [r for r in logged.records if 'acme-gmail' in r.getMessage()]
        self.assertEqual([(r.levelname, r.getMessage()) for r in about], [('INFO', 'sync account=acme-gmail waits: its sign-in ended (gmail:google_signin_expired)')])
        self.assertEqual((len(waits), {round(w, -2) for w in waits}), (4, {10800}))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
