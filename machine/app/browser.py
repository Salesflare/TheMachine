"""The dashboard's browser actions (App.action): bringing the browser or a task's page to the front, and signing in to
sites through the encrypted login store (machine/setup/browser_login.py), where what the owner types never reaches a log, the model
or an error message. Moved out of assistant.App's action as is. A mixin of assistant.App (APP_MIXINS)."""
from concurrent.futures import ThreadPoolExecutor
import json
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
from machine import error_feed
import browser_viewer
from machine.sources import login_export_mail
from machine.setup import login_import
from machine import todo_areas
from machine.browser import (browser_lease_script, browser_link, browser_wait, preparation_steps, run_tab,
                             same_site, signin_address, signin_handoff, signin_kind, signin_look, signin_name, signin_rejected, signin_step, SIGNIN_NEAR, SIGNIN_WATCH,
                             same_browser, site_language, task_page, task_tabs)
from machine import browser_control, browser_exit, browser_person
from machine.config import BROWSER_LEASE, LOG
from machine.sources import mail_attachments
import next_actions
from machine import security_levels
import timeutil
from timeutil import now
from machine.runs import preparation_state
import datetime as dt
from machine import todo_states
from machine.owner_error import OwnerError


class MovedOn(Exception):
    """A borrow's blocked run moved on (its retry went elsewhere) before the decision took it."""


def signin_submission(action, host, operation, *args, **kwargs):
    try:
        response = operation(*args, **kwargs)
    except OwnerError:
        browser_login.log_step(action, host, 'refused')
        raise
    result = response['result']
    browser_login.log_step(action, host, 'refused' if result == 'still_here' else result, response.get('page'))
    return response


class BrowserApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'browser_focus': 'browser_focus_action', 'browser_show': 'browser_show_action',
               'browser_login_open': 'browser_login_action', 'browser_login_pages': 'browser_login_action',
               'browser_login_fill': 'browser_login_action', 'browser_login_choose': 'browser_login_action',
               'browser_login_check': 'browser_login_action', 'browser_logins': 'browser_login_action',
               'browser_login_refused': 'browser_login_action', 'browser_login_borrow': 'browser_login_action',
               'browser_login_forget': 'browser_login_action', 'browser_login_rename': 'browser_login_action',
               'browser_login_import': 'browser_login_import_action', 'browser_turn': 'browser_turn_action'}

    def browser_turn_action(self, name, args, owner_dashboard=False):
        """Whether a run's browser call waits: the owner is clicking or typing in the live view; or, `again`, did since the run read `tab`."""
        why = browser_person.TURNS.asked(bool(self.config.get('browser_vnc')) and args.get('acts') is True, args.get('tab'))
        return {'theirs': why == browser_person.WAITS, **({'why': why} if why else {})}

    def browser_login_import_action(self, name, args, owner_dashboard=False):
        """Bringing sign-ins in from a password manager (machine/setup/login_import.py): an export file, the manager's export page in
        the Machine's browser (export: the owner signs in and exports there; export_check picks up the file), or
        1Password's op or LastPass's lpass when the owner has signed in to it on this computer, then a review where the
        owner ticks which to keep. Owner, dashboard only; passwords never come back in an answer."""
        if not owner_dashboard:
            raise OwnerError('Only the owner imports sign-ins, from the dashboard')
        logins = browser_login.LoginStore(Path(self.config['database']).expanduser().parent)
        step = args.get('do')
        if step == 'tools':  # both at once: each check may take its whole timeout, and the call has to answer in time
            with ThreadPoolExecutor(len(login_import.TOOLS)) as pool:
                return {'tools': dict(zip(login_import.TOOLS, pool.map(login_import.tool_state, login_import.TOOLS)))}
        if step == 'file':
            kind, rows, skipped = login_import.parse(args.get('text'))
            return login_import.start(kind, rows, skipped, logins)
        if step == 'tool':
            manager = args.get('manager') if args.get('manager') in login_import.TOOLS else None
            if not manager:
                raise OwnerError('Which password manager?')
            return login_import.start(manager, login_import.tool_list(manager), 0, logins)
        if step == 'export':
            base = (browser_login.endpoints(self.config) or [None])[0]
            if not base:
                raise OwnerError('Your Machine has no browser. Use an export file instead.')
            # Answers at once: the page opens (the browser may start first) and comes to the front in the export's own
            # thread, and export_check says how far it got.
            opened = login_import.export_open(base, args.get('manager'), Path(self.config['database']).expanduser().parent, logins,
                                              shown=lambda tab: browser_viewer.focus(None, base, target=tab),
                                              mail=lambda manager, since, seen: login_export_mail.link(self.config, manager, since, seen))
            return {'watch': opened['watch'], 'view': browser_link(self.config), 'page': login_import.EXPORT_PAGES[args['manager']]}
        if step == 'export_check':
            return login_import.export_check(args.get('watch'))
        if step == 'export_stop':
            return {'stopped': login_import.export_stop(args.get('watch'))}
        if step == 'keep':
            return {'kept': login_import.keep(logins, args.get('token'), args.get('keys'), args.get('account'))}
        if step == 'drop':
            return {'dropped': login_import.drop(args.get('token'))}
        raise OwnerError('Which step?')

    def task_area(self, suggestion_id):
        """A to-do's area (todo_areas.current: 'personal', 'work' or a company), or None when unknown."""
        store = getattr(self, 'store', None)
        if store is None or not isinstance(suggestion_id, str):
            return None
        try:
            with store.connect() as db:
                row = db.execute('SELECT account_ids,area FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        except sqlite3.Error:
            return None
        return todo_areas.current(row[0], self.config.get('accounts', []), row[1]) if row else None

    def browser_focus_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner brings the browser to the front, from the dashboard')
        page, unknown = args.get('page') if isinstance(args.get('page'), str) else None, {}
        if isinstance(args.get('suggestion_id'), str):  # a task's own tab, never another task's
            page = self.signin_page(args['suggestion_id']) or self.preparing_page(args['suggestion_id'])
            if page:
                return self.task_front(page)
            if not signin_handoff(self.signin_reason(args['suggestion_id'])):
                return {'shown': False, 'unknown': True}
            unknown = {'unknown': True}  # it waits on a sign-in there: the browser as it is, for the owner to find the page
        shown = browser_viewer.focus(page, self.config.get('browser_cdp_url') or browser_viewer.CDP_URL)
        return {'shown': shown is not None, **unknown}

    def browser_show_action(self, name, args, owner_dashboard=False):
        if not owner_dashboard:
            raise OwnerError('Only the owner opens a task’s page in the browser, from the dashboard')
        if not isinstance(args.get('suggestion_id'), str):
            raise OwnerError('Which task?')
        return self.browser_show(args['suggestion_id'])

    def browser_login_action(self, name, args, owner_dashboard=False):
        # A separate path: what the owner types goes into the page and, when asked, the encrypted store, never
        # into a log, the model or an error message (see machine/setup/browser_login.py).
        if not owner_dashboard:
            raise OwnerError('Only the owner signs in to sites, from the dashboard')
        logins = browser_login.LoginStore(Path(self.config['database']).expanduser().parent)
        if name == 'browser_login_open':
            if not isinstance(args.get('suggestion_id'), str):
                raise OwnerError('Which task?')
            return self.signin_open(args['suggestion_id'])
        if name == 'browser_login_refused':
            # the dialog asks while it is open: did the site refuse this browser's sign-in? Then it offers the owner's Chrome
            if not isinstance(args.get('suggestion_id'), str):
                raise OwnerError('Which task?')
            return {'offer': self.signin_refused(args['suggestion_id'])}
        if name == 'browser_login_borrow':
            # the owner's own click on that offer: the only thing that borrows their Chrome
            if not isinstance(args.get('suggestion_id'), str) or not isinstance(args.get('offer'), str):
                raise OwnerError('Which task?')
            return self.borrow_on_click(args['suggestion_id'], args['offer'])
        if name == 'browser_login_check':
            # The owner closed the browser (its pane, the dialog's view): look now rather than at the next round, so a
            # task whose sign-in is done carries on at once. Read-only, the same look as watch_sign_ins.
            return {'resumed': self.watch_sign_ins(now=True)}
        if name == 'browser_login_pages' and isinstance(args.get('watch'), str):
            # the dialog after a sign-in it sent waits on the owner elsewhere (approving it in the site's app)
            page, host = args['watch'], args.get('host')
            states = self.__dict__.setdefault('signin_watch_states', {})
            try:
                seen = browser_login.watch(self.config, page)
            except OwnerError:
                browser_login.log_step('browser_login_watch', host, 'refused')
                raise
            step = seen['state']
            if step == 'waiting':
                states.pop(page, None)
            elif states.get(page) != step:
                states[page] = step
                if len(states) > 32:
                    states.pop(next(iter(states)))
                browser_login.log_step('browser_login_watch', host, 'next' if step == 'form' else step, seen.get('page'))
            if seen['state'] == 'captcha' and isinstance(args.get('host'), str):
                self.exit_challenges([(args['host'], 'captcha')])
            if seen['state'] == 'done' and isinstance(args.get('host'), str):
                task = args.get('suggestion_id') if isinstance(args.get('suggestion_id'), str) else None
                seen['resumed'] = self.resume_signed_in(host=args['host'], suggestion_id=task)
            return seen
        if name == 'browser_login_pages':
            account = args.get('account') if isinstance(args.get('account'), str) else None
            found = browser_login.pages(self.config, logins, account)
            # No form, but a bot wall in front of the site: the dialog says so (and, hosted, how to get past it)
            walls = [] if found else browser_login.walls(self.config, account)
            self.exit_challenges([(p['host'], 'checkpoint' if p.get('code') and not (p.get('username') or p.get('password')) else 'signin')
                                  for p in found] + [(w['host'], 'wall') for w in walls])
            if isinstance(args.get('suggestion_id'), str):
                # For a task, only the sign-in on the site its own run left off at; unknown: none, never a guess.
                page = self.signin_page(args['suggestion_id'])
                found = [p for p in found if page and same_site(p['host'], page)]
                walls = [w for w in walls if page and same_site(w['host'], page)]
                # Which saved account this to-do uses there: chosen before, the only one, or the one named for its
                # Work or Personal side; None when that is unclear, and the dialog asks once. `side`: what Save as
                # starts at for a new one.
                area = self.task_area(args['suggestion_id']) if found else None
                for p in found:
                    p['pick'] = logins.pick(p.get('origin'), args['suggestion_id'], area) if p.get('accounts') else None
                    p['side'] = browser_login.side_of(area)
                hosts = [p['host'] for p in found] + [w['host'] for w in walls] + ([urllib.parse.urlsplit(page).hostname] if page else [])
                return {'pages': found, 'walls': walls, 'task_site': browser_login.site(urllib.parse.urlsplit(page).hostname) if page else None,
                        **self.exit_away(hosts)}
            return {'pages': found, 'walls': walls, **self.exit_away([p['host'] for p in found] + [w['host'] for w in walls])}
        if name == 'browser_logins':
            store = getattr(self, 'store', None)
            if store is None:
                return {'logins': logins.list()}
            with store.connect() as db:
                offer = security_levels.save_logins(db)
            return {'logins': logins.list(), 'save': offer}
        if name == 'browser_login_rename':  # Sign-ins: a sign-in's side (Work, Personal, or not set), changeable any time
            if not isinstance(args.get('id'), str) or not isinstance(args.get('account'), str):
                raise OwnerError('Which sign-in?')
            return {'renamed': logins.rename(args['id'], args['account'])}
        if name == 'browser_login_forget':
            if args.get('all') is True:  # Settings, Security: Forget all saved sign-ins
                return {'forgotten': logins.forget_all()}
            return {'forgotten': logins.forget(args.get('id') if isinstance(args.get('id'), str) else args.get('site'))}
        host = args.get('host') if isinstance(args.get('host'), str) else ''
        if name == 'browser_login_choose':  # the page's own "use another method" or "resend": a click, nothing typed
            return signin_submission(name, host, browser_login.choose, self.config, args.get('page'), host, args.get('option'))
        username, password = (v if isinstance(v, str) else None for v in (args.get('username'), args.get('password')))
        task = args.get('suggestion_id') if isinstance(args.get('suggestion_id'), str) else None
        origins, used = None, args.get('use_saved')
        if used is True or isinstance(used, str):
            # A saved sign-in: by its id (an account), or, from an older dashboard, the one for this host. It only
            # ever goes into a page on one of its own exact origins (fill checks).
            saved = logins.get(used if isinstance(used, str) else host)
            if not saved:
                browser_login.log_step(name, host, 'refused')
                raise OwnerError('Nothing is saved for ' + browser_login.site(host))
            username, password, origins = username or saved.get('username'), saved.get('password'), list(saved.get('origins') or [])
        code = args.get('code') if isinstance(args.get('code'), str) else None
        seen = {}
        done = signin_submission(name, host, browser_login.fill, self.config, args.get('page'), host,
                                 username, password, code, origins=origins, seen=seen)
        if done['result'] == 'approve':
            self.__dict__.get('signin_watch_states', {}).pop(args.get('page'), None)
        if isinstance(used, str) and task:
            logins.remember(task, used)  # asked once: this to-do uses that account from now on
        may_save = True
        if getattr(self, 'store', None) is not None:
            with self.store.connect() as db:
                may_save = security_levels.save_logins(db)  # Careful: Save for next time isn't offered
        # A two-step sign-in (the username, Next, then the password on its own page) saves at the password step, where
        # the page no longer asks for the username: the dialog sends the one typed at the earlier step on this host as
        # `save_username`, kept with the password but never typed into the page.
        earlier = args.get('save_username')
        if not username and isinstance(earlier, str) and 0 < len(earlier) <= 1000 and '\n' not in earlier and '\r' not in earlier:
            username = earlier
        if may_save and args.get('save') is True and not used and done['result'] != 'still_here' and (username or password):
            saved_id = logins.save(seen.get('origin') or host, username, password, account=args.get('account'))
            if task:
                logins.remember(task, saved_id)
        if done['result'] == 'done':  # no sign-in form left: the task that waited on it carries on
            task = args.get('suggestion_id') if isinstance(args.get('suggestion_id'), str) else None
            done['resumed'] = self.resume_signed_in(host=host, suggestion_id=task)
        return done

    def peek_target(self, job_id):
        """(DevTools address, target ID) of the tab a running preparation works in (run_tab: also between its browser
        steps, so its card and chat keep the picture until it is done with the browser), in the browser this install's
        DevTools address points at (loopback only); None when it uses another browser or none."""
        with self.store.connect() as db:
            tab = run_tab(db, job_id)
        base = (browser_login.endpoints(self.config) or [None])[0]
        if not tab or not same_browser(base, tab[1]):
            return None
        return base, tab[0]

    def browser_now(self):
        """What this Machine's own browser is doing, for the note in its viewer and its Stop (in the viewer and the
        dashboard's Browser pane): the running tasks that use it (to-do ID, title and latest step), the one on the tab
        in front first, and the ones waiting there for the owner to sign in (title and site). Nothing else."""
        with self.store.connect() as db:
            rows = db.execute("SELECT p.job_id,p.session_job_id,p.suggestion_id,p.status,p.reason,s.title FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id "
                              "WHERE p.status IN ('starting','running','blocked') ORDER BY p.updated_at DESC LIMIT 20").fetchall()
            waits = {r['job_id']: browser_wait(db, r['job_id'], r['status'], reason=r['reason']) for r in rows if r['status'] == 'blocked'}
            try:
                used = {r['job_id'] for r in rows if r['status'] != 'blocked' and db.execute(
                    f"SELECT 1 FROM preparation_calls WHERE job_id=? AND tool IN {preparation_state.BROWSER_TOOLS} LIMIT 1", (r['job_id'],)).fetchone()}
            except sqlite3.OperationalError:
                used = set()
            tabs = {j: run_tab(db, j) for j in used} if len(used) > 1 else {}
        front = self.front_tab(tabs) if tabs else None
        working, waiting = [], []
        for r in rows:
            title = ' '.join(str(r['title'] or '').split())[:120]
            if r['status'] == 'blocked':
                wait = waits.get(r['job_id'])
                if wait and wait['sign_in']:
                    waiting.append({'title': title, 'site': signin_name(r['reason'], wait['page'])})
            elif r['job_id'] in used:  # a run that has used the browser counts until it ends, so the note doesn't flicker
                with self.store.connect() as db:
                    steps = preparation_steps(db, r['job_id'], 1)
                item = {'id': r['suggestion_id'], 'title': title, 'step': steps[-1]['title'] if steps else None}
                working.insert(0, item) if front and front == tabs.get(r['job_id']) else working.append(item)
        return {'working': working[:3], 'waiting': waiting[:3]}

    def front_tab(self, tabs):
        """Which of these runs' tabs (job ID: (target ID, port)) the browser shows now: the one whose page is visible,
        read over DevTools without bringing anything to the front. None when none is, or the browser can't say."""
        base = (browser_login.endpoints(self.config) or [None])[0]
        for tab in dict.fromkeys(t for t in tabs.values() if t and same_browser(base, t[1])):
            try:
                with browser_login.browser_cdp.Session(base, tab[0], timeout=2) as session:
                    if session.call('Runtime.evaluate', {'expression': 'document.visibilityState', 'returnByValue': True})['result'].get('value') == 'visible':
                        return tab
            except (browser_login.browser_cdp.CdpError, OSError, KeyError, TypeError, AttributeError, ValueError):
                continue
        return None

    def seal_attachments(self, every=60):
        """Email attachments that ended runs took are sealed in place and the runs' readable copies removed
        (machine/sources/mail_attachments.py). The first time after a start covers every earlier run; with protection off, sealed
        attachments are opened again instead."""
        last = self.__dict__.get('attachments_swept')
        if last and time.monotonic() - last[0] < every:
            return
        started, store = now(), next_actions.attachment_store(self.config)
        if not last and not self.store.protected and (opened := mail_attachments.open_all(self.config, store)):
            LOG.info('email attachments opened: %s', opened)
        if (sealed := mail_attachments.sweep(self.store.connect, self.config, since=last[1] if last else None, store=store)):
            LOG.info('email attachments sealed: %s', sealed)
        self.attachments_swept = (time.monotonic(), started)

    def flag_browser_waits(self):
        """A sent card is redrawn once when its running preparation starts waiting on the browser, so it says so and,
        with a viewer link, gets its Open the browser button. A blocked one is redrawn anyway."""
        flagged = self.__dict__.setdefault('browser_flagged', set())
        with self.store.connect() as db:
            # A blocked sign-in is redrawn once too (once per start), so a card from before gets its Sign in button.
            for job in db.execute("SELECT job_id,suggestion_id,status,reason FROM preparations WHERE status IN ('starting','running','blocked')").fetchall():
                if job['job_id'] in flagged or (job['status'] == 'blocked' and not signin_handoff(job['reason'])) or not browser_wait(db, job['job_id'], job['status'], reason=job['reason']):
                    continue
                flagged.add(job['job_id'])
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (job['suggestion_id'],))

    def signin_waits(self):
        """Blocked preparations of open tasks that wait on the owner to sign in: [(suggestion_id, job_id, page)]."""
        found = []
        with self.store.connect() as db:
            for job in db.execute("SELECT p.suggestion_id,p.job_id,p.reason FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id "
                                  f"WHERE p.status='blocked' AND s.status IN {todo_states.sql(todo_states.PREPARING)}").fetchall():
                waiting = signin_handoff(job['reason']) and browser_wait(db, job['job_id'], 'blocked', reason=job['reason'])
                if waiting:
                    found.append((job['suggestion_id'], job['job_id'], waiting.get('page')))
        return found

    def signin_reason(self, suggestion_id):
        with self.store.connect() as db:
            row = db.execute("SELECT reason FROM preparations WHERE suggestion_id=? AND status='blocked'", (suggestion_id,)).fetchone()
        return row[0] if row else None

    def signin_tabs(self):
        """The shared browser's open pages, [{id, url}] (DevTools on loopback only)."""
        base = browser_login.endpoints(self.config)[0]
        return [{'id': t.get('id'), 'url': t.get('url') or ''} for t in browser_login.browser_cdp._http(base, '/json/list', timeout=3) if t.get('type') == 'page']

    def signin_open(self, suggestion_id):
        """The sign-in dialog for a task: its sign-in page in front in the shared browser, reopened from the address
        its own run left off at when that tab is gone. Returns what the dialog shows: {state, site, kind, view}."""
        page = self.signin_page(suggestion_id)
        view = browser_link(self.config)
        if not page:
            browser_login.log_step('browser_login_open', None, 'elsewhere')
            return {'state': 'unknown', 'site': None, 'kind': None, 'view': view}
        reason = self.signin_reason(suggestion_id)
        opened = self.__dict__.setdefault('signin_opened', {})
        self.signin_near = time.monotonic() + SIGNIN_NEAR[1]  # they are signing in now: a quick one is seen too
        try:
            tabs = self.signin_tabs()
        except (browser_login.browser_cdp.CdpError, OSError, TypeError, AttributeError):
            browser_login.log_step('browser_login_open', urllib.parse.urlsplit(page).hostname, 'refused')
            raise OwnerError('I couldn’t reach the browser on this computer') from None
        same = [t for t in tabs if same_site(t['url'], page)]
        if len(same) > 1:  # the one its run was in
            with self.store.connect() as db:
                left = (task_page(db, suggestion_id) or {}).get('target')
            same.sort(key=lambda t: (t['id'] != left, t['url'] != page))
        mine = [t for t in tabs if t['id'] == opened.get(suggestion_id)] + same
        if mine:  # followed from here on, also through an identity provider on another host
            state, url, opened[suggestion_id] = 'open', mine[0]['url'], mine[0]['id']
        else:
            url = site_language(page, self.config)  # LinkedIn's in the owner's language
            try:
                opened[suggestion_id] = browser_login.browser_cdp.open_tab(browser_login.endpoints(self.config)[0], url)
                # only a tab made for this blocked run says anything about it (a borrow); one the dialog found may be
                # another's, and one made for an earlier run of the task says nothing about this one
                with self.store.connect() as db:
                    blocked = db.execute("SELECT job_id FROM preparations WHERE suggestion_id=? AND status='blocked'", (suggestion_id,)).fetchone()
                if blocked:
                    self.__dict__.setdefault('signin_created', {})[suggestion_id] = {'job': blocked[0], 'tab': opened[suggestion_id], 'tried': False}
            except (browser_login.browser_cdp.CdpError, OSError):
                browser_login.log_step('browser_login_open', urllib.parse.urlsplit(page).hostname, 'refused')
                raise OwnerError('I couldn’t open the sign-in page in the browser') from None
            state = 'opened'
        base = browser_login.endpoints(self.config)[0]
        try:
            focused = browser_viewer.focus(url, base, target=opened[suggestion_id])
        except (ValueError, OSError):
            focused = None
        kind = signin_kind(reason, [url])
        browser_login.log_open(base, opened[suggestion_id], url, focused, kind)
        return {'state': state, 'site': signin_name(reason, page), 'kind': kind, 'view': view}

    def browser_show(self, suggestion_id):
        """View in browser: the page a task's own run worked on, in front in the Machine's browser (its own tab, still as
        the run left it), else reopened there from the address the run recorded. Never the owner's own browser and
        never another task's tab. Returns {shown, opened, site, view}: `view` is the browser's viewer, when there is one."""
        with self.store.connect() as db:
            page = task_page(db, suggestion_id)
        view = browser_link(self.config)
        if not page:
            return {'shown': False, 'unknown': True, 'view': view}
        base = browser_login.endpoints(self.config)[0]
        site = browser_login.site(urllib.parse.urlsplit(page['url']).hostname)
        try:
            tabs = self.signin_tabs()
        except (browser_login.browser_cdp.CdpError, OSError, TypeError, AttributeError):
            return {'shown': False, 'site': site, 'view': view, 'error': 'I couldn’t reach the browser on this computer'}
        same_port = page['target'] and same_browser(base, page['port'])
        tab = (next((t for t in tabs if same_port and t['id'] == page['target']), None)
               or next((t for t in tabs if t['id'] == self.__dict__.get('pages_opened', {}).get(suggestion_id)), None))  # opened here before
        opened = False  # another tab on that address can be the owner's, or another task's
        if not tab:  # the tab is gone: the same address again, in the Machine's browser
            try:
                url = site_language(page['url'], self.config)
                tab = {'id': browser_login.browser_cdp.open_tab(base, url), 'url': url}
            except (browser_login.browser_cdp.CdpError, OSError):
                return {'shown': False, 'site': site, 'view': view, 'error': 'I couldn’t open that page in the browser'}
            opened = True
            self.__dict__.setdefault('pages_opened', {})[suggestion_id] = tab['id']
        try:
            shown = browser_viewer.focus(tab['url'], base, target=tab['id']) is not None
        except (ValueError, OSError):
            shown = False
        return {'shown': shown, 'opened': opened, 'site': site, 'view': view}

    def task_front(self, page):
        """Open the browser for a preparing card: the tab on the task's page (same site) in front in the Machine's
        browser, and when the run's tab is gone, that page opened again there, so the owner never lands on a closed or
        unrelated tab. Returns {shown, opened}."""
        base = browser_login.endpoints(self.config)[0]
        opened = None
        try:
            if not any(same_site(t['url'], page) for t in self.signin_tabs()):
                opened = browser_login.browser_cdp.open_tab(base, page)
        except (browser_login.browser_cdp.CdpError, OSError, TypeError, AttributeError, ValueError):
            pass  # can't read the tabs: bring what there is to the front, as before
        try:
            shown = browser_viewer.focus(page, base, target=opened)
        except (ValueError, OSError):
            shown = None
        return {'shown': shown is not None, 'opened': bool(opened)}

    def signin_page(self, suggestion_id):
        """The address a task's blocked sign-in waits on, from its own run steps (run_page), or None."""
        return next((page for task, job, page in self.signin_waits() if task == suggestion_id), None)

    def signin_tabs_of(self, suggestion_id, job, page, tabs):
        """A blocked task's tabs among `tabs`, as (its own tab IDs, the tabs): the ones its runs opened (also on its
        identity provider's site, as Exact's login.exact.com for exactonline.be), the one its sign-in dialog opened,
        and any tab of its site."""
        with self.store.connect() as db:
            own = task_tabs(db, job)
        opened = self.__dict__.get('signin_opened', {}).get(suggestion_id)
        return own, [t for t in tabs if t['id'] in own or t['id'] == opened or same_site(t['url'], page)]

    def fresh_signin(self, suggestion_id, waits=None):
        """What the Machine's browser shows now for the site a task's blocked sign-in waits on, read fresh (Continue,
        or its sign-in seen done), as {state, site, kind} or None when that can't be told (no browser, no site, none
        of its tabs open). 'done': a tab of the site is past its sign-in (signin_look). The task's own tabs still on
        the sign-in step it left there (2026-11-27: the code step, while the owner had signed in in another tab) are
        then opened at the task's address again, so its run reads the page as it is now. 'waiting': no tab of it is
        past the sign-in. Reads addresses and whether a form shows, never what is in one."""
        wait = next(((job, page) for task, job, page in (self.signin_waits() if waits is None else waits) if task == suggestion_id and page), None)
        if not wait:
            return None
        job, page = wait
        try:
            forms = browser_login.pages(self.config)
            tabs = self.signin_tabs()
        except Exception:  # no browser right now: the run looks for itself, as before
            return None
        own, mine = self.signin_tabs_of(suggestion_id, job, page, tabs)
        if not mine:
            return None
        at_signin, past = signin_look(mine, page, forms)
        reason = self.signin_reason(suggestion_id)
        seen = {'site': signin_name(reason, page), 'kind': signin_kind(reason, [t['url'] for t in at_signin])}
        if not past:
            return {**seen, 'state': 'waiting'}
        # Signed in: back to where the task was going (its sign-in page itself only to the site's front page)
        parts = urllib.parse.urlsplit(page)
        again = page if not signin_address(page, page) else urllib.parse.urlunsplit((parts.scheme, parts.netloc, '/', '', ''))
        base = browser_login.endpoints(self.config)[0]
        for tab in at_signin:
            if tab['id'] in own:
                try:
                    browser_login.browser_cdp.navigate(base, tab['id'], again, timeout=15)
                except (browser_login.browser_cdp.CdpError, OSError, ValueError):
                    LOG.info('sign-in tab not reopened suggestion=%s', suggestion_id)
        return {**seen, 'state': 'done'}

    def resume_signed_in(self, host=None, suggestion_id=None, source='signed_in'):
        """Carries on the tasks blocked on a sign-in that is now done: the one named, and those waiting on `host`'s site.
        The same as tapping Continue; nothing here signs in or touches the site, but the task's own tabs left on the
        sign-in step open its page again (fresh_signin). Returns the resumed task ids."""
        resumed = []
        waits = self.signin_waits()
        for task, job, page in waits:
            # Keyed on each task's own site: a sign-in elsewhere never carries a task on, named or not.
            if not (bool(page) and same_site(host, page) if host else task == suggestion_id):
                continue
            self.fresh_signin(task, waits)
            try:
                self.store.decide(task, 'retry', '', 'signed-in:' + job, source)
            except ValueError as error:
                LOG.info('sign-in resume skipped suggestion=%s error=%s', task, error)
                continue
            LOG.info('sign-in resume suggestion=%s source=%s', task, source)
            resumed.append(task)
        return resumed

    def exit_away(self, hosts):
        """{'exit': site} while a listed site's sign-in should wait for the owner's computer (browser_exit.away): the
        dialog asks to open the desktop app, with a way to sign in without it. Nothing otherwise."""
        site = browser_exit.away(self.config, [h for h in hosts if isinstance(h, str)])
        return {'exit': site} if site else {}

    def exit_challenges(self, seen):
        """Count challenges on listed sites soon after their way out changed (browser_exit.challenge), in the error feed:
        fixed words only, the way before and after; never an address, a name or what the page says."""
        store = getattr(self, 'store', None)
        found = [(what, *c) for host, what in seen if (c := browser_exit.challenge(self.config, host, what))]
        if not found or store is None:
            return
        try:
            with store.connect() as db:
                for what, site, before, after in found:
                    LOG.warning('browser exit: %s on %s after %s to %s', what, site, before, after)
                    # the words in the kind (a message's words are scrubbed): BrowserExit.captcha.computer_to_direct
                    error_feed.record(db, 'service', f'BrowserExit.{what}.{before}_to_{after}', '', 'machine/browser_exit.py', site,
                                      None, store.code_version)
        except Exception as failed:  # counting it never stands in the sign-in's way
            LOG.error('browser exit challenge record error=%s', type(failed).__name__)

    def watch_sign_ins(self, every=SIGNIN_WATCH, now=False):
        """Signing in in the browser itself carries on too. While a task waits on a sign-in, look every `every` seconds
        at the shared browser (read-only: which sign-in fields show, never what is in them, and the tabs' addresses).
        The task's site was seen at its sign-in (a form, a sign-in address, its identity provider) and now a tab of it
        is past that with no form: the owner got in, so carry on, once per blocked run. Also for sign-ins with
        nothing to type (itsme or eID, a passkey, a captcha, choosing an account). A form that comes and goes on the same
        address counts; a sign-in that never showed a form or an address of its own doesn't: Continue is for that. `now`:
        look at once (the owner just closed the browser). Returns the tasks it carried on."""
        state = self.__dict__.setdefault('signin_watch', {'next': 0.0, 'seen': set(), 'done': set()})
        if time.monotonic() < state['next'] and not now:
            return []
        state['next'] = time.monotonic() + (min(every, SIGNIN_NEAR[0]) if time.monotonic() < self.__dict__.get('signin_near', 0) else every)
        waits = [(task, job, page) for task, job, page in self.signin_waits() if page and job not in state['done']]
        if not waits:
            state['seen'].clear()
            return []
        resumed = []
        try:
            forms = browser_login.pages(self.config)
            tabs = self.signin_tabs()
        except Exception:  # no browser right now: look again later
            return resumed
        self.signin_tried(tabs)  # also while another run goes and nothing is borrowed
        self.exit_challenges([(f.get('host'), 'signin') for f in forms])  # a run stopped at a sign-in: asked again?
        for task, job, page in waits:
            at, past = signin_look(self.signin_tabs_of(task, job, page, tabs)[1], page, forms)
            if job in state['seen'] and past:
                state['seen'].discard(job)
                state['done'].add(job)
                resumed += self.resume_signed_in(suggestion_id=task)
            elif at or any(same_site(f.get('host'), page) for f in forms):
                state['seen'].add(job)
        return resumed

    def signin_tried(self, tabs):
        """Notes each sign-in dialog's tab seen at the sign-in's email or password step (signin_step), and returns
        the dialogs' tabs {task: {job, tab, tried}}."""
        created = self.__dict__.setdefault('signin_created', {})
        for made in created.values():
            if any(t['id'] == made['tab'] and signin_step(t['url']) for t in tabs):
                made['tried'] = True
        return created

    def signin_refused(self, suggestion_id):
        """The site refused the Machine's browser's sign-in for this task's blocked run: the one-time offer the sign-in
        dialog shows as "Try it in my Chrome", or None. Only while the owner prefers the Machine's own browser with their
        Chrome there to borrow, and only for the live tab the dialog itself opened for that exact blocked run, seen at the
        sign-in's email or password step (signin_tried) and now on the refusal page (signin_rejected). This only offers:
        nothing is borrowed until the owner clicks it (borrow_on_click)."""
        if not browser_control.can_borrow():
            return None
        made = self.__dict__.get('signin_created', {}).get(suggestion_id)
        if not made:
            return None
        with self.store.connect() as db:
            row = db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
        if not row or row['job_id'] != made['job'] or row['status'] != 'blocked':
            return None
        try:
            tabs = self.signin_tabs()
        except Exception:  # no browser right now: nothing to offer
            return None
        self.signin_tried(tabs)
        if not (made['tried'] and any(t['id'] == made['tab'] and signin_rejected(t['url']) for t in tabs)):
            return None
        made.setdefault('offer', secrets.token_urlsafe(16))
        return made['offer']

    def borrow_on_click(self, suggestion_id, offer):
        """The owner clicked "Try it in my Chrome" on the refusal their dialog showed: the task's blocked run is tried
        again in their Chrome (machine/browser_control.py borrow). The click is the evidence: the offer it carries must be
        the one signin_refused gave for that exact blocked run, and it is used once, whatever happens next. Only while no
        other run is going, and only for the retry this starts: the owner's Chrome stands in while that run goes, and is
        given back when it ends, is canceled or replaced (borrow_run)."""
        created = self.__dict__.setdefault('signin_created', {})
        made = created.get(suggestion_id)
        if not made or not made.get('offer') or not secrets.compare_digest(made['offer'], offer):
            raise OwnerError('That sign-in moved on. Open it again from the to-do.')
        created.pop(suggestion_id, None)  # used: once, whatever happens next
        job = made['job']
        at = browser_control.can_borrow()  # the Chrome connected at the click, before any wait: only that one is borrowed
        if not at:
            raise OwnerError('Your Chrome isn’t connected right now.')
        # the refusal is still there now, in that same tab: closed or moved on since the offer, nothing is borrowed
        try:
            live = any(t['id'] == made['tab'] and signin_rejected(t['url']) for t in self.signin_tabs())
        except Exception:
            live = False
        if not live:
            raise OwnerError('That sign-in moved on. Open it again from the to-do.')
        with self.store.connect() as db:
            if browser_control.borrowing() or db.execute("SELECT 1 FROM preparations WHERE status IN ('starting','running') LIMIT 1").fetchone():
                raise OwnerError('Another task is using the browser. Try again once it’s done.')
        borrowed = self.__dict__.setdefault('browser_borrowed', {})
        borrowed[suggestion_id] = {'run': None, 'noted': False}
        # bound to the Chrome connected now: Stop, a revoke, or another Chrome connecting ends it (browser_control)
        if not browser_control.borrow(suggestion_id, lambda: self.borrow_run(suggestion_id), at):
            borrowed.pop(suggestion_id, None)
            raise OwnerError('Your Chrome isn’t connected right now.')
        def check(db):  # still that blocked run, in the decision's own transaction
            row = db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=?', (suggestion_id,)).fetchone()
            if not row or row['job_id'] != job or row['status'] != 'blocked':
                raise MovedOn
        def then(db, result):  # the retry's own run: the only one this borrow follows
            row = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=? AND decision_id=?', (suggestion_id, 'borrowed:' + job)).fetchone()
            borrowed[suggestion_id]['run'] = row['job_id'] if row else None
        self.signin_watch_done(job)
        try:
            self.store.decide(suggestion_id, 'retry', '', 'borrowed:' + job, 'computer', check=check, then=then)
        except (ValueError, MovedOn) as error:
            LOG.info('browser control: borrow skipped suggestion=%s error=%s', suggestion_id, str(error) or 'moved on')
        if borrowed[suggestion_id]['run'] and self.borrow_run(suggestion_id) != 'over':
            LOG.info('browser control: borrowed for suggestion=%s', suggestion_id)
            return {'borrowed': True}
        borrowed.pop(suggestion_id, None)
        browser_control.give_back(suggestion_id)
        raise OwnerError('That sign-in moved on. Open it again from the to-do.')

    def signin_watch_done(self, job):
        """A blocked run the watcher no longer carries on by itself (its retry went elsewhere)."""
        self.__dict__.setdefault('signin_watch', {'next': 0.0, 'seen': set(), 'done': set()})['done'].add(job)

    def borrow_run(self, task):
        """Where a borrowing task's retry is: 'waiting' (queued, or its Try again still on its way), 'running', or 'over'
        (it ended, was canceled, or another run replaced it). Only the run the borrow's own Try again queued counts."""
        seen = self.__dict__.setdefault('browser_borrowed', {}).get(task)
        if seen is None:
            return 'over'
        if seen['run'] is None:
            return 'waiting'
        with self.store.connect() as db:
            row = db.execute('SELECT job_id,status FROM preparations WHERE suggestion_id=?', (task,)).fetchone()
        if row is None or row['job_id'] != seen['run']:
            return 'over'
        if row['status'] == 'queued':
            return 'waiting'
        return 'running' if row['status'] in ('starting', 'running', 'recovering') else 'over'

    def browser_route_step(self):
        """The owner's Chrome in the to-dos' steps (machine/browser_control.py): a running task that used it when it went
        says it carried on in the Machine's own; a borrowing task's retry says so once it starts. A borrow that ended
        (borrow_run 'over', or its time ran out) is forgotten here."""
        changes = browser_control.changes()
        borrowed = self.__dict__.setdefault('browser_borrowed', {})
        if not changes and not borrowed:
            return
        stamp = now()
        browser_control.borrowed()  # ends a borrow whose run is over
        with self.store.connect() as db:
            for to, since in changes:
                since = dt.datetime.fromtimestamp(since, dt.timezone.utc).isoformat()
                for job in db.execute("SELECT DISTINCT p.job_id FROM preparations p JOIN preparation_calls c ON c.job_id=p.job_id "
                                      f"WHERE p.status IN ('starting','running') AND c.tool IN {preparation_state.BROWSER_TOOLS} AND c.started_at>=?", (since,)).fetchall():
                    preparation_state.note_route(db, job['job_id'], to, stamp)
            live = browser_control.borrowing()
            for task, seen in list(borrowed.items()):
                if task not in live:
                    borrowed.pop(task)
                elif seen['run'] and not seen['noted']:
                    preparation_state.note_route(db, seen['run'], 'computer', stamp)
                    seen['noted'] = True

    def hold_browser_lease(self, args, lease_file=BROWSER_LEASE):
        """Claims the shared browser lease for a run at its first browser step, and again before it runs out, so the run
        spends no turns on it; release_finished_browser_lease frees it once the run ended. Returns why the step has to
        wait when another job has the browser to itself, else None (also when the lease can't be claimed: it only keeps
        jobs apart)."""
        job = str(args.get('job_id') or '')
        if args.get('tool') not in preparation_state.BROWSER_TOOLS or not re.fullmatch(r'[a-f0-9]{32}', job):
            return None
        owner = f'assistant-{job[:8]}'
        try:
            until = json.loads(Path(lease_file).read_text())['holders'][owner]['expiresAt']
            if dt.datetime.fromisoformat(until) - timeutil.clock() > dt.timedelta(minutes=15):
                return None
        except (OSError, ValueError, KeyError, TypeError):
            pass
        with self.store.connect() as db:
            if not db.execute("SELECT 1 FROM preparation_runs r JOIN preparations p USING(job_id) WHERE r.job_id=? AND r.finished_at IS NULL "
                              "AND p.status IN ('starting','running')", (job,)).fetchone():
                return None
        claim = [sys.executable, str(browser_lease_script(self.config)), 'claim', '--owner', owner, '--minutes', '30']
        try:
            done = subprocess.run(claim, capture_output=True, text=True, timeout=8)
        except (OSError, subprocess.SubprocessError) as error:
            LOG.warning('browser lease not claimed error=%s', type(error).__name__)
            return None
        if done.returncode != 3:
            return None
        return (f'Another job has the browser to itself ({done.stdout.strip()[:200]}). Wait for it with: {shlex.join([*claim, "--wait", "10"])}; '
                'then take this step again. Still busy after that is a blocker that names the holder.')

    def release_finished_browser_lease(self, lease_file=BROWSER_LEASE):
        """A Do it run holds the browser as `assistant-<first 8 of its job ID>`. Runs can end without
        releasing it (October 13: one blocked itself on its own lease), so free each such holder whose
        run is no longer starting or running. Other owners' leases are never touched. The lease is
        shared since 2026-10-13 (`holders`); the older single `owner` format is still read."""
        try:
            state=json.loads(Path(lease_file).read_text())
            owners=list(state.get('holders') or {})+([state['owner']] if state.get('owner') else [])
        except (OSError,ValueError,AttributeError,TypeError):return False
        released=False
        for owner in owners:
            match=re.fullmatch(r'assistant-([a-f0-9]{8})',str(owner))
            if not match:continue
            with self.store.connect() as db:
                known=db.execute("SELECT finished_at FROM preparation_runs WHERE substr(job_id,1,8)=?",(match[1],)).fetchall()
                if not known or any(not r['finished_at'] for r in known):
                    continue
            subprocess.run([sys.executable,str(browser_lease_script(self.config)),'release','--owner',owner],
                           capture_output=True,timeout=30)
            LOG.info('browser lease released owner=%s (run ended)',owner)
            released=True
        return released
