"""The background runs that learn about the owner (profile, roles) in our own engine, through the app's own step
(App.profile_step) with a scripted model."""
import json
import time
import unittest

import test_own_loop
from machine import main
from machine.engine import kinds
from test_own_loop import FakeModel, calls, says

DRAFT = {'role': 'Runs a chair shop', 'languages': ['English: everyone'], 'tone': 'Short and friendly', 'matters': ['Dana (Globex): chairs']}

SENT = ('The walnut chairs ship on Monday, tracking follows by noon.', 'Can we move our call to Thursday? The factory visit ran late.',
        'Thanks for the quick answer, I signed the order form just now.', 'No need for new samples, the oak ones from last spring are fine.',
        'Good question about the varnish: I will ask our supplier and come back to you.', 'Lunch next week sounds great, you pick the place.',
        'Two legs arrived cracked, I am sending replacements today at our cost.')


class Profile(test_own_loop.Base):
    def machine(self, fake, **config):
        given = self.app(fake, **{'own_loop_kinds': ['profile'], **config}).config
        app = object.__new__(main.App)
        app.store = main.Store(self.folder / 'events.sqlite')
        app.config = {**given, 'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'robin@acme.example'}], 'database': str(self.folder / 'events.sqlite'), 'engine': self.program}
        app.store.accounts = app.config['accounts']
        app.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'sent{n}', 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': f'Re: chairs {n}',
                                            'body': text, 'metadata': {'from': 'robin@acme.example', 'to': 'dana@globex.example', 'labels': ['SENT'], 'thread_id': f't{n}'},
                                            'deleted': False} for n, text in enumerate(SENT)])
        self.addCleanup(lambda: app.own_loop() and app.own_loop().engine.close())
        return app

    def follow(self, app):
        for _ in range(600):
            said = app.profile_step(app.preparation_gateway)
            if said not in ('admitted', 'running', 'pending', None):
                return said
            time.sleep(0.02)
        self.fail(f'still {said}')

    def rows(self, app, query):
        with app.store.connect() as db:
            return [tuple(row) for row in db.execute(query)]

    def test_a_profile_from_its_evidence_to_the_draft(self):
        fake = FakeModel([calls('profile_evidence', 1, page=1)], [calls('save_profile', 2, profile=DRAFT)], [says('NO_REPLY')])
        app = self.machine(fake)
        run = app.store.profile_start()['run_id']
        self.assertEqual(self.follow(app), 'ok')
        self.assertEqual(self.rows(app, 'SELECT run_id,kind,status,error FROM profile_runs'), [(run, 'profile', 'ok', None)])
        self.assertIn('Runs a chair shop', self.rows(app, 'SELECT draft FROM profile_runs')[0][0])
        self.assertEqual(self.rows(app, 'SELECT kind,status FROM runtime_runs'), [('profile', 'ok')])
        self.assertIn('walnut chairs ship', json.dumps(fake.asked[1]['input']))  # its own evidence, read under its own session
        told = fake.asked[0]
        self.assertIn('This is one background run', told['instructions'])
        self.assertIn('profile draft started by', json.dumps(told['input']))
        self.assertNotIn('Preparing accepted suggestions', told['instructions'])

    def test_it_only_reads(self):
        fake = FakeModel([calls('prepare', 1, body='x', suggestion_id='s')], [says('NO_REPLY')])
        app = self.machine(fake)
        app.store.profile_start()
        self.assertEqual(self.follow(app), 'ok')
        self.assertEqual({tool['name'] for tool in fake.asked[0]['tools']}, set(kinds.READS))
        self.assertEqual(self.rows(app, 'SELECT status,error FROM profile_runs'), [('error', 'no_draft')])  # nothing saved: said so, as today
        self.assertEqual(self.rows(app, "SELECT count(*) FROM suggestions"), [(0,)])

    def test_a_kind_the_owner_left_out_is_openclaws(self):
        app = self.machine(FakeModel(), own_loop_kinds=['review'])
        self.assertFalse(app.own_loop().takes({'kind': 'profile', 'action': 'start', 'job_id': '1' * 32, 'message': 'x'}))
        app.config['own_loop_kinds'] = None  # not named: OpenClaw's too
        self.assertFalse(app.own_loop().takes({'kind': 'profile', 'action': 'start', 'job_id': '1' * 32, 'message': 'x'}))
        app.config['own_loop_kinds'] = ['profile']
        self.assertTrue(app.own_loop().takes({'kind': 'profile', 'action': 'start', 'job_id': '1' * 32, 'message': 'x'}))


if __name__ == '__main__':
    unittest.main()
