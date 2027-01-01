"""The browser a task uses: its lease, recovering it when it is down, how long a step waits on it, the sign-in a task
waits for, the tabs a task has open, a task's own page with its steps, and the browser view's links. Moved out of
assistant.py as is."""
import contextlib
import datetime as dt
import json
import logging
from pathlib import Path
import re
import secrets
import shlex
import sqlite3
import subprocess
import sys
import time
import urllib.parse

from machine.setup import browser_login
import browser_viewer
import i18n
from machine import locale_prefs
import next_actions
from machine import run_calls
from machine import openclaw_cli
import i18n
from machine.cards import HANDOFF
from machine.config import ROOT
from machine.dashboard_link import dashboard_link
import timeutil

LAYER = 1


# LinkedIn's sign-in page takes its language from the server's country (a Machine on a server abroad showed it, and its
# captcha, in that country's language), not from the browser's languages, and keeps it for that browser. Its `_l`
# parameter sets it (undocumented; a value it does not know is ignored). Every sign-in page the Machine opens carries
# one, English too: without it, LinkedIn falls back to the server's country. Each locale here was checked to work.
LINKEDIN_LOCALES = {'en': 'en_US', 'nl': 'nl_NL', 'de': 'de_DE', 'fr': 'fr_FR', 'es': 'es_ES', 'it': 'it_IT', 'pt-br': 'pt_BR',
                    'zh-cn': 'zh_CN', 'ja': 'ja_JP', 'ko': 'ko_KR', 'ru': 'ru_RU'}
LINKEDIN_SIGNIN_PATH = re.compile(r'(?i)/(?:login|uas/login)/?')


def linkedin_locale(config=None):
    """The owner's app language (else what signup guessed) as a LinkedIn locale; US English for anything else."""
    return LINKEDIN_LOCALES.get(locale_prefs.language_of(config).lower(), 'en_US')


def site_language(url, config=None):
    """`url` with the owner's language for the site where it takes one from the address: LinkedIn's sign-in page
    (its own `_l` replaced). Any other address comes back as it is."""
    try:
        parts = urllib.parse.urlsplit(url)
    except (TypeError, ValueError):
        return url
    host = (parts.hostname or '').removeprefix('www.')
    if parts.scheme != 'https' or host != 'linkedin.com' or not LINKEDIN_SIGNIN_PATH.fullmatch(parts.path):
        return url
    query = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=True) if k != '_l']
    return urllib.parse.urlunsplit(parts._replace(query=urllib.parse.urlencode([*query, ('_l', linkedin_locale(config))])))


def browser_lease_script(config=None):
    """The shared browser lease helper; `browser_lease_script` in config overrides the bundled one."""
    return Path((config or {}).get('browser_lease_script') or ROOT / 'integrations/browser-lease.py').expanduser()


def browser_read_failure(service, stderr):
    """Only fixed diagnostic codes, never the CLI's page text, URL or account details."""
    text = str(stderr).lower()
    if 'web client token not found' in text or 'not found in the web client' in text:
        return service + '_query_unavailable'
    if 'rejected the query' in text or 'query-failed' in text or 'http ' in text:
        status = re.search(r'http[ _:]*(\d{3})', text)
        return service + '_query_failed' + (':HTTP_' + status.group(1) if status else '')
    if any(sign in text for sign in BROWSER_DOWN):
        return service + '_browser_unreachable'
    if 'browser command failed' in text or 'target page, context or browser' in text:
        return service + '_browser_failed'
    return service + '_read_failed'


# The shared browser itself stopped answering (crashed, hung or closed), so no site in it can be read.
BROWSER_DOWN = ('connectovercdp', 'browser request timed out', 'econnrefused', 'browser is not running', 'browser not running',
                'browser has been closed', 'browser has disconnected')


BROWSER_RECOVERED = {}  # profile -> time.monotonic() of the last restart attempt


def recover_browser(profile, own_cdp=False, config=None):
    """Restart an unresponsive managed browser under an exclusive lease, at most once per 15 minutes.
    A busy lease waits for the next sync; external CDP/extension profiles and the Gateway stay untouched."""
    if own_cdp or profile in ('chrome', 'user') or time.monotonic() - BROWSER_RECOVERED.get(profile, -900) < 900:
        return False
    owner = 'browser-recovery-' + secrets.token_hex(8)
    lease = [sys.executable, str(browser_lease_script(config))]
    try:
        claimed = subprocess.run([*lease, 'claim', '--owner', owner, '--minutes', '5', '--exclusive'],
                                 capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.SubprocessError):
        return False
    if claimed.returncode:
        return False  # someone else is using it; don't consume the recovery cooldown
    BROWSER_RECOVERED[profile] = time.monotonic()
    try:
        def browser(*args):
            return openclaw_cli.run(['openclaw', 'browser', '--browser-profile', profile, *args], capture_output=True, text=True, timeout=90)
        try:
            status = browser('--json', 'status')
            state = json.loads(status.stdout) if status.returncode == 0 else None
        except (OSError, subprocess.SubprocessError, ValueError):
            return False
        if not isinstance(state, dict):
            return False  # the Gateway did not answer: not this browser's to fix
        if state.get('running') and state.get('cdpReady') and state.get('cdpHttp'):
            return False
        try:
            if state.get('running'):
                browser('stop')
            started = browser('start').returncode == 0
        except (OSError, subprocess.SubprocessError):
            return False
        logging.warning('browser restart profile=%s ok=%s', profile, started)
        return started
    finally:
        try:
            subprocess.run([*lease, 'release', '--owner', owner], capture_output=True, text=True, timeout=15)
        except (OSError, subprocess.SubprocessError):
            pass  # the five-minute lease expires even if its helper is temporarily unavailable


AGENT_DB = Path.home() / '.openclaw/agents/main/agent/openclaw-agent.sqlite'


