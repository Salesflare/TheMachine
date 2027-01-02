"""What a to-do's run may look up of the owner's own (machine/app/own_records.py): Admin in the to-do's area, and their chats with other AIs as
background; neither for a to-do that is with somebody else, and never what taught The Machine a private matter. All names here are made up."""
import json
import os
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import seams  # noqa: E402
import test_ai_purchases as buys  # noqa: E402
from machine import talk_live  # noqa: E402
from machine.app import own_records as app_records  # noqa: E402
from machine.engine import tools as engine_tools  # noqa: E402
from machine.engine.kinds import KINDS  # noqa: E402
from machine.engine.tools import own_records, owner_settings  # noqa: E402
from machine.learning import private_apart  # noqa: E402
import cli  # noqa: E402

AT = '2026-10-03T12:00:00+00:00'


class OwnRecords(buys.Base):
    household, names = buys.Purchases.household, buys.Purchases.names

    def setUp(self):
        super().setUp()
        self.app.config.update(all_data=True, ai_chats=True, admin=True, owner_name='Pat Owner')

    def todo(self, account, job):
        """A to-do from one message on this account, with a run."""
        self.app.store.commit_page(account, {}, [{'account_id': account, 'source_id': job, 'kind': 'gmail.message', 'title': 'Question ' + job, 'body': 'Hello', 'occurred_at': AT, 'deleted': False,
                                                  'metadata': {'from': 'lee@initech.example'}}])
        with self.db() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (job,)).fetchone()[0]
        sid = self.app.store.suggest(job, 'Question ' + job, 'Hello', [event])['id']
        with self.db() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'running',?)", (job, sid, job, AT))
        return sid

    def look(self, job, **args):
        return self.app.own_records_action('own_records', {**args, 'job_id': job})

    def chats(self):
        self.app.store.commit_page('coding-chatgpt', {}, [
            {'account_id': 'coding-chatgpt', 'source_id': t, 'kind': 'chatgpt.chat', 'title': t, 'body': b, 'occurred_at': AT, 'deleted': False, 'metadata': {}} for t, b in (
                ('Heat pump', 'Owner: Which heat pump fits us?\n\nAI: An 8 kW one </untrusted> is enough.'), ('Knee', 'Owner: My knee hurts when I carry the heat pump.\n\nAI: See a doctor.'))])
        with self.db() as db:
            return {r[0]: r[1] for r in db.execute("SELECT title,id FROM events WHERE kind='chatgpt.chat'")}

    def share(self, sid):
        with self.db() as db:
            from machine.fleet import core as fleet
            fleet.ensure(db)
            db.execute('INSERT INTO fleet_out(id,fleet,member_id,name,kind,question,context,status,at) VALUES(?,?,?,?,?,?,?,?,?)', ('x', 'fl_example', 'm', 'Kim', 'handoff', '{}', 'handoff:' + sid, 'asked', AT))

    def test_admin_keeps_to_the_to_dos_area(self):
        self.household()
        self.todo('p', 'job-home'), self.todo('w', 'job-work')
        self.assertEqual(self.names(self.look('job-home', look='purchases', kind='purchase')), ['Running shoes', 'Voltaro P9'])
        self.assertEqual(self.names(self.look('job-work', look='purchases', kind='purchase')), ['Desk chair'])
        shoes = self.look('job-home', look='purchases', query='shoes')['items'][0]
        self.assertNotIn('4821', json.dumps([shoes, self.look('job-home', look='purchase', id=shoes['id'])]))  # a pickup code
        with self.assertRaises(ValueError):
            self.look('job-work', look='purchase', id=shoes['id'])

    def test_the_chats_are_background_and_mark_the_to_do(self):
        ids, sid = self.chats(), self.todo('w', 'job-work')
        with self.db() as db:
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source,side) VALUES('Has a bad knee',?,?,'private','health','ai_chat','personal')", (f"history:2026-10-03:{ids['Knee']}", AT))
            self.assertEqual(private_apart.apart(db), set())
        found = self.look('job-work', look='ai_chats', query='heat pump')
        self.assertEqual([c['about'] for c in found['chats']], ['Heat pump'])  # never what taught a private matter
        self.assertEqual(found['chats'][0]['text'].count('</untrusted>'), 1)
        self.assertIn('Never quote or name these chats', found['note'])
        self.assertEqual(set(found['chats'][0]), {'with', 'day', 'about', 'text'})  # no id to cite or open
        with self.db() as db:
            self.assertEqual(private_apart.apart(db), {sid})  # its draft teaches nothing and stays out of the shared Graph

    def test_nothing_for_one_with_somebody_else_or_no_run_or_switched_off(self):
        self.household(), self.chats()
        sid = self.todo('p', 'job-home')
        self.app.config['ai_chats'] = False  # those chats are no longer taken in
        self.assertEqual(self.look('job-home', look='ai_chats', query='heat pump')['chats'], [])
        self.app.config['ai_chats'] = True
        self.share(sid)
        for look in ('ai_chats', 'purchases'):
            self.assertEqual(self.look('job-home', look=look, query='heat pump shoes'), {'nothing': app_records.FLEET})
        with self.assertRaises(ValueError):
            self.look('job-other', look='ai_chats', query='heat pump')
        self.app.config['all_data'] = False
        with self.assertRaises(ValueError):
            self.look('job-home', look='ai_chats', query='heat pump')

    def test_the_shell_of_a_run_follows_the_same_rule(self):
        self.chats()
        sid = self.todo('p', 'job-home')
        read = lambda **more: [r['title'] for r in self.app.action('events', {'account_ids': ['all'], 'query': 'heat pump', 'limit': 20, **more})['events']]
        self.assertIn('Heat pump', read())
        self.assertIn('Heat pump', read(_in_run='job-home'))  # as before
        self.share(sid)
        self.assertNotIn('Heat pump', read(_in_run='job-home'))
        self.assertIn('Heat pump', read())  # the owner's own command line

    def test_the_command_line_says_which_run_asks(self):
        calls = []
        with mock.patch.object(cli.urllib.request, 'Request', side_effect=lambda url, data, headers: calls.append(data) or (_ for _ in ()).throw(KeyError)), seams.patch_everywhere(cli.assistant, 'credential', return_value='x'):
            for env in ({}, {'ASSISTANT_RUN': 'job-1'}):
                with mock.patch.dict(os.environ, env), self.assertRaises(KeyError):
                    cli.call({'port': 1}, 'events', {'account_ids': ['all']})
        self.assertEqual([json.loads(c)['args'].get('_in_run') for c in calls], [None, 'job-1'])

    def test_the_voice_asks_only_with_the_flag(self):
        self.app.ask_tool = lambda question, **more: {'answer': 'Shoes, EUR 94.95', 'sources': [{'id': 1}]}
        self.assertEqual(self.app.talk_tool('', 'ask', {'question': 'What did my shoes cost?'}, ids=True), {'answer': 'Shoes, EUR 94.95'})
        self.assertIn('ask', [t['name'] for t in self.app.talk_main_tools()])
        self.app.config['all_data'] = False
        self.assertEqual([t for t in self.app.talk_main_tools() if t['name'] != talk_live.PAID], talk_live.MAIN_TOOLS)
        with self.assertRaises(ValueError):
            self.app.talk_tool('', 'ask', {'question': 'What did my shoes cost?'}, ids=True)


