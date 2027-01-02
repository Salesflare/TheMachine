"""The conversations the owner wrote in come in first (machine/app/history.py history_lead), for the look back; the walk after it brings in the same as ever."""
import datetime as dt
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine.app import history as app_history
from machine.sources.reading import SourceError
from machine.store import findings, history

HERE = Path(__file__).resolve().parent.parent / 'evals/proactive/look-further'
sys.path[:0] = [str(HERE), str(HERE.parent.parent)]
spec = importlib.util.spec_from_file_location('play_an_import', HERE / 'play.py')
play = importlib.util.module_from_spec(spec)
spec.loader.exec_module(play)
NOW = play.run.NOW
ACCOUNT = {'id': 'w', 'service': 'gmail', 'boundary': 'work:Lintworks', 'scope': 'work', 'email': play.cases.WORK}


class Lead(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        for patch in (mock.patch.object(app_history, 'free_disk', return_value=True), mock.patch.object(app_history, 'free_memory', return_value=True),
                      mock.patch('timeutil.now', return_value=NOW.isoformat()), mock.patch.object(app_history, 'now', return_value=NOW.isoformat()),
                      mock.patch.object(app_history, 'HISTORY_YIELD', 0)):
            patch.start()
            self.addCleanup(patch.stop)

    def app(self, on=True, mails=None, **account):
        app = object.__new__(machine_main.App)
        app.store, app.collector_resting = machine_main.Store(self.folder / f'{len(list(self.folder.iterdir()))}.sqlite3'), {'w'}
        mailbox = {**ACCOUNT, **account}
        app.store.accounts = [mailbox]
        app.config = {'accounts': [mailbox], 'database': str(app.store.path), 'look_further': on, 'history_days': 45}
        app.gmail = play.Gmail([m for m in mails or play.mailbox(10) if int(m['internalDate']) / 1000 > (NOW - dt.timedelta(days=60)).timestamp()])
        app.HISTORY_SOURCES = {'mail': (app.gmail, machine_main.message_event)}
        with app.store.connect() as db:
            db.executemany('INSERT INTO milestones(name,at) VALUES(?,?)', [('first_import:w', NOW.isoformat()), ('first_dig_done', NOW.isoformat())])
        return app

    def step(self, app):
        app.history_step()
        with app.store.connect() as db:
            return history.get(db, 'w')

    def walk(self, app):
        for _ in range(200):
            row = self.step(app)
            if row['done_at']:
                return row
        self.fail('the walk never ended')

    def kept(self, app):
        with app.store.connect() as db:
            return {r[0]: r[1:] for r in db.execute('SELECT source_id,kind,occurred_at,title,body,metadata,history FROM events')}

    def test_the_walk_ends_with_the_same_messages_and_hardly_more_calls(self):
        plain, led = self.app(False), self.app()
        self.walk(plain)
        row = self.walk(led)
        self.assertEqual(self.kept(plain), self.kept(led))
        self.assertGreater(len(self.kept(led)), 200)
        self.assertLessEqual(led.gmail.calls, plain.gmail.calls + 5)
        self.assertEqual(row['state']['lead'].get('over'), True)

    def test_what_the_owner_wrote_is_first_and_nothing_says_those_days_are_in(self):
        app = self.app()
        while True:
            row = self.step(app)
            self.assertIsNone(row['oldest'])  # the look back's month and the card go by it
            if row['state']['lead'].get('over'):
                break
        ids, begin = set(self.kept(app)), (NOW - dt.timedelta(days=30)).timestamp() * 1000
        mine = {m['threadId'] for m in app.gmail.all if 'SENT' in m['labelIds'] and begin < int(m['internalDate']) < (NOW - dt.timedelta(days=7)).timestamp() * 1000}
        self.assertTrue(mine)
        self.assertEqual({app.gmail.by_id[i]['threadId'] for i in ids}, mine)
        self.assertTrue(app._look_further_due)

    def test_off_or_another_mail_service_goes_as_before(self):
        for app in (self.app(False), self.app(service='outlook'), self.app(service='imap')):
            self.assertNotIn('lead', self.step(app)['state'])

    def test_people_of_a_finding_are_read_when_it_asks(self):
        app = self.app()
        while not self.step(app)['state']['lead'].get('over'):
            pass
        other = next(m for m in app.gmail.all if 'c9' not in m['id'] and 'partner' in m['payload']['headers'][1]['value'] and m['id'] not in self.kept(app)
                     and 8 < (NOW.timestamp() - int(m['internalDate']) / 1000) / 86400 < 29)
        who = other['payload']['headers'][1]['value'].partition('<')[2].strip('>')
        with app.store.connect() as db:
            findings.ensure(db)
            findings.set_state(db, 'look_further', 'wants:w', json.dumps({'people': [who]}))
        app._look_further_due = False
        for _ in range(5):
            self.step(app)
            with app.store.connect() as db:
                if not findings.state(db, 'look_further', 'wants:w'):
                    break
        self.assertIn(other['id'], self.kept(app))
        self.assertTrue(app._look_further_due)

    def test_a_thread_that_fails_is_tried_again_and_then_left_to_the_walk(self):
        app = self.app()
        get, bad = app.gmail.get, []

        def failing(resource, params=None):
            if resource.startswith('threads/') and (not bad or resource == bad[0]):
                bad.append(resource)
                raise SourceError('upstream', 503)
            return get(resource, params)
        app.gmail.get = failing
        for _ in range(30):
            with app.store.connect() as db:  # its rest after an error is no matter here
                db.execute("UPDATE history_backfill SET state=json_remove(state,'$.error_at')")
            app.history_rested = 0.0
            if self.step(app)['state']['lead'].get('over'):
                break
        self.assertEqual(len(bad), app_history.MESSAGE_TRIES)
        self.walk(app)
        self.assertTrue({m['id'] for m in app.gmail.threads[bad[0].partition('/')[2]]} <= set(self.kept(app)))

    def test_what_is_in_the_bin_stays_there(self):
        mails = play.mailbox(6)
        gone = next(m for m in mails if 'SENT' not in m['labelIds'] and any('SENT' in o['labelIds'] and o['threadId'] == m['threadId'] for o in mails)
                    and 8 < (NOW.timestamp() - int(m['internalDate']) / 1000) / 86400 < 29)
        gone['labelIds'] = ['TRASH']
        app = self.app(mails=mails)
        while not self.step(app)['state']['lead'].get('over'):
            pass
        self.assertNotIn(gone['id'], self.kept(app))


if __name__ == '__main__':
    unittest.main()