STEP_NAMES = {'exec': 'Running a command', 'browser': 'Using the browser', 'read': 'Reading a file', 'write': 'Writing notes',
              'edit': 'Writing notes', 'web_search': 'Searching the web', 'web_fetch': 'Reading a web page',
              'assistant_signals': 'Checking the assistant', 'memory_search': 'Searching memory'}


BROWSER_WAIT = 45  # seconds on the browser before a card offers it to the owner


SIGNIN_WATCH = 20  # seconds between looks at the browser while a task waits on the owner's sign-in
SIGNIN_NEAR = (5, 600)  # the seconds between looks, and for how long, once the owner opened that sign-in


def step_params(call):
    """What a run's browser step was given, {} for any other call. A fast step (run_calls.FAST_STEP) reads as
    work on its tab: it clicks and types there like the browser tool's act."""
    try:
        found = json.loads(call['params'] or '{}') if call['tool'] in run_calls.BROWSER_TOOLS else {}
    except (ValueError, TypeError):
        return {}
    if not isinstance(found, dict):
        return {}
    return {'action': 'act', 'targetId': found.get('target_id')} if call['tool'] == run_calls.FAST_STEP else found


def browser_wait(db, job_id, status, at=None, reason=None):
    """The browser a preparation waits on, as {since, page, sign_in}: it has been on the browser for BROWSER_WAIT seconds or
    more (a sign-in, a captcha, a code or a page that does not load), or it stopped right after a browser step and
    asks for help. None otherwise. `page` is the last address it opened, when it said one; for a run that stopped in a tab
    an earlier step or run had opened, where its steps say it stood (task_page).

    A blocker that hands a sign-in to the owner (`reason`, see HANDOFF) counts whenever the run used the browser at
    all: the handoff releases the browser lease (a command) after its last browser step, so the steps no longer end
    on the browser. Then `sign_in` is True."""
    if status not in ('starting', 'running', 'blocked'):
        return None
    try:
        calls = db.execute('SELECT tool,params,started_at FROM preparation_calls WHERE job_id=? ORDER BY started_at DESC,rowid DESC LIMIT 50',
                           (job_id,)).fetchall()
    except sqlite3.OperationalError:
        return None
    if status == 'blocked':  # saving the blocker is its own last step
        calls = [c for c in calls if c['tool'] != 'assistant_signals']
    streak = []
    for call in calls:
        if call['tool'] not in run_calls.BROWSER_TOOLS:
            break
        streak.append(call)
    sign_in = status == 'blocked' and signin_handoff(reason)
    if not streak and sign_in:
        streak = [c for c in calls if c['tool'] in run_calls.BROWSER_TOOLS][:1]
    if not streak:
        return None
    since = streak[-1]['started_at']
    if status != 'blocked' and (at or timeutil.clock()) - dt.datetime.fromisoformat(since) < dt.timedelta(seconds=BROWSER_WAIT):
        return None
    page = run_page(db, job_id, calls)
    if not page and status == 'blocked':
        of = db.execute('SELECT suggestion_id FROM preparations WHERE job_id=?', (job_id,)).fetchone()
        page = (of and task_page(db, of[0]) or {}).get('url')
    return {'since': since, 'page': page, 'sign_in': bool(sign_in)}


def run_page(db, job_id, calls):
    """The address of the tab a run left off in, from its own steps: the last address opened in the tab its last browser
    step used (OpenClaw's targetId, the tab's label), else the last one it opened. A run that only reused a tab an earlier
    run of the same task opened (a retry, or after a Change) looks in those runs, in that tab only. None when unknown:
    never another task's tab."""
    def address(call, tab):
        given = step_params(call)
        found = given.get('url') or given.get('targetUrl')
        if not isinstance(found, str) or urllib.parse.urlsplit(found).scheme not in ('http', 'https'):
            return None
        return found if tab is None or tab in (given.get('targetId'), given.get('label')) else None

    tab = next((step_params(c).get('targetId') or step_params(c).get('label') for c in calls if c['tool'] in run_calls.BROWSER_TOOLS), None)
    tab = tab if isinstance(tab, str) and tab else None
    for call in calls:
        found = address(call, tab)
        if found:
            return found
    if tab is None:  # without its tab's name, an earlier run's address could be any tab
        return next((a for a in (address(c, None) for c in calls) if a), None)
    try:
        session = db.execute('SELECT session_job_id FROM preparation_runs WHERE job_id=?', (job_id,)).fetchone()
        earlier = db.execute('SELECT job_id FROM preparation_runs WHERE session_job_id=? AND job_id!=? ORDER BY started_at DESC LIMIT 10',
                             (session[0], job_id)).fetchall() if session else []
        for run in earlier:
            for call in db.execute("SELECT tool,params FROM preparation_calls WHERE job_id=? AND tool='browser' ORDER BY started_at DESC,rowid DESC LIMIT 200", (run[0],)):
                found = address(call, tab)
                if found:
                    return found
    except sqlite3.OperationalError:
        pass
    return None


def signin_handoff(reason):
    """A blocker that waits on the owner to sign in (a sign-in, a code, a passkey) rather than on something else."""
    return bool(reason) and bool(HANDOFF.search(reason)) and 'try again' not in reason.lower()


# The pages a site shows when it refuses this browser's sign-in itself (not a sign-in waiting on the owner: a code, an
# approval): Google's "This browser or app may not be secure". A tab on one of these only offers the owner the choice
# in the sign-in dialog they are looking at (machine/app/browser.py signin_refused); their click borrows their Chrome
# (borrow_on_click), never the address by itself.
SIGNIN_REJECTED = re.compile(r'^https://accounts\.google\.com/(?:v\d+/)?signin/rejected(?:[/?#]|$)')


def signin_rejected(url):
    """A tab's address is a site's page refusing this browser's sign-in."""
    return bool(SIGNIN_REJECTED.match(url or ''))


