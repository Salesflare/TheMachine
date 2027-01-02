"""Adding a source from the dashboard: the connect flow (a session per source, its form, sign-in and grant), the
Work Fleet's team domains, and an account's other sources on the same sign-in. Moved out of assistant.App as is. A
mixin of assistant.App (APP_MIXINS)."""
import hmac
import json
import re
import secrets
import subprocess
import sys
import threading
import time
import urllib.parse

from machine import abilities, openclaw_off
from machine.agents import jobs as agent_jobs
from machine.setup import browser_login
import browser_viewer
from machine.agents import codex_signin
from machine.sources import ews_calendar
from machine.fleet import companies, core as fleet
from machine.knowledge import gbrain
from machine.sources import imap_presets
from machine.fleet.shared_connectors import INTERCOM_READ
from machine.browser import LINKEDIN_SIGNIN_PATH, browser_link, site_language
from machine.config import LOG, SIGNIN_ERROR
from machine.faults import restart_self
from machine.sources.connectors import CONNECTOR_HELPERS, HOSTED_SIGNINS, ON_DASHBOARD, gog_docs_sources, hosted_docs_sources, load_connector, reconnect_help
from machine.sources import browser_history, gog_docs, google_step, imessage, obsidian, phone_app, phone_calls
from machine.sources.reading import MICROSOFT_SERVICES, NOT_SET_UP
from machine.owner_error import OwnerError
from machine.app import emoji_ask

PHONE_CALLS = 'android_calls'  # the phone's calls, a tile of its own beside Android notifications (dashboard/connections-phone.js)


class ConnectApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = dict.fromkeys(('codex_signin', 'codex_signin_state', 'connect_abilities', 'connect_address_signin', 'connect_answer', 'connect_cancel', 'connect_docs_read', 'connect_emoji',
                             'connect_poll', 'connect_remove', 'connect_running', 'connect_scope', 'connect_signin',
                             'connect_signin_state', 'connect_site_signin', 'connect_sources', 'connect_start'),
                            'connect_owner_action')  # CONNECT_ACTIONS

    def emoji_ask(self, found):
        """An opened conversation, with where a workspace's own emojis may be asked for (machine/app/emoji_ask.py)."""
        return emoji_ask.mark(self, found)

    def connect_onboarding(self):
        """onboarding.py, knowing the running assistant."""
        import onboarding
        if onboarding._assistant is None:
            # assistant.py, the entry that re-exports App (machine/main.py), as loaded already, not a second copy of it
            onboarding._assistant = next((m for m in list(sys.modules.values()) if hasattr(m, 'SourceError')
                                          and isinstance(getattr(m, 'App', None), type) and isinstance(self, m.App)), None)
        return onboarding

    def connect_catalog(self, waiting=()):
        """The sources this Machine can add and how each signs in here: what + Add lists (connect_sources) and what a
        connected AI gets (ai_connections.available). waiting: connections whose sign-in isn't through yet."""
        sources = self.connect_onboarding().catalog(self.config, waiting=waiting)
        hosted = str(self.config.get('manage_url') or '').startswith('https://')
        if hosted:
            # Google, Microsoft, Zoom, Stripe, Intercom, Docs, GitHub, WhatsApp and the phone: signed in from + Add
            # itself, by the control plane, which comes back to this form
            for source in sources:
                signin = source['service'] if source['service'] in ON_DASHBOARD else fleet.SIGNIN_OF.get(source['service'])
                signin = 'microsoft_teams' if source['service'] == 'teams' else signin  # its own Microsoft consent
                if signin in HOSTED_SIGNINS and (signin != 'ticktick' or self.config.get('ticktick_signin') is True):
                    source['hosted_signin'] = signin
            sources = hosted_docs_sources(self.config, sources)
        if not hosted:
            # Sign in with <provider> through The Machine's own app (machine/fleet/core.py connect_start), once this Machine is
            # paired with an account; pasting a token stays as the fallback. One the control plane has no app for
            # (fleet.signins) is marked signin_off: the dashboard shows that other way at once.
            available = self.fleet.signins() if getattr(self, 'fleet', None) is not None else None
            for source in sources:
                if fleet.SIGNIN_OF.get(source['service']):
                    source['signin'] = fleet.SIGNIN_OF[source['service']]
                    if available is not None and source['signin'] not in available:
                        source['signin_off'] = True
                    if source['signin'] == 'ticktick' and (available is None or 'ticktick' not in available):
                        source.pop('signin')  # opt in only when the control plane advertises it
            # Search Console through the control plane wherever it offers that, also next to an own Google app for mail: it
            # comes back by itself. Else the step with that own app (machine/sources/search_console_setup.py)
            for source in sources:
                if source['service'] == 'search_console' and (available is None or 'search_console' not in available):
                    source.pop('signin', None), source.pop('signin_off', None)
            # Google Meet and Google Tasks have no other way: shown only once the control plane says it opens their
            # own sign-in for this owner (for everyone, or only the owners it lists)
            sources = [x for x in sources if x['service'] not in ('google_meet', 'google_tasks')
                       or (available is not None and x['service'] in available)]
            # Teams and To Do likewise wait for their own Microsoft consent to be offered here.
            sources = [x for x in sources if x['service'] not in ('teams', 'ms_todo')
                       or (available is not None and x['signin'] in available)]
            # Google Docs through the owner's own Google sign-in, when it already holds Drive: under Docs and files
            sources += gog_docs_sources(self.config)
        team = self.work_fleet_company()
        for source in sources:
            form = source.get('form') or {}
            if team is not None and form.get('scope'):  # in a Work Fleet the form says what Work means for the team
                source['form'] = {**form, 'team': True, 'company': form.get('company') or team}
        return sources

    def work_fleet_company(self):
        """The company of the first Work Fleet, by its people's domain (Acme), else the Fleet's name; None without one."""
        import onboarding
        try:
            groups = list(self.fleet.fleets().values()) if getattr(self, 'fleet', None) else []
        except Exception as error:  # noqa: BLE001 - no Fleet signal: nothing to fill in
            LOG.warning('fleet company unavailable error=%s', type(error).__name__)
            return None
        work = next((g for g in groups if g.get('kind') == 'work'), None)
        if work is None:
            return None
        return next(filter(None, (onboarding.company_of('x@' + d) for d in sorted(companies.domains(work, groups)))), str(work.get('name') or '')[:60])

    def connect_action(self, name, args, account_page=False):
        """Connections, Add: the sources this install can add, and adding one with the same steps as `assistant
        connect` (onboarding.connect), its questions answered on the dashboard (onboarding.WebUI). One at a time.
        A hosted machine's control plane signs in Google and Microsoft itself: those link to its account page.
        account_page: that page agreed to end this one's sign-in, so it stops here too (never from a request's own args:
        machine/app/connection_data.py)."""
        onboarding = self.connect_onboarding()
        lock = self.__dict__.setdefault('connect_lock', threading.Lock())
        sessions = self.__dict__.setdefault('connect_sessions', {})
        with lock:
            for key in [k for k, v in sessions.items() if v['state'] != 'running' and time.monotonic() - v['at'] > 1800]:
                sessions.pop(key)
        manage = str(self.config.get('manage_url') or '')
        hosted = manage.startswith('https://')
        if name == 'connect_sources':
            # A saved Gmail or Calendar connection can still be waiting for its Google grant.
            google_accounts = {a['id'] for a in self.config.get('accounts', ()) if a.get('transport') == 'broker'
                               and a.get('service', 'gmail') in ('gmail', 'calendar')} if self.config.get('google_broker') else set()
            waiting = set()
            if google_accounts:
                with self.store.connect() as db:
                    waiting = google_accounts.intersection(a for (a,) in db.execute(
                        'SELECT account_id FROM checkpoints WHERE error IN (?,?)', ('gmail' + NOT_SET_UP, 'calendar' + NOT_SET_UP)))
            found = {'sources': self.connect_catalog(waiting), 'manage_url': manage if hosted else None,
                     'saveable': bool(getattr(self, 'config_path', None))}
            if not hosted:
                found['paired'], found['pair_url'] = getattr(self, 'fleet', None) is not None, fleet.PAIR_PAGE
            if not hosted and not openclaw_off.on(self.config) or gbrain.on(self.config):  # its tools reach a check through OpenClaw
                # GBrain (machine/knowledge/gbrain.py): one optional tile at the end, on a Machine where the owner can install it
                found['gbrain'] = {'on': gbrain.on(self.config)}
            if agent_jobs.settings(self.config) is not None:
                # Codex (machine/agents/codex_signin.py): its own tile, signed in with a code from OpenAI right here
                found['codex'] = {'status': codex_signin.status(self.config)}
            # Android: a new phone connects from The Machine's own app (machine/sources/phone_app.py); pairing the
            # OpenClaw app with a setup code stays the other way (its hosted_signin), and phones paired so keep working
            # The app's phones count as connected for notifications only while one says they are on (a phone set up for
            # its calls alone, or with Android's access turned off since, doesn't), and once one was heard from: until
            # then its card waits for the phone (phone_app.notes_on, waiting)
            notes, calls, away, app = None, [], [], phone_app.app_account(self.config)
            if app:
                with self.store.connect() as db:
                    live = phone_app.phones(db, app['id'])
                notes, calls, away = phone_app.notes_on(live), phone_calls.sending(live), phone_calls.away(live)
            for source in found['sources']:
                if source['service'] == browser_history.SERVICE:
                    source['browser_ext'] = True  # pairs with a code (connections-browser-pair.js)
                if source['service'] == obsidian.SERVICE:
                    source['browser_ext'] = 'desktop'  # connects from The Machine desktop app, not a browser (connections-obsidian.js: every way in)
                if source['service'] == imessage.SERVICE:
                    # from The Machine desktop app on a Mac, or right here on a self-hosted Machine on one
                    # (connections-imessage.js); it takes over from an own iMessage connector, offered there
                    source['browser_ext'] = 'desktop'
                    source['mac'] = not hosted and imessage.on_mac()
                    source['replaces'] = bool(imessage.own_connectors(self.config))
                if source['service'] == 'android':
                    source['phone_app'] = 'only' if openclaw_off.on(self.config) else True  # only: no Gateway that pairs the OpenClaw app instead
                    if notes is False:
                        source['connected'] = max(0, source['connected'] - 1)
            # Suggested for you: a few tiles this Machine has a signal for (connect_suggested), a setup that failed here first
            failed = [v['source'] for v in sessions.values() if v['state'] == 'failed']
            found['suggested'] = self.connect_suggested([x for x in found['sources'] if hosted or not x.get('broker')], failed)
            # The phone's calls: their own connection beside the notifications, with their own page, yes and Android
            # permission, from The Machine's app only (phone_calls.py). They come in on the same phone account, so its
            # card is that account's: Connected by the phones that say they send their calls now (phone_calls.sending),
            # however they said yes (the page, or a yes and a permission held from before an update), each by its name.
            # One that went quiet (phone_calls.away): Phone disconnected, as Needs you says, never Connected
            at = next((i for i, x in enumerate(found['sources']) if x['service'] == 'android'), None)
            if at is not None:
                import onboarding
                android = {k: v for k, v in found['sources'][at].items() if k not in ('hosted_signin', 'signin', 'signin_off', 'account_page')}
                found['sources'].insert(at + 1, {**android, 'name': PHONE_CALLS, 'label': 'Android calls', 'what': onboarding.WHAT[PHONE_CALLS], 'note': None,
                                                 'connected': len(calls), 'broker': False, 'phone_app': True,
                                                 **({'via': [app['id']], 'phones': [p['label'] for p in calls]} if calls else {}),
                                                 **({'away': [p['label'] for p in away]} if away and not calls else {})})
            return found
        if name == 'connect_emoji':  # Allow a Slack workspace's own emojis, asked at a message or on its card
            return emoji_ask.act(self, args)
        if name in ('codex_signin', 'codex_signin_state'):
            # Self-hosted: Codex's device sign-in on this computer. A hosted Machine's runs on its server, started by
            # the control plane (POST /_machine/connect), which the dashboard follows there.
            if hosted:
                raise OwnerError('Your account page signs this one in')
            signin = self.__dict__.setdefault('codex_signin', codex_signin.Signin())
            return signin.start(self.config) if name == 'codex_signin' else signin.view()
        if name in ('connect_signin', 'connect_signin_state'):
            source = args.get('name') if isinstance(args.get('name'), str) else ''
            source = fleet.SIGNIN_OF.get(onboarding.SERVICES.get(source, source), source)  # Gmail and Calendar: Google
            if hosted:
                raise OwnerError('Your account page signs this one in')
            if source not in fleet.SIGNIN_SOURCES or source == INTERCOM_READ:
                raise OwnerError('That source signs in another way')
            if getattr(self, 'fleet', None) is None:
                raise OwnerError('Pair this Machine first')
            if name == 'connect_signin_state':
                return self.fleet.signin_state(source)
            if not getattr(self, 'config_path', None):
                raise OwnerError('This service cannot save its settings')
            # one already connected is signed in again (onboarding.connect_delivered), as Reconnect does
            try:
                if source == 'ticktick':
                    if source not in (self.fleet.signins() or ()):
                        return {'state': 'unavailable'}
                    return {'url': self.fleet.connect_start(source, another=args.get('another') is True), 'state': 'started'}
                found = {'url': self.fleet.connect_start(source), 'state': 'started'}
                if source == 'slack':
                    emoji_ask.dropped(self)
                return found
            except fleet.SigninUnavailable:
                return {'state': 'unavailable'}  # no tab: the dashboard opens the other way
        if name == 'connect_address_signin':
            # + Add, Other email or Exchange Server: an address on Microsoft 365 goes to Sign in with Microsoft instead
            source, email = args.get('name'), args.get('email')
            return {'signin': microsoft_signin(source, email) if isinstance(source, str) and isinstance(email, str) else None}
        if name == 'connect_site_signin':
            # LinkedIn or X while its connect waits for the owner to sign in there (or Facebook for its birthdays
            # to-do): the site's sign-in page in front
            # in the Machine's browser, for the dashboard's sign-in dialog. One already under way (the code it emailed)
            # is brought to the front as it is; `fresh` (Try again after the site stopped it) starts it over in that
            # tab. Nothing is typed here.
            site = args.get('site') if isinstance(args.get('site'), str) else ''
            if site not in CONNECT_SIGNIN:
                browser_login.log_step('browser_login_open', None, 'refused')
                raise OwnerError('That site signs in another way')
            host = urllib.parse.urlsplit(CONNECT_SIGNIN[site]).hostname
            try:
                base = browser_login.endpoints(self.config)[0]
                hosts = onboarding.SIGNIN_HOSTS[site]
                # a sign-in already under way there (a code it emailed) stays as it is: in front, never a fresh page
                at = lambda t: urllib.parse.urlsplit(t.get('url') or '')
                try:
                    tabs = [t for t in browser_login.browser_cdp._http(base, '/json/list', timeout=5) if t.get('type') == 'page']
                except (browser_login.browser_cdp.CdpError, OSError, TypeError, AttributeError):
                    tabs = []
                under_way = [t for t in tabs if any(browser_login.site(at(t).hostname) == h or browser_login.site(at(t).hostname).endswith('.' + h) for h in hosts)
                             and onboarding.SIGNIN_STEP.search(at(t).path)]
                url = signin_url(site, self.config)
                # the tabs this opened at the owner's language (a sign-in page loaded before, in the server country's
                # language, is loaded again once in theirs: nothing is under way on it yet, unlike a code it emailed)
                localized = self.__dict__.setdefault('signin_localized', {})
                stale = (under_way and url != CONNECT_SIGNIN[site] and localized.get(under_way[0]['id']) != url
                         and LINKEDIN_SIGNIN_PATH.fullmatch(at(under_way[0]).path)
                         and urllib.parse.urlsplit(url).query not in at(under_way[0]).query.split('&'))
                if under_way and (args.get('fresh') is True or stale):  # Try again after the site stopped it: afresh
                    browser_login.browser_cdp.navigate(base, under_way[0]['id'], url, timeout=20)
                tab = under_way[0]['id'] if under_way else browser_login.browser_cdp.open_tab(base, url)
                if not under_way or args.get('fresh') is True or stale:
                    localized[tab] = url
            except (browser_login.browser_cdp.CdpError, OSError, IndexError, TypeError, AttributeError, KeyError):
                browser_login.log_step('browser_login_open', host, 'refused')
                raise OwnerError('I couldn’t open the sign-in page in the browser') from None
            try:
                focused = browser_viewer.focus(url, base, target=tab)
            except (ValueError, OSError):
                focused = None
            browser_login.log_open(base, tab, url, focused)
            return {'opened': True, 'view': browser_link(self.config)}
        if name in ('connect_start', 'connect_remove') and args.get('account') is not None:
            account = next((a for a in self.config['accounts'] if a['id'] == args.get('account')), None)
            if not account:
                raise OwnerError('That account is not connected here')
            picks = name == 'connect_start' and args.get('change') is True and account.get('service') == 'search_console'  # other sites, on the sign-in it has
            if not account_page and not picks and 'account_page' in reconnect_help(account, manage if hosted else None):
                raise OwnerError('Your account page signs this one in and out')
            help_ = reconnect_help(account, None)
            if help_.get('shared_by'):
                raise OwnerError(f"Shared by {help_['shared_by']}: only its admins can change it")
            if name == 'connect_remove' and help_.get('shared_with'):
                raise OwnerError(f"Stop sharing it with {help_['shared_with']} first")
        if name == 'connect_docs_read':
            # Read my Google Docs, on a Gmail account whose own sign-in here already covers it: nothing new to sign in to
            if hosted or not getattr(self, 'config_path', None):
                raise OwnerError('This service cannot save its settings')
            with lock:
                try:
                    made = gog_docs.connect(onboarding, self.config_path, args.get('account'), CONNECTOR_HELPERS, load_connector('docs'))
                except onboarding.SetupError as error:
                    if error.code:
                        LOG.warning('docs read not connected code=%s', error.code)
                    raise OwnerError(error.message + (': ' + error.fix if error.fix else '')) from None
            live, restarting = self.take_accounts(account_ids=[made['id']])
            return {'account': made['id'], 'live': live, 'restarting': restarting}
        if name == 'connect_abilities':
            # Brings in signals and Can do things, one switch each (machine/abilities.py): the owner's own, also for one the
            # account page signs in. The running app starts or stops its sync (take_accounts).
            account = next((a for a in self.config['accounts'] if a['id'] == args.get('account')), None)
            if not account:
                raise OwnerError('That account is not connected here')
            if reconnect_help(account, None).get('shared_by'):
                raise OwnerError('Shared by ' + reconnect_help(account, None)['shared_by'] + ': only its admins can change it')
            if not getattr(self, 'config_path', None):
                raise OwnerError('This service cannot save its settings')
            if browser_history.PREPARE in args:
                # One setting for the Browser history connection, kept even when it is disconnected and paired again.
                if account != browser_history.app_account(self.config):
                    raise OwnerError('That account is not connected here')
                if type(args[browser_history.PREPARE]) is not bool:
                    raise ValueError('browser_prepare must be a Boolean')
                with lock:
                    config = onboarding.load(self.config_path)
                    if (browser_history.app_account(config) or {}).get('id') != account['id']:
                        raise OwnerError('That account is not connected here')
                    config[browser_history.PREPARE] = args[browser_history.PREPARE]
                    onboarding.save(self.config_path, config)
                live, restarting = self.take_accounts()
                return {browser_history.PREPARE: browser_history.prepare_on(config), 'live': live, 'restarting': restarting}
            with lock:
                try:
                    view = onboarding.set_abilities(self.config_path, account['id'],
                                                    {k: args.get(k) for k in abilities.ABILITIES})
                except onboarding.SetupError as error:
                    raise OwnerError(error.message) from None
            LOG.info('connect abilities account=%s signals=%s actions=%s', account['id'], view['signals'], view['actions'])
            live, restarting = self.take_accounts()
            return {**view, 'live': live, 'restarting': restarting}
        if name == 'connect_scope':
            # Work (with its company) or Personal, for a sign-in and the accounts on the same address: the owner's
            # own marking, which a Work Fleet's removal follows (machine/work_removal.py). Also for one the account page signs in.
            account = next((a for a in self.config['accounts'] if a['id'] == args.get('account')), None)
            if not account:
                raise OwnerError('That account is not connected here')
            if account.get('service') == 'shop':
                raise OwnerError('Shop orders stay personal')
            if reconnect_help(account, None).get('shared_by'):
                raise OwnerError('Shared by ' + reconnect_help(account, None)['shared_by'] + ': only its admins can change it')
            if not getattr(self, 'config_path', None):
                raise OwnerError('This service cannot save its settings')
            if not isinstance(args.get('boundary'), str):
                raise OwnerError('Pick work with a company name, or personal')
            with lock:
                try:
                    changed = onboarding.set_boundary(self.config_path, account['id'], args['boundary'])
                except onboarding.SetupError as error:
                    raise OwnerError(error.message) from None
            LOG.info('connect scope accounts=%s', len(changed))
            live, restarting = self.take_accounts()
            return {'changed': changed, 'live': live, 'restarting': restarting}
        if name == 'connect_remove':
            if not getattr(self, 'config_path', None):
                raise OwnerError('This service cannot save its settings')
            with lock:
                if any(v['state'] == 'running' for v in sessions.values()):
                    raise OwnerError('A source is being set up; finish or stop that first')
                gone = [account['id'], *(a['id'] for a in gog_docs.with_mail(self.config, account))]  # its Google Docs stop too
                try:
                    onboarding.disconnect(self.config_path, account['id'])
                except onboarding.SetupError as error:
                    raise OwnerError(error.message) from None
                # The running app stops reading it itself (retire_account); only a source a start sets up still
                # restarts. Under the same lock as the file's change, so a setup or a phone's register (both take it)
                # never sees the file without the account while the running app still reads it. A read under way ends
                # first, with its sign-in and its phones' tokens still there: they go only after it.
                try:
                    live = self.retire_accounts(gone)
                except Exception as error:  # noqa: BLE001 - a restart stops it, as before
                    LOG.warning('live removal not taken account=%s error=%s', account['id'], type(error).__name__)
                    live = False
                self.forget_device_grant(account, grant=not hosted)
                if account.get('transport') == phone_app.TRANSPORT:  # its phones' tokens end with it
                    self.store.phone_revoke(why='disconnected')
                if account.get('transport') == browser_history.TRANSPORT:  # its browsers' tokens end with it, and codes not used yet
                    browser_history.revoke(self.store, why='disconnected')
                if account.get('service') == obsidian.SERVICE:  # a vault's notes, their versions and manifest go with it
                    obsidian.forget(self.store, account['id'])
                    from machine.sources import obsidian_local
                    obsidian_local.unlink(self.config, account)  # Obsidian Sync: the vault unlinked from it here
            LOG.info('connect removed account=%s live=%s', account['id'], live)
            return {'removed': account['id'], 'live': live, 'restarting': False if live else restart_self(3)}
        if name == 'connect_start':
            # `name`, since the dashboard's requests carry their own `source` (always "dashboard")
            source = args.get('name') if isinstance(args.get('name'), str) else args.get('source')
            known = {s['name']: s for s in onboarding.catalog(self.config)}
            again = args.get('account') is not None
            if source not in known or (known[source]['broker'] and not again):
                raise OwnerError('That source is not added here')
            if again and (gog_docs.reads_here(account) or source != reconnect_help(account, None)['connect_name']):
                raise OwnerError('That account is not a ' + known[source]['label'] + ' account')
            if not getattr(self, 'config_path', None):
                raise ValueError('This service cannot save its settings' if hosted else f'This service cannot save its settings; run assistant connect {source} in a terminal')
            answers, secrets_ = connect_form(known[source], args) if args.get('form') is True and not again else (None, None)
            with lock:
                for v in sessions.values():
                    # Starting the same source again replaces a setup the dashboard lost track of (a reload, another
                    # device); so does any setup left untouched for 10 minutes
                    if v['state'] == 'running' and (v['source'] == source or time.monotonic() - v['at'] > 600):
                        v['ui'].cancel()
                        v['state'] = 'cancelled'
                if any(v['state'] == 'running' for v in sessions.values()):
                    raise OwnerError('Another source is being added; finish or stop that one first')
                key = secrets.token_hex(12)
                ui = onboarding.WebUI()
                ui.reconnect = again
                ui.home = self.tool_sign_in_home(args.get('origin'))  # where a service's own page can send this browser back to
                ui.here = not args.get('origin')  # a page without one is http://127.0.0.1: this computer's own
                ui.changing = again and args.get('change') is True
                if answers is not None:
                    ui.prefill(answers, secrets_)
                if ui.guess:
                    ui.team_domains = self.team_domains()
                if known[source]['form'].get('browser'):
                    # LinkedIn, X: connected before the owner signed in there, it waits, and the dashboard offers that sign-in
                    ui.wait_signin, ui.explains = CONNECT_SIGNIN_WAIT, False
                session = sessions[key] = {'ui': ui, 'state': 'running', 'source': source, 'account_id': account['id'] if again else None,
                                           'change': ui.changing, 'label': known[source]['label'], 'group': known[source].get('group'), 'at': time.monotonic(), 'hosted': hosted}
            threading.Thread(target=self.connect_run, args=(session,), daemon=True).start()
            return {'session': key, **self.connect_view(session)}
        if name == 'connect_running':
            # The setup under way, if any: a reload, another tab or the phone picks it up at the step it is on
            with lock:
                running = next(((k, v) for k, v in sessions.items() if v['state'] == 'running'), None)
            return {'session': running[0], **self.connect_view(running[1])} if running else {}
        session = sessions.get(args.get('session')) if isinstance(args.get('session'), str) else None
        if not session:
            raise OwnerError('That setup has ended; start it again')
        if name == 'connect_answer':
            value = args.get('value')
            many = isinstance(value, list) and len(value) <= 5000 and all(type(v) is int for v in value)  # choose_many
            if not many and (not isinstance(value, (str, bool, int)) or (isinstance(value, str) and len(value) > 4096)):
                raise ValueError('Invalid answer')
            if not session['ui'].answer(args.get('question'), value):
                raise OwnerError('That question was already answered')
            session['at'] = time.monotonic()
            time.sleep(0.3)  # most steps answer at once: show what comes next
        elif name == 'connect_cancel':
            session['ui'].cancel()
            if session['state'] == 'running':  # ended now: never picked up again (connect_running) while it winds down
                session['state'] = 'cancelled'
        return self.connect_view(session)

    def connect_came_back(self, query):
        """The browser is back from a service's sign-in page at the dashboard's own address: the answer to the setup that waits
        for it (machine/sources/google_step.py). False: no setup asked for this one."""
        given = urllib.parse.parse_qs(query).get('state') if isinstance(query, str) and len(query) <= 8000 else None
        for session in list((self.__dict__.get('connect_sessions') or {}).values()):
            asked = session['ui'].view()['question'] or {}
            page = asked.get('google') or {}
            back, state = google_step.parts(page['url']) if page.get('home') else ('', '')
            if given and state and hmac.compare_digest(given[0].encode(), state.encode()):
                return session['ui'].answer(asked['id'], back + '?' + query)
        return False

    def connect_run(self, session):
        from machine.setup import google_pair
        import onboarding
        signin = CONNECT_SIGNIN.get(session['source'])
        code = '-'
        try:
            account = google_pair.connect(onboarding, self.config_path, session['source'], session['ui'],
                                          account_id=session.get('account_id'), restart=False)
            if session.get('account_id'):  # signed in again and checked: its sign-in error, and its siblings', ends now
                try:
                    self.store.signed_in_again(same_signin(self.config.get('accounts', []), account, self.store))
                except Exception as error:  # noqa: BLE001 - the next sync clears it too
                    LOG.warning('sign-in error not cleared account=%s error=%s', account['id'], type(error).__name__)
            guessed = account.get('boundary') if account.get('boundary_by') == 'guess' and not session.get('account_id') else None
            # A new account, or one signed in again, starts syncing in the running app (follow_config); anything else
            # restarts it to read it
            live, restarting = self.take_accounts(account_ids=[account['id']])
            # who the key turned out to be, and in which workspace (Shortcut's member check), for the Connected line
            who = {'name': account['member_name'], 'workspace': account.get('workspace_name') or account.get('workspace')} \
                if account.get('member_name') and (account.get('workspace_name') or account.get('workspace')) else None
            session.update(account=account['id'], restarting=restarting, live=live, state='done', guessed=guessed, who=who)
        except onboarding.SetupError as error:
            if signin:
                code = error.code if re.fullmatch(r'[a-zA-Z0-9_:]{1,64}', error.code) else 'setup_failed'
            elif error.code:  # the redacted label behind the owner's words, kept where a later look finds it
                LOG.warning('connect source=%s failed code=%s', session['source'], error.code)
            session.update(state='cancelled' if session['ui'].cancelled else 'failed', error=error.message, fix=error.fix,
                           learn=error.learn, open=error.open)
        except subprocess.TimeoutExpired:  # a step waited on something that never answered: nothing is wrong with what was typed
            code = 'TimeoutExpired'
            if not signin:
                LOG.error('connect source=%s error=TimeoutExpired', session['source'])
            session.update(state='failed', error='It took too long to answer', fix='try again in a minute')
        except Exception as error:  # the step's own text could quote what was typed: only its kind
            code = type(error).__name__
            if not signin:
                LOG.error('connect source=%s error=%s', session['source'], code)
            session.update(state='failed', error='The setup stopped unexpectedly', fix='try again, or run assistant connect '
                           + session['source'] + ' in a terminal on this computer')
        if signin:
            outcome = ('cancelled' if session['state'] == 'cancelled' else 'connected' if session['state'] == 'done'
                       else 'timed_out' if code in ('signin_timeout', 'TimeoutExpired') else 'failed')
            LOG.info('browser_login_end site=%s result=%s code=%s', browser_login.signin_site(urllib.parse.urlsplit(signin).hostname),
                     outcome, '-' if outcome == 'cancelled' else code)
        session['at'] = time.monotonic()

    def team_domains(self):
        """The domains of Work Fleet teammates' addresses (mail providers left out): a new address on one is Work."""
        import onboarding
        try:
            found = {str(e).rpartition('@')[2].lower() for ref in self.fleet.work_fleets() for m in self.fleet.teammates(ref)
                     for e in m.get('emails') or () if '@' in str(e)} if getattr(self, 'fleet', None) else set()
        except Exception as error:  # noqa: BLE001 - no Fleet signal: the owner is asked
            LOG.warning('team domains unavailable error=%s', type(error).__name__)
            return set()
        return {d for d in found if onboarding.company_of('a@' + d)}

    def connect_view(self, session):
        view = {**session['ui'].view(), **{k: session.get(k) for k in ('state', 'source', 'label', 'group', 'error', 'fix', 'learn', 'open', 'account', 'restarting', 'live', 'guessed', 'who', 'change')}}
        if view['state'] in ('failed', 'cancelled'):
            # A setup that ended without its source never keeps the steps that went well above that ("WhatsApp: linked",
            # "Connected. Reading your chats now."): they read as if it worked. What stopped it and what to do is the view.
            view['lines'] = []
        if session.get('hosted') and re.search(r'\bterminal\b|\bassistant connect\b', view.get('fix') or ''):
            view['fix'] = 'try again, or get help from your account page'  # a hosted machine has no terminal to run it in
        elif re.fullmatch(r'rerun(?: this when you have it|: assistant connect [\w-]+)', view.get('fix') or ''):
            view['fix'] = 'check what you filled in and try again'  # Try again is right there: no command for a terminal
        view['reconnect'] = session.get('account_id')  # the account signing in again, if that is what this is
        return view

    def connect_owner_action(self, name, args, owner_dashboard=False):
        # a source added from the dashboard (CONNECT_ACTIONS)
        if not owner_dashboard:
            raise OwnerError('Only the owner adds a source, from the dashboard')
        if args.get('ask') is not None and name in ('connect_start', 'connect_signin'):
            return self.ai_ask_start(name, args)  # under a connected AI's ask link (machine/app/ai_asks.py)
        return self.connect_action(name, args)


