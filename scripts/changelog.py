#!/usr/bin/env python3
"""The changelog (docs/changelog.md): per day (Europe/Brussels), what was added, improved and fixed, one plain line
each, linked to its pull request, newest first. Made from the merged pull requests of this repository and the
user-visible ones of the hosted service's (site, sign-up, billing, hosted Machines), plus the commits made straight on
main before pull requests were the rule. Each day goes to the model once (gpt-6-luna behind Salesflare's Azure API
gateway, as scripts/translate.py), which skips internal work, merges a feature and its follow-up fixes into one line
and writes it for a person who uses the app. A pull request's own "Changelog:" line wins over that rewrite.

    AZ_TRANSLATE_KEY=... python3 scripts/changelog.py update   # every finished day not in the cache yet, then render
    python3 scripts/changelog.py render                        # docs/changelog.md from the cache, no model calls
    python3 scripts/changelog.py render --check                # fails when docs/changelog.md is not the cache's

The cache (scripts/changelog_days.json) keeps each finished day's lines, so a run asks only for new days. A day made
while the hosted service's pull requests could not be read (CHANGELOG_CLOUD_TOKEN unset) is made again once they can.
Each day also gets the first signed release that has all of its app changes, filled in once that release exists.
.github/workflows/translate.yml runs `update` once a day. The key is read from the environment only, never printed."""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
import zoneinfo
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / 'scripts' / 'changelog_days.json'
OUT = ROOT / 'docs' / 'changelog.md'
ENDPOINT = 'https://salesflare-ai-apim.azure-api.net/ai/openai/v1/responses'
MODEL = 'gpt-6-luna'
REPO, CLOUD_REPO = 'Salesflare/TheMachine', 'Salesflare/themachine-cloud'
URL = f'https://github.com/{REPO}'
ZONE = zoneinfo.ZoneInfo('Europe/Brussels')
FIRST = '2026-10-15'  # the first open-source commit
KINDS = ('added', 'improved', 'fixed')
HEADINGS = {'added': 'Added', 'improved': 'Improved', 'fixed': 'Fixed'}
BODY_CHARS = 700
# Where a pull request's description stops describing the change: the proof and checklist lines every one carries
TAIL = re.compile(r'^(Proof|Docs|What.s new|Lasting knowledge|Fixes report|Changelog)\s*:|^🤖|^https://claude\.ai', re.M | re.I)
CHANGELOG_LINE = re.compile(r'^\s*Changelog\s*:\s*(.+?)\s*$', re.M | re.I)
EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+')

INSTRUCTIONS = """You write the public changelog of The Machine, a personal AI assistant app (with a hosted service and \
its website, themachine.computer). You get one day's merged changes, each with an id, a title and the start of its \
description. Some are internal work; some are things a person using the app or the website would notice.

Write that day's changelog entries:
- Keep only what a user or a website visitor can notice: new features (added), clear improvements to something that \
exists (improved), and bugs fixed (fixed). Skip internal work: tests, CI, refactors, code moves, docs-only changes, \
dependency bumps, tooling, translations runs, demo recordings, logging, monitoring, error reporting and admin pages \
for the team, unless a user can see the result.
- One short line per change, at most 15 words, plain English a non-technical user understands. No file, function, \
class, flag or setting key names, no code, no jargon (no "PR", "endpoint", "regression", "refactor", "plugin", "CI"), \
no internal ticket talk. Say what changed for the person, like "Calendar events show their location" or "Replies keep \
the original subject line". For a fix, say what works now, like "Long to-do titles no longer get cut off on phones".
- Merge duplicates: a feature and its follow-up fixes or tweaks the same day are one line (in added), and several \
changes to the same thing are one line. List every id the line covers in refs.
- When a change has author_line, use that wording as the line (you may only drop a trailing period). When it starts \
with "Added:", "Improved:" or "Fixed:", that names its list; leave that word out of the line.
- No personal data: no names of people or companies (except products and services the app works with, like Gmail, \
Slack or Stripe), no email addresses, no to-do titles, message or chat text, amounts or counts from someone's data. \
Say it generically ("a teammate", "an email").
- US English. No em dashes. No "You" at the start. Sentence case, no period at the end.
- Order each list by how much a user would care, most first. At most 40 lines in all for the day. Every new feature \
and clear improvement a user would notice gets a line; when there are many small fixes, merge related ones into one \
("Several fixes to the calendar view on phones").
- It is fine to return empty lists when nothing that day is user-visible.

Answer as JSON: {"added": [{"text": "...", "refs": ["o12"]}], "improved": [...], "fixed": [...]}"""