# The steps of that sign-in before a refusal: its email or password page. The choice is offered only after one of these
# was seen in the same tab, so a tab that lands on the refusal page directly (a link) offers nothing.
SIGNIN_STEP = re.compile(r'^https://accounts\.google\.com/(?:(?:v\d+/)?signin/(?:v\d+/)?(?:identifier|challenge/pwd)|ServiceLogin)(?:[/?#]|$)')


def signin_step(url):
    """A tab's address is that sign-in's email or password step."""
    return bool(SIGNIN_STEP.match(url or ''))


def signin_link(config, suggestion_id):
    """The dashboard address that opens the sign-in for a card blocked on one (Telegram's Sign in button), or None
    without a dashboard address."""
    return dashboard_link(config, '#signin-for=' + suggestion_id) or None


SIGNIN_ADDRESS = re.compile(r'(?i)log-?in|sign-?in|/auth|oauth|\bsso\b|/idp|switch-account|account-?select|challenge|/2fa|/mfa|verif|captcha')


SIGNIN_KINDS = (('eid', re.compile(r'(?i)itsme|\be-?id\b|iamfas|\bcsam\b')), ('passkey', re.compile(r'(?i)passkey|security key')),
                ('captcha', re.compile(r'(?i)captcha|not a robot')),
                ('account', re.compile(r'(?i)switch-account|switch account|owning account|right account|choose (?:an |the )?account')),
                ('code', re.compile(r'(?i)authenticator|one-time|six-digit|\b2fa\b|two-factor|verification code|sms code')))


def signin_address(url, page):
    """A tab address that is still a sign-in for the task waiting on `page`: another site (its identity provider, such
    as itsme or eID) or a sign-in path on its own site."""
    parts = urllib.parse.urlsplit(str(url or ''))
    if parts.scheme not in ('http', 'https'):
        return False
    return not same_site(parts.hostname, page) or bool(SIGNIN_ADDRESS.search(parts.path + '?' + parts.query))


def signin_look(tabs, page, forms):
    """Where a task's sign-in stands in the browser, from its tabs ([{id, url}]) and the sign-in forms showing
    (browser_login.pages): (the tabs still at a sign-in, past). A tab is at a sign-in on a sign-in address (also its
    identity provider's site) or with a form in it. `past`: a tab of the task's site is beyond it while no form shows
    on that site, even with an older tab of the task's left on a sign-in step it no longer needs (2026-11-27: the code
    step on the identity provider's site, the owner signed in through another tab)."""
    formed = {str(f.get('id') or '').split(':', 1)[-1] for f in forms}
    at = [t for t in tabs if signin_address(t['url'], page) or t['id'] in formed]
    past = (not any(same_site(f.get('host'), page) for f in forms)
            and any(same_site(t['url'], page) and t not in at for t in tabs))
    return at, past


def signin_kind(reason, urls=()):
    """What a sign-in with nothing to type in the dialog wants (eid, passkey, captcha, account, code), from the task's
    blocker and its tab's address, or None. The blocker says it best; a code it offers next to another way ("an
    authenticator code or a security key") is a code, as that can go in the dialog."""
    for text in (reason or '', ' '.join(str(u) for u in urls)):
        kinds = [kind for kind, pattern in SIGNIN_KINDS if pattern.search(text)]
        if kinds:
            return 'code' if 'code' in kinds and 'passkey' in kinds else kinds[0]
    return None


def signin_name(reason, page):
    """The site's name as the task's blocker says it ("the open Drone Portal tab"), else its address."""
    found = re.search(r"\b(?:the|open)\s+(?:[a-z]+\s+)?([A-Z][\w.]*(?:\s+[A-Z][\w.]*){0,2})\s+(?:login\s+|sign-?in\s+)?tab\b", reason or '')
    return found.group(1) if found else browser_login.site(urllib.parse.urlsplit(page or '').hostname)


def signin_words(row, then=''):
    """Why a run that waits on the owner's sign-in stopped, in plain words and in their language, then what to do (`then`,
    already in it). '' for another stop, or while the site is unknown: the run's own blocker says it then."""
    wait, reason = row.get('preparation_browser') or {}, row.get('preparation_reason')
    if not wait.get('sign_in') or not wait.get('page'):
        return ''
    name = signin_name(reason, wait['page'])
    says = (i18n.t('{} wants a quick check that you’re not a robot.', name) if signin_kind(reason) == 'captcha' else
            i18n.t('{} wants you to sign in first.', name))
    return f'{says} {then}'.strip()


def same_site(a, b):
    """Two hosts of one site: equal, one under the other, or the same last two labels (login.wise.com, wise.com)."""
    a, b = (browser_login.site(urllib.parse.urlsplit(x).hostname if '//' in str(x or '') else x) for x in (a, b))
    if not a or not b:
        return False
    return a == b or a.endswith('.' + b) or b.endswith('.' + a) or a.split('.')[-2:] == b.split('.')[-2:]


TAB_LOOK = 5  # seconds: how often the cards read which tabs the Machine's browser has open (View in browser)


PEEK_EVERY = 2  # seconds: one look per task at most this often, however many dashboards watch


PEEK_WIDTH = 800  # pixels across: enough for a thumbnail and its larger view, small to send


def browser_result(call):
    """The JSON a browser step answered with (OpenClaw wraps it as text between markers), or {}. A fast step's: its tab
    and the address it ended on."""
    if call['tool'] == run_calls.FAST_STEP:
        try:
            page = json.loads(call['result'] or '{}')['details']['page']
            return {'targetId': step_params(call).get('targetId'), 'url': page['url']}
        except (ValueError, TypeError, KeyError):
            return {}
    try:
        content = json.loads(call['result'] or '{}').get('content') or []
        text = next(c['text'] for c in content if isinstance(c, dict) and isinstance(c.get('text'), str) and '---\n' in c['text'])
        found = json.JSONDecoder().raw_decode(text.split('---\n', 1)[1].lstrip())[0]  # of several (a step that opened a tab) the first: where the run went
    except (ValueError, TypeError, AttributeError, StopIteration, IndexError, KeyError):
        return {}
    return found if isinstance(found, dict) else {}


