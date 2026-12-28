"""iMessage from Messages on a Mac (machine/sources/imessage.py, machine/sending/imessage_send.py, machine/app/imessage.py,
desktop/src/imessage.rs): chat.db rows into events (text and attributedBody, groups and private chats, tapbacks,
attachments as metadata, system rows and one-time codes left out), names from Contacts, incremental reads and delivery,
taking over from an own connector without a second import, the desktop app's check-ins and sends, a Mac that went quiet,
and sends built for osascript with the text as an argument. Portable: a fixture chat.db, no Mac and no Messages."""
import datetime as dt
import json
from pathlib import Path
import re
import sqlite3
import tempfile
import threading
import types
import unittest
from unittest import mock

from machine.sending import imessage_send
import machine.main as machine_main
import next_actions
from machine import kinds, reactions, services
from machine.owner_error import OwnerError
from machine.sources import connectors, imessage as im
from machine.store.core import checkpoint
from machine.sources.reading import SourceError
import timeutil

ROOT = Path(__file__).resolve().parent.parent
RUST = (ROOT / 'desktop/src/imessage.rs').read_text()
NOW = dt.datetime(2026, 12, 14, 12, 0, tzinfo=dt.timezone.utc)
SAM, LEE, TAI = '+15555550101', 'lee@example.com', '+15555550103'
DM, GROUP, BARE = 'iMessage;-;' + SAM, 'iMessage;+;chat100200300', 'any;+;chat400500600'


def archived(text):
    """An attributedBody as Messages writes it, its string after NSString and '+' (desktop/src/imessage.rs archived)."""
    data = text.encode()
    size = bytes([len(data)]) if len(data) < 0x80 else b'\x81' + len(data).to_bytes(2, 'little')
    return (b'\x04\x0bstreamtyped\x81\xe8\x03\x84\x01@\x84\x84\x84\x12NSAttributedString\x00\x84\x84\x08NSObject\x00\x85\x92'
            b'\x84\x84\x84\x08NSString\x01\x94\x84\x01+' + size + data + b'\x86\x84\x02iI\x01')


def ns(at):
    return im.apple_ns(at)


SCHEMA = '''
CREATE TABLE handle(ROWID INTEGER PRIMARY KEY, id TEXT);
CREATE TABLE chat(ROWID INTEGER PRIMARY KEY, guid TEXT, display_name TEXT, style INTEGER);
CREATE TABLE chat_handle_join(chat_id INTEGER, handle_id INTEGER);
CREATE TABLE message(ROWID INTEGER PRIMARY KEY, guid TEXT, text TEXT, attributedBody BLOB, is_from_me INTEGER DEFAULT 0, date INTEGER,
  date_delivered INTEGER DEFAULT 0, date_read INTEGER DEFAULT 0, date_edited INTEGER DEFAULT 0, date_retracted INTEGER DEFAULT 0,
  error INTEGER DEFAULT 0, service TEXT DEFAULT 'iMessage', item_type INTEGER DEFAULT 0, handle_id INTEGER DEFAULT 0,
  associated_message_guid TEXT, associated_message_type INTEGER DEFAULT 0, associated_message_emoji TEXT, thread_originator_guid TEXT);
CREATE TABLE chat_message_join(chat_id INTEGER, message_id INTEGER);
CREATE TABLE attachment(ROWID INTEGER PRIMARY KEY, transfer_name TEXT, mime_type TEXT, total_bytes INTEGER);
CREATE TABLE message_attachment_join(message_id INTEGER, attachment_id INTEGER);
'''


