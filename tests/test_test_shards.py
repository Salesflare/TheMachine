"""scripts/test_shards.py, scripts/test_impact.py merge and scripts/ci_runs.py: a full run splits the test files into
shards of about equal time and runs every file exactly once, the shards' test-impact maps add up to the map one job
would make, and a push to main builds on the newest commit under it whose full run passed."""
import contextlib
import errno
import gzip
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


shards = load('test_shards')
impact = load('test_impact')
ci = load('ci_runs')
runner = load('test')
memory = load('test_memory')


class Shards(unittest.TestCase):
    def test_every_file_runs_once(self):
        files = shards.every_test()
        self.assertGreater(len(files), 100)
        for count in (1, 3, 4, 7):
            got = shards.split(files, {}, count)
            self.assertEqual(len(got), count)
            flat = [name for shard in got for name in shard]
            self.assertEqual(sorted(flat), sorted(files))

    def test_shards_take_about_as_long_and_list_the_longest_first(self):
        files = [f'test_{i}.py' for i in range(40)]
        seconds = {name: float(5 + (i * 37) % 120) for i, name in enumerate(files)}
        got = shards.split(files, seconds, 4)
        totals = [sum(seconds[name] for name in shard) for shard in got]
        self.assertLessEqual(max(totals) - min(totals), max(seconds.values()))
        for shard in got:
            self.assertEqual(shard, sorted(shard, key=lambda name: -seconds[name]))

    def test_a_file_the_map_does_not_know_is_guessed_from_its_size(self):
        files = shards.every_test()[:20]
        known = {name: 10.0 for name in files[:10]}
        took = shards.estimate(files, known)
        self.assertEqual(set(took), set(files))
        self.assertTrue(all(took[name] > 0 for name in files))

    def test_fewer_files_than_shards(self):
        self.assertEqual(shards.split(['test_a.py'], {}, 4), [['test_a.py']])
        self.assertEqual(shards.split([], {}, 4), [[]])

    def test_ci_splits_every_run_the_same_way(self):
        # The weekly run on GitHub's runners too: in one job it ran into the job's time limit. One plan for every version,
        # each of its shards runs the files the plan gave it: every file once per version.
        workflow = (ROOT / '.github' / 'workflows' / 'ci.yml').read_text(encoding='utf-8')
        self.assertIn('        shard: ${{ fromJSON(needs.plan.outputs.shards) }}\n', workflow)
        self.assertIn('          FILES: ${{ fromJSON(needs.plan.outputs.files)[matrix.shard] }}\n', workflow)
        # macOS and Windows too: as one job, a slow macOS runner got through under a third of the files in 45 minutes
        portable = workflow[workflow.index('\n  portable:\n'):]
        self.assertIn('    needs: plan\n', portable)
        self.assertIn('        shard: ${{ fromJSON(needs.plan.outputs.shards) }}\n', portable)
        self.assertIn('          FILES: ${{ fromJSON(needs.plan.outputs.files)[matrix.shard] }}\n', portable)
        self.assertIn('run: python scripts/test.py --in-order $FILES\n', portable)
        with tempfile.TemporaryDirectory() as folder:
            picked = Path(folder, 'picked')
            picked.write_text('ALL\n')
            out = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'test_shards.py'), '--shards', '4', '--target', '900', str(picked)],
                                 capture_output=True, text=True, check=True).stdout
        plan = json.loads(out)
        self.assertEqual(list(plan), ['1', '2', '3', '4'])
        self.assertEqual(sorted(name for files in plan.values() for name in files.split()), sorted(shards.every_test()))

    def test_a_small_selection_stays_one_job(self):
        files = shards.every_test()
        self.assertEqual(shards.needed(files[:5], {}, 4, 1800), 1)
        self.assertEqual(shards.needed(files, {}, 4, 1800), 4)
        self.assertEqual(shards.needed(files, {}, 4, 0), 4)
        self.assertEqual(shards.needed(files[:2], {files[0]: 2000.0, files[1]: 1000.0}, 4, 1800), 2)

    def test_durations_come_from_the_map(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, 'map.json.gz')
            with gzip.open(path, 'wt', encoding='utf-8') as sink:
                json.dump({'tests': ['test_a.py'], 'seconds': {'test_a.py': 12.5, 'test_b.mjs': 'x'}}, sink)
            self.assertEqual(shards.recorded(path), {'test_a.py': 12.5})
            self.assertEqual(shards.recorded(Path(folder, 'missing.json.gz')), {})


class Base(unittest.TestCase):
    """What a run of main proved, from its artifacts' names, and the commit the next push's selection starts from."""

    def api(self, runs, artifacts):
        def call(path):
            if '/artifacts' in path:
                return {'artifacts': [{'name': n} for n in artifacts.get(int(path.split('/runs/')[1].split('/')[0]), [])]}
            if 'head_sha=' in path:
                sha = path.split('head_sha=')[1].split('&')[0]
                return {'workflow_runs': [r for r in runs if r['head_sha'] == sha]}
            return {'workflow_runs': runs}
        return call

    def ci_run(self, id, sha, event='push', conclusion='success'):
        return {'id': id, 'head_sha': sha, 'event': event, 'conclusion': conclusion}

    def test_the_newest_full_run_under_head(self):
        a, b, c, other = 'a' * 40, 'b' * 40, 'c' * 40, 'd' * 40
        runs = [self.ci_run(5, other), self.ci_run(4, c), self.ci_run(3, b, event='pull_request'), self.ci_run(2, b), self.ci_run(1, a, event='schedule')]
        artifacts = {5: ['tested-full'], 4: [f'tested-since-{a}'], 2: ['tested-full']}
        under = {a, b, c}  # other is on another branch
        found = ci.base(c, api=self.api(runs, artifacts), ancestor=lambda old, new: old in under)
        self.assertEqual(found, b)
        self.assertEqual(ci.tested(runs[1], self.api(runs, artifacts)), a)
        self.assertEqual(ci.tested(runs[4], self.api(runs, artifacts)), 'full')  # a run from before the names

    def test_a_pull_request_or_a_merge_group_proves_no_full_run_on_main(self):
        a = 'a' * 40
        for event in ('pull_request', 'merge_group'):
            for markers in ([], ['tested-full']):
                with self.subTest(event=event, markers=markers):
                    api = self.api([self.ci_run(1, a, event=event)], {1: markers})
                    self.assertIsNone(ci.base(a, api=api, ancestor=lambda old, new: True))
                    self.assertFalse(ci.passed_full(a, api=api))

    def test_a_portable_only_run_is_not_a_full_one(self):
        # a manual macOS or Windows run alone ran every file there, but no Linux tests: never a base or a release's proof
        a, b = 'a' * 40, 'b' * 40
        runs = [self.ci_run(2, b, event='workflow_dispatch'), self.ci_run(1, a, event='schedule')]
        api = self.api(runs, {2: ['tested-portable'], 1: ['tested-full']})
        self.assertEqual(ci.tested(runs[0], api), 'portable')
        self.assertFalse(ci.passed_full(b, api=api))
        self.assertEqual(ci.base(b, api=api, ancestor=lambda old, new: True), a)
        self.assertFalse(ci.testing_full(runs[0], api))
        # other manual and nightly runs still test every file, also before their plan names it
        self.assertTrue(ci.testing_full(self.ci_run(3, b, event='workflow_dispatch'), self.api(runs, {})))
        self.assertTrue(ci.testing_full(self.ci_run(4, b, event='schedule'), self.api(runs, {4: ['tested-full']})))
        self.assertFalse(ci.testing_full(self.ci_run(5, b), self.api(runs, {})))

    def test_a_selected_run_is_not_a_full_one(self):
        a, b = 'a' * 40, 'b' * 40
        runs = [self.ci_run(2, b), self.ci_run(1, a)]
        api = self.api(runs, {2: [f'tested-since-{a}'], 1: ['tested-full']})
        self.assertFalse(ci.passed_full(b, api=api))
        self.assertTrue(ci.passed_full(a, api=api))
        self.assertEqual(ci.base(b, api=api, ancestor=lambda old, new: True), a)


