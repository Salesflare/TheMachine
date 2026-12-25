"""Failed GitHub checks (Actions workflow runs) for a routine that runs on them (docs/help/github.md, "Failed checks"):
"whenever a check fails on main in GitHub, tell me why". Read only while such a routine is on (wanted), with the GitHub
connection's own sign-in, GET requests only; without one nothing is asked. What is read is stored as already reviewed
(like Rankshift's numbers), so it never enters a review and never becomes a to-do: only a routine's trigger looks at it.

Where: the default branch of the repositories pushed to in the last ACTIVE_DAYS days, the REPOS most recent ones, or the
repository or branch the routine names (places). Only what the owner's sign-in sees; one it may not read is skipped.
One message per commit: the workflows that failed on it come together, one that fails later or again adds nothing, and a
re-run that went green is no failure any more in GitHub's own answer. A pull request's runs are not its branch's.

What it costs: with each read of the connection (every 10 minutes) one request for the repositories and one per
repository, so at most 21 (126 an hour, of the 5,000 GitHub gives a person), and for a new failure one for its jobs and
one for the end of each failed job's log (JOBS at most)."""
import datetime as dt
import json
import re
from urllib.parse import quote

from machine.routines import triggers

KIND = triggers.CHECK_KIND
REPOS = 20
ACTIVE_DAYS = 14
OVERLAP = dt.timedelta(minutes=15)  # GitHub's list may lag: read again, the same commit is the same message
FIRST = dt.timedelta(minutes=30)    # a routine just added: what failed since then, never what failed before it
CREATED = dt.timedelta(days=2)      # a run that failed now may have started, or first run, this long ago
NEW = 10     # new failures read in detail per read; more come without their logs
JOBS = 3     # failed jobs whose log's end is read, per failure
LOG = 2500   # characters of a job's log
SKIP = (403, 404, 409, 410, 451)  # this repository may not be read: the others still are

BRANCHES = r'(?:main|master|trunk|dev|develop|development|staging|stage|production|prod|beta|next|(?:release|releases|hotfix|feature)/[\w./-]{1,120})'
BRANCH = re.compile(rf"\b(?:on|to|op|naar|auf|sur|en|su|sul|in|no|na|em)\s{{1,5}}(?:(?:the|de|la|le|il|el|den|dem|der)\s{{1,5}})?[`'\"]?({BRANCHES})(?![\w/-])"
                    r"|\bbranch\s{1,5}[`'\"]?(?!is\b|of\b|in\b|on\b|fails?\b)([\w./-]{1,120})|[`'\"]?\b([\w./-]{1,120})[`'\"]?[\s-]branch\b", re.I)
NO_BRANCH = {'default', 'the', 'a', 'any', 'each', 'every', 'my', 'our', 'de', 'een', 'elke', 'that', 'this', 'standard'}
FULL = re.compile(r'(?<![\w./-])([A-Za-z0-9-]+/[\w.-]+)(?![\w/-])')
STAMP = re.compile(r'^\ufeff?\d{4}-\d\d-\d\dT[\d:.]+Z ?', re.M)
ANSI = re.compile(r'\x1b\[[0-9;]*[A-Za-z]')


def wanted(db, account):
    """[(trigger, when its routine last changed)] of the routines that are on and run on failed checks of this account."""
    out = []
    for row in db.execute("SELECT * FROM routines WHERE state='on' AND trigger IS NOT NULL"):
        trigger = triggers.of(row)
        if trigger and KIND in trigger['kinds'] and triggers.accounts_for(trigger, [account]):
            out.append((trigger, row['updated_at']))
    return out


def branch_of(trigger):
    """The branch a trigger names, or None for the default one."""
    for m in BRANCH.finditer(trigger['when'] + ' ' + (trigger.get('if') or '')):
        name = (m[1] or m[2] or m[3] or '').strip('.')
        if name and name.lower() not in NO_BRANCH:
            return name
    return None


