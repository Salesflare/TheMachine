"""Which kinds of message each account ever held (machine/store/kinds_held.py): it never misses one, whatever happens to
the messages, and a list that looks only where it says finds the same as one that looks everywhere."""
import random
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.main import Store
from machine.search import newest
from machine.store import kinds_held

KINDS = ('gmail.message', 'slack.message', 'calendar.event', 'whatsapp.message', 'signal.message')
NOW = '2026-06-01T09:00:00+00:00'


def message(account, n, kind):
    return {'account_id': account, 'source_id': f's{n}', 'kind': kind, 'occurred_at': f'2026-0{n % 5 + 1}-{n % 28 + 1:02d}T10:00:00+00:00',
            'title': f'Message {n}', 'body': 'budget', 'metadata': {}, 'deleted': False}


class KindsHeld(unittest.TestCase):
    PROTECT = None

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = Store(self.path, protect=self.PROTECT)
        for account, kinds in (('mixed', KINDS[:3]), ('chats', KINDS[3:4]), ('quiet', KINDS[4:])):
            self.store.commit_page(account, {}, [message(account, n, kinds[n % len(kinds)]) for n in range(30)])

    def held(self, db):
        return {tuple(r) for r in db.execute('SELECT account_id,kind FROM kinds_held')} - {kinds_held.ALL}

    def there(self, db):
        return {tuple(r) for r in db.execute('SELECT DISTINCT account_id,kind FROM events')}

    def lists(self, db):
        """Every list by kinds, both readers, both ways."""
        everyone, out = ['quiet', 'mixed', 'chats', 'nobody'], []
        for kinds in ([k] for k in (*KINDS, 'telegram.message')):
            for asked in (kinds, [*kinds, 'gmail.message']):
                out.append([r['id'] for r in newest.rows(db, everyone, NOW, kinds=asked)])
                out += [newest.first_ids(db, everyone, asked, 12, oldest=oldest) for oldest in (False, True)]
        return out

    def everywhere(self, db):
        with mock.patch.object(kinds_held, 'filled', lambda db: False):
            return self.lists(db)

    def test_a_new_store_has_it_from_the_first_message(self):
        with self.store.connect() as db:
            self.assertTrue(kinds_held.filled(db))
            self.assertEqual(self.held(db), self.there(db))
            self.assertEqual(kinds_held.accounts(db, ['quiet', 'mixed', 'chats'], ['slack.message', 'whatsapp.message']), ['mixed', 'chats'])
            self.assertEqual(kinds_held.accounts(db, ['quiet', 'mixed', 'chats'], ['telegram.message']), [])
            self.assertEqual(self.lists(db), self.everywhere(db))

    def test_a_store_from_before_reads_everywhere_until_it_is_filled(self):
        with self.store.connect() as db:
            wanted = self.lists(db)
            for name in kinds_held.TRIGGERS:
                db.execute(f'DROP TRIGGER {name}')
            db.execute('DROP TABLE kinds_held')
        store = Store(self.path, protect=self.PROTECT)
        store.commit_page('quiet', {}, [message('quiet', 99, 'telegram.message')])  # new mail before it is filled
        with store.connect() as db:
            self.assertFalse(kinds_held.filled(db))
            self.assertEqual(kinds_held.accounts(db, ['quiet', 'mixed'], ['slack.message']), ['quiet', 'mixed'])
            db.execute("DELETE FROM events WHERE source_id='s99'")
            self.assertEqual(self.lists(db), wanted)
        kinds_held.fill(store.connect)
        with store.connect() as db:
            self.assertTrue(kinds_held.filled(db))
            self.assertLessEqual(self.there(db), self.held(db))
            self.assertEqual(self.lists(db), wanted)

    def test_a_trigger_that_was_missing_starts_it_over(self):
        with self.store.connect() as db:
            db.execute('DROP TRIGGER kinds_held_new')
        self.store.commit_page('chats', {}, [message('chats', 77, 'telegram.message')])  # nobody counted this one
        store = Store(self.path, protect=self.PROTECT)
        with store.connect() as db:
            self.assertFalse(kinds_held.filled(db))
        kinds_held.fill(store.connect)
        with store.connect() as db:
            self.assertEqual(kinds_held.accounts(db, ['quiet', 'chats'], ['telegram.message']), ['chats'])

    def test_it_never_misses_one_and_the_lists_stay_the_same(self):
        rnd, n = random.Random(3), 1000
        with self.store.connect() as db:
            for _ in range(300):
                what, account = rnd.random(), rnd.choice(('mixed', 'chats', 'quiet', 'later'))
                if what < .4:
                    n += 1
                    db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at) "
                               "VALUES(?,?,?,?,'','','{}',0,'',?)", (account, f's{n}', rnd.choice(KINDS), message(account, n, '')['occurred_at'], NOW))
                elif what < .7:
                    db.execute('UPDATE events SET kind=? WHERE id=(SELECT id FROM events ORDER BY random() LIMIT 1)', (rnd.choice(KINDS),))
                else:
                    db.execute('DELETE FROM events WHERE id IN (SELECT id FROM events ORDER BY random() LIMIT 2)')
                self.assertLessEqual(self.there(db), self.held(db))
            self.assertEqual(self.lists(db), self.everywhere(db))

    def test_an_account_that_is_gone_leaves_it_at_the_next_start(self):
        with self.store.connect() as db:
            db.execute("DELETE FROM events WHERE account_id='quiet'")
        kinds_held.fill(self.store.connect)
        with self.store.connect() as db:
            self.assertEqual({a for a, _ in self.held(db)}, {'mixed', 'chats'})
            self.assertTrue(kinds_held.filled(db))

    def test_a_kind_nobody_has_reads_no_message(self):
        with self.store.connect() as db:
            asked = []
            db.set_trace_callback(asked.append)
            self.assertEqual(list(newest.rows(db, ['mixed', 'chats'], NOW, kinds=['telegram.message'])), [])
            self.assertEqual(newest.first_ids(db, ['mixed', 'chats'], ['telegram.message'], 200), [])
            db.set_trace_callback(None)
        self.assertEqual([s for s in asked if 'FROM events' in s and 'max(id)' not in s], [])


class SealedKindsHeld(KindsHeld):
    """The same on a protected store."""
    PROTECT = True


if __name__ == '__main__':
    unittest.main()