class Gate(unittest.TestCase):
    """The check main's rules require (the gate job): green only when the plan and every shard passed."""

    def test_green_only_when_every_shard_passed(self):
        self.assertTrue(ci.gate('success', 'success', '["1","2","3"]')[0])
        self.assertTrue(ci.gate('success', 'success', '["1"]')[0])  # one job
        for tests in ('failure', 'cancelled', ''):
            self.assertFalse(ci.gate('success', tests, '["1","2"]')[0], tests)
            self.assertFalse(ci.gate('success', tests, '["1"]')[0], tests)

    def test_skipped_shards_pass_only_when_no_tests_were_picked(self):
        self.assertTrue(ci.gate('success', 'skipped', '[]')[0])
        self.assertTrue(ci.gate('success', 'skipped', ' []\n')[0])
        self.assertFalse(ci.gate('success', 'skipped', '["1"]')[0])
        self.assertFalse(ci.gate('success', 'skipped', '')[0])

    def test_a_plan_that_did_not_pass_fails(self):
        for plan in ('failure', 'cancelled', 'skipped', ''):
            self.assertFalse(ci.gate(plan, 'skipped', '[]')[0], plan)
            self.assertFalse(ci.gate(plan, 'success', '["1"]')[0], plan)

    def test_the_command_exits_by_the_result(self):
        import subprocess, sys
        command = [sys.executable, str(ROOT / 'scripts' / 'ci_runs.py'), 'gate']
        self.assertEqual(subprocess.run(command + ['success', 'skipped', '[]'], capture_output=True).returncode, 0)
        self.assertEqual(subprocess.run(command + ['success', 'failure', '["1"]'], capture_output=True).returncode, 1)

    def test_the_workflow_names_the_required_check(self):
        text = (ROOT / '.github' / 'workflows' / 'ci.yml').read_text()
        job = text[text.index('\n  gate:\n'):text.index('\n  impact:\n')]
        self.assertIn("    name: ${{ (inputs.portable_only || 'none') == 'none' && 'tests (3.12, 24.22.1, 2026.11.2)' || ", job)
        self.assertIn('needs: [plan, tests, box]', job)
        self.assertIn("if: needs.box.result == 'failure' || needs.box.result == 'cancelled'\n        run: exit 1", job)  # skipped passes: nothing of it changed
        self.assertIn('if: always()', job)
        self.assertIn('ci_runs.py gate "$PLAN" "$TESTS" "$SHARDS"', job)
        self.assertIn('"python":"3.12","node":"24.22.1","openclaw":"2026.11.33"', text)