def visible(source, account):
    """The repositories the sign-in sees, last pushed first (the connection's own `repos` filter kept)."""
    only = {r.lower() for r in account.get('repos', [])}
    return [r for r in source.get('user/repos?sort=pushed&per_page=100') or []
            if not r.get('archived') and (not only or r['full_name'].lower() in only)]


def places(trigger, repos, now):
    """[(repository, branch, is it the default one)] a trigger looks at: those it names, else the active ones."""
    text = trigger['when'] + ' ' + (trigger.get('if') or '')
    branch = branch_of(trigger)
    words = {w.lower().strip('.') for w in re.findall(r'[\w.-]+', text)} - {(branch or '').lower(), 'github', 'ci', 'check', 'checks', 'build', 'actions'}
    full = {f.lower() for f in FULL.findall(text)}
    named = [r for r in repos if r['full_name'].lower() in full] or [r for r in repos if len(r['name']) > 2 and r['name'].lower() in words]
    since = (now - dt.timedelta(days=ACTIVE_DAYS)).isoformat()
    out = []
    for repo in (named or [r for r in repos if _iso(r.get('pushed_at')) >= since])[:REPOS]:
        default = repo.get('default_branch') or 'main'
        # "main" said of a repository whose default branch is still called master, or the other way around
        use = default if not branch or {branch.lower(), default.lower()} == {'main', 'master'} else branch
        out.append((repo['full_name'], use, use == default))
    return out


def _iso(value):
    return dt.datetime.fromisoformat(str(value or '1970-01-01T00:00:00Z').replace('Z', '+00:00')).astimezone(dt.timezone.utc).isoformat()


def failed(source, repo, branch, since):
    """The failed runs of a branch that ended after `since`, by commit, oldest first: [(sha, [runs])]."""
    created = (since - CREATED).strftime('%Y-%m-%dT%H:%M:%SZ')
    runs = (source.get(f"repos/{repo}/actions/runs?branch={quote(branch, safe='')}&status=failure&per_page=50&created=%3E{created}") or {}).get('workflow_runs', [])
    by_commit = {}
    for run in sorted(runs, key=lambda r: r['updated_at']):
        # a pull request from a fork's own "main" has that branch name too
        if _iso(run['updated_at']) > since.isoformat() and not str(run.get('event') or '').startswith('pull_request'):
            by_commit.setdefault(run['head_sha'], []).append(run)
    return list(by_commit.items())


def log_end(text):
    """The part of a job's log around its last error, without times and colors."""
    lines = ANSI.sub('', STAMP.sub('', text)).replace('\r', '').split('\n')
    at = next((i for i in range(len(lines) - 1, -1, -1) if lines[i].startswith('##[error]')), len(lines) - 1)
    return '\n'.join(lines[max(0, at - 60):at + 1]).strip()[-LOG:].replace('```', "'''")


def broke(source, repo, runs):
    """What failed in these runs: each failed job, its step, and the end of its log where it can be read."""
    parts = []
    for run in runs:
        for job in (source.get(f"repos/{repo}/actions/runs/{int(run['id'])}/jobs?filter=latest&per_page=100") or {}).get('jobs', []):
            if job.get('conclusion') != 'failure' or len(parts) >= JOBS:
                continue
            step = next((s.get('name') for s in job.get('steps') or [] if s.get('conclusion') == 'failure'), '')
            log = log_end(source.tail(f"repos/{repo}/actions/jobs/{int(job['id'])}/logs"))
            parts.append(f"{run.get('name') or 'CI'}: {job.get('name')}" + (f', at the step "{step}"' if step else '') + (f'\n```\n{log}\n```' if log else ''))
        if len(parts) >= JOBS:
            break
    return parts


