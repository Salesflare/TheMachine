"""An approved change on its way into the owner's repository (machine/experiments/repository.py): exactly the approved patch,
in the order push, pull request, merge, each once, only after the press, and never past a check, a review or a stop. A
local bare repository and a made-up GitHub; nothing leaves this computer."""
import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

from machine import timeutil
from machine.experiments import ledger, repository, results
from machine.owner_error import OwnerError
from test_experiments_gate import DESIGN, Case

PAGE = 'diff --git a/pages/pricing.md b/pages/pricing.md\nnew file mode 100644\n--- /dev/null\n+++ b/pages/pricing.md\n@@ -0,0 +1,2 @@\n+# Pricing\n+From 10 a month.\n'
HOME = 'diff --git a/index.md b/index.md\n--- a/index.md\n+++ b/index.md\n@@ -1,3 +1,3 @@\n # Acme\n-We make plans.\n+We make plans, from 10 a month.\n Hello.\n'


def git(folder, *args, feed=None):
    env = {**os.environ, 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_NOSYSTEM': '1', **{f'GIT_{r}_{k}': v for r in ('AUTHOR', 'COMMITTER') for k, v in (('NAME', 'Robin'), ('EMAIL', 'robin@acme.example'))}}
    return subprocess.run(['git', *args], cwd=folder, input=feed, capture_output=True, text=True, check=True, env=env).stdout.strip()


class GitHub(repository.Hub):
    """The API's answers, from a bare repository on disk and the settings a test gives it."""

    def __init__(self, bare):
        self.gh, self.repo, self.url, self.bare = 'false', 'acme/site', str(bare), bare
        self.said, self.pulls, self.settings = [], [], {'allow_squash_merge': True, 'allow_merge_commit': True, 'permissions': {'push': True}, 'id': 7, 'full_name': 'acme/site'}
        self.runs, self.state, self.queued, self.deployments, self.lands, self.before, self.look = [('completed', 'success')], 'clean', False, [], None, lambda step: None, lambda path: None

    def ref(self, name):
        try:
            return git(self.bare, 'rev-parse', '--verify', '-q', 'refs/heads/' + name)
        except subprocess.CalledProcessError:
            return ''

    def git(self, folder, *args, **more):
        if args[0] == 'push':
            self.said.append('push')
            self.before('push')
        return super().git(folder, *args, **more)

    def land(self, pull):
        """What GitHub does on a merge: one commit with the pull request's change on the newest code."""
        main, head = self.ref('main'), pull['head']['sha']
        tree = git(self.bare, 'merge-tree', '--write-tree', main, self.lands or head).splitlines()[0]
        commit = git(self.bare, 'commit-tree', tree, '-p', main, '-m', 'Merged')
        git(self.bare, 'update-ref', 'refs/heads/main', commit)
        pull.update(merged=True, state='closed', merge_commit_sha=commit)

    def api(self, path, method='GET', missing=None, **fields):
        path = path.replace('repos/acme/site', '').strip('/')
        self.look(path)
        if method != 'GET' and not (path == 'graphql' and 'mergeQueue' in fields['query']):
            self.said.append((method, path.split('/')[0], fields.get('merge_method') or fields.get('state') or ''))
            self.before(path)
        if path == 'graphql':
            if 'mergeQueue' in fields['query']:
                return {'data': {'repository': {'mergeQueue': {'id': 'q'} if self.queued else None}}}
            raise AssertionError('nothing is ever put in a queue')
        if not path:
            return self.settings
        if path.startswith('compare/'):
            found = subprocess.run(['git', 'merge-base', *re.match(r'compare/(\w+)\.\.\.(\w+)', path).groups()], cwd=self.bare, capture_output=True, text=True).stdout.strip()
            return {'merge_base_commit': {'sha': found}} if found else missing
        if path.startswith('git/ref/heads/'):
            return {'object': {'sha': self.ref(path[14:])}} if self.ref(path[14:]) else missing
        if path.startswith('pulls?'):
            return self.pulls
        if path == 'pulls':
            number = len(self.pulls) + 1
            self.pulls.append({'number': number, 'node_id': 'P', 'html_url': f'https://github.com/acme/site/pull/{number}', 'state': 'open', 'merged': False, 'mergeable': True, 'title': fields['title'],
                               'head': {'ref': fields['head'], 'sha': self.ref(fields['head'])}, 'base': {'ref': fields['base'], 'repo': {'id': 7}}})
            return {**self.pulls[-1], 'mergeable_state': self.state}
        if path.startswith('pulls/'):
            pull = self.pulls[int(path.split('/')[1]) - 1]
            if path.endswith('/merge'):
                assert fields['sha'] == pull['head']['sha']
                self.land(pull)
                return {}
            pull.update(fields)
            return {**pull, 'mergeable_state': self.state}
        if path.endswith('/status'):
            return {'statuses': []}
        if 'check-runs' in path:
            return {'total_count': len(self.runs), 'check_runs': [{'status': s, 'conclusion': c} for s, c in self.runs]}
        if path.startswith('deployments?'):
            return [d for d in self.deployments if d['sha'] in path]
        if path.startswith('deployments/'):
            return [{'state': 'success'}]
        raise AssertionError(path)


class Site(Case):
    """A goal with a repository on disk and a made-up GitHub in front of it."""

    def setUp(self):
        super().setUp()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.bare = Path(tmp.name) / 'site.git'
        git(tmp.name, 'init', '-q', '--bare', '-b', 'main', str(self.bare))
        git(self.bare, 'config', 'uploadpack.allowAnySHA1InWant', 'true')
        self.base = self.commit({'index.md': '# Acme\nWe make plans.\nHello.\n', 'about.md': 'Since 2016.\n'})
        self.hub = GitHub(self.bare)
        self.app.experiments_hub = lambda config, repo: self.hub
        self.turn('on')
        self.repo('acme/site')

    def commit(self, files, branch='main'):
        """The branch's newest commit, after one with these files (the whole tree)."""
        rows = [f"100644 blob {git(self.bare, 'hash-object', '-w', '--stdin', feed=text)}\t{name}" for name, text in files.items()]
        parent = subprocess.run(['git', 'rev-parse', '-q', '--verify', 'refs/heads/' + branch], cwd=self.bare, capture_output=True, text=True).stdout.strip()
        made = git(self.bare, 'commit-tree', git(self.bare, 'mktree', feed='\n'.join(rows) + '\n'), *(['-p', parent] if parent else []), '-m', 'Theirs')
        git(self.bare, 'update-ref', 'refs/heads/' + branch, made)
        return made

    def repo(self, name):
        return self.app.experiment_action('experiment_change', {'op': 'repo', 'goal': self.goal, 'repo': name}, True)

    def code(self, patch=PAGE, **more):
        return {'code': {'repo': 'acme/site', 'repo_id': '7', 'into': 'main', 'base': self.base, 'patch': patch, **more}, 'steps': ['merge', 'start']}

    def approved(self, patch=PAGE):
        found = self.propose(**self.code(patch))
        self.press(found)
        return found

    def halted(self, found, why):
        self.app.experiments_land()
        row = self.row(found)
        self.assertEqual((row['state'], json.loads(row['result'] or '{}').get('why')), ('halted', why))
        self.assertIsNone(row['starts_at'])

    def main(self, path):
        return git(self.bare, 'show', 'main:' + path)

    def receipts(self, found):
        with self.store.connect() as db:
            return ledger.receipts(db, found)


class Landing(Site):
    # Going well -------------------------------------------------------------------------------------------------------
    def test_nothing_goes_out_before_the_press_and_then_each_step_once(self):
        found = self.propose(**self.code())
        self.app.experiments_land()
        self.assertEqual(self.hub.said, [])
        self.press(found)
        self.assertEqual(self.hub.said, [])  # the press itself waits for nothing
        self.assertEqual([n['id'] for n in self.notices], [found])  # and always gives a notice
        self.app.experiments_land()
        self.assertEqual(self.hub.said, ['push', ('POST', 'pulls', ''), ('PUT', 'pulls', 'squash')])
        self.assertEqual(self.main('pages/pricing.md'), '# Pricing\nFrom 10 a month.')
        row = self.row(found)
        self.assertEqual((row['state'], row['starts_at']), ('landing', None))  # merged isn't live
        self.app.experiments_land()
        self.assertEqual(len(self.hub.said), 3)
        self.app.experiment_action('experiment_change', {'op': 'live', 'id': found}, True)
        row = self.row(found)
        self.assertEqual(row['state'], 'running')
        self.assertEqual((dt.datetime.fromisoformat(row['ends_at']) - dt.datetime.fromisoformat(row['starts_at'])).days, DESIGN['days'])

    def test_a_deployment_of_that_very_commit_starts_the_measuring(self):
        found = self.approved()
        self.hub.deployments = [{'id': 1, 'sha': self.base, 'environment': 'Production'}]
        self.app.experiments_land()
        self.assertEqual(self.row(found)['state'], 'landing')
        self.hub.deployments += [{'id': 2, 'sha': self.hub.ref('main'), 'environment': 'Preview'}]
        self.app.experiments_land()
        self.assertEqual(self.row(found)['state'], 'landing')
        self.hub.deployments += [{'id': 3, 'sha': self.hub.ref('main'), 'environment': 'Production'}]
        self.app.experiments_land()
        self.assertEqual(self.row(found)['state'], 'running')

    def test_not_live_before_it_is_merged(self):
        found = self.approved()
        with self.assertRaisesRegex(OwnerError, 'isn’t merged'):
            self.app.experiment_action('experiment_change', {'op': 'live', 'id': found}, True)

    def test_other_changes_meanwhile_are_kept(self):
        found = self.approved(HOME)
        self.commit({'index.md': '# Acme\nWe make plans.\nHello.\n', 'about.md': 'Since 2015.\n'})
        self.app.experiments_land()
        self.assertIn('landed', self.receipts(found))
        self.assertEqual((self.main('about.md'), self.main('index.md').splitlines()[1]), ('Since 2015.', 'We make plans, from 10 a month.'))

    THEIRS = {'index.md': '# Acme\nWe make plans.\nHello.\nBye.\n', 'about.md': 'Since 2016.\n'}  # another line of the same file: it would still fit

    def test_a_file_it_touches_changed_so_it_stops_and_a_new_proposal_is_due(self):
        gone, renamed = {'about.md': 'Since 2016.\n'}, {'home.md': '# Acme\nWe make plans.\nHello.\n', 'about.md': 'Since 2016.\n'}
        for case, patch, files in (('changed', HOME, self.THEIRS), ('deleted', HOME, gone), ('renamed', HOME, renamed)):
            for when in ('before the pull request', 'while it waits'):
                with self.subTest(case=case, when=when):
                    git(self.bare, 'update-ref', 'refs/heads/main', self.base)
                    self.hub.said.clear()
                    self.hub.state = 'blocked'
                    found = self.approved(patch)
                    if when == 'while it waits':
                        self.app.experiments_land()
                    with self.store.connect() as db:
                        ledger.note(db, self.goal, looked=timeutil.stamp(), seen='x')
                    theirs = self.commit(files)
                    self.hub.state = 'clean'
                    self.halted(found, 'moved')
                    self.assertEqual(self.hub.ref('main'), theirs)
                    self.assertNotIn('PUT', [s[0] for s in self.hub.said])
                    with self.store.connect() as db:
                        (_, choice), = ledger.looks(db)  # due at the next step, and its topics can be proposed again
                        self.assertEqual((choice['looked'], choice['seen'], ledger.earlier(db, DESIGN['measures'])), (None, None, []))

    def test_a_new_file_that_is_there_by_now(self):
        found = self.approved(PAGE)
        pages = git(self.bare, 'mktree', feed='100644 blob ' + git(self.bare, 'hash-object', '-w', '--stdin', feed='Theirs\n') + '\tpricing.md\n')
        tree = git(self.bare, 'mktree', feed=git(self.bare, 'ls-tree', 'main') + f'\n040000 tree {pages}\tpages\n')
        git(self.bare, 'update-ref', 'refs/heads/main', git(self.bare, 'commit-tree', tree, '-p', self.base, '-m', 'Theirs'))
        self.halted(found, 'moved')
        self.assertEqual(self.hub.said, [])

    def test_a_change_right_before_the_last_look_stops_the_merge(self):
        found = self.approved(HOME)
        self.hub.look = lambda path: path == 'graphql' and self.commit(self.THEIRS)  # the last thing asked before that look
        self.halted(found, 'moved')
        self.assertNotIn('PUT', [s[0] for s in self.hub.said])

    def test_a_change_between_the_last_look_and_the_merge_is_found_and_not_measured(self):
        for case, files, why in (('the same file', self.THEIRS, 'raced'), ('another file', {**self.THEIRS, 'index.md': '# Acme\nWe make plans.\nHello.\n', 'about.md': 'Since 2015.\n'}, None)):
            with self.subTest(case=case):
                git(self.bare, 'update-ref', 'refs/heads/main', self.base)
                self.set("UPDATE experiments SET state='stopped' WHERE state<>'ready'")
                self.hub.before = lambda step, files=files: step.endswith('/merge') and self.commit(files)
                found = self.approved(HOME)
                if why:
                    self.halted(found, why)
                    self.assertIn('It was merged', results.halted(why))
                    with self.store.connect() as db:
                        self.assertTrue(ledger.earlier(db, DESIGN['measures']))
                    with self.assertRaises(OwnerError):  # nor by the owner's word
                        self.app.experiment_action('experiment_change', {'op': 'live', 'id': found}, True)
                else:
                    self.app.experiments_land()
                    self.assertIn('landed', self.receipts(found))
                    self.assertEqual(self.main('about.md'), 'Since 2015.')

    def test_cut_off_anywhere_it_is_found_again_and_never_done_twice(self):
        for step in ('push', 'pulls', 'merge'):
            with self.subTest(step=step):
                self.hub.said.clear()
                for name in git(self.bare, 'for-each-ref', '--format=%(refname)', 'refs/heads/machine').split():
                    git(self.bare, 'update-ref', '-d', name)
                git(self.bare, 'update-ref', 'refs/heads/main', self.base)
                self.set("UPDATE experiments SET state='stopped' WHERE state<>'ready'")
                found, real = self.approved(), self.hub.api

                def lost(path, method='GET', **fields):  # it arrives, its answer doesn't
                    out = real(path, method=method, **fields)
                    if method != 'GET' and path.endswith(step.rpartition('/')[2]):
                        self.hub.api = real
                        raise repository.Wait('github')
                    return out
                receipt = ledger.receipt
                if step == 'push':
                    def failing(*a, **k):
                        ledger.receipt = receipt
                        raise RuntimeError('killed')
                    ledger.receipt = failing
                else:
                    self.hub.api = lost
                self.app.experiments_land()
                self.app.experiments_land()
                self.assertEqual([s if s == 'push' else s[0] for s in self.hub.said], ['push', 'POST', 'PUT'])
                self.assertIn('landed', self.receipts(found))

    # As the repository merges ---------------------------------------------------------------------------------------------
    def test_a_repository_with_a_merge_queue_is_left_to_its_owner(self):
        self.hub.queued = True
        found = self.approved()
        self.app.experiments_land()
        self.hub.queued = False  # once left to the owner it stays theirs
        self.app.experiments_land()
        self.assertEqual([s[0] for s in self.hub.said], ['p', 'POST'])
        self.assertIn('yours', self.receipts(found))
        self.assertIn('yourself', self.app.goals_view()['items'][0]['experiments']['running'][0]['line'])
        self.hub.land(self.hub.pulls[-1])
        self.app.experiments_land()
        self.assertIn('landed', self.receipts(found))

    def test_a_needed_review_is_waited_for(self):
        self.hub.state = 'blocked'
        found = self.approved()
        self.app.experiments_land()
        self.assertEqual((self.row(found)['state'], len(self.hub.said)), ('landing', 2))
        self.hub.state = 'clean'
        self.app.experiments_land()
        self.assertIn('landed', self.receipts(found))

    def test_a_merge_commit_when_it_does_not_squash_and_no_rebase(self):
        self.hub.settings['allow_squash_merge'] = False
        self.approved()
        self.app.experiments_land()
        self.assertEqual(self.hub.said[-1], ('PUT', 'pulls', 'merge'))

    def test_only_rebase_is_refused(self):
        self.hub.settings.update(allow_squash_merge=False, allow_merge_commit=False)
        self.halted(self.approved(), 'rebase')
        self.assertEqual(self.hub.ref('main'), self.base)

    # What ends it -------------------------------------------------------------------------------------------------------
    def test_a_failed_check_and_an_unfinished_one(self):
        self.hub.runs = [('completed', 'success'), ('in_progress', None)]
        found = self.approved()
        self.app.experiments_land()
        self.assertEqual(self.row(found)['state'], 'landing')
        self.hub.runs = [('completed', 'success'), ('completed', 'failure')]
        self.halted(found, 'checks')
        self.app.experiments_land()
        self.assertEqual(self.hub.said[-1], ('PATCH', 'pulls', 'closed'))
        self.assertEqual(self.hub.ref('main'), self.base)

    def test_checks_that_have_not_shown_yet_are_waited_for(self):
        self.hub.runs = []
        found = self.approved()
        self.app.experiments_land()
        self.assertEqual((self.row(found)['state'], self.hub.ref('main')), ('landing', self.base))

    def test_somebody_changed_or_closed_it(self):
        for change, why in ((lambda: self.hub.pulls[-1].update(head={**self.hub.pulls[-1]['head'], 'sha': self.base}), 'changed'),
                            (lambda: self.hub.pulls[-1].update(base={'ref': 'other', 'repo': {'id': 7}}), 'changed'),
                            (lambda: self.hub.pulls[-1].update(base={'ref': 'main', 'repo': {'id': 8}}), 'changed'),
                            (lambda: self.hub.pulls[-1].update(mergeable=False), 'conflict'),
                            (lambda: setattr(self.hub, 'state', 'behind'), 'behind'),
                            (lambda: self.hub.pulls[-1].update(state='closed'), 'closed')):
            with self.subTest(why=why):
                self.hub.state = 'blocked'
                found = self.approved()
                self.app.experiments_land()
                change()
                self.halted(found, why)
                self.assertEqual(self.hub.ref('main'), self.base)

    def test_a_branch_of_that_name_with_something_else(self):
        found = self.approved()
        self.commit({'x.md': 'theirs'}, repository.branch_of(self.row(found)))
        self.halted(found, 'changed')
        self.assertEqual(self.hub.said, [])

    def test_what_landed_must_be_what_was_approved(self):
        found = self.approved(HOME)
        git(self.bare, 'update-ref', 'refs/heads/other', self.base)
        self.hub.lands = self.commit({'index.md': '# Acme\nWe make plans, from 99 a month.\nHello.\n', 'about.md': 'Since 2016.\n'}, 'other')
        self.halted(found, 'other')

    def test_a_patch_that_does_not_fit_or_touches_what_it_may_not(self):
        new = 'diff --git a/{0} b/{0}\nnew file mode {1}\n--- /dev/null\n+++ b/{0}\n@@ -0,0 +1 @@\n+x\n'
        for patch, why in ((HOME.replace('We make plans.', 'We make things.'), 'patch'), (new.format('.github/workflows/ci.yml', 100644), 'files'), (new.format('.gitmodules', 100644), 'files'),
                           (new.format('site/.husky/pre-push', 100644), 'files'), (new.format('netlify.toml', 100644), 'files'), (new.format('run.sh', 100755), 'files'),
                           (new.format('link', 120000), 'files'), ('diff --git a/lib b/lib\nnew file mode 160000\nindex 0000000..' + 'a' * 7 + '\n--- /dev/null\n+++ b/lib\n@@ -0,0 +1 @@\n+Subproject commit ' + 'a' * 40 + '\n', 'files'),
                           (new.format('../out.md', 100644), 'patch')):
            with self.subTest(patch=patch[:60]):
                self.halted(self.approved(patch), why)
                self.assertEqual(self.hub.said, [])

    def test_it_does_not_wait_for_ever(self):
        self.hub.state = 'blocked'
        found = self.approved()
        self.app.experiments_land()
        self.set('UPDATE experiments SET approved_at=? WHERE id=?', (timeutil.clock() - dt.timedelta(days=15)).isoformat(timespec='seconds'), found)
        self.halted(found, 'slow')

    # The owner --------------------------------------------------------------------------------------------------------------
    def test_a_stop_or_a_pause_right_before_the_merge_wins(self):
        for op, state in (('stop', 'stopped'), ('pause', 'landing')):
            with self.subTest(op=op):
                self.hub.said.clear()
                self.turn('on')
                self.repo('acme/site')
                found = self.approved()
                self.hub.before = lambda step: step == 'pulls' and self.turn(op)
                self.app.experiments_land()
                self.assertEqual((self.row(found)['state'], self.hub.ref('main')), (state, self.base))
                self.assertNotIn('PUT', [s[0] for s in self.hub.said])
                self.hub.before = lambda step: None
        self.turn('resume')
        self.app.experiments_land()
        self.assertIn('landed', self.receipts(found))

    def test_a_stopped_or_removed_one_leaves_no_pull_request_open(self):
        self.hub.state = 'blocked'
        found = self.approved()
        self.app.experiments_land()
        self.app.goal_action('goal_change', {'op': 'remove', 'id': self.goal}, True)
        self.app.experiments_land()
        self.assertEqual(self.hub.pulls[-1]['state'], 'closed')
        with self.assertRaises(OwnerError):
            self.row(found)

    def test_only_the_repository_on_the_goal(self):
        found = self.propose(**self.code(repo='acme/other'))
        self.refused(found, why='another repository')
        found = self.approved()
        with self.store.connect() as db:
            ledger.change(db, self.goal, 'repo', repo='acme/else')
        self.halted(found, 'repo')
        self.assertEqual(self.hub.said, [])

    def test_the_repository_must_be_one_the_sign_in_may_change(self):
        self.hub.settings['permissions'] = {'push': False}
        for name in ('acme/site', 'acme', '-x/y', 'acme/..', 'acme/site/../../user', 'https://github.com/acme/site'):
            with self.assertRaises(OwnerError):
                self.repo(name)

    def test_a_renamed_or_remade_repository_is_another_one(self):
        for change, why in (({'full_name': 'acme/site-old'}, 'gone'), ({'id': 8}, 'gone')):
            with self.subTest(change=change):
                found = self.approved()
                was, self.hub.settings = self.hub.settings, {**self.hub.settings, **change}
                self.halted(found, why)
                self.assertEqual(self.hub.said, [])
                if 'full_name' in change:
                    with self.assertRaisesRegex(OwnerError, 'under this name'):
                        self.repo('acme/site')
                self.hub.settings = was

    def test_the_destination_is_read_again_right_before_the_merge(self):
        found, reads = self.approved(), []

        def look(path):
            if path == 'graphql':
                reads.append(1)
                self.hub.pulls[-1]['base'] = {'ref': 'release', 'repo': {'id': 7}}
        self.hub.look = look
        self.halted(found, 'changed')
        self.assertTrue(reads)
        self.assertNotIn('PUT', [s[0] for s in self.hub.said])

    def test_a_stop_or_pause_while_the_merge_is_out_says_so(self):
        def stop_one(found):
            return self.app.experiment_action('experiment_change', {'op': 'end', 'id': found}, True)
        for name, stop in (('one', stop_one), ('goal', lambda found: self.turn('stop')), ('pause', lambda found: self.turn('pause')),
                           ('form', lambda found: self.app.goal_action('goal_change', {'op': 'edit', 'id': self.goal, 'text': 'Get named by AI assistants', 'area': 'work', 'experiments': ''}, True)),
                           ('done', lambda found: self.app.goal_action('goal_change', {'op': 'done', 'id': self.goal}, True))):
            with self.subTest(name=name):
                git(self.bare, 'update-ref', 'refs/heads/main', self.base)
                self.set("UPDATE goals SET status='active'")
                self.set("UPDATE experiments SET state='stopped' WHERE state<>'ready'")
                self.turn('on')
                self.turn('resume')
                self.repo('acme/site')
                found, said = self.approved(), []
                self.assertNotIn('going', self.app.goal_action('goal_change', {'op': 'edit', 'id': self.goal, 'text': 'Get named by AI assistants', 'area': 'work', 'experiments': 'normal'}, True)['goals'])
                self.hub.before = lambda step, stop=stop, found=found: step.endswith('/merge') and said.append(stop(found)['goals'].get('going'))
                self.app.experiments_land()
                self.assertEqual(len(said), 1)
                self.assertIn('already going live', said[0])
                self.assertEqual(self.row(found)['state'], 'landing' if name == 'pause' else 'stopped')
                self.assertIsNone(self.row(found)['starts_at'])
                self.hub.before = lambda step: None
                sent = len(self.hub.said)
                self.app.experiments_land()
                self.assertEqual(len(self.hub.said), sent)  # nothing more goes out

    def test_a_merge_without_an_answer_counts_as_going_live_and_a_refused_one_does_not(self):
        real = self.hub.api
        for why, going in (('github', True), ('refused', False)):
            with self.subTest(why=why):
                self.set("UPDATE experiments SET state='stopped' WHERE state<>'ready'")
                found = self.approved()

                def api(path, method='GET', why=why, **fields):
                    if path.endswith('/merge'):
                        raise repository.Wait(why)
                    return real(path, method=method, **fields)
                self.hub.api = api
                self.app.experiments_land()
                self.assertEqual('going' in self.turn('pause')['goals'], going)
                self.turn('resume')
                if going:  # long over, and GitHub says it isn't merged: a stop is a stop again
                    self.set("UPDATE experiment_steps SET claimed_at=? WHERE step='merge'", (timeutil.clock() - dt.timedelta(minutes=9)).isoformat(timespec='seconds'))
                    self.hub.state = 'blocked'
                    self.app.experiments_land()
                    self.hub.state = 'clean'
                    self.assertNotIn('going', self.turn('pause')['goals'])
                    self.turn('resume')
                self.hub.api = real

    def test_a_branch_set_back_behind_the_approval_brings_nothing_back(self):
        good = self.base
        bad = self.commit({'index.md': '# Acme\nWe make plans.\nHello.\n', 'about.md': 'A mistake.\n'})
        self.base = bad
        for when in ('before the pull request', 'while it waits'):
            with self.subTest(when=when):
                git(self.bare, 'update-ref', 'refs/heads/main', bad)
                self.hub.state = 'blocked'
                found = self.approved(HOME)
                if when == 'while it waits':
                    self.app.experiments_land()
                git(self.bare, 'update-ref', 'refs/heads/main', good)
                self.hub.state = 'clean'
                self.halted(found, 'reset')
                self.assertEqual(self.hub.ref('main'), good)
        git(self.bare, 'update-ref', 'refs/heads/main', bad)  # at the last moment: found after it
        found = self.approved(HOME)
        self.hub.before = lambda step: step.endswith('/merge') and git(self.bare, 'update-ref', 'refs/heads/main', good)
        self.halted(found, 'raced')

    def test_only_files_a_page_is_made_of(self):
        ok, no = ('100644', '100644'), ('000000', '100644')
        for path in ('index.html', 'pages/prices.mdx', 'src/pages/prices.astro', 'pages/prices.jsx', 'src/pages/[slug].tsx', 'templates/page.liquid', 'prices.php', 'css/site.scss', 'img/logo.svg',
                     '_data/menu.yml', 'content/menu.json', 'robots.txt', 'sitemap.xml', 'blog/how-to-test-a-plan.md', 'tools/calculator.html', 'site/configuration.md'):
            with self.subTest(path=path):
                self.assertTrue(repository.checked([(*ok, path)]) and repository.checked([(*no, path)]))
        for path in ('package.json', 'web/package-lock.json', 'yarn.lock', 'pnpm-lock.yaml', 'bun.lockb', 'next.config.js', 'astro.config.mjs', 'vite.config.ts', 'tailwind.config.cjs', 'config.json', '_config.yml',
                     'tsconfig.json', 'jest.setup.ts', 'src/a.test.js', 'Makefile', 'Dockerfile', 'docker-compose.yml', 'netlify.toml', 'vercel.json', 'hugo.toml', '.npmrc', '.github/x.yml', 'hooks/pre-commit', 'scripts/build.js',
                     'bin/run.js', 'run.sh', 'a.py', 'a.mjs', 'Gemfile', 'composer.json', 'requirements.txt', 'gulpfile.js', 'gatsby-node.js', 'middleware.ts', 'functions/hello.js', 'node_modules/x/index.js', 'noending', 'a.'):
            with self.subTest(path=path), self.assertRaises(repository.Halt):
                repository.checked([(*ok, path)])
        for modes in (('100755', '100755'), ('100755', '100644'), ('100644', '100755'), ('000000', '120000'), ('120000', '000000'), ('000000', '160000')):
            with self.subTest(modes=modes), self.assertRaises(repository.Halt):
                repository.checked([(*modes, 'index.html')])

    def test_code_changed_after_the_press_goes_nowhere(self):
        found = self.approved()
        design = {**self.row(found)['design'], **self.code(HOME)}
        self.set('UPDATE experiments SET design=? WHERE id=?', json.dumps(design), found)
        self.app.experiments_land()
        self.assertEqual(self.hub.said, [])

    def test_two_never_measure_the_same(self):
        self.approved()
        self.refused(self.propose(measures=DESIGN['measures']), why='same thing')

    def test_a_restored_backup_lands_nothing(self):
        found = self.approved()
        with self.store.connect() as db:
            ledger.restored(db)
        self.app.experiments_land()
        self.assertEqual((self.row(found)['state'], self.hub.said), ('stopped', []))

    def test_a_design_with_code_and_without(self):
        for bad in ({'steps': ['merge', 'start']}, {**self.code(), 'steps': ['start']}, self.code(base='main'), self.code(into='../x'), self.code(repo='x'), self.code(repo_id='x'), self.code(repo_id='0'), self.code(patch='rm'), self.code(patch=None)):
            with self.assertRaises(ValueError):
                self.propose(**bad)


class Gh(unittest.TestCase):
    def test_what_gh_is_asked_and_what_its_answers_mean(self):
        with tempfile.TemporaryDirectory() as tmp:
            gh = Path(tmp) / 'gh'
            gh.write_text(f'#!/bin/sh\necho "$@" >> {tmp}/asked\ncat > {tmp}/fed\ncase "$4" in *gone*) echo "HTTP 404" >&2; exit 1;; *down*) exit 1;; *odd*) echo no;; *) echo \'{{"ok":1}}\';; esac\n')
            gh.chmod(0o755)
            hub = repository.Hub({'gh': str(gh)}, 'acme/site')
            self.assertEqual(hub.of('pulls', method='POST', title='A $(x) "b"'), {'ok': 1})
            self.assertEqual(json.loads((Path(tmp) / 'fed').read_text()), {'title': 'A $(x) "b"'})
            self.assertEqual((Path(tmp) / 'asked').read_text().strip(), 'api --method POST repos/acme/site/pulls --input -')
            self.assertEqual(hub.of('gone', missing={}), {})
            for path in ('gone', 'down', 'odd'):
                with self.assertRaises(repository.Wait):
                    hub.of(path)
            self.assertTrue(re.fullmatch(r'https://github\.com/acme/site\.git', hub.url))


if __name__ == '__main__':
    unittest.main()