def stands(call):
    """Where our own engine said this step left the run (Browser.stands in machine/engine/tools/browser.py): {tab, open}, or None for
    another step, one without an answer yet, or one from before it said so. Its tabs are the task's own: the engine uses no other."""
    try:
        found = json.loads(call['result'] or '{}').get('stands') if call['tool'] == 'browser' else None
    except (ValueError, TypeError, AttributeError):
        return None
    return found if isinstance(found, dict) and isinstance(found.get('open'), list) else None


def web_address(url):
    return isinstance(url, str) and urllib.parse.urlsplit(url).scheme in ('http', 'https')


def stood(calls, ended):
    """task_page of a run whose steps say where they stood (`calls` newest first). ended: it is over and not stuck, so the tabs it only
    read in are closed: then the last one that stayed, for the owner to go on in. None when it had none."""
    seen = [s for s in map(stands, calls) if s]
    tabs = [s['tab'] for s in seen if s.get('tab')]
    if not tabs:
        return None
    there = seen[0]['open']
    last = (ended and next((t for t in tabs if t.get('stays') and t.get('targetId') in there), None)) or tabs[0]
    mine = [t for t in tabs if t.get('targetId') == last.get('targetId')]
    page = next((t for t in mine + tabs if web_address(t.get('url'))), None)
    if not page:
        return None
    title = page.get('title')
    return {'url': page['url'], 'target': page['targetId'] if page.get('targetId') in there else None, 'port': None,
            'title': ' '.join(title.split())[:80] if isinstance(title, str) and title.strip() else None,
            'worked': any(t.get('worked') for t in tabs if t.get('targetId') == page.get('targetId'))}


def opened_tab(call):
    """The tab an open step's answer names, as (DevTools target ID, port, the answer), or None. The port is None when
    the answer carries no DevTools address (OpenClaw's answers stopped carrying `wsUrl`): the tab is then looked for by
    its ID in the Machine's own browser (same_browser), where an ID from another browser matches nothing. An answer
    with an address off this computer names none."""
    found = browser_result(call)
    target, ws = found.get('targetId'), urllib.parse.urlsplit(str(found.get('wsUrl') or ''))
    if not isinstance(target, str) or not re.fullmatch(r'[A-F0-9]{32}', target):
        return None
    if not ws.netloc:
        return target, None, found
    try:
        port = ws.port
    except ValueError:
        return None
    return (target, port, found) if ws.hostname in ('127.0.0.1', 'localhost', '::1') and port else None


def same_browser(base, port):
    """Whether a tab of `port` (opened_tab; None: no address given) is in the browser at DevTools address `base`."""
    return bool(base) and (port is None or urllib.parse.urlsplit(base).port == port)


def run_tab(db, job_id):
    """The tab a running preparation last worked in, as (DevTools target ID, port): the tab of its latest browser step,
    also between its browser steps (while it thinks, or runs a command in between), so the dashboard's live look at it
    stays put until the run closes that tab or ends. Only a tab this task opened itself (by the target ID its own
    `open` step answered with): this run's, or, when this run carries on in a tab an earlier run of the same task opened
    and left open (a retry, after a sign-in or a Change), that run's (own_tab). None otherwise, never another task's tab
    or one the owner uses."""
    try:
        calls = db.execute('SELECT tool,params,result FROM preparation_calls WHERE job_id=? ORDER BY started_at DESC,rowid DESC LIMIT 200',
                           (job_id,)).fetchall()
    except sqlite3.OperationalError:
        return None
    if at := next((s for s in map(stands, calls) if s), None):
        return (at['tab']['targetId'], None) if at.get('tab') else None
    for call in calls:
        last = step_params(call)
        if last:
            return None if last.get('action') == 'close' else own_tab(db, job_id, calls, last.get('targetId') or last.get('label'))
    return None


def own_tab(db, job_id, calls, want):
    """(DevTools target ID, port) of the tab named `want` (a targetId or label a browser step used) that this run
    opened itself, or that an earlier run of the same task opened (a retry, after a sign-in or a Change), while it was
    not closed again. `calls` are this run's (tool, params, result), newest first. None otherwise."""
    def opened(calls, want=None):
        """A run's own tabs, newest first: (target ID, port, every name OpenClaw gave it). With `want`, only that tab
        and only while the run had not closed it again."""
        tabs = []
        for call in calls:
            try:
                given = json.loads(call['params'] or '{}')
            except ValueError:
                continue
            if call['tool'] != 'browser' or not isinstance(given, dict):
                continue
            if want and not tabs and given.get('action') == 'close' and str(want) in (str(given.get('targetId')), str(given.get('label'))):
                return []
            if given.get('action') != 'open':
                continue
            tab = opened_tab(call)
            if not tab:
                continue
            target, port, found = tab
            names = {str(found.get(k)) for k in ('targetId', 'label', 'tabId', 'suggestedTargetId') if found.get(k)}
            if not want or str(want) in names:
                tabs.append((target, port, names))
        return tabs

    mine = next(iter(opened(calls, want)), None)
    if not mine and want:  # carrying on in a tab an earlier run of this same task opened
        try:
            session = db.execute('SELECT session_job_id FROM preparation_runs WHERE job_id=?', (job_id,)).fetchone()
            earlier = db.execute('SELECT job_id FROM preparation_runs WHERE session_job_id=? AND job_id!=? ORDER BY started_at DESC LIMIT 10',
                                 (session[0], job_id)).fetchall() if session else []
        except sqlite3.OperationalError:
            earlier = []
        for run in earlier:
            found = opened(db.execute('SELECT tool,params,result FROM preparation_calls WHERE job_id=? ORDER BY started_at DESC,rowid DESC LIMIT 200',
                                      (run[0],)).fetchall(), want)
            if found:
                mine = found[0]
                break
    return (mine[0], mine[1]) if mine else None


