"""What a Graph build reads of a message's metadata (machine/graph/reading.py): opened once, kept small, nothing missed."""
import ast
import datetime as dt
import gc
import json
import random
import sqlite3
import unittest
from pathlib import Path
from unittest import mock

from machine import message_seal
from machine.graph import core as graph
from machine.graph import apart, publish, reading
from machine.graph.relations import relation_links
from machine.graph.strength import PairDays

ROOT = Path(__file__).resolve().parent.parent
MAIL = {'from': 'Kim <kim@client.example>', 'to': 'sam@acme.com', 'labels': ['INBOX', 'SENT'], 'message-id': '<1@x>', 'thread_id': 't1', 'list_id': None,
        'snippet': 'long text nobody reads here'}


class Reading(unittest.TestCase):
    def test_sealed_and_plain_metadata_open_as_a_row_of_the_store_does(self):
        sealer = message_seal.Sealer(b'k' * 32)
        db = message_seal.attach(sqlite3.connect(':memory:', factory=message_seal.Connection), sealer)
        db.execute('CREATE TABLE t(id INTEGER PRIMARY KEY, metadata)')
        plain = json.dumps(MAIL)
        stored = [plain, sealer.seal_json(plain), '[1]', sealer.seal('[1]'), 'no json', sealer.seal('no json'), '{}']
        self.assertNotIn('nobody reads', stored[1])
        db.executemany('INSERT INTO t(metadata) VALUES(?)', [(s,) for s in stored])

        def as_the_store_opens_it(text):
            try:
                m = json.loads(text)
            except ValueError:
                return None
            return m if isinstance(m, dict) else {}
        want = [as_the_store_opens_it(r['metadata']) for r in db.execute('SELECT metadata FROM t ORDER BY id')]
        reader = reading.Reader(db)
        self.assertEqual([reader.opened(s) for s in stored], want)
        self.assertEqual(want[:2], [MAIL, MAIL])
        self.assertEqual(want[2:], [{}, {}, None, None, {}])

    def test_a_mail_keeps_what_a_build_reads_and_other_kinds_all_they_have(self):
        reader = reading.Reader(None)
        mail = reader.small('gmail.message', dict(MAIL))
        self.assertEqual(mail, {**{k: v for k, v in MAIL.items() if k not in ('snippet', 'list_id')}, 'labels': ('INBOX', 'SENT')})
        self.assertEqual(set(reader.small('linkedin.message', {**MAIL, 'headline': 'Buyer'})), {*MAIL, 'headline'} - {'list_id'})
        packed = reader.packed('gmail.message', dict(MAIL))
        self.assertIs(packed.names, reader.packed('gmail.message', {**MAIL, 'from': 'ann@x.example'}).names)
        self.assertEqual(packed.take(), mail)
        self.assertEqual(packed.take(), {}, 'read once: nothing stays')

    def test_every_field_a_pass_reads_of_a_mail_is_kept(self):
        """Each constant field name read from a signal's metadata (m['x'], m.get('x'), 'x' in m) where a build reads
        mail: one of MAIL, or in OTHER, a field only other kinds have."""
        other = {k for k in OTHER.split()}
        files = [*sorted((ROOT / 'machine/graph').glob('*.py')), ROOT / 'machine/mail_senders.py', ROOT / 'machine/own_addresses.py']
        named = {}
        for path in files:
            tree = ast.parse(path.read_text())
            for function in [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)] if path.name == 'core.py' else [tree]:
                if path.name == 'core.py' and function.name not in ('_signals', 'touches', 'relayed', '_touches', 'thread_key', 'learn', 'learn_sent', '_build_in'):
                    continue  # core.py's readers for pages and prompts read the stored message themselves
                for node in ast.walk(function):
                    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'get' and node.args:
                        holder, key = node.func.value, node.args[0]
                    elif isinstance(node, ast.Subscript):
                        holder, key = node.value, node.slice
                    elif isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], (ast.In, ast.NotIn)):
                        holder, key = node.comparators[0], node.left
                    else:
                        continue
                    if isinstance(holder, ast.Name) and holder.id in ('m', 'meta', 'metadata') and isinstance(key, ast.Constant) and isinstance(key.value, str):
                        named.setdefault(key.value, f'{path.name}:{node.lineno}')
        self.assertIn('from', named)
        # a mail's own field, read by mail_senders.wrote for the review only: a build that calls it must keep the field
        self.assertTrue(named.pop('original_from').startswith('mail_senders.py'))
        self.assertEqual([p.name for p in files if 'mail_senders.wrote(' in p.read_text()], [])
        self.assertEqual({k: where for k, where in named.items() if k not in reading.MAIL and k not in other}, {},
                         'read of a message: add it to machine/graph/reading.py MAIL, or to OTHER here when no mail has it')


