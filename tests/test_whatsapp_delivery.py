"""Outgoing delivery on the initial conversation and on the existing after cursor."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from machine.main import App, Store
from machine.sources.whatsapp import whatsapp_event
from pinned import pinned
from test_message_context import asked
from test_message_reply import event, send_reply

CHAT = '15550100123@s.whatsapp.net'
OTHER = '15550100124@s.whatsapp.net'
PATH = 'receipt mirror? test'


def fixture(folder):
    folder = Path(folder)
    mirror = folder / PATH
    mirror.mkdir()
    app = object.__new__(App)
    app.store = Store(folder / 'events.sqlite')
    app.config = {'accounts': [
        {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal:chat', 'store': str(mirror)},
        {'id': 'second', 'service': 'whatsapp', 'boundary': 'work:Example'},
        {'id': 'mail', 'email': 'owner@example.com', 'service': 'gmail', 'transport': 'gog', 'boundary': 'work:Example'},
    ], 'inbox': True, 'database': str(app.store.path)}
    app.store.accounts = app.config['accounts']
    ids = {}

    def wa(account, chat, i, mine, body):
        row = whatsapp_event({'id': account}, {'ChatJID': chat, 'MsgID': f'M{i}',
                             'Timestamp': f'2026-12-10T14:1{i}:00Z', 'FromMe': mine,
                             'ChatName': 'Garden club' if chat == CHAT else 'Another chat', 'SenderJID': chat, 'Text': body})
        app.store.commit_page(account, {}, [row])
        with app.store.connect() as db:
            ids[account, chat, i] = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?',
                                                (account, row['source_id'])).fetchone()[0]

    wa('wa', CHAT, 1, False, 'Can you bring the spare key on Saturday?')
    wa('wa', CHAT, 2, True, 'Yes, I’ll bring it at nine.')
    wa('wa', CHAT, 3, True, 'The side gate should be open.')
    wa('wa', CHAT, 4, True, 'I’ll bring the gloves too.')
    wa('wa', OTHER, 4, True, 'Another chat.')
    wa('second', CHAT, 4, True, 'Another account.')
    wa('wa', CHAT, 5, True, 'The tools are in the shed.')
    at = '2026-12-10T14:10:00+00:00'
    for i, body, mine in [(1, 'Could you send the updated floor plan?', False), (2, 'The updated plan is ready for review.', True)]:
        app.store.commit_page('mail', {}, [event('mail', f'email-{i}', 'gmail.message', at, 'Workshop floor plan', body,
            **{'from': 'owner@example.com' if mine else 'studio@example.org', 'to': 'studio@example.org' if mine else 'owner@example.com',
               'labels': ['SENT' if mine else 'INBOX'], 'thread_id': 'example-floor-plan'})])
    return app, ids, mirror / 'wacli.db'


def setup_mirror(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute('CREATE TABLE message_delivery(chat_jid TEXT,msg_id TEXT,state INTEGER,ts INTEGER,PRIMARY KEY(chat_jid,msg_id))')
        db.executemany('INSERT INTO message_delivery VALUES(?,?,?,?)',
                       [(CHAT, 'M1', 2, 1796912400), (CHAT, 'M2', 2, 1796912400), (CHAT, 'M3', 1, 1796912400),
                        (CHAT, 'M4', 0, 1796912400)])


def old_mirror(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute('CREATE TABLE messages(chat_jid TEXT,msg_id TEXT,from_me INTEGER)')
        db.execute('INSERT INTO messages VALUES(?,?,?)', (CHAT, 'M5', 1))


def upgrade(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute('UPDATE message_delivery SET state=2,ts=1796912490 WHERE chat_jid=? AND msg_id=?', (CHAT, 'M3'))
        db.execute('INSERT INTO message_delivery VALUES(?,?,?,?)', (CHAT, 'M5', 2, 1796912490))


def dump(folder):
    from test_chat_delivery import add_conversations
    app, ids, path = fixture(folder)
    newest = ids['wa', CHAT, 5]
    old_mirror(path)
    legacy = asked(app, f'event={newest}')[1]
    setup_mirror(path)
    channels = add_conversations(app, folder)
    before, after, receipts = channels.pop('linkedin_refresh')
    inbox = json.loads(json.dumps(app.inbox_page({})))
    saved = {i: asked(app, f'event={i}')[1] for i in [r['id'] for r in inbox['items']]}
    with app.store.connect() as db:
        app.store.keep_linkedin_seen(db, 'linkedin', receipts, ())
    li_changed = asked(app, f'event={after}&after={after}&receipts={before},{after}')[1]
    upgrade(path)
    changed = asked(app, f'event={newest}&after={newest}&receipts={ids["wa", CHAT, 3]},{newest}')[1]
    return json.dumps({'inbox': inbox, 'originals': saved, 'newest': newest, 'changed': changed, 'legacy': legacy,
                       'channels': channels, 'li_changed': li_changed,
                       'reply': {r['id']: app.message_reply_action('message_reply', {'event': r['id']}, owner_dashboard=True)
                                 for r in inbox['items'] if r['reply']}})


class WhatsAppDelivery(unittest.TestCase):
    def test_initial_and_refresh_use_only_the_local_mirrors_own_messages(self):
        with tempfile.TemporaryDirectory() as folder:
            app, ids, path = fixture(folder)
            mine = [ids['wa', CHAT, i] for i in range(1, 6)]
            states = lambda: [v.get('delivery') for v in app.store.event_views(mine)]
            self.assertEqual(states(), [None] * 5)
            self.assertFalse(path.exists(), 'opening a conversation does not create a mirror database')
            old_mirror(path)
            self.assertEqual(states(), [None] * 5, 'a pre-receipts mirror provides no delivery evidence')
            setup_mirror(path)
            self.assertEqual(states(), [None, 'read', 'delivered', 'sent', None])
            upgrade(path)
            all_ids = ','.join(map(str, [*mine, ids['wa', OTHER, 4], ids['second', CHAT, 4]]))
            self.assertEqual(asked(app, f'event={mine[-1]}&after={mine[-1]}&receipts={all_ids}'),
                             (200, {'after': [], 'receipts': {mine[1]: 'read', mine[2]: 'read', mine[3]: 'sent', mine[4]: 'read'}}))
            with app.store.connect() as db:
                self.assertEqual({r[0] for r in db.execute("SELECT version FROM events")}, {1}, 'a receipt is not an edit')

    def test_server_ack_survives_sync_even_without_bridge_receipts(self):
        with tempfile.TemporaryDirectory() as folder:
            app, _, path = fixture(folder)
            old_mirror(path)
            at, body = '2026-12-10T14:16:00+00:00', 'I can bring a rake.'
            anchor = send_reply(app, 'wa', body, at)

            def reply():
                return app.store.messages_after(anchor, anchor)[0]

            kept = reply()
            self.assertEqual(kept['delivery'], 'sent')
            with app.store.connect() as db:
                sid, ack = db.execute('SELECT suggestion_id,whatsapp_ack FROM action_jobs').fetchone()
            self.assertRegex(ack, r'\A[0-9a-f]{64}\Z', 'the plain lookup key is a digest, never a raw identifier')
            self.assertEqual(app.action('message_reply_status', {'suggestion_id': sid}, owner_dashboard=True)['delivery'], 'sent')
            row = whatsapp_event({'id': 'wa'}, {'ChatJID': CHAT, 'MsgID': 'wa-sent', 'Timestamp': at, 'FromMe': True,
                                 'ChatName': 'Garden club', 'SenderJID': CHAT, 'Text': body})
            app.store.commit_page('wa', {}, [row])
            self.assertEqual(reply()['event_id'], kept['event_id'])
            self.assertEqual(reply()['delivery'], 'sent')
            self.assertEqual(reply()['send_ref'], kept['send_ref'])
            app.store.commit_page('second', {}, [{**row, 'account_id': 'second'}])
            with app.store.connect() as db:
                other = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', ('second', row['source_id'])).fetchone()[0]
            self.assertNotIn('delivery', app.store.event_views([other])[0])

    def test_chat_reconciliation_is_not_a_server_ack(self):
        class Recovered:
            def preflight(self, action): return None
            def send(self, action, job): return {}
            def reconcile(self, action, job): return {'message_id': 'whatsapp:found-in-history'}

        with tempfile.TemporaryDirectory() as folder:
            app, ids, path = fixture(folder)
            old_mirror(path)
            anchor = ids['wa', CHAT, 5]
            with pinned('2026-12-10T14:16:00+00:00') as pin:
                reply = app.action('message_reply_send', {'event': anchor, 'body': 'I can bring a rake.'}, owner_dashboard=True)
                sid = reply['suggestion_id']
                app.store.confirm_action(sid, reply['revision'], 'tap-1', 'dashboard')
                self.assertEqual(app.action_step(Recovered()), 'uncertain')
                pin.move(minutes=6)
                app.action_step(Recovered())
            result = app.action('message_reply_status', {'suggestion_id': sid}, owner_dashboard=True)
            self.assertEqual(result['state'], 'sent')
            self.assertNotIn('delivery', result)
            kept = app.store.messages_after(anchor, anchor)[0]
            self.assertEqual(kept['send_ref'], result['send_ref'])
            self.assertNotIn('delivery', kept)


if __name__ == '__main__':
    unittest.main()
