"""The connected-AI ledger (machine/ai_access.py, docs/ai-connections.md#the-ledger): one content-free line per call, kept for
good, naming the grant in force; Activity's detail keeps its 90 days on the nightly timer and goes with Remove, the
ledger stays. Also who wrote what (B8): a to-do an AI added keeps its connection id, a Graph change names it as author.
A temporary store with made-up data, no model call, no send."""
import datetime as dt
import json
import unittest

from pinned import pinned
import test_ai_access as t

from machine import ai_access
import retention
from machine import work_removal

NOW = dt.datetime(2026, 11, 2, 9, 0, tzinfo=dt.timezone.utc)
COLUMNS = ['id', 'at', 'connection_id', 'tool', 'outcome', 'grant_id', 'grant_version', 'activity_id']
TODO = 'Ask Quinn Marlowe about the Larkspur invoice'


class Ledger(t.Base):
    def ledger(self):
        with self.db() as db:
            return [dict(r) for r in db.execute('SELECT * FROM ai_ledger ORDER BY id')]

    def cid(self):
        with self.db() as db:
            return db.execute('SELECT id FROM ai_connections').fetchone()[0]

    def grant(self, grant_id):
        with self.db() as db:
            return dict(db.execute('SELECT target_kind,target_id,setting,version,now FROM grant_history WHERE id=?', (grant_id,)).fetchone())

    def test_each_call_leaves_a_line_with_its_grant_and_no_content(self):
        _, tokens = self.signed_in('draft', area='work')
        error, made = self.tool(tokens['access_token'], 'create_todo', text=TODO)
        self.assertFalse(error, made)
        self.tool(tokens['access_token'], 'get_todo', id=made['id'])
        self.tool(tokens['access_token'], 'search_messages', query='Larkspur')  # Messages is off: refused
        lines, cid = self.ledger(), self.cid()
        self.assertEqual(list(lines[0]), COLUMNS)
        self.assertEqual([(x['connection_id'], x['tool'], x['outcome']) for x in lines],
                         [(cid, 'connect', 'ok'), (cid, 'create_todo', 'ok'), (cid, 'get_todo', 'ok'), (cid, 'search_messages', 'refused')])
        self.assertEqual({(x['grant_id'], x['grant_version']) for x in lines}, {(lines[0]['grant_id'], 1)})
        self.assertEqual(self.grant(lines[0]['grant_id']), {'target_kind': 'ai_connection', 'target_id': cid, 'setting': 'level', 'version': 1, 'now': 'draft'})
        with self.db() as db:  # each points at its Activity line while that lasts
            self.assertEqual([x['activity_id'] for x in lines], [r[0] for r in db.execute('SELECT id FROM ai_activity ORDER BY id')])
        text = json.dumps(lines)
        for needle in ('Quinn', 'Marlowe', 'Larkspur', made['id'], 'Claude', 'client.example', '@', tokens['access_token'], tokens['refresh_token']):
            self.assertNotIn(needle, text)

    def test_a_change_of_access_is_named_by_the_lines_after_it(self):
        _, tokens = self.signed_in('read', area='work')
        cid = self.cid()
        error, _ = self.tool(tokens['access_token'], 'create_todo', text=TODO)
        self.assertTrue(error)  # Read only: refused, under access read
        self.app.ai_dashboard_action('ai_change', {'id': cid, 'level': 'draft'}, True)
        self.assertFalse(self.tool(tokens['access_token'], 'create_todo', text=TODO)[0])
        self.app.ai_dashboard_action('ai_off', {'id': cid}, True)
        said = [(x['tool'], x['outcome'], self.grant(x['grant_id'])['version'], self.grant(x['grant_id'])['now']) for x in self.ledger()]
        self.assertEqual(said, [('connect', 'ok', 1, 'read'), ('create_todo', 'refused', 1, 'read'), ('settings', 'ok', 2, 'draft'),
                                ('create_todo', 'ok', 2, 'draft'), ('settings', 'ok', 3, 'off')])

    def test_removing_the_connection_takes_the_detail_and_keeps_the_lines(self):
        _, tokens = self.signed_in('draft', area='work')
        self.tool(tokens['access_token'], 'create_todo', text=TODO)
        cid, before = self.cid(), self.ledger()
        self.app.ai_dashboard_action('ai_remove', {'id': cid}, True)
        with self.db() as db:
            for table in ('ai_activity', 'ai_writes', 'ai_connections'):
                self.assertEqual(db.execute(f'SELECT count(*) FROM {table}').fetchone()[0], 0, table)
        after = self.ledger()
        self.assertEqual(after, [{**x, 'activity_id': None} for x in before])
        self.assertNotIn('Larkspur', json.dumps(after))

    def test_work_fleet_removal_takes_the_work_todo_and_leaves_the_lines(self):
        _, tokens = self.signed_in('draft', area='work')
        _, made = self.tool(tokens['access_token'], 'create_todo', text=TODO)
        before = self.ledger()
        work_removal.purge({**self.app.config, 'database': str(self.store.path)}, ['w'], self.store)
        with self.db() as db:
            self.assertIsNone(db.execute('SELECT id FROM suggestions WHERE id=?', (made['id'],)).fetchone())
        self.assertEqual(self.ledger(), before)  # ids and codes only: nothing of the company to take

    def test_a_database_from_before_gets_lines_for_the_activity_it_still_has(self):
        _, tokens = self.signed_in('draft', area='work')
        self.tool(tokens['access_token'], 'create_todo', text=TODO)
        with self.db() as db:
            ai_access.log(db, self.cid(), 'Quinn Marlowe said hi', 'Larkspur')
            db.execute('DROP TABLE ai_ledger')  # as before this change
            ai_access.ensure(db)
            ai_access.ensure(db)  # once only
            activity = [r[0] for r in db.execute('SELECT id FROM ai_activity ORDER BY id')]
        lines = self.ledger()
        self.assertEqual([(x['tool'], x['outcome'], x['grant_id'], x['activity_id']) for x in lines],
                         [('connect', 'ok', None, activity[0]), ('create_todo', 'ok', None, activity[1]), ('other', 'other', None, activity[2])])

    def test_an_unknown_tool_or_outcome_is_stored_as_other(self):
        _, tokens = self.signed_in('read')
        with self.db() as db:
            ai_access.log(db, self.cid(), 'Quinn Marlowe said hi', 'Larkspur', 'detail')
        self.assertEqual((self.ledger()[-1]['tool'], self.ledger()[-1]['outcome']), ('other', 'other'))

    def test_off_in_config_adds_no_lines_and_keeps_the_old_ones(self):
        _, tokens = self.signed_in('read')
        kept = self.ledger()
        self.store.config = {'ai_ledger': False}
        self.addCleanup(setattr, self.store, 'config', {})
        self.tool(tokens['access_token'], 'list_todos')
        self.assertEqual(self.ledger(), kept)
        self.assertEqual(len(self.activity()), 2)  # Activity itself goes on as before

    def test_the_detail_goes_on_the_nightly_timer_and_the_lines_stay(self):
        with pinned(NOW) as pin:
            _, tokens = self.signed_in('draft', area='work')
            self.tool(tokens['access_token'], 'create_todo', text=TODO)
            before = self.ledger()
            pin.move(days=89)
            report = retention.run(self.store.connect, str(self.store.path), rotate=False)
            self.assertEqual((report['ai_activity'], len(self.activity())), (0, 2))
            pin.move(days=2)  # day 91: past ai_access.KEEP_DAYS, with no new AI registering
            report = retention.run(self.store.connect, str(self.store.path), rotate=False)
        self.assertEqual((report['ai_activity'], self.activity()), (2, []))
        self.assertEqual(self.ledger(), [{**x, 'activity_id': None} for x in before])