# Fields only other kinds than mail have (chats, calls, calendar, CRM, payments, notes, kept documents), and columns read by
# the same names (event_id)
OTHER = """about attendees author_id bot_id calendar_event_id channel_name chat_kind chat_name contact_email contact_name contacts
conversation_type customer_name doc_title event_id folder from_email from_me from_name group host id identifier meeting name node organizer package_name provider reply_to_account
screen_name sender_display sender_id source_url status subtype user_id"""


class PairLinks(unittest.TestCase):
    def test_a_long_history_keeps_each_pairs_total_and_last_day_apart(self):
        """A pair's total and last day share one number: twelve years of days, each with its own pair, then one that
        meets on the first and the last."""
        first, days = dt.date(2014, 1, 1), 4500
        pair_day = PairDays()
        for n in range(days):
            pair_day.add([f'email:p{n % 50}@x.example', 'email:q@x.example'], first + dt.timedelta(days=n), 2100)
        pair_day.add(['email:b@x.example', 'email:a@x.example'], first, 2100)
        pair_day.add(['email:a@x.example', 'email:b@x.example'], first + dt.timedelta(days=days), 420)
        everyone, links, nodes = {f'email:p{n}@x.example' for n in range(50)} | {'email:q@x.example', 'email:a@x.example', 'email:b@x.example'}, [], []
        want = {}
        for (a, b, day), n in pair_day.items():
            total, last = want.get((a, b), (0, day))
            want[a, b] = total + n / 2100, max(last, day)
        relation_links(pair_day, lambda day: 0, [], graph.Union(), everyone, links, nodes)
        self.assertEqual({(a, b): (kind, value, at) for a, b, kind, value, at in links},
                         {pair: ('together', round(total, 4), last.isoformat()) for pair, (total, last) in want.items()})
        self.assertEqual(want['email:a@x.example', 'email:b@x.example'], (0.5 + 0.2, first + dt.timedelta(days=days)))


class Differences(unittest.TestCase):
    def test_what_a_build_writes_is_what_changed_read_a_row_at_a_time(self):
        """publish.differences against its plain meaning, with rows gone, changed, new, given twice and as booleans; and
        what it writes leaves exactly the build's rows."""
        rnd = random.Random(4)
        for table, make in (('graph_links', lambda n: (f'a{n}', f'b{n % 3}', 'together', rnd.randrange(3), None)),
                            ('graph_same', lambda n: (f'a{n}', f'b{n % 3}', 'name', rnd.random() < 0.5))):
            keyed, select, _, insert = publish.TABLES[table]
            columns = select.split(' ')[1]
            for _ in range(40):
                db = sqlite3.connect(':memory:')
                db.execute(f"CREATE TABLE {table}({columns},PRIMARY KEY({','.join(columns.split(',')[:keyed])}))")
                db.executemany(insert, [make(n) for n in rnd.sample(range(12), rnd.randrange(12))])
                rows = [make(rnd.randrange(12)) for _ in range(rnd.randrange(16))]
                have, want = {r[:keyed]: r for r in db.execute(select)}, {r[:keyed]: r for r in rows}
                gone, there, new, renamed = publish.differences(db, table, iter(rows))
                self.assertEqual(gone, [k for k in have if k not in want])
                changed = [r for k, r in want.items() if have.get(k) != r]
                update = table in publish.UPDATES
                self.assertEqual(there, [r for r in changed if update and r[:keyed] in have])
                self.assertEqual(new, [r for r in changed if not (update and r[:keyed] in have)])
                publish.write(db, table, (gone, there, new, renamed))
                self.assertEqual({r[:keyed]: r for r in db.execute(select)}, want)
                db.close()

    def test_the_child_builds_without_looking_for_cycles_and_the_service_still_does(self):
        self.assertTrue(gc.isenabled())
        self.addCleanup(gc.enable)
        from machine.store import graph_history
        self.addCleanup(setattr, graph_history, 'KEEP', graph_history.KEEP)
        seen, thread = [], apart.threading.current_thread()
        self.addCleanup(setattr, thread, 'name', thread.name)
        with mock.patch.object(apart, 'work', lambda request: seen.append(gc.isenabled()) or {}), \
                mock.patch.object(apart, '_loads', lambda raw: {'state': None}), mock.patch.object(apart, '_set_state'), \
                mock.patch.object(apart.child_oom, 'raise_score'), mock.patch.object(apart, 'sys', mock.MagicMock()):
            apart.main()
        self.assertEqual(seen, [False])


if __name__ == '__main__':
    unittest.main()
