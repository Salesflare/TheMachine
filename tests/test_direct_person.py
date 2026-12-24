"""Someone's direct conversation (inbox.direct_person): the same message as reading them all newest first finds, without that."""
import contextlib
import json
import os
import random
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine import mail_senders
from machine.app import inbox
from machine.graph import core as graph
from machine.main import Store
from machine.search import newest
from machine.store import inbox_threads, message_view

OWN = {'owner@example.com', 'me@home.example'}
PEOPLE = ['pat@client.example', 'sam@client.example', 'at@client.example', 'only-copied@client.example', 'nobody@client.example']
MEMBERS = ['U02AB3CD4', 'U02AB3CD5', 'U02AB3CD6']


def event(account, n, kind, metadata):
    return {'source_id': f'{kind}{n}', 'kind': kind, 'account_id': account, 'title': 'Hello', 'body': 'Hello there', 'url': None, 'deleted': False,
            'occurred_at': f'2026-{1 + n // 250:02d}-{1 + n // 10 % 25:02d}T{n % 10:02d}:00:00+00:00', 'metadata': metadata}


def messages(count, seed):
    rnd, out = random.Random(seed), []
    for n in range(count):
        if n % 2:
            who = rnd.choice(MEMBERS[:2])
            channel = rnd.choice(['C1', 'D' + who, 'G7', 'E1'])
            m = {'channel_id': channel, 'user_id': rnd.choice([who, 'U02OWNER01'])}
            if channel[0] == 'D' and rnd.random() < .9:  # some rows were kept without the channel's name
                m['channel_name'] = 'DM ' + who
            out.append(event('slack', n, 'slack.message', m))
            continue
        some = lambda k: ', '.join(rnd.choice(['Pat <Pat@Client.example>', 'sam@client.example', 'cat@client.example', 'Owner <Owner@example.com>',
                                               'me@home.example', 'undisclosed-recipients:;']) for _ in range(k))
        m = {'thread_id': f't{n}', 'from': some(1), 'to': some(rnd.choice([0, 1, 1, 2]))}
        if rnd.random() < .1:
            m = {'thread_id': f't{n}', 'from': 'owner@example.com', 'to': rnd.choice(['', 'me@home.example']), rnd.choice(['cc', 'bcc']): 'only-copied@client.example'}
        if rnd.random() < .2:
            m['labels'] = ['SPAM']
        out.append(event('mail', n, 'gmail.message', m))
    return out


def by_reading_all(db, account, kind, key):
    for r in db.execute('SELECT * FROM events WHERE account_id=? AND kind=? AND deleted=0 ORDER BY occurred_at DESC,id DESC', (account, kind)):
        m = json.loads(r['metadata'])
        if kind == 'slack.message':
            hit = not message_view.in_group(kind, m) and graph.slack_dm_user(m) == key
        else:
            hit = {a for f in ('from', 'to', 'cc', 'bcc') for _, a in mail_senders.addresses(m.get(f))} - OWN == {key}
        if hit and inbox.last_word(kind, m, r['title']):
            return {'event': r['id']}
    return {}