class Reuse(unittest.TestCase):
    """A merge group tests again unless a pull request's run passed the same tests on the very same content."""
    TREE, MAIN, NOW = 'a' * 40, 'b' * 40, 1_800_000_000
    SPLIT = {'1': 'test_a.py test_c.mjs', '2': 'test_b.py'}

    def job(self, name, **other):
        return {'name': name, 'status': 'completed', 'conclusion': 'success', 'labels': ['self-hosted', 'linux', 'themachine-ci'],
                'runner_group_name': 'themachine-ci', **other}

    def ago(self, seconds):
        return ci.dt.datetime.fromtimestamp(self.NOW - seconds, ci.dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

    def setUp(self):
        self.named_at = self.ago(1790)
        self.run_ = {'id': 7, 'event': 'pull_request', 'path': '.github/workflows/ci.yml', 'status': 'completed', 'conclusion': 'success',
                     'repository': {'full_name': ci.REPO}, 'head_repository': {'full_name': ci.REPO}, 'head_branch': 'topic',
                     'html_url': 'https://example.invalid/7'}
        self.jobs = [self.job('plan', started_at=self.ago(1800), completed_at=self.ago(1780)), self.job('tests (3.12, 24.22.1, 2026.11.33, shard 1)'), self.job('tests (3.12, 24.22.1, 2026.11.33, shard 2)'),
                     self.job(ci.REQUIRED), self.job('box', conclusion='skipped', labels=['ubuntu-24.04'], runner_group_name='GitHub Actions')]
        self.named = ci.content(self.TREE, self.MAIN, self.SPLIT, False)
        self.expired, self.total = False, None

    def reuse(self, tree=None, main=None, split=None, full=False, box=False, changed=('machine/app.py',)):
        def api(path):
            if '/artifacts?name=' in path:
                asked = path.split('name=')[1].split('&')[0]
                return {'artifacts': [{'name': self.named, 'expired': self.expired, 'created_at': self.named_at, 'workflow_run': {'id': 7}}] if asked == self.named else []}
            if '/jobs' in path:
                return {'total_count': len(self.jobs) if self.total is None else self.total, 'jobs': self.jobs}
            self.assertTrue(path.endswith('/runs/7'), path)
            return self.run_
        return ci.reuse(tree or self.TREE, main or self.MAIN, split or self.SPLIT, full, box, changed, api=api, now=self.NOW)

    def test_the_same_tests_on_the_same_content_count(self):
        self.assertEqual(self.reuse(), self.run_['html_url'])
        self.assertEqual(self.reuse(split={'1': 'test_b.py test_a.py', '2': 'test_c.mjs'}), self.run_['html_url'])  # split another way
        self.named = ci.content(self.TREE, self.MAIN, self.SPLIT, True)
        self.assertEqual(self.reuse(full=True), self.run_['html_url'])
        self.assertEqual(self.reuse(split={'1': 'test_z.py'}), self.run_['html_url'])  # every file ran: any selection is in it

    def test_other_content_another_main_or_other_tests_do_not(self):
        self.assertIsNone(self.reuse(tree='c' * 40))
        self.assertIsNone(self.reuse(main='c' * 40))
        self.assertIsNone(self.reuse(full=True))
        for split in ({'1': 'test_a.py test_b.py'}, {'1': 'test_a.py test_b.py test_c.mjs test_d.py'}):
            self.assertIsNone(self.reuse(split=split))

    def test_a_run_that_did_not_pass_or_is_not_ours_does_not(self):
        for change in ({'conclusion': 'failure'}, {'conclusion': 'cancelled'}, {'conclusion': None, 'status': 'in_progress'}, {'event': 'workflow_dispatch'},
                       {'path': '.github/workflows/other.yml'}, {'head_repository': {'full_name': 'someone/TheMachine'}}, {'head_branch': 'contrib/new'}):
            with self.subTest(change=change):
                kept, self.run_ = self.run_, {**self.run_, **change}
                self.assertIsNone(self.reuse())
                self.run_ = kept
        self.expired = True
        self.assertIsNone(self.reuse())

    def test_every_job_must_have_passed_on_our_runners(self):
        for at in range(4):
            for change in ({'conclusion': 'failure'}, {'conclusion': 'skipped'}, {'labels': ['ubuntu-24.04']}, {'runner_group_name': 'GitHub Actions'}, {'name': 'other'}):
                with self.subTest(job=self.jobs[at]['name'], change=change):
                    kept, self.jobs[at] = self.jobs[at], {**self.jobs[at], **change}
                    self.assertIsNone(self.reuse())
                    self.jobs[at] = kept
        self.total = 6  # a page of jobs that wasn't read
        self.assertIsNone(self.reuse())

    def test_a_name_from_another_attempt_or_an_old_run_does_not(self):
        for named_at in (self.ago(4000), self.ago(1000)):  # run again: the plan job that counts is not the one that named it
            self.named_at = named_at
            self.assertIsNone(self.reuse())
        self.named_at = self.ago(90_000)
        self.jobs[0].update(started_at=self.ago(90_010), completed_at=self.ago(89_990))
        self.assertIsNone(self.reuse())

    def test_a_missing_shard_or_box_does_not(self):
        self.assertIsNone(self.reuse(box=True))
        self.jobs[4]['conclusion'] = 'success'
        self.assertEqual(self.reuse(box=True), self.run_['html_url'])
        del self.jobs[1]  # shard 2 alone
        self.assertIsNone(self.reuse())

    def test_a_change_to_how_tests_run_is_always_tested(self):
        # names put together here: the selection takes a whole file name for a use of that file
        scripts = [f'scripts/{name}.py' for name in ('ci_runs', 'test', 'test_select', 'test_shards', 'test_impact')]
        for path in ('.github/workflows/ci.yml', '.github/workflows/new.yml', *scripts):
            self.assertIsNone(self.reuse(changed=('machine/app.py', path)), path)

    def test_the_command_reuses_nothing_when_anything_goes_wrong(self):
        with tempfile.TemporaryDirectory() as folder:
            split, changed = Path(folder, 'split'), Path(folder, 'changed')
            split.write_text(json.dumps(self.SPLIT))
            changed.write_text('')
            out = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'ci_runs.py'), 'reuse', 'HEAD', str(split), 'false', 'false', str(changed)],
                                 capture_output=True, text=True)
            self.assertEqual((out.returncode, out.stdout.strip()), (0, ''), out.stderr)
            self.assertIn('no list of changed files', out.stderr)
        for bad in (('x', self.MAIN, self.SPLIT), (self.TREE, self.MAIN, {})):
            with self.assertRaises(ValueError):
                ci.content(*bad, False)

    def test_it_never_counts_for_main_or_a_release(self):
        self.assertIsNone(ci.SINCE.fullmatch(self.named))
        self.assertNotIn('pull_request', ci.MAIN_RUN)
        workflow = Workflow.WORKFLOW
        self.assertEqual(workflow.count('scripts/ci_runs.py reuse "'), 1)
        self.assertIn('elif [ "$EVENT" = merge_group ]; then\n            passed=', workflow)


