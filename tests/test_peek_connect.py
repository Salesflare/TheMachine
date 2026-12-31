"""The live look at a preparing card's browser tab, source emails kept in memory for the dashboard, and adding a
source from Connections, Add (onboarding.WebUI)."""
import datetime as dt
import json
import os
import sqlite3
import stat
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import assistant
import onboarding
from machine.runs import preparation_state
from seams import patch_everywhere  # noqa: E402

TAB = 'A0F20ED451EA2A1247613CAB889F3BCB'
OTHER = 'DF829ED2FFBB4631972AF70080134B94'


def opened(target, label, port=18800):
    answer = {'targetId': target, 'url': 'https://example.org/', 'wsUrl': f'ws://127.0.0.1:{port}/devtools/page/{target}',
              'type': 'page', 'suggestedTargetId': label, 'tabId': 't1', 'label': label}
    if port is None:  # OpenClaw's newer answers carry no DevTools address
        del answer['wsUrl']
    text = '\n<<<EXTERNAL_UNTRUSTED_CONTENT id="x">>>\nSource: Browser\n---\n' + json.dumps(answer, indent=2) + '\n<<<END_EXTERNAL_UNTRUSTED_CONTENT id="x">>>'
    return json.dumps({'content': [{'type': 'text', 'text': text}]})


def journal(*calls):
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    db.execute('CREATE TABLE preparations(job_id TEXT,suggestion_id TEXT,status TEXT,started_at TEXT,created_at TEXT)')
    preparation_state.initialize(db)
    for i, (tool, params, result) in enumerate(calls):
        at = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=100 - i)).isoformat()
        db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,?,?,?,?,?)',
                   ('job', str(i), tool, json.dumps(params), result, at))
    return db


