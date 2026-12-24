from pathlib import Path
import tempfile, unittest
from unittest.mock import patch
import hashlib
import machine.main as machine_main
import machine.sources.whatsapp as machine_sources_whatsapp
from machine.sources import reading as sources
account = {'id': 'personal-whatsapp', 'identity_sha256': hashlib.sha256(b'123@s.whatsapp.net').hexdigest()}


def message(**changes):  # synthetic rows only, shaped like wacli's `messages list`
    raw = {'ChatJID': '12345@s.whatsapp.net', 'MsgID': 'SYNTHETIC-1', 'Timestamp': '2026-10-09T12:00:00Z', 'FromMe': False,
           'SenderJID': '12345@s.whatsapp.net', 'Text': 'Hello', 'ChatName': 'Sample chat'}
    raw.update(changes)
    return raw


class WhatsAppOddRowsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.store = machine_main.Store(Path(self.tmp.name) / 'a.sqlite')

    def tearDown(self):
        self.tmp.cleanup()

    def sync(self, rows):
        src = machine_sources_whatsapp.WhatsApp({}, account)
        with patch.object(src, 'profile', return_value={}), patch.object(src, 'read', return_value={'messages': rows}):
            return machine_sources_whatsapp.sync_whatsapp(self.store, {}, account, src)

    def test_odd_rows_are_skipped_and_counted_not_failing_the_source(self):
        odd = [message(ChatJID='120363000000000000@newsletter', MsgID='SYNTHETIC-CHANNEL', MediaType='image'),  # a Channel post
               message(ChatJID='status@broadcast', MsgID='SYNTHETIC-STATUS'),
               message(MsgID='imported_synthetic'),
               message(MsgID='SYNTHETIC-NOZONE', Timestamp='2026-10-09T12:00:00'),
               message(MsgID='SYNTHETIC-BADTEXT', Text=['not', 'text']),
               'not a row']
        result = self.sync([message(), *odd, message(MsgID='SYNTHETIC-2', Text='Second')])
        self.assertEqual((result['events'], result['filtered']), (2, 6))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM events WHERE kind='whatsapp.message' AND deleted=0").fetchone()[0], 2)
        state = self.store.checkpoint(account['id'])
        self.assertEqual(state['mode'], 'incremental')
        self.assertEqual(state['skipped_messages'], {'whatsapp_invalid_content': 1, 'whatsapp_invalid_message': 1,
                                                     'whatsapp_missing_timezone': 1, 'whatsapp_not_read': 3})

    def test_a_window_with_only_a_few_odd_rows_still_syncs(self):
        self.assertEqual(self.sync([message(ChatJID='1@newsletter')])['events'], 0)
        self.assertEqual(self.store.checkpoint(account['id'])['skipped_messages'], {'whatsapp_not_read': 1})

    def test_a_window_of_only_channel_posts_and_statuses_syncs(self):
        # The shape that failed a woken read: a burst of rows wacli keeps from chats the importer doesn't read, the
        # fields all present and well typed (a Channel post with or without a photo, a reaction in a Channel, a status).
        rows = [message(ChatJID='120363000000000000@newsletter', MsgID=f'SYNTHETIC-{n}', SenderJID='', FromMe=False,
                        Text='', DisplayText='', MediaType='image' if n % 2 else '') for n in range(12)]
        rows += [message(ChatJID='120363000000000000@newsletter', MsgID='SYNTHETIC-R', Text='', ReactionToID='SYNTHETIC-1', ReactionEmoji='+'),
                 message(ChatJID='status@broadcast', MsgID='SYNTHETIC-S'), message(ChatJID='12345@bot', MsgID='SYNTHETIC-B')]
        result = self.sync(rows)
        self.assertEqual((result['events'], result['filtered']), (0, 15))
        self.assertEqual(self.store.checkpoint(account['id'])['skipped_messages'], {'whatsapp_not_read': 15})

    def test_a_window_of_only_broken_rows_still_fails_visibly(self):
        broken = [{**message(MsgID=f'SYNTHETIC-{n}'), **change} for n, change in enumerate(
            [{'ChatJID': None}, {'ChatJID': 'no-server'}, {'MsgID': ''}, {'FromMe': None}, {'Timestamp': None}] * 2)]
        broken[0].pop('FromMe')
        with self.assertRaises(sources.SourceError) as caught:
            self.sync(broken)
        self.assertEqual(caught.exception.category, 'whatsapp_invalid_message')
        self.assertIsNone(self.store.checkpoint(account['id']))

    def test_a_malformed_row_on_a_read_server_is_never_set_aside_as_not_read(self):
        for raw in (message(ChatJID='12 345@s.whatsapp.net'), message(ChatJID='abc@g.us'), message(MsgID=None),
                    message(ChatJID='1@newsletter', MsgID=''), 'not a row'):
            self.assertFalse(machine_sources_whatsapp.not_read(raw))


if __name__ == '__main__':
    unittest.main()