class Workflow(unittest.TestCase):
    """Evaluate the workflow expressions that choose concurrency groups, jobs, and runners."""

    WORKFLOW = (ROOT / '.github' / 'workflows' / 'ci.yml').read_text(encoding='utf-8')
    TOKEN = re.compile(r"\s*('(?:[^']|'')*'|&&|\|\||==|!=|!|\(|\)|,|[A-Za-z_][\w.*]*)")

    def evaluate(self, expression, context):
        """GitHub's expressions as these jobs use them (&&, || and ! as Python's and, or and not; a missing value null)."""
        out, at = [], 0
        while at < len(expression.rstrip()):
            match = self.TOKEN.match(expression, at)
            self.assertIsNotNone(match, f'cannot read {expression[at:]!r}')
            token, at = match.group(1), match.end()
            if token.startswith("'"):
                out.append(repr(token[1:-1].replace("''", "'")))
            elif token in ('&&', '||', '!'):
                out.append({'&&': ' and ', '||': ' or ', '!': ' not '}[token])
            elif token in ('==', '!=', '(', ')', ','):
                out.append(f' {token} ')
            elif token in ('always', 'cancelled', 'contains', 'format', 'fromJSON', 'startsWith'):
                out.append(token)
            else:
                out.append(f'context.get({token!r})')
        return eval(''.join(out), {'always': lambda: True, 'cancelled': lambda: False, 'format': str.format,
                                   'contains': lambda items, item: item in (items or []),
                                   'fromJSON': json.loads, 'startsWith': lambda s, prefix: (s or '').startswith(prefix),
                                   'context': context})  # noqa: S307

    def render(self, value, context):
        return re.sub(r'\$\{\{ (.*?) \}\}', lambda m: str(self.evaluate(m[1], context)), value)

    def job(self, name):
        start = self.WORKFLOW.index(f'\n  {name}:\n')
        following = re.search(r'\n  [\w-]+:\n', self.WORKFLOW[start + 1:])
        return self.WORKFLOW[start:start + 1 + following.start()] if following else self.WORKFLOW[start:]

    def jobs_for(self, **context):
        names = re.findall(r'^  ([\w-]+):\n', self.WORKFLOW[self.WORKFLOW.index('\njobs:\n'):], re.M)
        context = {'needs.plan.outputs.shards': '["1","2","3","4"]', 'needs.plan.outputs.full': 'true', **context}
        ran = {}
        for name in names:
            condition = re.search(r'^    if: (.*)$', self.job(name), re.M)
            if condition and not self.evaluate(condition.group(1), context):
                continue
            ran[name] = None
            if name == 'portable':
                os_line = re.search(r'^        os: (.*)$', self.job(name), re.M).group(1)
                expression = re.fullmatch(r'\$\{\{ (.*) \}\}', os_line)
                ran[name] = self.evaluate(expression.group(1), context) if expression else re.findall(r'[\w-]+', os_line)
            if name == 'gate':
                # the check's name, and whether it judges the shards
                job = self.job(name)
                title = re.search(r'^    name: (.*)$', job, re.M).group(1)
                expression = re.fullmatch(r'\$\{\{ (.*) \}\}', title)
                step = re.search(r'- name: Every shard passed\n(?:        if: (.*)\n)?', job).group(1)
                ran[name] = (self.evaluate(expression.group(1), context) if expression else title,
                             bool(self.evaluate(step, context)) if step else True)
        return ran

    def test_each_kind_of_run_starts_its_jobs(self):
        both = ['macos-latest', 'windows-latest']
        dispatch = lambda **inputs: {'github.event_name': 'workflow_dispatch', 'inputs.own_runner': False,
                                     'inputs.portable_only': 'none', **{f'inputs.{k}': v for k, v in inputs.items()}}
        required, apart = ('tests (3.12, 24.22.1, 2026.11.2)', True), ('portable only (no Linux tests)', False)
        linux = {'plan': None, 'tests': None, 'gate': required, 'impact': None}
        for context, expected in (
                ({'github.event_name': 'push'}, linux),
                ({'github.event_name': 'pull_request', 'needs.plan.outputs.full': 'false'}, {'plan': None, 'tests': None, 'gate': required}),
                # on hold: no plan, so nothing runs and the gate, which judges a skipped plan, stays red
                ({'github.event_name': 'pull_request', 'github.event.pull_request.labels.*.name': ['hold'],
                  'needs.plan.outputs.shards': '[]', 'needs.plan.outputs.full': 'false'}, {'gate': required}),
                ({'github.event_name': 'pull_request', 'github.event.pull_request.labels.*.name': ['other'],
                  'needs.plan.outputs.full': 'false'}, {'plan': None, 'tests': None, 'gate': required}),
                ({'github.event_name': 'merge_group'}, {'plan': None, 'tests': None, 'gate': required}),
                ({'github.event_name': 'schedule', 'github.event.schedule': '23 1 * * *'}, {**linux, 'nightly-alert': None}),
                ({'github.event_name': 'schedule', 'github.event.schedule': '17 5 * * 1'}, {**linux, 'nightly-alert': None, 'portable': both, 'clean-install': None}),
                # a manual run as before: everything on GitHub's runners, or the Linux jobs alone on ours
                (dispatch(), {**linux, 'portable': both, 'clean-install': None}),
                (dispatch(own_runner=True), linux),
                # portable_only: the plan and the shards of the OS it names, also with own_runner; no Linux tests, no
                # impact map, and the gate under another name: skipped, the required check would pass on the commit
                (dispatch(portable_only='macos'), {'plan': None, 'gate': apart, 'portable': ['macos-latest']}),
                (dispatch(portable_only='windows'), {'plan': None, 'gate': apart, 'portable': ['windows-latest']}),
                (dispatch(portable_only='both'), {'plan': None, 'gate': apart, 'portable': both}),
                (dispatch(portable_only='macos', own_runner=True), {'plan': None, 'gate': apart, 'portable': ['macos-latest']}),
                (dispatch(portable_only='installs'), {'plan': None, 'gate': apart, 'clean-install': None}),
                # nothing to test: no shards anywhere
                ({**dispatch(portable_only='macos'), 'needs.plan.outputs.shards': '[]'}, {'plan': None, 'gate': apart})):
            with self.subTest(context=context):
                self.assertEqual(self.jobs_for(**context), expected)

    def test_our_runners_get_more_shards_than_githubs(self):
        shards = re.search(r'^ +SHARDS: \$\{\{ (.*vars.*) \}\}$', self.WORKFLOW, re.M)[1]
        dispatch = lambda own, only='none': {'github.event_name': 'workflow_dispatch', 'inputs.own_runner': own, 'inputs.portable_only': only}
        for context, expected in (
                ({'github.event_name': 'pull_request'}, '12'), ({'github.event_name': 'merge_group'}, '12'),
                ({'github.event_name': 'push'}, '12'), (dispatch(True), '12'),
                ({'github.event_name': 'schedule', 'github.event.schedule': '23 1 * * *'}, '12'),
                # GitHub's own runners: every shard is a paid set-up there
                ({'github.event_name': 'schedule', 'github.event.schedule': '17 5 * * 1'}, '4'),
                (dispatch(False), '4'), (dispatch(False, 'macos'), '4'), (dispatch(True, 'both'), '4')):
            with self.subTest(context=context):
                self.assertEqual(self.evaluate(shards, context), expected)
        self.assertEqual(self.evaluate(shards, {'github.event_name': 'push', 'vars.CI_SHARDS': '6'}), '6')

    def test_only_a_new_run_of_the_same_pull_request_cancels_the_active_run(self):
        group = re.search(r'^  group: (.*)$', self.WORKFLOW, re.M)[1]
        cancel = re.search(r'^  cancel-in-progress: \$\{\{ (.*) \}\}$', self.WORKFLOW, re.M)[1]
        refs = [
            ('push', 'refs/heads/main', None, None, 'ci-refs/heads/main'),
            ('push', 'refs/tags/release-example', None, None, 'ci-refs/tags/release-example'),
            ('pull_request', 'refs/pull/42/merge', 42, None, 'ci-42'),
            ('merge_group', 'refs/heads/gh-readonly-queue/main/pr-42-abc', None, None,
             'ci-merge-group-refs/heads/gh-readonly-queue/main/pr-42-abc'),
            ('schedule', 'refs/heads/main', None, '23 1 * * *', 'ci-refs/heads/main-23 1 * * *'),
            ('workflow_dispatch', 'refs/heads/main', None, None, 'ci-refs/heads/main-manual'),
            ('workflow_dispatch', 'refs/heads/full-run/abc', None, None, 'ci-refs/heads/full-run/abc-manual'),
        ]
        for event, ref, pr, schedule, expected in refs:
            with self.subTest(event=event, ref=ref):
                context = {'github.event_name': event, 'github.ref': ref, 'github.event.pull_request.number': pr,
                           'github.event.schedule': schedule}
                self.assertEqual(self.render(group, context), expected)
                self.assertEqual(self.evaluate(cancel, context), event == 'pull_request')

    def test_the_priority_pool_keeps_prs_off_its_slots_and_falls_back(self):
        plan = self.job('plan')
        expression = ' '.join(re.search(r'\$\{\{ (.*?) \}\}', plan[plan.index('runs-on:'):], re.S)[1].split())
        for job in ('tests', 'impact'):
            self.assertIn('runs-on: *linux-runner', self.job(job))
        closing = ' '.join(re.search(r'runs-on: >-\s+\$\{\{ (.*?) \}\}', self.job('gate'), re.S)[1].split())
        self.assertIn('runs-on: &linux-runner', plan)
        shared, priority = ['self-hosted', 'linux', 'themachine-ci'], ['self-hosted', 'linux', 'themachine-ci-main']
        for event, ref, head, own, schedule, lane in (
            ('push', 'refs/heads/main', None, False, None, priority),
            ('push', 'refs/tags/release-example', None, False, None, priority),
            ('merge_group', 'refs/heads/gh-readonly-queue/main/pr-42-abc', None, False, None, priority),
            ('workflow_dispatch', 'refs/heads/full-run/abc', None, True, None, priority),
            # a trial never takes a reserved slot: one held them while a release's tests waited (2026-12-23)
            ('workflow_dispatch', 'refs/heads/topic', None, True, None, shared),
            ('workflow_dispatch', 'refs/heads/my-full-run/abc', None, True, None, shared),
            ('workflow_dispatch', 'refs/heads/topic', None, False, None, 'ubuntu-24.04'),
            ('pull_request', 'refs/pull/42/merge', 'topic', False, None, shared),
            ('pull_request', 'refs/pull/43/merge', 'contrib/new', False, None, 'ubuntu-24.04'),
            ('schedule', 'refs/heads/main', None, False, '23 1 * * *', shared),
            ('schedule', 'refs/heads/main', None, False, '17 5 * * 1', 'ubuntu-24.04'),
        ):
            with self.subTest(event=event, ref=ref, schedule=schedule):
                context = {'github.event_name': event, 'github.ref': ref, 'github.head_ref': head,
                           'inputs.own_runner': own, 'github.event.schedule': schedule}
                self.assertEqual(self.evaluate(expression, context), shared if lane == priority else lane)
                # The existing CI_PR_RUNNER override still controls both pools until the priority variable is set.
                context['vars.CI_PR_RUNNER'] = '"ubuntu-24.04"'
                self.assertEqual(self.evaluate(expression, context), 'ubuntu-24.04')
                context['vars.CI_PRIORITY_RUNNER'] = json.dumps(priority)
                self.assertEqual(self.evaluate(expression, context), priority if lane == priority else 'ubuntu-24.04')
                del context['vars.CI_PR_RUNNER']
                self.assertEqual(self.evaluate(expression, context), lane)
                self.assertEqual(self.evaluate(closing, context), lane)

        # a round's pull request, and the closing check of any of ours, take any free slot; a fork's never does, whatever
        # its branch is called
        ours, anywhere = 'Salesflare/TheMachine', ['self-hosted', 'linux', 'x64']
        for repo, head, shards, check in (
            (ours, 'batch/round-9', anywhere, anywhere),
            (ours, 'topic', shared, anywhere),
            (ours, 'my-batch/round-9', shared, anywhere),
            (ours, 'contrib/batch/round-9', 'ubuntu-24.04', 'ubuntu-24.04'),
            ('someone/TheMachine', 'batch/round-9', shared, shared),
            ('Salesflare/TheMachine-fork', 'batch/round-9', shared, shared),
            ('someone/TheMachine', 'topic', shared, shared),
            ('someone/TheMachine', 'contrib/new', 'ubuntu-24.04', 'ubuntu-24.04'),
            (None, 'batch/round-9', shared, shared),  # the fork is gone
        ):
            for lanes in ({}, {'vars.CI_PRIORITY_RUNNER': json.dumps(priority)}, {'vars.CI_PRIORITY_RUNNER': json.dumps(anywhere)}):
                with self.subTest(repo=repo, head=head, lanes=lanes):
                    context = {'github.event_name': 'pull_request', 'github.head_ref': head, 'inputs.own_runner': None,
                               'github.event.pull_request.head.repo.full_name': repo, **lanes}
                    self.assertEqual(self.evaluate(expression, context), shards)
                    self.assertEqual(self.evaluate(closing, context), check)
                    context['vars.CI_PR_RUNNER'] = '"ubuntu-24.04"'  # an outage of our servers
                    self.assertEqual((self.evaluate(expression, context), self.evaluate(closing, context)), ('ubuntu-24.04',) * 2)
        # nothing else of a pull request names a reserved slot
        self.assertEqual(len(re.findall(r'"x64"', self.WORKFLOW)), 2)
        self.assertNotIn('themachine-ci-main', self.WORKFLOW)

    def test_group_selection_and_guards_use_the_whole_group_diff(self):
        plan, tests = self.job('plan'), self.job('tests')
        self.assertRegex(self.WORKFLOW, r'\n  merge_group:\n    types: \[checks_requested\]')
        self.assertIn('git diff --name-only "$CHANGE_BASE" HEAD', plan)
        self.assertIn('--base "$CHANGE_BASE"', plan)
        self.assertIn('git diff --quiet "$CHANGE_BASE" HEAD -- claude-plugin .claude-plugin', tests)
        self.assertIn('CHANGE_BASE: *change-base', tests)
        expression = re.search(r'^ +CHANGE_BASE: &change-base \$\{\{ (.*) \}\}$', plan, re.M)[1]
        context = {'github.event_name': 'merge_group', 'steps.checks.outcome': 'success'}
        self.assertEqual(self.evaluate(expression, {**context, 'github.event.merge_group.base_sha': 'a' * 40}), 'a' * 40)
        self.assertEqual(self.evaluate(expression, {'github.event_name': 'pull_request'}), 'HEAD^1')
        plugin_if = re.search(r'The Claude plugin as Claude reads it[^\n]*\n(?: *#[^\n]*\n)+ *if: \$\{\{ (.*) \}\}', tests)[1]
        self.assertTrue(self.evaluate(plugin_if, context))

    def test_whitespace_in_an_earlier_group_commit_fails_the_plan(self):
        plan = self.job('plan')
        whitespace = re.search(r'Check whitespace\n(?: *#[^\n]*\n)+ *if: (.*)\n *run: (.*)', plan)
        self.assertTrue(self.evaluate(whitespace[1], {'github.event_name': 'merge_group'}))
        with tempfile.TemporaryDirectory() as folder:
            def git(*args):
                return subprocess.check_output(['git', '-c', 'user.name=Test', '-c', 'user.email=test@example.invalid',
                                                *args], cwd=folder, text=True).strip()

            git('init', '-q')
            git('commit', '-qm', 'base', '--allow-empty')
            base = git('rev-parse', 'HEAD')
            for name, line in (('earlier.txt', 'trailing \n'), ('later.txt', 'clean\n')):
                Path(folder, name).write_text(line, encoding='utf-8')
                git('add', name)
                git('commit', '-qm', name)
            for change_base, should_pass in ((base, False), ('HEAD^1', True)):
                result = subprocess.run(['bash', '-eo', 'pipefail', '-c', whitespace[2]], cwd=folder,
                                        env={**os.environ, 'CHANGE_BASE': change_base}, capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, should_pass, result.stdout + result.stderr)
                if not should_pass:
                    self.assertIn('earlier.txt:1: trailing whitespace.', result.stdout)

    def test_the_plan_lists_every_file_but_names_no_full_run(self):
        job = self.job('plan')
        self.assertIn("          PORTABLE_ONLY: ${{ inputs.portable_only || 'none' }}\n", job)
        # after the full-run marker is set, before it is written to the artifact scripts/ci_runs.py reads
        script = job[job.index('id: split'):]
        full, portable = script.rindex('marker=tested-full'), script.index('[ "$PORTABLE_ONLY" = none ] || marker=tested-portable')
        self.assertLess(full, portable)
        self.assertLess(portable, script.index('echo "$marker" > "$RUNNER_TEMP/tested"'))
        self.assertLess(portable, script.index('scripts/test_shards.py'))  # the shards are the full run's
        self.assertEqual(ci.PORTABLE, 'tested-portable')
        options = re.search(r'\n      portable_only:\n(?:        .*\n)+', self.WORKFLOW).group(0)
        self.assertIn('        default: none\n', options)
        self.assertIn('        options: [none, macos, windows, both, installs]\n', options)


