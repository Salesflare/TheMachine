"""A sealed Fleet's Graph can read its mail while the owner writes."""
import contextlib
import json
from pathlib import Path
import sqlite3
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
import unittest
from unittest.mock import Mock, patch

from machine.fleet import network_crypto as nc
from machine.shared_graph import core as sg
from machine.main import Store

FLEET = 'fleet'
MEMBER = 'member'
AT = '2026-01-01T00:00:00+00:00'


class Receiver(sg.SharedGraph):
    _public = staticmethod(lambda group, member: None)


class GraphWriter(unittest.TestCase):
    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.store = Store(Path(home.name) / 'events.sqlite', protect=True)
        self.box = Receiver()
        self.box.connect = self.store.connect
        with self.store.connect() as db:
            db.execute('CREATE TABLE fleet_meta(key TEXT PRIMARY KEY,value TEXT NOT NULL)')
            sg.ensure(db)
            db.execute('CREATE TABLE owner_write(n INTEGER)')

    def test_large_sealed_incoming_graph_does_not_block_an_owner_write(self):
        mails, tag = 4200, 'a' * 32
        with self.store.connect() as db:
            db.execute('INSERT INTO team_sources(fleet,member,seq,at) VALUES(?,?,?,?)', (FLEET, MEMBER, 20, AT))
            body = lambda attachments: db.sealer.seal(json.dumps({'messages': [{'body': 'Synthetic ' * 2000, 'attachments': attachments}]}))
            # Random sealing per row keeps the read out of the sealer's open-value cache.
            db.executemany('INSERT INTO team_mail(fleet,member,tag,seq,body,at) VALUES(?,?,?,?,?,?)',
                           ((FLEET, MEMBER, format(i, '032x'), 2, body([{'file': tag}] if i == mails - 1 else []), AT) for i in range(mails)))
        scan = threading.Event()

        def authorizer(action, table, column, *_):
            if action == sqlite3.SQLITE_READ and table == 'team_mail' and column == 'body':
                scan.set()
            return sqlite3.SQLITE_OK

        @contextlib.contextmanager
        def observed():
            with self.store.connect() as db:
                db.set_authorizer(authorizer)
                yield db

        self.box.connect = observed
        header = {'id': 'b' * 32, 'fleet': FLEET, 'from': MEMBER, 'kind': 'file', 'seq': 10, 'tag': tag, 'at': AT}
        with ThreadPoolExecutor(max_workers=1) as pool:
            processing = pool.submit(self.box._apply, {'id': FLEET}, header, {'data': nc.b64(b'Test attachment')}, 'key',
                                     {'ct': nc.b64(b'test'), 'sig': 'signature'})
            self.assertTrue(scan.wait(10))
            started = time.monotonic()
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                waited = time.monotonic() - started
                before = not db.execute('SELECT count(*) FROM team_files').fetchone()[0]
                db.execute('INSERT INTO owner_write VALUES(1)')
            processing.result(20)
        print(f'Synthetic sealed Graph: {mails} threads, owner writer waited {waited * 1000:.1f} ms', flush=True)
        # A write in the middle of the reading, as the file isn't kept yet. On a busy computer the reading can be over first: then the wait says it
        self.assertTrue(before or waited < .250, waited)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT tag FROM team_files').fetchone()[0], tag)
            self.assertEqual(db.execute('SELECT n FROM owner_write').fetchone()[0], 1)

    def test_interruption_rolls_back_a_signed_batch_and_next_attempt_can_apply_it(self):
        header = {'id': 'b' * 32, 'fleet': FLEET, 'from': MEMBER, 'kind': 'snapshot', 'seq': 10, 'at': AT}
        record = {'r': 'c' * 32, 't': 'person', 'name': 'Example'}
        args = ({'id': FLEET}, header, {'records': [record]}, 'key', {'ct': nc.b64(b'test'), 'sig': 'signature'})
        write = self.box._write_records

        def interrupted(*a):
            write(*a)
            raise RuntimeError('interrupted before commit')

        with patch.object(self.box, '_write_records', side_effect=interrupted), self.assertRaisesRegex(RuntimeError, 'interrupted'):
            self.box._apply(*args)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM team_blobs').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM team_records').fetchone()[0], 0)
        self.box._apply(*args)
        with self.assertRaises(sg.Had):
            self.box._apply(*args)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM team_blobs').fetchone()[0], 1)
            self.assertEqual(db.execute('SELECT rid,typeof(body) FROM team_records').fetchone()[:], (record['r'], 'blob'))
            self.assertEqual(db.execute('SELECT seq FROM team_sources').fetchone()[0], 10)

    def test_an_older_file_is_not_kept_when_its_mail_is_removed_during_the_read(self):
        tag = 'a' * 32
        with self.store.connect() as db:
            db.execute('INSERT INTO team_sources(fleet,member,seq,at) VALUES(?,?,?,?)', (FLEET, MEMBER, 20, AT))
            db.execute('INSERT INTO team_mail(fleet,member,tag,seq,body,at) VALUES(?,?,?,?,?,?)',
                       (FLEET, MEMBER, 'c' * 32, 2, json.dumps({'messages': [{'attachments': [{'file': tag}]}]}), AT))
        header = {'id': 'b' * 32, 'fleet': FLEET, 'from': MEMBER, 'kind': 'file', 'seq': 10, 'tag': tag, 'at': AT}
        args = ({'id': FLEET}, header, {'data': nc.b64(b'Test attachment')}, 'key', {'ct': nc.b64(b'test'), 'sig': 'signature'})
        listed = sg.listed_files

        def mail_gone(*a, **kw):
            answer = listed(*a, **kw)
            with self.store.connect() as db:
                db.execute('DELETE FROM team_mail')
            return answer

        with patch.object(sg, 'listed_files', side_effect=mail_gone), self.assertRaises(sg.Later):
            self.box._apply(*args)
        with self.assertRaisesRegex(ValueError, 'no longer shared'):
            self.box._apply(*args)
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM team_blobs WHERE kind='file'").fetchone())

    @staticmethod
    def update(kind, seq, **body):
        return {'cursor': seq, 'header': {'id': format(seq, '032x'), 'kind': kind, 'seq': seq,
                                          'from': MEMBER, 'fleet': FLEET, 'at': AT},
                'body': body, 'ct': nc.b64(b'test'), 'sig': 'signature'}

    def take(self, item):
        return self.box._apply({'id': FLEET}, item['header'], item['body'], 'key', item)

    def test_unrelated_publisher_write_does_not_defer_the_delta(self):
        self.take(self.update('snapshot', 10))
        records = self.box._records

        def preparing(*args):
            with self.store.connect() as db:
                db.execute('INSERT INTO team_records(fleet,member,rid,kind,body,at) VALUES(?,?,?,?,?,?)',
                           (FLEET, 'other', 'a' * 32, 'person', '{}', AT))
            return records(*args)

        with patch.object(self.box, '_records', side_effect=preparing):
            self.take(self.update('delta', 11, prev=10))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT seq FROM team_sources WHERE member=?', (MEMBER,)).fetchone()[0], 11)

    def test_a_deferred_delta_holds_the_cursor_and_the_next_withdrawal(self):
        record = {'r': 'a' * 32, 't': 'person', 'name': 'Example'}
        self.take(self.update('snapshot', 9, records=[record]))
        items = [self.update('delta', 11, prev=10), self.update('delta', 12, prev=11, removed=[record['r']])]
        meta, acknowledgments = {'graph_cursor': 9}, []
        self.box.meta, self.box.set_meta = meta.get, meta.__setitem__
        self.box.graph_take = Mock(side_effect=self.take)
        self.box.relay = Mock()

        def relay(method, route, body=None, **_):
            if method == 'POST':
                acknowledgments.extend(body['ids'])
                return {}
            self.assertEqual(route, '/graph?after=9&limit=50')
            return {'items': items}

        self.box.relay.call.side_effect = relay
        records = self.box._records

        def preparing(*args):
            with self.store.connect() as db:
                db.execute('UPDATE team_sources SET seq=10 WHERE fleet=? AND member=?', (FLEET, MEMBER))
                db.execute('UPDATE team_records SET at=? WHERE fleet=? AND member=?', ('2026-01-02', FLEET, MEMBER))
            return records(*args)

        with patch.object(self.box, '_records', side_effect=preparing):
            self.box.graph_fetch()
        self.box.graph_take.assert_called_once_with(items[0])
        self.assertEqual(meta['graph_cursor'], 9)
        self.assertEqual(acknowledgments, [])
        self.box.graph_fetch()
        self.assertEqual(meta['graph_cursor'], 12)
        self.assertEqual(acknowledgments, [item['header']['id'] for item in items])
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM team_records').fetchone())
            self.assertEqual(db.execute('SELECT seq FROM team_sources').fetchone()[0], 12)


if __name__ == '__main__':
    unittest.main()