# ---------------------------------------------------------------------------------------------- what changed

def day_of(stamp):
    """The Europe/Brussels day of an ISO time ('2026-10-19T13:09:48Z')."""
    return dt.datetime.fromisoformat(stamp.replace('Z', '+00:00')).astimezone(ZONE).date().isoformat()


def gh_json(args, token=None):
    env = dict(os.environ, GH_TOKEN=token) if token else None
    out = subprocess.run(['gh', *args], capture_output=True, text=True, env=env)
    if out.returncode:
        raise RuntimeError(out.stderr.strip()[:300])
    return json.loads(out.stdout or '[]')


def merged_prs(repo, since, token=None):
    """The pull requests merged into main of repo from the day before since (UTC search), newest first."""
    after = dt.date.fromisoformat(since) - dt.timedelta(days=1)
    # GitHub's search answers at most 1000: a run going far back (the first one) lists them all instead
    search = ['--search', f'merged:>={after}'] if (dt.date.today() - after).days < 30 else []
    return gh_json(['pr', 'list', '-R', repo, '--state', 'merged', '--base', 'main', '--limit', '5000', *search,
                    '--json', 'number,title,body,mergedAt,mergeCommit,headRefName'], token)


def direct_commits(checkout, since):
    """Commits made straight on main (not through a pull request) since that day: [(day, sha, subject, body)]."""
    out = subprocess.run(['git', '-C', str(checkout), 'log', '--first-parent', f'--since={since}T00:00:00+02:00',
                          '--format=%H%x1f%cI%x1f%s%x1f%b%x1e', 'origin/main'], capture_output=True, text=True)
    found = []
    for record in out.stdout.split('\x1e'):
        parts = record.strip('\n').split('\x1f')
        if len(parts) < 4:
            continue
        sha, when, subject, body = parts
        if re.search(r'\(#\d+\)$', subject) or subject.startswith('Merge pull request #'):
            continue  # a pull request's commit: it is in the pull request list
        found.append((day_of(when), sha, subject, body))
    return found


def description(body):
    """The start of what a pull request or commit says about itself, without proof lines, comments or code."""
    text = re.sub(r'<!--.*?-->', '', body or '', flags=re.S)
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    cut = TAIL.search(text)
    text = text[:cut.start()] if cut else text
    return re.sub(r'\s+', ' ', text).strip()[:BODY_CHARS]


def author_line(body):
    """A pull request's own "Changelog:" line: its text, 'none', or None when it has no such line."""
    m = CHANGELOG_LINE.search(body or '')
    if not m:
        return None
    line = m[1].strip().strip('`').strip()
    if line.startswith('<'):  # the template's placeholder, left as it was
        return None
    return 'none' if re.fullmatch(r'none\b.*', line, re.I) else line


def changes(since, until, cloud_token=None, cloud_checkout=None):
    """{day: [change]} for the days since..until (inclusive), and whether the hosted service's were read."""
    days = {}

    def add(day, change):
        if since <= day <= until:
            days.setdefault(day, []).append(change)
    for pr in merged_prs(REPO, since):
        if pr['headRefName'] != 'translate/daily':  # the daily translations: nothing new to tell
            add(day_of(pr['mergedAt']), {'id': f"o{pr['number']}", 'title': pr['title'], 'body': pr['body'],
                                         'sha': (pr.get('mergeCommit') or {}).get('oid')})
    for day, sha, subject, body in direct_commits(ROOT, since):
        add(day, {'id': f'oc{sha[:10]}', 'title': subject, 'body': body, 'sha': sha})
    cloud = True
    try:
        for pr in merged_prs(CLOUD_REPO, since, cloud_token):
            if pr['headRefName'] != 'translate/daily':
                add(day_of(pr['mergedAt']), {'id': f"c{pr['number']}", 'title': pr['title'], 'body': pr['body']})
    except RuntimeError as e:
        print(f'changelog: the hosted service\'s pull requests could not be read ({e}); this run has the app\'s only.')
        cloud = False
    if cloud and cloud_checkout:
        for day, sha, subject, body in direct_commits(cloud_checkout, since):
            add(day, {'id': f'cc{sha[:10]}', 'title': subject, 'body': body})
    return days, cloud


