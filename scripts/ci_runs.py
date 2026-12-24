#!/usr/bin/env python3
"""What each run of CI's tests (.github/workflows/ci.yml) proved, for main's runs and scripts/release.py.

A push to main runs only the tests the change needs since the newest commit under it whose full run passed (the
"base"), so it never repeats what is proven already; the nightly run, a manual run and a run whose selection needs
everything run every test. The plan job of each such run names an artifact after what it ran:

  tested-full          every test file
  tested-since-<sha>   the files scripts/test_select.py picks for everything changed since <sha>, a commit whose
                       full run passed
  tested-portable      a manual run of the macOS or Windows tests alone (portable_only): no Linux tests, so it proves
                       no commit, whatever it ran

A passed tested-since-<sha> run is main's green or red signal: every test passed on <sha>, and every test the
selection says the changes since then can break passed on this one. A release needs more (scripts/release.py): a
passed tested-full run on its exact commit, since a dependency the selection missed must never reach one. A run from
before these names ran every test, so a run without one counts as full.

A merge group whose content a pull request's run just tested doesn't test it again (reuse). The pull request's plan job
names an artifact after the exact content (git's hash of its merge commit's whole tree and of main's under it) and the
test files it ran; the merge group looks for that name. Anything that isn't certain runs the tests. It proves nothing
for a release: a pull request's run never counts as a full run on main.

scripts/ci_runs.py base SHA   the newest commit under SHA (or SHA itself) whose full run passed; nothing when none
scripts/ci_runs.py content BASE SPLIT FULL            the artifact's name for HEAD on BASE, with the test files in SPLIT
scripts/ci_runs.py reuse BASE SPLIT FULL BOX CHANGED  the passed pull request run that tested the same; nothing when none
scripts/ci_runs.py gate PLAN TESTS SHARDS   the one check main's rules require: exit 0 when the plan job and every shard
                                            passed (each job's result as GitHub's API names it)"""
from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
REPO = 'Salesflare/TheMachine'
# PR and merge-group runs are not full-run proof for main. Their selection can be narrower even at the same SHA.
MAIN_RUN = ('push', 'schedule', 'workflow_dispatch')
FULL = 'tested-full'
PORTABLE = 'tested-portable'
SINCE = re.compile(r'tested-since-([0-9a-f]{40})')


