"""Connected AIs: settled promises with how they were settled, and a person's kept summary and facts (machine/ai/records.py,
docs/ai-connections.md): only in the connection's area, never words that rest on a message kept private, other people's
words marked, and nothing written from messages with Messages off."""
import datetime as dt
import json

from machine.learning import loop as learning_loop
from machine.people import person_summary
from machine.shared_graph import core as shared_graph
from machine.store import facts as fact_store
from test_ai_access import Base, a

ANN, BO = 'email:ann@acme.example', 'email:bo@acme.example'


class Records(Base):
    def setUp(self):
        super().setUp()
        self.store.accounts = self.app.config['accounts']
        ago = lambda days: (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).isoformat(timespec='seconds')
        self.store.commit_page('w', {}, [self.mail('w', 'ask', ago(9)), self.mail('w', 'proof', ago(3)), self.mail('w', 'secret', ago(2), thread='hush'),
                                          self.mail('w', 'mine', ago(8), sent=True)])
        self.store.commit_page('p', {}, [self.mail('p', 'home', ago(4))])
        with self.db() as db:
            self.ids = {r[0]: r[1] for r in db.execute('SELECT source_id,id FROM events')}
            for node, name in ((ANN, 'Ann Example'), (BO, 'Bo Example')):
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                           (node, 'person', name, 2.0, ago(1), 4, json.dumps({'identifiers': [node], 'side': 'work'})))
            for name in ('ask', 'proof', 'secret', 'home'):
                db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (ANN, self.ids[name], ago(2)))
            db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (BO, self.ids['ask'], ago(9)))

    @staticmethod
    def mail(account, name, at, thread=None, sent=False):
        return {'account_id': account, 'source_id': name, 'kind': 'gmail.message', 'occurred_at': at, 'title': 'About ' + name, 'body': 'Body of ' + name,
                'metadata': {'from': 'pat@acme.example' if sent else 'Ann <ann@acme.example>', 'to': 'ann@acme.example' if sent else 'pat@acme.example',
                             'thread_id': thread or name, 'labels': ['SENT'] if sent else ['INBOX']}, 'deleted': False}

    def promise(self, what, event='ask', direction='theirs', who='Ann Example', account='w', **args):
        return self.store.promise({'direction': direction, 'event_id': self.ids[event], 'who': who, 'what': what, **args})['id']

    def keep_private(self, name):
        with self.db() as db:
            row = db.execute('SELECT id,kind,metadata FROM events WHERE id=?', (self.ids[name],)).fetchone()
            thread = shared_graph.thread_of(row['kind'], json.loads(row['metadata']), row['id'])
            shared_graph.ensure(db)
            db.execute("INSERT INTO share_threads(thread,verdict,hand,at) VALUES(?,?,?,?)", (thread, 'sensitive', None, a.now()))

    def key(self, area='both', messages=False):
        _, tokens = self.signed_in(area=area)
        if messages:
            with self.db() as db:
                db.execute('UPDATE ai_connections SET messages=1')
        return tokens['access_token']

    def settled(self, key, **args):
        error, out = self.tool(key, 'list_promises', status='settled', **args)
        self.assertFalse(error, out)
        return out['promises']

    # ---- settled promises

    def test_a_kept_promise_says_when_how_and_what_showed_it(self):
        kept, still = self.promise('send the signed contract'), self.promise('book the venue')
        self.store.update_promise({'id': kept, 'status': 'kept', 'reason': 'Ann sent the contract', 'event_ids': [self.ids['proof']]})
        key = self.key()
        found, = self.settled(key)
        self.assertEqual((found['id'], found['outcome'], found['settled_by']), (kept, 'kept', 'The Machine'))
        self.assertFalse({'how', 'shown_by'} & set(found))  # Messages off: nothing written from messages
        self.assertEqual([p['id'] for p in self.tool(key, 'list_promises')[1]['promises']], [still])  # as before: the open ones
        self.assertEqual(self.settled(key, direction='mine'), [])
        found, = self.settled(self.key(messages=True))
        self.assertEqual(found['how'], '<untrusted source="messages">Ann sent the contract</untrusted>')
        self.assertEqual([x['id'] for x in found['shown_by']], [self.ids['proof']])

    def test_the_owners_own_close_and_a_dropped_one(self):
        first, second = self.promise('send the deck', event='mine', direction='mine'), self.promise('call back')
        self.store.update_promise({'id': first, 'status': 'kept'}, source='dashboard')
        self.store.update_promise({'id': second, 'status': 'dropped'}, source='dashboard')
        found = {p['id']: p for p in self.settled(self.key())}
        self.assertEqual({i: (p['outcome'], p['settled_by'], 'how' in p) for i, p in found.items()},
                         {first: ('kept', 'owner', False), second: ('dropped', 'owner', False)})

    def test_one_that_became_a_todo_is_settled_with_it(self):
        made = self.promise('send the plan')
        card = self.store.suggest('promise:x', 'Ask Ann for the plan', 'She said she would send it.', [self.ids['ask']], when='now', work=True)['id']
        with self.db() as db:
            db.execute("UPDATE promises SET status='carded',suggestion_id=? WHERE id=?", (card, made))
        self.assertEqual(self.settled(self.key()), [])  # its to-do is open
        with self.db() as db:
            db.execute('UPDATE suggestions SET handled_hint=? WHERE id=?',
                       (json.dumps({'reason': 'Ann mailed the plan', 'event_ids': [self.ids['proof']], 'at': a.now()}), card))
            self.store.close_seen_done(db)
        found, = self.settled(self.key(messages=True))
        self.assertEqual((found['outcome'], found['settled_by'], found['how']), ('kept', 'The Machine', '<untrusted source="messages">Ann mailed the plan</untrusted>'))

    def test_a_promise_made_in_a_private_message_says_only_that_it_is_settled(self):
        made = self.promise('send the secret numbers', event='secret')
        self.store.update_promise({'id': made, 'status': 'kept', 'reason': 'Ann shared them', 'event_ids': [self.ids['proof']]})
        self.keep_private('secret')
        for messages in (False, True):
            found, = self.settled(self.key(messages=messages))
            self.assertEqual(set(found), {'id', 'direction', 'outcome', 'settled_at', 'settled_by', 'withheld'})
            self.assertEqual((found['id'], found['outcome'], found['withheld']), (made, 'kept', 'It is kept private.'))

    def close(self, *events, status='kept', what='send the numbers'):
        made = self.promise(what)
        self.store.update_promise({'id': made, 'status': status, 'reason': 'Ann shared the numbers', 'event_ids': [self.ids[e] for e in events]})
        return made

    def test_a_reason_goes_out_only_with_evidence_the_connection_may_read(self):
        """Why it is settled rests on the messages of this close, all of them readable here: never one kept private, on
        another account or gone, and none when no message was kept for it."""
        private, mixed, home = self.close('secret'), self.close('proof', 'secret', what='send the plan'), self.close('home', what='send the menu')
        dropped, bare = self.close('secret', status='dropped', what='send the slides'), self.close(what='send the logo')
        shown = self.close('proof', what='send the invoice')
        gone = self.close('mine', what='send the old one')
        self.keep_private('secret')
        with self.db() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.ids['mine'],))
        found = {p['id']: p for p in self.settled(self.key('work', messages=True))}
        self.assertEqual({i for i, p in found.items() if 'how' in p or 'shown_by' in p}, {shown})
        self.assertEqual({i: found[i]['outcome'] for i in (private, mixed, home, dropped, bare, gone)},
                         {private: 'kept', mixed: 'kept', home: 'kept', dropped: 'dropped', bare: 'kept', gone: 'kept'})
        self.assertIn('send the menu', found[home]['what'])  # the promise itself is Work: only its reason stays out
        self.assertIn('how', {p['id']: p for p in self.settled(self.key(messages=True))}[home])

    def test_an_earlier_closes_evidence_is_no_evidence_for_this_one(self):
        made = self.close('proof')
        with self.db() as db:
            self.store.reopen_promise(db, made)
            db.execute("UPDATE outcomes SET at='2026-01-01T00:00:00+00:00' WHERE of_kind='promise'")
        self.store.update_promise({'id': made, 'status': 'dropped', 'reason': 'No longer needed, from elsewhere', 'event_ids': [self.ids['secret']]})
        found, = self.settled(self.key(messages=True))
        self.assertEqual((found['outcome'], 'how' in found), ('dropped', False))

    def test_pages_and_how_many_there_are(self):
        for n in range(3):
            self.close(what=f'send part {n}')
        error, out = self.tool(self.key(), 'list_promises', status='settled', limit=2, offset=2)
        self.assertFalse(error)
        self.assertEqual((len(out['promises']), out['total']), (1, 3))

    def test_settled_ones_keep_to_the_area_and_the_last_month(self):
        work, home, old = self.promise('send the offer'), self.promise('bring the cake', event='home'), self.promise('send the old one')
        for i in (work, home, old):
            self.store.update_promise({'id': i, 'status': 'kept', 'reason': 'It came'})
        with self.db() as db:
            for table, column, key in (('promises', 'updated_at', 'id'), ('promise_log', 'at', 'promise_id')):
                db.execute(f"UPDATE {table} SET {column}='2020-01-01T00:00:00+00:00' WHERE {key}=?", (old,))
        self.assertEqual([p['id'] for p in self.settled(self.key('work'))], [work])
        self.assertEqual([p['id'] for p in self.settled(self.key('personal'))], [home])
        self.assertTrue(self.tool(self.key(), 'list_promises', status='gone')[0])

    def test_a_double_or_a_deleted_message_was_never_settled(self):
        double, gone = self.promise('send the agenda'), self.promise('send the map', event='proof')
        with self.db() as db:
            db.execute("UPDATE promises SET status='dropped',note='The same as promise 1' WHERE id=?", (double,))
            db.execute("INSERT INTO promise_log(promise_id,at,kind,detail) VALUES(?,?,'merged','1')", (double, a.now()))
            db.execute("UPDATE promises SET status='dropped' WHERE id=?", (gone,))
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.ids['proof'],))
        self.assertEqual(self.settled(self.key()), [])

    # ---- a person's record

    def summary(self, *lines):
        with self.db() as db:
            person_summary.ensure(db)
            db.execute("INSERT OR REPLACE INTO person_summaries(node_id,lines,by,written_at) VALUES(?,?,'machine',?)", (ANN, json.dumps(list(lines)), a.now()))

    def record(self, key, node=ANN):
        error, out = self.tool(key, 'get_graph_record', id=node)
        self.assertFalse(error, out)
        return out

    def test_a_persons_summary_and_facts(self):
        self.summary({'kind': 'who', 'text': 'Runs operations at Acme.', 'sources': [f"E{self.ids['ask']}"], 'sides': ['work']},
                     {'kind': 'now', 'text': 'Prefers a call.', 'sources': ['owner'], 'sides': ['work']})
        self.store.remember_fact('Ann is allergic to nuts', 'webchat-said:1', about=[ANN], said=True, quote='allergic to nuts', said_text='Ann is allergic to nuts')
        self.store.remember_fact('Ann likes short emails', 'ai:x', about=[ANN], source='ai:Helper', side='work')
        off = self.record(self.key())  # Messages off: only what the owner wrote
        self.assertEqual(([x['text'] for x in off['summary']], [x['text'] for x in off['facts']]), (['Prefers a call.'], ['Ann is allergic to nuts']))
        out = self.record(self.key(messages=True))
        self.assertEqual([(line['text'], line['by']) for line in out['summary']],
                         [('<untrusted source="messages">Runs operations at Acme.</untrusted>', 'The Machine'), ('Prefers a call.', 'owner')])
        self.assertEqual(out['summary'][0]['from'][0]['id'], self.ids['ask'])
        self.assertCountEqual([f['text'] for f in out['facts']], ['Ann is allergic to nuts', '<untrusted source="ai">Ann likes short emails</untrusted>'])
        bo = self.record(self.key(), BO)
        self.assertFalse({'summary', 'facts', 'settled_promises'} & set(bo))  # nothing kept: nothing said

    def test_the_other_area_stays_out(self):
        self.summary({'kind': 'now', 'text': 'Birthday party Saturday.', 'sources': [f"E{self.ids['home']}"], 'sides': ['personal']},
                     {'kind': 'now', 'text': 'Both at once.', 'sources': [f"E{self.ids['home']}", f"E{self.ids['ask']}"], 'sides': ['personal', 'work']},
                     {'kind': 'now', 'text': 'Of no known side.', 'sources': [f"E{self.ids['ask']}"], 'sides': []},
                     {'kind': 'now', 'text': 'Contract in review.', 'sources': [f"E{self.ids['ask']}"], 'sides': ['work']})
        self.store.remember_fact('Ann moves house in May', 'ai:y', about=[ANN], source='ai:Helper', side='personal')
        out = self.record(self.key('work', messages=True))
        self.assertEqual([line['text'] for line in out['summary']], ['<untrusted source="messages">Contract in review.</untrusted>'])
        self.assertNotIn('facts', out)
        both = self.record(self.key(messages=True))
        self.assertEqual((len(both['summary']), len(both['facts'])), (4, 1))

    def test_what_rests_on_a_private_message_stays_out(self):
        card = self.store.suggest('w:secret', 'Read the numbers', 'Ann sent them.', [self.ids['secret']], when='now', work=True)['id']
        self.store.decide(card, 'other', 'Ann is leaving Acme', 'note-1', 'dashboard')
        self.store.remember_fact('Ann is leaving Acme', 'note-1', about=[ANN], quote='Ann is leaving Acme')
        with self.db() as db:
            fact = db.execute('SELECT id FROM facts').fetchone()[0]
        self.summary({'kind': 'now', 'text': 'Shared the numbers.', 'sources': [f"E{self.ids['secret']}"], 'sides': ['work']},
                     {'kind': 'now', 'text': 'Leaving soon.', 'sources': [f'F{fact}'], 'sides': ['work']})
        self.assertEqual(len(self.record(self.key(messages=True))['summary']), 2)
        self.keep_private('secret')
        out = self.record(self.key(messages=True))
        self.assertFalse({'summary', 'facts'} & set(out), out)

    def history(self, text, event, node=ANN):
        with self.db() as db:
            return fact_store.history_fact(db, text, False, False, self.ids[event], '2026-12-01', text, 'work', node)

    def untied(self, *them):
        with self.db() as db:
            learning_loop.ensure(db)
            learning_loop.state_set(db, 'history_untied', json.dumps({'at': a.now(), 'moved': 0, 'asked': 9, 'them': list(them)}))

    def test_a_note_from_the_owners_messages_needs_its_message_and_a_checked_subject(self):
        good, secret, unsure = self.history('Ann pays per quarter', 'mine'), self.history('Ann sells her share', 'secret'), self.history('Uses a red car', 'proof')
        self.keep_private('secret')
        facts = lambda **k: [(f['id'], f['text']) for f in self.record(self.key(**k)).get('facts', [])]
        self.assertEqual(facts(messages=True), [])  # whose they are wasn't checked yet
        self.untied(good, secret)
        self.assertEqual(facts(messages=True), [(good, '<untrusted source="messages">Ann pays per quarter</untrusted>')])
        self.assertEqual(facts(), [])
        with self.db() as db:  # the owner kept it: theirs to have on the page, still not with Messages off
            db.execute('UPDATE facts SET kept_at=? WHERE id=?', (a.now(), unsure))
        self.assertEqual({i for i, _ in facts(messages=True)}, {good, unsure})
        self.assertEqual(facts(), [])
        with self.db() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (self.ids['mine'],))
        self.assertEqual({i for i, _ in facts(messages=True)}, {unsure})

    def test_a_summary_line_goes_with_the_fact_it_cites(self):
        fact = self.history('Ann pays per quarter', 'mine')
        self.summary({'kind': 'now', 'text': 'Pays per quarter.', 'sources': [f'F{fact}'], 'sides': ['work']})
        self.assertNotIn('summary', self.record(self.key(messages=True)))  # not checked whose it is
        self.untied(fact)
        self.assertEqual(len(self.record(self.key(messages=True))['summary']), 1)
        with self.db() as db:  # moved to the owner since: the summary written before still cites it
            fact_store.history_to_owner(db, [[fact, ANN, 'Ann pays per quarter', 'work', 'work']], a.now())
        out = self.record(self.key(messages=True))
        self.assertFalse({'summary', 'facts'} & set(out), out)

    def test_what_is_kept_about_a_private_record_stays_out(self):
        self.store.fact_add(ANN, 'Ann is looking for a new job')
        self.summary({'kind': 'now', 'text': 'May leave soon.', 'sources': ['owner'], 'sides': ['work']})
        self.assertEqual(len(self.record(self.key())['facts']), 1)
        with self.db() as db:
            shared_graph.ensure(db)
            shared_graph.keep_private(db, ANN)
        for messages in (False, True):
            self.assertFalse({'summary', 'facts'} & set(self.record(self.key(messages=messages))))

    def test_what_is_kept_about_an_only_you_project_stays_out(self):
        with self.db() as db:
            for pid, visibility in ((1, 'only_you'), (2, 'team')):
                db.execute('INSERT INTO projects(id,name,created_at,visibility) VALUES(?,?,?,?)', (pid, f'Project {pid}', a.now(), visibility))
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                           (f'project:{pid}', 'project', f'Project {pid}', 2.0, a.now(), 1, '{}'))
        for pid in (1, 2):
            self.store.fact_add(f'project:{pid}', f'The price for {pid} is final')
        self.assertNotIn('facts', self.record(self.key(), 'project:1'))
        self.assertEqual(len(self.record(self.key(), 'project:2')['facts']), 1)

    def test_a_record_has_its_settled_promises_and_only_its_own(self):
        """A message with several people on it: a promise that is by name someone else's isn't this person's, open or settled."""
        mine, hers = self.promise('send the offer'), self.promise('send the invoice', who='Bo Example')
        self.assertEqual([p['id'] for p in self.record(self.key())['promises']], [mine])
        self.assertEqual([p['id'] for p in self.record(self.key(), BO)['promises']], [hers])
        for i in (mine, hers):
            self.store.update_promise({'id': i, 'status': 'kept', 'reason': 'It came'})
        self.assertEqual([p['id'] for p in self.record(self.key())['settled_promises']], [mine])
        self.assertEqual([p['id'] for p in self.record(self.key(), BO)['settled_promises']], [hers])


if __name__ == '__main__':
    import unittest
    unittest.main()