# ---------------------------------------------------------------------------------------------- the model

def _key():
    key = (os.environ.get('AZ_TRANSLATE_KEY') or os.environ.get('OPENAI_API_KEY') or '').strip()
    if not key:
        raise SystemExit('AZ_TRANSLATE_KEY is not set: export it (the "translate" environment\'s secret in CI).')
    return key


def ask(payload):
    base = os.environ.get('OPENAI_BASE_URL')
    endpoint = base.rstrip('/') + '/responses' if base else ENDPOINT
    body = json.dumps({'model': MODEL, 'instructions': INSTRUCTIONS, 'input': 'Answer in JSON.\n' + payload,
                       'text': {'format': {'type': 'json_object'}}, 'prompt_cache_key': 'changelog'}).encode()
    error = None
    for attempt in range(5):
        if attempt:
            time.sleep(2 * 2 ** attempt)
        request = urllib.request.Request(endpoint, data=body, headers={'authorization': _key(), 'content-type': 'application/json'})
        try:
            with urllib.request.urlopen(request, timeout=300) as response:
                answer = json.load(response)
        except urllib.error.HTTPError as e:
            error = f'HTTP {e.code}'
            if e.code == 429 or e.code >= 500:
                continue
            raise SystemExit(f'changelog: {error}')
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            error = type(e).__name__
            continue
        text = answer.get('output_text') or ''.join(c.get('text') or '' for item in answer.get('output') or [] for c in item.get('content') or [])
        try:
            return json.loads(text)
        except ValueError as e:
            error = f'not JSON: {e}'
    raise RuntimeError(f'changelog: {error}')


def clean(text):
    """A line as the changelog shows it: one line, no em dash, no closing period."""
    text = re.sub(r'\s+', ' ', str(text)).replace(' — ', ', ').replace('—', ', ').strip()
    return text[:1].upper() + text[1:].rstrip('.') if text else ''


def entries(answer, ids):
    """The model's answer as {kind: [{text, refs}]}: refs only to that day's changes, nothing with an email address."""
    out = {}
    for kind in KINDS:
        for item in answer.get(kind) or []:
            if not isinstance(item, dict):
                continue
            text, refs = clean(item.get('text') or ''), [r for r in item.get('refs') or [] if r in ids]
            if text and refs and not EMAIL.search(text):
                out.setdefault(kind, []).append({'text': text, 'refs': list(dict.fromkeys(refs))})
    return out


def make_day(day, items):
    """One day's entries from its changes (no model call when none is left after the "Changelog: none" ones)."""
    sent = []
    for c in items:
        line = author_line(c['body'])
        if line == 'none':
            continue
        change = {'id': c['id'], 'title': c['title'], 'description': description(c['body'])}
        if line:
            change['author_line'] = line
        sent.append(change)
    if not sent:
        return {}
    return entries(ask(json.dumps({'day': day, 'changes': sent}, ensure_ascii=False)), {c['id'] for c in sent})


# ---------------------------------------------------------------------------------------------- releases

def release_of(sha):
    """The first signed release tag that has this commit, or None (none yet, or the commit isn't here)."""
    out = subprocess.run(['git', '-C', str(ROOT), 'tag', '--contains', sha, '--sort=creatordate', '-l', 'release-*'],
                         capture_output=True, text=True)
    tags = out.stdout.split()
    return tags[0] if out.returncode == 0 and tags else None


def last_app_commit(items):
    """The day's last change to the app (its commits are in merge order on main), for the release that ships the day."""
    shas = [c['sha'] for c in items if c.get('sha')]
    if not shas:
        return None
    out = subprocess.run(['git', '-C', str(ROOT), 'rev-list', '--no-walk', '--date-order', *shas], capture_output=True, text=True)
    return (out.stdout.split() or [None])[0] if out.returncode == 0 else shas[0]


# ---------------------------------------------------------------------------------------------- the file

