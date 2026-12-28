"""The LinkedIn welcome's way in and its card (docs/help/linkedin.md, docs/ai-connections.md): the connected AIs' tool
start_linkedin_welcome, behind the linkedin_welcome flag, refused but from the connection the owner picked while the
sequence runs as approved, once per profile, at most PEOPLE_PER_DAY a day, a count of its own; the owner's own card actions (save,
approve exactly what was seen, pause, resume, stop), each a standing grant in grant_history with the texts' hash; a
sent step as a line on the person's page; a restore pauses it. Fake data only: nothing reaches LinkedIn."""
import json
from unittest.mock import patch

from machine import ai_access
from machine import grant_history
from machine.people import linkedin_welcome as lw
from machine.owner_error import OwnerError
from test_ai_access import Base

TEXTS = {'invite': 'Hi {first_name}, saw you started a trial.', 'dm1': 'Thanks for connecting, {first_name}.', 'dm2': 'All good so far?'}
URL = 'https://www.linkedin.com/in/sam-rivera-123/'


class Card(Base):
    def setUp(self):
        super().setUp()
        self.app.config['linkedin_welcome'] = True
        self.app.config['linkedin_sequences'] = False
        self.app.config['accounts'] = [*(self.app.config.get('accounts') or []),{'id': 'li', 'service': 'linkedin'}]
        _, tokens = self.signed_in('draft')
        self.bearer = tokens['access_token']
        with self.db() as db:
            self.cid = db.execute('SELECT id FROM ai_connections').fetchone()[0]

    def start(self, bearer, name, url):
        status, _, reply = self.call(bearer, params={'name': 'start_linkedin_welcome', 'arguments': {'name': name, 'linkedin_url': url}})
        self.assertEqual(status, 200, reply)
        result = reply['result']
        return result['isError'], (json.loads(result['content'][0]['text']) if not result['isError'] else result['content'][0]['text'])

    def act(self, name, **args):
        return self.app.linkedin_welcome_action(name, args, owner_dashboard=True)

    def turn_on(self, source=None):
        view = self.act('linkedin_welcome_save', texts=TEXTS, cap=20, adds=source or self.cid)
        return self.act('linkedin_welcome_approve', revision=view['revision'])

    def grants(self):
        with self.db() as db:
            return [tuple(r) for r in db.execute("SELECT setting,now,grantor FROM grant_history WHERE target_id='linkedin_welcome' ORDER BY id")]

    def test_the_tool_is_there_only_with_the_flag(self):
        self.assertIn('start_linkedin_welcome', ai_access.flags_on(self.app.config))
        config = {**self.app.config, 'linkedin_welcome': False}
        self.assertNotIn('start_linkedin_welcome', ai_access.flags_on(config))
        names = [t['name'] for t in ai_access.tool_list(flags=ai_access.flags_on(config))]
        self.assertNotIn('start_linkedin_welcome', names)
        self.assertEqual(ai_access.TOOLS['start_linkedin_welcome'][0], 'draft')

    def test_refused_until_the_owner_turns_it_on_for_this_connection(self):
        error, said = self.start(self.bearer, 'Sam Rivera', URL)
        self.assertTrue(error)
        self.assertIn('did not pick this connection', said)
        self.act('linkedin_welcome_save', texts=TEXTS, cap=20, adds=self.cid)
        error, said = self.start(self.bearer, 'Sam Rivera', URL)
        self.assertIn('not on', said)
        with self.db() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM linkedin_welcome_people').fetchone()[0], 0)

    def test_a_read_only_connection_is_refused(self):
        _, tokens = self.signed_in('read')
        self.turn_on()
        error, said = self.start(tokens['access_token'], 'Sam Rivera', URL)
        self.assertTrue(error)
        self.assertIn('can only read', said)

    def test_it_starts_once_per_profile(self):
        self.turn_on()
        error, out = self.start(self.bearer, 'Sam Rivera', URL)
        self.assertFalse(error, out)
        self.assertTrue(out['started'])
        error, out = self.start(self.bearer, 'Sam  Rivera', URL.replace('sam-rivera', 'Sam-Rivera'))
        self.assertFalse(out['started'])
        error, said = self.start(self.bearer, 'Sam Rivera', 'https://example.com/sam')
        self.assertTrue(error)
        self.assertIn('linkedin.com/in/', said)
        with self.db() as db:
            rows = db.execute('SELECT slug,name,source,step,state FROM linkedin_welcome_people').fetchall()
        self.assertEqual([tuple(r) for r in rows], [('sam-rivera-123', 'Sam Rivera', self.cid, 'invite', 'waiting')])
        self.assertEqual([r['outcome'] for r in self.activity() if r['tool'] == 'start_linkedin_welcome'], ['ok', 'again', 'error'])

    def test_a_day_holds_at_most_people_per_day_and_says_when_it_works_again(self):
        self.turn_on()
        self.assertEqual(ai_access.PEOPLE_PER_DAY, 500)
        with self.db() as db, patch.object(ai_access, 'PEOPLE_PER_DAY', 30):
            for n in range(29):  # more than the to-dos a day, which don't count here
                ai_access.log(db, self.cid, ai_access.PEOPLE_TOOLS[n % 2], 'ok', f'Started for person {n}')
            self.assertIsNone(ai_access.people_free_at(db, self.cid))
        with patch.object(ai_access, 'PEOPLE_PER_DAY', 29):
            error, said = self.start(self.bearer, 'Sam Rivera', URL)
            self.assertTrue(error)
            self.assertRegex(said, r'added 29 people .* Adding works again from \d{4}-\d\d-\d\dT\d\d:\d\d')
        self.assertFalse(self.start(self.bearer, 'Sam Rivera', URL)[0])
        with patch.object(ai_access, 'PEOPLE_PER_DAY', 31):  # 30 so far: asking again for someone in it takes no place
            for _ in range(3):
                self.assertFalse(self.start(self.bearer, 'Sam Rivera', URL)[0])
            self.assertTrue(self.start(self.bearer, 'Kim Lee', URL.replace('sam-rivera', 'kim-lee'))[1]['started'])
            self.assertIn('Adding works again from', self.start(self.bearer, 'Robin Field', URL.replace('sam-rivera', 'robin-field'))[1])

    def test_approve_is_for_what_the_owner_saw_and_each_change_is_a_grant(self):
        view = self.act('linkedin_welcome_save', texts=TEXTS, cap=20, adds=self.cid)
        self.assertEqual((view['state'], view['approved'], view['connections']), ('off', False, [{'id': self.cid, 'name': 'Claude'}]))
        with self.assertRaises(OwnerError):
            self.act('linkedin_welcome_approve', revision=view['revision'] - 1)
        view = self.act('linkedin_welcome_approve', revision=view['revision'])
        self.assertEqual((view['state'], view['approved']), ('on', True))
        with self.db() as db:
            approved = lw.approved_hash(lw.settings(db))
        self.assertEqual(self.grants()[-2:], [('linkedin_welcome', 'on', 'owner'), ('linkedin_welcome_texts', approved, 'owner')])
        view = self.act('linkedin_welcome_save', texts={**TEXTS, 'dm2': 'Anything I can help with?'}, cap=20, adds=self.cid)
        self.assertEqual((view['state'], view['approved']), ('paused', False))
        self.assertIn(('linkedin_welcome', 'off', 'owner'), self.grants())
        view = self.act('linkedin_welcome_state', do='resume')
        self.assertEqual(view['state'], 'paused')  # a change needs Approve, not Resume

    def test_another_tools_placeholder_is_refused(self):
        view = self.act('linkedin_welcome_save', texts={**TEXTS, 'invite': 'Hi _FN_! Any questions?'}, cap=20, adds=self.cid)
        with self.assertRaises(OwnerError) as said:
            self.act('linkedin_welcome_approve', revision=view['revision'])
        self.assertIn('{first_name}', str(said.exception))

    def test_this_card_takes_no_personal_line(self):
        view = self.act('linkedin_welcome_save', texts={**TEXTS, 'dm1': 'Hi. {personal_line}'}, cap=20, adds=self.cid)
        with self.assertRaises(OwnerError) as said:
            self.act('linkedin_welcome_approve', revision=view['revision'])
        self.assertIn('Use only {first_name}', str(said.exception))

    def test_pause_resume_and_stop(self):
        self.turn_on()
        self.start(self.bearer, 'Sam Rivera', URL)
        self.assertEqual(self.act('linkedin_welcome_state', do='pause')['state'], 'paused')
        self.assertEqual(self.act('linkedin_welcome_state', do='resume')['state'], 'on')
        view = self.act('linkedin_welcome_state', do='stop')
        self.assertEqual(view['state'], 'off')
        self.assertEqual([(p['state'], p['why']) for p in view['people']], [('stopped', 'Sequence stopped')])

    def test_only_the_owner_on_the_dashboard_and_only_with_the_flag(self):
        with self.assertRaises(OwnerError):
            self.app.linkedin_welcome_action('linkedin_welcome_view', {}, owner_dashboard=False)
        with self.assertRaises(OwnerError):
            self.act('linkedin_welcome_save', texts=TEXTS, cap=20, adds='not-a-connection')
        with self.assertRaises(OwnerError):
            self.act('linkedin_welcome_save', texts=TEXTS, cap=True, adds=self.cid)
        self.app.config['linkedin_welcome'] = False
        with self.assertRaises(OwnerError):
            self.act('linkedin_welcome_view')

    def test_every_restore_takes_the_approval_back_and_stops_who_was_waiting(self):
        from machine.backup import core as backup
        import tempfile
        from pathlib import Path
        self.turn_on()
        with self.db() as db:
            lw.add(db, 'Sam Rivera', 'sam-rivera-123', self.cid)
        with tempfile.TemporaryDirectory() as tmp:  # the real restore step, with no journal (the strictest case)
            config = Path(tmp) / 'config.json'
            config.write_text(json.dumps({'database': str(self.store.path)}))
            backup.apply_journal(self.store, config, {}, Path(tmp) / 'workspace')
        with self.db() as db:
            view, person = lw.view(db), db.execute('SELECT state,why FROM linkedin_welcome_people').fetchone()
            self.assertFalse(lw.resume(db))  # never Resume: what changed after the snapshot isn't known
            self.assertEqual((lw.settings(db)['state'], lw.settings(db)['approved']), ('paused', None))
        self.assertIn('Restored from a backup', view['why'])
        self.assertEqual(tuple(person), ('stopped', 'restored'))
        self.assertIn(('linkedin_welcome', 'off', 'system'), self.grants())
        self.turn_on()  # Approve and turn on again
        with self.db() as db:
            self.assertEqual(lw.settings(db)['state'], 'on')

    def test_the_card_connection_survives_the_dashboard_source_arg(self):
        # the handler sets args.source = 'dashboard' on every dashboard action: the picked connection travels as adds
        view = self.act('linkedin_welcome_save', texts=TEXTS, cap=20, adds=self.cid, source='dashboard')
        self.assertEqual(view['source'], self.cid)

    def test_the_key_hint_needs_an_active_read_and_edit_key(self):
        with self.db() as db:
            ai_access.new_key(db, 'Lookup', 'read', 'both', '30d')
        view = self.act('linkedin_welcome_view')
        self.assertFalse(view['has_key'])
        self.assertEqual(view['connections'], [{'id': self.cid, 'name': 'Claude'}])
        with self.db() as db:
            key_id = ai_access.new_key(db, 'Signup workflow', 'draft', 'both', '30d')['id']
        view = self.act('linkedin_welcome_view')
        self.assertTrue(view['has_key'])
        self.assertIn({'id': key_id, 'name': 'Signup workflow'}, view['connections'])
        with self.db() as db:
            db.execute('UPDATE ai_connections SET expires_at=created_at WHERE id=?', (key_id,))
        self.assertFalse(self.act('linkedin_welcome_view')['has_key'])

    def test_approve_pins_the_linkedin_account_and_needs_one(self):
        self.turn_on()
        with self.db() as db:
            self.assertEqual(lw.settings(db)['account'], 'li')
        self.app.config['accounts'] = []
        view = self.act('linkedin_welcome_save', texts={**TEXTS, 'dm2': 'Anything I can help with?'}, cap=20, adds=self.cid)
        with self.assertRaises(OwnerError):
            self.act('linkedin_welcome_approve', revision=view['revision'])

    def test_a_sent_step_is_a_line_on_their_page_when_the_graph_knows_them(self):
        with self.db() as db:
            db.execute('CREATE TABLE IF NOT EXISTS graph_identifiers(identifier TEXT,node_id TEXT)')
            db.execute('CREATE TABLE IF NOT EXISTS person_facts(identifier TEXT,field TEXT,value TEXT,rank INTEGER,source TEXT,seen_at TEXT)')
            db.execute("INSERT INTO graph_identifiers VALUES('sam@client.example','person:sam')")
            db.execute("INSERT INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES('sam@client.example','linkedin_url',?,1,'linkedin','2026-12-01')", (URL,))
            from machine.people import crm
            crm.ensure(db)
            lw.add(db, 'Sam Rivera', 'sam-rivera-123', self.cid)
            lw.add(db, 'Kim Lee', 'kim-lee', self.cid)
            ids = dict(db.execute('SELECT slug,id FROM linkedin_welcome_people').fetchall())
            import linkedin_sequences
            linkedin_sequences._log(db, ids['sam-rivera-123'], 'invite', 'sent', '2026-12-08T10:00:00+00:00', kind='invite')
            linkedin_sequences._log(db, ids['sam-rivera-123'], 'dm1', 'failed', '2026-12-08T11:00:00+00:00', kind='message')
            linkedin_sequences._log(db, ids['kim-lee'], 'invite', 'sent', '2026-12-08T10:00:00+00:00', kind='invite')
            lines = [(r[0], r[1], json.loads(r[2])) for r in db.execute('SELECT node_id,field,new FROM record_changes')]
        self.assertEqual(lines, [('person:sam', 'linkedin_welcome', {'step': 'invite'})])

    def test_the_grant_reader_owns_its_target(self):
        self.assertEqual(grant_history.SOURCES['linkedin_sequences'][1], (('machine', 'linkedin_welcome'), ('linkedin_sequence', None)))
        self.assertEqual(grant_history.TABLES['linkedin_sequences'], 'linkedin_sequences')