def task_tabs(db, job_id):
    """The DevTools target IDs of the tabs a task's runs opened: this run's and the earlier runs' of the same task (a
    retry, after a sign-in or a Change), from the answers of their own open steps (opened_tab, as own_tab reads them),
    and for our own engine all it had open, also those a page opened (stands).
    Never another task's tab: only this task's runs."""
    try:
        session = db.execute('SELECT session_job_id FROM preparation_runs WHERE job_id=?', (job_id,)).fetchone()
        jobs = [job_id] + [r[0] for r in db.execute('SELECT job_id FROM preparation_runs WHERE session_job_id=? AND job_id!=? ORDER BY started_at DESC LIMIT 10',
                                                    (session[0], job_id))] if session else [job_id]
        calls = [c for j in jobs for c in db.execute("SELECT tool,params,result FROM preparation_calls WHERE job_id=? AND tool='browser' ORDER BY started_at DESC,rowid DESC LIMIT 200", (j,))]
    except sqlite3.OperationalError:
        return set()
    found = {t for call in calls for t in (stands(call) or {}).get('open', ()) if isinstance(t, str)}
    for call in calls:
        try:
            given = json.loads(call['params'] or '{}')
        except ValueError:
            continue
        if not isinstance(given, dict) or given.get('action') != 'open':
            continue
        tab = opened_tab(call)
        if tab:
            found.add(tab[0])
    return found


def browser_link(config):
    """Where the owner sees the assistant's browser: `browser_url` (a hosted machine's viewer behind its sign-in, or
    the local noVNC viewer of browser_viewer.py), else with `browser_vnc` the dashboard's own live view of this
    computer's screen. None: the dashboard only brings the tab to the front; it does that with a link too."""
    url = str(config.get('browser_url') or '')
    if urllib.parse.urlsplit(url).scheme in ('http', 'https'):
        return url
    if config.get('browser_vnc') and config.get('dashboard_host'):
        return 'https://' + str(config['dashboard_host']) + browser_viewer.view_link(config.get('dashboard_path', '/'), config.get('browser_novnc') or browser_viewer.WEB)
    return None


FINAL_STEPS = ('submit', 'pay', 'book', 'sign', 'confirm', 'order', 'apply')  # outcome:'your_step': the click left to the owner


BROWSER_WORK = ('act', 'upload', 'dialog')  # browser steps that change a page (type, click, choose, upload, answer a dialog)


SECRET_PARAM = re.compile(r'(?i)^(?:.*(?:token|secret|passw(?:or)?d|pwd|session|sess|sid|auth|signature|credential|api_?key|jwt|otp|nonce|ticket|saml).*|key|sig|code|state|hash|x-amz-.*)$')


def safe_link(url):
    """An http(s) address that is fine to show or send: no user name or password, no query value whose name looks
    like a token, key, signature or session, and no fragment that carries one. None for anything else."""
    parts = urllib.parse.urlsplit(str(url or '').strip())
    if parts.scheme not in ('http', 'https') or not parts.hostname:
        return None
    query = urllib.parse.urlencode([(k, v) for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=True) if not SECRET_PARAM.match(k)])
    fragment = '' if '=' in parts.fragment or re.search(r'(?i)token|secret|session', parts.fragment) else parts.fragment
    host = parts.hostname if not parts.port else f'{parts.hostname}:{parts.port}'
    host = f'[{host}]' if ':' in parts.hostname else host
    return urllib.parse.urlunsplit((parts.scheme, host, parts.path, query, fragment))


def task_page(db, suggestion_id):
    """The page a task's own browser work ended on, for its card's View in browser: {url, target, port, title, worked}
    from the newest run of this task that used the browser. `url` is the last address that run recorded for the tab
    its last browser step used (a step's answer says where the tab is now; else the address it opened), `target` that
    tab's DevTools ID when this task opened it and did not close it again (own_tab), `worked` whether a step there
    changed a page (typed, clicked, uploaded), not only read it. None without browser steps. Never another task's tab:
    only this task's runs and the tabs they named."""
    try:
        jobs = [r[0] for r in db.execute('SELECT job_id FROM preparation_runs WHERE suggestion_id=? ORDER BY started_at DESC LIMIT 20', (suggestion_id,))]
        current = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
        if current and current[0] not in jobs:
            jobs.insert(0, current[0])
        used = {r[0] for r in db.execute(f"SELECT DISTINCT job_id FROM preparation_calls WHERE tool IN {run_calls.BROWSER_TOOLS} AND job_id IN ({','.join('?' * len(jobs))})", jobs)} if jobs else set()
        for job in [j for j in jobs if j in used]:  # one that only just began, or never got to a page, has none: then the one before it
            run = db.execute('SELECT status,finished_at FROM preparation_runs WHERE job_id=?', (job,)).fetchone()
            calls = db.execute('SELECT tool,params,result FROM preparation_calls WHERE job_id=? ORDER BY started_at DESC,rowid DESC LIMIT 200', (job,)).fetchall()
            page = stood(calls, bool(run and run[1] and run[0] != 'blocked')) if any(map(stands, calls)) else left_off(db, job, calls)
            if page:
                return page
    except sqlite3.OperationalError:
        pass
    return None


