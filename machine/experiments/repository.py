"""An approved experiment's change to the owner's own repository, from the approved patch to its merge on GitHub.

Nothing here starts before the owner's press (ledger.approve: the state `landing`), because a pushed branch alone can run
CI or a preview. Then, in this order, each once and each with a receipt (ledger.claim, ledger.receipt):

    push    the approved patch on the approved commit, as one commit on a new branch of its own
    open    a pull request with it; its words are code's, never a model's
    merge   that exact commit, the way the repository merges (squash, a merge commit, its merge queue), once its checks passed

Every step looks at GitHub first and acts only when the thing isn't there yet, so one that was cut off is found again,
never done twice. The commit is the same whenever it is built (its dates are the approval's). What ends it (`Halt`): the change
no longer applies, a file it touches changed since the approved commit (`still`), a check fails, somebody else changed the branch
or closed it, the repository only rebases. When other files changed it lands on top of them, as the to-do said. It is
never forced: a needed review is waited for, protection is never passed by, and the patch is never made to fit.

GitHub takes the commit to merge, not the code it expects under it, so a change to the same file in the moment between the
last look and the merge can't be kept out. It is found right after: what landed is read back, and must be exactly the approved
patch on files as they were approved, else nothing is measured and the owner is told.

Git runs without a checkout, so nothing of the repository (hooks, filters, scripts) runs on this computer. Only text
files; no links, submodules, dot files or CI settings (`checked`)."""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import tempfile

import timeutil

REPO = re.compile(r'(?!-)[A-Za-z0-9-]{1,39}/(?!\.{1,2}$)[A-Za-z0-9._-]{1,100}')
SHA = re.compile(r'[0-9a-f]{40}')
FIELDS = {'repo', 'into', 'base', 'patch'}  # a design's `code`: the repository, its branch, the commit the patch was made on, the patch
# Settings a build or a deployment reads, in any folder; dot files and dot folders (.github, .husky, .gitmodules) are refused as a whole
SETTINGS = {'jenkinsfile', 'azure-pipelines.yml', 'azure-pipelines.yaml', 'bitbucket-pipelines.yml', 'lefthook.yml', 'lefthook.yaml', 'netlify.toml',
            'vercel.json', 'wrangler.toml', 'wrangler.json', 'wrangler.jsonc', 'cloudbuild.yaml', 'appveyor.yml', 'codeowners'}
SETTLE = dt.timedelta(minutes=10)  # a push's checks may take this long to appear
PATIENCE = dt.timedelta(days=14)  # for a review, slow checks, or GitHub that doesn't answer


class Halt(Exception):
    """It can't go on, for this reason (results.HALTED says it): the change needs a new proposal and a new press."""


class Wait(Exception):
    """Not yet: looked at again at the next step."""


def valid(code):
    """A design's code, or ValueError."""
    if not isinstance(code, dict) or set(code) != FIELDS or not all(isinstance(v, str) for v in code.values()):
        raise ValueError('code says its repo, branch, commit and patch')
    if not REPO.fullmatch(code['repo']) or not SHA.fullmatch(code['base']) or not re.fullmatch(r'(?![-/.])(?!.*(?:\.\.|//|@\{|\.lock$))[\w./-]{1,100}', code['into']):
        raise ValueError('that isn’t a repository, a branch and a commit')
    if not code['patch'].startswith('diff --git ') or not code['patch'].endswith('\n'):
        raise ValueError('that isn’t a patch')
    return code


def checked(changes):
    """[(old mode, new mode, path)] of a patch, or Halt: only plain text files a page is made of."""
    if not changes:
        raise Halt('patch')
    for old, new, path in changes:
        parts = path.casefold().split('/')
        if new not in ('100644', '000000') and new != old or '120000' in (old, new) or '160000' in (old, new):
            raise Halt('files')
        if any(p.startswith('.') or not p or p != p.strip(' .') for p in parts) or parts[-1] in SETTINGS or re.search(r'[\x00-\x1f\\:"]', path):
            raise Halt('files')
    return changes