class Merge(unittest.TestCase):
    def write(self, folder, name, data):
        path = Path(folder, name)
        with gzip.open(path, 'wt', encoding='utf-8') as sink:
            json.dump(data, sink)
        return path

    def test_the_shards_maps_add_up(self):
        one = {'commit': 'abc', 'tests': ['test_a.py', 'test_c.mjs'], 'known': ['x.py'], 'seconds': {'test_a.py': 3.0, 'test_c.mjs': 9.0},
               'files': {'x.py': {'f': [0], 'g': [0]}}, 'js_tests': [1],
               'js': {'dashboard/a.js': {'top': [1], 'funcs': [[0, 10, [1]]]}}}
        two = {'commit': 'abc', 'tests': ['test_b.py', 'test_d.mjs'], 'known': ['x.py', 'y.py'], 'seconds': {'test_b.py': 4.0},
               'files': {'x.py': {'f': [0]}, 'y.py': {'h': [0]}}, 'js_tests': [1],
               'js': {'dashboard/a.js': {'top': [1], 'funcs': [[0, 10, [1]], [20, 30, []]]}}}
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder, 'out.json.gz')
            impact.merge(out, [self.write(folder, 'p1.json.gz', one), self.write(folder, 'p2.json.gz', two)])
            with gzip.open(out, 'rt', encoding='utf-8') as source:
                got = json.load(source)
        tests = got['tests']
        self.assertEqual(tests, ['test_a.py', 'test_b.py', 'test_c.mjs', 'test_d.mjs'])
        ran = lambda ids: sorted(tests[i] for i in ids)
        self.assertEqual(got['commit'], 'abc')
        self.assertEqual(got['known'], ['x.py', 'y.py'])
        self.assertEqual(got['seconds'], {'test_a.py': 3.0, 'test_b.py': 4.0, 'test_c.mjs': 9.0})
        self.assertEqual(ran(got['files']['x.py']['f']), ['test_a.py', 'test_b.py'])
        self.assertEqual(ran(got['files']['x.py']['g']), ['test_a.py'])
        self.assertEqual(ran(got['files']['y.py']['h']), ['test_b.py'])
        self.assertEqual(ran(got['js_tests']), ['test_c.mjs', 'test_d.mjs'])
        part = got['js']['dashboard/a.js']
        self.assertEqual(ran(part['top']), ['test_c.mjs', 'test_d.mjs'])
        self.assertEqual([[a, b, ran(ids)] for a, b, ids in part['funcs']], [[0, 10, ['test_c.mjs', 'test_d.mjs']], [20, 30, []]])

    def test_build_keeps_each_files_time(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, 'passed').write_text('test_a.py\n', encoding='utf-8')
            Path(folder, 'seconds').write_text('test_a.py\t3.4\ntest_b.py\t7.0\n', encoding='utf-8')
            Path(folder, 'peaks').write_text('test_a.py\t812\n', encoding='utf-8')
            out = Path(folder, 'map.json.gz')
            impact.build(folder, out)
            with gzip.open(out, 'rt', encoding='utf-8') as source:
                got = json.load(source)
        self.assertEqual(got['tests'], ['test_a.py'])
        self.assertEqual(got['seconds'], {'test_a.py': 3.4, 'test_b.py': 7.0})
        self.assertEqual(got['peaks'], {'test_a.py': 812.0})


    def test_what_ran_only_while_starting_is_kept_apart(self):
        """setUp's calls ("s") and a page's load ("L"): the map keeps, per function, the tests that ran it only then."""
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, 'passed').write_text('test_a.py\ntest_b.py\ntest_c.mjs\n', encoding='utf-8')
            Path(folder, 'test_a.py.1.rec').write_text('x.py\tf\ts\nx.py\tg\ts\nx.py\tg\n', encoding='utf-8')
            Path(folder, 'test_b.py.2.rec').write_text('x.py\tf\n', encoding='utf-8')
            Path(folder, 'test_c.mjs.3.jsrec').write_text(
                'dashboard/a.js\t-1\t-1\t1\tL\ndashboard/a.js\t0\t10\t1\tL\ndashboard/a.js\t20\t30\t1\tL\n'
                'dashboard/a.js\t20\t30\t1\ndashboard/a.js\t40\t50\t0\tL\n', encoding='utf-8')
            out = Path(folder, 'map.json.gz')
            impact.build(folder, out)
            with gzip.open(out, 'rt', encoding='utf-8') as source:
                got = json.load(source)
            tests = got['tests']
            ran = lambda ids: sorted(tests[i] for i in ids)
            self.assertEqual(ran(got['files']['x.py']['f']), ['test_a.py', 'test_b.py'])
            self.assertEqual({q: ran(ids) for q, ids in got['setup']['x.py'].items()}, {'f': ['test_a.py']})  # g ran in a test too
            part = got['js']['dashboard/a.js']
            self.assertEqual(ran(part['top']), ['test_c.mjs'])
            self.assertEqual([[a, b, ran(ids)] for a, b, ids in part['funcs']], [[0, 10, ['test_c.mjs']], [20, 30, ['test_c.mjs']], [40, 50, []]])
            self.assertEqual([[a, b, ran(ids)] for a, b, ids in got['load']['dashboard/a.js']], [[0, 10, ['test_c.mjs']]])
            # merged with another shard's map, each test keeps what it ran only while starting
            other = {'commit': '', 'tests': ['test_d.py'], 'files': {'x.py': {'g': [0]}}, 'setup': {'x.py': {'g': [0]}},
                     'js': {}, 'load': {}}
            merged = Path(folder, 'merged.json.gz')
            impact.merge(merged, [out, self.write(folder, 'other.json.gz', other)])
            with gzip.open(merged, 'rt', encoding='utf-8') as source:
                got = json.load(source)
            ran = lambda ids: sorted(got['tests'][i] for i in ids)
            self.assertEqual({q: ran(ids) for q, ids in got['setup']['x.py'].items()}, {'f': ['test_a.py'], 'g': ['test_d.py']})
            self.assertEqual([[a, b, ran(ids)] for a, b, ids in got['load']['dashboard/a.js']], [[0, 10, ['test_c.mjs']]])

    def test_the_recorder_notes_what_setup_ran_apart(self):
        source = impact.HOOK_SOURCE % {'root': '/nowhere', 'out': '/nowhere'}
        compile(source, 'hook', 'exec')
        self.assertIn("'\\ts' if state['phase'] else ''", source)
        self.assertIn('mon.restart_events()', source)