def left_off(db, job, calls):
    """task_page of one run by the tabs its steps and their answers name: through OpenClaw, or from before the engine said where it stood."""
    steps = [(step_params(c), c) for c in calls if c['tool'] in run_calls.BROWSER_TOOLS]
    if not steps:
        return None
    want = next((p.get('targetId') or p.get('label') for p, _ in steps if p.get('targetId') or p.get('label')), None)
    want = want if isinstance(want, str) and want else None
    closed = want and any(p.get('action') == 'close' and want in (str(p.get('targetId')), str(p.get('label'))) for p, _ in steps[:1])
    tab = None if closed else own_tab(db, job, calls, want)
    names = {want, tab[0] if tab else None} - {None}  # a step names its tab by label or ID; its answer by ID
    url = title = None
    for given, call in steps:
        if given.get('action') == 'tabs':
            continue  # a tab list names every tab, never this task's own
        answer = browser_result(call)
        found_names = {str(answer.get(k)) for k in ('targetId', 'label', 'tabId', 'suggestedTargetId') if answer.get(k)}
        for found, named in ((answer.get('url'), found_names), (given.get('url') or given.get('targetUrl'), {str(given.get('targetId')), str(given.get('label'))})):
            if isinstance(found, str) and urllib.parse.urlsplit(found).scheme in ('http', 'https') and (want is None or names & named):
                url, title = found, answer.get('title') if found == answer.get('url') else None
                if tab and want == answer.get('tabId') and answer.get('targetId') in task_tabs(db, job) - {tab[0]}:  # the same short name, for another tab in an earlier run
                    tab = answer['targetId'], None
                break
        if url:
            break
    url = url or run_page(db, job, calls)
    if not url:  # no step said where the tab it named was: the last page it opened itself, in the tab that open made
        for given, call in steps:
            answer, own = browser_result(call), opened_tab(call)
            if given.get('action') == 'open' and web_address(found := answer.get('url') or given.get('url') or given.get('targetUrl')):
                gone = own and any(p.get('action') == 'close' and own[0] == p.get('targetId') for p, _ in steps)
                return {'url': found, 'target': own[0] if own and not gone else None, 'port': own[1] if own else None, 'title': None, 'worked': False}
        return None
    return {'url': url, 'target': tab[0] if tab else None, 'port': tab[1] if tab else None,
            'title': ' '.join(str(title).split())[:80] if isinstance(title, str) and title.strip() else None,
            'worked': any(p.get('action') in BROWSER_WORK and (want is None or names & {str(p.get('targetId')), str(p.get('label'))}) for p, _ in steps)}


PANE_QUERY = 'autoconnect=1&reconnect=1&resize=remote&path=browser/websockify'  # noVNC's own settings, any release


def browser_view_link(config, suggestion_id):
    """The dashboard address that shows a task's page in the Machine's own browser (View in browser, also from
    Telegram): it brings that tab to the front, or reopens it there, then opens the browser's viewer. None without a
    dashboard address. It carries only the task's ID, never the page's address."""
    return dashboard_link(config, '#browser-for=' + suggestion_id) or None


def transcript_tool_calls(session_key, agent_db=None, limit=4, scan=60):
    """[(at, tool name, arguments)] of the latest tool calls in an agent session, newest first, read from the
    agent's own transcript (read-only). Best effort: a missing or busy transcript gives none."""
    path = agent_db or AGENT_DB
    if not Path(path).exists():
        return []
    try:
        with contextlib.closing(sqlite3.connect(f"file:{path}?mode=ro", uri=True, timeout=1)) as db:
            session = db.execute('SELECT session_id FROM session_windows WHERE session_key=? ORDER BY created_at DESC LIMIT 1',
                                 (session_key,)).fetchone()
            if not session:
                return []
            rows = db.execute('SELECT created_at,event_json,event_zstd FROM transcript_events WHERE session_id=? ORDER BY seq DESC LIMIT ?',
                              (session[0], scan)).fetchall()
    except sqlite3.Error:
        return []
    calls = []
    for created_at, text, packed in rows:
        if text is None and packed is not None:
            try:
                from compression import zstd
                text = zstd.decompress(packed).decode()
            except Exception:
                continue
        if not text or '"toolCall"' not in text:
            continue
        try:
            event = json.loads(text)
        except ValueError:
            continue
        message = event.get('message') if isinstance(event.get('message'), dict) else {}
        if message.get('role') != 'assistant' or not isinstance(message.get('content'), list):
            continue
        for part in reversed(message['content']):
            if isinstance(part, dict) and part.get('type') == 'toolCall':
                arguments = part.get('arguments') if isinstance(part.get('arguments'), dict) else {}
                calls.append((dt.datetime.fromtimestamp(created_at / 1000, dt.timezone.utc).isoformat(), part.get('name'), arguments))
        if len(calls) >= limit:
            break
    return calls[:limit]


# What a running preparation is doing, for its to-do (the Preparing line) and the browser's note: one plain line per
# kind of step. The kind is the step itself, as preparation_calls records it: the tool the run called and that call's
# own action. Never the title or other words the model wrote about it (those stay in the to-do's chat, under its
# folded steps). None is plumbing that shows nothing. A kind not named here says PREPARING_OTHER, never its raw text.
PREPARING_OTHER = 'Working on it'
PREPARING_CONNECTED = 'Checking a connected app'  # a tool of an app the owner connected (named <app>__<tool>), service_lookup or owner_notes
PREPARING_TOOLS = {'read': 'Reading a file', 'write': 'Writing notes', 'edit': 'Writing notes', 'web_search': 'Searching the web',
                   'web_fetch': 'Reading a web page', 'memory_search': 'Searching memory', 'memory_get': 'Searching memory',
                   'service_lookup': PREPARING_CONNECTED, 'owner_notes': PREPARING_CONNECTED, 'own_records': 'Searching memory',
                   'pdf': 'Reading the PDF', 'view_image': 'Looking at a picture',
                   'image': 'Looking at a picture',
                   # waiting on its own earlier step, reading its own instructions, finding a tool
                   'wait': None, 'process': None, 'skills_read': None, 'skills_search': None, 'tool_search': None,
                   'tool_describe': None, 'tool_call': None}
