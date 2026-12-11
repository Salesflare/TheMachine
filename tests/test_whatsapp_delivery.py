"""Outgoing delivery on the initial conversation and on the existing after cursor."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from machine.main import App, Store
from machine.sources.whatsapp import whatsapp_event
from test_message_context import asked
from test_message_reply import event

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
                       [(CHAT, 'M1', 2, 1796912400), (CHAT, 'M2', 2, 1796912400), (CHAT, 'M3', 1, 1796912400)])


def upgrade(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute('UPDATE message_delivery SET state=2,ts=1796912490 WHERE chat_jid=? AND msg_id=?', (CHAT, 'M3'))


def dump(folder):
    app, ids, path = fixture(folder)
    setup_mirror(path)
    inbox = json.loads(json.dumps(app.inbox_page({})))
    saved = {i: asked(app, f'event={i}')[1] for i in [r['id'] for r in inbox['items']]}
    newest = ids['wa', CHAT, 4]
    upgrade(path)
    changed = asked(app, f'event={newest}&after={newest}&receipts={ids["wa", CHAT, 3]}')[1]
    return json.dumps({'inbox': inbox, 'originals': saved, 'newest': newest, 'changed': changed,
                       'reply': {r['id']: app.message_reply_action('message_reply', {'event': r['id']}, owner_dashboard=True)
                                 for r in inbox['items'] if r['reply']}})


class WhatsAppDelivery(unittest.TestCase):
    def test_initial_and_refresh_use_only_the_local_mirrors_own_messages(self):
        with tempfile.TemporaryDirectory() as folder:
            app, ids, path = fixture(folder)
            mine = [ids['wa', CHAT, i] for i in range(1, 5)]
            self.assertEqual([v.get('delivery') for v in app.store.event_views(mine)], [None, 'sent', 'sent', 'sent'])
            self.assertFalse(path.exists(), 'opening a conversation does not create a mirror database')
            setup_mirror(path)
            self.assertEqual([v.get('delivery') for v in app.store.event_views(mine)], [None, 'read', 'delivered', 'sent'])
            upgrade(path)
            all_ids = ','.join(map(str, [*mine, ids['wa', OTHER, 4], ids['second', CHAT, 4]]))
            self.assertEqual(asked(app, f'event={mine[-1]}&after={mine[-1]}&receipts={all_ids}'),
                             (200, {'after': [], 'receipts': {mine[1]: 'read', mine[2]: 'read', mine[3]: 'sent'}}))
            with app.store.connect() as db:
                self.assertEqual({r[0] for r in db.execute("SELECT version FROM events")}, {1}, 'a receipt is not an edit')


if __name__ == '__main__':
    unittest.main()