class Mac:
    """A Mac's home folder with Messages' chat.db and a Contacts database."""

    def __init__(self, folder):
        self.home = Path(folder)
        path = im.database(self.home)
        path.parent.mkdir(parents=True)
        self.db = sqlite3.connect(path)
        self.db.executescript(SCHEMA)
        self.db.executemany('INSERT INTO handle VALUES(?,?)', [(1, SAM), (2, LEE), (3, TAI)])
        self.db.executemany('INSERT INTO chat VALUES(?,?,?,?)', [(1, DM, '', 45), (2, GROUP, 'Climbing crew', 43), (3, BARE, None, 43)])
        self.db.executemany('INSERT INTO chat_handle_join VALUES(?,?)', [(1, 1), (2, 1), (2, 2), (3, 2), (3, 3)])
        self.db.commit()
        book = self.home / 'Library/Application Support/AddressBook/Sources/ABC'
        book.mkdir(parents=True)
        with sqlite3.connect(book / 'AddressBook-v22.abcddb') as people:
            people.executescript('CREATE TABLE ZABCDRECORD(Z_PK INTEGER PRIMARY KEY, ZFIRSTNAME TEXT, ZLASTNAME TEXT, ZORGANIZATION TEXT);'
                                 'CREATE TABLE ZABCDPHONENUMBER(ZOWNER INTEGER, ZFULLNUMBER TEXT);'
                                 'CREATE TABLE ZABCDEMAILADDRESS(ZOWNER INTEGER, ZADDRESS TEXT);')
            people.execute("INSERT INTO ZABCDRECORD VALUES(1,'Sam','Reyes',NULL),(2,NULL,NULL,'Lee Studio')")
            people.execute("INSERT INTO ZABCDPHONENUMBER VALUES(1,'(555) 555-0101')")
            people.execute("INSERT INTO ZABCDEMAILADDRESS VALUES(2,'Lee@Example.com')")

    def add(self, chat, guid, at, text=None, body=None, me=0, handle=0, **more):
        fields = {'guid': guid, 'text': text, 'attributedBody': archived(body) if body else None, 'is_from_me': me, 'date': ns(at),
                  'handle_id': handle, **more}
        rowid = self.db.execute(f"INSERT INTO message({','.join(fields)}) VALUES({','.join('?' * len(fields))})", list(fields.values())).lastrowid
        self.db.execute('INSERT INTO chat_message_join VALUES(?,?)', (chat, rowid))
        self.db.commit()
        return rowid