# The browser tool moved between the owner's Chrome and the Machine's own (machine/browser_control.py,
# preparation_state.note_route): 'machine' when their Chrome went mid-run, 'computer' when a task borrowed it
PREPARING_ROUTE = {'machine': 'Carried on in the Machine instead', 'computer': 'Continued in Chrome on the computer'}
PREPARING_BROWSER = {'open': 'Opening a page', 'navigate': 'Opening a page', 'snapshot': 'Reading the page',
                     'screenshot': 'Reading the page', 'pdf': 'Reading the page', 'console': 'Reading the page',
                     'act': 'Working on the page', 'upload': 'Working on the page', 'dialog': 'Working on the page',
                     'status': None, 'start': None, 'stop': None, 'profiles': None, 'tabs': None, 'focus': None, 'close': None}
PREPARING_CALENDAR = 'Checking the calendar'
PREPARING_ACTIONS = {'events': 'Reading the messages', 'read_around': 'Reading the messages', 'filter_messages': 'Reading the messages',
                     'slack_read': 'Reading the messages', 'mail_attachment': 'Reading the attachment',
                     'meeting_notes': PREPARING_CALENDAR, 'graph': 'Looking up people and projects', 'status': 'Checking the to-do', 'related': 'Looking for related to-dos',
                     'preparation_history': 'Reading earlier work on this to-do', 'remember_fact': 'Noting something to remember',
                     'promise': 'Noting a promise', 'prepare': 'Saving the result', 'preparation_blocked': 'Noting what is needed'}
PREPARING_MAIL = 'Reading the mail'
PREPARING_DRAFT = 'Writing the draft'
PREPARING_DOC = 'Writing the doc…'  # the app makes a new doc by itself, between two runs (after_doc.goes_on)
PREPARING_PDF = 'Reading the PDF'
PREPARING_START = 'Reading the messages'  # its start is being put together: the messages, notes and files that bear on it
PREPARING_THINKING = 'Thinking'  # no step under way: the model is working out the next one, or writing
PREPARING_NEEDS = 'Working out what’s needed'  # it thinks before any step
PREPARING_NEXT = 'Working out the next step'  # it thinks after a step that wrote or did something, or that failed
PREPARING_RESULT = 'Writing up the result'
_RESULTS, _MESSAGES, _FILE, _PAGE = 'Going through the results', 'Going through the messages', 'Going through the file', 'Going through the page'
# What it thinks about, from the line of its last step: only what that step says for sure. A step not in here: PREPARING_THINKING.
PREPARING_AFTER = {
    'Searching the web': 'Going through the search results', 'Reading a web page': _PAGE, 'Opening a page': _PAGE, 'Reading the page': _PAGE,
    'Reading the messages': _MESSAGES, PREPARING_MAIL: _MESSAGES, 'Reading a file': _FILE, 'Reading the attachment': _FILE, PREPARING_PDF: _FILE,
    'Looking through the files': _RESULTS, PREPARING_CALENDAR: _RESULTS, 'Looking up people and projects': _RESULTS, 'Looking for related to-dos': _RESULTS,
    'Searching memory': _RESULTS, 'Reading earlier work on this to-do': _RESULTS, PREPARING_CONNECTED: _RESULTS, 'Checking GitHub': _RESULTS,
    'Looking at a picture': PREPARING_NEEDS, 'Checking the to-do': PREPARING_NEEDS,
    **dict.fromkeys(('Writing notes', 'Working on the page', 'Noting something to remember', 'Noting a promise', 'Saving the result', PREPARING_DRAFT,
                     *PREPARING_ROUTE.values()), PREPARING_NEXT)}
THINKING_SECONDS = 2  # after a step ended, before it says so: the next step often follows at once
# A command is told by the program it runs, never by the rest of its line. gog is told by its service.
PREPARING_PROGRAMS = {'sleep': None, 'browser-lease.py': None, 'gh': 'Checking GitHub'}
PREPARING_GOG = {'gmail': PREPARING_MAIL, 'calendar': PREPARING_CALENDAR, 'drive': 'Looking through the files'}
MAIL_KINDS = ('gmail.message', 'ms_graph.message', 'outlook.message')


# What the robot does next to a step (dashboard/todos-at-work.js, behind robot_at_work): reads, types, or thinks for the rest
AT_WORK = {
    **dict.fromkeys(('Searching memory', 'Looking up people and projects', 'Looking for related to-dos', 'Looking through the files',
                     'Going through the search results'), 'search'),
    **dict.fromkeys(('Reading a file', 'Reading a web page', 'Looking at a picture', 'Opening a page', 'Reading the page',
                     'Reading the messages', 'Reading the attachment', 'Reading earlier work on this to-do', PREPARING_CALENDAR, PREPARING_MAIL, PREPARING_PDF,
                     _RESULTS, _MESSAGES, _FILE, _PAGE), 'read'),
    **dict.fromkeys(('Writing notes', 'Searching the web', 'Working on the page', 'Noting something to remember', 'Noting a promise',
                     'Saving the result', 'Noting what is needed', PREPARING_DRAFT, PREPARING_DOC, PREPARING_RESULT), 'type')}


# Steps that do or make something, in Talk with the robot's wrench (dashboard/todos-moods.js). The rest looks something up or thinks
AT_IT = frozenset({title for title, look in AT_WORK.items() if look == 'type'} - {'Searching the web', 'Noting what is needed'} | {PREPARING_OTHER})


def at_work(steps):
    """The steps, each with its picture (look: read, type, think or search: machine/turn_steps.py), and does: whether it does or makes something."""
    return [{**step, 'look': AT_WORK.get(step['title'], 'think'), **({'does': True} if step['title'] in AT_IT else {})} for step in steps]


def preparing_command(command):
    """The line for a command, from the program it runs (and gog's service)."""
    try:
        words = shlex.split(command) if isinstance(command, str) else []
    except ValueError:
        return PREPARING_OTHER
    while words and re.fullmatch(r'[A-Za-z_]\w*=.*', words[0]):
        words.pop(0)
    names = [Path(w).name for w in words]
    for name in names[:2]:  # the program, or the script an interpreter runs
        if name in PREPARING_PROGRAMS:
            return PREPARING_PROGRAMS[name]
    if names[:1] == ['gog']:
        return next((PREPARING_GOG[w] for w in names[1:] if w in PREPARING_GOG), PREPARING_OTHER)
    return PREPARING_OTHER