# LinkedIn and X sign in in the Machine's browser while their connect waits (onboarding.wait_signed_in), up to this long.
# Facebook for the Import birthdays from Facebook to-do (machine/app/birthdays_facebook.py), which reads again once it's in.
CONNECT_SIGNIN = {'linkedin': 'https://www.linkedin.com/login', 'x': 'https://x.com/i/flow/login',
                  'facebook': 'https://www.facebook.com/login/'}


def signin_url(site, config=None):
    """The site's sign-in page, in the owner's language where the site takes it from the address (site_language)."""
    return site_language(CONNECT_SIGNIN[site], config)


CONNECT_SIGNIN_WAIT = 600

# Other email and Exchange Server: the Microsoft sign-in an address on Microsoft 365 (or Outlook.com) takes instead
MICROSOFT_INSTEAD = {'imap': 'outlook', 'exchange': 'outlook_calendar'}
ADDRESS = re.compile(r'[^@\s]+@[^@\s]+\.[^@\s]+')


def microsoft_signin(source, email, wait=4):
    """'outlook' or 'outlook_calendar' when this address on the + Add form of Other email or Exchange Server signs in
    with Microsoft, else None. From the domain's mail servers (imap_presets.microsoft_365), and for Exchange also
    Microsoft's own autodiscover (mail that passes a filter first). Waits `wait` seconds at most: nothing found in time
    leaves the password form."""
    email = email.strip().lower()
    if source not in MICROSOFT_INSTEAD or len(email) > 254 or not ADDRESS.fullmatch(email):
        return None
    found = []

    def look():
        found.append(imap_presets.microsoft_365(email) or (source == 'exchange' and ews_calendar.microsoft_365(email)))
    worker = threading.Thread(target=look, daemon=True, name='microsoft-365-lookup')
    worker.start()
    worker.join(wait)
    return MICROSOFT_INSTEAD[source] if found and found[0] else None