class Fixture(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.mac = Mac(self.folder / 'home')
        self.addCleanup(self.mac.db.close)
        clock = mock.patch.object(im, 'now', lambda: NOW.isoformat())
        clock.start()
        self.addCleanup(clock.stop)
        self.store = machine_main.Store(self.folder / 'events.sqlite3', protect=True)
        self.account = im.new_account({'accounts': []}, im.LOCAL)

    def sync(self, account=None):
        return im.sync_local(self.store, {}, account or self.account, home=self.mac.home)

    def events(self):
        with self.store.connect() as db:
            return {json.loads(r['metadata'])['message_id']: {**dict(r), 'metadata': json.loads(r['metadata'])}
                    for r in db.execute('SELECT * FROM events WHERE account_id=? ORDER BY occurred_at', (self.account['id'],))}


class Reading(Fixture):
    def test_attributed_bodies_read_as_the_desktop_app_reads_them(self):
        self.assertEqual(im.body_text(archived('Hi there')), 'Hi there')
        self.assertEqual(im.body_text(archived('é' * 150)), 'é' * 150)  # a two-byte length
        self.assertEqual(im.body_text(b'no string here'), '')
        self.assertIn(r'\x84\x08NSString\x01\x94\x84\x01+', RUST)  # the Rust test's blob is this one

    def test_the_app_runs_the_same_queries(self):
        for name, rust in (('ROWS_SQL', 'ROWS'), ('START_SQL', 'START'), ('SENT_SQL', 'SENT'), ('CONTACTS_SQL', 'CONTACTS')):
            found = re.search(rf'^const {rust}: &str = "(.*)";$', RUST, re.M)
            self.assertEqual(json.loads('"' + found.group(1) + '"'), getattr(im, name), name)
        self.assertIn(f'const ROWS_MAX: usize = {im.ROWS_MAX};', RUST)
        self.assertIn(f'const BOOTSTRAP: u64 = {im.BOOTSTRAP_DAYS};', RUST)
        self.assertIn(json.dumps(imessage_send.SCRIPT)[1:-1], RUST)
        # a one-time code's text is left on the Mac by the same words (one_time_code), and the Machine checks again
        for words in ('verification code', 'security code', 'verificatiecode', 'one.time (?:code|password)', r'\bOTP\b'):
            self.assertIn(words, im.ONE_TIME_CODE.pattern)
        self.assertIn('const CODE_WORDS: [&str; 3] = ["verification code", "security code", "verificatiecode"];', RUST)
        # only the person turning it on in Settings connects (imessage_set): a check-in never makes or takes one over
        self.assertEqual(RUST.count('"imessage_connect"'), 1)
        self.assertNotIn('imessage_connect', RUST.split('fn round(')[1].split('\n}\n')[0].split('-> Result<bool, String> {')[1])

    def test_private_and_group_chats_with_names_from_contacts(self):
        self.mac.add(1, 'G-1', NOW - dt.timedelta(hours=3), 'Are we still on for Friday?', handle=1)
        self.mac.add(1, 'G-2', NOW - dt.timedelta(hours=2), body='Yes, 7 pm', me=1)
        self.mac.add(2, 'G-3', NOW - dt.timedelta(hours=1), 'Ropes are packed', handle=2)
        self.mac.add(3, 'G-4', NOW - dt.timedelta(minutes=30), 'Who brings snacks?', handle=3)
        self.sync()
        seen = self.events()
        self.assertEqual((seen['G-1']['title'], seen['G-1']['metadata']['chat_kind'], seen['G-1']['metadata']['from']), ('Sam Reyes', 'dm', 'Sam Reyes'))
        self.assertEqual((seen['G-2']['body'], seen['G-2']['metadata']['from_me'], seen['G-2']['metadata']['from']), ('Yes, 7 pm', True, 'You'))
        self.assertEqual((seen['G-3']['title'], seen['G-3']['metadata']['chat_kind'], seen['G-3']['metadata']['from']), ('Climbing crew', 'group', 'Lee Studio'))
        self.assertEqual(seen['G-4']['title'], f'Lee Studio, {TAI}')  # an unnamed group: its members, a number without a name as it is
        self.assertTrue(all(e['kind'] == 'imessage.message' and e['metadata']['chat_id'] for e in seen.values()))
        self.assertFalse(any(re.search(r'iMessage;|chat\d', e['title']) for e in seen.values()))  # no raw handles in titles

    def test_texts_from_a_sender_with_a_name_come_in(self):
        for n, sender in enumerate(('My Bank', 'Zo&Zo', '+15555550104(smsft)'), 11):
            self.mac.db.execute('INSERT INTO handle VALUES(?,?)', (n, sender))
            self.mac.db.execute('INSERT INTO chat VALUES(?,?,?,?)', (n, 'SMS;-;' + sender, None, 45))
            self.mac.db.execute('INSERT INTO chat_handle_join VALUES(?,?)', (n, n))
            self.mac.add(n, f'G-{n}', NOW - dt.timedelta(minutes=n), 'Your parcel arrives today', handle=n)
            self.assertFalse(im.CHAT_GUID.fullmatch('SMS;-;' + sender))  # a send still names only what Messages can answer
        self.sync()
        self.assertEqual({e['title'] for e in self.events().values()}, {'My Bank', 'Zo&Zo', '+15555550104(smsft)'})

    def test_tapbacks_attachments_system_rows_and_codes(self):
        self.mac.add(1, 'G-1', NOW - dt.timedelta(hours=3), 'Photo from the trip', handle=1)
        self.mac.add(1, 'G-2', NOW - dt.timedelta(hours=2), None, me=1, associated_message_guid='p:0/G-1', associated_message_type=2000)
        self.mac.add(1, 'G-3', NOW - dt.timedelta(hours=2), None, handle=1, item_type=1)  # someone renamed the chat
        rowid = self.mac.add(1, 'G-4', NOW - dt.timedelta(hours=1), '￼', handle=1)
        self.mac.db.execute("INSERT INTO attachment VALUES(1,'IMG_0001.HEIC','image/heic',204800)")
        self.mac.db.execute('INSERT INTO message_attachment_join VALUES(?,1)', (rowid,))
        self.mac.add(1, 'G-5', NOW - dt.timedelta(minutes=5), 'Your verification code is 482913', handle=1)
        self.mac.db.commit()
        self.sync()
        seen = self.events()
        self.assertEqual(seen['G-2']['metadata'][reactions.KEY]['emoji'], '❤️')
        self.assertEqual(seen['G-2']['metadata'][reactions.KEY]['to'], reactions.ref('G-1'))
        self.assertNotIn('G-3', seen)
        self.assertEqual((seen['G-4']['body'], seen['G-4']['metadata']['media_type']), ('Sent a photo', 'photo'))
        self.assertEqual(seen['G-4']['metadata']['attachments'], [{'name': 'IMG_0001.HEIC', 'mime': 'image/heic', 'bytes': 204800}])
        self.assertEqual(seen['G-5']['body'], '[One-time security code omitted]')

    def test_reads_are_incremental_and_delivery_follows(self):
        old = self.mac.add(1, 'G-0', NOW - dt.timedelta(days=9), 'Long ago', handle=1)
        self.mac.add(1, 'G-1', NOW - dt.timedelta(hours=3), 'Hello', handle=1)
        sent = self.mac.add(1, 'G-2', NOW - dt.timedelta(hours=2), 'Hi back', me=1)
        self.assertEqual(self.sync()['events'], 2)  # a week back, not the message of nine days ago
        self.assertNotIn('G-0', self.events())
        self.assertEqual(self.sync()['events'], 0)
        seen = ns(NOW + dt.timedelta(seconds=30))
        self.mac.db.execute('UPDATE message SET date_delivered=?,date_read=? WHERE ROWID=?', (seen, seen, sent))
        self.mac.add(1, 'G-3', NOW - dt.timedelta(minutes=1), 'Great', handle=1)
        self.mac.db.commit()
        self.sync()
        self.assertIn('G-3', self.events())
        with self.store.connect() as db:
            self.assertEqual(im.receipts(db, [self.account['id']], ['G-2']), {'G-2': 'read'})
            state = checkpoint(db, self.account['id'])
        self.assertGreaterEqual(state['after'], old)
        from machine.store import message_delivery
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute('SELECT id,kind,account_id,metadata FROM events WHERE account_id=?', (self.account['id'],))]
            states = message_delivery.for_messages(db, [self.account], rows)
        mine = next(r['id'] for r in rows if json.loads(r['metadata'])['message_id'] == 'G-2')
        self.assertEqual(states, {mine: 'read'})

    def test_a_page_full_of_delivery_updates_skips_none(self):
        before = NOW - dt.timedelta(hours=5)
        sent = [self.mac.add(1, f'G-{n}', before, f'Message {n}', me=1) for n in range(im.ROWS_MAX + 1)]
        self.assertTrue(self.sync()['more'])
        self.sync()
        self.assertEqual(len(self.events()), im.ROWS_MAX + 1)
        seen = ns(NOW + dt.timedelta(seconds=30))  # all delivered at the same moment, more than a page of them
        self.mac.db.execute(f"UPDATE message SET date_delivered=? WHERE ROWID IN ({','.join('?' * len(sent))})", (seen, *sent))
        self.mac.db.commit()
        self.assertTrue(self.sync()['more'])
        self.sync()
        with self.store.connect() as db:
            states = im.receipts(db, [self.account['id']], [f'G-{n}' for n in range(im.ROWS_MAX + 1)])
        self.assertEqual(set(states.values()), {'delivered'})
        self.assertEqual(len(states), im.ROWS_MAX + 1)
        self.assertEqual(self.sync()['events'], 0)  # and read once: nothing again after

    def test_taking_over_from_an_own_connector_brings_nothing_in_twice(self):
        self.mac.add(1, 'G-1', NOW - dt.timedelta(hours=3), 'Brought in by the own connector', handle=1)
        config = {'accounts': [{'id': 'my-imessage', 'service': 'my_imessage'}]}
        with mock.patch.object(connectors, 'own_connector', lambda s: s == 'my_imessage'):
            self.assertEqual([a['id'] for a in im.own_connectors(config)], ['my-imessage'])
        self.account['replaces'] = ['my-imessage']
        self.sync()
        self.assertEqual(self.events(), {})
        self.mac.add(1, 'G-2', NOW - dt.timedelta(minutes=1), 'New', handle=1)
        self.sync()
        self.assertEqual(list(self.events()), ['G-2'])
        from machine.app import sync as app_sync
        self.assertEqual(app_sync.sync_source(self.store, {}, {'id': 'my-imessage', 'service': 'my_imessage', 'replaced_by': 'imessage'})['events'], 0)

    def test_no_full_disk_access_is_the_owners_to_give(self):
        missing = self.folder / 'elsewhere'
        missing.mkdir()
        with self.assertRaises(SourceError) as caught:
            im.sync_local(self.store, {}, self.account, home=missing)
        self.assertEqual(caught.exception.category, 'imessage_no_access')
        from machine.sources import reading as sources
        self.assertIn('imessage_no_access', sources.OWNER_STOPS)
        self.assertEqual(im.readable(self.mac.home), None)
        with mock.patch.object(im, 'on_mac', lambda: False):
            self.assertEqual(im.readable(), 'imessage_not_mac')