def load():
    return json.loads(CACHE.read_text(encoding='utf-8')) if CACHE.exists() else {}


def save(cache):
    CACHE.write_text(json.dumps(dict(sorted(cache.items(), reverse=True)), indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


def link(ref):
    """A line's link to its change; the hosted service's repository is private, so its changes get none."""
    if ref.startswith('oc'):
        return f'[{ref[2:9]}]({URL}/commit/{ref[2:]})'
    if ref.startswith('o'):
        return f'[#{ref[1:]}]({URL}/pull/{ref[1:]})'
    return ''


def render(cache):
    lines = ['# Changelog', '',
             'What changed in The Machine, day by day: new features, improvements and fixes, in the app and on '
             'themachine.computer. Newest first. Each line links to its change; site and hosted-service changes have no '
             'public link. Made each morning from the day before\'s merged changes (scripts/changelog.py).', '']
    month = None
    for day in sorted(cache, reverse=True):
        entry = cache[day]
        if not any(entry.get(k) for k in KINDS):
            continue
        date = dt.date.fromisoformat(day)
        if date.strftime('%Y-%m') != month:
            month = date.strftime('%Y-%m')
            lines += [f'## {date:%B %Y}', '']
        lines += [f'### {date:%B} {date.day}, {date.year}', '']
        if entry.get('release'):
            lines += [f'Released in [{entry["release"]}]({URL}/releases/tag/{entry["release"]}).', '']
        for kind in KINDS:
            if entry.get(kind):
                lines += [f'**{HEADINGS[kind]}**', '']
                for item in entry[kind]:
                    links = ', '.join(filter(None, (link(r) for r in item['refs'])))
                    lines.append(f'- {item["text"]}' + (f' ({links})' if links else ''))
                lines.append('')
    return '\n'.join(lines).rstrip('\n') + '\n'


# ---------------------------------------------------------------------------------------------- runs

def yesterday():
    return (dt.datetime.now(ZONE).date() - dt.timedelta(days=1)).isoformat()


def update(cache, until=None, cloud_token=None, cloud_checkout=None, workers=6):
    """Make every finished day the cache lacks (or made without the hosted service's changes when they can be read
    now), then fill in releases that exist by now. Returns the days made."""
    until = until or yesterday()
    first = dt.date.fromisoformat(FIRST)
    every = [(first + dt.timedelta(days=i)).isoformat() for i in range((dt.date.fromisoformat(until) - first).days + 1)]
    todo = [d for d in every if d not in cache or not cache[d].get('cloud')]
    made = []
    if todo:
        found, cloud = changes(min(todo), until, cloud_token, cloud_checkout)
        todo = [d for d in todo if d not in cache or cloud]
        with concurrent.futures.ThreadPoolExecutor(workers) as pool:
            jobs = {pool.submit(make_day, d, found.get(d, [])): d for d in todo}
            for job in concurrent.futures.as_completed(jobs):
                day = jobs[job]
                try:
                    entry = job.result()
                except RuntimeError as e:
                    print(f'{day}: {e}; the next run tries it again')
                    continue
                items = found.get(day, [])
                cache[day] = {**entry, 'cloud': cloud, 'last': last_app_commit(items)}
                made.append(day)
                print(f'{day}: {len(items)} changes, {sum(len(entry.get(k, [])) for k in KINDS)} lines')
    for entry in cache.values():
        if entry.get('last') and not entry.get('release'):
            entry['release'] = release_of(entry['last'])
    return sorted(made)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('what', choices=('update', 'render'))
    parser.add_argument('--check', action='store_true', help='render: fail when docs/changelog.md is out of date')
    parser.add_argument('--until', help='update: the last day to make (default: yesterday, Europe/Brussels)')
    parser.add_argument('--cloud-checkout', help="update: a checkout of the hosted service's repository, for its early direct commits")
    args = parser.parse_args()
    cache = load()
    if args.what == 'update':
        update(cache, args.until, os.environ.get('CHANGELOG_CLOUD_TOKEN') or None, args.cloud_checkout)
        save(cache)
    text = render(cache)
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding='utf-8') != text:
            sys.exit('docs/changelog.md is not what scripts/changelog_days.json makes: run python3 scripts/changelog.py render')
        return
    OUT.write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main()
