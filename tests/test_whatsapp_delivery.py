"""Outgoing delivery on the initial conversation and on the existing after cursor."""
from contextlib import closing
import datetime as dt
import json
from pathlib import Path
import sqlite3
import tempfile
from types import SimpleNamespace as NS
import unittest

import signal_mirror
from machine.chat_stores import signal_store
import telegram_mirror
from machine.chat_stores import telegram_store
from machine.main import App, Store
from machine.sources import signal_chats, telegram
from machine.sources.whatsapp import whatsapp_event
from pinned import pinned
from test_linkedin import ACCOUNT, CONV, H, li, raw
from test_message_context import asked
from test_message_reply import event, send_reply

CHAT = '15550100123@s.whatsapp.net'
OTHER = '15550100124@s.whatsapp.net'
PATH = 'receipt mirror? test'
STAMP = '2026-12-11T12:00:00+00:00'
MS = int(dt.datetime.fromisoformat(STAMP).timestamp() * 1000)
PEER = '22222222-2222-4222-8222-222222222222'
SIGNAL_OTHER = '33333333-3333-4333-8333-333333333333'
ME = '11111111-1111-4111-8111-111111111111'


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


def add_conversations(app, folder):
    """Three conversations with made-up words, no provider access, served by the browser test and preview."""
    at = lambda minute: f'2026-12-11T14:{minute:02}:00+00:00'
    photo = 'api/person-photo?p=' + 'd' * 32
    ids = {}
    for service in ('signal', 'telegram', 'linkedin'):
        path = str(Path(folder) / service)
        account = {**ACCOUNT, 'id': service, 'service': service, 'store': path}
        app.config['accounts'].append(account)
        title = {'signal': 'Garden volunteers', 'telegram': 'Workshop crew', 'linkedin': 'Quinn Example'}[service]
        if service == 'signal':
            mirror = signal_mirror.Mirror(None, path, signal_store.sealer(path), '+15550100000')
            signal_store.set_state(mirror.db, uuid=ME)
        elif service == 'telegram':
            mirror = telegram_mirror.Mirror(None, path, telegram_store.sealer(path))
            telegram_mirror.save_chat(mirror.db, mirror.seal, {'id': '-202', 'kind': 'group',
                                      'name': title, 'members': 4, 'muted': False, 'archived': False})
        said = [
            'What should we bring for the workshop?',
            'I have paper and a box of pencils.',
            'The spare markers are on the back shelf.',
            'I’ll bring a sign for the door.',
            'We can lay everything out at nine.',
        ]
        if service != 'linkedin':
            said.append('I’ll see you by the front door.')
        rows = []
        for i, body in enumerate(said):
            stamp = at(10 + i)
            when = dt.datetime.fromisoformat(stamp)
            ms = int(when.timestamp() * 1000)
            if service == 'signal':
                if i != 4:
                    mirror.keep('g:fixturegroup', 'me' if i else PEER, ms, bool(i), 'You' if i else 'Quinn Example', {'message': body})
                if i in (1, 2):
                    signal_store.keep_receipt(mirror.db, PEER, ms + 1000, [ms], i == 1)
                row = signal_chats.signal_event(account, {'chat_id': 'g:fixturegroup', 'author': 'me' if i else PEER,
                    'sent_at': ms, 'text': body, 'from_me': bool(i), 'occurred_at': stamp, 'chat_name': title, 'sender_name': 'Quinn Example'})
            elif service == 'telegram':
                if i != 4:
                    telegram_mirror.save_message(mirror.db, mirror.seal, '-202',
                        NS(id=i + 1, out=bool(i), sender_id=404, date=when, message=body), title)
                telegram_store.read_outbox(mirror.db, -202, 2)
                row = telegram.telegram_event(account, {'chat_id': '-202', 'msg_id': i + 1, 'from_me': bool(i),
                    'occurred_at': stamp, 'chat_kind': 'group', 'chat_name': title, 'text': body, 'sender_name': 'Quinn Example'})
            else:
                row = li.event(account, raw(urn=f'urn:li:msg_message:preview-{i}', at=ms, fromMe=bool(i),
                                            text=body, group=False, **{'with': title, 'from': title}), H)
            rows.append(row)
        if service != 'linkedin':
            mirror.db.commit()
            mirror.db.close()
        app.store.commit_page(service, {}, rows)
        with app.store.connect() as db:
            events = [r[0] for r in db.execute('SELECT id FROM events WHERE account_id=? ORDER BY id', (service,))]
            if service == 'linkedin':
                a, b = rows[1], rows[-1]
                receipt = lambda r: {'urn': r['metadata']['message_id'], 'conversation': CONV, 'at': int(dt.datetime.fromisoformat(at(16)).timestamp() * 1000)}
                app.store.keep_linkedin_seen(db, service, li.seen_receipts([receipt(a)]), ())
                db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,"
                           "rfc_message_id,message_id) VALUES('fixture-sent','fixture-sent','1',?,'sent',?,?,'fixture','test','',?)",
                           (json.dumps({'kind': 'linkedin', 'account_id': service}), at(12), at(12), rows[2]['metadata']['message_id']))
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('p:fixture','person',?,1,1,?)",
                           (title, json.dumps({'profile': {'photo': photo}})))
                db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) SELECT 'p:fixture',id,occurred_at,0,1 FROM events WHERE account_id=?",
                           (service,))
                ids['linkedin_refresh'] = (events[1], events[-1], li.seen_receipts([receipt(b)]))
        ids[service] = events[-1]
    return ids