class Sending(Fixture):
    def test_the_command_carries_the_chat_and_text_as_arguments(self):
        body = 'On my way "now"\nend tell'
        self.assertEqual(imessage_send.command(DM, body), ['/usr/bin/osascript', '-e', imessage_send.SCRIPT, DM, body])
        for chat in ("iMessage;-;x' OR 1=1", 'iMessage;-;', 'mail;x;y', '"; do shell script "x'):
            with self.assertRaises(ValueError):
                imessage_send.command(chat, 'x')
        self.assertEqual(imessage_send.refusal('Not authorized to send Apple events to Messages. (-1743)'), 'automation')
        self.assertEqual(imessage_send.refusal('Can’t get chat id. (-1728)'), 'no_chat')

    def test_a_send_on_this_mac_is_confirmed_by_its_own_row(self):
        calls = []

        def run(cmd, **_):
            calls.append(cmd)
            self.mac.add(1, 'G-SENT', NOW, cmd[-1], me=1)
            return types.SimpleNamespace(returncode=0, stderr='')
        transport = imessage_send.ImessageTransport({'accounts': [self.account]}, run=run, home=self.mac.home, sleep=lambda _: None)
        action = {'kind': 'imessage', 'account_id': self.account['id'], 'chat_id': DM, 'body': 'See you at 7'}
        self.assertEqual(transport.send(action, {'id': 'job1'}), {'message_id': 'imessage:G-SENT'})
        self.assertEqual(calls[0][-2:], [DM, 'See you at 7'])
        refused = imessage_send.ImessageTransport({'accounts': [self.account]}, run=lambda *a, **k: types.SimpleNamespace(returncode=1, stderr='(-1743)'),
                                                  home=self.mac.home, sleep=lambda _: None)
        self.assertEqual(refused.send(action, {'id': 'job2'}), {'rejected': 'automation'})
        self.assertIn('Automation', imessage_send.said('automation'))
        with self.assertRaises(OwnerError):
            transport.react(action, {'id': 'job3'}, '👍', None)  # Messages can't send a tapback

    def test_a_draft_goes_only_into_a_conversation_of_the_to_do(self):
        config = {'accounts': [self.account]}
        chats = {DM: {'account_id': self.account['id'], 'name': 'Sam Reyes'}}
        draft = next_actions.validate({'kind': 'imessage', 'account_id': self.account['id'], 'chat_id': DM, 'body': 'See you at 7'},
                                      config, [self.account['id']], imessage_chats=chats)
        self.assertEqual((draft['kind'], draft['to_name'], next_actions.label(draft)), ('imessage', 'Sam Reyes', 'Send'))
        self.assertTrue(next_actions.preview(draft).startswith('iMessage to Sam Reyes'))
        with self.assertRaises((ValueError, OwnerError)):
            next_actions.validate({'kind': 'imessage', 'account_id': self.account['id'], 'chat_id': GROUP, 'body': 'x'},
                                  config, [self.account['id']], imessage_chats=chats)
        self.assertEqual(kinds.SENT_IDS['imessage'], ('imessage:{message_id}',))
        # A group named like a person: its Send sheet and preview say it is a group
        chats[GROUP] = {'account_id': self.account['id'], 'name': 'Sam', 'group': True, 'group_size': 4}
        group = next_actions.validate({'kind': 'imessage', 'account_id': self.account['id'], 'chat_id': GROUP, 'body': 'See you all'},
                                      config, [self.account['id']], imessage_chats=chats)
        self.assertEqual(group['to_line'], 'iMessage group · Sam · 4 people')
        self.assertTrue(next_actions.preview(group).startswith('iMessage to the group Sam (4 people)'))


