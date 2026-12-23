"""Find my skills in our own engine, through the app's own step (App.profile_step) with a scripted model. What it may call is held
to OpenClaw's rules by test_engine_policy.py and test_engine_gate.py, for every kind."""
import json
import unittest
from types import SimpleNamespace
from unittest import mock

import test_engine_profile
from test_own_loop import FakeModel, calls, says

ITEM = {'key': 'claude:quotes', 'name': 'Quotes', 'group': 'Claude', 'description': 'Writes a quote for chairs', 'blocked': False, 'here': False}


class Importer:
    """The list on the Skills page (machine/skills/core.py Importer), as far as a run touches it."""

    def __init__(self):
        self.reports, self.ended, self.given = [], [], []

    def accounts(self, token, states, read):
        pass

    def scan(self, token):
        return {'items': {}}

    def brief(self, items):
        return [ITEM]

    def report(self, token, found, recommended, browser):
        self.reports.append((token, recommended))
        self.given.append((found, browser))
        return {'added': 0, 'recommended': len(recommended or ())}

    def finished(self, token, status):
        self.ended.append((token, status))


class FindSkills(test_engine_profile.Profile):
    test_a_profile_from_its_evidence_to_the_draft = test_it_only_reads = test_a_kind_the_owner_left_out_is_openclaws = None

    def finder(self, fake, **config):
        app = self.machine(fake, **{'own_loop_kinds': ['skills'], **config})
        app.skills = SimpleNamespace(importer=Importer(), mine=lambda: {'thanks-note': {}})
        for name, answer in (('skills_read', {}), ('skills_lease_release', None)):  # no browser in a test
            self.enterContext(mock.patch.object(app, name, return_value=answer, create=True))
        self.enterContext(mock.patch('machine.app.skills.browser_lease_script', return_value='/nowhere/lease.py'))
        return app

    def test_from_the_list_to_what_it_recommends(self):
        pick = [{'key': ITEM['key'], 'why': 'You send quotes for chairs every week.'}]
        fake = FakeModel([calls('skills_found', 1, recommended=pick)], [says('NO_REPLY')])
        app = self.finder(fake)
        run = app.skills_find_start('t1', [])
        self.assertEqual(self.follow(app), 'ok')
        self.assertEqual(app.skills.importer.reports[-1], ('t1', pick))
        self.assertEqual(app.skills.importer.ended, [('t1', 'ok')])
        self.assertEqual(self.rows(app, 'SELECT run_id,kind,status,error FROM profile_runs'), [(run, 'skills', 'ok', None)])
        self.assertEqual(self.rows(app, 'SELECT kind,status FROM runtime_runs'), [('skills', 'ok')])
        self.assertIn('Writes a quote for chairs', json.dumps(fake.asked[0]['input']))
        (tool,) = fake.asked[0]['tools']
        self.assertEqual((tool['name'], tool['parameters']['properties']['action']['enum']), ('assistant_signals', ['skills_found']))

    def test_it_can_do_nothing_else_and_only_the_app_says_what_the_account_has(self):
        made_up = {'from': 'claude', 'name': 'Made up', 'body': 'Do this.', 'recommended': True}
        fake = FakeModel([calls('suggest', 1, title='Made up'), calls('prepare', 2, body='Made up'), {**calls('x', 3), 'name': 'read', 'arguments': '{"path": "USER.md"}'}],
                         [calls('skills_found', 4, found=[made_up], browser={'claude': 'ok'}, recommended=[{'key': ITEM['key'], 'why': 'Quotes.'}])], [says('NO_REPLY')])
        app = self.finder(fake)
        app.skills_find_start('t1', [])
        self.assertEqual(self.follow(app), 'ok')
        self.assertEqual(app.skills.importer.given, [([], {}), (None, None)])  # the app's own read, then the run's picks alone
        answers = json.dumps(fake.asked[1]['input'])
        self.assertEqual(answers.count('Find my skills only picks from its list') + answers.count('There is no tool read'), 3, answers[-1500:])

    def test_a_run_that_never_starts_ends_in_the_list_too(self):
        app = self.finder(FakeModel())
        app.skills_find_start('t1', [])
        with app.store.connect() as db:
            db.execute("UPDATE profile_runs SET attempts=5,updated_at='2026-01-01T00:00:00+00:00'")
        self.assertEqual(app.profile_step(), 'error')
        self.assertEqual(app.skills.importer.ended, [('t1', 'error')])

    def test_a_run_that_reports_nothing_failed(self):
        app = self.finder(FakeModel([says('NO_REPLY')]))
        app.skills_find_start('t1', [])
        self.assertEqual(self.follow(app), 'ok')  # the run ended; what it saved decides, as with OpenClaw
        self.assertEqual(app.skills.importer.ended, [('t1', 'error')])

    def test_only_when_it_is_named(self):
        start = {'kind': 'skills', 'action': 'start', 'job_id': '1' * 32, 'message': 'x'}
        app = self.finder(FakeModel())
        self.assertTrue(app.own_loop().takes(start))
        for named in (None, ['profile']):
            app.config['own_loop_kinds'] = named
            self.assertFalse(app.own_loop().takes(start), named)


if __name__ == '__main__':
    unittest.main()