def event(account, repo, branch, default, sha, runs, parts):
    names = ', '.join(dict.fromkeys(str(r.get('name') or 'CI') for r in runs))
    actor = (runs[-1].get('actor') or {}).get('login', '')
    commit = ((runs[-1].get('head_commit') or {}).get('message') or '').split('\n')[0][:300]  # its first line
    return {'account_id': account['id'], 'source_id': f'check:{repo.lower()}:{sha}', 'kind': KIND, 'occurred_at': _iso(runs[-1]['updated_at']),
            'title': f"[{repo.split('/')[-1]}] {names} failed on {branch}"[:1000],
            'body': '\n'.join([f"A failed check in {repo}, on {branch}" + (' (the default branch).' if default else '.'), f'Commit {sha[:7]}: {commit}', f'By: {actor}', '', *parts])[:12000],
            'deleted': False, 'reviewed': True,
            'metadata': {'repo': repo, 'branch': branch, 'sha': sha, 'from': actor, 'source_url': runs[-1].get('html_url', '')}}


def read(source, account, wants, since, now, known, SourceError, detailed=NEW):
    """The events for the failures since `since` of what these triggers look at. known(source ids) -> those here
    already. detailed: how many get their jobs and logs read; past it they come without, and a run reads them itself."""
    repos, found = visible(source, account), {}
    configured = {(r.lower(), account.get('ci_branch', 'main')) for r in account.get('ci_repos', [])}  # those come in as github.ci
    looks = dict.fromkeys(p for t in wants for p in places(t, repos, now) if (p[0].lower(), p[1]) not in configured)
    for repo, branch, default in looks:
        try:
            for sha, runs in failed(source, repo, branch, since):
                found.setdefault(f'check:{repo.lower()}:{sha}', (repo, branch, default, sha, runs))
        except SourceError as error:
            if getattr(error, 'status', None) not in SKIP:
                raise
    have = known(list(found))
    new = sorted((v for k, v in found.items() if k not in have), key=lambda v: v[4][-1]['updated_at'], reverse=True)
    out = []
    for i, (repo, branch, default, sha, runs) in enumerate(new):
        parts = []
        if i < detailed:
            try:
                parts = broke(source, repo, runs)
            except SourceError as error:
                if getattr(error, 'status', None) not in SKIP:
                    raise
        out.append(event(account, repo, branch, default, sha, runs, parts))
    return out[::-1]


def known_in(store, account):
    def known(ids):
        with store.connect() as db:
            return {r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))',
                                             (account['id'], json.dumps(ids)))}
    return known


def step(store, account, state, source, helpers):
    """The connector's part (connectors/github.py sync), after its own reads: the new failures' events, its place kept in
    state['checks'] ({'from': since when, 'read': the last read}), and that gone when no routine wants them."""
    with store.connect() as db:
        wants = wanted(db, account)
    if not wants:
        return [], state.pop('checks', None) is not None
    now = dt.datetime.fromisoformat(helpers.now()).astimezone(dt.timezone.utc)
    mark = state.get('checks')
    if not mark:
        start = max(now - FIRST, min(dt.datetime.fromisoformat(_iso(at)) for _, at in wants))
        mark = {'from': start.isoformat(), 'read': start.isoformat()}
    since = max(dt.datetime.fromisoformat(mark['from']), dt.datetime.fromisoformat(mark['read']) - OVERLAP)
    events = read(source, account, [t for t, _ in wants], since, now, known_in(store, account), helpers.SourceError)
    state['checks'] = {'from': mark['from'], 'read': now.isoformat()}
    return events, True


def history(store, account, trigger, source, helpers, days):
    """A test against history: the failures of the past `days` days for this trigger come in now (nothing was read before
    a routine wanted them), the newest three with their logs, for Try it on the latest one."""
    now = dt.datetime.fromisoformat(helpers.now()).astimezone(dt.timezone.utc)
    source.verify()
    events = read(source, account, [trigger], now - dt.timedelta(days=days), now, known_in(store, account), helpers.SourceError, detailed=3)
    if events:
        state = store.checkpoint(account['id'])
        if state is not None:  # not before its first read
            store.commit_page(account['id'], state, events)
    return len(events)
