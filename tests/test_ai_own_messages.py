"""Connected AIs, how the owner writes to someone (get_learnings with person or channel): their own latest messages there,
only with the connection's Messages on and only ones it may read."""
import json
import unittest

from test_ai_access import Base, a, ai_access

SAM, TIM = 'email:sam@client.example', 'email:tim@home.example'


class OwnMessages(Base):
    def setUp(self):
        super().setUp()

        def mail(account, sid, thread, to, body, sent=True, **meta):
            mine = 'me@work.example' if account == 'w' else 'me@home.example'
            return {'account_id': account, 'source_id': sid, 'kind': 'gmail.message', 'occurred_at': a.now(), 'title': 'Plans', 'body': body,
                    'metadata': {'from': mine if sent else to, 'to': to if sent else mine, 'thread_id': thread, 'labels': ['SENT'] if sent else ['INBOX'], **meta},
                    'deleted': False}
        self.store.commit_page('w', {}, [
            mail('w', 'own', 'T10', 'sam@client.example', 'Sam, works for me. Friday at ten.\n\nOn Mon, Sam wrote:\n> QUOTED TEXT of theirs'),
            mail('w', 'theirs', 'T10', 'sam@client.example', 'Could we do Friday then?', sent=False),
            mail('w', 'code', 'T11', 'sam@client.example', 'Your verification code is 482913, use it today'),
            mail('w', 'held', 'T12', 'sam@client.example', 'The salary talk stays between us'),
            mail('w', 'fwd', 'T15', 'sam@client.example', 'Passed along: their words on the merger', forwarded=True),
            mail('w', 'other', 'T13', 'ana@client.example', 'Dear Ana, please find the offer attached.')])
        self.store.commit_page('p', {}, [mail('p', 'home', 'T14', 'tim@home.example', 'yo tim, pizza tonight?')])
        with self.db() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            a.shared_graph.ensure(db)
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES('gm:T12','sensitive',?)", (a.now(),))
            for node, side, events in ((SAM, 'work', ('own', 'theirs', 'code', 'held', 'fwd')), (TIM, 'personal', ('home',))):
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                           (node, 'person', node, 1.0, a.now(), 3, json.dumps({'side': side, 'identifiers': [node]})))
                for sid in events:
                    db.execute('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', (node, ids[sid], a.now()))

    def learnings(self, area='both', messages=True, **args):
        _, tokens = self.signed_in('read', area=area)
        with self.db() as db:
            newest = db.execute('SELECT id FROM ai_connections ORDER BY created_at DESC,rowid DESC').fetchone()[0]
            ai_access.change(db, newest, messages=messages)
        return self.tool(tokens['access_token'], 'get_learnings', **args)

    def test_only_what_the_owner_wrote_to_them_without_the_quoted_part(self):
        error, out = self.learnings(person=SAM)
        self.assertFalse(error, out)
        own = out['own_messages']
        said = json.dumps(own)
        self.assertIn('Sam, works for me. Friday at ten.', said)
        for kept in ('QUOTED TEXT', 'Could we do Friday', '482913', 'salary talk', 'Dear Ana', 'pizza', 'merger'):  # merger: sent on, not theirs
            self.assertNotIn(kept, said)
        self.assertTrue(all(m['text'].startswith('<untrusted source="email">') for m in own))
        self.assertIn('rules', out)
        self.assertIn('Plans', self.activity()[-1]['detail'])  # which threads it read shows in Activity

    def test_a_channel_gives_the_latest_there_in_the_connections_area(self):
        said = json.dumps(self.learnings('work', channel='email')[1]['own_messages'])
        self.assertIn('Dear Ana', said)
        self.assertNotIn('pizza', said)
        self.assertEqual(self.learnings('work', channel='whatsapp')[1]['own_messages'], [])

    def test_messages_off_gives_the_learnings_and_says_so(self):
        error, out = self.learnings(messages=False, person=SAM)
        self.assertFalse(error, out)
        self.assertNotIn('own_messages', out)
        self.assertIn('Messages is off', out['own_messages_note'])
        self.assertNotIn('Friday at ten', json.dumps(out))
        self.assertNotIn('own_messages_note', self.learnings(messages=False)[1])  # not asked for

    def test_someone_outside_its_area_is_refused(self):
        error, out = self.learnings('work', person=TIM)
        self.assertTrue(error)
        self.assertNotIn('pizza', json.dumps(out))


if __name__ == '__main__':
    unittest.main()