class Hub:
    """GitHub for one repository, as the `gh` signed in here (connectors/github.py), and git without a checkout."""

    def __init__(self, config, repo):
        self.gh, self.repo, self.url = config.get('gh') or 'gh', repo, f'https://github.com/{repo}.git'

    def api(self, path, method='GET', missing=None, **fields):
        """The answer; `missing` for a 404. Wait for whatever may pass."""
        try:
            done = subprocess.run([self.gh, 'api', '--method', method, path, *(['--input', '-'] if fields else [])], input=json.dumps(fields) if fields else None,
                                  capture_output=True, text=True, timeout=60)
        except (OSError, subprocess.TimeoutExpired):
            raise Wait('github') from None
        if done.returncode:
            if missing is not None and 'HTTP 404' in done.stderr:
                return missing
            raise Wait('github')
        try:
            return json.loads(done.stdout or 'null')
        except ValueError:
            raise Wait('github') from None

    def of(self, path, **more):
        return self.api(f'repos/{self.repo}/{path}'.rstrip('/'), **more)

    def git(self, folder, *args, feed=None, env=()):
        """Git in a bare folder of our own: no settings of this computer or the repository, no hooks, no prompt."""
        clean = {k: os.environ[k] for k in ('PATH', 'HOME', 'XDG_CONFIG_HOME', 'GH_CONFIG_DIR', 'GH_TOKEN', 'GITHUB_TOKEN', 'DBUS_SESSION_BUS_ADDRESS', 'SSL_CERT_FILE') if k in os.environ}
        clean.update(GIT_DIR=folder, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1', GIT_TERMINAL_PROMPT='0', LC_ALL='C', **dict(env))
        helper = '!' + json.dumps(self.gh) + ' auth git-credential'
        return subprocess.run(['git', '-c', 'core.hooksPath=' + os.devnull, '-c', 'credential.helper=', '-c', 'credential.helper=' + helper, *args],
                              input=feed, capture_output=True, env=clean, cwd=folder, timeout=300)

    def fetch(self, folder, commit):
        if self.git(folder, 'cat-file', '-e', commit + '^{commit}').returncode and \
                self.git(folder, 'fetch', '-q', '--no-tags', '--depth=2', self.url, commit).returncode:
            raise Wait('fetch')

    def patch_id(self, folder, before, after):
        """What a change is, whatever lines it moved to: every added and removed character counts, spaces too."""
        diff = self.git(folder, 'diff', '--no-ext-diff', '--no-textconv', '--no-renames', '--full-index', before, after)
        said = self.git(folder, 'patch-id', '--verbatim', feed=diff.stdout).stdout.split()
        if diff.returncode or not said:
            raise Wait('git')
        return said[0].decode()


def built(hub, folder, code, branch, title, at):
    """(commit, patch id, the files it touches): the approved patch on the approved commit, the same commit every time it is built."""
    hub.git(folder, 'init', '-q', '--bare', folder)
    hub.fetch(folder, code['base'])
    index = {'GIT_INDEX_FILE': os.path.join(folder, 'approved-index')}
    if hub.git(folder, 'read-tree', code['base'], env=index).returncode:
        raise Wait('git')
    if hub.git(folder, 'apply', '--cached', '--whitespace=nowarn', '-', feed=code['patch'].encode(), env=index).returncode:
        raise Halt('patch')
    raw = hub.git(folder, 'diff-index', '--cached', '--raw', '-z', '--no-renames', code['base'], env=index).stdout.decode('utf-8', 'surrogateescape').split('\0')
    touched = [path for *_, path in checked([(head.split()[0][1:], head.split()[1], path) for head, path in zip(raw[::2], raw[1::2])])]
    if any(line.startswith(b'-\t') for line in hub.git(folder, 'diff-index', '--cached', '--numstat', '--no-renames', code['base'], env=index).stdout.splitlines()):
        raise Halt('files')  # not text
    tree = hub.git(folder, 'write-tree', env=index).stdout.decode().strip()
    who = {f'GIT_{r}_{k}': v for r in ('AUTHOR', 'COMMITTER') for k, v in (('NAME', 'The Machine'), ('EMAIL', 'noreply@themachine.computer'), ('DATE', at))}
    commit = hub.git(folder, 'commit-tree', tree, '-p', code['base'], '-F', '-', feed=f'{title}\n\nExperiment {branch}\n'.encode(), env=who).stdout.decode().strip()
    if not SHA.fullmatch(commit):
        raise Wait('git')
    return commit, hub.patch_id(folder, code['base'], commit), touched


def same(hub, folder, base, now, touched):
    """Whether every file the patch touches is in `now` as it was approved: not changed, renamed, deleted or new."""
    said = hub.git(folder, '--literal-pathspecs', 'diff', '--quiet', '--no-ext-diff', '--no-textconv', '--no-renames', base, now, '--', *touched).returncode
    if said not in (0, 1):
        raise Wait('git')
    return not said


def still(hub, folder, code, touched):
    """Halt when a file the patch touches changed in the repository since the approved commit."""
    now = ((hub.of(f"git/ref/heads/{code['into']}", missing={}) or {}).get('object') or {}).get('sha')
    if not now:
        raise Halt('moved')
    hub.fetch(folder, now)
    if not same(hub, folder, code['base'], now, touched):
        raise Halt('moved')


def pull(hub, branch):
    """The pull request from our branch, or None."""
    owner = hub.repo.partition('/')[0]
    found = [p for p in hub.of(f'pulls?state=all&per_page=100&head={owner}:{branch}') if (p.get('head') or {}).get('ref') == branch]
    return hub.of(f"pulls/{found[0]['number']}") if found else None


def checks(hub, commit, pushed):
    """Nothing when every check of the commit passed; Halt or Wait otherwise."""
    runs = hub.of(f'commits/{commit}/check-runs?per_page=100')
    said = [(r['status'] == 'completed', r.get('conclusion') in ('success', 'neutral', 'skipped')) for r in runs.get('check_runs') or ()]
    said += [(s['state'] != 'pending', s['state'] == 'success') for s in hub.of(f'commits/{commit}/status').get('statuses') or ()]
    if any(done and not good for done, good in said):
        raise Halt('checks')
    if runs.get('total_count', 0) > 100 or not all(done for done, _ in said) or not said and timeutil.clock() < pushed + SETTLE:
        raise Wait('checks')


def queue(hub, into):
    """Whether this branch takes merges only through a merge queue."""
    owner, name = hub.repo.split('/')
    said = hub.api('graphql', method='POST', query='query($o:String!,$n:String!,$b:String!){repository(owner:$o,name:$n){mergeQueue(branch:$b){id}}}',
                   variables={'o': owner, 'n': name, 'b': into})
    return bool((((said or {}).get('data') or {}).get('repository') or {}).get('mergeQueue'))


def way(hub, into):
    """How this repository merges: its queue, a squash or a merge commit."""
    if queue(hub, into):
        return 'queue'
    allowed = hub.of('')
    how = 'squash' if allowed.get('allow_squash_merge') else 'merge' if allowed.get('allow_merge_commit') else None
    if not how:
        raise Halt('rebase')
    return how


def merge(hub, found, commit, how, title):
    """Ask GitHub to merge exactly this commit."""
    if how == 'queue':
        hub.api('graphql', method='POST', query='mutation($p:ID!,$c:GitObjectID!){enqueuePullRequest(input:{pullRequestId:$p,expectedHeadOid:$c}){clientMutationId}}',
                variables={'p': found['node_id'], 'c': commit})
        return
    hub.of(f"pulls/{found['number']}/merge", method='PUT', sha=commit, merge_method=how, commit_title=f"{title} (#{found['number']})")


def deployed(hub, commit):
    """Whether GitHub was told that exactly this commit is live. No word of it: the owner says when it is (It's live)."""
    for d in hub.of(f'deployments?sha={commit}&per_page=20'):
        if d.get('sha') == commit and (d.get('production_environment') or re.match('prod', str(d.get('environment') or ''), re.I)):
            said = hub.of(f"deployments/{d['id']}/statuses?per_page=1")
            if said and said[0].get('state') == 'success':
                return True
    return False


def land(hub, row, claim, receipt, have):
    """As far as this experiment can go now: the merged commit. Raises Wait or Halt. `claim(step)` raises when it may not
    be done any more (stopped, paused); `have` holds the receipts so far."""
    code, title, branch = row['design']['code'], row['design']['title'], branch_of(row)
    if have.get('landed'):
        return have['landed']['commit']
    if timeutil.clock() > dt.datetime.fromisoformat(row['approved_at']) + PATIENCE:
        raise Halt('slow')
    with tempfile.TemporaryDirectory(prefix='experiment-') as folder:
        commit, approved, touched = built(hub, folder, code, branch, title, row['approved_at'])
        found = pull(hub, branch)
        if not (found and found.get('merged')):
            still(hub, folder, code, touched)
        if not found:
            there = hub.of(f'git/ref/heads/{branch}', missing={})
            if not there:
                claim('push')
                if hub.git(folder, 'push', '-q', hub.url, f'{commit}:refs/heads/{branch}').returncode:
                    raise Wait('push')
            elif there['object']['sha'] != commit:
                raise Halt('changed')
            receipt('push', commit=commit, branch=branch)
            claim('open')
            found = hub.of('pulls', method='POST', title=title, head=branch, base=code['into'], body='An experiment from The Machine, approved by its owner. It merges by itself once the checks pass.')
        receipt('open', repo=hub.repo, number=found['number'], url=found['html_url'])
        if found['head']['sha'] != commit or found['base']['ref'] != code['into']:
            raise Halt('changed')
        if not found.get('merged'):
            if found['state'] != 'open':
                raise Halt('closed')
            if found.get('mergeable') is False:
                raise Halt('conflict')
            checks(hub, commit, dt.datetime.fromisoformat(have['push']['at']) if have.get('push') else dt.datetime.fromisoformat(row['approved_at']))
            state = found.get('mergeable_state')
            if state == 'behind':  # it only takes a branch with its newest code: another commit than the approved one
                raise Halt('behind')
            if state not in ('clean', 'has_hooks', 'unstable') and not (state == 'blocked' and queue(hub, code['into'])):
                raise Wait('review' if state == 'blocked' else 'github')
            how = way(hub, code['into'])
            still(hub, folder, code, touched)  # the last look: only the owner's stop comes between this and the merge
            claim('merge')
            merge(hub, found, commit, how, title)
            found = hub.of(f"pulls/{found['number']}")
            if not found.get('merged'):
                raise Wait('merge')
        landed = str(found.get('merge_commit_sha') or '')
        if not SHA.fullmatch(landed):
            raise Wait('github')
        hub.fetch(folder, landed)
        if not same(hub, folder, code['base'], landed + '^1', touched):
            raise Halt('raced')
        if hub.patch_id(folder, landed + '^1', landed) != approved:
            raise Halt('other')
        receipt('landed', commit=landed, patch=approved)
        return landed


def branch_of(row):
    return 'machine/' + row['id'].replace('_', '-')[:19]


def close(hub, number):
    """An experiment that ended before its merge leaves no pull request open."""
    if hub.of(f'pulls/{number}').get('state') == 'open':
        hub.of(f'pulls/{number}', method='PATCH', state='closed')
