"""Connected AIs: what get_graph_record, search_graph and list_todos say about who someone is and what is going on with
them (ai_records.about, within, came_from), and adding someone (add_record): docs/ai-connections.md, only in the
connection's area, nothing about a record or message kept private, and message text only with Messages on."""
import datetime as dt
import json

from machine.people import crm_fields
from machine.people import forgotten_people
from machine.shared_graph import core as shared_graph
from machine.owner_error import OwnerError
from test_ai_access import Base, a

ORG, ANN, BO, KIM = 'org:acme-corp.example', 'email:ann@acme-corp.example', 'email:bo@acme-corp.example', 'email:kim@home.example'
PROJECT, SECRET = 'project:901', 'project:902'


class RecordPage(Base):
    def setUp(self):
        super().setUp()
        self.store.accounts = self.app.config['accounts']
        self.ago = lambda days: (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).isoformat(timespec='seconds')
        self.store.commit_page('w', {}, [self.mail('offer', 'Ann', 'ann', 3, 'Shelves for hall two', 'We want sixty shelves.'),
                                         self.mail('older', 'Ann', 'ann', 9, 'Shelves for hall two', 'First question.', thread='offer'),
                                         self.mail('invoice', 'Bo', 'bo', 5, 'Invoice 12', 'It is paid.'), self.mail('hush', 'Bo', 'bo', 1, 'Between us', 'Salaries.')])
        with self.db() as db:
            self.ids = {r[0]: r[1] for r in db.execute('SELECT source_id,id FROM events')}
            node = lambda i, kind, name, strength, **info: db.execute(
                'INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,1,?)', (i, kind, name, strength, self.ago(1), json.dumps(info)))
            node(ORG, 'org', 'Acme Corp', 5, domain='acme-corp.example', role='customer')
            node(ANN, 'person', 'Ann Example', 3, identifiers=[ANN], side='work', org=ORG, notes='Likes short mails', edited=['notes'],
                 profile={'title': 'Buyer', 'sources': {'title': {'from': 'signature'}}})
            node(BO, 'person', 'Bo Example', 2, identifiers=[BO], side='work', org=ORG, edited=['title'], profile={'title': 'Finance'})
            node(KIM, 'person', 'Kim Example', 1, identifiers=[KIM], side='personal', org=ORG)
            for person in (ANN, BO, KIM):
                db.execute("INSERT INTO graph_links(a,b,kind,strength) VALUES(?,?,'member',1)", (person, ORG))
            db.execute("INSERT INTO boards(id,name,stages,source,created_at,visibility) VALUES(1,'Sales',?,'owner',?,'team')", (json.dumps([{'name': 'Offer'}]), a.now()))
            for n, name, seen in ((901, 'Hall two', 'team'), (902, 'Takeover', 'only_you')):
                db.execute("INSERT INTO projects(id,name,created_at,board_id,stage,org,visibility) VALUES(?,?,?,1,'Offer','acme-corp.example',?)", (n, name, a.now(), seen))
                node(f'project:{n}', 'project', name, 1)
                db.execute("INSERT INTO graph_links(a,b,kind,strength) VALUES(?,?,'project',1)", (ANN, f'project:{n}'))
            for person, names in ((ANN, ('offer', 'older')), (BO, ('invoice', 'hush'))):
                db.executemany('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,0,1)', [(person, self.ids[n], self.ago(2)) for n in names])
            crm_fields.save_field(db, {'kind': 'org', 'name': 'Contract until', 'type': 'date'})
            row = db.execute('SELECT id,kind,metadata FROM events WHERE id=?', (self.ids['hush'],)).fetchone()
            shared_graph.ensure(db)
            db.execute('INSERT INTO share_threads(thread,verdict,hand,at) VALUES(?,?,?,?)', (shared_graph.thread_of(row['kind'], json.loads(row['metadata']), row['id']), 'sensitive', None, a.now()))
        self.todo = self.store.suggest('t:1', 'Send the offer', 'She asked.', [self.ids['offer']], when='now', work=True, urgent=True)['id']
        self.store.promise({'direction': 'theirs', 'event_id': self.ids['invoice'], 'who': 'Bo Example', 'what': 'send the receipt'})

    def mail(self, name, who, box, days, title, body, thread=None):
        return {'account_id': 'w', 'source_id': name, 'kind': 'gmail.message', 'occurred_at': self.ago(days), 'title': title, 'body': body,
                'metadata': {'from': f'{who} <{box}@acme-corp.example>', 'to': 'pat@acme.example', 'thread_id': thread or name, 'labels': ['INBOX']}, 'deleted': False}

    def key(self, area='work', messages=True, level='draft'):
        _, tokens = self.signed_in(area=area, level=level)
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=?', (int(messages),))
        return tokens['access_token']

    def named(self, key, call, args):  # tool() has a parameter called name
        _, _, reply = self.call(key, params={'name': call, 'arguments': args})
        text = reply['result']['content'][0]['text']
        return (True, text) if reply['result']['isError'] else (False, json.loads(text))

    def ask(self, key, call, **args):
        error, out = self.tool(key, call, **args) if 'name' not in args else self.named(key, call, args)
        self.assertFalse(error, out)
        return out

    def test_an_organization_has_its_peoples_todos_promises_and_messages(self):
        out = self.ask(self.key(), 'get_graph_record', id=ORG)
        self.assertEqual([t['title'] for t in out['todos']], ['<untrusted source="messages">Send the offer</untrusted>'])
        self.assertEqual([p['who'] for p in out['promises']], ['Bo Example'])
        self.assertEqual([(p['id'], p['title']) for p in out['people']], [(ANN, '<untrusted source="web">Buyer</untrusted>'), (BO, 'Finance')])  # the owner's own word unmarked
        self.assertEqual(out['projects'], [{'id': PROJECT, 'name': 'Hall two', 'board': 'Sales', 'stage': 'Offer'}])  # none Only you
        self.assertEqual(out['fields'], {'Contract until': None})
        self.assertEqual([m['id'] for m in out['latest']], [self.ids['offer'], self.ids['invoice']])  # one a thread, the newest first, none held back
        self.assertIn('<untrusted source="email">We want sixty shelves.</untrusted>', json.dumps([m['text'] for m in out['latest']]).replace('\\"', '"'))

    def test_record_and_todo_pages_open_only_permitted_messages(self):
        self.store.commit_page('w', {}, [self.mail(f'part{i}', 'Buyer', 'buyer', i + 10, 'Order', 'x' * 700) for i in range(22)])
        with self.db() as db:
            db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) SELECT ?,id,occurred_at,0,1 FROM events WHERE source_id LIKE 'part%'", (ANN,))
            ids = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id LIKE 'part%' ORDER BY id")]
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps(ids + [self.ids['hush']]), self.todo))
        key = self.key()
        for node in (ANN, ORG):
            page = self.ask(key, 'get_graph_record', id=node)
            more = self.ask(key, 'get_graph_record', id=node, message_offset=page['next_message_offset'])
            self.assertFalse({m['id'] for m in page['latest']} & {m['id'] for m in more['latest']})
            hit = more['latest'][0]
            rest, = self.ask(key, 'read_thread', id=hit['id'], body_offset=hit['body_next_offset'])['messages']
            self.assertIn('x' * 460, rest['text'])
        page = self.ask(key, 'get_todo', id=self.todo)
        tail = self.ask(key, 'get_todo', id=self.todo, source_offset=page['next_source_offset'])
        self.assertEqual([m.get('id') for m in tail['sources']], ids[20:] + [None])
        self.assertNotIn('Between us', json.dumps(tail))
        off = self.ask(self.key(messages=False), 'get_todo', id=self.todo, source_offset=20)
        self.assertFalse(any('id' in m for m in off['sources']))

    def test_the_activity_line_names_the_threads_it_read(self):
        key = self.key()
        self.ask(key, 'get_graph_record', id=ORG)
        with self.db() as db:
            line = db.execute('SELECT detail FROM ai_activity ORDER BY id DESC LIMIT 1').fetchone()[0]
        self.assertIn('Acme Corp', line)
        self.assertIn('Shelves for hall two', line)
        self.assertNotIn('Between us', line)

    def test_messages_off_says_who_and_where_but_no_message(self):
        out = self.ask(self.key(messages=False), 'get_graph_record', id=ORG)
        self.assertNotIn('latest', out)
        self.assertEqual(len(out['people']), 2)
        self.assertNotIn('sixty', json.dumps(out))

    def test_a_person_has_where_they_work_and_the_owners_notes(self):
        out = self.ask(self.key(), 'get_graph_record', id=ANN)
        self.assertEqual((out['org_name'], out['notes'], [p['id'] for p in out['projects']]), ('Acme Corp', 'Likes short mails', [PROJECT]))
        found = {f['id']: f for f in self.ask(self.key(), 'search_graph', query='example')['found']}
        self.assertEqual(found[ANN]['org_name'], 'Acme Corp')

    def test_a_project_has_its_people_stage_and_organization(self):
        out = self.ask(self.key(), 'get_graph_record', id=PROJECT)
        self.assertEqual((out['board'], out['stage'], out['org'], out['org_name']), ('Sales', 'Offer', ORG, 'Acme Corp'))
        self.assertEqual([p['name'] for p in out['people']], ['Ann Example'])
        self.assertEqual(self.ask(self.key(), 'search_graph', query='Hall two')['found'][0]['stage'], 'Offer')

    def test_what_a_description_was_written_from_must_be_readable(self):
        about = lambda sources, key: (self.set_about(sources), self.ask(key, 'get_graph_record', id=PROJECT).get('about'))[1]
        on, off = self.key(), self.key(messages=False)
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1 WHERE id=(SELECT id FROM ai_connections ORDER BY rowid LIMIT 1)')
        self.assertIn('Sixty shelves', about([f"E{self.ids['offer']}"], on))
        self.assertIsNone(about([f"E{self.ids['offer']}"], off))
        self.assertIsNone(about([f"E{self.ids['offer']}", f"E{self.ids['hush']}"], on))
        self.assertIsNone(about(['F99'], on))

    def set_about(self, sources):
        with self.db() as db:
            db.execute("UPDATE projects SET about='Sixty shelves for hall two.',about_by='machine',about_at=?,about_sources=? WHERE id=901", (a.now(), json.dumps(sources)))

    def test_a_private_record_gives_nothing_of_this(self):
        with self.db() as db:
            db.execute('INSERT INTO share_private(node_id,at) VALUES(?,?)', (BO, a.now()))
        out = self.ask(self.key(), 'get_graph_record', id=ORG)
        self.assertEqual([p['id'] for p in out['people']], [ANN])
        self.assertEqual(out['promises'], [])  # on his message
        bo = self.ask(self.key(), 'get_graph_record', id=BO)
        self.assertEqual({'org_name', 'fields', 'projects', 'title', 'latest'} & set(bo), set())

    def test_the_list_says_who_each_todo_is_from(self):
        todo = next(t for t in self.ask(self.key(), 'list_todos')['todos'] if t['id'] == self.todo)
        self.assertEqual(todo['from'], {'who': '<untrusted source="email">Ann <ann@acme-corp.example></untrusted>', 'channel': 'email', 'at': self.ago(3)[:10] + todo['from']['at'][10:]})
        with self.db() as db:
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps([self.ids['hush']]), self.todo))
        left = next(t for t in self.ask(self.key(), 'list_todos')['todos'] if t['id'] == self.todo)
        self.assertNotIn('from', left)

    def test_a_chat_draft_is_a_draft_too(self):
        with self.db() as db:
            db.execute('UPDATE suggestions SET next_action=? WHERE id=?', (json.dumps({'kind': 'whatsapp', 'account_id': 'w', 'to_name': 'Ann Example', 'body': 'On its way.'}), self.todo))
        out = self.ask(self.key(), 'get_todo', id=self.todo)
        self.assertTrue(out['has_draft'])
        self.assertEqual((out['draft']['kind'], out['draft']['to'], out['draft']['text']),
                         ('whatsapp', ['<untrusted source="messages">Ann Example</untrusted>'], '<untrusted source="messages">On its way.</untrusted>'))

    # ---- add_record

    def test_adding_someone_and_its_undo(self):
        key = self.key(messages=False)
        made = self.ask(key, 'add_record', kind='person', name='Hanna Lind', email='hanna@north.example', org='North',
                        details={'title': 'Buyer', 'notes': 'Met at the fair'}, tags=['fair'])
        self.assertTrue(made['added'])
        page = self.ask(key, 'get_graph_record', id=made['id'])
        self.assertEqual((page['title'], page['notes'], page['tags'], page['org_name']), ('Buyer', 'Met at the fair', ['fair'], 'North'))
        self.assertEqual(self.ask(key, 'search_graph', query='Hanna')['found'][0]['id'], made['id'])  # a Work connection sees whom it added
        self.assertFalse(self.ask(key, 'add_record', kind='person', name='Hanna Lind', email='hanna@north.example')['added'])
        with self.db() as db:
            write = db.execute('SELECT id FROM ai_writes ORDER BY id DESC LIMIT 1').fetchone()[0]
        self.app.ai_undo({'id': write})
        with self.db() as db:
            for sql in ('SELECT 1 FROM graph_nodes WHERE id=?', 'SELECT 1 FROM crm_tags WHERE node_id=?', 'SELECT 1 FROM person_edits WHERE identifier=?', 'SELECT 1 FROM manual_nodes WHERE identifier=?', 'SELECT 1 FROM person_orgs WHERE identifier=?'):
                self.assertIsNone(db.execute(sql, (made['id'],)).fetchone(), sql)

    def test_undo_never_takes_what_was_added_since(self):
        key = self.key(messages=False)
        made = self.ask(key, 'add_record', kind='org', name='North', website='north.example')
        with self.db() as db:
            write = db.execute('SELECT id FROM ai_writes ORDER BY id DESC LIMIT 1').fetchone()[0]
        self.ask(key, 'update_record', id=made['id'], add_tags=['fair'])
        with self.assertRaises(OwnerError):
            self.app.ai_undo({'id': write})

    def test_with_messages_on_it_waits_for_the_owner(self):
        out = self.ask(self.key(), 'add_record', kind='person', name='Hanna Lind')
        self.assertTrue(out['waiting'])
        with self.db() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM graph_nodes WHERE name='Hanna Lind'").fetchone())
            write = db.execute('SELECT id FROM ai_writes ORDER BY id DESC LIMIT 1').fetchone()[0]
        self.app.ai_apply({'id': write})
        with self.db() as db:
            self.assertIsNotNone(db.execute("SELECT 1 FROM graph_nodes WHERE name='Hanna Lind'").fetchone())

    def test_a_personal_connection_adds_people_and_no_organizations(self):
        key = self.key(area='personal', messages=False)
        made = self.ask(key, 'add_record', kind='person', name='Lou Lind')
        self.assertEqual(self.ask(key, 'get_graph_record', id=made['id'])['side'], 'personal')
        self.assertTrue(self.named(key, 'add_record', {'kind': 'org', 'name': 'North'})[0])
        error, said = self.named(key, 'add_record', {'kind': 'person', 'name': 'Lou Lind', 'org': 'North'})
        self.assertTrue(error, said)  # where someone works is Work: nor through a person
        error, said = self.named(key, 'add_record', {'kind': 'person', 'name': 'Ann', 'email': ANN.split(':', 1)[1]})
        self.assertTrue(error, said)  # a Work record it can't see: refused, without its id
        self.assertNotIn(ANN, said)

    def test_someone_deleted_for_good_stays_deleted(self):
        with self.db() as db:
            forgotten_people.remember(db, ['email:gone@north.example'], a.now())
        error, said = self.named(self.key(messages=False), 'add_record', {'kind': 'person', 'name': 'Gone', 'email': 'gone@north.example'})
        self.assertTrue(error, said)
        self.assertIn('deleted this person for good', said)
        with self.db() as db:
            self.assertTrue(forgotten_people.check(db)('email:gone@north.example'))
