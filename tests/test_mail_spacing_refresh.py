"""On-upgrade paragraph repair, through the history worker and the sealed event store."""
import base64
from contextlib import closing
import datetime as dt
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from machine.search import embeddings
from machine import main
from machine.app import history
from machine.sources.gmail import message_event
from machine.sources.salesflare import salesflare_email_event
from pinned import pinned
from machine.sources.reading import SourceError


NOW = '2026-12-12T12:00:00+00:00'
BEFORE_FIX = '2026-12-11T13:00:00+00:00'
RECENT = '2026-12-09T12:00:00+00:00'
OLDER = '2026-10-20T12:00:00+00:00'
CRM = {'id': 'crm', 'service': 'salesflare', 'email': 'owner@example.com', 'user_id': 1,
       'team_id': 1, 'app_base': 'https://crm.example', 'boundary': 'work:Example'}
MAIL = [{'id': service, 'service': service, 'email': 'owner@example.com', 'boundary': 'work:Example'}
        for service in ('gmail', 'outlook', 'imap')]
CRM_INFO = {'id': 8, 'name': 'Example', 'domain': 'example.org'}


def raw_mail(ref, when=RECENT, content='<p>Alpha.</p><p>Beta.</p>'):
    return {'id': ref, 'threadId': 'thread-' + ref, 'labelIds': ['INBOX'],
            'internalDate': str(int(dt.datetime.fromisoformat(when).timestamp() * 1000)),
            'payload': {'mimeType': 'text/html', 'headers': [{'name': 'Subject', 'value': 'Example'},
                                                            {'name': 'From', 'value': 'sender@example.org'}],
                        'body': {'data': base64.urlsafe_b64encode(content.encode()).decode()}}}


