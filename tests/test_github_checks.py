"""Failed GitHub checks for a routine that runs on them (machine/routines/github_checks.py): read only while one is on, one
message per commit, on the branch and repositories it looks at, for that routine alone (never a review or a to-do)."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
import test_github_stripe as gs
from machine.routines import core as rt, github_checks as gc, triggers as tr

ACCOUNT = {'id': 'g', 'service': 'github', 'transport': 'gh', 'login': 'Owner', 'boundary': 'work:acme.example'}
NOW = '2026-10-16T12:00:00+00:00'
WORDS = 'Whenever a check fails on main in GitHub, tell me what broke and why'


def repo(name='app', default='main', pushed='2026-10-16T09:00:00Z', **extra):
    return {'full_name': f'org/{name}', 'name': name, 'default_branch': default, 'pushed_at': pushed, **extra}


def run(run_id, sha='a' * 40, at='2026-10-16T11:50:00Z', name='CI', branch='main', event='push', actor='Owner'):
    return {'id': run_id, 'head_sha': sha, 'name': name, 'updated_at': at, 'head_branch': branch, 'event': event, 'conclusion': 'failure',
            'html_url': f'https://github.com/org/app/actions/runs/{run_id}', 'head_commit': {'message': 'Round prices up'}, 'actor': {'login': actor}}


class Source(gs.github.Source):
    def __init__(self, repos=(), runs=None, refuse=None, log='2026-10-16T11:49:00.1Z ok\n2026-10-16T11:49:01.2Z ##[error]expected 12 to equal 13\n2026-10-16T11:49:02Z cleanup'):
        super().__init__({}, ACCOUNT, gs.H)
        self.repos, self.runs, self.refuse, self.log, self.calls = list(repos), runs or {}, refuse or {}, log, []

    def get(self, path):
        self.calls.append(path)
        if path == 'user':
            return {'login': 'owner'}
        if path.startswith('notifications?'):
            return []
        if path.startswith('user/repos'):
            return self.repos
        name = '/'.join(path.split('/')[1:3])
        if name in self.refuse:
            raise gs.a.SourceError('github', self.refuse[name])
        if '/jobs?' in path:
            return {'jobs': [{'id': 9, 'name': 'test', 'conclusion': 'failure', 'steps': [{'name': 'Set up', 'conclusion': 'success'}, {'name': 'Run tests', 'conclusion': 'failure'}]},
                             {'id': 10, 'name': 'lint', 'conclusion': 'success', 'steps': []}]}
        branch = path.split('branch=')[1].split('&')[0]
        return {'workflow_runs': [r for r in self.runs.get(name, []) if r['head_branch'] == branch]}

    def tail(self, path):
        self.calls.append(path)
        return self.log

    def asked(self, part):
        return [c for c in self.calls if part in c]


class Base(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.app = object.__new__(machine_main.App)
        self.store = self.app.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app.config = {'accounts': [dict(ACCOUNT)], 'timezone': 'Europe/Brussels', 'openclaw_state': self.temp.name + '/none.sqlite'}
        self.store.accounts = self.app.config['accounts']
        clock = patch.object(gs.H, 'now', side_effect=lambda: self.now)
        clock.start()
        self.addCleanup(clock.stop)
        self.now = NOW

    def routine(self, words=WORDS, state='on', at='2026-10-16T11:45:00+00:00'):
        got = tr.read(words)
        with self.store.connect() as db:
            now = self.app.routines_now()
            rid = rt.create(db, got['instructions'], None, now.date(), None, now, at, trigger=got['trigger'], state='on')
            db.execute('UPDATE routines SET state=? WHERE id=?', (state, rid))
        return rid

    def sync(self, source, account=ACCOUNT):
        gs.github.sync(self.store, {}, account, gs.H, source)
        return source

    def rows(self):
        with self.store.connect() as db:
            return [{**dict(r), 'metadata': json.loads(r['metadata'])} for r in db.execute('SELECT * FROM events ORDER BY id')]


class WhenItReads(Base):
    def test_nothing_is_asked_without_a_routine_on_checks(self):
        for words, state in ((None, None), ('Whenever someone asks for my review on GitHub, draft my first questions', 'on'), (WORDS, 'paused'), (WORDS, 'stopped')):
            if words:
                self.routine(words, state)
            source = self.sync(Source([repo()], {'org/app': [run(1)]}))
            self.assertEqual((source.asked('user/repos'), source.asked('actions')), ([], []), (words, state))
        self.assertEqual(self.rows(), [])

    def test_it_stops_when_the_routine_is_paused_and_starts_again_from_then(self):
        rid = self.routine()
        self.sync(Source([repo()], {'org/app': [run(1)]}))
        self.assertIn('checks', self.store.checkpoint('g'))
        with self.store.connect() as db:
            db.execute("UPDATE routines SET state='paused' WHERE id=?", (rid,))
        source = self.sync(Source([repo()], {'org/app': [run(1), run(2, 'b' * 40)]}))
        self.assertEqual(source.asked('actions'), [])
        self.assertNotIn('checks', self.store.checkpoint('g'))
        with self.store.connect() as db:
            db.execute("UPDATE routines SET state='on',updated_at='2026-10-16T13:00:00+00:00' WHERE id=?", (rid,))
        self.now = '2026-10-16T13:05:00+00:00'
        self.sync(Source([repo()], {'org/app': [run(2, 'b' * 40, '2026-10-16T12:30:00Z'), run(3, 'c' * 40, '2026-10-16T13:02:00Z')]}))
        self.assertEqual([r['metadata']['sha'][0] for r in self.rows()], ['a', 'c'])  # what failed while paused is not caught up

    def test_what_failed_before_the_routine_is_no_news(self):
        self.routine()
        self.sync(Source([repo()], {'org/app': [run(1, at='2026-10-16T11:40:00Z')]}))
        self.assertEqual(self.rows(), [])


class WhatComesIn(Base):
    def test_one_message_per_commit_with_what_broke(self):
        self.routine()
        runs = {'org/app': [run(1), run(2, name='Lint', at='2026-10-16T11:55:00Z'), run(3, 'b' * 40, '2026-10-16T11:56:00Z')]}
        self.sync(Source([repo()], runs))
        rows = self.rows()
        self.assertEqual([r['title'] for r in rows], ['[app] CI, Lint failed on main', '[app] CI failed on main'])
        self.assertIn('CI: test, at the step "Run tests"', rows[0]['body'])
        self.assertIn('##[error]expected 12 to equal 13', rows[0]['body'])
        self.assertNotIn('cleanup', rows[0]['body'])
        self.assertNotIn('11:49', rows[0]['body'])
        self.now = '2026-10-16T12:10:00+00:00'  # the same commit again, failed once more, and another workflow of it
        runs['org/app'] += [run(4, name='Docs', at='2026-10-16T12:05:00Z')]
        runs['org/app'][0] = run(1, at='2026-10-16T12:06:00Z')
        source = self.sync(Source([repo()], runs))
        self.assertEqual((len(self.rows()), source.asked('/jobs')), (2, []))  # nor are its logs read again

    def test_never_a_review_or_a_to_do(self):
        self.routine()
        self.sync(Source([repo()], {'org/app': [run(1)]}))
        [row] = self.rows()
        self.assertEqual((row['kind'], row['analyzed_version']), ('github.check', row['version']))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM events WHERE analyzed_version<version').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)

    def test_the_owners_own_push_starts_the_routine(self):
        self.routine()
        self.sync(Source([repo()], {'org/app': [run(1, actor='Owner')]}))
        self.assertTrue(tr.passes(tr.read(WORDS)['trigger'], self.rows()[0]))

    def test_a_pull_requests_run_is_not_its_branchs(self):
        self.routine()
        self.sync(Source([repo()], {'org/app': [run(1, event='pull_request'), run(2, 'b' * 40, event='schedule')]}))
        self.assertEqual([r['metadata']['sha'][0] for r in self.rows()], ['b'])

    def test_a_repository_that_may_not_be_read_leaves_the_others(self):
        self.routine()
        self.sync(Source([repo('secret'), repo()], {'org/app': [run(1)]}, refuse={'org/secret': 403}))
        self.assertEqual(len(self.rows()), 1)

    def test_a_rate_limit_keeps_its_place_and_the_notifications(self):
        self.routine()
        self.sync(Source([repo()], {'org/app': [run(1)]}, refuse={'org/app': 429}))
        self.assertNotIn('checks', self.store.checkpoint('g'))
        self.now = '2026-10-16T12:10:00+00:00'
        self.sync(Source([repo()], {'org/app': [run(1)]}))
        self.assertEqual(len(self.rows()), 1)

    def test_ci_repos_as_before_and_not_twice(self):
        self.routine()
        self.sync(Source([repo()], {'org/app': [run(1)]}), {**ACCOUNT, 'ci_repos': ['org/app']})
        [row] = self.rows()
        self.assertEqual((row['kind'], row['source_id'], row['analyzed_version']), ('github.ci', 'ci:1', 0))


class Log(unittest.TestCase):
    def tail(self, script, path='repos/org/app/actions/jobs/9/logs'):
        with tempfile.TemporaryDirectory() as folder:
            gh = Path(folder) / 'gh'
            gh.write_text('#!/bin/sh\n' + script)
            gh.chmod(0o755)
            return gs.github.Source({'gh': str(gh)}, ACCOUNT, gs.H).tail(path)

    def test_a_new_and_an_old_gh(self):
        self.assertEqual(self.tail('case "$*" in *--allow-escape-sequences*) echo log;; *) exit 1;; esac'), 'log\n')
        self.assertEqual(self.tail('case "$*" in *--allow-escape-sequences*) echo unknown flag; exit 1;; *) echo log;; esac'), 'log\n')

    def test_a_log_that_is_gone_and_only_its_end(self):
        self.assertEqual(self.tail('echo "Not Found"; exit 1'), '')
        self.assertLessEqual(len(self.tail('head -c 900000 /dev/zero | tr "\\0" x; echo end')), gs.github.TAIL)
        with self.assertRaises(gs.a.SourceError):
            self.tail('echo log', 'user')


class Where(unittest.TestCase):
    REPOS = [repo('api', 'develop'), repo('app'), repo('site', 'master'), repo('old', pushed='2026-01-01T00:00:00Z')]
    NOW = dt.datetime.fromisoformat(NOW)

    def places(self, words):
        return [(r.split('/')[1], b) for r, b, _ in gc.places(tr.read(words + ', tell me why')['trigger'], self.REPOS, self.NOW)]

    def test_the_default_branch_of_what_is_active(self):
        for words in ('Whenever a GitHub check fails', 'Whenever a check fails on GitHub', 'Whenever a GitHub check fails on the default branch', 'Whenever CI fails on any branch in GitHub'):
            self.assertEqual(self.places(words), [('api', 'develop'), ('app', 'main'), ('site', 'master')], words)

    def test_the_branch_it_names(self):
        self.assertEqual(self.places(WORDS.split(',')[0]), [('api', 'main'), ('app', 'main'), ('site', 'master')])
        self.assertEqual(self.places('Telkens als een GitHub-check faalt op staging'), [('api', 'staging'), ('app', 'staging'), ('site', 'staging')])
        self.assertEqual(self.places('Whenever a build fails on the canary branch in GitHub')[0], ('api', 'canary'))
        self.assertEqual(self.places('Whenever a GitHub build fails on release/2.1')[0], ('api', 'release/2.1'))

    def test_the_repository_it_names_even_a_quiet_one(self):
        self.assertEqual(self.places('Whenever a check fails in org/old on GitHub'), [('old', 'main')])
        self.assertEqual(self.places('Whenever a GitHub check fails in the api repo'), [('api', 'develop')])
        self.assertEqual(self.places('Whenever a GitHub check fails on main in the site repo'), [('site', 'master')])

    def test_which_triggers_read_checks(self):
        for words in (WORDS, 'Telkens als een GitHub-check op main faalt, zeg me waarom', 'Immer wenn ein GitHub-Check fehlschlägt, sag mir warum',
                      'Whenever a GitHub workflow breaks, tell me why', 'Chaque fois qu’un workflow GitHub échoue, dis-moi pourquoi'):
            self.assertIn('github.check', tr.read(words)['trigger']['kinds'], words)
        for words in ('Whenever someone mentions me on GitHub, draft a reply', 'Whenever a check bounces at the bank, tell me'):
            self.assertNotIn('github.check', tr.read(words)['trigger']['kinds'], words)

    def test_one_made_before_checks_came_in_gets_them(self):
        old = {**tr.read(WORDS)['trigger'], 'kinds': ['github.ci', 'github.notification']}
        self.assertIn('github.check', tr.of({'trigger': json.dumps(old)})['kinds'])


class AgainstHistory(Base):
    def test_the_past_days_failures_come_in_for_its_test_and_never_start_it(self):
        self.now = machine_main.now()
        at = lambda days: (dt.datetime.fromisoformat(self.now) - dt.timedelta(days=days)).strftime('%Y-%m-%dT%H:%M:%SZ')
        source = Source([repo(pushed=at(1))], {'org/app': [run(1, at=at(3)), run(2, 'b' * 40, at(20))]})
        self.store.commit_page('g', {'mode': 'incremental'}, [])
        self.app.routine_trigger_model = lambda prompt: json.dumps({'match': [r['id'] for r in self.rows()]})
        with patch('machine.app.routines.load_connector', return_value=type('P', (), {'Source': staticmethod(lambda *a: source)})), \
                patch.object(machine_main.App, 'routine_spawn', lambda *a: None):
            view = self.app.action('routine_try', {'words': WORDS}, owner_dashboard=True)
            with self.store.connect() as db:
                run_id = db.execute('SELECT id FROM routine_runs').fetchone()[0]
            self.app.routine_trigger_dry(run_id)
        self.assertEqual([r['metadata']['sha'][0] for r in self.rows()], ['a'])  # 14 days, not 20
        test = self.app.routines_view(view['made'])['trying'][0]['test']
        self.assertIn('[app] CI failed on main', test['result'])


if __name__ == '__main__':
    unittest.main()