class PeekTabTest(unittest.TestCase):
    def test_only_a_tab_the_run_opened_until_it_closes_it(self):
        mine = ('browser', {'action': 'open', 'url': 'https://example.org/'}, opened(TAB, 'bills'))
        self.assertEqual(assistant.run_tab(journal(mine), 'job'), (TAB, 18800))
        self.assertEqual(assistant.run_tab(journal(mine, ('browser', {'action': 'act', 'targetId': 'bills'}, None)), 'job'), (TAB, 18800))
        self.assertEqual(assistant.run_tab(journal(mine, ('browser', {'action': 'snapshot'}, None)), 'job'), (TAB, 18800))
        # Another tab (one an earlier task opened, or the owner's): no look at all.
        self.assertIsNone(assistant.run_tab(journal(mine, ('browser', {'action': 'act', 'targetId': 'someone-else'}, None)), 'job'))
        # Between browser steps (a command, the model thinking) it stays on that tab; closed, it is gone.
        self.assertEqual(assistant.run_tab(journal(mine, ('exec', {'command': 'ls'}, None)), 'job'), (TAB, 18800))
        self.assertIsNone(assistant.run_tab(journal(mine, ('browser', {'action': 'close', 'targetId': 'bills'}, None)), 'job'))
        # A tab list names every tab: it never makes one this run's own.
        listing = ('browser', {'action': 'tabs'}, opened(OTHER, 'theirs'))
        self.assertIsNone(assistant.run_tab(journal(listing, ('browser', {'action': 'act', 'targetId': 'theirs'}, None)), 'job'))
        # Only a browser on this computer.
        far = ('browser', {'action': 'open'}, opened(TAB, 'bills').replace('127.0.0.1', '10.0.0.5'))
        self.assertIsNone(assistant.run_tab(journal(far), 'job'))

    def test_a_tab_an_earlier_run_of_the_same_task_opened(self):
        db = journal(('browser', {'action': 'act', 'targetId': 'bills'}, None))
        for job, session, at, calls in (('first', 'first', '2026-01-01T10:00:00+00:00', [('open', opened(TAB, 'bills'))]),
                                        ('job', 'first', '2026-01-01T10:05:00+00:00', []),
                                        ('other', 'other', '2026-01-01T09:00:00+00:00', [('open', opened(OTHER, 'theirs'))])):
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'done',?)",
                       (job, 's-' + session, session, at))
            for i, (action, result) in enumerate(calls):
                db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,?,?,?,?,?)',
                           (job, f'{job}{i}', 'browser', json.dumps({'action': action}), result, at))
        # A follow-up run (after a sign-in or a Change) carries on in the tab the first run opened: the look follows it.
        self.assertEqual(assistant.run_tab(db, 'job'), (TAB, 18800))
        # Never another task's tab, even one its run opened.
        db.execute("UPDATE preparation_calls SET params=? WHERE job_id='job'", (json.dumps({'action': 'act', 'targetId': 'theirs'}),))
        self.assertIsNone(assistant.run_tab(db, 'job'))
        # Nor a tab the earlier run closed again.
        db.execute("UPDATE preparation_calls SET params=? WHERE job_id='job'", (json.dumps({'action': 'act', 'targetId': 'bills'}),))
        db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES('first','close','browser',?,NULL,'2026-01-01T10:01:00+00:00')",
                   (json.dumps({'action': 'close', 'targetId': 'bills'}),))
        self.assertIsNone(assistant.run_tab(db, 'job'))

    def test_an_answer_without_a_devtools_address_still_names_the_runs_own_tab(self):
        mine = ('browser', {'action': 'open', 'url': 'https://example.org/'}, opened(TAB, 'bills', port=None))
        self.assertEqual(assistant.run_tab(journal(mine, ('browser', {'action': 'act', 'targetId': 'bills'}, None)), 'job'), (TAB, None))
        # Still only this run's own tab, and gone once it closes it.
        self.assertIsNone(assistant.run_tab(journal(mine, ('browser', {'action': 'act', 'targetId': 'theirs'}, None)), 'job'))
        self.assertIsNone(assistant.run_tab(journal(mine, ('browser', {'action': 'close', 'targetId': 'bills'}, None)), 'job'))
        listing = ('browser', {'action': 'tabs'}, opened(OTHER, 'theirs', port=None))
        self.assertIsNone(assistant.run_tab(journal(listing, ('browser', {'action': 'act', 'targetId': 'theirs'}, None)), 'job'))

    def test_the_picture_comes_from_that_tab_only_when_it_is_in_front(self):
        self.look(18800)

    def test_the_picture_without_a_devtools_address_in_the_open_answer(self):
        self.look(None)

    def look(self, port):
        store_dir = tempfile.TemporaryDirectory()
        self.addCleanup(store_dir.cleanup)
        store = assistant.Store(Path(store_dir.name) / 'events.sqlite')
        app = object.__new__(assistant.App)
        app.store, app.config = store, {'accounts': [], 'browser_cdp_url': 'http://127.0.0.1:18800'}
        with store.connect() as db:
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES('s1','d1','job','running',?,?)",
                       (assistant.now(), assistant.now()))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,?,?,?,?,?)',
                       ('job', '1', 'browser', json.dumps({'action': 'open'}), opened(TAB, 'bills', port=port), assistant.now()))
        shown = {'visible': 'hidden'}
        calls = []

        class Tab:
            def __init__(self, base, target, timeout=30):
                calls.append(target)

            def __enter__(self):
                return self

            def __exit__(self, *_):
                pass

            def call(self, method, params=None, keep=None):
                calls.append(method)
                if method == 'Runtime.evaluate':
                    return {'result': {'value': shown['visible']}}
                if method == 'Page.startScreencast':
                    calls.append((params['maxWidth'], keep))
                    return {}
                if method == 'Page.stopScreencast':
                    return {}
                raise AssertionError(method)  # never Page.captureScreenshot: a scaled clip redraws the live page small

            def event(self, method):
                calls.append(method)
                return {'data': 'AAAA', 'sessionId': 1}

        cdp = assistant.browser_login.browser_cdp
        def listed(base, path, **kw):  # the run's tab is in the Machine's browser only; another browser has other tabs
            return [{'id': TAB, 'type': 'page'}, {'id': OTHER, 'type': 'page'}] if base.endswith(':18800') else [{'id': OTHER, 'type': 'page'}]

        with patch.object(cdp, 'Session', Tab), patch.object(cdp, '_http', side_effect=listed):
            self.assertTrue(app.preparation_progress('s1')['peek'])
            self.assertEqual(app.preparation_peek('s1'), {'on': True, 'image': None})  # in the background: never brought forward
            self.assertNotIn('Page.captureScreenshot', calls)
            self.assertNotIn('Page.bringToFront', calls)
            shown['visible'] = 'visible'
            app.peeks.clear()
            self.assertEqual(app.preparation_peek('s1'), {'on': True, 'image': 'data:image/jpeg;base64,AAAA'})
            self.assertEqual(set(c for c in calls if isinstance(c, str) and len(c) == 32), {TAB})
            # One frame of a screencast, 800 pixels across at most, and the screencast stopped again. Not a screenshot
            # with a scaled clip: on a browser with a window that redraws the page at that scale for a moment, so the
            # owner's live view of it flashed a small page every few seconds.
            self.assertEqual(calls[-4:], ['Page.startScreencast', (800, 'Page.screencastFrame'), 'Page.screencastFrame', 'Page.stopScreencast'])
            self.assertNotIn('Page.captureScreenshot', calls)
            count = len(calls)
            app.preparation_peek('s1')  # a second dashboard right after: the same picture, no new look
            self.assertEqual(len(calls), count)
            # Another browser than this install's DevTools address: no look.
            app.config['browser_cdp_url'] = 'http://127.0.0.1:9222'
            self.assertEqual(app.preparation_peek('s1'), {'on': False})
            app.config['browser_cdp_url'] = 'http://127.0.0.1:18800'
            with store.connect() as db:
                db.execute("UPDATE preparations SET status='prepared'")
            self.assertEqual(app.preparation_peek('s1'), {'on': False})
            self.assertEqual(app.peeks, {})  # gone with the run

    def test_the_picture_stays_between_browser_steps_until_the_run_is_done(self):
        store_dir = tempfile.TemporaryDirectory()
        self.addCleanup(store_dir.cleanup)
        store = assistant.Store(Path(store_dir.name) / 'events.sqlite')
        app = object.__new__(assistant.App)
        app.store, app.config = store, {'accounts': [], 'browser_cdp_url': 'http://127.0.0.1:18800'}
        n = [0]

        def step(tool, params, result=None):
            n[0] += 1
            at = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=n[0])).isoformat()
            with store.connect() as db:
                db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,?,?,?,?,?)',
                           ('job', str(n[0]), tool, json.dumps(params), result, at))

        class Tab:
            def __init__(self, *a, **k):
                pass

            def __enter__(self):
                return self

            def __exit__(self, *_):
                pass

            def call(self, method, params=None, keep=None):
                return {'Runtime.evaluate': {'result': {'value': 'visible'}}, 'Page.startScreencast': {}, 'Page.stopScreencast': {}}[method]

            def event(self, method):
                return {'data': 'AAAA'}

        def seen():
            app.__dict__.pop('peeks', None)
            return app.preparation_progress('s1')['peek'], app.preparation_peek('s1').get('on')
        cdp = assistant.browser_login.browser_cdp
        with store.connect() as db:
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES('s1','d1','job','running',?,?)",
                       (assistant.now(), assistant.now()))
        with patch.object(cdp, 'Session', Tab), patch.object(cdp, '_http', return_value=[{'id': TAB, 'type': 'page'}]):
            self.assertEqual(seen(), (False, False))  # no browser yet: nothing to show
            step('browser', {'action': 'open', 'url': 'https://example.org/'}, opened(TAB, 'bills'))
            self.assertEqual(seen(), (True, True))
            # The gaps between browser steps: a command, writing notes, the model thinking. The picture stays.
            step('exec', {'command': 'ls'})
            self.assertEqual(seen(), (True, True))
            step('write', {'path': 'notes.md'})
            self.assertEqual(seen(), (True, True))
            step('browser', {'action': 'act', 'targetId': 'bills'})
            self.assertEqual(seen(), (True, True))
            step('exec', {'command': 'ls'})
            self.assertEqual(seen(), (True, True))
            # Ready for review, waiting on the owner or stopped: gone.
            for status in ('prepared', 'blocked', 'stopped'):
                with store.connect() as db:
                    db.execute('UPDATE preparations SET status=?', (status,))
                self.assertEqual(seen(), (False, False), status)
            # Running again but done with the browser (it closed its tab): gone too.
            with store.connect() as db:
                db.execute("UPDATE preparations SET status='running'")
            step('browser', {'action': 'close', 'targetId': 'bills'})
            step('exec', {'command': 'ls'})
            self.assertEqual(seen(), (False, False))