def _default_api(path):
    spec = importlib.util.spec_from_file_location('test_impact', ROOT / 'scripts' / 'test_impact.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    import os
    return json.loads(module._api(path, os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')))


def marker(run, api=_default_api):
    """'full', 'portable', the base commit's sha, or None: what a run names in its artifacts that it tests. A run
    still going has none until its plan job is done."""
    names = [a.get('name', '') for a in api(f'repos/{REPO}/actions/runs/{run["id"]}/artifacts?per_page=100').get('artifacts', [])]
    for name in names:
        if found := SINCE.fullmatch(name):
            return found.group(1)
        if name == FULL:
            return 'full'
        if name == PORTABLE:
            return 'portable'
    return None


def tested(run, api=_default_api):
    """'full', 'portable' or the base commit's sha: what a finished run tested, from its artifacts' names."""
    return marker(run, api) or 'full'


def testing_full(run, api=_default_api):
    """Whether a run still going tests every file: the nightly and manual runs do, a push says so in its marker. A
    manual macOS or Windows run alone says it is none (portable)."""
    found = marker(run, api)
    if found is not None:
        return found == 'full'
    return run['event'] in ('schedule', 'workflow_dispatch')


def passed_full(sha, api=_default_api):
    """Whether a full run passed on exactly this commit."""
    runs = api(f'repos/{REPO}/actions/workflows/ci.yml/runs?head_sha={sha}&status=success&per_page=30').get('workflow_runs', [])
    return any(r['event'] in MAIN_RUN and r['conclusion'] == 'success' and tested(r, api) == 'full' for r in runs)


def is_ancestor(old, new):
    return subprocess.run(['git', 'merge-base', '--is-ancestor', old, new], cwd=ROOT, capture_output=True).returncode == 0


def base(head, api=_default_api, ancestor=is_ancestor, pages=3):
    """The newest commit at or under head whose full run passed, or None (then everything runs)."""
    for page in range(1, pages + 1):
        runs = api(f'repos/{REPO}/actions/workflows/ci.yml/runs?status=success&per_page=100&page={page}').get('workflow_runs', [])
        for run in runs:
            if run['event'] in MAIN_RUN and run['conclusion'] == 'success' and ancestor(run['head_sha'], head) \
                    and tested(run, api) == 'full':
                return run['head_sha']
        if len(runs) < 100:
            break
    return None


# What decides which tests run, how, and what a run says it tested. A merge group that changes any of it tests everything
# it picked itself: the pull request's run used the changed version. Starts of names, never a whole file name: the test
# selection takes that for a use of the file, and with release.py and the installer above this one, a changed test then
# picked 804 files instead of 29.
MACHINERY = ('.github/', 'scripts/ci_', 'scripts/test')
REUSE_FOR = 24 * 3600  # seconds: some tests depend on the day
REQUIRED = 'tests (3.12, 24.22.1, 2026.11.2)'  # the gate job's name (ci.yml)
SHARD = re.compile(r'tests \([\w., ]+, shard (\d+)\)')


def content(tree, base_tree, split, full):
    """The name of the artifact that says: these test files, on exactly this content, on exactly this main. tree,
    base_tree: git's hashes of everything in the commit and in main under it. split: {shard: its files}."""
    if not all(re.fullmatch(r'[0-9a-f]{40}', t) for t in (tree, base_tree)):
        raise ValueError('not a tree hash')
    files = sorted(name for shard in split.values() for name in shard.split())
    if not files:
        raise ValueError('no test files')
    return f'tested-tree-{tree}-{base_tree}-' + ('full' if full else hashlib.sha256('\n'.join(files).encode()).hexdigest())


def when(stamp):
    return dt.datetime.fromisoformat(stamp.replace('Z', '+00:00')).timestamp()


def same_tests(run, jobs, box, named_at, now):
    """Why this run of a pull request does not prove its content, or None when it does: every shard and the required
    check passed, on our own runners. jobs: GitHub's answer with the latest attempt of each job. named_at: when the
    artifact was made. That must be during the plan job that counts now: a run started again may pick other tests, and
    the artifact of its first attempt stays."""
    listed = jobs['jobs']
    if (run['event'], run['path'], run['status'], run['conclusion']) != ('pull_request', '.github/workflows/ci.yml', 'completed', 'success'):
        return f'it is a {run["event"]} run of {run["path"]}, {run["status"]}, {run["conclusion"]}'
    if run['repository']['full_name'] != REPO or run['head_repository']['full_name'] != REPO or run['head_branch'].startswith('contrib/'):
        return 'its branch is not one of ours'
    if jobs['total_count'] != len(listed):
        return 'not every job is listed'
    by_name = {}
    for job in listed:
        by_name.setdefault(job['name'], []).append(job)
    others = ('plan', REQUIRED, 'box', 'impact', 'nightly-alert')
    shards = [job for job in listed if job['name'] not in others and not job['name'].startswith(('portable (', 'clean-install'))]
    numbers = [SHARD.fullmatch(job['name']) for job in shards]
    if not shards or None in numbers or sorted(int(n[1]) for n in numbers) != list(range(1, len(shards) + 1)):
        return 'its shards are not all there'
    for name in ('plan', REQUIRED):
        if len(by_name.get(name, [])) != 1:
            return f'no single {name} job'
    for job in [*by_name['plan'], *by_name[REQUIRED], *shards]:
        if (job['status'], job['conclusion']) != ('completed', 'success'):
            return f'{job["name"]}: {job["conclusion"]}'
        if 'self-hosted' not in job['labels'] or job['runner_group_name'] != 'themachine-ci':
            return f'{job["name"]} did not run on our runners'
    plan = by_name['plan'][0]
    if not when(plan['started_at']) <= when(named_at) <= when(plan['completed_at']):
        return 'its name is from another attempt'
    if not 0 <= now - when(plan['started_at']) <= REUSE_FOR:
        return 'it is over a day old'
    if box and [job['conclusion'] for job in by_name.get('box', [])] != ['success']:
        return 'the box has no pass'
    return None


def reuse(tree, base_tree, split, full, box, changed, api=_default_api, now=None, say=lambda line: None):
    """The page of a passed pull request run that ran at least these test files on exactly this content, or None. A
    full run holds every test file; a run of a selection counts only for the very same one."""
    if found := next((path for path in changed if path.startswith(MACHINERY)), None):
        return say(f'{found} changed: how tests run is part of this change')
    now = now or dt.datetime.now(dt.timezone.utc).timestamp()
    for name in dict.fromkeys((content(tree, base_tree, split, True), content(tree, base_tree, split, full))):
        for artifact in api(f'repos/{REPO}/actions/artifacts?name={name}&per_page=30')['artifacts']:
            if artifact['name'] != name or artifact['expired']:
                continue
            run = api(f'repos/{REPO}/actions/runs/{artifact["workflow_run"]["id"]}')
            jobs = api(f'repos/{REPO}/actions/runs/{run["id"]}/jobs?filter=latest&per_page=100')
            why = same_tests(run, jobs, box, artifact['created_at'], now)
            if why is None:
                return run['html_url']
            say(f'{run["html_url"]} does not count: {why}')
    return say('no passed run of the same tests on the same content')


def tree_of(commit):
    return subprocess.run(['git', 'rev-parse', '--verify', f'{commit}^{{tree}}'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def gate(plan, tests, shards):
    """(passed, why) for a run's tests: the plan job passed and so did every shard (GitHub sums a matrix's results:
    success only when each one succeeded). Skipped shards pass only when the plan picked no tests (shards '[]')."""
    if plan != 'success':
        return False, f'the plan job: {plan or "no result"}'
    if tests == 'success':
        return True, 'every shard passed'
    if tests == 'skipped' and (shards or '').strip() == '[]':
        return True, 'no tests needed'
    return False, f'the shards: {tests or "no result"}'


def main(argv):
    if argv[:1] == ['gate'] and len(argv) == 4:
        passed, why = gate(*argv[1:])
        print(why)
        return 0 if passed else 1
    if (argv[:1], len(argv)) in ((['content'], 4), (['reuse'], 6)):
        command, base_commit, split, full = argv[:4]
        here = tree_of('HEAD'), tree_of(base_commit), json.loads(Path(split).read_text(encoding='utf-8')), full == 'true'
        if command == 'content':
            print(content(*here))
            return 0
        try:
            changed = Path(argv[5]).read_text(encoding='utf-8').splitlines()
            if not changed:
                raise ValueError('no list of changed files')
            found = reuse(*here, argv[4] == 'true', changed, say=lambda line: print(line, file=sys.stderr))
        except Exception as error:  # anything that goes wrong: the tests run
            print(f'nothing to reuse: {type(error).__name__}: {error}', file=sys.stderr)
            found = None
        print(found or '')
        return 0
    if argv[:1] == ['base'] and len(argv) == 2:
        head = subprocess.run(['git', 'rev-parse', argv[1]], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        try:
            found = base(head)
        except Exception as error:  # anything that goes wrong: no base, so everything runs
            print(f'no base: {error}', file=sys.stderr)
            found = None
        print(found or '')
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
