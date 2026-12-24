"""A to-do that turns out to need something only OpenClaw has: our run ends with its notes, and OpenClaw goes on with them at
once, in the same session. The model is a script and OpenClaw's start is caught; the app and its record are real."""
import json
import unittest
from unittest import mock

import test_engine_told_to_save
from machine.engine import runner, sessions, tools
from machine.engine.tools import commands, hand_over, owner_settings, tools_for
from machine.engine.kinds import KINDS
from machine.store import runtime_items
from test_own_loop import calls, says

NOTES = 'Read event 7: 900 euro. Made /tmp/plan.txt. Left: the picture.'


def hands_over(**params):
    return {**calls('events', 2), 'name': 'hand_over', 'arguments': json.dumps(params)}


class HandOver(test_engine_told_to_save.ToldToSave):
    for name in [n for n in dir(test_engine_told_to_save.ToldToSave) if n.startswith('test_')]:
        locals()[name] = None
    del name

    def machine(self, fake):
        app = super().machine(fake)
        there = self.folder / 'openclaw-program'
        there.write_text('#!/bin/sh\nexit 1\n')
        there.chmod(0o755)
        app.config['openclaw'] = str(there)
        return app

    def test_openclaw_goes_on_at_once_with_the_notes(self):
        app = self.todo([hands_over(needs='a picture', notes=NOTES)], [says('Never asked.')])
        row = self.over(app)
        self.assertEqual((row['status'], row['error'], row['auto_retries'], row['retries_spent'], self.ran(app)), ('queued', None, 0, 0, [('error',)]))
        self.assertEqual(len(self.fake.asked), 1)  # not told to save, not asked again
        with app.store.connect() as db:
            now = dict(db.execute('SELECT job_id,session_job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone())
        start = {'action': 'start', 'job_id': now['job_id'], 'session_job_id': now['session_job_id'], 'message': 'Do it'}
        self.assertFalse(app.own_loop().takes(start))
        shown = [{'type': 'image', 'mimeType': 'image/png', 'fileName': 'photo.png', 'content': 'bWFkZSB1cA=='}]  # a picture goes along to OpenClaw
        self.assertEqual(sessions.back(app.store.connect, {**start, 'attachments': shown}, 100_000)['attachments'], shown)
        sent = sessions.back(app.store.connect, start, 100_000)['message']
        self.assertIn(NOTES, sent)
        self.assertIn('it needs: a picture', sent)
        self.assertTrue(sent.endswith('\n\nDo it'))
        self.assertEqual(sessions.without_own(sent).strip(), 'Do it')  # no address in the notes counts as one it read
        # a long message leaves room for the notes, which go before what was said
        long = {**start, 'message': 'x' * 1500}
        self.assertIn(NOTES, sessions.back(app.store.connect, long, 1500 + 800)['message'])
        # a first try in OpenClaw that did nothing doesn't lose them; one that worked has them in its session
        with app.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('tried',?,?,'error','2999-01-01')", (self.sid, now['session_job_id']))
        self.assertIn(NOTES, sessions.back(app.store.connect, start, 100_000)['message'])
        with app.store.connect() as db:
            db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES('tried','c','read','{}','2999-01-01')")
        self.assertNotIn(NOTES, sessions.back(app.store.connect, start, 100_000)['message'])
        # with OpenClaw off there is nobody else to do it
        for off in (True, 'lean'):  # lean: it only makes our model calls
            app.config['openclaw_off'] = off
            self.assertTrue(app.own_loop().takes(start))

    def test_a_result_of_a_run_that_did_nothing_is_not_taken(self):
        """OpenClaw's model said it made what it was handed the to-do for, and had used no tool: told so, once."""
        app = self.todo([hands_over(needs='a job in its schedule', notes=NOTES)])
        self.over(app)
        with app.store.connect() as db:
            job, session = db.execute('SELECT job_id,session_job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'running','2999-01-01')", (job, self.sid, session))
            db.execute("UPDATE preparations SET status='running' WHERE suggestion_id=?", (self.sid,))
            db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,'a','assistant_signals','{}','2999-01-01')", (job,))
        save = {'suggestion_id': self.sid, 'job_id': job, 'body': 'Created and verified the job.', 'outcome': 'done'}
        with self.assertRaisesRegex(ValueError, 'used no tool for it'):
            app.action('prepare', save)
        with app.store.connect() as db:
            self.assertEqual(sessions.nothing_done(db, None), [])
            db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,'b','automations','{}','2999-01-01')", (job,))
        app.action('prepare', save)
        with app.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0], 'done')

    def test_nothing_is_done_after_it(self):
        """A call asked for in the same answer, and a command that still runs: OpenClaw starts with neither going on."""
        late = self.folder / 'late'
        run = {**calls('events', 1), 'name': 'exec', 'arguments': json.dumps({'command': f'sleep 30; touch {late}', 'background': True})}
        also = {**calls('events', 3), 'name': 'exec', 'arguments': json.dumps({'command': f'touch {late}'})}
        app = self.todo([run], [hands_over(needs='a picture', notes=NOTES), also], [says('Never asked.')])
        self.assertEqual(self.over(app)['status'], 'queued')
        self.assertEqual((commands.running(), late.exists()), ([], False))

    def test_a_command_that_does_not_end_is_for_the_owner(self):
        with mock.patch.object(commands, 'ended', return_value=False):
            app = self.todo([hands_over(needs='a picture', notes=NOTES)])
            row = self.over(app)
        self.assertEqual((row['auto_retries'], self.ran(app)), (0, [('lost',)]))
        self.assertNotEqual(row['status'], 'queued')

    def test_our_engine_switched_off_while_it_ran(self):
        """The app starts again with the flag off: it answers for that run itself, and OpenClaw is never asked about it."""
        app = self.todo([hands_over(needs='a picture', notes=NOTES)])
        self.over(app)
        ask = lambda job, action='status': sessions.left_behind(app.store.connect, {'action': action, 'job_id': job})  # noqa: E731
        with app.store.connect() as db:
            job, = db.execute('SELECT id FROM runtime_runs').fetchone()
            for name in ('busy', 'still', 'ended'):
                runtime_items.open_run(db, name, name, 'preparation', 'p', 'm', '2026-01-01')
            db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES('busy','c','exec','{}','2026-01-01')")
            runtime_items.mark(db, 'ended', status='ok')
        self.assertEqual(ask(job)['error'], sessions.HANDED_OVER)
        self.assertEqual([ask(n)['status'] for n in ('busy', 'still', 'ended')], ['lost', 'lost', 'ok'])
        with app.store.connect() as db:
            self.assertEqual([sessions.unsure(db, n) for n in ('busy', 'still')], [True, False])
        self.assertIsNone(ask('never ours'))
        self.assertIsNone(ask('busy', 'start'))

    def test_without_notes_it_goes_on_here(self):
        app = self.todo([hands_over(needs='a picture', notes=' ')], self.saves)
        self.assertEqual(self.over(app)['status'], 'done')
        self.assertIn('hand_over needs', json.dumps(self.fake.asked[1]['input']))

    def test_after_the_app_ended_in_between(self):
        """The call is on record, its end isn't: the same end, not another run."""
        run = mock.Mock(kind=KINDS['preparation'])
        items = [{'type': 'call', 'id': 'c1', 'name': 'hand_over', 'arguments': '{}'}, {'type': 'result', 'call': 'c1', 'output': json.dumps({'handed_over': True})}]
        self.assertEqual(runner.Runner.answered(mock.Mock(), run, items), runner.HANDED)

    def test_only_offered_where_openclaw_is(self):
        there = owner_settings.Settings()
        self.assertNotIn(hand_over.NAME, [t['name'] for t in tools_for(KINDS['preparation'], there)])
        there.openclaw = True
        self.assertIn(hand_over.NAME, [t['name'] for t in tools_for(KINDS['preparation'], there)])
        self.assertNotIn(hand_over.NAME, [t['name'] for t in tools_for(KINDS['review'], there)])
        about = lambda: next(t['description'] for t in tools_for(KINDS['preparation'], there) if t['name'] == hand_over.NAME)  # noqa: E731
        self.assertIn('make a picture', about())
        self.assertNotIn('work in a browser', about())  # it has that here
        there.unmapped['gateway.tls'] = ('browser',)  # held back here only
        self.assertNotIn('work in a browser', about())  # the first call to its browser hands it over
        given = lambda kind='preparation': [t for t in tools_for(KINDS[kind], there) if t['name'] == 'browser']  # noqa: E731
        self.assertEqual(given(), [hand_over.STAND_IN])
        self.assertEqual(given('routine'), [])  # stays with OpenClaw whole
        self.assertEqual(there.keeps(KINDS['preparation'].tools), [])
        self.assertEqual(there.keeps(KINDS['routine'].tools), ['gateway.tls'])  # it can't hand over
        for setting, tools in (('tools.exec.mode', ('exec', 'process')), ('tools.web.fetch.newLimit', ('web_fetch',)), ('sandbox.mode', None)):
            with mock.patch.dict(there.unmapped, {setting: tools}):
                self.assertEqual(there.keeps(KINDS['preparation'].tools), [setting])
        there.openclaw = False  # nobody to hand it to: its first call says so, and the rest of the to-do is done
        self.assertEqual(there.keeps(KINDS['preparation'].tools), [])
        there.openclaw = True
        there.closed.add('browser')  # by the owner, so OpenClaw has none either
        self.assertNotIn('work in a browser', about())
        self.assertEqual(given(), [])
        self.assertEqual(there.keeps(KINDS['preparation'].tools), [])

    def browser_off(self, *script):
        app = self.todo(*script)
        app.config['own_loop_browser'] = False
        return app

    def browses(self, n=2, **params):
        return {**calls('events', n), 'name': 'browser', 'arguments': json.dumps({'action': 'open', 'url': 'https://shop.example/a', **params})}

    def test_with_the_browser_off_its_first_call_hands_over(self):
        app = self.browser_off([self.browses(notes=NOTES), self.browses(3)], [says('Never asked.')])
        self.assertEqual(self.over(app)['status'], 'queued')
        self.assertEqual((self.ran(app), len(self.fake.asked)), ([('error',)], 1))
        self.assertNotIn('There is no browser', json.dumps(self.fake.asked[0], ensure_ascii=False))
        with app.store.connect() as db:
            job, session = db.execute('SELECT job_id,session_job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()
            self.assertEqual([r[0] for r in db.execute('SELECT tool FROM preparation_calls')], ['hand_over'])  # one step, and no browser was used
        sent = sessions.back(app.store.connect, {'action': 'start', 'job_id': job, 'session_job_id': session, 'message': 'Do it'}, 100_000)['message']
        self.assertIn('it needs: a browser', sent)
        self.assertIn(NOTES, sent)
        self.assertIn('https://shop.example/a', sent)

    def test_what_it_would_type_in_secret_is_not_in_the_notes(self):
        app = self.browser_off([self.browses(action='act', kind='type', ref='e4', text='made-up-pass')], [says('Never asked.')])
        self.assertEqual(self.over(app)['status'], 'queued')
        with app.store.connect() as db:
            kept = str([tuple(r) for r in db.execute('SELECT params,result FROM preparation_calls')]) + str([tuple(r) for r in db.execute('SELECT * FROM runtime_items')])
        self.assertIn('steps are in preparation_history', kept)
        self.assertNotIn('made-up-pass', kept)

    def test_with_openclaw_off_it_hears_that_the_browser_is_off(self):
        app = self.browser_off([self.browses()], self.saves)
        app.config['openclaw_off'] = True
        self.assertEqual(self.over(app)['status'], 'done')
        self.assertIn('own_loop_browser is off', json.dumps(self.fake.asked[1]['input'], ensure_ascii=False))

    def test_a_stopped_run_hands_nothing_over(self):
        run = mock.Mock(kind=KINDS['preparation'], switched=owner_settings.Settings(), stopped=True, done=None, seen=None, before=(), told=(), config={}, config_path='', browser=None, typed=None, codes=None)
        run.switched.openclaw, run.switched.unmapped = True, {owner_settings.NO_BROWSER: ('browser',)}
        run.act.return_value = {'active': True}
        self.assertIn('no longer running', tools.call(run, 'c', 'browser', '{"action": "open"}'))
        self.assertFalse(tools.together(run, 'browser', '{"action": "snapshot"}'))


if __name__ == '__main__':
    unittest.main()