class MessageCacheTest(unittest.TestCase):
    def test_one_read_serves_the_card_its_html_and_its_images(self):
        app = object.__new__(assistant.App)
        app.config = {'accounts': [{'id': 'work', 'service': 'gmail'}]}
        reads = []

        def read(*args):
            reads.append(args[5]['id'])
            time.sleep(0.05)
            return {'id': args[5]['id'], 'payload': {}}
        with patch_everywhere(assistant, 'gog_read', side_effect=read):
            threads = [threading.Thread(target=app.gmail_message, args=('work', 'm1')) for _ in range(3)]
            for t in threads:
                t.start()
            for t in threads:
                t.join()
            self.assertEqual(app.gmail_message('work', 'm1')[1]['id'], 'm1')
            self.assertEqual(reads, ['m1'])
            for i in range(app.MESSAGE_CACHE + 5):
                app.gmail_message('work', f'x{i}')
            self.assertEqual(len(app._messages), app.MESSAGE_CACHE)
            app.gmail_message('work', 'm1')  # pushed out: read again
            self.assertEqual(reads.count('m1'), 2)


class WebConnectTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'config.json'
        self.path.write_text(json.dumps({'accounts': [], 'database': str(Path(self.temp.name) / 'events.sqlite')}))
        self.app = object.__new__(assistant.App)
        self.app.config, self.app.config_path = json.loads(self.path.read_text()), self.path

    def wait(self, view, until):
        for _ in range(200):
            if until(view):
                return view
            time.sleep(0.02)
            view = {**view, **self.app.action('connect_poll', {'session': view['session']}, owner_dashboard=True)}
        self.fail('no change: ' + json.dumps(view))

    def test_questions_are_answered_on_the_dashboard_and_the_source_is_saved(self):
        typed = {}

        def connect(path, name, ui, account_id=None, restart=True):
            self.assertFalse(restart)  # the service restarts itself after, not in the middle
            ui.say('Salesflare: create an API key')
            typed['key'] = ui.secret('Salesflare API key')
            boundary = ui.choose('Which part of your life is this account', [('work:Acme', 'work:Acme'), ('personal', 'personal')])
            typed['ok'] = ui.yes('Also read old mail?')
            typed['email'] = ui.ask('Address', 'owner@example.org')
            return {'id': 'acme-crm', 'boundary': boundary}
        with patch.object(onboarding, 'connect', connect), patch_everywhere(assistant, 'restart_self', return_value=True) as restart:
            with self.assertRaises(ValueError):
                self.app.action('connect_start', {'source': 'crm'})  # not from the dashboard
            view = self.app.action('connect_start', {'source': 'crm'}, owner_dashboard=True)
            view = self.wait(view, lambda v: v['question'])
            self.assertEqual((view['question']['kind'], view['lines']), ('secret', ['Salesflare: create an API key']))
            with self.assertRaisesRegex(ValueError, 'Another'):
                self.app.action('connect_start', {'source': 'slack'}, owner_dashboard=True)
            q = view['question']['id']
            view.update(self.app.action('connect_answer', {'session': view['session'], 'question': q, 'value': 'fake-key-1'}, owner_dashboard=True))
            with self.assertRaisesRegex(ValueError, 'already answered'):
                self.app.action('connect_answer', {'session': view['session'], 'question': q, 'value': 'again'}, owner_dashboard=True)
            view = self.wait(view, lambda v: v['question'] and v['question']['kind'] == 'choose')
            self.assertEqual(view['question']['options'], ['work:Acme', 'personal'])
            view.update(self.app.action('connect_answer', {'session': view['session'], 'question': view['question']['id'], 'value': 1}, owner_dashboard=True))
            view = self.wait(view, lambda v: v['question'] and v['question']['kind'] == 'yes')
            view.update(self.app.action('connect_answer', {'session': view['session'], 'question': view['question']['id'], 'value': False}, owner_dashboard=True))
            view = self.wait(view, lambda v: v['question'] and v['question']['kind'] == 'ask')
            self.assertEqual(view['question']['default'], 'owner@example.org')
            view.update(self.app.action('connect_answer', {'session': view['session'], 'question': view['question']['id'], 'value': ''}, owner_dashboard=True))
            view = self.wait(view, lambda v: v['state'] != 'running')
        self.assertEqual((view['state'], view['account'], view['restarting']), ('done', 'acme-crm', True))
        self.assertEqual(typed, {'key': 'fake-key-1', 'ok': False, 'email': 'owner@example.org'})
        self.assertNotIn('fake-key-1', json.dumps(view))
        restart.assert_called_once()

    def test_stop_and_setup_errors_show_with_their_fix(self):
        from onboarding import SetupError

        def connect(path, name, ui, account_id=None, restart=True):
            if name == 'whatsapp':
                raise SetupError('WhatsApp is not linked yet', 'run this in a terminal on this computer and scan the code: wacli --store /x auth')
            ui.ask('Anything')
        with patch.object(onboarding, 'connect', connect):
            view = self.app.action('connect_start', {'source': 'whatsapp'}, owner_dashboard=True)
            view = self.wait(view, lambda v: v['state'] != 'running')
            self.assertEqual(view['state'], 'failed')
            self.assertIn('wacli --store /x auth', view['fix'])
            view = self.app.action('connect_start', {'source': 'gmail'}, owner_dashboard=True)
            view = self.wait(view, lambda v: v['question'])
            view.update(self.app.action('connect_cancel', {'session': view['session']}, owner_dashboard=True))
            view = self.wait(view, lambda v: v['state'] != 'running')
            self.assertEqual(view['state'], 'cancelled')

    def test_a_lost_setup_of_the_same_source_is_replaced(self):
        """A reload or another device loses the setup's Stop: starting that source again replaces it; another source waits."""
        def connect(path, name, ui, account_id=None, restart=True):
            ui.ask('Login code')
        with patch.object(onboarding, 'connect', connect):
            old = self.app.action('connect_start', {'source': 'telegram'}, owner_dashboard=True)
            old = self.wait(old, lambda v: v['question'])
            with self.assertRaisesRegex(ValueError, 'Another'):
                self.app.action('connect_start', {'source': 'slack'}, owner_dashboard=True)
            new = self.app.action('connect_start', {'source': 'telegram'}, owner_dashboard=True)
            self.assertNotEqual(new['session'], old['session'])
            self.assertEqual(new['state'], 'running')
            old = self.wait(old, lambda v: v['state'] != 'running')
            self.assertEqual(old['state'], 'cancelled')
            self.app.action('connect_cancel', {'session': new['session']}, owner_dashboard=True)

    def test_intercom_names_its_place_on_the_account_page(self):
        """A hosted Machine's account page signs Intercom in (the read-only app); here it can still be set up by token."""
        by = {s['name']: s for s in self.app.action('connect_sources', {}, owner_dashboard=True)['sources']}
        self.assertEqual(by['intercom']['account_page'], 'source-intercom')
        self.assertFalse(by['intercom']['broker'])
        self.assertNotIn('account_page', by['slack'])

    def test_hosted_google_and_microsoft_stay_on_the_account_page(self):
        self.app.config.update(google_broker={'url': 'https://cp.example.org/broker'}, manage_url='https://cp.example.org/account')
        listed = self.app.action('connect_sources', {}, owner_dashboard=True)
        by = {s['name']: s for s in listed['sources']}
        self.assertTrue(by['gmail']['broker'] and by['calendar']['broker'])
        self.assertFalse(by['outlook']['broker'] or by['slack']['broker'])
        self.assertEqual(listed['manage_url'], 'https://cp.example.org/account')
        with self.assertRaises(ValueError):
            self.app.action('connect_start', {'source': 'gmail'}, owner_dashboard=True)
        with self.assertRaises(ValueError):
            self.app.action('connect_start', {'source': 'nonsense'}, owner_dashboard=True)