def preparing_line(tool, params, event_kinds=None):
    """One step of a running preparation as its to-do says it: a line, or None for plumbing (see PREPARING_TOOLS).
    event_kinds(ids) gives the kinds of the messages a step reads by ID, so mail reads as mail."""
    params = params if isinstance(params, dict) else {}
    if tool == 'exec':
        return preparing_command(params.get('command'))
    if tool == run_calls.FAST_STEP:
        return PREPARING_BROWSER['act']
    if tool == 'browser':
        request = {**params, **(params['request'] if isinstance(params.get('request'), dict) else {})}
        if params.get('action') == 'act' and request.get('kind') == 'wait':
            return None
        action = params.get('action')
        return PREPARING_BROWSER.get(action, PREPARING_OTHER) if isinstance(action, str) else PREPARING_OTHER
    if tool == 'assistant_signals':
        action = run_calls.call_action(params)
        args = params.get('args') if isinstance(params.get('args'), dict) else {}
        if action == 'events':
            kinds = args.get('kinds') if isinstance(args.get('kinds'), list) else []
            ids = [i for i in args['event_ids'] if isinstance(i, int)][:50] if isinstance(args.get('event_ids'), list) else []
            if not kinds and ids and event_kinds:
                kinds = event_kinds(ids)
            if kinds and all(k == 'calendar.event' for k in kinds):
                return PREPARING_CALENDAR
            if args.get('mailbox') is True or kinds and all(k in MAIL_KINDS for k in kinds):
                return PREPARING_MAIL
        if action == 'mail_attachment' and str(args.get('open') or '').lower().endswith('.pdf'):
            return PREPARING_PDF
        if action == 'prepare' and any(isinstance(a, dict) and a.get('kind') in next_actions.SEND_KINDS
                                       for a in (args.get('next_actions') if isinstance(args.get('next_actions'), list) else [])):
            return PREPARING_DRAFT
        return PREPARING_ACTIONS.get(action, PREPARING_OTHER)
    if tool == 'browser_route':
        return PREPARING_ROUTE.get(params.get('to'))
    if tool == 'read' and str(params.get('path') or '').lower().endswith('.pdf'):
        return PREPARING_PDF
    if tool in PREPARING_TOOLS:
        return PREPARING_TOOLS[tool]
    return PREPARING_CONNECTED if '__' in str(tool) else PREPARING_OTHER


def writing_line(said):
    """The line for a call of The Machine's own tool that the model is still putting down (machine/engine/writing.py), from
    what there is of it: '' until its kind of step is there. What it writes is never in the line."""
    if not isinstance(said, dict) or not PREPARING_ACTIONS.get(said.get('action')):
        return ''
    if said['action'] != 'prepare':
        return preparing_line('assistant_signals', said)
    args = {**said, **(said['args'] if isinstance(said.get('args'), dict) else {})}
    found = args.get('next_actions') or args.get('next_action') or []
    kinds = [a.get('kind') for a in (found if isinstance(found, list) else [found]) if isinstance(a, dict)]
    return PREPARING_DRAFT if any(k in next_actions.SEND_KINDS for k in kinds) else PREPARING_DOC if 'doc_write' in kinds else PREPARING_RESULT


def preparing_now(db, job_id, status, last_line='', writing=''):
    """What a run does while no step of its own is under way, as a last line after its steps: its start being put together,
    what it is writing (writing_line), or what the model thinks about after its last step (last_line). [] while a step
    runs, and just after one."""
    if status == 'starting':
        return [{'title': PREPARING_START, 'at': None}]
    last = db.execute('SELECT max(finished_at),sum(finished_at IS NULL),count(*) FROM preparation_calls WHERE job_id=?', (job_id,)).fetchone()
    if writing and not last[1]:
        return [{'title': writing, 'at': None}]
    if last[1] or last[0] and (dt.datetime.fromisoformat(timeutil.now()) - dt.datetime.fromisoformat(last[0])).total_seconds() < THINKING_SECONDS:
        return []
    failed = db.execute('SELECT error FROM preparation_calls WHERE job_id=? ORDER BY finished_at DESC,rowid DESC LIMIT 1', (job_id,)).fetchone()
    line = PREPARING_NEEDS if not last[2] else PREPARING_NEXT if failed[0] else PREPARING_AFTER.get(last_line, PREPARING_THINKING)
    return [{'title': line, 'at': last[0]}]


def slack_step():
    """The one line of a to-do whose run ended its turn for Slack (preparation_state.waiting_for_slack)."""
    return {'title': i18n.t('Waiting for {}…', 'Slack'), 'at': None, 'waits': True}


def preparation_steps(db, job_id, limit=4, scan=60):
    """The latest steps of a running preparation, oldest first, one plain line each (preparing_line): plumbing left
    out and a line that repeats said once. From the run's own recorded calls; no model call, nothing the model wrote."""
    try:
        calls = db.execute('SELECT tool,params,started_at FROM preparation_calls WHERE job_id=? ORDER BY started_at DESC,rowid DESC LIMIT ?',
                           (job_id, scan)).fetchall()
    except sqlite3.OperationalError:
        return []
    def event_kinds(ids):
        try:
            return [r[0] for r in db.execute("SELECT DISTINCT kind FROM events WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(list(ids)),))]
        except sqlite3.OperationalError:
            return []

    steps = []
    for call in reversed(calls):
        try:
            params = json.loads(call['params'])
        except (TypeError, ValueError):
            params = {}
        line = preparing_line(call['tool'], params, event_kinds)
        if line and not (steps and steps[-1]['title'] == line):
            steps.append({'title': line, 'at': call['started_at']})
    return steps[-limit:]
