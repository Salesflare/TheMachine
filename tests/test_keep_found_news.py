"""Store.keep_found: mail a run's search finds is context (reviewed), unless it came in after the account's last sync.
A test persona's accountant asked for receipts a minute after the first look; a run's mailbox search found that mail
before the next sync did, kept it as reviewed, and the sync then skipped it as already collected: no to-do, ever."""
import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from seams import patch_everywhere  # noqa: E402,F401
import machine.main as machine_main
from machine.store import events


def mail(source_id, when):
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'title': 'Missing receipts for the quarter',
            'occurred_at': when.isoformat(), 'body': 'Please send the three receipts by Wednesday.', 'deleted': False,
            'metadata': {'from': 'Accountant <books@example.com>', 'thread_id': source_id, 'labels': ['INBOX']}}


class KeepFoundNews(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)

    def state(self, source_id):
        with self.store.connect() as db:
            return dict(db.execute('SELECT analyzed_version,version FROM events WHERE source_id=?', (source_id,)).fetchone())

    def test_mail_after_the_last_sync_stays_for_the_review(self):
        self.store.commit_page('work', {'cursor': 1}, [mail('old', self.now - dt.timedelta(days=3))])
        [new] = self.store.keep_found('work', [mail('new', self.now + dt.timedelta(minutes=2))])
        self.assertEqual(self.state('new'), {'analyzed_version': 0, 'version': 1})
        # the sync reaches it later and skips it as collected: it is still waiting for the review
        self.store.commit_page('work', {'cursor': 2}, [mail('new', self.now + dt.timedelta(minutes=2))])
        self.assertEqual(self.state('new')['analyzed_version'], 0)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT id FROM events WHERE source_id=?', ('new',)).fetchone()[0], new)

    def test_old_mail_a_run_looks_up_is_context(self):
        self.store.commit_page('work', {'cursor': 1}, [])
        self.store.keep_found('work', [mail('weeks', self.now - dt.timedelta(days=30))])
        self.assertEqual(self.state('weeks'), {'analyzed_version': 1, 'version': 1})

    def test_before_any_sync_what_is_found_is_context(self):
        self.store.keep_found('work', [mail('first', self.now)])
        self.assertEqual(self.state('first'), {'analyzed_version': 1, 'version': 1})

    def test_an_id_that_is_a_number_is_found_again(self):
        # events.source_id is text: a number in a json_each list never matches it, where IN (?) did
        when = self.now - dt.timedelta(days=3)
        first = self.store.keep_found('work', [mail(7, when)])
        self.assertEqual(len(first), 1)
        self.assertEqual(self.store.keep_found('work', [mail(7, when), mail('7', when)]), first * 2)
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT source_id,version FROM events')], [('7', 1)])

    def test_a_kept_notification_with_a_number_as_id_takes_its_updates(self):
        note = {**mail(7, self.now), 'account_id': 'phone', 'kind': 'android.notification'}
        self.store.commit_page('phone', {'cursor': 1}, [note])
        self.store.config = {'accounts': [{'id': 'phone', 'service': 'android'}]}
        with patch.object(events, 'connections_healthy', return_value=set()), patch.object(events, 'connected_apps', return_value={'app': 'c'}), \
                patch.object(events, 'connected_app', return_value='c'), self.store.connect() as db:
            left, refs = self.store.connected_app_repeats(db, 'phone', [note, {**note, 'source_id': 8}])
        self.assertEqual(([e['source_id'] for e in left], len(refs)), ([7], 1))


if __name__ == '__main__':
    unittest.main()
