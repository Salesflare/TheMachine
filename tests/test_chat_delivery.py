"""Receipts collected by the bridges and surfaced by the same Store path as WhatsApp."""
import datetime as dt
import tempfile
from pathlib import Path
from types import SimpleNamespace as NS
import json
import unittest

import signal_mirror
import signal_store
import telegram_mirror
import telegram_store
from machine.main import App, Store
from machine.sources import signal_chats, telegram
from pinned import pinned
from test_linkedin import ACCOUNT, CONV, H, li, raw
from test_message_reply import send_reply
from test_message_context import asked

STAMP = '2026-12-11T12:00:00+00:00'
MS = int(dt.datetime.fromisoformat(STAMP).timestamp() * 1000)
PEER = '22222222-2222-4222-8222-222222222222'
OTHER = '33333333-3333-4333-8333-333333333333'
ME = '11111111-1111-4111-8111-111111111111'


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
        receipt(OTHER, MS + 1, isRead=True)  # different direct chat
        receipt(ME, MS + 2, isRead=True)  # own linked device
        receipt(PEER, MS + 2, isViewed=True)  # a different kind of receipt
        receipt(PEER, MS + 4, isRead=True)  # not the owner's own send
        receipt(PEER, MS + 5, isRead=True)  # not in the mirror yet
        self.assertEqual(self.states(delivered, late, grouped, incoming, unknown), ['delivered', 'sent', 'sent', None, None])
        receipt(PEER, MS + 2, isRead=True)
        receipt(PEER, MS + 2, isDelivery=True)
        receipt(OTHER, MS + 3, isRead=True)  # at least one member, not all
        self.assertEqual(self.states(delivered, late, grouped), ['delivered', 'read', 'read'])
        self.assertEqual(self.store.message_delivery(delivered, [late, grouped, incoming, unknown]), {late: 'read'})
        signal_store.forget_people(mirror.db, [OTHER])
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