class Room(unittest.TestCase):
    """scripts/test.py starts a file only while the shared runner's load and the slot's memory leave room, with one file always going."""

    def second(self, room, pending):
        """Another worker that asks for a file: (the thread, what it got, set when it did)."""
        got, started = [], threading.Event()
        thread = threading.Thread(target=lambda: (got.append(room.take(pending)), started.set()))
        thread.start()
        return thread, got, started

    def test_a_busy_runner_holds_back_all_but_one_file(self):
        load_now = [40.0]
        room, pending = runner.Room(1.5, cores=16, load=lambda: load_now[0], pause=0.01), ['a', 'b', 'c']
        self.assertEqual(room.take(pending), 'a')  # the first file always starts: the run keeps moving
        thread, got, started = self.second(room, pending)
        self.assertFalse(started.wait(0.1), 'load 40 on 16 cores: the second file waits')
        load_now[0] = 20.0
        self.assertTrue(started.wait(2), 'under 24: it starts')
        thread.join()
        self.assertEqual((got, room.running), (['b'], ['a', 'b']))
        self.assertGreater(room.held, 0)
        room.leave('a'), room.leave('b')
        load_now[0] = 99.0
        self.assertEqual(room.take(pending), 'c', 'nothing going: a file starts whatever the load')
        self.assertIsNone(room.take(pending))

    def test_a_slot_with_much_of_its_memory_in_use_starts_no_more_files(self):
        used = [3100]
        room, pending = runner.Room(0, memory=lambda: (used[0], 5120), pause=0.01), ['a', 'b']
        room.take(pending)  # one file always runs
        thread, got, started = self.second(room, pending)
        self.assertFalse(started.wait(0.1), 'over 60% of the slot: the second file waits')
        used[0] = 3000
        self.assertTrue(started.wait(2), 'under it: it starts')
        thread.join()
        self.assertEqual((len(room.running), room.held), (2, 0))
        self.assertGreater(room.held_memory, 0)

    def test_no_limit_unless_asked(self):
        room, pending = runner.Room(0, cores=16, load=lambda: 99.0, memory=lambda: None, expected=lambda name: 9000), list('abcdefgh')
        for _ in range(8):
            room.take(pending)
        self.assertEqual((len(room.running), room.held), (8, 0))

    def test_heavy_files_wait_and_light_ones_go_on_beside_them(self):
        peaks, took = {}, {'gateway': 1300, 'guards': 1000, 'history': 950, 'big': 4000}
        room = runner.Room(0, memory=lambda: (500, 5120), pause=0.01, expected=lambda name: took.get(name, 300), peaks=peaks)
        pending = ['gateway', 'guards', 'history', 'a', 'b', 'c', 'big']
        self.assertEqual([room.take(pending) for _ in range(3)], ['gateway', 'guards', 'history'])  # 3250 of the 3481 MB
        thread, got, started = self.second(room, pending)
        self.assertFalse(started.wait(0.05), 'a light one more would pass the share')
        room.leave('history')
        self.assertTrue(started.wait(2))
        thread.join()
        self.assertEqual(got + [room.take(pending), room.take(pending)], ['a', 'b', 'c'])  # 'big' stays, they pass it
        peaks['a'] = 900  # took more than expected already: counted from now on
        room.leave('b')
        self.assertFalse(room.fits('b', 5120))
        for name in ('gateway', 'guards', 'a', 'c'):
            self.assertFalse(room.fits('big', 5120))
            room.leave(name)
        self.assertEqual(room.take(pending), 'big')  # more than the share by itself: with nothing beside it

    def test_no_order_ever_passes_the_share(self):
        """A whole run with made-up peaks: every file runs once, together they stay under the share, and it isn't one by one."""
        import random
        dice = random.Random(7)
        for _ in range(20):
            took = {f'f{n}': dice.choice((150, 150, 250, 250, 300, 300, 500, 950, 1300, 2000)) for n in range(60)}
            room, pending, ran, most = runner.Room(0, memory=lambda: (0, 5120), expected=took.get), list(took), [], 0
            while pending or room.running:
                while pending and len(room.running) < 6 and (name := room.next(pending, 5120)):
                    pending.remove(name)
                    room.running.append(name)
                    ran.append(name)
                    self.assertLessEqual(sum(map(took.get, room.running)), 5120 * runner.Room.SHARE)
                    most = max(most, len(room.running))
                room.leave(dice.choice(room.running))
            self.assertEqual((sorted(ran), most), (sorted(took), 6))

    def test_a_heavy_file_gets_its_turn_while_lighter_ones_keep_fitting(self):
        for heavy in (3300, 4500):  # under the share, and more than it by itself
            room = runner.Room(0, memory=lambda: (0, 5120), pause=0.01, expected=lambda name, heavy=heavy: heavy if name == 'heavy' else 300)
            room.running.append('first')
            pending = ['heavy', *(f'light{n}' for n in range(40))]
            started = []
            while name := room.next(pending, 5120):
                pending.remove(name)
                started.append(name)
                room.running.append(name)
                room.leave(room.running[0])  # one ends each time one starts: something light would always fit
            self.assertEqual(started, [f'light{n}' for n in range(runner.Room.PASSES)])
            room.leave(room.running[0])
            self.assertEqual(room.take(pending), 'heavy')

    def test_one_gateway_at_a_time_whatever_it_takes(self):
        room, pending = runner.Room(0, memory=lambda: None, alone=frozenset({'g1', 'g2'})), ['g1', 'g2', 'a']
        self.assertEqual([room.take(pending), room.take(pending)], ['g1', 'a'])
        room.leave('g1')
        self.assertEqual(room.take(pending), 'g2')
        self.assertEqual([name for name in runner.GATEWAYS if not (ROOT / 'tests' / name).exists()], [])

    def test_ci_sets_it_on_the_self_hosted_runner(self):
        workflow = (ROOT / '.github' / 'workflows' / 'ci.yml').read_text(encoding='utf-8')
        self.assertIn("THE_MACHINE_TEST_LOAD: ${{ runner.environment == 'self-hosted' && '2' || '' }}", workflow)



