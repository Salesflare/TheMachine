"""One bad item never holds up the rest of a publish (shared_graph_parts.py): a mailbox that doesn't give an attachment, a
thread the Network refuses as too large, records that don't fit in one blob. The Machines and the fake Network are
tests/test_shared_graph.py's; nothing is sent anywhere."""
import json
import time
import unittest
from unittest.mock import patch

from machine.fleet import network_crypto as nc
import shared_graph as sg
import test_shared_graph as base  # by module: its tests run in its own file, not again here
from test_shared_graph import mail


class Parts(base.SharedGraph):
    # -- one bad item never holds up the rest (shared_graph_parts.py)
    def orders(self, n=5):
        """n client threads of Olive's, Order 1 the newest, and her mailbox: {title: the error it gives, if any}."""
        for i in range(1, n + 1):
            self.add(self.own, mail('work', 100 + i, f'Lee {i} <lee{i}@client{i}.example>', 'own1@acme.example', f'Order {i}', f'Order {i}, please.', i, f't-order-{i}'),
                     mail('work', 200 + i, 'Olive <own1@acme.example>', f'lee{i}@client{i}.example', f'Re: Order {i}', 'On it.', i, f't-order-{i}'))
        self.judge(self.own, *((f'work-{100 + i}', 'client', f'Order {i}') for i in range(1, n + 1)))
        fails, numbers = {}, {self.event_id(self.own, f'work-{100 + i}'): i for i in range(1, n + 1)}

        def fetch(event_id, part=None):
            if error := fails.get(numbers.get(event_id)):
                raise error
            if part:
                return b'%PDF-1.4 '
            return [{'id': 'p1', 'name': 'order.pdf', 'mime': 'application/pdf', 'size': 9, 'kind': 'file'}] if event_id in numbers else []
        self.own.mail_files = fetch
        return fails

    def orders_there(self):
        """{subject: its attachments as a teammate has them}."""
        found = [json.loads(r['body']) for r in self.team(self.mem, 'team_mail')]
        return {b['subject']: [a for m in b['messages'] for a in m.get('attachments') or ()] for b in found if b.get('subject', '').startswith('Order')}

    def once(self):
        for box in self.boxes:
            box.graph_round(force=True)

    def test_a_mailbox_that_needs_signing_in_again_holds_up_only_its_own_thread(self):
        fails = self.orders()
        fails[2] = OSError('sign in again')
        self.once()
        self.assertEqual(set(self.orders_there()), {'Order 1', 'Order 3', 'Order 4', 'Order 5'})
        self.once()
        self.assertNotIn('Order 2', self.orders_there())  # still trying
        self.once()
        there = self.orders_there()
        self.assertEqual([(a['name'], a.get('unavailable')) for a in there['Order 2']], [('Attachments', True)])  # without them now
        self.assertEqual([bool(a.get('file')) for a in there['Order 5']], [True])
        self.assertEqual(self.own.sharing()[0]['week']['no_files'], 1)
        puts = lambda: sum(1 for c in self.net.calls if c[2] == '/graph' and c[3] and c[3]['op'] == 'put' and c[3]['blob']['header']['kind'] == 'mail')  # noqa: E731
        sent = puts()
        self.once()
        self.assertEqual(puts(), sent)  # not every round again
        del fails[2]  # signed in again
        with patch.object(sg.parts.time, 'time', return_value=time.time() + 2 * 86400):
            self.once()
        self.assertEqual([bool(a.get('file')) for a in self.orders_there()['Order 2']], [True])
        self.assertEqual(self.own.sharing()[0]['week']['no_files'], 0)

    def test_an_email_moved_out_of_its_folder_goes_without_its_attachments_at_once(self):
        gone = OSError('imap_message_gone')
        gone.status = 404
        self.orders()[2] = gone
        self.once()
        there = self.orders_there()
        self.assertEqual(len(there), 5)
        self.assertEqual([a.get('unavailable') for a in there['Order 2']], [True])

    def limit(self, size):
        """The Network refuses a blob over size bytes, as cloud/fleet_graph.py does. Returns the sizes it took."""
        took, call = [], self.own.relay.call

        def limited(method, path, body=None, timeout=40):
            if path == '/graph' and method == 'POST' and body['op'] == 'put':
                n = len(nc.unb64(body['blob']['ct']))
                if n > size:
                    error = ValueError(f'ct: at most {size} bytes')
                    error.code = 413
                    raise error
                took.append((body['blob']['header']['kind'], n))
            return call(method, path, body, timeout)
        self.own.relay.call = limited
        return took

    def test_a_thread_too_large_for_the_network_is_said_and_the_older_ones_go(self):
        self.orders()
        with self.own.store.connect() as db:
            db.execute("UPDATE events SET body=? WHERE source_id='work-102'", ('x' * 19000,))
        self.limit(16000)
        self.once()
        self.assertEqual(set(self.orders_there()), {'Order 1', 'Order 3', 'Order 4', 'Order 5'})
        self.assertEqual(self.own.sharing()[0]['week']['too_large'], 1)

    def test_a_graph_too_large_for_one_blob_arrives_in_parts(self):
        self.orders(12)
        took = self.limit(9000)
        self.once()
        self.assertFalse([r for r in self.team(self.mem, 'team_records') if r['member'] == 'own1'])  # as it was: refused whole, and nothing arrives
        with patch.object(sg.parts, 'BLOB', 8000):
            self.once()
            records = [json.loads(r['body']) for r in self.team(self.mem, 'team_records') if r['member'] == 'own1']
            self.assertEqual(len([r for r in records if r['t'] == 'person']), 12)
            self.assertGreater(len([k for k, _ in took if k in ('snapshot', 'delta')]), 1)
            self.assertEqual(len(self.orders_there()), 12)
            # a teammate gets what changes later, and one taken back goes everywhere
            with self.own.store.connect() as db:
                sg.keep_private(db, 'email:lee3@client3.example')
            self.once()
            names = json.dumps([json.loads(r['body']) for r in self.team(self.mem, 'team_records') if r['member'] == 'own1'])
            self.assertNotIn('Lee 3', names)
            self.assertIn('Lee 4', names)

    def test_a_part_that_fails_halfway_starts_again_with_a_snapshot(self):
        self.orders(12)
        put, puts = self.own._put, []

        def failing(group, me, kind, *args, **more):
            if kind in ('snapshot', 'delta'):
                puts.append(kind)
            if len(puts) == 2:
                raise OSError('the Network went away')
            return put(group, me, kind, *args, **more)
        with patch.object(sg.parts, 'BLOB', 8000), patch.object(self.own, '_put', failing):
            self.once()
            self.assertEqual(len(puts), 2)
            self.once()
        self.assertEqual(puts[2], 'snapshot')
        self.assertEqual(len([r for r in self.team(self.mem, 'team_records') if r['member'] == 'own1' and r['kind'] == 'person']), 12)


for name in [n for n in dir(base.SharedGraph) if n.startswith('test_')]:
    setattr(Parts, name, None)


if __name__ == '__main__':
    unittest.main()
