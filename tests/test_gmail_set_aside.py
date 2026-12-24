"""A new mail Gmail keeps failing on waits while the rest of the mailbox comes in (machine/sources/gmail.py Round)."""
import base64
import datetime as dt
from pathlib import Path
import tempfile
import unittest

import machine.main as machine_main
from machine.sources import gmail
from seams import patch_everywhere
from machine.sources import reading as sources

ACCOUNT = {'id': 'work-gmail', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@example.com'}
START = dt.datetime(2026, 11, 6, 9, tzinfo=dt.timezone.utc)


def mail(name):
    return {'id': name, 'threadId': name, 'internalDate': str(int(START.timestamp() * 1000)), 'labelIds': ['INBOX'],
            'payload': {'mimeType': 'text/plain', 'headers': [{'name': 'Subject', 'value': name}, {'name': 'From', 'value': 'Sam <sam@example.org>'}],
                        'body': {'data': base64.urlsafe_b64encode(b'Hello').decode()}}}


class SetAside(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.commit_page(ACCOUNT['id'], {'mode': 'incremental', 'history_id': '500', 'after': 0}, [])
        self.broken, self.read, self.at = set(), [], START

    def google(self, config, account, api, version, method, params, scope):
        if method == 'gmail.users.getProfile':
            return {'emailAddress': account['email'], 'historyId': str(500 + len(self.new))}
        if method == 'gmail.users.history.list':
            return {'historyId': str(500 + len(self.new)), 'history': [{'messagesAdded': [{'message': {'id': m}}]} for m in self.new[int(params['startHistoryId']) - 500:]]}
        if method == 'gmail.users.messages.get':
            self.read.append(params['id'])
            if params['id'] in self.broken:
                raise sources.SourceError('gmail', 503)
            return mail(params['id'])
        raise AssertionError(method)

    new = ()

    def round(self, *new, after=dt.timedelta(minutes=1)):
        self.new, self.read, self.at = [*self.new, *new], [], self.at + after
        with patch_everywhere(gmail, 'gog_read', self.google), patch_everywhere(gmail, 'now', return_value=self.at.isoformat()):
            return gmail.sync_gmail(self.store, {'accounts': [ACCOUNT]}, ACCOUNT)

    def kept(self):
        with self.store.connect() as db:
            return [r[0] for r in db.execute('SELECT source_id FROM events ORDER BY source_id')]

    def waiting(self):
        return self.store.checkpoint(ACCOUNT['id']).get('waiting') or {}

    def test_the_rest_comes_in_and_the_one_follows_when_it_reads(self):
        self.broken = {'m1'}
        self.round('m1', 'm2')
        self.assertEqual((self.kept(), list(self.waiting())), (['m2'], ['m1']))
        self.broken = set()
        self.round('m3')
        self.assertEqual((self.kept(), self.waiting()), (['m1', 'm2', 'm3'], {}))

    def test_after_five_tries_once_a_day_for_a_week_then_counted(self):
        self.broken = {'bad'}
        for n in range(gmail.SET_ASIDE_TRIES):
            self.round(*(['bad'] if not n else []), f'm{n}')
        self.assertEqual(self.waiting()['bad']['tries'], gmail.SET_ASIDE_TRIES)
        self.round('later')
        self.assertNotIn('bad', self.read)  # not every minute any more
        for n in range(gmail.SET_ASIDE_DAYS):
            self.assertIn('bad', self.waiting())
            self.round(f'day{n}', after=dt.timedelta(days=1, minutes=1))
            self.assertIn('bad', self.read)
        self.assertEqual(self.waiting(), {})
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['skipped_rows'], {'failed_message': 1})

    def test_trouble_at_gmail_is_an_error_and_uses_up_no_tries(self):
        self.broken = {'m1', 'm2', 'm3', 'm4', 'm5'}
        self.round_fails('m1', 'm2', 'm3', 'm4', 'm5')
        for _ in range(20):
            self.round_fails()
        self.assertEqual({v['tries'] for v in self.waiting().values()}, {0})
        self.broken = set()
        self.round()
        self.assertEqual((self.kept(), self.waiting()), (['m1', 'm2', 'm3', 'm4', 'm5'], {}))

    def round_fails(self, *new):
        with self.assertRaises(sources.SourceError):
            self.round(*new)
        self.assertEqual(self.kept(), [])

    def test_a_sign_in_or_rate_limit_error_fails_the_round_as_before(self):
        with patch_everywhere(gmail, 'gog_read', side_effect=sources.SourceError('gmail', 429)), self.assertRaises(sources.SourceError):
            gmail.sync_gmail(self.store, {'accounts': [ACCOUNT]}, ACCOUNT)


if __name__ == '__main__':
    unittest.main()
