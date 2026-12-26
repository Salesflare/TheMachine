"""An approved experiment's change to the owner's own repository, from the approved patch to its merge on GitHub.

Nothing here starts before the owner's press (ledger.approve: the state `landing`), because a pushed branch alone can run
CI or a preview. Then, in this order, each once and each with a receipt (ledger.claim, ledger.receipt):

    push    the approved patch on the approved commit, as one commit on a new branch of its own
    open    a pull request with it; its words are code's, never a model's
    merge   that exact commit, the way the repository merges (squash or a merge commit), once its checks passed. A repository with a
            merge queue is left to its owner: a queued merge can land long after a stop

Every step looks at GitHub first and acts only when the thing isn't there yet, so one that was cut off is found again,
never done twice. The commit is the same whenever it is built (its dates are the approval's). What ends it (`Halt`): the change
no longer applies, a file it touches changed since the approved commit or was set back behind it (`still`), a check fails, somebody else changed the branch
or closed it, the repository only rebases. When other files changed it lands on top of them, as the to-do said. It is
never forced: a needed review is waited for, protection is never passed by, and the patch is never made to fit.

GitHub takes the commit to merge, not the code it expects under it, so a change to the same file in the moment between the
last look and the merge can't be kept out. It is found right after: what landed is read back, and must be exactly the approved
patch on files as they were approved, else nothing is measured and the owner is told.

The approval is of one repository by GitHub's own number for it (`here`), so one that was renamed, moved or made anew under that
name is another. Where the pull request goes is read again right before the merge (`ours`).

Git runs without a checkout, so nothing of the repository (hooks, filters, scripts) runs on this computer. Only text
files a page is made of (`checked`)."""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import tempfile

from machine import timeutil

REPO = re.compile(r'(?!-)[A-Za-z0-9-]{1,39}/(?!\.{1,2}$)[A-Za-z0-9._-]{1,100}')
SHA = re.compile(r'[0-9a-f]{40}')
FIELDS = {'repo', 'repo_id', 'into', 'base', 'patch'}  # a design's `code`: the repository, GitHub's number for it, its branch, the commit the patch was made on, the patch
# What a page is made of: its text, style and data, and the template languages sites are written in. Any other ending is refused, so are
# files without one (Makefile, Dockerfile, a git hook), and dot files and dot folders (.github, .husky, .npmrc) as a whole.
PAGES = set('html htm md mdx markdown mdoc txt rst adoc css scss sass less styl json yaml yml xml csv svg js jsx ts tsx astro vue svelte php '
            'liquid njk nunjucks hbs handlebars mustache ejs pug twig erb haml slim'.split())
# Of those endings, what a build, a check, a deployment or a developer's computer runs or reads its settings from
RUNS = re.compile(r'(?:.*[.-])?(?:config|conf|setup|test|spec|lock|workspace)\.\w+|_config\.\w+|(?:package|composer|deno|bower|lerna|nx|turbo|project|angular|firebase|vercel|now|'
                  r'npm-shrinkwrap|[tj]sconfig.*|babel.*)\.json|(?:docker-)?compose.*\.ya?ml|(?:mkdocs|render|serverless|app|amplify|buildspec|cloudbuild|taskfile|appveyor|lefthook|'
                  r'(?:azure|bitbucket)-pipelines)\.ya?ml|(?:gulpfile|gruntfile|webpack|rollup|gatsby-|eleventy|metalsmith|ecosystem|server|middleware|instrumentation|_worker).*\.[jt]sx?|'
                  r'requirements.*\.txt|cmakelists\.txt')
RUN_FOLDERS = {'scripts', 'script', 'bin', 'hooks', 'ci', 'test', 'tests', '__tests__', 'e2e', 'functions', 'node_modules', 'vendor'}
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
    if not REPO.fullmatch(code['repo']) or not re.fullmatch(r'[1-9]\d{0,18}', code['repo_id']) or not SHA.fullmatch(code['base']) or not re.fullmatch(r'(?![-/.])(?!.*(?:\.\.|//|@\{|\.lock$))[\w./-]{1,100}', code['into']):
        raise ValueError('that isn’t a repository, a branch and a commit')
    if not code['patch'].startswith('diff --git ') or not code['patch'].endswith('\n'):
        raise ValueError('that isn’t a patch')
    return code


def checked(changes):
    """[(old mode, new mode, path)] of a patch, or Halt: only plain files a page is made of, nothing a build or a computer runs."""
    if not changes:
        raise Halt('patch')
    for old, new, path in changes:
        parts = path.casefold().split('/')
        if not {old, new} <= {'100644', '000000'}:  # a program, a link, a submodule
            raise Halt('files')
        if any(p.startswith('.') or not p or p != p.strip(' .') for p in parts) or parts[-1].rpartition('.')[2] not in PAGES or '.' not in parts[-1] \
                or RUNS.fullmatch(parts[-1]) or RUN_FOLDERS & set(parts[:-1]) or re.search(r'[\x00-\x1f\\:"]', path):
            raise Halt('files')
    return changes