class Memory(unittest.TestCase):
    """scripts/test_memory.py: what each file takes at its most, measured and written down."""

    def test_a_files_programs_count_together_at_their_most(self):
        now = [[('test_a.py', 200), ('test_a.py', 900), ('test_b.mjs', 300), ('', 50)], [('test_a.py', 100), ('test_b.mjs', 350)]]
        watch = memory.Watch(lambda: now.pop(0))
        watch.look(), watch.look()
        self.assertEqual(watch.peaks, {'test_a.py': 1100, 'test_b.mjs': 350})

    def test_a_file_nobody_measured_counts_as_a_big_one_of_the_others(self):
        expected = memory.Expected({'test_a.py': 1300})
        self.assertEqual([expected(name) for name in ('test_a.py', 'test_new.py', 'test_new_dashboard.mjs')], [1300, memory.OTHERS['.py'], memory.OTHERS['.mjs']])

    def test_the_numbers_are_written_down_from_the_maps(self):
        with tempfile.TemporaryDirectory() as folder:
            kept, maps = Path(folder, 'kept.json'), []
            kept.write_text('{"test_release.py": 700, "test_gone.py": 900, "test_test_shards.py": 800}', encoding='utf-8')
            for n, peaks in enumerate(({'test_architecture.py': 800, 'test_test_shards.py': 90}, {'test_architecture.py': 840.4, 'test_portable.py': 699})):
                maps.append(Path(folder, f'{n}.json.gz'))
                with gzip.open(maps[-1], 'wt', encoding='utf-8') as sink:
                    json.dump({'peaks': peaks}, sink)
            self.assertEqual(memory.write(maps, kept), {'test_architecture.py': 840, 'test_release.py': 700})
            self.assertEqual(json.loads(kept.read_text(encoding='utf-8')), {'test_architecture.py': 840, 'test_release.py': 700})

    def test_the_numbers_kept_are_of_files_that_are_there(self):
        known = memory.Expected().known
        self.assertEqual([name for name in known if not (ROOT / 'tests' / name).exists()], [])
        self.assertTrue(all(isinstance(mb, int) and mb >= memory.HEAVY for mb in known.values()))