class WebSignInTest(unittest.TestCase):
    """Google from the dashboard: gog's remote flow, read-only, and never for an address gog already holds."""
    def gog(self, folder, known):
        log = Path(folder) / 'calls'
        script = Path(folder) / 'gog'
        script.write_text('#!/bin/sh\necho "$@" >> ' + str(log) + '\n'
                          'case "$*" in\n'
                          '  "auth list"*) echo \'{"accounts":[' + ','.join('{"email":"%s"}' % k for k in known) + ']}\' ;;\n'
                          '  *"--step 1"*) echo "Open: https://accounts.google.com/o/oauth2/auth?client_id=x&scope=readonly" ;;\n'
                          'esac\n')
        script.chmod(script.stat().st_mode | stat.S_IEXEC)
        return str(script), log

    def test_remote_flow_for_a_new_address(self):
        with tempfile.TemporaryDirectory() as folder:
            gog, log = self.gog(folder, ['old@example.org'])
            ui = onboarding.WebUI(wait=5)
            account = {'email': 'new@example.org', 'client': 'default', 'service': 'gmail'}
            done = threading.Thread(target=onboarding.sign_in, args=({}, account, gog, ui))
            done.start()
            for _ in range(200):
                if ui.view()['question']:
                    break
                time.sleep(0.02)
            # the dashboard gets the address as Google's step (its own words and button), not as a line
            self.assertEqual(ui.view()['question']['google']['url'], 'https://accounts.google.com/o/oauth2/auth?client_id=x&scope=readonly')
            self.assertEqual(ui.view()['lines'], [])
            ui.answer(ui.view()['question']['id'], 'http://127.0.0.1:1/oauth2/callback?code=fake-code')
            done.join(5)
            calls = log.read_text().splitlines()
            self.assertTrue(all('--readonly' in c and '--gmail-scope readonly' in c for c in calls if c.startswith('auth add')))
            self.assertIn('--step 2 --auth-url http://127.0.0.1:1/oauth2/callback?code=fake-code', calls[-1])

    def held(self, folder, scopes):
        """A gog that already holds owner@example.org with these scopes; its dry run answers like gog's own."""
        log = Path(folder) / 'calls'
        script = Path(folder) / 'gog'
        script.write_text('#!' + sys.executable + '\nimport json, sys\nargs = sys.argv[1:]\n'
                          'open(%r, "a").write(" ".join(args) + "\\n")\n' % str(log) +
                          'if args[:2] == ["auth", "list"]:\n'
                          '    print(json.dumps({"accounts": [{"email": "owner@example.org", "client": "default", "services": ["gmail", "calendar"], '
                          '"scopes": %r}]}))\n' % sorted(scopes) +
                          'elif "--dry-run" in args:\n'
                          '    ro = "--readonly" in args\n'
                          '    mode = args[args.index("--gmail-scope") + 1] if "--gmail-scope" in args else "full"\n'
                          '    got = {"email", "openid", "gmail." + ("readonly" if mode == "readonly" else "modify"), "calendar" + (".readonly" if ro else "")}\n'
                          '    if "--extra-scopes" in args: got |= set(args[args.index("--extra-scopes") + 1].split(","))\n'
                          '    print(json.dumps({"dry_run": True, "request": {"scopes": sorted(got)}}))\n'
                          'elif "--step" in args and args[args.index("--step") + 1] == "1":\n'
                          '    print("Open: https://accounts.google.com/o/oauth2/auth?client_id=x")\n')
        script.chmod(script.stat().st_mode | stat.S_IEXEC)
        return str(script), log

    def test_signing_in_again_asks_for_exactly_the_access_it_has(self):
        with tempfile.TemporaryDirectory() as folder:
            have = {'email', 'openid', 'gmail.modify', 'calendar', 'drive.extra'}  # a wider sign-in made in a terminal
            gog, log = self.held(folder, have)
            ui = onboarding.WebUI(wait=5)
            done = threading.Thread(target=onboarding.sign_in, args=({}, {'email': 'Owner@example.org', 'client': 'default'}, gog, ui))
            done.start()
            for _ in range(200):
                if ui.view()['question']:
                    break
                time.sleep(0.02)
            ui.answer(ui.view()['question']['id'], 'http://127.0.0.1:1/oauth2/callback?code=fake-code')
            done.join(5)
            real = [c for c in log.read_text().splitlines() if c.startswith('auth add') and '--dry-run' not in c]
            self.assertEqual(len(real), 2)
            for call in real:  # gog's default (full Gmail, no --readonly) plus what that leaves out: the same, not read-only
                self.assertIn('--services gmail,calendar --gmail-scope full --extra-scopes drive.extra --force-consent', call)
                self.assertNotIn('--readonly', call)

    def test_access_it_cannot_ask_for_again_is_left_to_a_terminal(self):
        with tempfile.TemporaryDirectory() as folder:
            gog, log = self.held(folder, {'email', 'openid', 'gmail.metadata'})  # nothing here asks for exactly that
            with self.assertRaisesRegex(onboarding.SetupError, 'already'):
                onboarding.sign_in({}, {'email': 'owner@example.org', 'client': 'default'}, gog, onboarding.WebUI(wait=1))
            self.assertFalse([c for c in log.read_text().splitlines() if c.startswith('auth add') and '--dry-run' not in c])


