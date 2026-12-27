"""A to-do's run starts without the tool servers no to-do used lately, and gets one back when it needs it
(machine/app/tool_servers.py). Offline, made-up data and servers."""
import contextlib
import datetime as dt
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.sending import github_route
from machine.runs import preparation_state
from machine.app import tool_servers
from machine.store import tool_server_use
from tests import test_prep_reads
from timeutil import now

SERVERS = {'tidepool': {'url': 'https://mcp.tidepool.example/v1', 'transport': 'streamable-http'},
           'depot-2': {'url': 'https://tools.parcelyard.example/mcp?key=marigold'},
           'gbrain': {'command': 'gbrain', 'args': ['serve']}}


def ago(days):
    return (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()


class ToolServers(unittest.TestCase):
    suggest = test_prep_reads.ReadLess.suggest

    def setUp(self):
        test_prep_reads.ReadLess.setUp(self)
        self.file = Path(self.temp.name) / 'openclaw.json'
        self.app.config.update(openclaw_config=str(self.file), openclaw_workspace=self.temp.name)
        self.servers(SERVERS)
        ways = patch.object(github_route, 'access', return_value={'gh': None, 'mcp': None})
        self.ways = ways.start(); self.addCleanup(ways.stop)

    def servers(self, servers):
        self.file.write_text(json.dumps({'mcp': {'servers': servers}}))

    def history(self, runs=25, first=60, tool='exec', at=3):
        """Runs on record: one long ago, the rest lately, and one call of `tool` `at` days ago."""
        with self.store.connect() as db:
            for i in range(runs):
                started, name = (ago(first), 'exec') if not i else (ago(at), tool) if i == 1 else (ago(2), 'exec')
                preparation_state.start_run(db, f'{i:032x}', 'older', f'{i:032x}', started)
                preparation_state.end_run(db, f'{i:032x}', 'ok', started)
                preparation_state.insert_call(db, {'job_id': f'{i:032x}', 'call_id': 'c', 'tool': name, 'params': {}}, started)

    def start(self, sid=None, note='', status='admitted'):
        """The start of this to-do's run as the runner gets it."""
        if not sid:
            sid = self.suggest()
            self.store.decide(sid, 'accept', '', 'click-1', 'dashboard')
        if note:
            self.store.decide(sid, 'other', note, 'note-' + str(len(note)), 'dashboard')
        sent = []
        self.app.preparation_step(lambda r: sent.append(r) or {'status': status})
        self.sid = sid
        return next(r for r in sent if r['action'] == 'start')

    def test_unused_and_unnamed_is_left_out_and_the_run_is_told(self):
        self.history()
        sent = self.start()
        self.assertEqual(sent['servers_off'], ['tidepool', 'depot-2'])  # never what The Machine set up itself
        self.assertIn('Tool servers not connected in this run, because no to-do used them lately: tidepool, depot-2.', sent['message'])
        self.assertIn('tool_server=', sent['message'])
        self.assertNotIn('marigold', sent['message'])
        self.assertNotIn('gbrain', sent['message'].split('Tool servers not connected')[1])

    def test_the_machine_itself_is_never_connected_in_a_run(self):
        us = {'the-machine': {'url': 'https://elsewhere.example/mcp'}, 'mine': {'url': 'http://127.0.0.1:8787/mcp', 'headers': {'Authorization': 'Bearer x'}}}
        self.servers({**SERVERS, **us})
        sent = self.start()
        self.assertEqual(sorted(sent['servers_off']), ['mine', 'the-machine'])  # with too little history to leave out any other
        self.assertEqual(sorted(sent['servers_never']), ['mine', 'the-machine'])
        self.assertNotIn('the-machine', json.dumps({k: v for k, v in sent.items() if k not in ('servers_off', 'servers_never')}).replace('the-machine-', ''))
        with self.store.connect() as db:
            self.assertFalse(tool_server_use.off(db, sent['session_job_id']))  # nothing a run could ask back

    def test_a_month_of_calls_is_read_once_and_before_the_press(self):
        self.history()
        reads, used = [], tool_server_use.used
        with patch.object(tool_server_use, 'used', side_effect=lambda *a: reads.append(1) or used(*a)):
            self.app.servers_ready()
            self.assertEqual(len(reads), 1)
            self.assertEqual(self.start()['servers_off'], ['tidepool', 'depot-2'])
            self.assertEqual(len(reads), 1)

    def test_used_in_the_last_30_days_is_kept(self):
        for tool, at, kept in (('tidepool__find', 29, True), ('Depot-2__track', 3, True), ('tidepool__find', 31, False)):
            with self.subTest(tool=tool, at=at):
                self.setUp()
                self.history(tool=tool, at=at)
                name = 'tidepool' if 'tide' in tool else 'depot-2'
                self.assertEqual(name not in self.start()['servers_off'], kept)

    def test_what_was_used_is_read_from_the_index_never_from_what_the_calls_carried(self):
        with self.store.connect() as db:
            asked = []
            db.set_trace_callback(asked.append)
            tool_server_use.used(db, list(SERVERS), '2026-01-01')
            db.set_trace_callback(None)
            plans = [r[3] for sql in asked if 'preparation_calls' in sql for r in db.execute('EXPLAIN QUERY PLAN ' + sql)]
        self.assertTrue(plans)
        for step in plans:
            if ' c ' in step + ' ':
                self.assertIn('COVERING INDEX', step)

    def test_a_table_with_calls_gets_the_index_beside_the_running_service_with_the_same_answer(self):
        self.history()
        made = lambda: [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE name='preparation_calls_tool'")]
        with self.store.connect() as db:
            self.assertTrue(made(), 'an empty table has it from the start')
            with_it = tool_server_use.used(db, list(SERVERS), ago(30))
            db.execute('DROP INDEX preparation_calls_tool')
        with self.store.connect() as db:
            preparation_state.initialize(db)
            self.assertFalse(made(), 'never while the service starts: 10 s with hundreds of MB of calls')
            self.assertEqual(tool_server_use.used(db, list(SERVERS), ago(30)), with_it)
        asked = []

        @contextlib.contextmanager
        def connect():
            with self.store.connect() as db:
                db.set_trace_callback(lambda sql: asked.append((sql.split('(')[0], db.in_transaction)))
                yield db
                db.set_trace_callback(None)
        preparation_state.calls_index(connect)
        self.assertEqual([(sql, writing) for sql, writing in asked if 'count' in sql], [('SELECT count', False)], 'read first, with no write held')
        self.assertTrue(asked[-1][0].startswith('CREATE INDEX'))
        with self.store.connect() as db:
            self.assertTrue(made())
            self.assertEqual(tool_server_use.used(db, list(SERVERS), ago(30)), with_it)
        asked.clear()
        preparation_state.calls_index(connect)
        self.assertEqual(len(asked), 1, 'once')

    def test_too_little_history_leaves_nothing_out(self):
        for name, history in (('none', None), ('few runs', {'runs': 10}), ('only lately', {'first': 20})):
            with self.subTest(name):
                self.setUp()
                if history:
                    self.history(**history)
                sent = self.start()
                self.assertNotIn('servers_off', sent)
                self.assertNotIn('Tool servers', sent['message'])

    def test_a_server_added_later_has_no_history_of_its_own(self):
        self.history()
        self.servers({'tidepool': SERVERS['tidepool']})
        self.assertEqual(self.start()['servers_off'], ['tidepool'])
        self.servers(SERVERS)
        with self.store.connect() as db:
            self.assertNotEqual(tool_server_use.first_seen(db, SERVERS)['depot-2'], '')
            preparation_state.end_run(db, db.execute('SELECT job_id FROM preparations').fetchone()[0], 'ok', now())
        self.assertEqual(self.start(self.sid, 'Shorter')['servers_off'], ['tidepool'])

    def test_named_is_kept(self):
        with self.subTest('the owner on the to-do, by its service'):
            self.history()
            sid = self.suggest()
            self.assertEqual(self.start(sid, 'Look it up in Parcelyard first')['servers_off'], ['tidepool'])
        with self.subTest('the to-do'):
            self.setUp(); self.history()
            sid = self.app.action('suggest', {'dedupe_key': 'x', 'title': 'Update the Tidepool board', 'body': 'b', 'event_ids': [2]})['id']
            self.store.decide(sid, 'accept', '', 'click-2', 'dashboard')
            self.assertEqual(self.start(sid)['servers_off'], ['depot-2'])
        with self.subTest('a skill in the run'):
            self.setUp(); self.history()
            skill = {'name': 'Quotes', 'slug': 'quotes', 'body': 'Read the price in tidepool.', 'path': '/x/SKILL.md', 'why': 'its name'}
            with patch.object(type(self.app), 'prep_skills', return_value=([skill], [])):
                self.assertEqual(self.start()['servers_off'], ['depot-2'])

    def test_who_the_owner_is_and_what_the_mail_says_name_nothing(self):
        self.history()
        self.store.commit_page('work-mail', {}, [test_prep_reads.mail('m1', 'Tidepool quote', 'Tobias Brandt <tobias@parcelyard.example>', 'th-41', 'Tobias, Tidepool and Parcelyard')])
        (Path(self.temp.name) / 'USER.md').write_text('Robin runs Tidepool, with Parcelyard.')
        other = {'name': 'Tidepool boards', 'slug': 't', 'description': 'Reads tidepool', 'body': 'tidepool', 'path': '/x/t/SKILL.md', 'why': ''}
        with patch.object(type(self.app), 'prep_skills', return_value=([], [other])):
            sent = self.start()
        self.assertIn('Tidepool boards', sent['message'])  # in the index of the other skills, which every run gets
        self.assertEqual(sent['servers_off'], ['tidepool', 'depot-2'])

    def test_kept_too_when_switched_off_for_a_confirmed_step_and_for_github(self):
        self.history()
        self.app.config[tool_servers.CONFIG] = False
        self.assertNotIn('servers_off', self.start())
        self.setUp(); self.history()
        self.ways.return_value = {'gh': None, 'mcp': 'depot-2'}
        self.assertEqual(self.start()['servers_off'], ['tidepool'])
        with self.store.connect() as db:
            self.assertEqual(self.app._servers_unused(db, {'suggestion_id': self.sid, 'finish': {'kind': 'finish'}}, None, SERVERS, {}), [])

    def test_a_run_gets_one_back_by_itself_and_the_to_do_keeps_it(self):
        self.history()
        first = self.start()
        block = {'suggestion_id': self.sid, 'job_id': first['job_id'], 'reason': 'The board is there.'}
        with self.assertRaisesRegex(ValueError, 'one of depot-2, tidepool'):
            self.app.action('preparation_blocked', {**block, 'tool_server': 'gbrain'})
        with self.assertRaisesRegex(ValueError, 'by itself'):
            self.app.action('preparation_blocked', {**block, 'tool_server': 'tidepool', 'questions': [{'question': 'Which?'}]})
        self.assertEqual(self.app.action('preparation_blocked', {**block, 'tool_server': 'tidepool'})['status'], 'resumed')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM preparations').fetchone()[0], 'queued')  # nothing waits for the owner
            preparation_state.end_run(db, first['job_id'], 'ok', now())
        again = self.start(self.sid)
        self.assertEqual(again['servers_off'], ['depot-2'])
        self.assertEqual(again['session_job_id'], first['session_job_id'])
        self.assertIn('The tool server tidepool is connected now', again['message'])
        with self.assertRaisesRegex(ValueError, 'one of depot-2'):  # once: no loop
            self.app.action('preparation_blocked', {**block, 'job_id': again['job_id'], 'tool_server': 'tidepool'})

    def test_every_server_is_put_back_in_a_session_that_ran_without(self):
        self.history()
        first = self.start()
        with self.store.connect() as db:
            preparation_state.end_run(db, first['job_id'], 'ok', now())
        self.app.config[tool_servers.CONFIG] = False
        self.assertEqual(self.start(self.sid, 'Shorter')['servers_off'], [])

    def test_words_never_come_from_what_holds_keys(self):
        found = tool_servers.words('depot-2', {**SERVERS['depot-2'], 'headers': {'x': 'lavender'}, 'env': {'K': 'thistle'},
                                               'command': '/usr/bin/npx', 'args': ['-y', '@corncrake/mcp-server', '--token=teasel', 'KEY=sorrel']})
        self.assertEqual(found, {'depot', 'parcelyard', 'corncrake'})


if __name__ == '__main__':
    unittest.main()