class Refresh(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = main.Store(self.path, protect=True)
        self.accounts = [CRM, *MAIL]
        self.calls, self.mail, self.feed = [], {}, []
        self.app = self.make_app()
        self.enterContext(pinned(NOW))
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_dig_done',?)", (NOW,))
        self.enterContext(patch.object(history, 'free_disk', return_value=True))
        self.enterContext(patch.object(history, 'free_memory', return_value=True))

    def make_app(self):
        app = object.__new__(main.App)
        app.store = self.store
        app.config = {'accounts': self.accounts, 'history_days': 0}
        app.collector_resting = {a['id'] for a in self.accounts}
        app.HISTORY_SOURCES = {'mail': (self.make_mail, message_event)}
        return app

    def make_mail(self, config, account):
        test = self

        class Reader:
            def profile(self):
                test.calls.append((account['id'], 'profile'))

            def get(self, resource, params):
                test.assertEqual(params, {'format': 'full'})
                ref = resource.removeprefix('messages/')
                test.calls.append((account['id'], ref))
                result = test.mail[(account['id'], ref)]
                if isinstance(result, Exception):
                    raise result
                return result

        return Reader()

    def make_crm(self, config, account):
        test = self

        class Reader:
            def profile(self):
                test.calls.append(('crm', 'profile'))

            def get(self, path, params):
                test.assertEqual(path, '/accounts/8/feed')
                test.assertEqual((params['types'], params['limit']), ('email', 100))
                test.calls.append(('crm', 'feed'))
                return [item for item in test.feed if params['after'] < item['time'] < params['before']]

        return Reader()

    def keep(self, event, *, kind=None, history_row=False, ingested=BEFORE_FIX, body=None):
        old = {**event, 'kind': kind or event['kind'],
               'body': body if body is not None else event['body'].replace('Alpha.\n\nBeta.', 'Alpha.\nBeta.')}
        account = event['account_id']
        with pinned(ingested):
            self.store.commit_page(account, {'mode': 'incremental'}, [old])
        with self.store.connect() as db:
            found = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?',
                               (account, event['source_id'])).fetchone()[0]
            db.execute('UPDATE events SET deferrals=2,history=?,analyzed_version=version WHERE id=?',
                       (int(history_row), found))
        return found

    def mailbox(self, account, ref, when=RECENT, **options):
        raw = self.mail[(account['id'], ref)] = raw_mail(ref, when)
        return self.keep(message_event(account, raw), **options)

    def row(self, event_id):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM events WHERE id=?', (event_id,)).fetchone())

    def test_sealed_salesflare_body_is_repaired_in_place_and_never_asked_again(self):
        self.feed = [{'id': 'other', 'time': RECENT}, {'id': 'one', 'time': RECENT,
                     'email': {'subject': 'Example', 'user_id': 2,
                               'addresses': {'from': {'email': 'sender@example.org'}},
                               'body': [{'type': 'text/html', 'content': '<p>Alpha.</p><p>Beta.</p>'}]}}]
        correct = salesflare_email_event(CRM, CRM_INFO, {}, self.feed[1])
        event_id = self.keep(correct)
        with closing(sqlite3.connect(self.path)) as db, db:
            # Open a sealed store with the pre-repair schema, as an upgrade does.
            db.execute('DROP INDEX events_mail_spacing')
            db.execute('ALTER TABLE events DROP COLUMN mail_spacing_checked')
        self.store = main.Store(self.path)
        self.app = self.make_app()
        before = self.row(event_id)
        with self.store.connect() as db:
            db.execute('INSERT INTO event_vectors (event_id,version,model,dims,vector) VALUES(?,?,?,?,?)',
                       (event_id, before['version'], 'example', 1, embeddings.pack([1.0])))
        with patch.object(history, 'Salesflare', self.make_crm):
            with self.assertLogs('personal-assistant', level='INFO') as log:
                self.assertTrue(self.app.history_step())
            self.assertIn('history mail spacing checked=1 refreshed=1', '\n'.join(log.output))
            self.store = main.Store(self.path)
            self.app = self.make_app()
            self.assertFalse(self.app.history_step())
        self.assertEqual(self.calls, [('crm', 'profile'), ('crm', 'feed')])
        after = self.row(event_id)
        self.assertEqual(after['body'], correct['body'])
        self.assertNotEqual(after['content_hash'], before['content_hash'])
        self.assertEqual(after, {**before, 'body': correct['body'], 'content_hash': after['content_hash'], 'mail_spacing_checked': 1})
        with closing(sqlite3.connect(self.path)) as db:
            sealed = db.execute('SELECT body,metadata FROM events WHERE id=?', (event_id,)).fetchone()
            self.assertIsInstance(sealed[0], bytes)
            self.assertNotIn(b'Alpha.', sealed[0])
            self.assertIn('mc1_sealed', json.loads(sealed[1]))
            self.assertEqual(db.execute('SELECT count(*) FROM event_versions').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT vector FROM event_vectors').fetchone()[0], embeddings.pack([1.0]))
        self.assertEqual([e['id'] for e in self.store.events(['crm'], query='Alpha Beta')], [event_id])
        self.assertEqual(self.store.commit_page(CRM['id'], None, [correct], record_sync=False), 0)

    def test_all_mailbox_kinds_recent_then_older_and_no_reads_for_new_rows(self):
        gmail, outlook, imap = MAIL
        old = self.mailbox(gmail, 'old', OLDER, history_row=True)
        wanted = [self.mailbox(gmail, 'gmail'), self.mailbox(outlook, 'ms', kind='ms_graph.message'),
                  self.mailbox(outlook, 'outlook', kind='outlook.message'), self.mailbox(imap, 'imap', kind='imap.message')]
        new = self.mailbox(gmail, 'new', ingested=NOW, body='Alpha.\n\nBeta.')
        for _ in range(4):
            self.assertTrue(self.app.history_step())
        self.assertFalse(self.app.history_step())
        self.assertEqual([(a, r) for a, r in self.calls if r != 'profile'],
                         [('gmail', 'gmail'), ('outlook', 'outlook'), ('outlook', 'ms'), ('imap', 'imap'), ('gmail', 'old')])
        for event_id in (*wanted, old):
            self.assertEqual(self.row(event_id)['body'], 'Alpha.\n\nBeta.')
            self.assertEqual(self.row(event_id)['analyzed_version'], 1)
            self.assertEqual(self.row(event_id)['mail_spacing_checked'], 1)
        self.assertEqual(self.row(new)['mail_spacing_checked'], 0)
        self.assertEqual(self.row(old)['history'], 1)

    def test_changed_words_missing_message_and_unmodified_plain_text_keep_their_original_body(self):
        gmail = MAIL[0]
        changed = self.mailbox(gmail, 'changed')
        missing = self.mailbox(gmail, 'missing')
        plain = self.mailbox(gmail, 'plain', body='Alpha.\n\nBeta.')
        self.mail[('gmail', 'changed')] = raw_mail('changed', content='<p>Alpha.</p><p>Different.</p>')
        self.mail[('gmail', 'missing')] = SourceError('gone', 404)
        before = {i: self.row(i) for i in (changed, missing, plain)}
        self.assertTrue(self.app.history_step())
        self.assertFalse(self.app.history_step())
        for i in before:
            self.assertEqual(self.row(i), {**before[i], 'mail_spacing_checked': 1})

    def test_onboarding_live_and_rate_limit_take_priority_and_a_failed_read_resumes(self):
        gmail = MAIL[0]
        event_id = self.mailbox(gmail, 'waiting')
        with self.store.connect() as db:
            db.execute("DELETE FROM milestones WHERE name='first_dig_done'")
        self.assertFalse(self.app.history_step())
        self.assertEqual(self.calls, [])
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_dig_done',?)", (NOW,))
        self.app.collector_resting.remove('gmail')
        self.assertFalse(self.app.history_step())
        self.assertEqual(self.calls, [])
        self.app.collector_resting.add('gmail')
        self.mail[('gmail', 'waiting')] = SourceError('quota', 429, retry_after=4000)
        self.assertTrue(self.app.history_step())
        self.assertEqual(self.row(event_id)['mail_spacing_checked'], 0)
        self.assertGreater(self.app.history_rested, history.time.monotonic() + 3900)
        self.assertFalse(self.app.history_step())
        self.mail[('gmail', 'waiting')] = raw_mail('waiting')
        self.app = self.make_app()  # the rate limit is over, and a restart still finds the unprocessed row
        self.assertTrue(self.app.history_step())
        self.assertEqual(self.row(event_id)['body'], 'Alpha.\n\nBeta.')

    def test_mailbox_batch_stays_inside_the_history_budget(self):
        for index in range(history.MAIL_SPACING_PAGE + 1):
            self.mailbox(MAIL[0], f'message-{index}')
        self.assertTrue(self.app.history_step())
        self.assertEqual(len(self.calls), 1 + history.MAIL_SPACING_PAGE)
        self.assertTrue(self.app.history_step())
        self.assertEqual(len(self.calls), 3 + history.MAIL_SPACING_PAGE)
        self.assertFalse(self.app.history_step())


if __name__ == '__main__':
    unittest.main()
