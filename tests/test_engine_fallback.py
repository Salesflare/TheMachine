"""Included AI's month is used up, or Azure doesn't answer, while our own engine runs the to-dos and the owner's other AI only
runs in OpenClaw: the work goes on there, and nothing waits for the month's reset. The whole app with a made-up Azure and a
made-up OpenClaw; the engine is the real one."""
import json
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import machine.main as machine_main  # noqa: E402
import model_fallback  # noqa: E402
from machine import timeutil  # noqa: E402
from machine.engine import host  # noqa: E402
import test_own_loop  # noqa: E402
from test_own_loop import FakeModel, calls, says  # noqa: E402

FULL = (429, '{"error":{"code":"included_ai_cap","message":"This month’s limit for this AI is reached."}}')
AWAY = (502, '{"error":{"code":"upstream_unavailable","message":"away"}}')
THEIRS = 'openai/gpt-6.1-sol'


class Fallback(test_own_loop.Base):
    def app(self, fake, fallbacks=(THEIRS,), **config):
        plain = super().app(fake, **config)
        path = self.folder / 'openclaw.json'
        found = json.loads(path.read_text())
        found['agents']['defaults']['model'] = {'primary': 'included/fake-model', 'fallbacks': list(fallbacks)}
        path.write_text(json.dumps(found))
        (self.folder / 'skills-catalog.json').write_text('{"skills": []}')
        app = object.__new__(machine_main.App)
        app.config = {**plain.config, 'accounts': [], 'database': str(self.folder / 'events.sqlite')}
        app.store = machine_main.Store(app.config['database'])
        app.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(), 'title': 'Evidence',
                                            'body': 'Made-up evidence', 'metadata': {}, 'deleted': False}])
        app.status_helper, app.usage_limit = True, None
        self.month = {'used': 1.0, 'drafts_used': 0.0, 'cap': 150.0, 'resets_at': time.time() + 9 * 86400, 'used_up': False}
        app.included_budget = lambda fresh=False: self.month
        self.works, self.checked, self.there = True, [], []  # their ChatGPT sign-in, its checks, and what OpenClaw was asked to start
        app._fallback_health = model_fallback.Health(lambda config, model: self.checked.append(model) or self.works)
        self.enterContext(mock.patch.object(host, 'of', return_value=self.engine))
        self.enterContext(mock.patch('machine.app.preparation.run_status.check', side_effect=self.openclaw))
        self.enterContext(mock.patch('machine.app.preparation.run_status.warm'))
        return app

    def openclaw(self, config, payload, program):
        if payload['action'] == 'start':
            self.there.append(payload)
            return {'run_id': payload['job_id'], 'status': 'admitted'}
        return {'run_id': payload['job_id'], 'status': 'pending'}

    def to_do(self, app, name='one'):
        sid = app.store.suggest('task:' + name, 'Prepare a draft for ' + name, 'I can draft this.', [1])['id']
        app.store.decide(sid, 'accept', '', 'click-' + name, 'dashboard')
        return sid

    def prep(self, app, sid):
        with app.store.connect() as db:
            return dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (sid,)).fetchone())

    def steps(self, app, until, within=30):
        end = time.monotonic() + within
        while not until():
            self.assertLess(time.monotonic(), end, 'it never came')
            app.preparation_step()
            app._fallback_health.seen.get(THEIRS, {}).pop('tried', None)  # its checks are a minute apart: here at once
            app.check_fallback()
            time.sleep(0.05)

    def test_the_limit_reached_halfway_goes_on_in_openclaw(self):
        def last(_, body):
            self.month = {**self.month, 'used': 150.0, 'used_up': True}
            return [calls('events', 1, event_ids=[1])]
        fake = FakeModel(last, FULL, FULL, FULL)
        app = self.app(fake)
        sid = self.to_do(app)
        self.steps(app, lambda: self.there)
        self.assertEqual(len(fake.asked), 2)  # one that answered, one that was refused
        self.assertEqual(self.there[0]['session_job_id'], self.prep(app, sid)['session_job_id'])
        self.assertEqual(self.prep(app, sid)['auto_retries'], 0)
        self.assertIsNotNone(app.model_pause())  # the banner: the limit, and that the other AI answers
        self.assertTrue(app.model_pause()['fallback'])

        # The next to-dos start there at once: Terra isn't asked again, and the fallback stays trusted
        self.to_do(app, 'two')
        self.steps(app, lambda: len(self.there) == 2)
        self.assertEqual(len(fake.asked), 2)
        self.assertEqual(app.fallback_covers(), THEIRS)

    def test_the_limit_with_their_own_ai_not_working_waits(self):
        fake = FakeModel(FULL, FULL, FULL)
        app = self.app(fake)
        self.works, self.month = False, {**self.month, 'used': 150.0, 'used_up': True}
        sid = self.to_do(app)
        self.steps(app, lambda: self.prep(app, sid)['error'] == 'usage_limited')
        for _ in range(5):
            app.preparation_step()
        self.assertEqual((len(fake.asked), self.there, self.prep(app, sid)['status']), (1, [], 'queued'))
        self.assertNotIn('fallback', app.model_pause())
        self.works = True  # they signed in again
        self.steps(app, lambda: self.there)
        self.assertEqual(len(fake.asked), 1)

    def test_azure_away_goes_on_in_openclaw(self):
        fake = FakeModel([calls('events', 1, event_ids=[1])], *[AWAY] * 20)
        app = self.app(fake)
        sid = self.to_do(app)
        self.steps(app, lambda: self.there, within=60)
        self.assertEqual((self.there[0].get('provider'), self.there[0].get('model')), tuple(THEIRS.split('/')))
        self.assertEqual(self.prep(app, sid)['auto_retries'], 0)  # not one of its own tries
        self.assertIsNone(app.model_pause())  # no limit: nothing to say

    def test_a_raised_limit_lets_what_waited_for_the_month_go(self):
        fake = FakeModel(FULL, [says('Done.')])
        app = self.app(fake, fallbacks=())
        self.month = {**self.month, 'used': 150.0, 'used_up': True}
        app.included_budget_seen = (0.0, self.month)
        sid = self.to_do(app)
        self.steps(app, lambda: self.prep(app, sid)['error'] == 'usage_limited')
        for _ in range(5):
            app.preparation_step()
        self.assertEqual(len(fake.asked), 1)
        self.month = {**self.month, 'cap': 300.0, 'used_up': False}
        app.included_budget_seen = (0.0, self.month)
        self.steps(app, lambda: len(fake.asked) > 1)

    def test_with_room_it_stays_here(self):
        fake = FakeModel([says('Done.')])
        app = self.app(fake)
        app._fallback_health.observed(THEIRS, True)
        self.to_do(app)
        self.steps(app, lambda: fake.asked)
        self.assertEqual(self.there, [])


# only this file's tests
for name in [n for n in dir(test_own_loop.Base) if n.startswith('test_')]:
    setattr(Fallback, name, None)

if __name__ == '__main__':
    unittest.main()