class Hub:
    """GitHub for one repository, as the `gh` signed in here (connectors/github.py), and git without a checkout."""

    def __init__(self, config, repo):
        self.gh, self.repo, self.url = config.get('gh') or 'gh', repo, f'https://github.com/{repo}.git'

    def api(self, path, method='GET', missing=None, **fields):
        """The answer; `missing` for a 404. Wait for whatever may pass."""
        try:
            done = subprocess.run([self.gh, 'api', '--method', method, path, *(['--input', '-'] if fields else [])], input=json.dumps(fields) if fields else '',
                                  capture_output=True, text=True, timeout=60)
        except (OSError, subprocess.TimeoutExpired):
            raise Wait('github') from None
        if done.returncode:
            if missing is not None and 'HTTP 404' in done.stderr:
                return missing
            raise Wait('refused' if re.search(r'HTTP 4\d\d', done.stderr) else 'github')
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
        return subprocess.run(['git', '-c', 'core.hooksPath=' + os.devnull, '-c', 'http.followRedirects=false', '-c', 'credential.helper=', '-c', 'credential.helper=' + helper, *args],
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


def here(hub, number=None):
    """The repository as GitHub has it now, or Halt when that name leads to another one than the one meant (`number`)."""
    found = hub.of('', missing={})
    if str(found.get('full_name') or '').casefold() != hub.repo.casefold() or number and str(found.get('id')) != number:
        raise Halt('gone')
    return found


def follows(hub, base, now):
    """Whether `now` has everything of `base` before it: a branch that was set back or rewritten hasn't."""
    return now == base or ((hub.of(f'compare/{base}...{now}?per_page=1', missing={}) or {}).get('merge_base_commit') or {}).get('sha') == base


def still(hub, folder, code, touched):
    """Halt when the branch was set back behind the approved commit (merging would bring back what was taken out), or a file the
    patch touches changed since."""
    now = ((hub.of(f"git/ref/heads/{code['into']}", missing={}) or {}).get('object') or {}).get('sha')
    if not now:
        raise Halt('moved')
    if not follows(hub, code['base'], now):
        raise Halt('reset')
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


def ours(found, code, commit):
    """Halt unless the pull request holds exactly our commit and goes where the approval says."""
    base = found['base']
    if found['head']['sha'] != commit or base['ref'] != code['into'] or str(base['repo']['id']) != code['repo_id']:
        raise Halt('other' if found.get('merged') else 'changed')
    if found['state'] != 'open' and not found.get('merged'):
        raise Halt('closed')


def deployed(hub, commit):
    """Whether GitHub was told that exactly this commit is live. No word of it: the owner says when it is (It's live)."""
    for d in hub.of(f'deployments?sha={commit}&per_page=20'):
        if d.get('sha') == commit and (d.get('production_environment') or re.match('prod', str(d.get('environment') or ''), re.I)):
            said = hub.of(f"deployments/{d['id']}/statuses?per_page=1")
            if said and said[0].get('state') == 'success':
                return True
    return False


def land(hub, row, claim, receipt, have, free):
    """As far as this experiment can go now: the merged commit. Raises Wait or Halt. `claim(step)` raises when it may not
    be done any more (stopped, paused); `have` holds the receipts so far; `free()` says that no merge
    is under way any more."""
    code, title, branch = row['design']['code'], row['design']['title'], branch_of(row)
    if have.get('landed'):
        return have['landed']['commit']
    if timeutil.clock() > dt.datetime.fromisoformat(row['approved_at']) + PATIENCE:
        raise Halt('slow')
    allowed = here(hub, code['repo_id'])
    with tempfile.TemporaryDirectory(prefix='experiment-') as folder:
        commit, approved, touched = built(hub, folder, code, branch, title, row['approved_at'])
        found = pull(hub, branch)
        if not (found and found.get('merged')):
            free()  # one that was cut off didn't go through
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
            found = hub.of('pulls', method='POST', title=title, head=branch, base=code['into'], body='An experiment from The Machine, approved by its owner.')
        receipt('open', repo=hub.repo, number=found['number'], url=found['html_url'])
        ours(found, code, commit)
        if not found.get('merged'):
            if found.get('mergeable') is False:
                raise Halt('conflict')
            checks(hub, commit, dt.datetime.fromisoformat(have['push']['at']) if have.get('push') else dt.datetime.fromisoformat(row['approved_at']))
            if have.get('yours') or queue(hub, code['into']):
                receipt('yours')  # the owner merges it, and this goes on when it has landed
                raise Wait('queue')
            how = 'squash' if allowed.get('allow_squash_merge') else 'merge' if allowed.get('allow_merge_commit') else None
            if not how:
                raise Halt('rebase')
            state = found.get('mergeable_state')
            if state == 'behind':  # it only takes a branch with its newest code: another commit than the approved one
                raise Halt('behind')
            if state not in ('clean', 'has_hooks', 'unstable'):
                raise Wait('review' if state == 'blocked' else 'github')
            path = f"pulls/{found['number']}"
            still(hub, folder, code, touched)
            ours(hub.of(path), code, commit)
            claim('merge')  # the last look at the owner's stop, and from here on a stop says that it is going live (ledger.going_live)
            try:
                hub.of(path + '/merge', method='PUT', sha=commit, merge_method=how, commit_title=f"{title} (#{found['number']})")
            except Wait as wait:  # without an answer it may still go through: it counts as going live until a later look
                if str(wait) == 'refused':
                    free(now=True)
            found = hub.of(path)
            if not found.get('merged'):
                raise Wait('merge')
            ours(found, code, commit)
        landed = str(found.get('merge_commit_sha') or '')
        if not SHA.fullmatch(landed):
            raise Wait('github')
        hub.fetch(folder, landed)
        under = hub.git(folder, 'rev-parse', landed + '^1').stdout.decode().strip()
        if not follows(hub, code['base'], under) or not same(hub, folder, code['base'], under, touched):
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