class Authors(t.Base):
    """B8: what an AI added or changed names its connection by id, which outlives its name and the 90 days of Undo."""

    def setUp(self):
        super().setUp()
        with self.db() as db:
            t.a.crm.ensure(db)
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                       (t.WORK_PERSON, 'person', 'Sam Client', 1.0, t.a.now(), 3, json.dumps({'side': 'work', 'identifiers': [t.WORK_PERSON]})))
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                       (t.ORG, 'org', 'Client', 1.0, t.a.now(), 3, json.dumps({'domain': 'client.example'})))
            self.budget = t.a.crm_fields.save_field(db, {'kind': 'person', 'name': 'Budget', 'type': 'number'})['id']
            t.a.graph.person_edit(db, t.WORK_PERSON, {'location': 'Ghent'}, '2026-10-01T00:00:00+00:00')  # the owner's own, before
            t.a.graph.org_edit(db, t.ORG, {'industry': 'Retail'}, '2026-10-01T00:00:00+00:00')
            t.a.crm_fields.set_value(db, t.WORK_PERSON, self.budget, '500', '2026-10-01T00:00:00+00:00')
            t.a.person_summary.save(db, t.WORK_PERSON, [{'kind': 'now', 'text': 'Waiting on the contract', 'sources': ['E1']}], t.a.now(), {'w': 'work'})

    def test_a_todo_keeps_the_connection_id_next_to_its_name(self):
        _, tokens = self.signed_in('draft', area='work')
        _, made = self.tool(tokens['access_token'], 'create_todo', text=TODO)
        with self.db() as db:
            cid = db.execute('SELECT id FROM ai_connections').fetchone()[0]
            card = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (made['id'],)).fetchone()
            meta = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (json.loads(card[0])[0],)).fetchone()[0])
        self.assertEqual(meta, {'sender_display': 'Claude (connected AI)', 'ai_connection': 'Claude', 'ai_connection_id': cid})

    def test_a_graph_change_names_the_connection_as_its_author(self):
        _, tokens = self.signed_in('draft', area='work')
        with self.db() as db:
            last = db.execute('SELECT coalesce(max(id),0) FROM changes').fetchone()[0]
        for tool, args in (('update_record', {'id': t.WORK_PERSON, 'details': {'title': 'CFO'}, 'fields': {'budget': '12000'}}),
                           ('update_record', {'id': t.ORG, 'details': {'industry': 'Logistics'}}),
                           ('add_summary_line', {'id': t.WORK_PERSON, 'text': 'Wants the renewal signed by December'})):
            error, out = self.tool(tokens['access_token'], tool, **args)
            self.assertFalse(error, out)
        with self.db() as db:
            cid = db.execute('SELECT id FROM ai_connections').fetchone()[0]
            kept = {(r[0], r[1]) for r in db.execute('SELECT tbl,actor FROM changes WHERE id>?', (last,))}
        self.assertEqual(kept, {('person_edits', 'ai:' + cid), ('org_edits', 'ai:' + cid), ('crm_values', 'ai:' + cid),
                                ('person_summaries', 'ai:' + cid)})


if __name__ == '__main__':
    unittest.main()