def connect_form(source, args):
    """(answers, secrets) for onboarding.WebUI.prefill from the + Add form of one source (onboarding.web_form): only its own
    questions and key, and Work with a company or Personal, as the setup page's form sends them (agent ScriptedUI)."""
    form, answers, secrets_ = source['form'], {}, {}
    given = args.get('answers') if isinstance(args.get('answers'), dict) else {}
    for key, prompt in form['ask']:
        value = given.get(key)
        if isinstance(value, str) and value.strip():
            if len(value) > 500:
                raise OwnerError('That answer is too long')
            answers[prompt] = value.strip()
    for key, prompt, *options in form.get('advanced') or ():  # folded-away settings (an IMAP mailbox's servers): only when filled in
        value = given.get(key)
        if isinstance(value, str) and value.strip():
            if len(value) > 200 or (options and value.strip() not in options[0]):
                raise OwnerError('Check the server settings')
            answers[prompt] = value.strip()
    if source.get('service') == obsidian.SERVICE and given.get('way') in ('sync', 'folder'):
        from machine.sources import obsidian_local  # its page's button: Obsidian Sync, or a folder (offered where it applies)
        answers[obsidian_local.WAY] = given['way']
    secret = args.get('secret')
    if form.get('secret') and isinstance(secret, str) and secret.strip():
        if len(secret) > 4096:
            raise OwnerError('That key is too long')
        secrets_[form['secret']] = secret.strip()
    if form.get('auto') and args.get('scope') in (None, '', 'auto'):
        answers.update({'part of your life': 'guess'})  # from the address it signs in as (onboarding.guess_boundary)
    elif form.get('scope'):
        scope, company = args.get('scope'), ' '.join(str(args.get('company') or '').split())[:60]
        if scope == 'personal':
            boundary = 'personal:me'
        elif scope == 'work' and company and re.fullmatch(r'[^\x00-\x1f<>:]+', company):
            boundary = 'work:' + company
        else:
            raise OwnerError('Pick Work with its company, or Personal')
        answers.update({'part of your life': boundary, 'company': boundary})
    answers['You already have'] = f"add another {source['label']} account"  # a new one, when there is one; Reconnect signs one in again
    return answers, secrets_


def same_signin(accounts, account, store=None):
    """The account and the others that read with its sign-in (Gmail and Calendar of one Google address, Outlook mail and
    calendar of one Microsoft address): the reconnected one always, the others only while their error is a sign-in one."""
    def family(a):
        service = a.get('service', 'gmail')
        return 'microsoft' if service in MICROSOFT_SERVICES else 'google' if service in ('gmail', 'calendar') else None
    email, kind = str(account.get('signin') or account.get('email') or '').lower(), family(account)  # signin: google_api.adopt
    ids = [account['id']]
    if not email or not kind:
        return ids
    others = [a['id'] for a in accounts if a.get('id') != account['id'] and family(a) == kind and str(a.get('signin') or a.get('email') or '').lower() == email
              and a.get('transport') == account.get('transport') and a.get('client') == account.get('client')]
    if others and store is not None:
        with store.connect() as db:
            errors = {r['account_id']: r['error'] for r in db.execute(
                'SELECT account_id,error FROM checkpoints WHERE account_id IN (SELECT value FROM json_each(?))', (json.dumps(others),))}
        others = [i for i in others if re.search(SIGNIN_ERROR, errors.get(i) or '')]
    return ids + others