class DirectPersonTests(unittest.TestCase):
    def store(self, found):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        store = Store(Path(folder.name) / 'events.sqlite')
        for account in ('mail', 'slack'):
            store.commit_page(account, {}, [e for e in found if e['account_id'] == account])
        return store

    def test_the_same_as_reading_them_all(self):
        hits = 0
        for seed in range(6):
            with self.store(messages(700, seed)).connect() as db:
                for account, kind, keys in (('mail', 'gmail.message', PEOPLE), ('slack', 'slack.message', MEMBERS)):
                    for key in keys:
                        with self.subTest(seed=seed, key=key):
                            wanted = by_reading_all(db, account, kind, key)
                            hits += bool(wanted)
                            self.assertEqual(inbox.direct_person(db, {'kind': kind, 'account_id': account}, key, OWN), wanted)
                            with mock.patch.object(newest, 'by_name', return_value=False):  # its index is not made yet
                                self.assertEqual(inbox.direct_person(db, {'kind': kind, 'account_id': account}, key, OWN), wanted)
        self.assertGreater(hits, 20)

    def test_nobody_found_costs_the_same_with_more_messages(self):
        def steps(count):
            found = [event('slack', n, 'slack.message', {'channel_id': f'D{n % 3}', 'channel_name': f'DM {MEMBERS[n % 2]}', 'user_id': MEMBERS[0]}) for n in range(count)]
            with self.store(found).connect() as db:
                n = [0]
                db.set_progress_handler(lambda: n.__setitem__(0, n[0] + 1) or 0, 10)
                self.assertEqual(inbox.direct_person(db, {'kind': 'slack.message', 'account_id': 'slack'}, MEMBERS[2], OWN), {})
                return n[0]
        self.assertLess(steps(1600), steps(200) * 1.5 + 20)

    def test_an_update_makes_the_indexes_after_the_start_not_during_it(self):
        store = self.store(messages(40, 1))
        with store.connect() as db:
            db.execute('DROP INDEX events_channel')
            db.execute("CREATE INDEX events_channel ON events(json_extract(metadata,'$.channel_id')) WHERE json_extract(metadata,'$.channel_id') IS NOT NULL")
            db.execute('DROP INDEX events_from_to')
        again = Store(store.path)
        with again.connect() as db:
            self.assertNotIn('occurred_at', db.execute("SELECT sql FROM sqlite_master WHERE name='events_channel'").fetchone()[0])
            self.assertFalse(newest.by_name(db))
        with mock.patch.object(newest, 'READ_AGAIN', -1):  # too large for the memory: no write waits for it
            newest.late(again.connect)
        with again.connect() as db:
            self.assertFalse(newest.by_name(db))
        newest.late(again.connect)
        with again.connect() as db:
            made = db.execute('PRAGMA schema_version').fetchone()[0]
        newest.late(again.connect)  # once
        with again.connect() as db:
            self.assertEqual(db.execute('PRAGMA schema_version').fetchone()[0], made)
            for name in ('events_channel', 'events_chat', 'events_from_to'):
                self.assertIn('occurred_at', db.execute('SELECT sql FROM sqlite_master WHERE name=?', (name,)).fetchone()[0])
            for sql in (inbox.SLACK_DM, *(inbox_threads.THREAD_ID_QUERIES[key, 'id'] for key in ('channel_id', 'chat_id'))):
                plan = ' '.join(r['detail'] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, ['x'] * sql.count('?')))
                self.assertNotIn('TEMP B-TREE', plan)

    def test_a_database_too_large_for_the_memory_is_not_read_again_at_every_start(self):
        store, reads, size, gb = self.store(messages(40, 1)), [], os.path.getsize, 2 ** 30
        with store.connect() as db:
            db.execute('DROP INDEX events_from_to')

        def start(database, memory, slow=True):
            """Whether this start read the messages."""
            @contextlib.contextmanager
            def connect():
                with store.connect() as db:
                    db.set_trace_callback(lambda sql: reads.append(sql) if sql == newest.READ_ALL else None)
                    yield db
            reads.clear()
            with mock.patch.multiple(newest, READ_AGAIN=-1 if slow else 60, memory_bytes=lambda: memory * gb), \
                    mock.patch('os.path.getsize', lambda path: database * gb if str(path) == str(store.path) else size(path)):
                newest.late(connect)
            return bool(reads)
        self.assertTrue(start(1, 4))
        self.assertTrue(start(1, 4))  # it fits: a busy start was slow, not the size
        self.assertTrue(start(8, 4))
        self.assertFalse(start(8, 4))
        self.assertFalse(start(9, 4))  # larger still
        self.assertTrue(start(5, 4))  # much was deleted
        self.assertFalse(start(5, 4))
        self.assertTrue(start(5, 16, slow=False))  # a larger server: made now
        with store.connect() as db:
            self.assertTrue(newest.by_name(db))
        self.assertFalse(start(5, 16))


if __name__ == '__main__':
    unittest.main()
