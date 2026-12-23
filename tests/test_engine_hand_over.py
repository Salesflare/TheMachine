"""A to-do that turns out to need something only OpenClaw has: our run ends with its notes, and OpenClaw goes on with them at
once, in the same session. The model is a script and OpenClaw's start is caught; the app and its record are real."""
import json
import unittest
from unittest import mock

import test_engine_told_to_save
from machine.engine import runner, sessions
from machine.engine.tools import hand_over, owner_settings, tools_for
from machine.engine.kinds import KINDS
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
        sent = sessions.back(app.store.connect, start, 100_000)['message']
        self.assertIn(NOTES, sent)
        self.assertIn('it needs: a picture', sent)
        self.assertTrue(sent.endswith('\n\nDo it'))
        # with OpenClaw off there is nobody else to do it
        for off in (True, 'lean'):  # lean: it only makes our model calls
            app.config['openclaw_off'] = off
            self.assertTrue(app.own_loop().takes(start))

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
        self.assertIn('work in a browser', about())
        self.assertNotIn('browser', [t['name'] for t in tools_for(KINDS['preparation'], there)])
        self.assertEqual((there.keeps(KINDS['preparation'].tools), there.unfollowed('browser'), there.unfollowed('exec')), ([], ['gateway.tls'], []))
        self.assertEqual(there.keeps((*KINDS['routine'].tools, 'browser')), ['gateway.tls'])  # it can't hand over
        for setting, tools in (('tools.exec.mode', ('exec', 'process')), ('tools.web.fetch.newLimit', ('web_fetch',)), ('sandbox.mode', None)):
            with mock.patch.dict(there.unmapped, {setting: tools}):
                self.assertEqual(there.keeps(KINDS['preparation'].tools), [setting])
        there.openclaw = False  # nobody to hand it to
        self.assertEqual(there.keeps(KINDS['preparation'].tools), ['gateway.tls'])
        there.openclaw = True
        there.closed.add('browser')  # by the owner, so OpenClaw has none either
        self.assertNotIn('work in a browser', about())
        self.assertEqual(there.keeps(KINDS['preparation'].tools), [])


if __name__ == '__main__':
    unittest.main()