def dump(folder):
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


class ChatDelivery(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = Path(tmp.name)
        self.sig = {'id': 'sig', 'service': 'signal', 'boundary': 'personal', 'store': str(folder / 'sig')}
        self.tg = {'id': 'tg', 'service': 'telegram', 'boundary': 'personal', 'store': str(folder / 'tg')}
        self.app = object.__new__(App)
        self.app.store = self.store = Store(folder / 'events.sqlite')
        self.app.config = {'accounts': [self.sig, self.tg, ACCOUNT], 'database': str(self.store.path), 'inbox': True}
        self.store.accounts = self.app.config['accounts']

    def event_id(self, event):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?',
                              (event['account_id'], event['source_id'])).fetchone()[0]

    def keep(self, event):
        self.store.commit_page(event['account_id'], None, [event])
        return self.event_id(event)

    def states(self, *ids):
        return [o.get('delivery') for o in self.store.event_views(ids)]

    def test_signal_per_message_receipts_in_either_order_and_no_guessing(self):
        path = self.sig['store']
        mirror = signal_mirror.Mirror(None, path, signal_store.sealer(path), '+15550100000')
        self.addCleanup(mirror.db.close)
        signal_store.set_state(mirror.db, uuid=ME)
        group = 'g:fixturegroup'

        def receipt(sender, stamp, **flags):
            mirror.on_envelope({'sourceUuid': sender, 'timestamp': MS + 1000,
                                'receiptMessage': {'when': MS + 1000, 'timestamps': [stamp], **flags}})

        def message(stamp, chat=PEER, mine=True, kept=True):
            body = 'Bring a spare pencil.'
            if kept:
                if mine:
                    extra = {'groupInfo': {'groupId': chat[2:]}} if chat == group else {'destinationUuid': chat}
                    mirror.on_envelope({'sourceUuid': ME, 'syncMessage': {'sentMessage': {'message': body, 'timestamp': stamp, **extra}}})
                else:
                    mirror.on_envelope({'sourceUuid': chat, 'dataMessage': {'message': body, 'timestamp': stamp}})
            return self.keep(signal_chats.signal_event(self.sig, {
                'chat_id': chat, 'author': 'me' if mine else chat, 'sent_at': stamp, 'from_me': mine, 'text': body,
                'chat_name': 'Drawing group' if chat == group else 'An Example', 'occurred_at': STAMP,
            }))

        receipt(PEER, MS + 1, isDelivery=True)
        delivered = message(MS + 1)
        late = message(MS + 2)
        grouped = message(MS + 3, group)
        incoming = message(MS + 4, mine=False)
        unknown = message(MS + 5, kept=False)
        receipt(SIGNAL_OTHER, MS + 1, isRead=True)  # different direct chat
        receipt(ME, MS + 2, isRead=True)  # own linked device
        receipt(PEER, MS + 2, isViewed=True)  # a different kind of receipt
        receipt(PEER, MS + 4, isRead=True)  # not the owner's own send
        receipt(PEER, MS + 5, isRead=True)  # not in the mirror yet
        self.assertEqual(self.states(delivered, late, grouped, incoming, unknown), ['delivered', 'sent', 'sent', None, None])
        receipt(PEER, MS + 2, isRead=True)
        receipt(PEER, MS + 2, isDelivery=True)
        receipt(SIGNAL_OTHER, MS + 3, isRead=True)  # at least one member, not all
        self.assertEqual(self.states(delivered, late, grouped), ['delivered', 'read', 'read'])
        self.assertEqual(self.store.message_delivery(delivered, [late, grouped, incoming, unknown]), {late: 'read'})
        signal_store.forget_people(mirror.db, [SIGNAL_OTHER])
        self.assertEqual(self.states(grouped), ['sent'])

    def test_telegram_group_watermark_is_monotonic_and_scoped(self):
        path = self.tg['store']
        mirror = telegram_mirror.Mirror(None, path, telegram_store.sealer(path))
        self.addCleanup(mirror.db.close)
        for chat, kind in (('-202', 'group'), ('303', 'dm')):
            telegram_mirror.save_chat(mirror.db, mirror.seal,
                                      {'id': chat, 'kind': kind, 'name': 'Workshop', 'members': 4, 'muted': False, 'archived': False})

        def read(chat, mid, **flags):
            mirror.on_read(NS(**{'inbox': False, 'contents': False, 'chat_id': chat, 'max_id': mid, **flags}))

        def message(mid, chat='-202', mine=True, kept=True):
            if kept:
                telegram_mirror.save_message(mirror.db, mirror.seal, chat,
                    NS(id=mid, out=mine, sender_id=404, date=dt.datetime.fromisoformat(STAMP), message='Bring the spare pencil.'), 'Workshop')
                mirror.db.commit()
            return self.keep(telegram.telegram_event(self.tg, {'chat_id': chat, 'msg_id': mid, 'from_me': mine,
                'occurred_at': STAMP, 'chat_kind': 'group' if chat.startswith('-') else 'dm', 'text': 'Bring the spare pencil.'}))

        read(-202, 11)
        first, second, third = message(10), message(11), message(12)
        other, incoming, unknown = message(11, '303'), message(13, mine=False), message(14, kept=False)
        read(-202, 10)
        read(-202, 12, inbox=True)
        read(-202, 12, contents=True)
        self.assertEqual(self.states(first, second, third, other, incoming, unknown), ['read', 'read', 'sent', 'sent', None, None])
        read(-202, 14)
        self.assertEqual(self.store.message_delivery(first, [third, other, incoming, unknown]), {third: 'read'})

    def test_linkedin_receipt_before_and_after_message_and_after_sync_echo(self):
        def page(messages=(), receipts=()):
            response = {'messages': list(messages), 'state': {}, 'more': False, 'receipts': list(receipts)}
            with pinned(STAMP):
                li.sync(self.store, {}, ACCOUNT, H, NS(page=lambda *_: response))

        def receipt(m, **fields):
            return {'urn': m['urn'], 'conversation': m['conversation'], 'at': MS + 10, **fields}

        def msg(i, **fields):
            return raw(**{'urn': f'urn:li:msg_message:fixture-{i}', 'at': MS + i, 'fromMe': True, 'group': True,
                          'with': 'Workshop group', 'text': f'Note number {i}.', **fields})

        a, b, incoming = msg(1), msg(2), msg(3, fromMe=False)
        page(receipts=[receipt(a)])
        page([a, b, incoming], [receipt(incoming), receipt(b, conversation=CONV + '-other')])
        ids = [self.event_id(li.event(ACCOUNT, m, H)) for m in (a, b, incoming)]
        self.assertEqual(self.states(*ids), ['read', None, None])
        page(receipts=[receipt(b)])
        page([a, b, incoming])  # an omitted receipt is not evidence of unread
        self.assertEqual(self.states(*ids), [None, 'read', None])
        self.assertEqual(self.store.message_delivery(ids[0], ids), {ids[1]: 'read'})
        with self.store.connect() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT version FROM events')}, {1})
        with pinned(STAMP):
            anchor = send_reply(self.app, 'li', 'The supplies are here.', '2026-12-11T12:00:00.020+00:00',
                                message_id='urn:li:msg_message:sent-by-job')
        event = self.store.messages_after(anchor, anchor)[0]
        synced = msg(25, urn='urn:li:msg_message:sent-by-job', text='The supplies are here.')
        page([synced], [receipt(synced, at=MS + 30)])
        self.assertEqual(event['delivery'], 'sent')
        canonical = self.event_id(li.event(ACCOUNT, synced, H))
        self.assertEqual(canonical, event['event_id'])
        self.assertEqual(self.states(canonical), ['read'])

    def test_linkedin_inbox_shows_the_contact_photo_when_the_latest_message_is_seen(self):
        channels = add_conversations(self.app, self.store.path.parent)
        _, latest, receipts = channels['linkedin_refresh']
        args = {'event': latest}
        row = self.app.inbox_page(args)['row']
        self.assertTrue(row.get('pic'))
        self.assertNotIn('delivery_pic', row)

        with self.store.connect() as db:
            self.store.keep_linkedin_seen(db, 'linkedin', receipts, ())
        seen = self.app.inbox_page(args)['row']
        self.assertEqual(seen.get('delivery'), 'read')
        self.assertEqual(seen.get('delivery_pic'), row['pic'])


if __name__ == '__main__':
    unittest.main()