class ScratchHome(unittest.TestCase):
    """scripts/test.py's folder for a run: something a test left running must not fail a run whose tests passed."""

    def run_with(self, seconds, busy):
        """What is printed when a program a test left keeps its folder for `busy` seconds after the run. While it runs the removal
        fails as it does when a file comes back in between (a real writer lost that race on a busy server now and then)."""
        said, remove = io.StringIO(), shutil.rmtree

        def held(home, *args, **kwargs):
            if left.poll() is None:
                raise OSError(errno.ENOTEMPTY, 'Directory not empty', home)
            return remove(home, *args, **kwargs)
        with tempfile.TemporaryDirectory() as cache, contextlib.redirect_stdout(said):
            with patch.object(runner.shutil, 'rmtree', held), runner.scratch_home(cache, seconds) as home:
                os.mkdir(os.path.join(home, 'test_left.py'))
                left = subprocess.Popen([sys.executable, '-c', 'import sys, time; time.sleep(float(sys.argv[1]))', str(busy)], env={**os.environ, 'HOME': home})
                self.addCleanup(left.wait)
                self.addCleanup(left.kill)
            there = os.path.exists(home)
            left.kill()
            left.wait()
        return said.getvalue(), there

    def test_nothing_left(self):
        said = io.StringIO()
        with tempfile.TemporaryDirectory() as cache, contextlib.redirect_stdout(said):
            with runner.scratch_home(cache) as home:
                Path(home, 'test_a.py').mkdir()
            self.assertFalse(os.path.exists(home))
        self.assertEqual(said.getvalue(), '')

    def test_a_failure_still_comes_through(self):
        with tempfile.TemporaryDirectory() as cache:
            with self.assertRaises(KeyError), runner.scratch_home(cache) as home:
                raise KeyError('x')
            self.assertFalse(os.path.exists(home))

    @unittest.skipUnless(sys.platform == 'linux', 'reads /proc')
    def test_a_program_that_keeps_writing_is_named(self):
        said, _ = self.run_with(1, 60)
        self.assertIn('test_left.py', said)
        self.assertIn(sys.executable, said)

    @unittest.skipUnless(sys.platform == 'linux', 'reads /proc')
    def test_a_program_that_stops_in_time(self):
        said, there = self.run_with(20, 1)
        self.assertFalse(there)
        self.assertNotIn('still there', said)


@unittest.skipUnless(sys.platform == 'linux', 'reads /proc')
class Limit(unittest.TestCase):
    """A test file that waits stops at its limit; one that is still computing, on a full runner, gets the limit once more."""

    def run_for(self, code, computing):  # said here: how much CPU a loop gets on a full runner is anyone's guess
        with tempfile.TemporaryDirectory() as folder, patch.object(runner, 'computing', return_value=computing):
            return runner.execute([sys.executable, '-c', code], dict(os.environ), 2, Path(folder))[:2]

    def test_waiting_stops_and_computing_goes_on(self):
        self.assertEqual(self.run_for('import time; time.sleep(60)', False), (False, '\nTimed out after 2 s'))
        self.assertEqual(self.run_for('import time; time.sleep(2.5)', True), (True, ''))

    def test_computing_without_end_stops_too(self):
        self.assertEqual(self.run_for('import time; time.sleep(60)', True), (False, '\nTimed out after 4 s'))

    @unittest.skipUnless(sys.platform == 'linux', 'read from /proc')
    def test_computing_is_a_quarter_of_the_limit_in_cpu(self):
        used = sum(os.times()[:4])
        self.assertTrue(runner.computing(os.getpid(), used))
        self.assertFalse(runner.computing(os.getpid(), used * 4 + 400))
        self.assertFalse(runner.computing(0, 1))  # no such process


if __name__ == '__main__':
    unittest.main()