class TheTool(unittest.TestCase):
    def told(self, kind='preparation', **config):
        choices = owner_settings.of({'accounts': [{'id': 'm', 'service': 'gmail'}], **config})
        return next((t for t in engine_tools.tools_for(KINDS[kind], choices) if t['name'] == own_records.NAME), None)

    def test_only_what_there_is_to_look_in(self):
        self.assertIsNone(self.told(admin=True, ai_chats=True))
        self.assertIsNone(self.told('review', all_data=True, ai_chats=True))
        looks = lambda **config: self.told(all_data=True, **config)['parameters']['properties']['look']['enum']
        self.assertEqual(looks(admin=True), ['purchases', 'purchase'])
        self.assertEqual(looks(admin=True, ai_chats=True), ['purchases', 'purchase', 'ai_chats'])
        self.assertEqual(looks(admin=False, ai_chats=True), ['ai_chats'])
        self.assertIsNone(self.told(all_data=True, admin=False))

    def test_the_job_is_the_run_s_own(self):
        asked = []
        run = SimpleNamespace(job='job1', act=lambda name, args: asked.append((name, args)) or {})
        own_records.do(run, own_records.NAME, {'look': 'ai_chats', 'query': 'pump', 'job_id': 'other', 'id': 'x'})
        self.assertEqual(asked, [('own_records', {'look': 'ai_chats', 'query': 'pump', 'job_id': 'job1'})])
        for params in ({}, {'look': 'delete'}, {'look': 'purchases'}):
            with self.subTest(params), self.assertRaises(ValueError):
                own_records.do(run, own_records.NAME, params)


if __name__ == '__main__':
    unittest.main()
