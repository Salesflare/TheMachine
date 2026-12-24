import json
import sqlite3
import unittest
from pathlib import Path

import test_graph as tg

graph = tg.graph
from machine.sources import enrichment


class DeletePermanently(unittest.TestCase):
    """Delete permanently: the person and what is tied to them go, cards stay without them, and they never come back."""
    add = tg.Graph.add
    build = tg.Graph.build
    node = tg.Graph.node
    ids = tg.Graph.ids

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = tg.CONFIG

    def dump(self):
        """Every text in every table, by table."""
        with sqlite3.connect(self.store.path) as db:
            tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
            return {t: json.dumps([list(map(str, r)) for r in db.execute(f'SELECT * FROM "{t}"')]) for t in tables}

    def test_deleted_means_gone_everywhere_and_a_new_message_does_not_bring_them_back(self):
        lee = tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Quote for Lee Parker')
        reply = tg.mail(2, 'Sam <sam@acme.com>', 'Lee Parker <lee@globex.com>', ('SENT',), title='Re: quote')
        group = tg.mail(1, 'Ann Doe <ann@hooli.example>', 'sam@acme.com', cc='Lee Parker <lee@globex.com>', title='Planning')  # Ann's: stays
        ann = tg.mail(1, 'Sam <sam@acme.com>', 'Ann Doe <ann@hooli.example>', ('SENT',), title='Hi Ann')
        self.add(lee, reply, group, ann)
        self.build()
        node = 'email:lee@globex.com'
        self.assertIsNotNone(self.node(node))
        lee_id, reply_id, group_id = self.ids([lee['source_id'], reply['source_id'], group['source_id']])
        stamp = tg.NOW.isoformat()
        with self.store.connect() as db:
            enrichment.save_person(db, node, 'found', {'title': 'Head of Sales', 'photo': 'https://media.example/lee.jpg'}, stamp)
            graph.set_role(db, node, 'customer', 'owner', stamp)
            graph.rename(db, node, 'Lee Parker', stamp)
            db.execute('INSERT INTO identity_names(identifier,name,email,checked_at) VALUES(?,?,?,?)', ('li:abc', 'Lee Parker', 'lee@globex.com', stamp))
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('c1','k1','Reply to Lee Parker',"
                       "'Draft: Hi Lee, the quote is attached. Write to lee@globex.com.',?,'[\"work\"]','pending',?)", (json.dumps([lee_id]), stamp))
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('c2','k2','Plan with Ann','Hi Ann, Lee may join.',?,'[\"work\"]','pending',?)",
                       (json.dumps([group_id]), stamp))
            about = db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Prefers calls in the morning','d1',?)", (stamp,)).lastrowid
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'review',?)", (about, node, stamp))
            db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Lee Parker signs off on budgets','d2',?)", (stamp,))
            db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Ann likes short emails','d3',?)", (stamp,))
            db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) "
                       "VALUES('mine','Lee Parker','send Lee Parker the quote',?,?,'work','open',?,?)", (stamp, reply_id, stamp, stamp))
        notes = Path(self.temp.name) / 'workspace' / 'memory'
        notes.mkdir(parents=True)
        (notes / '2026-10-15.md').write_text('# Notes\n- Lee Parker wants the quote by Friday\n- Ann is on holiday\n- lee@globex.com bounced once\n')
        self.build()

        with self.assertRaisesRegex(ValueError, 'Only the owner'):
            self.app.action('graph_person_delete', {'node_id': node})
        done = self.app.delete_person(node, workspace=Path(self.temp.name) / 'workspace')
        self.assertEqual((done['events'], done['facts'], done['cards'], done['notes']), (2, 2, 1, 2))

        dump = self.dump()
        kept = {'events'}  # Ann's message, with Lee on copy, is Ann's and the owner's: it stays
        for table, text in dump.items():
            if table in kept:
                continue
            for needle in ('lee@globex.com', 'Lee Parker', 'li:abc', 'Head of Sales', 'media.example', 'Prefers calls'):
                self.assertNotIn(needle, text, f'{needle} still in {table}')
        with self.store.connect() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT id FROM events')}, set(self.ids([group['source_id'], ann['source_id']])))
            cards = {r['id']: (r['title'], r['body']) for r in db.execute('SELECT id,title,body FROM suggestions')}
            self.assertEqual(db.execute('SELECT count(*) FROM forgotten_people').fetchone()[0], 3)  # email:lee@globex.com, li:abc and their name, hashed
            self.assertEqual(db.execute("SELECT count(*) FROM facts WHERE text='Ann likes short emails'").fetchone()[0], 1)
        self.assertEqual(cards['c1'], ('Reply to someone', 'Draft: Hi someone, the quote is attached. Write to someone.'))  # the card stays
        self.assertEqual(cards['c2'], ('Plan with Ann', 'Hi Ann, Lee may join.'))  # names someone else only by a first name: left alone
        self.assertEqual((notes / '2026-10-15.md').read_text(), '# Notes\n- Ann is on holiday\n')
        self.assertIsNone(self.node(node))
        self.assertIsNotNone(self.node('email:ann@hooli.example'))

        # New messages from them, or only to them, are not kept; they are not added, looked up or learned about again.
        again = tg.mail(0, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Following up')
        to_them = tg.mail(0, 'Sam <sam@acme.com>', 'lee@globex.com', ('SENT',), title='Sure')
        self.add(again, to_them)
        self.build()
        self.assertIsNone(self.node(node))
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT 1 FROM events WHERE source_id IN (?,?)', (again['source_id'], to_them['source_id'])).fetchone())
            self.assertEqual(enrichment.people_due(db, tg.NOW.isoformat(), 10), [{'identifier': 'email:ann@hooli.example', 'email': 'ann@hooli.example', 'name': 'Ann Doe', 'domain': 'hooli.example'}])
        self.assertNotIn('lee@globex.com', json.dumps(self.dump()['graph_nodes']))
        # The tombstone is a keyed hash: no address in it.
        self.assertNotIn('globex', self.dump()['forgotten_people'])

    def test_their_telegram_and_signal_chats_go_and_stay_out(self):
        from machine.chat_stores import signal_store
        from machine.chat_stores import telegram_store
        from machine.app import graph_actions
        sam, kim = '11111111-1111-4111-8111-111111111111', '22222222-2222-4222-8222-222222222222'
        stores = {name: Path(self.temp.name) / name for name in ('telegram', 'signal', 'unused')}
        with telegram_store.connect(stores['telegram']) as db:
            db.execute("INSERT INTO chats(id,kind,name,updated_at) VALUES('7','dm',x'00','now'),('8','dm',x'00','now')")
            db.execute("INSERT INTO messages(chat_id,msg_id,from_me,sender_id,occurred_at) VALUES('7',1,0,'7','now'),('8',2,0,'8','now'),('-20',3,0,'7','now')")
            db.commit()
        with signal_store.connect(stores['signal']) as db:
            db.execute("INSERT INTO signal_chats(id,kind,name,updated_at) VALUES(?,'dm',x'00','now')", (sam,))
            db.executemany("INSERT INTO signal_messages(chat_id,author,sent_at,from_me,occurred_at) VALUES(?,?,?,0,'now')", [(sam, sam, 1), (kim, kim, 2)])
            db.commit()
        stamp = tg.NOW.isoformat()
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES('tg:7','person','Sam Doe',1,?,1,?)",
                       (stamp, json.dumps({'identifiers': ['tg:7', 'sig:' + sam]})))
        config = {**tg.CONFIG, 'accounts': [{'id': 'tg-home', 'service': 'telegram', 'store': str(stores['telegram'])},
                                            {'id': 'sig-home', 'service': 'signal', 'store': str(stores['signal'])},
                                            {'id': 'tg-none', 'service': 'telegram', 'store': str(stores['unused'])}]}
        done = graph_actions.delete_person_everywhere(self.store, config, 'tg:7', workspace=Path(self.temp.name) / 'workspace')
        self.assertEqual(done['chat_messages'], 3)
        self.assertFalse(stores['unused'].exists())  # a store that was never made is not made now
        with telegram_store.connect(stores['telegram']) as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT chat_id,msg_id FROM messages')], [('8', 2)])
            self.assertEqual([r[0] for r in db.execute('SELECT id FROM chats')], ['8'])
            self.assertTrue(telegram_store.forgotten(db)('7'))
            self.assertFalse(telegram_store.forgotten(db)('8'))
        with signal_store.connect(stores['signal']) as db:
            self.assertEqual([r[0] for r in db.execute('SELECT author FROM signal_messages')], [kim])
            self.assertTrue(signal_store.forgotten(db)(sam))

    def test_a_chat_store_that_cannot_be_opened_drops_them_on_a_later_round(self):
        from machine import forgotten_people
        from machine.chat_stores import telegram_store
        from machine.app import graph_actions
        place = Path(self.temp.name) / 'telegram'
        with telegram_store.connect(place) as db:
            db.execute("INSERT INTO chats(id,kind,name,updated_at) VALUES('7','dm',x'00','now')")
            db.execute("INSERT INTO messages(chat_id,msg_id,from_me,sender_id,occurred_at) VALUES('7',1,0,'7','now')")
            db.commit()
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES('tg:7','person','Sam Doe',1,?,1,?)",
                       (tg.NOW.isoformat(), json.dumps({'identifiers': ['tg:7']})))
        config = {**tg.CONFIG, 'accounts': [{'id': 'tg-home', 'service': 'telegram', 'store': str(place)}]}
        real = telegram_store.connect

        def locked(path):
            raise sqlite3.OperationalError('database is locked')
        telegram_store.connect = locked
        try:
            with self.assertLogs(level='WARNING'):
                done = graph_actions.delete_person_everywhere(self.store, config, 'tg:7', workspace=Path(self.temp.name) / 'workspace')
            self.assertEqual(done['chat_messages'], 0)
            with self.assertLogs(level='WARNING'):
                self.assertEqual(graph_actions.retry_chats(self.store, config), 0)  # still locked: still owed
        finally:
            telegram_store.connect = real
        with self.store.connect() as db:
            self.assertEqual(forgotten_people.chats_owed(db), ['tg-home'])
        self.assertEqual(graph_actions.retry_chats(self.store, config), 1)
        with self.store.connect() as db:
            self.assertEqual(forgotten_people.chats_owed(db), [])
        with telegram_store.connect(place) as db:
            self.assertEqual(db.execute('SELECT count(*) FROM messages').fetchone()[0], 0)
            self.assertTrue(telegram_store.forgotten(db)('7'))
        self.assertEqual(graph_actions.retry_chats(self.store, config), 0)  # nothing owed: nothing opened

    def test_a_deletion_during_a_retry_keeps_what_it_owes(self):
        """A retry waits on a store while a Delete permanently runs: what that deletion owes stays owed, and a store the
        retry worked through with the list from before stays owed when someone was deleted meanwhile."""
        from machine import forgotten_people
        from machine.chat_stores import telegram_store
        from machine.app import graph_actions
        place = Path(self.temp.name) / 'telegram'
        with telegram_store.connect(place) as db:
            db.commit()
        config = {**tg.CONFIG, 'accounts': [{'id': 'tg-home', 'service': 'telegram', 'store': str(place)}]}
        real = graph_actions.forget_in_chats
        for someone_deleted, expected in ((False, ['sig-home']), (True, ['sig-home', 'tg-home'])):
            with self.subTest(someone_deleted=someone_deleted):
                with self.store.connect() as db:
                    forgotten_people.ensure(db)
                    forgotten_people.remember(db, ['tg:7'], 'now')
                    forgotten_people.settle_chats(db, ['sig-home', 'tg-home'], [], forgotten_people.people_now(db))  # a clean start
                    forgotten_people.owe_chats(db, ['tg-home'])  # the store the retry is on

                def meanwhile(*args, **kwargs):  # another Delete permanently while the retry is on the store
                    with self.store.connect() as db:
                        if someone_deleted:
                            forgotten_people.remember(db, ['tg:9'], 'now')
                        forgotten_people.owe_chats(db, ['sig-home'])
                    return real(*args, **kwargs)
                graph_actions.forget_in_chats = meanwhile
                try:
                    graph_actions.retry_chats(self.store, config)
                finally:
                    graph_actions.forget_in_chats = real
                with self.store.connect() as db:
                    self.assertEqual(forgotten_people.chats_owed(db), expected)
                    forgotten_people.unforget(db, ['tg:9'])


if __name__ == '__main__':
    unittest.main()