class ReconnectDisconnectTest(unittest.TestCase):
    """A connection's card signs it in again (the same steps as Add, for that account) or disconnects it; a hosted
    machine's account page does both for the Google and Microsoft accounts it signs in."""
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'config.json'
        accounts = [{'id': 'work-gmail', 'service': 'gmail', 'email': 'owner@example.org', 'transport': 'gog', 'client': 'default'},
                    {'id': 'work-slack', 'service': 'slack', 'transport': 'maton'},
                    {'id': 'hosted-outlook', 'service': 'outlook', 'email': 'owner@example.org', 'transport': 'broker'}]
        self.path.write_text(json.dumps({'accounts': accounts, 'database': str(Path(self.temp.name) / 'events.sqlite')}))
        self.app = object.__new__(assistant.App)
        self.app.config, self.app.config_path = json.loads(self.path.read_text()), self.path

    def finish(self, view):
        session = view['session']  # only the start names it; a poll's view does not (the dashboard keeps it, too)
        for _ in range(200):
            if view['state'] != 'running':
                return view
            time.sleep(0.02)
            view = self.app.action('connect_poll', {'session': session}, owner_dashboard=True)
        self.fail('still running')

    def test_the_dashboard_names_the_source_since_its_requests_carry_their_own(self):
        seen = {}

        def connect(path, name, ui, account_id=None, restart=True):
            seen.update(name=name, account=account_id, again=ui.reconnect)
            return {'id': account_id or 'new'}
        with patch.object(onboarding, 'connect', connect), patch_everywhere(assistant, 'restart_self', return_value=True):
            view = self.finish(self.app.action('connect_start', {'name': 'outlook', 'source': 'dashboard'}, owner_dashboard=True))
            self.assertEqual((view['state'], seen), ('done', {'name': 'outlook', 'account': None, 'again': False}))
            view = self.finish(self.app.action('connect_start', {'name': 'gmail', 'account': 'work-gmail', 'source': 'dashboard'}, owner_dashboard=True))
            self.assertEqual((view['state'], view['reconnect'], seen), ('done', 'work-gmail', {'name': 'gmail', 'account': 'work-gmail', 'again': True}))
        with self.assertRaisesRegex(ValueError, 'not a Slack'):
            self.app.action('connect_start', {'name': 'slack', 'account': 'work-gmail'}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'not connected'):
            self.app.action('connect_start', {'name': 'gmail', 'account': 'gone'}, owner_dashboard=True)

    def test_disconnect_takes_it_out_of_the_settings_and_keeps_the_rest(self):
        with self.assertRaises(ValueError):
            self.app.action('connect_remove', {'account': 'work-slack'})  # not from the dashboard
        with patch_everywhere(assistant, 'restart_self', return_value=True) as restart:
            self.assertEqual(self.app.action('connect_remove', {'account': 'work-slack'}, owner_dashboard=True),
                             {'removed': 'work-slack', 'live': True, 'restarting': False})
        restart.assert_not_called()  # the running app stops reading it itself (test_live_removal.py)
        self.assertEqual([a['id'] for a in self.app.config['accounts']], ['work-gmail', 'hosted-outlook'])
        self.assertEqual([a['id'] for a in json.loads(self.path.read_text())['accounts']], ['work-gmail', 'hosted-outlook'])
        self.assertIn('work-slack', self.path.with_name('config.json.bak').read_text())
        with self.assertRaisesRegex(ValueError, 'not connected'):
            self.app.action('connect_remove', {'account': 'work-slack'}, owner_dashboard=True)

    def test_work_or_personal_marks_the_sign_in_and_its_address_also_hosted(self):
        self.app.config['manage_url'] = 'https://cp.example.org/setup'  # the account page signs it in; marking stays here
        with self.assertRaises(ValueError):
            self.app.action('connect_scope', {'account': 'work-gmail', 'boundary': 'personal'})  # not from the dashboard
        with patch_everywhere(assistant, 'restart_self', return_value=True):
            # restarts here only as the file's manage_url differs from the running one's (taken live: test_live_accounts.py)
            self.assertEqual(self.app.action('connect_scope', {'account': 'hosted-outlook', 'boundary': 'personal'}, owner_dashboard=True),
                             {'changed': ['work-gmail', 'hosted-outlook'], 'live': False, 'restarting': True})
            saved = {a['id']: a for a in json.loads(self.path.read_text())['accounts']}
            self.assertEqual({k: (a.get('boundary'), a.get('boundary_by')) for k, a in saved.items()},
                             {'work-gmail': ('personal:me', 'owner'), 'hosted-outlook': ('personal:me', 'owner'), 'work-slack': (None, None)})
            self.app.action('connect_scope', {'account': 'work-slack', 'boundary': 'work:Acme'}, owner_dashboard=True)
            self.assertEqual(json.loads(self.path.read_text())['accounts'][1]['boundary'], 'work:Acme')
            for bad in ('', 'owner:system', '<b>', 7):
                with self.assertRaises(ValueError):
                    self.app.action('connect_scope', {'account': 'work-slack', 'boundary': bad}, owner_dashboard=True)
            with self.assertRaisesRegex(ValueError, 'not connected'):
                self.app.action('connect_scope', {'account': 'gone', 'boundary': 'personal'}, owner_dashboard=True)

    def test_hosted_google_and_microsoft_sign_in_and_out_from_the_card_and_no_terminal_shows(self):
        manage = 'https://cp.example.org/setup'
        # Reconnect: the sign-in form on the dashboard, which comes back there; Disconnect: the control plane's, for all that use it
        self.assertEqual(assistant.reconnect_help(self.app.config['accounts'][2], manage),
                         {'account_page': 'https://cp.example.org/setup#microsoft', 'hosted_signin': 'microsoft',
                          'disconnect_here': True, 'disconnect_with': 'signin'})
        # a sign-in only this connection uses: Disconnect ends it from the card (a review account has no account page)
        for service in ('stripe', 'zoom', 'slack', 'salesforce', 'google_meet', 'google_tasks', 'search_console'):
            found = assistant.reconnect_help({'id': 'x', 'service': service, 'transport': 'broker'}, manage)
            self.assertEqual((found['hosted_signin'], found['disconnect_here']), (service, True), service)
        # a Slack read through Maton: Sign in with Slack switches it in place
        self.assertEqual(assistant.reconnect_help(self.app.config['accounts'][1], manage),
                         {'connect_name': 'slack', 'hosted_signin': 'slack', 'switch_signin': 'Sign in with Slack'})
        self.assertEqual(assistant.reconnect_help(self.app.config['accounts'][2], None), {'connect_name': 'outlook'})
        self.app.config['manage_url'] = manage
        for name in ('connect_remove', 'connect_start'):
            with self.assertRaisesRegex(ValueError, 'account page'):
                self.app.action(name, {'name': 'outlook', 'account': 'hosted-outlook'}, owner_dashboard=True)

        def connect(path, name, ui, account_id=None, restart=True):
            raise onboarding.SetupError('Slack is not connected', 'run this in a terminal on this computer: assistant connect slack')
        with patch.object(onboarding, 'connect', connect):
            view = self.finish(self.app.action('connect_start', {'name': 'slack', 'account': 'work-slack'}, owner_dashboard=True))
        self.assertEqual((view['state'], view['fix']), ('failed', 'try again, or get help from your account page'))


if __name__ == '__main__':
    unittest.main()