class Desktop(unittest.TestCase):
    """The desktop app on a Mac feeding a Machine elsewhere (machine/app/imessage.py)."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        folder = Path(temp.name)
        self.config_path = folder / 'config.json'
        self.config_path.write_text(json.dumps({'accounts': [{'id': 'mail', 'service': 'gmail', 'boundary': 'work:acme'}]}))
        self.app = object.__new__(machine_main.App)
        self.app.config, self.app.config_path = json.loads(self.config_path.read_text()), self.config_path
        self.app.config_stamp = self.config_path.stat().st_mtime_ns
        self.app.store = machine_main.Store(folder / 'events.sqlite3', protect=True)
        self.outbox = imessage_send.Outbox()
        patch = mock.patch.object(imessage_send, 'OUTBOX', self.outbox)
        patch.start()
        self.addCleanup(patch.stop)
        self.act = lambda name, args, dashboard=True: self.app.imessage_action(name, args, dashboard)

    def connect(self):
        made = self.act('imessage_connect', {'connection': '', 'name': 'Studio Mac'})
        self.connection = made['connection']
        return made

    def rows(self, rows=(), after=10, since=0, **more):
        return self.act('imessage_rows', {'connection': self.connection, 'rows': list(rows), 'names': {im.key_of(SAM): 'Sam Reyes'},
                                          'after': after, 'since': since, **more})

    def row(self, guid, text, **more):
        return {'rowid': 11, 'guid': guid, 'text': text, 'from_me': 0, 'date': im.apple_ns(NOW), 'handle': SAM, 'chat_guid': DM,
                'chat_style': 45, 'members': SAM, 'service': 'iMessage', **more}

    def test_only_the_owners_own_app_connects_and_sends(self):
        for name in ('imessage_connect', 'imessage_rows'):
            with self.assertRaises(OwnerError):
                self.act(name, {}, dashboard=False)
        made = self.connect()
        self.assertEqual((made['account'], made['after'], made['replaces']), ('imessage', None, False))
        account = im.app_account(self.app.config)
        self.assertEqual((account['boundary'], account['display_name'], account['transport']), ('personal:me', 'Studio Mac', im.DESKTOP))
        with self.assertRaises(OwnerError):
            self.act('imessage_rows', {'connection': '0' * 32, 'rows': [], 'after': 0, 'since': 0})
        with self.assertRaises(ValueError):
            self.rows([{'guid': 'x'}])  # no rowid, date or chat

    def test_only_settings_connects_a_check_in_never_does(self):
        self.connect()
        first = self.connection
        checked = self.act('imessage_rows', {'connection': first, 'rows': [], 'after': None, 'since': None})
        self.assertEqual((checked['after'], checked['replaces']), (None, False))  # a new one: the app starts it itself
        self.act('imessage_connect', {'connection': '', 'name': 'Other Mac'})  # another Mac takes over, from its Settings
        with self.assertRaisesRegex(OwnerError, 'Another Mac'):
            self.act('imessage_rows', {'connection': first, 'rows': [], 'after': None, 'since': None})
        config = json.loads(self.config_path.read_text())  # Disconnect on the dashboard
        config['accounts'] = [a for a in config['accounts'] if a['service'] != 'imessage']
        self.config_path.write_text(json.dumps(config))
        self.app.config = config
        with self.assertRaisesRegex(OwnerError, 'isn’t connected'):
            self.act('imessage_rows', {'connection': first, 'rows': [], 'after': None, 'since': None})
        self.assertIsNone(im.app_account(json.loads(self.config_path.read_text())))

    def test_a_check_in_stores_its_rows_and_hands_out_the_approved_sends(self):
        self.connect()
        answer = self.rows([self.row('G-1', 'Running late')])
        self.assertEqual((answer['after'], answer['sends']), (10, []))
        with self.app.store.connect() as db:
            event = db.execute("SELECT title,body FROM events WHERE account_id='imessage'").fetchone()
        self.assertEqual(tuple(event), ('Sam Reyes', 'Running late'))
        transport = imessage_send.ImessageTransport(self.app.config, outbox=self.outbox)
        transport.WAIT = 5
        action = {'kind': 'imessage', 'account_id': 'imessage', 'chat_id': DM, 'body': 'No problem'}
        result = {}
        sender = threading.Thread(target=lambda: result.update(transport.send(action, {'id': 'job1'})))
        sender.start()
        for _ in range(100):
            if self.outbox.waiting('imessage'):
                break
            sender.join(0.02)
        handed = self.rows(after=11)['sends']
        self.assertEqual(handed, [{'id': 'job1', 'chat': DM, 'body': 'No problem'}])
        self.rows(after=11, sent=[{'id': 'job1', 'guid': 'G-9'}])
        sender.join(5)
        self.assertEqual(result, {'message_id': 'imessage:G-9'})

    def test_a_send_the_mac_never_took_is_refused_and_one_it_took_stays_unknown(self):
        self.connect()
        self.rows()
        transport = imessage_send.ImessageTransport(self.app.config, outbox=self.outbox)
        transport.WAIT = 0.01
        action = {'kind': 'imessage', 'account_id': 'imessage', 'chat_id': DM, 'body': 'x'}
        self.assertEqual(transport.send(action, {'id': 'j1'}), {'rejected': 'offline'})  # asleep since its last check-in
        self.assertEqual(self.outbox.take('imessage'), [])  # and never handed out later
        item = self.outbox.put('imessage', 'j2', DM, 'x')
        self.outbox.take('imessage')
        self.assertEqual(self.outbox.wait('j2', item, 0.01), {})

    def test_a_mac_asleep_or_off_says_so_calmly_and_sends_wait_for_nothing(self):
        self.connect()
        self.rows()
        transport = imessage_send.ImessageTransport(self.app.config, outbox=imessage_send.Outbox())  # never heard from
        self.assertEqual(transport.send({'kind': 'imessage', 'account_id': 'imessage', 'chat_id': DM, 'body': 'x'}, {'id': 'j'}), {'rejected': 'offline'})
        later = (NOW + dt.timedelta(hours=1)).isoformat()
        account = im.app_account(self.app.config)
        with self.app.store.connect() as db:
            db.execute("UPDATE checkpoints SET state=json_set(state,'$.mac_last_seen',?) WHERE account_id='imessage'", (NOW.isoformat(),))
        with mock.patch.object(im, 'now', lambda: later):
            im.sync(self.app.store, self.app.config, account)
        with self.app.store.connect() as db:
            row = db.execute("SELECT * FROM checkpoints WHERE account_id='imessage'").fetchone()
            self.assertFalse(row['error'])  # no failed read, nothing for the error reports
            self.assertEqual(connectors.silent_failure(db, account, row, later)['error'], 'imessage_offline')
        self.rows()  # it wakes up and checks in
        with self.app.store.connect() as db:
            row = db.execute("SELECT * FROM checkpoints WHERE account_id='imessage'").fetchone()
            self.assertIsNone(connectors.silent_failure(db, account, row, later))
        self.act('imessage_rows', {'connection': self.connection, 'rows': [], 'after': None, 'since': None, 'problem': 'imessage_no_access'})
        with self.app.store.connect() as db:
            row = db.execute("SELECT * FROM checkpoints WHERE account_id='imessage'").fetchone()
            self.assertEqual(connectors.silent_failure(db, account, row, later)['error'], 'imessage_no_access')
            self.assertEqual(json.loads(row['state'])['after'], 10)  # a check-in without a read keeps where reads stand


class Wiring(unittest.TestCase):
    def test_the_source_is_registered_end_to_end(self):
        from machine.app import sync as app_sync
        from machine.export import inventory
        self.assertEqual(kinds.KINDS['imessage.message']['service'], 'imessage')
        self.assertEqual(kinds.KINDS['imessage.message']['react'], 'none')
        self.assertEqual(services.SERVICES['imessage']['label'], 'iMessage (Mac)')
        self.assertIn(im.DESKTOP, app_sync.PUSHED)
        self.assertIn('imessage_receipts', inventory.TABLES)
        for path in ('dashboard/logos/mono/imessage.svg',):  # its help page: test_help; no color logo, as Obsidian (its setup page has none)
            self.assertTrue((ROOT / path).is_file(), path)
        self.assertIn('imessage_rows', (ROOT / 'desktop/src/machine.rs').read_text())
        self.assertIn('NSAppleEventsUsageDescription', (ROOT / 'desktop/mac/Info.plist').read_text())
        # The Developer ID release signs with its own entitlements: the same ones as the app's own file, and checks the
        # signed app has exactly those (Hardened Runtime denies Messages' Automation without apple-events)
        wanted = re.findall(r'<key>([^<]+)</key><true/>', (ROOT / 'desktop/mac/entitlements.plist').read_text())
        self.assertIn('com.apple.security.automation.apple-events', wanted)
        release = (ROOT / '.github/workflows/desktop.yml').read_text()
        inserted = re.findall(r"plutil -insert '([^']+)' -bool true entitlements\.plist", release)
        checked = re.search(r"for key in ((?:'[^']+' ?)+); do", release).group(1).split()
        self.assertEqual(sorted(k.replace('\\', '') for k in inserted), sorted(wanted))
        self.assertEqual(sorted(k.strip("'").replace('\\', '') for k in checked), sorted(wanted))
        self.assertIn(f"print(len(json.load(sys.stdin)))')\" = {len(wanted)} ]", release)


if __name__ == '__main__':
    unittest.main()
