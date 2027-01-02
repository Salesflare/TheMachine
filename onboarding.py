"""Guided setup shared by install.sh and the `assistant` CLI.

    assistant connect gmail     ask, write config and credential files (mode 600), find IDs, test, first sync
    assistant doctor            check the whole setup; every problem comes with its fix

Reads OpenClaw's state read-only (approved Telegram senders, paired nodes, pairing requests).
The only OpenClaw change it can make is approving your own Telegram pairing request, and only
after you say yes. Secrets are read without echo, written only to files with mode 600 in the
data directory, and never printed.
"""
import datetime as dt
import getpass
import hashlib
import importlib.util
import json
import logging
import os
import re
import secrets
import shlex
import shutil
import sqlite3
import subprocess
import threading
import time
import types
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from contextlib import closing
from pathlib import Path

from machine import message_seal
import portable
from machine.setup import choose_many, service
from machine.setup import signal_setup, wacli_release, whatsapp_setup  # noqa: E401 - Signal's and WhatsApp's setup steps
from connectors import shop
from machine import grant_history, openclaw_cli, openclaw_off, services as service_registry
from machine.fleet import left_accounts
from machine.owner_error import OwnerError
from machine.sources import calendar_setup, gog_docs, google_api, groups, imap_setup, imessage, phone_words, teams_setup
from machine.sources.signin_organization import organization_of  # noqa: F401
from machine.dashboard_link import dashboard_address
from machine.sources.reading import NOT_INSTALLED, NOT_SET_UP

ROOT = Path(__file__).resolve().parent
UNIT_NAME = service.UNIT_NAME
# Connector name -> account id in config.example.json.
CONNECTORS = {'gmail': 'work-gmail', 'calendar': 'work-calendar', 'slack': 'work-slack',
              'crm': 'work-crm', 'android': 'personal-android', 'whatsapp': 'personal-whatsapp', 'telegram': 'personal-telegram', 'signal': 'personal-signal',
              'gateway': 'openclaw-gateway'}
SERVICES = {'gmail': 'gmail', 'calendar': 'calendar', 'outlook': 'outlook', 'outlook_calendar': 'outlook_calendar', 'imap': 'imap',
            'outlook-calendar': 'outlook_calendar', 'slack': 'slack', 'crm': 'salesflare', 'salesflare': 'salesflare',
            'android': 'android', 'whatsapp': 'whatsapp', 'telegram': 'telegram', 'telegram-chats': 'telegram', 'signal': 'signal', 'gateway': 'gateway', 'icloud_calendar': 'icloud_calendar', 'caldav': 'caldav', 'proton_calendar': 'proton_calendar', 'ics': 'ics', 'exchange': 'exchange',
            'browser': 'browser', 'obsidian': 'obsidian', 'imessage': 'imessage'}
# The built-in sources' names in + Add (each one's `label` in machine/services.py); a connector's is its SETUP['label']
LABELS = service_registry.field('label')
# What each built-in source brings in, in one short line (a connector's own is SETUP['what']). The dashboard's Add tab
# and a hosted control plane's setup page show it under the name.
WHAT = {'gmail': 'Your email, what comes in and what you send.', 'calendar': 'Your meetings, so you go in prepared and follow up.',
        'outlook': 'Your Outlook email, what comes in and what you send.', 'imap': 'Email from any provider: iCloud, Yahoo, Fastmail, your own domain.',
        'outlook_calendar': 'Your Outlook meetings, so you go in prepared and follow up.',
        'slack': 'Your direct messages, mentions and the threads you are in.',
        'salesflare': 'Accounts, contacts and deals, so it knows who matters.',
        'android': 'The notifications on your Android phone, through The Machine app.',
        # the phone's calls, their own tile beside it (machine/app/connect.py PHONE_CALLS), on the same card
        'android_calls': 'The calls on your Android phone, through The Machine app.',
        'whatsapp': 'Your WhatsApp chats, as a linked device.',
        'browser': 'Pages you visit and your Google searches, from the browser extension.',
        'obsidian': 'Your Obsidian notes, from the desktop app, Obsidian Sync or a folder.', 'imessage': 'Your iMessage and SMS chats, from Messages on your Mac.',
        'telegram': 'Your Telegram chats and small groups.', 'signal': 'Your Signal chats, as a linked device.', 'gateway': "Your Machine's own log, so it spots its own trouble.", **calendar_setup.WHAT}
# Microsoft 365 and Outlook.com (machine/sources/ms_graph.py): your own app registration and a device-code sign-in. A hosted control
# plane adds them with "transport": "broker" instead.
MICROSOFT = {'outlook': {'id': 'work-outlook', 'service': 'outlook', 'transport': 'graph', 'email': 'alex@example.com',
                         'boundary': 'work:Acme'},
             'outlook_calendar': {'id': 'work-outlook-calendar', 'service': 'outlook_calendar', 'transport': 'graph',
                                  'email': 'alex@example.com', 'calendar_id': 'primary', 'boundary': 'work:Acme',
                                  'exclude': []}}
# Values in config.example.json that mean "not filled in yet".
PLACEHOLDERS = {'email': 'alex@example.com', 'connection_id': '00000000-0000-0000-0000-000000000000',
                'team_id': 'T00000000', 'user_id': 'U00000000', 'node_id': 'replace-with-your-openclaw-node-id',
                'identity_sha256': ('sha256-of-your-linked-whatsapp-jid', 'sha256-of-your-telegram-user-id', 'sha256-of-your-linked-signal-number')}
# Per-account identity: never copied when a new account starts from one you already have.
IDENTITY = {'id', 'email', 'signin', 'owner_emails', 'display_name', 'connection_id', 'team_id', 'user_id', 'slack_host', 'node_id',
            'identity_sha256', 'store', 'calendar_id', 'handle', 'login', 'url', 'workspace_id', 'brand_ids', 'workspace_name', 'admin_id', 'region', 'stripe_account', 'account_name', 'shared',
            'exclude', 'excluded_terms', 'scope', 'browser_profile', 'browser_cdp', 'connected_at', 'boundary_by', 'tenant_id', 'signals', 'actions', 'writes_since',
            'scope_check', 'workspace', 'member_name', 'member_id', 'member_email', 'ticktick_taken_over', 'intercom_oauth', 'reply_credential', 'reply_admin_id', 'reply_admin_name'} | imap_setup.IDENTITY | calendar_setup.IDENTITY
# The source is set up but can't serve right now (shared browser in use, rate limit): saved anyway, and the
# collector's own retry reads it, instead of failing setup over a moment's contention.
BUSY = ('x_browser_busy', 'linkedin_browser_busy', 'x_rate_limited', 'outlook:microsoft_signin_pending', 'microsoft_broker_busy', 'microsoft_signin_blocked')
# Redacted sync error labels -> what to do about them (first matching prefix wins).
HINTS = (
    ('account_identity_mismatch', 'the sign-in belongs to a different account than config.json says'),
    ('connection_identity_mismatch', 'Maton answered for a different connection; check the connection ID in config.json'),
    ('gmail:HTTP_403', 'enable the Gmail API in your Google Cloud project, or authorize again'),
    ('calendar:HTTP_403', 'enable the Google Calendar API in your Google Cloud project, or authorize again'),
    ('outlook:microsoft_signin_pending', 'Microsoft is still taking the new sign-in; it retries by itself'),
    ('microsoft_broker_busy', 'Microsoft is still taking the new sign-in; it retries by itself'),
    ('microsoft_signin_blocked', 'your organization’s Microsoft rules don’t let The Machine in: ask your admin to allow it; it retries by itself'),
    *((k, f'the {n} sign-in expired or was revoked: connect the account again') for k, n in (('outlook:microsoft_signin_expired', 'Microsoft'), ('gmail:google_signin_expired', 'Google'), ('calendar:google_signin_expired', 'Google'))),
    ('outlook:not_signed_in', 'sign in to Microsoft: assistant connect outlook'),
    ('microsoft_graph_not_configured', 'set your app registration: assistant connect outlook'),
    ('microsoft_scope_not_granted', 'the Microsoft account did not grant this; connect it again'),
    ('microsoft_broker', 'the control plane could not give a Microsoft token; connect the account again from your account page'),
    ('outlook:HTTP_403', 'Microsoft refused: check the app registration\'s API permissions, then connect again'),
    ('outlook', 'Microsoft Graph did not answer as expected; it retries by itself'),
    ('gmail', 'gog could not read Gmail: authorize again, and check the keyring password file'),
    ('calendar', 'gog could not read the calendar: authorize again, and check the keyring password file'),
    ('slack_signin_expired', 'the Slack sign-in ended or was removed in Slack; sign in with Slack again'),
    ('slack_broker', 'the control plane could not give a Slack token; it retries by itself'),
    ('slack_invalid_auth', 'Maton rejected the API key'),
    ('slack_token_revoked', 'the Slack sign-in in Maton was revoked; reconnect Slack in Maton'),
    ('slack_credential_unavailable', 'the Maton credential file needs exactly one MATON_API_KEY=… line'),
    ('slack', 'Slack did not answer; check the connection in the dashboard'),
    ('missing_salesflare_credential', 'the Salesflare credential file needs a SALESFLARE_API_KEY=… line'),
    ('salesflare:HTTP_401', 'Salesflare rejected the API key'), ('salesflare:HTTP_403', 'Salesflare refused that key; use the key of a user who can see the accounts'), ('salesflare:HTTP_5', 'Salesflare had a problem on its side; try again in a minute'),
    ('whatsapp_source_unavailable', 'WhatsApp could not be read; is this Machine still linked in WhatsApp, Linked devices?'),
    ('whatsapp_unlinked', 'WhatsApp unlinked this Machine; link it again from Connections'),
    ('whatsapp', 'WhatsApp did not answer as expected; it retries by itself'),
    ('telegram_app_blocked', 'Telegram stopped accepting this Machine’s app ID; add your own from my.telegram.org and connect Telegram again'),
    ('telegram_logged_out', 'Telegram logged this Machine out; connect Telegram again'),
    ('telegram_source_unavailable', 'the Telegram mirror has not written its store yet; is its service running?'), ('signal_unlinked', 'Signal unlinked this Machine; link it again from Connections'), ('signal_outdated', 'Signal no longer accepts this Machine’s Signal client; update The Machine'), ('signal_source_unavailable', 'the Signal mirror has not written its store yet; is its service running?'),
    ('connector_code', 'this connector’s code needs an update; ask The Machine in chat to fix it'),
    ('android_offline', 'the phone is not connected to OpenClaw right now; open the OpenClaw app on it'),
    ('android_notifications_unavailable', 'allow notification access for the OpenClaw app on the phone'),
    ('android_identity_mismatch', 'that phone is not paired with OpenClaw any more; pick it again'),
    ('android_needs_app', 'connect your phone again, from The Machine app on it'), ('android', 'the OpenClaw Gateway could not reach the phone'),
    ('x_browser_busy', 'your Machine’s browser was busy; it retries by itself'),
    ('linkedin_browser_busy', 'your Machine’s browser was busy; it retries by itself'),
    ('x_rate_limited', 'X asked to slow down; it retries by itself'),
    ('x_browser_unreachable', 'your Machine’s browser stopped answering; it restarts it and retries by itself'),
    ('linkedin_browser_unreachable', 'your Machine’s browser stopped answering; it restarts it and retries by itself'),
    *((code, 'the browser didn’t answer; it retries by itself') for code in ('x_browser_stalled', 'linkedin_browser_stalled')),
    ('network:', 'a network error; it retries by itself'),
    ('timeout', 'the source was slow to answer; it retries by itself'),
) + imap_setup.HINTS + calendar_setup.HINTS + imessage.HINTS
# A built-in source's own setup errors, as a connector's SETUP 'errors': code prefix -> (message, fix[, help page])
ERRORS = {'android': {'android_offline': ('Your phone isn’t connected', 'open the OpenClaw app on it. New phone? Pair it first',
                                          'android#phone-not-connected')}, 'imessage': imessage.ERRORS}
FALLBACK = 'try again in a minute; if it keeps failing, use Something\'s wrong?'  # a code with no words of its own: shown everywhere, hosted too


class SetupError(Exception):  # the owner reads message and fix; learn: a help page ('android#a-section'); code: for the log; open: {'url', 'name'} of the page to do it on
    def __init__(self, message, fix='', learn='', code=''):
        self.message, self.fix, self.learn, self.code, self.open = message, fix, learn, str(code or ''), None
        super().__init__(message + (f' (fix: {fix})' if fix else ''))


class UI(choose_many.InTerminal):
    """Terminal questions. Without a terminal every question takes its default and nothing is approved."""
    def __init__(self, interactive=True):
        self.interactive = interactive

    def say(self, text=''):
        print(text, flush=True)

    def ask(self, prompt, default='', always=False):
        if not self.interactive:
            return default
        answer = input(f'{prompt}{f" [{default}]" if default else ""}: ').strip()
        return answer or default

    def secret(self, prompt):
        return getpass.getpass(prompt + ': ').strip() if self.interactive else ''

    def yes(self, prompt, default=True):
        if not self.interactive:
            return False
        answer = input(f'{prompt} [{"Y/n" if default else "y/N"}]: ').strip().lower()
        return default if not answer else answer.startswith('y')

    def choose(self, prompt, options):
        """options: [(value, label)]; one option is taken without asking."""
        if len(options) == 1:
            return options[0][0]
        for number, (_, label) in enumerate(options, 1):
            self.say(f'  {number}. {label}')
        while True:
            answer = self.ask(prompt, '1')
            if answer.isdigit() and 1 <= int(answer) <= len(options):
                return options[int(answer) - 1][0]
            if not self.interactive:
                return options[0][0]


class WebUI(choose_many.OnPage):
    """The same questions, answered on the dashboard while `connect` runs inside the service (Connections, Add): each
    question waits there, up to `wait` seconds, for the owner's answer, and what it says is shown there as it goes.
    A key typed there only goes to the step that asked for it, never into these lines or a log."""
    interactive = True
    web = True  # steps that need a terminal (a QR code, a browser on this computer) say what to run instead
    reconnect = False  # signing an existing account in again: its address, access and calendar stay as they are

    explains = True  # how to get a key: said in these lines, unless the dashboard's form already says it (prefill)
    guess = False  # Work or Personal from the address it signs in as (prefill)
    team_domains = ()  # the domains of Work Fleet teammates' addresses: an address on one is Work (guess_boundary)
    home, here, wait_signin = '', False, 0  # the dashboard's address a sign-in page can come back to (google_step.py), or whether the browser is on this computer itself; seconds a LinkedIn or X connect waits for the owner to sign in there (onboarding.connect)

    def __init__(self, wait=900):
        self.lines, self.question, self.wait, self.cancelled = [], None, wait, False
        self._answer, self._asked, self._cond = None, 0, threading.Condition()
        self.answers, self.secrets, self.marks = {}, {}, True
        self.signing_in = None  # the site the connect waits on the owner to sign in to (wait_signed_in)
        self.code = None  # a code to show: {'kind': 'device', 'code', 'url'} (GitHub) or {'kind': 'pair', 'code'} (WhatsApp)
        # More for the next question only: {'phone_first': i} (the choice to lead with on a phone, where a QR code on
        # the same screen can't be scanned), {'resend': True} (a Send the code again button), {'note': text}
        self.extra = None

    def prefill(self, answers=None, secrets=None):
        """What the dashboard's form for this source already said, as a setup page's form does (agent ScriptedUI):
        questions it answers are not asked, and the ones it leaves take their default when they have one. A choice
        or question it has no answer for, and every confirmation, still waits here for the owner."""
        self.answers = {_prompt_key(k): v for k, v in (answers or {}).items()}
        self.secrets = {_prompt_key(k): v for k, v in (secrets or {}).items()}
        self.explains = False  # the form said how to get each key
        # Work or personal is the owner's own marking only when the form gave one (new_account); 'guess' takes it from
        # the address once it is known (connect)
        self.guess = self.answers.get('part of your life') == 'guess'
        self.marks = bool(self.answers.get('part of your life')) and not self.guess

    def _match(self, table, prompt):
        prompt = _prompt_key(prompt)
        return next((v for k, v in table.items() if k in prompt), None)

    def say(self, text=''):
        with self._cond:
            self.lines += [line.strip() for line in str(text).splitlines() if line.strip()]
            del self.lines[:-200]

    def view(self):
        with self._cond:
            return {'lines': list(self.lines), 'question': choose_many.shown(self.question),
                    'signin': self.signing_in, 'code': dict(self.code) if self.code else None}

    def show_code(self, code):
        with self._cond:
            self.code = code

    def answer(self, question_id, value):
        """The owner's answer to the question showing now; False when that question is no longer asked."""
        with self._cond:
            if not self.question or self.question['id'] != question_id:
                return False
            self._answer = [value]
            self._cond.notify_all()
            return True

    def cancel(self):
        with self._cond:
            self.cancelled = True
            self._cond.notify_all()

    def _ask(self, kind, prompt, default='', options=None):
        with self._cond:
            if self.cancelled:
                raise SetupError('Stopped')
            self._asked += 1
            self.question = {'id': self._asked, 'kind': kind, 'prompt': str(prompt), 'options': options,
                             'default': '' if kind == 'secret' else default, **(self.extra or {})}
            self.extra = None
            self._answer = None
            given = self._cond.wait_for(lambda: self._answer is not None or self.cancelled, self.wait)
            self.question = None
            if self.cancelled:
                raise SetupError('Stopped')
            if not given:
                raise SetupError('No answer in time', 'start again', code='no_answer')
            return self._answer[0]

    def ask(self, prompt, default='', always=False):
        given = self._match(self.answers, prompt)
        if given not in (None, ''):
            return str(given).strip()
        if self.answers and default and not always:
            return default  # the form left it: its default, as on the setup page (always: a question the form can't ask)
        answer = str(self._ask('ask', prompt, default) or '').strip()
        return answer or default

    def secret(self, prompt):
        given = self._match(self.secrets, prompt)
        if given:
            return str(given).strip()
        return str(self._ask('secret', prompt) or '').strip()

    def yes(self, prompt, default=True):
        return bool(self._ask('yes', prompt, bool(default)))

    def choose(self, prompt, options):
        if len(options) == 1:
            return options[0][0]
        wanted = self._match(self.answers, prompt)
        for value, label_ in options:
            if wanted is not None and (value == wanted or str(label_).lower() == str(wanted).lower()):
                return value
        if (wanted is not None or self._match(self.secrets, prompt)) and any(value is None for value, _ in options):
            return None  # not one offered (another company), or a key typed in the form beats the saved ones
        picked = self._ask('choose', prompt, 0, [str(label) for _, label in options])
        if not isinstance(picked, int) or not 0 <= picked < len(options):
            raise SetupError('Not one of the choices', 'start again')
        return options[picked][0]


def _prompt_key(text):
    """A form's question and the step's, compared loosely: case, spacing, quotes and an ellipsis written as … or ..."""
    text = unicodedata.normalize('NFKC', str(text)).replace('\u2019', "'").replace('\u2018', "'")
    return ' '.join(text.lower().split())


def catalog(config, *, waiting=()):
    """Sources to add and connected counts (excluding IDs in `waiting`). `broker` means hosted sign-in only;
    `account_page` names the account page section where a hosted Machine can also sign it in."""
    have = {}
    for account in config.get('accounts', []):
        if account.get('id') not in waiting:
            service = account.get('service', 'gmail')
            have[service] = have.get(service, 0) + 1
    brokered = {'gmail', 'calendar'} if config.get('google_broker') else set()
    brokered |= {'outlook', 'outlook_calendar'} if config.get('microsoft_broker') else set()
    found = []
    for name in sources():
        service = SERVICES.get(name, name)
        if service == 'docs' and config.get('manage_url') and not config.get('docs_consent'): continue  # hosted: Docs waits until its account page offers the consent (assistant.docs_offered)  # noqa: E701
        if service in ('google_meet', 'google_tasks', 'search_console') and config.get('manage_url') and not config.get(service + '_broker'):
            continue  # a hosted Machine: these wait until its control plane has their own sign-in
        if service in ('teams', 'ms_todo') and not teams_setup.offered(config, service) or service == 'shop' and not shop.enabled(config) \
                or not openclaw_off.offers(config, service):
            continue
        setup = setup_of(service) or {}
        found.append({'name': name, 'service': service, 'label': label(service), 'group': groups.group_of(service, setup.get('group')), 'note': setup.get('note'), 'what': setup.get('what'),
                      'connected': have.get(service, 0), 'broker': service in brokered or bool(setup.get('broker')),
                      'form': web_form(config, service), **({'last': True} if groups.last(service) else {}), **({'both': True} if service in BOTH else {}),
                      **({'account_page': setup['account_page']} if isinstance(setup.get('account_page'), str) else {})})
    return found


# The dashboard's form for a source (Connections, + Add), as the setup page's form: every question at once, the key as a
# password field, and Work (which company) or Personal as two choices, so nothing is typed as work:<Company>. How to get
# a key is said for the built-in sources here, and a connector's own note otherwise; a note that tells to run something
# in a terminal is left out, since the dashboard does that step itself (a sign-in in the Machine's browser, a code).
WEB_NOTES = {
    'github': 'Reads with GitHub’s own gh tool on your Machine, GET requests only. Not signed in there yet? '
              'You get a code to sign in with next.',
    'linkedin': 'Next, you sign in to LinkedIn on your Machine, right here.',
    'x': 'Next, you sign in to X on your Machine, right here.',
    'whatsapp': 'Next, you link your Machine in WhatsApp, Linked devices, with a code shown here.',
    'telegram': 'Next, you scan a QR code in Telegram.', 'signal': 'Next, you scan a QR code in Signal on your phone. It uses an unofficial Signal client, so it may stop working.', 'imap': 'Many providers need an app password for mail apps. Server settings are filled in for most.',
    'android': 'Install the OpenClaw app on your phone and pair it with your Machine first: https://themachine.computer/help/android#connect-it', **calendar_setup.NOTES, 'imessage': imessage.NOTE,
    'shortcut': 'It only reads, never changes anything in Shortcut.',
    'notion': 'Replies, new pages and edits wait for your OK.',
    'linear': 'Comments and changes wait for your OK.',
    'todoist': 'Shared projects stay out. Your to-dos go to Todoist too, and Done syncs both ways.'}  # Get your token (SETUP token_url) opens the page
WEB_TOKEN_LABELS = {'key': 'Get your API key', 'token': 'Get your token', 'telegram': 'Get your app ID', **calendar_setup.TOKEN_LABELS}  # the button to where a key is made
WEB_LEARN = {'telegram': 'telegram-chats', 'signal': 'signal-chats', 'imap': 'imap', **calendar_setup.LEARN}
WEB_SECRETS = {'salesflare': 'Salesflare API key', 'imap': 'Password', **calendar_setup.SECRETS}
WEB_ASKS = {'whatsapp': [['phone', 'Your WhatsApp phone number, with its country code (+32 470 12 34 56)']], 'gmail': [['email', 'Google account']], 'calendar': [['email', 'Google account']], 'imap': [['email', 'Email address']], **calendar_setup.ASKS}
TERMINAL_NOTE = re.compile(r'\b(?:openclaw|gh auth|assistant connect|wacli)\b|config\.json')  # setup-file notes stay in the terminal
NO_SCOPE, BOTH = service_registry.of(flag='no_scope'), service_registry.of(flag='both')  # no Work or Personal question; task apps (machine/services.py)


def web_form(config, service):
    """{ask: [[key, prompt]], secret, note, scope, browser, company}: what + Add asks for this source up front. `ask`
    leaves out a question with its own default (X's usual handle) or one found on the Machine (GitHub's login).
    `company`: the one to prefill for Work, from the boundaries this source would offer first."""
    setup = setup_of(service) or {}
    note, token_url = WEB_NOTES.get(service) or setup.get('form_note') or setup.get('note') or '', calendar_setup.TOKEN_URLS.get(service) or setup.get('token_url')
    if service == 'salesflare':
        app = (salesflare_preset(config) or {}).get('app_base') or salesflare_app_base(SALESFLARE_API)
        note, token_url = 'In Salesflare, create an API key under Settings, API keys.', f'{app}/#/settings/apikeys'
    ask = [[key, prompt] for key, prompt, *rest in setup.get('ask', []) if not rest and key not in (setup.get('detect') or {})] + WEB_ASKS.get(service, [])
    secret = WEB_SECRETS.get(service) or setup.get('secret')
    if service == 'telegram' and not telegram_has_app(config):  # a self-hosted Machine: the owner's own app ID
        ask, secret = ask + TELEGRAM_ASKS, TELEGRAM_SECRET
        note, token_url = 'First, create an app under API development tools. Telegram calls its ID and hash api_id and api_hash. ' + note, 'https://my.telegram.org'
    scope = service not in NO_SCOPE and setup.get('boundary') != 'workspace'
    works = [b.split(':', 1)[1] for b in boundaries(config, service) if b.startswith('work:')]
    company = works[0] if works else next((company_of(a.get('email')) for a in config.get('accounts', []) if company_of(a.get('email'))), '')
    return {'ask': ask, 'secret': secret, 'learn': WEB_LEARN.get(service) or setup.get('learn'), 'button': setup.get('button'), 'sign_in': bool(setup.get('sign_in')), 'note': None if TERMINAL_NOTE.search(note) else note or None,
            'token_url': token_url if str(token_url or '').startswith('https://') else None,
            'token_label': WEB_TOKEN_LABELS.get(service) or WEB_TOKEN_LABELS['key' if 'API key' in (secret or '') else 'token'], 'scope': scope, 'personal': service in ('whatsapp', 'telegram', 'signal'), 'browser': setup.get('browser'), 'company': company if scope else '', 'ask_company': service in service_registry.of(flag='ask_company'),
            'auto': scope and service in ADDRESS_SCOPE, 'advanced': imap_setup.FIELDS if service == 'imap' else calendar_setup.FIELDS.get(service)}


def run(args, **kwargs):
    kwargs.setdefault('capture_output', True)
    kwargs.setdefault('text', True)
    try:
        return openclaw_cli.run_any(args, timeout=kwargs.pop('timeout', 60), **kwargs)
    except (OSError, subprocess.TimeoutExpired) as error:
        return subprocess.CompletedProcess(args, 127, '', str(error))


ENV_LINE = re.compile(r'^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=')


def env_names(path):
    """Variable names in a KEY=value credential file. Values are never read out."""
    try:
        lines = Path(path).expanduser().read_text().splitlines()
    except OSError:
        return []
    return [m[1] for m in map(ENV_LINE.match, lines) if m]


def set_env(path, variable, value):
    """Set one KEY=value line and keep every other line (other keys, comments) as it was."""
    path = Path(path).expanduser()
    try:
        lines = path.read_text().splitlines()
    except OSError:
        lines = []
    done, out = False, []
    for line in lines:
        match = ENV_LINE.match(line)
        if match and match[1] == variable:
            if not done:
                out.append(f'{variable}={value}')
            done = True
        else:
            out.append(line)
    write_private(path, '\n'.join(out + ([] if done else [f'{variable}={value}'])) + '\n')


def write_private(path, text):
    path = Path(path)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as handle:
        handle.write(text)
    os.chmod(temp, 0o600)
    os.replace(temp, path)


def expand(value, home):
    if isinstance(value, str) and value.startswith('~/'):
        return str(Path(home) / value[2:])
    if isinstance(value, list):
        return [expand(v, home) for v in value]
    if isinstance(value, dict):
        return {k: expand(v, home) for k, v in value.items()}
    return value


_assistant = None


class _Reads:
    """The sources, credentials and connector plugins setup reads, each looked up in its own module at every use: they
    import this module, so not at the top, and a test's patch on that module (seams.patch_everywhere) reaches setup too."""
    WHERE = {'Android': 'machine.sources.android', 'Calendar': 'machine.sources.calendar',
             'CONNECTOR_HELPERS': 'machine.sources.connectors', 'Gmail': 'machine.sources.gmail',
             'Salesflare': 'machine.sources.salesflare', 'Signal': 'machine.sources.signal_chats',
             'Slack': 'machine.sources.slack', 'SourceError': 'sources', 'Telegram': 'machine.sources.telegram',
             'WhatsApp': 'machine.sources.whatsapp', 'connector_services': 'machine.sources.connectors',
             'credential': 'sources', 'load_connector': 'machine.sources.connectors'}

    def __getattr__(self, name):
        if name not in self.WHERE:
            raise AttributeError(name)
        return getattr(importlib.import_module(self.WHERE[name]), name)


def assistant():
    """What setup reads from the rest of the app (_Reads). Tests may patch this, or _assistant, to hand in their own."""
    global _assistant
    if _assistant is None:
        _assistant = _Reads()
    return _assistant


def home():
    return Path(os.environ.get('HOME') or Path.home())


def tool(config, name):
    path = (config or {}).get(name) or name
    return shutil.which(path) or (path if Path(path).is_file() else None)


def settle(config, name):
    """Where a program is now, kept in the config for the service: its PATH isn't the terminal's, and a program that moved
    since (another package manager, a new version) is found again."""
    known = tool(config, name)
    found = known or tool({}, name)
    if found and (not known or config.get(name) in (None, name)):
        config[name] = found
    return found


# ---------------------------------------------------------------- Telegram

def telegram_id(value):
    text = re.sub(r'^(telegram|tg):', '', str(value).strip(), flags=re.I)
    return text if re.fullmatch(r'-?\d{3,20}', text) else None


def json5(text):
    """JSON with comments and trailing commas (openclaw.json is JSON5), without a JSON5 library."""
    out, i, string = [], 0, None
    while i < len(text):
        c = text[i]
        if string:
            out.append(c)
            if c == '\\':
                out.append(text[i + 1:i + 2])
                i += 1
            elif c == string:
                string = None
        elif c in '"\'':
            string = c
            out.append(c)
        elif text.startswith('//', i):
            i = text.find('\n', i)
            i = len(text) if i < 0 else i - 1
        elif text.startswith('/*', i):
            end = text.find('*/', i + 2)
            i = len(text) if end < 0 else end + 1
        else:
            out.append(c)
        i += 1
    cleaned = re.sub(r',(\s*[}\]])', r'\1', ''.join(out))
    cleaned = re.sub(r"'((?:[^'\\]|\\.)*)'", lambda m: json.dumps(m[1]), cleaned)
    return json.loads(re.sub(r'([{,]\s*)([A-Za-z_$][\w$]*)\s*:', r'\1"\2":', cleaned))


def openclaw_dir(root=None):
    """OpenClaw's state directory: OPENCLAW_STATE_DIR, else ~/.openclaw."""
    if root is None and os.environ.get('OPENCLAW_STATE_DIR', '').strip():
        return Path(os.environ['OPENCLAW_STATE_DIR'].strip()).expanduser()
    return Path(root or home()) / '.openclaw'


def hooks_allowed(settings):
    """OpenClaw runs a non-bundled plugin's conversation hooks (review binding, recovery) only with this set."""
    entry = ((settings.get('plugins') or {}).get('entries') or {}).get('personal-assistant-bridge') or {}
    return bool((entry.get('hooks') or {}).get('allowConversationAccess'))


def openclaw_settings(root=None, path=None):
    """openclaw.json (OPENCLAW_CONFIG_PATH, else in the state directory), read-only; {} when unreadable."""
    path = path or (Path(os.environ['OPENCLAW_CONFIG_PATH'].strip()).expanduser() if root is None and os.environ.get('OPENCLAW_CONFIG_PATH', '').strip()
                    else openclaw_dir(root) / 'openclaw.json')
    try:
        text = path.read_text()
    except OSError:
        return {}
    for parse in (json.loads, json5):
        try:
            settings = parse(text)
            return settings if isinstance(settings, dict) else {}
        except ValueError:
            continue
    return {}


def telegram_accounts(settings):
    """{account name: its settings} for OpenClaw's Telegram channel; the top level is 'default'."""
    channel = (settings.get('channels') or {}).get('telegram') or {}
    accounts = {k: v for k, v in (channel.get('accounts') or {}).items() if isinstance(v, dict)} if isinstance(channel, dict) else {}
    if isinstance(channel, dict) and (not accounts or channel.get('botToken') or channel.get('tokenFile')):
        accounts = {'default': accounts.get('default', channel), **accounts}
    return accounts


def telegram_account(owner, root=None):
    """The OpenClaw Telegram account (bot) the owner talks to: the one whose allowFrom has them,
    else 'default', else the only one there is."""
    accounts = telegram_accounts(openclaw_settings(root))
    for name, account in accounts.items():
        allow = account.get('allowFrom') or []
        if str(owner) in {telegram_id(a) for a in (allow if isinstance(allow, list) else [allow])}:
            return name
    return 'default' if 'default' in accounts or len(accounts) != 1 else next(iter(accounts))


def telegram_owners(config=None, root=None):
    """Telegram IDs OpenClaw already trusts, owner first: commands.ownerAllowFrom, then the
    channel's allowFrom, then approved pairing senders. Read-only; never prints the bot token."""
    found = []
    settings = openclaw_settings(root)
    if settings:
        owners = (settings.get('commands') or {}).get('ownerAllowFrom') or []
        found += [o for o in (owners if isinstance(owners, list) else [owners]) if str(o).lower().startswith(('telegram:', 'tg:'))]
        for scope in telegram_accounts(settings).values():
            allow = scope.get('allowFrom') or []
            found += allow if isinstance(allow, list) else [allow]
    state = Path((config or {}).get('openclaw_state') or openclaw_dir(root) / 'state/openclaw.sqlite').expanduser()
    if state.exists():
        try:
            with closing(sqlite3.connect(f'file:{state}?mode=ro', uri=True, timeout=2)) as db:
                found += [r[0] for r in db.execute("SELECT entry FROM channel_pairing_allow_entries "
                                                   "WHERE channel_key='telegram' ORDER BY sort_order")]
        except sqlite3.Error:
            pass
    return list(dict.fromkeys(i for i in map(telegram_id, found) if i))


def pairing_requests(openclaw):
    result = run([openclaw, 'pairing', 'list', 'telegram', '--json'], timeout=30)
    try:
        return json.loads(result.stdout).get('requests') or [] if result.returncode == 0 else None
    except (ValueError, AttributeError):
        return None


def telegram_from_pairing(openclaw, ui, wait=120):
    """Ask the owner to message the bot, then read the sender ID from OpenClaw's pairing request
    and offer to approve it. Returns the numeric ID or None."""
    before = pairing_requests(openclaw)
    if before is None:
        return None
    known = {(r.get('id'), r.get('code')) for r in before}
    ui.say('Send any message to your OpenClaw bot in Telegram now; I will pick up your ID from it.\n'
           f'Waiting up to {wait // 60} minutes (Ctrl+C to type the ID yourself)...')
    deadline, new = time.monotonic() + wait, []
    try:
        while not new and time.monotonic() < deadline:
            time.sleep(3)
            new = [r for r in pairing_requests(openclaw) or [] if (r.get('id'), r.get('code')) not in known and telegram_id(r.get('id', ''))]
    except KeyboardInterrupt:
        ui.say('')
        return None
    if not new:
        ui.say('No new message reached the bot. If you were approved before, nothing new shows up here.')
        return None
    request = new[-1]
    sender = telegram_id(request['id'])
    meta = request.get('meta') or {}
    who = ', '.join(str(v) for v in meta.values() if isinstance(v, (str, int)) and str(v).strip())[:80] if isinstance(meta, dict) else ''
    ui.say(f'Got a message from Telegram user {sender}' + (f' ({who})' if who else '') + '.')
    if request.get('code') and ui.yes('Approve this account in OpenClaw so your bot answers it?', True):
        result = run([openclaw, 'pairing', 'approve', 'telegram', str(request['code']), '--notify'], timeout=60)
        ui.say('  approved' if result.returncode == 0 else
               f'  could not approve it; run: openclaw pairing approve telegram {request["code"]}')
    return sender


# ---------------------------------------------------------------- detection for the wizard

def owner_name():
    return portable.owner_name()


def gog_env(config):
    env = os.environ.copy()
    env['GOG_KEYRING_BACKEND'] = 'file'
    password = Path(config.get('credentials', {}).get('gog-password') or '/nonexistent')
    if password.exists():
        env['GOG_KEYRING_PASSWORD'] = password.read_text().strip()
    env.pop('DBUS_SESSION_BUS_ADDRESS', None)
    return env


def gog_accounts(gog):
    """Google accounts gog already knows (email, client); no tokens are read."""
    if not gog:
        return []
    result = run([gog, 'auth', 'list', '--json', '--no-input'], timeout=20,
                 env={**os.environ, 'GOG_KEYRING_BACKEND': 'file', 'GOG_KEYRING_PASSWORD': ''})
    try:
        return [(a['email'], a.get('client') or 'default') for a in json.loads(result.stdout).get('accounts', []) if a.get('email')]
    except (ValueError, AttributeError, TypeError):
        return []


def gog_clients(gog):
    result = run([gog, 'auth', 'credentials', 'list', '--json'], timeout=20)
    try:
        clients = json.loads(result.stdout).get('clients') or []
        return sorted((c['client'] for c in clients), key=lambda name: not next(c.get('default') for c in clients if c['client'] == name))
    except (ValueError, AttributeError, TypeError, KeyError, StopIteration):
        return []


def android_nodes(openclaw):
    if not openclaw:
        return []
    result = run([openclaw, 'nodes', 'list', '--json'], timeout=30)
    try:
        return [n for n in json.loads(result.stdout).get('paired', []) if n.get('platform') == 'android' and n.get('nodeId')]
    except (ValueError, AttributeError):
        return []


def whatsapp_linked(wacli, store):
    if not wacli or not Path(store).is_dir():
        return None
    result = run([wacli, '--store', str(store), '--read-only', '--json', '--timeout', '15s', 'auth', 'status'],
                 timeout=20, env={**os.environ, 'WACLI_READONLY': '1'})
    try:
        data = json.loads(result.stdout).get('data') or {}
        return data.get('linked_jid') if data.get('authenticated') is True else None
    except (ValueError, AttributeError):
        return None


def suggested_sources(facts):
    """Default source list for the wizard from what is installed and linked on this machine."""
    chosen = ['gmail', 'calendar'] if facts.get('gog') else []
    if whatsapp_linked(facts.get('wacli'), home() / '.local/share/wacli'):
        chosen.append('whatsapp')
    if android_nodes(facts.get('openclaw')):
        chosen.append('android')
    return ','.join(chosen + (['gateway'] if gateway_unit() else []))


def discover(config):
    """[(what, command)] for accounts this machine already has that no source reads yet.
    Asks local tools only (gog, gh, OpenClaw, wacli); no tokens or messages are read."""
    accounts, found = config.get('accounts', []), []
    read = {str(a.get('email', '')).lower() for a in accounts if a.get('transport') == 'gog'}
    for email, _ in gog_accounts(tool(config, 'gog')):
        if email.lower() not in read:
            found.append((f'gog is signed in as {email}, but no source reads it', 'assistant connect gmail'))
    if not siblings(config, 'github') and shutil.which('gh') and setup_of('github'):
        login = run(['gh', 'api', 'user', '--jq', '.login'], timeout=20)
        if login.returncode == 0 and login.stdout.strip():
            found.append((f'gh is signed in as {login.stdout.strip()}', 'assistant connect github'))
    nodes = {a.get('node_id') for a in siblings(config, 'android')}
    for node in android_nodes(tool(config, 'openclaw')):
        if node['nodeId'] not in nodes:
            found.append((f'{node.get("displayName") or "an Android phone"} is paired with OpenClaw', 'assistant connect android'))
    linked = whatsapp_linked(tool(config, 'wacli'), home() / '.local/share/wacli')
    if linked and hashlib.sha256(linked.encode()).hexdigest() not in {a.get('identity_sha256') for a in siblings(config, 'whatsapp')}:
        found.append(('wacli has a linked WhatsApp', 'assistant connect whatsapp'))
    return found


# ---------------------------------------------------------------- config helpers

def load(path):
    try:
        return google_api.upgrade(json.loads(Path(path).read_text()))  # every account in today's form (google_api.upgrade)
    except OSError as error:
        raise SetupError(f'Cannot read {path}: {error.strerror}', 'run ./install.sh first') from None
    except ValueError as error:
        raise SetupError(f'{path} is not valid JSON: {error}', 'fix the file, or restore config.json.bak') from None


def save(path, config, by='owner'):
    """by: who made this change (owner, admin, system), for the record of permission changes only (machine/grant_history.py)."""
    path = Path(path)
    before = path.read_text() if path.exists() else None
    if before is not None:
        write_private(path.with_name(path.name + '.bak'), before)
    left_accounts.saving(before, config, by)
    write_private(path, json.dumps(config, indent=2) + '\n')
    grant_history.config_saved(before, config, by, 'onboarding.save')


def set_telegram(config_path, owner=None, remove_bot=False, restart=True, runner=None):
    """Turn The Machine's Telegram delivery on (owner = your Telegram user ID) or off (owner None).
    Off: cards, reminders and recaps reach you through the dashboard app instead. With remove_bot
    the OpenClaw Telegram account is deleted too, its bot token included. Returns notes to show."""
    runner = runner or run
    config, notes = load(config_path), []
    if importlib.import_module('machine.telegram_cache').own_bot(config).get('shared'):  # our cloud has to hear it, or it goes on taking messages for this Machine
        raise SetupError('Telegram is connected to The Machine’s bot', 'press Disconnect in Settings, Notifications, or send /disconnect to the bot')
    if owner is not None:
        if openclaw_off.on(config):
            raise SetupError('Telegram can’t be used on this Machine right now', 'assistant openclaw back')
        owner = telegram_id(owner)
        if not owner:
            raise SetupError('That is not a Telegram user ID', 'a number like 123456789; your bot\'s pairing reply shows it')
        config['telegram_owner'] = owner
        bot = telegram_account(owner)
        config.pop('telegram_account', None)
        if bot != 'default':
            config['telegram_account'] = bot
        if owner not in telegram_owners(config):
            notes.append('message your bot; if it asks for pairing: openclaw pairing approve telegram <code>')
    else:
        account = str(config.get('telegram_account') or 'default')
        if remove_bot:
            openclaw = tool(config, 'openclaw')
            if not openclaw:
                raise SetupError('openclaw CLI not found, so the bot stays', 'install OpenClaw, or leave out --remove-bot')
            result = runner([openclaw, 'channels', 'remove', '--channel', 'telegram', '--account', account, '--delete'], timeout=120)
            if result.returncode:
                raise SetupError('OpenClaw could not remove the Telegram bot: ' + ((result.stderr or result.stdout or '').strip()[:300] or 'no details'),
                                 f'openclaw channels remove --channel telegram --account {account} --delete')
            notes.append(f'removed the Telegram bot ({account}) and its token from OpenClaw')
            from machine.delivery import telegram_bot
            telegram_bot.own_file(config).unlink(missing_ok=True)  # and The Machine's own, if it has one
        config['telegram_owner'] = ''
        config.pop('telegram_account', None)
    save(config_path, config)
    if restart and service.available():
        service.restart(UNIT_NAME, run=runner)
    return notes


def data_dir(config):
    return Path(config['database']).expanduser().parent


def plugin(service):
    loader = getattr(assistant(), 'load_connector', None)
    return loader(service) if loader and service not in LABELS else None


def setup_of(service):
    """What `connect` asks for a non-built-in source: its connector's SETUP, or assistant.SETUPS
    for installs that build those sources in. A built-in one has only its 'what'."""
    if service in LABELS:
        return {'what': WHAT[service], **({'errors': ERRORS[service]} if service in ERRORS else {})}
    return getattr(plugin(service), 'SETUP', None) or (getattr(assistant(), 'SETUPS', None) or {}).get(service) or {}


def label(service):
    if service in LABELS:
        return LABELS[service]
    kinds = list((getattr(plugin(service), 'KINDS', None) or {}).values())
    return setup_of(service).get('label') or (kinds[0] if kinds else service.title())


def connect_name(account, config=None):
    name = 'crm' if account.get('service', 'gmail') == 'salesflare' else account.get('service', 'gmail')
    same = [a for a in (config or {}).get('accounts', []) if a.get('service', 'gmail') == account.get('service', 'gmail')]
    return name + (f' --account {account["id"]}' if len(same) > 1 else '')


def missing(config, account):
    """Why this account cannot sync yet ('' when it is filled in). Nothing is contacted."""
    if account.get('service', 'gmail') == 'gateway':
        return ''
    if account.get('service') == 'docs':  # it signs in as the owner's own Google or Microsoft connection on that address
        if not account.get('email'):
            return 'email is not set'
        if account.get('provider') == 'google' and account.get('own_grant') and account.get('transport') == 'broker' \
                and not (config.get('google_docs_broker') or {}).get('url'):
            return 'google_docs_broker url is not set'  # Google Docs with its own sign-in (a hosted Machine's Connect Google Docs)
        docs = plugin('docs')
        try:
            docs and docs.signin(config, account, types.SimpleNamespace(SourceError=SetupError))
        except SetupError:
            return 'no Google or Microsoft sign-in for this address yet'
        return ''
    if account.get('service') in ('teams', 'ms_todo'):
        return teams_setup.missing(config, account, plugin, SetupError)
    for key, value in PLACEHOLDERS.items():
        if account.get(key) in (value if isinstance(value, tuple) else (value,)):
            return f'{key} is still the example value'
    names = [account['credential']] if account.get('credential') else []
    if account.get('transport') in ('gog', 'gog-search'):
        names.append('gog-password')
    microsoft = account.get('service') in MICROSOFT
    if account.get('transport') == 'broker' and microsoft:
        if not (config.get('microsoft_broker') or {}).get('url'):
            return 'microsoft_broker url is not set'
        names.append('microsoft-broker')
    elif account.get('transport') == 'broker' and f"{account.get('service')}_broker" in (
            'zoom_broker', 'google_meet_broker', 'google_tasks_broker', 'search_console_broker', 'salesforce_broker'):
        key = account['service'] + '_broker'  # Zoom, Google Meet, Google Tasks and Salesforce: each its own sign-in and broker
        if not (config.get(key) or {}).get('url'):
            return f'{key} url is not set'
        names.append(account['service'] + '-broker')
    elif account.get('transport') == 'broker' and account.get('service') == 'stripe':
        if not (config.get('stripe_broker') or {}).get('url'):
            return 'stripe_broker url is not set'
        names.append('stripe-broker')
    elif account.get('transport') == 'broker' and account.get('service') == 'slack':
        if not (config.get('slack_broker') or {}).get('url'):
            return 'slack_broker url is not set'
        names.append('slack-broker')
    elif account.get('transport') == 'broker':
        if not (config.get('google_broker') or {}).get('url'):
            return 'google_broker url is not set'
        names.append('google-broker')
    if account.get('transport') == 'graph':
        if not (config.get('microsoft_graph') or {}).get('client_id'):
            return 'microsoft_graph client_id is not set'
        if not account.get('credential'):
            return 'not signed in to Microsoft yet'
    for name in names:
        path = config.get('credentials', {}).get(name)
        if not path or not Path(path).expanduser().exists():
            return 'not signed in to Google yet' if name == 'gog-password' else f'no {name} credential yet'
        variable = account.get('credential_variable') if name == account.get('credential') else None
        if variable and variable not in env_names(path):
            return f'{variable} is not in {Path(path).name}'
    for key, *_ in setup_of(account.get('service', 'gmail')).get('ask', []):
        if not account.get(key):
            return f'{key} is not set'
    return ''


# What reads a source on this computer, in words for a terminal, when it isn't where the service looks (sources.NOT_INSTALLED)
PROGRAMS = {'gog': 'gog (gogcli)', 'gh': 'GitHub’s gh', 'wacli': 'wacli'}


def program_of(service_name):
    """Which of PROGRAMS reads a source, or '' (Node.js, or a reader that comes with the app)."""
    google = service_name in ('docs', 'search_console') or service_name in service_registry.of(signin='google')
    transports = (service_registry.SERVICES.get(service_name) or {}).get('transports') or ()
    return 'gog' if google else next((p for p in PROGRAMS if p in transports), '')


def fix_command(config, account, error):
    """The terminal command that fixes a source's NOT_SET_UP or NOT_INSTALLED error, or ''."""
    if str(error or '').endswith(NOT_INSTALLED):
        service_name = account.get('service', 'gmail')
        if service_name == 'docs':  # it reads with the Gmail connection's program and sign-in
            return 'assistant connect gmail'
        return 'assistant connect ' + connect_name(account, config) if program_of(service_name) \
            else shlex.quote(str(Path(__file__).resolve().parent / 'install.sh'))  # finds Node.js and the rest again
    return 'assistant connect ' + connect_name(account, config) if str(error or '').endswith(NOT_SET_UP) else ''


def hint(error, account=None):
    name, _, code = str(error or '').rpartition(':')
    if ':' + code == NOT_SET_UP:
        return 'not signed in or no key yet; run: assistant connect'
    if ':' + code == NOT_INSTALLED:
        program = program_of(name)
        return f'{PROGRAMS.get(program, "the program that reads it, or Node.js,")} is not where the service looks: install it if it is missing, then ' + (
            f'run: assistant connect {"gmail" if name == "docs" else name}' if program else 'run ./install.sh again')
    return next((text for prefix, text in phone_words.own_hints(account, HINTS) if str(error or '').startswith(prefix)), '')


def setup_problem(service, error, account=None):
    """The SetupError for a source whose check failed with error (a redacted label), in the owner's words: its own
    (SETUP 'errors' or 'hints', ERRORS for a built-in one), else a HINTS line, else FALLBACK, under the source's label.
    Never an account ID or the raw code: that stays on the error (code) for logs, the terminal and the control plane."""
    own = next((text for prefix, text in [*phone_words.own_errors(account, setup_of(service).get('errors') or {}).items(), *(setup_of(service).get('hints') or {}).items()] if str(error).startswith(prefix)), '')
    return SetupError(*own, code=error) if isinstance(own, tuple) else SetupError(f'Couldn’t connect {label(service)}', own or hint(error) or FALLBACK, code=error)


def siblings(config, service):
    return [a for a in config.get('accounts', []) if a.get('service', 'gmail') == service]


def slug(text):
    text = unicodedata.normalize('NFKD', str(text)).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-') or 'account'


from machine.work_or_personal import (ADDRESS_SCOPE, CONSUMER_TENANT, TENANT_ID, WEBMAIL, ask_boundary, ask_scope,  # noqa: F401
                              boundary_label, company_of, guess_boundary, same_boundary, scope_label)


def same_signin(config, account):
    """The accounts that share this one's sign-in (its address: Gmail and Calendar of one Google account), itself included."""
    email = str(account.get('signin') or account.get('email') or account.get('handle') or '').strip().lower()  # signin: google_api.adopt
    if '@' not in email:
        return [account]
    return [a for a in config.get('accounts', []) if a is account or not {'shop', 'search_console'} & {a.get('service'), account.get('service')} and str(a.get('signin') or a.get('email') or a.get('handle') or '').strip().lower() == email]


def set_boundary(config_path, account_id, boundary):
    """The owner marks a sign-in Work (work:<Company>) or Personal: this account and the others on the same address
    get that boundary, marked as the owner's own choice (boundary_by: owner), which a Work Fleet's removal follows
    (machine/work_removal.py). Returns the ids changed."""
    config = load(config_path)
    account = next((a for a in config.get('accounts', []) if a.get('id') == account_id), None)
    if not account:
        raise SetupError('That account is not connected here')
    if str(account.get('boundary') or '').startswith('owner:'):
        raise SetupError('This source belongs to your Machine itself')
    text = str(boundary or '').strip()
    if not text or len(text) > 80 or not re.fullmatch(r'[^\x00-\x1f<>]+', text):
        raise SetupError('Pick work with a company name, or personal')
    label = boundary_label(text, default='')
    if not label or label.startswith('owner:'):
        raise SetupError('Pick work with a company name, or personal')
    changed = []
    for a in same_signin(config, account):
        if str(a.get('boundary') or '').startswith('owner:'):
            continue
        a['boundary'], a['boundary_by'] = label, 'owner'
        changed.append(a['id'])
    save(config_path, config)
    return changed


def set_abilities(config_path, account_id, values):
    """The owner's two switches for one connection (machine/abilities.py): Brings in signals and Can do things. Off is kept as
    "signals": false or "actions": false; on drops the key, so the account reads as it did before. Returns the account's
    abilities view."""
    from machine import abilities  # noqa: PLC0415
    config = load(config_path)
    account = next((a for a in config.get('accounts', []) if a.get('id') == account_id), None)
    if not account:
        raise SetupError('That account is not connected here')
    if str(account.get('boundary') or '').startswith('owner:'):
        raise SetupError('This source belongs to your Machine itself')
    try:
        fields = abilities.check(account, values)
    except OwnerError as error:  # a malformed request stays a ValueError: a bug, not the owner's
        raise SetupError(str(error)) from None
    for key, value in fields.items():
        if value is None:
            account.pop(key, None)
        else:
            account[key] = value
    if values['actions']:
        account.pop('ticktick_taken_over', None)
    save(config_path, config)
    return abilities.view(account)


def boundaries(config, service):
    """Boundaries a new account of this service could belong to, ones it does not cover yet first.
    Device and system boundaries (phone, WhatsApp, Gateway) are not offered for other sources."""
    devices = {'android', 'whatsapp', 'telegram', 'signal', 'gateway'}
    known = [a['boundary'] for a in config.get('accounts', []) if a.get('boundary') and ':' in a['boundary']
             and not a['boundary'].startswith('owner:') and (a.get('service', 'gmail') not in devices or a.get('service') == service)]
    covered = {a.get('boundary') for a in siblings(config, service)}
    people = {a.get('boundary') for a in config.get('accounts', []) if a.get('service', 'gmail') in ('gmail', 'calendar', 'outlook', 'outlook_calendar', 'slack', 'salesflare')}
    # Boundaries with a mailbox or calendar (a company, a person) first, ones this source does not cover yet before
    # ones it does, then the busiest. Every personal boundary is one choice, Personal (names.scope_choices).
    ordered = sorted(dict.fromkeys(known), key=lambda b: (b not in people, b in covered, -known.count(b)))
    return list(dict.fromkeys('personal:me' if b.startswith('personal:') else b for b in ordered))


def mark(account, ui):
    """Work or personal as the owner answered it: their own marking (boundary_by), unless nobody was asked (a terminal
    without input, or a form that left it to a guess: ui.marks false)."""
    if getattr(ui, 'interactive', True) and getattr(ui, 'marks', True):
        account['boundary_by'] = 'owner'
    else:
        account['boundary_by'] = 'guess'  # shown as guessed until the owner picks; an account with neither just offers the choice


def new_account(config, service, account_id=None, ui=None):
    """A new account for this service. It starts from one you already have (same transport, keys,
    client and settings, without its identity), else from the example; its boundary and id follow
    your own naming."""
    ui = ui or UI(False)
    same = siblings(config, service)
    if same and service != 'ticktick':
        first_ask = next(iter(setup_of(service).get('ask', [])), ('',))[0]
        account = {k: v for k, v in same[-1].items() if k not in IDENTITY and k != first_ask}
        template_id = None
    elif service in MICROSOFT or service == 'imap' or service in calendar_setup.ACCOUNTS:
        account = dict(MICROSOFT.get(service) or calendar_setup.ACCOUNTS.get(service) or imap_setup.ACCOUNT)
        template_id = account['id']
    elif service in LABELS:
        name = next(k for k, v in SERVICES.items() if v == service)
        example = json.loads((ROOT / 'config.example.json').read_text())
        account = next(a for a in example['accounts'] if a['id'] == CONNECTORS[name])
        template_id = account['id']
    else:
        account = dict(setup_of(service).get('account') or {'id': service, 'service': service, 'boundary': 'work'})
        template_id = account['id']
    account = expand(json.loads(json.dumps(account)), home())
    account.pop('exclude', None)  # example noise rules are not yours
    options = boundaries(config, service)
    if service == 'shop':
        account['boundary'] = 'personal:me'
    elif service in ('android', 'whatsapp', 'telegram', 'signal', 'gateway') and not same:
        # the example's Personal (personal:me), unless the owner picked Work or Personal for it (the setup page asks
        # for WhatsApp): then their pick, marked as theirs, so it never shows as guessed
        if service in ('whatsapp', 'telegram', 'signal') and getattr(ui, 'marks', False):
            account['boundary'] = ask_boundary(ui, account['boundary'])
            mark(account, ui)
    elif service in BOTH or setup_of(service).get('boundary') == 'workspace':  # a task app: Work and Personal alike (machine/todos/task_sync.py)
        account['boundary'] = (options[0] if options else 'personal:me') if service in BOTH else 'work'  # an area the owner has; a workspace: named by its check
    elif same or options:
        # Work (which company) or personal: the owner's own choice, which a Work Fleet's removal follows
        choice = ui.choose('Which part of your life is this account', [(b, scope_label(b)) for b in options]
                           + [(None, 'Another company, or personal')]) if options else None
        account['boundary'] = choice or ask_boundary(ui, account.get('boundary') if ':' in str(account.get('boundary')) else 'work:Main')
        mark(account, ui)
    elif str(account.get('boundary', '')).startswith('work') or ':' not in str(account.get('boundary', '')):
        account['boundary'] = ask_boundary(ui, account['boundary'] if ':' in str(account.get('boundary', '')) else 'work:Main')
        mark(account, ui)
    taken = {a['id'] for a in config.get('accounts', [])}
    suffix = 'crm' if service == 'salesflare' else service.replace('_', '-')
    # Your ids follow <boundary name>-<source> (acme-gmail): name this one the same way.
    yours = any(a['id'] == f"{slug(str(a.get('boundary', '')).split(':', 1)[-1])}-{'crm' if a.get('service') == 'salesflare' else a.get('service', 'gmail')}"
                for a in config.get('accounts', []))
    if account_id:
        account['id'] = account_id
    elif template_id and template_id not in taken and not yours:
        account['id'] = template_id
    else:
        kind, _, named = str(account.get('boundary', '')).partition(':')
        named = slug(named)
        account['id'] = f"{slug(kind) if named in (suffix, service, '', 'me') else named}-{suffix}"  # personal-telegram, not telegram-telegram or me-telegram
    base, number = account['id'], 2
    while account['id'] in taken:
        account['id'], number = f'{base}-{number}', number + 1
    if account.get('email') == PLACEHOLDERS['email']:
        emails = [a['email'] for a in config.get('accounts', []) if a.get('email') and a['email'] != PLACEHOLDERS['email']]
        nearby = [e for e in emails if any(a.get('email') == e and same_boundary(a.get('boundary'), account.get('boundary')) for a in config['accounts'])]
        if nearby or emails:
            account['email'] = (nearby or emails)[0]
            if 'owner_emails' in account:
                account['owner_emails'] = [account['email']]
    if account.get('transport') == 'gog':
        account['client'] = account.get('client') if same else next(
            (a['client'] for a in config.get('accounts', []) if a.get('transport') == 'gog'), account.get('client', 'default'))
        config.setdefault('credentials', {}).setdefault('gog-password', str(data_dir(config) / 'gog-password'))
    if service == 'ticktick':
        account['credential'] = account['id']
    if account.get('credential'):
        config.setdefault('credentials', {}).setdefault(account['credential'], str(data_dir(config) / f'{account["credential"]}.env'))
    return left_accounts.made(account, account_id)


def saved_keys(config, family):
    """(credential name, variable) for keys of this family already saved in any credential file. Names only."""
    return [(name, variable) for name, path in sorted(config.get('credentials', {}).items())
            for variable in env_names(path) if variable.startswith(family) and re.search(r'(KEY|TOKEN|SECRET)$', variable)]


def store_secret(config, account, ui, prompt, family=None, transform=None):
    """Ask for a key without echo and save it (mode 600). Keys of the same kind you already saved,
    in any credential file, are offered first by name. Other lines in a shared file are kept."""
    if family:
        saved = sorted(saved_keys(config, family), key=lambda o: o != (account.get('credential'), account.get('credential_variable')))
        if saved:
            choice = ui.choose(prompt, [(o, f'the saved {o[1]} ({Path(config["credentials"][o[0]]).name})') for o in saved]
                               + [(None, 'a new key')])
            if choice:
                account['credential'], account['credential_variable'] = choice
                return
    variable = account.get('credential_variable')
    shared = any(a.get('id') != account['id'] and a.get('credential') == account['credential']
                 and a.get('credential_variable') == variable for a in config.get('accounts', []))
    if shared:  # a new key must not replace the one other sources still use
        account['credential'] = account['id']
    name = account['credential']
    path = Path(config.setdefault('credentials', {}).setdefault(name, str(data_dir(config) / f'{name}.env'))).expanduser()
    has = path.exists() and (variable in env_names(path) if variable else bool(path.read_text().strip()))
    value = ui.secret(prompt + (' (Enter keeps the saved one)' if has else ''))
    if not value:
        if has:
            return
        raise SetupError(f'No {prompt.split(" (")[0]} given', 'rerun this when you have it')
    if transform:
        value = transform(value)
    if variable:
        set_env(path, variable, value.split('=', 1)[1].strip() if value.startswith(variable + '=') else value)
    else:
        write_private(path, value + '\n')
    return True


@left_accounts.settles
def check(config, account):
    """Read the source once as the service would. Returns None when it works, else a redacted error label."""
    a, service = assistant(), account.get('service', 'gmail')
    try:
        if service in ('gmail', 'outlook', 'imap'):
            a.Gmail(config, account).profile()
        elif service in ('calendar', 'outlook_calendar', *calendar_setup.SERVICES):
            a.Calendar(config, account).profile()
        elif service == 'slack':
            a.Slack(config, account).profile()
        elif service == 'salesflare':
            a.Salesflare(config, account).profile()
        elif service == 'whatsapp':
            a.WhatsApp(config, account).profile()
        elif service in ('telegram', 'signal'):
            (a.Telegram if service == 'telegram' else a.Signal)(config, account).profile()
        elif service == 'android':
            a.Android(config, account).snapshot()
        elif service == 'gateway':
            return None if shutil.which('journalctl') else 'journalctl_missing'
        elif getattr(a, 'load_connector', None):
            plugin = a.load_connector(service)
            helpers = a.CONNECTOR_HELPERS
            if callable(getattr(plugin, 'check', None)):
                return plugin.check(config, account, helpers)
            if not hasattr(plugin, 'Source'):
                return 'source_check_unavailable'
            source = plugin.Source(config, account, helpers)
            if callable(getattr(source, 'verify', None)):
                source.verify()
            elif callable(getattr(source, 'profile', None)):
                source.profile()
            elif service in ('linkedin', 'x'):
                source.page(int(time.time() * 1000), {})
            else:
                return 'source_check_unavailable'
        else:
            factory = {'intercom': a.Intercom, 'github': a.GitHubSource, 'stripe': a.StripeSource,
                       'linkedin': a.LinkedIn, 'x': a.X}.get(service)
            if not factory:
                return 'source_check_unavailable'
            source = factory(config, account)
            if callable(getattr(source, 'verify', None)):
                source.verify()
            elif callable(getattr(source, 'profile', None)):
                source.profile()
            elif service in ('linkedin', 'x'):
                source.page(int(time.time() * 1000), {})
            else:
                return 'source_check_unavailable'
        return None
    except a.SourceError as error:
        return google_api.recheck(config, account, error)  # another Gmail address than the sign-in's: adopt
    except (OSError, KeyError, TypeError, ValueError) as error:
        return 'setup_incomplete:' + type(error).__name__


# ---------------------------------------------------------------- per-source steps

def headless():
    return not (os.environ.get('DISPLAY') or os.environ.get('WAYLAND_DISPLAY')) or bool(os.environ.get('SSH_CONNECTION'))


def step_google(config, account, ui):
    gog = settle(config, 'gog')
    if not gog:
        raise SetupError('Google sign-in is not installed on this computer', 'install gog (gogcli), then run: assistant connect ' + account.get('service', 'gmail'))
    known = gog_accounts(gog)
    own = account.get('email') if account.get('email') not in (None, '', PLACEHOLDERS['email']) else ''
    used = {str(a.get('email', '')).lower() for a in siblings(config, account.get('service', 'gmail')) if a['id'] != account['id']}
    nearby = [a['email'] for a in config.get('accounts', []) if a.get('transport') == 'gog' and same_boundary(a.get('boundary'), account.get('boundary'))
              and a['id'] != account['id'] and a.get('email') not in (None, PLACEHOLDERS['email'])]
    unused = [e for e, _ in known if e.lower() not in used]
    email = own if own and getattr(ui, 'reconnect', False) else \
        ui.ask('Google account to read', own or next(iter(nearby + unused + [e for e, _ in known]), ''))
    if not email or '@' not in email:
        raise SetupError('No Google account given', 'rerun with the address you use for Gmail and Calendar')
    account['email'] = email
    if 'owner_emails' in account:
        account['owner_emails'] = sorted({email, *account['owner_emails']} - {PLACEHOLDERS['email']})
    clients = gog_clients(gog)
    client = next((c for e, c in known if e.lower() == email.lower() and c in clients), None)
    if not clients:
        ui.say('Google sign-in needs an OAuth client first. In the Google Cloud console: create a project, enable the Gmail\n'
               'and Google Calendar APIs, create an OAuth client of type "Desktop app" and download its JSON.\n'
               '(`gog auth setup` walks you through the same steps.)')
        path = ui.ask('Path to the downloaded client JSON')
        if not path or not Path(path).expanduser().is_file():
            raise SetupError('No OAuth client JSON', 'download it, then run: assistant connect ' + account.get('service', 'gmail'))
        client = account.get('client') or 'default'
        result = run([gog, 'auth', 'credentials', 'set', str(Path(path).expanduser()), '--client', client], timeout=30)
        if result.returncode:
            raise SetupError('Google sign-in could not store the OAuth client', 'gog auth credentials set <file> --client ' + client)
    elif not client:
        client = account.get('client') if account.get('client') in clients else clients[0]
        if len(clients) > 1:
            client = ui.choose('Google OAuth client', [(c, c) for c in clients])
    account['client'] = client
    password = Path(config.setdefault('credentials', {}).setdefault('gog-password', str(data_dir(config) / 'gog-password'))).expanduser()
    if not password.exists():
        # The service needs the keyring password too: reuse the one gog already uses here, never replace it.
        typed = os.environ.get('GOG_KEYRING_PASSWORD', '').strip()
        if typed:
            ui.say('  using your GOG_KEYRING_PASSWORD')
        elif known:
            typed = ui.secret('Password of your gog file keyring (it already holds ' + ', '.join(e for e, _ in known) + ')')
            if not typed:
                raise SetupError('No keyring password', 'run assistant connect again with the password your gog keyring uses '
                                 '(or export GOG_KEYRING_PASSWORD first)')
        else:  # the dashboard makes one without asking: nothing is in the keyring yet
            typed = '' if getattr(ui, 'web', False) else ui.secret('Password for the gog file keyring that keeps the Google token (Enter generates one)')
        write_private(password, (typed or secrets.token_urlsafe(24)) + '\n')
        ui.say('' if getattr(ui, 'web', False) else '  keyring password saved to ' + str(password) + (' (generated)' if not typed else ''))  # a path: terminal only
    if check(config, account) is None:
        ui.say('' if getattr(ui, 'web', False) else f'  {email} is already authorized')  # the dashboard says what got connected, not how
    else:
        sign_in(config, account, gog, ui)
    if account.get('service') == 'calendar':
        pick_calendar(config, account, ui)


def sign_in(config, account, gog, ui):
    email, client = account['email'], account['client']
    args = [gog, 'auth', 'add', email, '--client', client, '--services', 'gmail,calendar', '--readonly', '--gmail-scope', 'readonly']
    if getattr(ui, 'web', False):
        return sign_in_web(config, account, gog, ui, args)
    ui.say('Signing in to Google with read-only access to Gmail and Calendar' + (' (open the link it prints, then paste the address you land on)' if headless() else ' (a browser opens)') + '...')
    if headless():
        args.append('--manual')
    try:
        subprocess.run(args, env=gog_env(config), timeout=900)
    except (OSError, subprocess.TimeoutExpired):
        pass


def gog_same_scopes(config, gog, email, client):
    """Flags for `gog auth add` that ask Google for exactly the scopes this address's sign-in holds now, checked with
    gog's own dry run, so signing in again never widens or narrows what it may do. None when they cannot be matched."""
    listed = run([gog, 'auth', 'list', '--json', '--no-input'], env=gog_env(config), timeout=30)
    try:
        entry = next(a for a in json.loads(listed.stdout).get('accounts', [])
                     if str(a.get('email', '')).lower() == email.lower() and (a.get('client') or 'default') == client)
    except (ValueError, AttributeError, TypeError, StopIteration):
        return None
    have, services = set(entry.get('scopes') or []), [str(s) for s in entry.get('services') or []]
    if not have or not services:
        return None

    def asked(flags):
        result = run([gog, 'auth', 'add', email, '--client', client, *flags, '--dry-run', '--json', '--no-input'],
                     env=gog_env(config), timeout=30)
        try:
            return set(json.loads(result.stdout)['request']['scopes'])
        except (ValueError, KeyError, TypeError):
            return None

    gmail = ('readonly', 'full', 'send', 'read-send') if 'gmail' in services else (None,)
    drive = ('full', 'readonly', 'file') if 'drive' in services else (None,)
    tries = sorted(((r, g, d) for r in (True, False) for g in gmail for d in drive),  # the dashboard's own sign-in first, then gog's default
                   key=lambda t: 0 if t[0] and t[1] in ('readonly', None) else 1 if not t[0] and t[1] in ('full', None) and t[2] in ('full', None) else 2)
    for readonly, gmail_mode, drive_mode in tries:
        flags = ['--services', ','.join(services)] + (['--gmail-scope', gmail_mode] if gmail_mode else []) + (
            ['--drive-scope', drive_mode] if drive_mode else []) + (['--readonly'] if readonly else [])
        got = asked(flags)
        if got is None or not got <= have:
            continue
        if have - got:
            flags += ['--extra-scopes', ','.join(sorted(have - got))]
        if asked(flags) == have:
            return flags
    return None


def sign_in_web(config, account, gog, ui, args):
    """The same read-only Google sign-in from the dashboard: gog's remote flow (the address to open, then the address
    Google sends you back to, pasted). An address gog holds already (signing in again after it expired) asks for exactly
    the scopes it has now, never others; when those cannot be matched it stops and says what to run instead."""
    email, service = account['email'], account.get('service', 'gmail')
    again = email.lower() in {e.lower() for e, _ in gog_accounts(gog)}
    if again:
        ui.say('Checking what this Google sign-in may do now, to ask for the same again...')
        same = gog_same_scopes(config, gog, email, account['client'])
        if same is None:
            raise SetupError(f'{email} is signed in to Google already, with access this page cannot ask for again',
                             f'run this in a terminal on this computer: assistant connect {service}')
        args = [gog, 'auth', 'add', email, '--client', account['client'], *same, '--force-consent']
    from machine.sources import google_step

    def start():
        first = run(args + ['--remote', '--step', '1'], env=gog_env(config), timeout=60)
        url = next(iter(re.findall(r'https://accounts\.google\.com/\S+', first.stdout + '\n' + first.stderr)), None)
        if first.returncode or not url:
            raise SetupError('The Google sign-in could not start', f'run this in a terminal on this computer: assistant connect {service}')
        return url

    def finish(landed):
        return google_step.refused(run(args + ['--remote', '--step', '2', '--auth-url', landed], env=gog_env(config), timeout=120))
    google_step.sign_in(importlib.import_module('onboarding'), ui, email, again, start, finish)


def gog_calendars(config, account):
    """Calendars this Google account can see (its own, shared and subscribed ones). Read-only."""
    result = run([config['gog'], 'calendar', 'calendars', '--json', '--results-only', '--account', account['email'],
                  '--client', account['client'], '--no-input'], env=gog_env(config), timeout=30)
    try:
        items = json.loads(result.stdout)
    except ValueError:
        return []
    items = items if isinstance(items, list) else (items or {}).get('items') or []
    return [c for c in items if isinstance(c, dict) and c.get('id')]


def pick_calendar(config, account, ui):
    """Your own calendar unless you pick a shared one (a partner's, a team's)."""
    calendars = gog_calendars(config, account) if ui.interactive and not getattr(ui, 'reconnect', False) else []
    if len(calendars) < 2:  # signing in again keeps the calendar it reads
        return
    name = lambda c: c.get('summaryOverride') or c.get('summary') or c['id']
    calendars.sort(key=lambda c: (not c.get('primary'), not c.get('selected'), name(c).lower()))
    current = account.get('calendar_id', 'primary')
    options = [('primary' if c.get('primary') else c['id'], name(c) + (' (your own)' if c.get('primary') else '')) for c in calendars]
    options.sort(key=lambda o: o[0] != current)
    chosen = ui.choose('Which calendar', options)
    if chosen == 'primary':
        account.pop('calendar_id', None)
    else:
        account['calendar_id'] = chosen
        account.setdefault('display_name', next(text for value, text in options if value == chosen))


def explain(ui, text):
    """How to get a key or sign in: for a terminal. A web form (ui.explains False) already said it next to its fields."""
    if getattr(ui, 'explains', True):
        ui.say(text)


SALESFLARE_API = 'https://api.salesflare.com'


def salesflare_address(text):
    """An API address typed for another Salesflare server, as https://host[/path]. Only https: the key goes there."""
    text = str(text or '').strip()
    parsed = urllib.parse.urlparse(text if '://' in text else 'https://' + text)
    if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise SetupError(f'{text} is not an https address', 'type its https address, such as https://api.example.com')
    return f'https://{parsed.netloc}{parsed.path}'.rstrip('/')


def salesflare_app_base(api_base):
    """The web app next to an API address: stagingapi.x -> staging.x, api.x -> app.x."""
    host = urllib.parse.urlparse(api_base).netloc
    first, _, rest = host.partition('.')
    return 'https://' + ((first.replace('api', '') or 'app') + '.' + rest if rest else host)


def salesflare_preset(config):
    """The Salesflare server this install's new Salesflare accounts start on (`salesflare_server`, set by a hosted
    machine's control plane for a team on another server, such as staging), or None. Only https addresses on
    salesflare.com subdomains count; anything else is ignored, so new accounts start on Salesflare's own API."""
    preset = config.get('salesflare_server')
    if not isinstance(preset, dict):
        return None
    out = {}
    for field in ('api_base', 'app_base'):
        value = preset.get(field)
        if not isinstance(value, str):
            return None
        parsed = urllib.parse.urlparse(value.strip())
        host = (parsed.hostname or '').lower()
        if (parsed.scheme != 'https' or not host.endswith('.salesflare.com') or parsed.port or parsed.username or parsed.password
                or parsed.path.strip('/') or parsed.query or parsed.fragment or parsed.netloc.lower() != host):
            return None
        out[field] = 'https://' + host
    return out


def step_salesflare(config, account, ui):
    preset = salesflare_preset(config)
    new = account.get('id') not in {a.get('id') for a in config.get('accounts', [])}
    app = account.get('app_base') or (preset or {}).get('app_base') or salesflare_app_base(SALESFLARE_API)
    explain(ui, f'Salesflare: create an API key in Salesflare, under Settings, API keys: {app}/#/settings/apikeys')
    account.setdefault('credential_variable', 'SALESFLARE_API_KEY')
    store_secret(config, account, ui, 'Salesflare API key', 'SALESFLARE_')
    if preset and new and account.get('api_base') in (None, SALESFLARE_API):
        account.update(preset)  # a new account starts on the team's server, so its key is only sent there
    account.setdefault('api_base', SALESFLARE_API)
    while True:
        try:
            me = assistant().Salesflare(config, account).get('/me')
            break
        except assistant().SourceError as error:
            other = str(error) == 'salesflare:HTTP_401' and ui.ask(
                f'{account["api_base"]} rejected that key. Is it for another Salesflare server (staging, self-hosted)? '
                'Its API address, or Enter to stop')
            if not other:
                raise SetupError('Salesflare did not answer', hint(error) or FALLBACK, code=error) from None
            if salesflare_address(other) == account['api_base']:
                raise SetupError(f'{account["api_base"]} rejected that key', 'check the key, or give the API address of the server it is for')
            account['api_base'] = salesflare_address(other)
            account['app_base'] = salesflare_app_base(account['api_base'])
    account.update(user_id=me['id'], team_id=(me.get('team') or {}).get('id'), email=me['email'])
    account['owner_emails'] = sorted({me['email'], *account.get('owner_emails', [])} - {PLACEHOLDERS['email']})
    ui.say(f'  Salesflare: {me["email"]}')


def step_whatsapp(config, account, ui):
    import timeutil
    wacli = settle(config, 'wacli') or install_wacli(config, ui)
    if not wacli:
        raise SetupError('WhatsApp is not installed on this Machine',
                         '' if getattr(ui, 'web', False) else 'install wacli (https://wacli.sh), then run: assistant connect whatsapp')
    config['wacli'] = config.get('wacli') if config.get('wacli') not in (None, 'wacli') else wacli
    # The dashboard never asks for a folder: an account keeps the store it has (also a custom one), a new one takes the
    # default. Another store is for a terminal (assistant connect whatsapp).
    known = account.get('store') or str(home() / '.local/share/wacli')
    account['store'] = known if getattr(ui, 'web', False) else ui.ask('wacli store directory', known)
    linked = whatsapp_linked(wacli, account['store'])
    if not linked and getattr(ui, 'web', False):  # the dashboard: a pairing code to enter in WhatsApp, for the QR code a terminal shows
        with whatsapp_setup.store_paused(account['store']):
            linked = whatsapp_pair(wacli, account['store'], ui)
    if not linked and ui.yes('WhatsApp is not linked yet. Link it now? (scan the QR code in WhatsApp > Linked devices)', True):
        Path(account['store']).mkdir(parents=True, exist_ok=True)
        with whatsapp_setup.store_paused(account['store']):
            try:
                subprocess.run([wacli, '--store', account['store'], 'auth'], timeout=900, env={**os.environ, **WHATSAPP_DEVICE})
            except (OSError, subprocess.TimeoutExpired):
                pass
        linked = whatsapp_linked(wacli, account['store'])
    if not linked:
        raise SetupError('WhatsApp is not linked', f'wacli --store {account["store"]} auth, then: assistant connect whatsapp')
    account['identity_sha256'] = hashlib.sha256(linked.encode()).hexdigest()
    account['connected_at'] = timeutil.clock().strftime('%Y-%m-%dT%H:%M:%S+00:00')  # its card's first sync (assistant.whatsapp_history)
    ui.say('  WhatsApp: linked')
    whatsapp_setup.whatsapp_sync(wacli, account, ui)


PHONE = re.compile(r'[1-9][0-9]{7,14}')
# The name the phone shows under WhatsApp, Linked devices (wacli's WACLI_DEVICE_LABEL; without it, "wacli - Linux
# (host)"). WhatsApp keeps the name a device linked with: a device linked before shows the new one after linking again.
WHATSAPP_DEVICE = {'WACLI_DEVICE_LABEL': 'The Machine'}
WHATSAPP_HANDOFF = 10  # seconds wacli auth keeps the store after WhatsApp says connected, to save the session


def whatsapp_pair(wacli, store, ui):
    """Link WhatsApp from the dashboard: wacli asks WhatsApp for a pairing code for the owner's number, the dashboard
    shows it, and they enter it in WhatsApp, Linked devices, Link with phone number instead. Returns the linked id."""
    phone = re.sub(r'[\s()+.-]', '', ui.ask(WEB_ASKS['whatsapp'][0][1]))
    if not PHONE.fullmatch(phone):
        raise SetupError('That is not a phone number with its country code', 'add WhatsApp again and type it like +32 470 12 34 56')
    Path(store).mkdir(parents=True, exist_ok=True)
    failed, ends = [], []

    def seen(line):
        try:
            event = json.loads(line)
        except ValueError:
            return  # the QR code as text: the pairing code replaces it here
        data = event.get('data') if isinstance(event, dict) and isinstance(event.get('data'), dict) else {}
        if event.get('event') == 'pair_code' and isinstance(data.get('code'), str):
            ui.show_code({'kind': 'pair', 'code': data['code'][:16]})
        elif event.get('event') == 'connected':
            ui.show_code(None)  # "linked" is said once the store holds the session (step_whatsapp), never before
            # Connected now: the history WhatsApp keeps sending goes on in the sync (whatsapp_sync), not here. auth's
            # --idle-exit never fires while it arrives, so it ends shortly after linking (2026-11-06: minutes of waiting).
            ends[:] = [time.monotonic() + WHATSAPP_HANDOFF]
        elif event.get('event') == 'error':
            failed.append(str(data.get('message') or '')[-200:])
    code = follow([wacli, '--store', str(store), '--events', 'auth', '--qr-format', 'text', '--idle-exit', '20s', '--history-days', '30',
                   'auth', '--phone', phone], ui, seen, env=WHATSAPP_DEVICE, ends=ends)
    ui.show_code(None)
    if getattr(ui, 'cancelled', False):
        raise SetupError('Stopped')
    linked = whatsapp_linked(wacli, store)
    if not linked and code is None and not ends:
        raise SetupError('The code expired before WhatsApp took it', 'try again for a new code')
    if not linked:
        raise SetupError('WhatsApp was not linked' + (': ' + failed[-1] if failed and failed[-1] else ''), 'try again for a new code')
    return linked


def install_wacli(config, ui):
    """The pinned wacli build (github.com/Salesflare/wacli: wacli plus profile pictures through the sync), checked
    against its pinned checksum, into the data directory. None when declined or it can't be installed here."""
    data = wacli_release.pin()
    if not wacli_release.platform_key() or not ui.yes('Install WhatsApp on this Machine?' if getattr(ui, 'web', False) else
            f'wacli is not installed. Install wacli {wacli_release.version(data)} (github.com/{data["repository"]}, checked against its pinned checksum)?', True):
        return None
    base = data_dir(config) if config.get('database') else home() / '.local/share/personal-assistant'
    try:
        path = wacli_release.install(base / 'bin')
    except (OSError, RuntimeError, KeyError) as error:
        ui.say('  WhatsApp: could not install it here' if getattr(ui, 'web', False) else f'  WhatsApp: could not install wacli ({str(error)[:200]})')
        return None
    config['wacli'] = str(path)
    ui.say('  WhatsApp: installed' if getattr(ui, 'web', False) else f'  WhatsApp: installed wacli {wacli_release.version(data)}')
    return str(path)


# Telegram chats (telegram_mirror.py): the owner's own Telegram account, logged in as a device of theirs. Not the
# Telegram bot that brings to-dos (assistant telegram): that one is OpenClaw's and stays as it is.
TELEGRAM_APP = 'telegram_app'  # credentials name of the app ID file (TELEGRAM_API_ID=, TELEGRAM_API_HASH=)
TELEGRAM_ASKS = [['telegram_api_id', 'App ID']]
TELEGRAM_SECRET = 'App hash'
TELEGRAM_LOGIN = 900  # seconds a Telegram login waits for the owner


def telegram_base(config):
    return data_dir(config) if config.get('database') else home() / '.local/share/personal-assistant'


def telegram_app_path(config):
    """The app ID file: a hosted Machine's comes from its hosting, a self-hosted one's from the owner."""
    named = (config.get('credentials') or {}).get(TELEGRAM_APP)
    return Path(named).expanduser() if named else telegram_base(config) / 'telegram-app.env'


def telegram_has_app(config):
    from machine.chat_stores import telegram_store
    try:
        return bool(telegram_store.read_app(telegram_app_path(config)))
    except (KeyError, TypeError):
        return False


def telegram_app(config, ui, own=False):
    """The app ID file. The owner's own api_id and api_hash when this Machine has none (self-hosted), or when Telegram
    stopped accepting the one it has (`own`): kept in a file of their own, which a hosting never overwrites."""
    from machine.chat_stores import telegram_store
    path = telegram_app_path(config)
    if own or not telegram_store.read_app(path):
        path = telegram_base(config) / 'telegram-app-own.env'
        ui.say('  Telegram: this Machine needs a Telegram app ID of yours. Create one at https://my.telegram.org, API development tools.')
        api_id = re.sub(r'\s', '', ui.ask(TELEGRAM_ASKS[0][1]))
        api_hash = re.sub(r'\s', '', ui.secret(TELEGRAM_SECRET)).lower()
        if not api_id.isdigit() or not re.fullmatch(r'[0-9a-f]{32}', api_hash):
            raise SetupError('That is not a Telegram app ID and app hash', 'copy both from my.telegram.org, API development tools')
        write_private(path, f'TELEGRAM_API_ID={api_id}\nTELEGRAM_API_HASH={api_hash}\n')
    config.setdefault('credentials', {})[TELEGRAM_APP] = str(path)
    return path


def telegram_command(config, account, command, *more):
    parts = [service.python(), str(ROOT / 'telegram_mirror.py'), '--store', str(account['store']), '--app', str(telegram_app_path(config)),
             '--lib', str(telegram_base(config) / 'telegram-lib')]
    if config.get('database'):
        parts += ['--database', str(Path(config['database']).expanduser())]
    if account.get('telegram_include'):
        parts += ['--include', ','.join(str(c) for c in account['telegram_include'])]
    parts += ['--days', str(max(1, min(int(config.get('bootstrap_days', 7) or 7), 30)))]  # the first import's window, as for the other sources
    return parts + [command, *more]


def telegram_state(account):
    """The mirror's state for this account's store, {} when it has none yet."""
    from machine.chat_stores import telegram_store
    try:
        with closing(telegram_store.connect(account['store'], readonly=True)) as db:
            return telegram_store.get_state(db)
    except (sqlite3.Error, OSError):
        return {}


def telegram_qr_text(matrix):
    """A QR code for a terminal, two rows per line."""
    rows = list(matrix) + ['0' * len(matrix[0])] if len(matrix) % 2 else list(matrix)
    pick = {('1', '1'): '█', ('1', '0'): '▀', ('0', '1'): '▄', ('0', '0'): ' '}
    return '\n'.join(''.join(pick[a, b] for a, b in zip(top, low)) for top, low in zip(rows[::2], rows[1::2]))


def step_telegram(config, account, ui):
    """Telegram chats: the pinned libraries, the app ID, a login (a QR code to scan in Telegram, Settings, Devices,
    Link Desktop Device, or a code by phone), then the mirror as a user service. The cloud password goes straight
    to the login and is never kept."""
    from machine.setup import telegram_release
    from machine.chat_stores import telegram_store
    account['store'] = str(Path(account.get('store') or telegram_base(config) / 'telegram' / slug(account['id'])).expanduser())
    telegram_app(config, ui, own=Path(account['store'], telegram_store.DB_NAME).exists() and telegram_state(account).get('error') == 'app_blocked')
    try:
        telegram_release.install(telegram_base(config) / 'telegram-lib')
    except (OSError, RuntimeError) as error:
        raise SetupError(f'Could not install the Telegram libraries ({str(error)[:200]})', 'check the connection and add Telegram again')
    telegram_store.private_dir(account['store'])
    state = telegram_state(account)
    session = (Path(account['store']) / telegram_store.SESSION_NAME).exists()
    if not session or state.get('error'):
        state = telegram_login(config, account, ui)
    if not state.get('identity'):
        raise SetupError('Telegram is not logged in', 'add Telegram again')
    account['identity_sha256'] = state['identity']
    account.pop('app', None)
    first = (state.get('name') or '').split()
    if first and not account.get('display_name'):
        account['display_name'] = f'{first[0]}’s Telegram'  # like "<name>’s WhatsApp", never the internal id
    if telegram_follow(config, account, ui):
        ui.say(f'  Connected as {state["name"]}. Reading your chats now.' if state.get('name') else '  Connected. Reading your chats now.')


def telegram_login(config, account, ui):
    """One login through the mirror, which speaks JSON lines: what it shows goes to the dashboard (or the terminal),
    and the code or password the owner types goes to its stdin and nowhere else."""
    from machine.chat_stores import telegram_store
    telegram_stop_old(account)
    unit = telegram_unit(account)
    if service.available() and service.definition_path(unit, home()).exists():
        service.stop(unit, run=run)  # the store has one writer: the login, until the mirror starts again with it
    telegram_store.forget_session(account['store'])
    if getattr(ui, 'web', False):
        ui.extra = {'phone_first': 1}  # on a phone, the QR code can't be scanned from the same screen
    by_phone = ui.choose('How do you log in to Telegram', [('qr', 'Scan a QR code with Telegram on another device'),
                                                          ('phone', 'Get a code for your phone number')])
    extra = []
    if by_phone == 'phone':
        phone = '+' + re.sub(r'[^\d]', '', ui.ask('Your Telegram phone number, with its country code (+32 470 12 34 56)'))
        if not PHONE.fullmatch(phone[1:]):
            raise SetupError('That is not a phone number with its country code', 'add Telegram again and type it like +32 470 12 34 56')
        extra = ['--phone', phone]
    try:
        process = subprocess.Popen(telegram_command(config, account, 'login', *extra), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=subprocess.DEVNULL, text=True)
    except OSError as error:
        raise SetupError(f'Could not start the Telegram login ({error.strerror})')
    events, failed, done = [], [], threading.Event()

    def reader():
        for line in process.stdout:
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if isinstance(event, dict):
                events.append(event)
        done.set()
    threading.Thread(target=reader, daemon=True).start()

    def answer(field, value):
        try:
            process.stdin.write(json.dumps({field: value}) + '\n')
            process.stdin.flush()
        except (OSError, ValueError):
            pass
    def hide():
        if getattr(ui, 'web', False):
            ui.show_code(None)
    until, connected, sent, shown = time.monotonic() + TELEGRAM_LOGIN, None, None, False
    try:
        while not (done.is_set() and not events):
            if getattr(ui, 'cancelled', False) or time.monotonic() > until:
                raise SetupError('Stopped' if getattr(ui, 'cancelled', False) else 'The Telegram login took too long', 'add Telegram again')
            if not events:
                time.sleep(0.5)
                continue
            event = events.pop(0)
            kind = event.get('event')
            if kind == 'qr' and isinstance(event.get('matrix'), list):
                if getattr(ui, 'web', False):
                    ui.show_code({'kind': 'qr', 'matrix': [str(r)[:200] for r in event['matrix'][:200]], 'expires': str(event.get('expires') or '')})
                else:
                    ui.say(telegram_qr_text(event['matrix']))
                    if not shown:
                        ui.say('  In Telegram on your phone: Settings, Devices, Link Desktop Device, then scan this code.')
                shown = True
            elif kind in ('code_sent', 'code_wrong', 'code_expired', 'code_resend_failed'):
                hide()
                if kind == 'code_sent':
                    sent = event
                    ui.say(telegram_sent_line(event))
                elif kind == 'code_resend_failed':
                    ui.say(telegram_resend_failed(event))
                prompt = {'code_wrong': 'That code was wrong. The login code', 'code_expired': 'That code expired. Send the code again, then type the new one'}.get(kind, 'The login code')
                web = getattr(ui, 'web', False)
                if web:
                    ui.extra = {'resend': True}
                typed = ui.ask(prompt + ('' if web else ' (or type again for a new one)'))
                if typed.strip().lower() in ('again', TELEGRAM_RESEND):
                    answer('resend', True)
                else:
                    answer('code', typed)
            elif kind in ('password', 'password_wrong'):
                hide()
                hint = str(event.get('hint') or '')[:60]
                answer('password', ui.secret('Your Telegram cloud password' + (' (that one was wrong)' if kind == 'password_wrong' else '')
                                             + (f', hint: {hint}' if hint else '')))
            elif kind == 'connected':
                connected = event
            elif kind == 'error':
                failed.append(event)
        process.wait(30)
    finally:
        hide()
        if process.poll() is None:
            process.terminate()
            process.wait(10)
    if not connected:
        last = failed[-1] if failed else {}
        why = str(last.get('code') or '')
        if why == 'app_blocked':
            raise SetupError('Telegram does not accept this Machine’s app ID right now', 'add your own at my.telegram.org, then add Telegram again')
        if why in TELEGRAM_REFUSED:
            wait = int(last.get('wait') or 0)
            text = TELEGRAM_REFUSED[why]
            raise SetupError(text if not wait else f'{text} ({telegram_wait(wait)})', TELEGRAM_REFUSED_FIX.get(why, 'add Telegram again'))
        raise SetupError('Telegram was not logged in' + (f' ({why})' if why else ''), 'add Telegram again')
    return {**(telegram_state(account) or {'identity': connected.get('identity')}), 'name': str(connected.get('name') or '')[:100]}


TELEGRAM_RESEND = 'again'  # what the dashboard's Send the code again button answers
# Why Telegram refused a login, as the owner reads it (the mirror's error codes)
TELEGRAM_REFUSED = {
    'PhoneNumberInvalidError': 'Telegram doesn’t know that phone number',
    'PhoneNumberUnoccupiedError': 'That phone number has no Telegram account',
    'PhoneNumberBannedError': 'Telegram has banned that phone number',
    'PhoneNumberFloodError': 'Telegram sent this number too many codes for now',
    'FloodWaitError': 'Telegram asks to wait before sending another code',
    'email_setup_required': 'Telegram sends no code to this account until it has a login email',
    'code_wrong': 'Three wrong codes in a row',
    'password_wrong': 'Three wrong cloud passwords in a row',
    'qr_expired': 'The QR code was not scanned in time',
}
TELEGRAM_REFUSED_FIX = {
    'PhoneNumberInvalidError': 'check the number and its country code, then add Telegram again',
    'email_setup_required': 'scan the QR code with Telegram on another device instead',
    'PhoneNumberFloodError': 'try again later, or scan the QR code instead',
    'FloodWaitError': 'try again later, or scan the QR code instead',
}


def telegram_wait(seconds):
    return f'about {max(1, round(seconds / 60))} min' if seconds < 3600 else f'about {round(seconds / 3600)} h'


def telegram_sent_line(event):
    """Where Telegram sent the login code, in one line."""
    via, to = event.get('via'), str(event.get('to') or '')[:80]
    line = {'app': 'Code sent to your Telegram app on another device. Look in the Telegram chat there.',
            'sms': 'Code sent by SMS.', 'call': 'Telegram calls your phone with the code.',
            'fragment': 'Code sent to your Fragment number.',
            'email': f'Code sent to your login email {to}.' if to else 'Code sent to your login email.'}.get(via, 'Code sent.')
    return ('Sent again. ' if event.get('again') else '') + line


def telegram_resend_failed(event):
    wait = int(event.get('wait') or 0)
    if wait:
        return f'Telegram can’t send another code yet ({telegram_wait(wait)}). The last one still works.'
    return 'Telegram can’t send the code another way. The last one still works.'


def telegram_unit(account):
    """the-machine-personal-telegram.service: the account id already says Telegram."""
    return service.source_unit(account)


def telegram_follow(config, account, ui):
    """The mirror only reads while it runs: one per account as a user service (systemd on Linux, launchd on macOS),
    the store's single writer, which also sends what the owner approved. It never restarts after Telegram ends the
    session, only after a network drop or a flood wait. True once it runs."""
    telegram_stop_old(account)
    name = telegram_unit(account)
    unit = service.definition_path(name, home())
    parts = telegram_command(config, account, 'follow')
    if not service.available():
        ui.say('  Telegram: keep it running yourself: ' + ' '.join(shlex.quote(p) for p in parts))
        return False
    unit.parent.mkdir(parents=True, exist_ok=True)
    if service.manager() == 'launchd':
        unit.write_text(service.plist_text(parts, unit=name, base=home(), throttle=120))
        started = service.enable(name, run=run)
        if started.returncode:
            ui.say(f'  Telegram: start it with {service.hint("enable", name)}')
        return not started.returncode
    command = ' '.join(shlex.quote(str(part)) for part in parts)
    unit.write_text('[Unit]\nDescription=The Machine: Telegram chats\nAfter=network-online.target\n\n'
                    f'[Service]\nExecStart={command}\nRestart=on-failure\nRestartSec=120\nMemoryMax=512M\n\n[Install]\nWantedBy=default.target\n')
    run(['systemctl', '--user', 'daemon-reload'], timeout=30)
    started = run(['systemctl', '--user', 'enable', '--now', unit.name], timeout=60)
    if not started.returncode:
        service.restart(unit.name, run=run)  # a new login: a mirror still running would hold the old session
    if started.returncode:
        ui.say(f'  Telegram: start it with systemctl --user enable --now {unit.name}')
    return not started.returncode


def telegram_stop_old(account):
    """Stop and remove a mirror unit under its old name: the store has one writer."""
    for name in [f"the-machine-telegram-{re.sub(r'[^A-Za-z0-9_-]', '-', account['id'])}.service"]:  # its unit's name before this one, stopped when found
        unit = service.definition_path(name, home())
        if name == telegram_unit(account) or not unit.exists():
            continue
        if service.available():
            service.disable_now(name, run=run)
        unit.unlink(missing_ok=True)
        if service.available():
            service.reload(run=run)


def telegram_remove(config, account):
    """Disconnect: stop the mirror, log this device out at Telegram, and delete its store (messages, chats, session)."""
    telegram_stop_old(account)
    name = telegram_unit(account)
    unit = service.definition_path(name, home())
    if unit.exists():
        if service.available():
            service.disable_now(name, run=run)
        unit.unlink(missing_ok=True)
        if service.available():
            service.reload(run=run)
    store = account.get('store')
    if not store or not Path(store).exists():
        return
    run(telegram_command(config, account, 'logout'), timeout=120)
    if not any(a.get('store') == store for a in config.get('accounts', []) if a.get('id') != account.get('id')):
        shutil.rmtree(store, ignore_errors=True)


def step_android(config, account, ui):
    if openclaw_off.on(config): raise SetupError('Your Android phone connects from The Machine app', 'open the app on your phone and allow notification access')
    nodes = android_nodes(tool(config, 'openclaw'))
    if not nodes:
        raise SetupError('No Android phone is paired with OpenClaw', 'install the OpenClaw app on the phone, pair it with this Gateway (https://themachine.computer/help/android#connect-it), '
                         'allow notification access, then ' + ('add it here again' if getattr(ui, 'web', False) else 'run: assistant connect android'))
    account['node_id'] = ui.choose('Which phone', [(n['nodeId'], f'{n.get("displayName") or n["nodeId"]}'
                                                   + ('' if n.get('connected') else ' (offline now)')) for n in nodes])
    name = next(n.get('displayName') for n in nodes if n['nodeId'] == account['node_id'])
    ui.say(f'  Android: {name or account["node_id"]}')


def gateway_units():
    """The OpenClaw Gateway's systemd user units here (any name with openclaw in it), gateway ones first."""
    if not shutil.which('systemctl'):
        return []
    units = run(['systemctl', '--user', 'list-unit-files', '--type=service', '--no-legend', '--plain', '*openclaw*'], timeout=15).stdout.split()
    return sorted((u for u in units if u.endswith('.service')), key=lambda u: 'gateway' not in u)


def gateway_unit():
    """The Gateway unit to read logs from, or None when the Gateway does not run under systemd here."""
    units = gateway_units()
    return units[0] if units and shutil.which('journalctl') else None


def step_gateway(config, account, ui):
    """The Gateway's own systemd unit, also when it is named differently here."""
    units = gateway_units()
    if account.get('unit') not in units and units:
        account['unit'] = units[0]
    if not units:
        raise SetupError('No OpenClaw Gateway systemd unit found',
                         'the Gateway source reads its journal; install it as a service (openclaw gateway install) or remove this source')
    account.setdefault('unit', 'openclaw-gateway.service')


GH_DEVICE = 'https://github.com/login/device'
GH_CODE = re.compile(r'one-time code: ([A-Z0-9]{4}-[A-Z0-9]{4})')
CODE_WAIT = 900  # seconds a sign-in code shown on the dashboard (GitHub, WhatsApp) waits to be used


def end_process(process, grace=10):
    """Ask it to stop, and stop it if it is still busy after `grace` seconds (wacli auth saving history once linked
    took longer: the linked WhatsApp then showed as a failed setup)."""
    process.terminate()
    try:
        process.wait(grace)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(10)


OUTPUT_WAIT = 5  # seconds an ended tool's last lines get to arrive


def close_output(process, reader):
    """Close an ended tool's output once its reader is done. A child of the tool may still hold the pipe: closing it
    then would wait for that child, so it is left to the daemon reader, which ends with it."""
    reader.join(OUTPUT_WAIT)
    if not reader.is_alive():
        process.stdout.close()


def follow(command, ui, seen, wait=CODE_WAIT, env=None, ends=None):
    """Run a sign-in that shows a code (gh auth login, wacli auth) and hand each line to `seen` until it ends, the
    dashboard's Cancel, or `wait` seconds. Returns the exit code, or None when it was stopped. `ends`: a list `seen` may
    put a monotonic time in, when the sign-in is done but the tool keeps going (wacli auth while history arrives)."""
    try:
        process = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                   env={**os.environ, 'BROWSER': 'true', **(env or {})})  # nothing opens on the server: the code shows on the dashboard
    except OSError:
        return None
    reader = threading.Thread(target=lambda: [seen(line) for line in process.stdout], daemon=True)
    reader.start()
    until = time.monotonic() + wait
    while process.poll() is None:
        if ends and time.monotonic() > ends[0]:
            end_process(process)
            close_output(process, reader)
            return 0
        if getattr(ui, 'cancelled', False) or time.monotonic() > until:
            end_process(process)
            close_output(process, reader)
            return None
        time.sleep(1)
    close_output(process, reader)
    return process.returncode


def gh_signin(config, ui):
    """GitHub on the dashboard: gh signed in on this Machine already, or GitHub's own device sign-in, its code shown on
    the dashboard to enter at github.com/login/device (gh auth login --web, which keeps the token in gh's own store)."""
    gh = settle(config, 'gh')
    if not gh:
        raise SetupError('GitHub’s gh tool is not on this Machine', 'install it from https://cli.github.com, then add GitHub here again')
    if run([gh, 'auth', 'status', '--hostname', 'github.com'], timeout=20).returncode == 0:
        return
    ui.say('  sign in to GitHub with the code below')

    def seen(line):
        found = GH_CODE.search(line)
        if found:
            ui.show_code({'kind': 'device', 'code': found[1], 'url': GH_DEVICE})
    code = follow([gh, 'auth', 'login', '--hostname', 'github.com', '--web', '--git-protocol', 'https', '--skip-ssh-key'], ui, seen)
    ui.show_code(None)
    if getattr(ui, 'cancelled', False):
        raise SetupError('Stopped')
    if code != 0:
        raise SetupError('The GitHub sign-in didn’t finish', 'add GitHub again for a new code')
    ui.say('  signed in to GitHub')


def step_plugin(config, account, ui):
    setup = setup_of(account.get('service', 'gmail'))
    if account.get('service') in ('ms_todo', 'google_tasks'):
        raise SetupError({'ms_todo': 'Microsoft To Do needs its own Microsoft sign-in'}.get(account['service'], 'Google Tasks needs its own Google sign-in'), 'sign in from Connections, + Add')
    if account.get('service') == 'github' and getattr(ui, 'web', False):
        gh_signin(config, ui)  # instead of gh auth login in a terminal
    elif account.get('service') == 'github':
        settle(config, 'gh')
    if setup.get('sign_in') and plugin(account['service']).sign_in(config, account, ui): return  # noqa: E701 - signed in there; else its key
    if setup.get('note'):
        explain(ui, openclaw_off.note(config, setup['note']))
    for key, prompt, *rest in setup.get('ask', []):
        command = (setup.get('detect') or {}).get(key)
        program = command and tool(config, command[0])
        detected = run([program, *command[1:]], timeout=20).stdout.strip() if program else ''
        default = account.get(key) or detected or (rest[0].format(**account) if rest else '')
        account[key] = ui.ask(prompt, default)
        if not account[key]:
            raise SetupError(f'No {key} given', f'rerun: assistant connect {account.get("service", "gmail")}')
    if setup.get('secret'):
        if account.get('transport') == 'maton':
            account.update(transport=(setup.get('account') or {}).get('transport', 'api'))
            for field in ('connection_id', 'credential_variable'): account.pop(field, None)  # noqa: E701
            account['credential'] = (setup.get('account') or {}).get('credential') or account['service']
        account.setdefault('credential', account.get('service', 'gmail'))
        store_secret(config, account, ui, setup['secret'], setup.get('family'))


def step_ticktick(config, account, ui):
    from machine import abilities
    from connectors import ticktick
    from timeutil import clock

    def keep(value):
        plain = ticktick.TOKEN.fullmatch(value) and not value.startswith(('{', 'sealed:'))
        try:
            auth = {'access_token': value} if plain else ticktick.sign_in(json.loads(value), clock().timestamp())
            if auth:
                helpers = assistant().CONNECTOR_HELPERS
                ticktick.check(config, account, helpers, auth)
                return value if plain else ticktick.seal_signin(config, auth)
        except assistant().SourceError as error:
            raise setup_problem('ticktick', str(error), account) from None
        except (ValueError, OSError, ticktick.message_seal.SealError):
            pass
        raise SetupError('That doesn’t look like a TickTick API token', 'sign in with TickTick again')

    if account.pop('credential_variable', None):
        # Leave the old env file intact. The replacement has its own private credential.
        account['credential'] = 'ticktick-' + account['id']
    account.setdefault('credential', ticktick.SERVICE)
    if not store_secret(config, account, ui, ticktick.SETUP['secret'], transform=keep):
        check_new(config, account, ui, 'ticktick')
    if account.pop('ticktick_taken_over', False) and not abilities.actions_on(account):
        enabled = abilities.check(account, {'signals': True, 'actions': True})
        account.pop('actions')
        account['writes_since'] = enabled['writes_since']


def step_microsoft(config, account, ui):
    """Outlook mail or calendar. Hosted: the control plane's broker already holds the sign-in. Yourself: your own Entra app
    registration and a device-code sign-in; mail and calendar of one address share it."""
    from machine.sources import ms_graph
    own = account.get('email') if account.get('email') not in (None, '', PLACEHOLDERS['email']) else ''
    if account.get('transport') == 'broker':
        if not own:
            raise SetupError('No Microsoft account given', 'connect it from your account page')
        return
    app = config.setdefault('microsoft_graph', {})
    if not app.get('client_id'):
        explain(ui, 'Microsoft needs your own app registration once. In the Entra admin center (entra.microsoft.com), App '
                    'registrations, New registration: pick the account types you need, no redirect URI. Then Authentication: '
                    'Allow public client flows, Yes. Then API permissions, Microsoft Graph, Delegated: User.Read, Mail.Read and '
                    'Calendars.Read; add Mail.ReadWrite and Mail.Send to send what you approve.')
        app['client_id'] = ui.ask('Application (client) ID')
        if not re.fullmatch(r'[0-9a-fA-F-]{36}', app.get('client_id') or ''):
            config.pop('microsoft_graph', None)
            raise SetupError('No app registration given', 'rerun: assistant connect outlook')
        app['tenant'] = ui.ask('Tenant (common, organizations, consumers or your tenant ID)', app.get('tenant') or 'common')
    nearby = [a['email'] for a in config.get('accounts', []) if a.get('transport') == 'graph' and a['id'] != account['id']
              and a.get('email') not in (None, PLACEHOLDERS['email'])]
    again = bool(own) and getattr(ui, 'reconnect', False)  # signing in again: the same address and the same access
    email = own.lower() if again else ui.ask('Microsoft account to read', own or next(iter(nearby), '')).strip().lower()
    if '@' not in email:
        raise SetupError('No Microsoft account given', 'rerun with the address you use for Outlook')
    account['email'] = email
    name = ms_graph.credential_name(email)
    account['credential'] = name
    path = Path(config.setdefault('credentials', {}).setdefault(name, str(data_dir(config) / name))).expanduser()
    try:
        granted = set(json.loads(path.read_text()).get('scopes') or []) if path.exists() else set()
    except (OSError, ValueError):
        granted = set()
    send = 'Mail.Send' in granted if again and granted else ui.yes('Also send what you approve (and snooze those threads)?', True)
    wanted = set(ms_graph.SCOPES_READ) | (set(ms_graph.SCOPES_SEND) if send else set())
    if wanted <= {s for g in granted for s, answers in ms_graph.ANSWERS.items() if g in answers} and check(config, account) is None:
        ui.say(f'  {email} is already signed in')
        return
    try:
        seen = {}
        refresh, granted, signed_in = ms_graph.device_signin(app, sorted(wanted - ({'Mail.Read'} if send else set())), ui.say, seen=seen)
    except ms_graph.GraphError as error:
        blocked = ('Your organization’s Microsoft rules don’t let this app in', 'ask your admin to allow it, then connect again')
        raise SetupError(*(blocked if error.category == 'microsoft_signin_blocked' else ('Microsoft sign-in failed', 'rerun: assistant connect outlook')), code=error)
    if signed_in != email:
        raise SetupError(f'You signed in as {signed_in}, not {email}', 'rerun and sign in with ' + email)
    ms_graph.save_signin(path, refresh, granted)
    if seen.get('tid'):
        account['tenant_id'] = seen['tid']  # Work or Personal at sign-in (organization_of), and its Outlook links
    ui.say('  signed in' if getattr(ui, 'web', False) else '  signed in; the sign-in is saved to ' + str(path))


STEPS = {'gmail': step_google, 'calendar': step_google, 'outlook': step_microsoft, 'outlook_calendar': step_microsoft, 'imap': lambda *step: imap_setup.step(*step), **{s: lambda *step: calendar_setup.step(*step) for s in calendar_setup.SERVICES}, 'salesflare': step_salesflare, 'ticktick': step_ticktick,
         'whatsapp': step_whatsapp, 'telegram': step_telegram, 'signal': signal_setup.step_signal, 'android': step_android, 'gateway': step_gateway,
         # Browser history connects from the dashboard; its module loads only then (its imports build a time zone)
         'browser': lambda *step: importlib.import_module('machine.sources.browser_history').step(*step), 'shop': shop.step, 'search_console': lambda *step: importlib.import_module('machine.sources.search_console_setup').step(*step)}


def sources():
    extra = getattr(assistant(), 'connector_services', None)
    return sorted({*SERVICES} - {'salesflare', 'outlook-calendar', 'telegram-chats'}) + (extra() if extra else sorted(getattr(assistant(), 'SETUPS', None) or {}))


SIGNIN_EVERY = 10  # seconds between looks while a connect waits on the owner signing in to the browser
SIGNIN_LEFT = 120  # a sign-in page that has not moved for this long may have been left there: look then, and as often
# The site's own sign-in steps (its log-in page, a checkpoint asking for a code, a challenge), per browser site
SIGNIN_HOSTS = {'linkedin': ('linkedin.com',), 'x': ('x.com', 'twitter.com'), 'facebook': ('facebook.com',)}
SIGNIN_STEP = re.compile(r'(?i)log-?in|sign-?in|checkpoint|challenge|/uas/|/flow/|/2fa|verif')


def signin_tab(config, account, service):
    """The address of a tab of the site still on a sign-in step (the owner typing a password or a code there), or None.
    Only the browser's tab list: nothing is opened, loaded or brought to the front, and nothing on the page is read."""
    hosts = SIGNIN_HOSTS.get(setup_of(service).get('browser') or service)
    var = (setup_of(service).get('browser_env') or {}).get('browser_cdp')
    base = account.get('browser_cdp') or (os.environ.get(var) if var else None) or config.get('browser_cdp_url') or ''
    parsed = urllib.parse.urlsplit(str(base))
    if not hosts or parsed.scheme != 'http' or parsed.hostname not in ('127.0.0.1', 'localhost', '::1'):
        return None
    try:
        with urllib.request.urlopen(str(base).rstrip('/') + '/json/list', timeout=3) as reply:
            tabs = json.loads(reply.read() or b'[]')
    except (OSError, ValueError):
        return None
    for tab in tabs if isinstance(tabs, list) else []:
        url = urllib.parse.urlsplit(str(tab.get('url') or '') if isinstance(tab, dict) else '')
        host = (url.hostname or '').removeprefix('www.')
        if tab.get('type') == 'page' and any(host == h or host.endswith('.' + h) for h in hosts) and SIGNIN_STEP.search(url.path):
            return url.scheme + '://' + url.netloc + url.path
    return None


def wait_signed_in(config, account, name, ui, error):
    """A source read through the browser, connected before the owner signed in there: a UI that can wait (the hosted
    setup page, `ui.wait_signin` seconds) keeps looking until they are in, then the connect goes on by itself.
    While a tab of the site is on a sign-in step (the password, the code it emailed), it is left alone: a read then
    would open the site in the same browser in the middle of it. It looks once that tab moves on, or was left there.
    Returns the last check's error (None once signed in)."""
    ui.say(f'  waiting for you to sign in to {name} on your Machine...')
    until = time.monotonic() + float(ui.wait_signin)
    service, step, since = account.get('service'), None, time.monotonic()
    while error and error.endswith('_signed_out') and time.monotonic() < until:
        time.sleep(SIGNIN_EVERY)
        if getattr(ui, 'cancelled', False):  # Cancel on the dashboard
            raise SetupError('Stopped')
        now, step, was = time.monotonic(), signin_tab(config, account, service), step
        if step != was:
            since = now
        if step and now - since < SIGNIN_LEFT:
            continue
        since = now  # left there: look again after as long
        error = check(config, account)
    if not error:
        ui.say(f'  signed in to {name}')
    return error


def signin_only(service):
    return f'open Connections and choose Sign in with {label(service)}' if service in ('slack', 'zoom') else ''


def connect(config_path, name, ui, account_id=None, restart=True, another=False):
    """Set up one source: ask, write config and credentials, find IDs, read it once; then restart
    the service and show the first sync. Returns the account. Raises SetupError with a fix."""
    service = SERVICES.get(name, name)
    if fix := signin_only(service):
        raise SetupError(f'{label(service)} needs its own sign-in', fix)
    config = load(config_path)
    if service == 'shop' and not shop.enabled(config): raise SetupError('Shop sign-in is off on this Machine')  # noqa: E701
    if service in ('obsidian', 'imessage'):  # their own ways in (desktop app, a folder here, Obsidian Sync, the Mac); obsidian_local only now (a time zone)
        return (imessage if service == 'imessage' else importlib.import_module('machine.sources.obsidian_local')).connect(config_path, ui, account_id, restart)
    if service not in LABELS and not setup_of(service):
        raise SetupError(f'Unknown source {name}', 'choose one of: ' + ', '.join(sources()))
    same = [a for a in siblings(config, service) if not a.get('shared') or isinstance(a['shared'], dict) and a['shared'].get('origin')]  # never one from a Fleet grant (shared_connectors.received): an own key would go out as the shared one
    if service == 'ticktick' and another:
        account = None
    elif account_id:
        account = next((a for a in same if a['id'] == account_id), None)
    elif any(missing(config, a) for a in same):
        account = next(a for a in same if missing(config, a))
    elif same and ui.interactive:
        account = ui.choose(f'You already have {label(service)}', [(a, f'redo {a["id"]}' + (f' ({a["email"]})' if a.get('email') else ''))
                                                                   for a in same] + [(None, f'add another {label(service)} account')])
    else:
        account = same[0] if same else None
    existing = account is not None
    web = getattr(ui, 'web', False)  # the dashboard's run already shows its name; account IDs are for the terminal
    if not web: ui.say(f'\n{label(service)}' + (f' ({account["id"]})' if existing else ': new account'))  # noqa: E701
    account = json.loads(json.dumps(account)) if existing else new_account(config, service, account_id, ui)
    if not existing and not web: ui.say(f'  saving it as {account["id"]}' + (f' ({scope_label(account["boundary"])})' if ':' in str(account.get('boundary') or '') else ''))  # noqa: E701
    own = {field: os.environ[var] for field, var in (setup_of(service).get('browser_env') or {}).items() if os.environ.get(var)}
    if own and not any(account.get(field) for field in own):
        account.update(own)  # it reads in the browser it was signed in with, also once others are added
    # Redoing a connection: its key or sign-in as it was, put back when the new one is refused (another account's
    # sign-in, a mistyped token), so a working connection never breaks on a failed redo
    place = importlib.import_module('machine.fleet.same_account').key_file(config, account) if existing else None
    before = place.read_text() if place and place.is_file() else None
    try:
        with importlib.import_module('machine.sources.google_step').keeping(config, account):
            STEPS.get(service, step_plugin)(config, account, ui)
            error = None if service == 'ticktick' else check_new(config, account, ui, service)  # TickTick checks before saving
    except SetupError:
        if before is not None and place.read_text() != before:
            write_private(place, before)
        if setup_of(service).get('sign_in'): plugin(service).tidy(config)  # noqa: E701 - the refused sign-in goes
        raise
    account, existing = importlib.import_module('machine.fleet.same_account').signed_in(config, account, existing, account_id or service in STEPS, setup_of(service).get('browser'), write_private)
    if error and error.startswith(BUSY):
        ui.say(f'  ! not read yet: {hint(error) or error}. Saved; the first sync reads it.')
    if not existing and getattr(ui, 'guess', False) and account.get('email') and service not in (*BOTH, 'shop'):
        boundary, by = guess_boundary(config, account['email'], account, getattr(ui, 'team_domains', ()), account.get('tenant_id'))
        if boundary:
            account['boundary'], account['boundary_by'] = boundary, by
        else:  # asked: once its mail is in, scope_check.py looks whether it says the other (a to-do, never a switch)
            account['boundary'] = ask_scope(config, account, ui, organization_of(config, account))
            account['boundary_by'], account['scope_check'] = 'owner', True
    config['accounts'] = [account if a['id'] == account['id'] else a for a in config.get('accounts', [])] + ([] if existing else [account])
    save(config_path, config)
    if setup_of(service).get('sign_in'): plugin(service).tidy(config)  # noqa: E701 - the one before goes, now that the new one is saved
    ui.say(f'  ✓ {label(service)} connected')
    if restart:
        restart_and_sync(config, [account['id']], ui, config_path=config_path)
    return account


def check_new(config, account, ui, service):
    """The new connection read once (check), waiting for a browser sign-in where it can. A refusal raises SetupError;
    else None or a BUSY code (saved, the first sync reads it)."""
    error = check(config, account)
    waited = error and error.endswith('_signed_out') and getattr(ui, 'wait_signin', 0)
    if waited:
        if hasattr(ui, 'signing_in'):
            ui.signing_in = setup_of(service).get('browser') or service  # the dashboard offers that sign-in right there
        try:
            error = wait_signed_in(config, account, label(service), ui, error)
        finally:
            if hasattr(ui, 'signing_in'):
                ui.signing_in = None
    if error and error.endswith('_signed_out'):
        # in plain words: the raw code and the browser jargon stay out of what the owner reads
        raise SetupError(f'You are not signed in to {label(service)} on your Machine yet',
                         f'sign in to {label(service)} in your Machine\'s browser, then connect again',
                         code='signin_timeout' if waited else error)
    if error and not error.startswith(BUSY):
        if not getattr(ui, 'wait_signin', 0):
            logging.getLogger('personal-assistant').info('connect source=%s failed code=%s', service, error)  # the screen has words only
        raise setup_problem(service, error, account)
    return error


def disconnect(config_path, account_id):
    """Stop reading one account: it leaves config.json (the old file is kept as config.json.bak). What it already
    brought in stays, and so do sign-ins and keys, which other accounts or tools may share. Telegram chats (logged out
    at Telegram, its store deleted), Signal (its store and keys go), Todoist and TickTick (private sign-ins go) are exceptions."""
    config = load(config_path)
    account = next((a for a in config.get('accounts', []) if a.get('id') == account_id), None)
    if not account:
        raise SetupError('That account is not connected here')
    kind = account.get('service')
    if kind == 'telegram':
        telegram_remove(config, account)
    elif kind == 'signal':
        signal_setup.signal_remove(config, account)
    elif kind == 'todoist':
        from connectors.todoist import forget  # noqa: PLC0415 - not on the installer's path (its time zone may be unset)
        forget(config, account)  # private keys go unless another account uses them
    elif kind == 'ticktick' and not account.get('credential_variable'):
        from connectors.ticktick import forget  # noqa: PLC0415 - as Todoist's
        forget(config, account, assistant().CONNECTOR_HELPERS)  # also withdrawn at TickTick
    elif kind in ('search_console', 'trakkr'):
        importlib.import_module('connectors.' + kind).forget(config, account)  # its own sign-in, never the one for mail
    config['accounts'] = [a for a in config['accounts'] if a.get('id') != account_id and gog_docs.mail_of(config, a) is not account]  # its Google Docs too
    save(config_path, config)
    return account


def enable_replies(config_path, account_id, token, replies=True):
    """Marks the owner's own Sign in with Intercom as one, so a Fleet share asks for the read-only app instead. replies: the token
    also goes in <account>-reply (mode 600), apart from the read token, with its admin (GET /me), who replies go out as. Never for
    an account from a Fleet grant: a shared token only reads. Returns (admin id, name)."""
    config = load(config_path)
    account = next((a for a in config.get('accounts', []) if a.get('id') == account_id and a.get('service') == 'intercom'), None)
    if not account:
        raise SetupError('That Intercom account is not connected here')
    a = assistant()
    plugin = a.load_connector('intercom')
    if plugin.received(account):
        raise SetupError('A connection shared through your Fleet can only read', 'sign in with Intercom yourself to reply')
    account['intercom_oauth'] = True
    if not replies: return save(config_path, config)  # noqa: E701
    try:
        admin, name = plugin.reply_profile(config, account, token, a.CONNECTOR_HELPERS)
    except a.SourceError as error:
        save(config_path, config)  # the OAuth token can still reply in Intercom, even if the reply check did not finish
        raise SetupError('Intercom replies are not on', 'sign in with Intercom again, in the same workspace', code=error)
    name_ = f'{account_id}-reply'
    if name_ == account.get('credential'):
        raise SetupError('The reply token needs its own credential file')
    path = Path(config.setdefault('credentials', {}).setdefault(name_, str(data_dir(config) / f'{name_}.env'))).expanduser()
    write_private(path, token.strip() + '\n')
    account.update(reply_credential=name_, reply_admin_id=admin, reply_admin_name=name)
    save(config_path, config)
    return admin, name


GRANT_LABELS = {'google': 'Google', 'microsoft': 'Microsoft', 'zoom': 'Zoom', 'stripe': 'Stripe', 'slack': 'Slack', 'google_meet': 'Google Meet',
               'google_tasks': 'Google Tasks', 'search_console': 'Search Console', 'salesforce': 'Salesforce'}
GRANT_SERVICES = {provider: service_registry.of(signin=provider) for provider in GRANT_LABELS}
SLACK_KEY = r'[te][a-z0-9]{6,20}:[uw][a-z0-9]{6,20}'  # a Slack sign-in's name: '<team id>:<user id>' (slack_api.key)
# Sources signed in under their own name that bring a token of their own (Intercom, Trello, Shortcut, Notion)
OWN_SIGNINS = tuple(k for k, row in service_registry.SERVICES.items() if row['signin'] == k and k not in GRANT_LABELS)
DELIVERED = {*OWN_SIGNINS, 'microsoft_docs', 'microsoft_docs_write', 'microsoft_teams', 'microsoft_todo', *GRANT_SERVICES}


class AnswersUI(UI):
    """onboarding.UI with the answers and keys a sign-in brought along: everything else takes its default, nothing is
    approved, and nothing is printed (what it says could quote a key)."""
    def __init__(self, answers=None, secrets=None):
        super().__init__(interactive=True)
        self.answers, self.secrets = dict(answers or {}), dict(secrets or {})

    def _match(self, table, prompt):
        return next((v for k, v in table.items() if k.lower() in str(prompt).lower()), None)

    def say(self, text=''):
        pass

    def ask(self, prompt, default='', always=False):
        found = self._match(self.answers, prompt)
        return str(found) if found not in (None, '') else default

    def secret(self, prompt):
        return str(self._match(self.secrets, prompt) or '')

    def yes(self, prompt, default=True):
        return False

    def choose(self, prompt, options):
        wanted = self._match(self.answers, prompt)
        for value, label_ in options:
            if wanted is not None and str(label_).lower() == str(wanted).lower():
                return value
        if self._match(self.secrets, prompt) and any(value is None for value, _ in options):
            return None  # the key it brought beats the saved ones offered first
        return options[0][0]


def connect_delivered(config_path, args, team_domains=()):
    """A sign-in started on this Machine's dashboard, sealed for this paired self-hosted Machine (machine/fleet/core.py connects_round): {source,
    answers, secrets, replies?, another?}, as a hosted Machine's `connect` command. Only the sources in DELIVERED, and only the key that
    source asks for. The connector checks the key first (Intercom: GET /me, its workspace and admin) and keeps it in its private credential
    file. replies: the owner's own Sign in with Intercom, which also replies as them (enable_replies). Returns {'ok', 'name', 'replies'?}."""
    source = args.get('source') if isinstance(args, dict) else None
    if source in GRANT_SERVICES and source in DELIVERED:
        return connect_grant(config_path, source, args, team_domains)
    if source in ('microsoft_docs', 'microsoft_docs_write', 'microsoft_teams', 'microsoft_todo'):
        import sys
        from machine.fleet import microsoft_grants
        return {'microsoft_teams': microsoft_grants.teams, 'microsoft_todo': microsoft_grants.todo}.get(source, microsoft_grants.docs)(sys.modules[__name__], config_path, args)
    service = SERVICES.get(source, source)
    if source not in DELIVERED or not setup_of(service).get('secret'):
        raise SetupError('That source is not connected this way')
    prompt = setup_of(service)['secret']
    given = args.get('secrets') if isinstance(args.get('secrets'), dict) else {}
    token = given.get(prompt)
    if set(given) != {prompt} or not isinstance(token, str) or not 8 <= len(token) <= 12000 or any(c.isspace() for c in token):
        raise SetupError(f'No {prompt} came with it', 'sign in again from Connections, + Add')
    answers = {k: v for k, v in (args.get('answers') or {}).items() if isinstance(k, str) and isinstance(v, str) and len(k) < 200 and len(v) < 200} \
        if isinstance(args.get('answers'), dict) else {}
    if args.get('another') is True:  # a new account next to the ones you have, not one of those again
        answers['You already have'] = f'add another {label(service)} account'
    account = connect(config_path, source, AnswersUI(answers, {prompt: token}), restart=False, another=args.get('another') is True)
    result = {'ok': True, 'name': account.get('workspace_name') or account.get('company') or label(service)}
    if service == 'intercom':  # marked as a sign-in, replies or not
        try:
            result.update(enable_replies(config_path, account['id'], token, args.get('replies') is True) and {'replies': True} or {})
        except SetupError:
            result['replies'] = False
    return result


def connect_grant(config_path, provider, args, team_domains=()):
    """Google (Gmail and Calendar), Microsoft (Outlook mail and calendar) or Zoom, signed in from this paired Machine's
    dashboard with the control plane's own app: {source, grant: {provider, email, refresh_token, scopes}}. The refresh
    token is kept here only (machine/sources/mail_grants.py); access tokens come from the control plane this Machine is paired with
    (POST <Network>/<provider>-token, with this Machine's own device token), which uses it for that one call and keeps
    nothing, as for a hosted Machine's broker accounts. Each account is checked first with a real read as the address it
    signed in as (check); when one does not check out, nothing is kept. Work or Personal: guess_boundary, with the
    Microsoft tenant the grant names (tid) and the domains of Work Fleet teammates (team_domains); nobody can be asked
    here, so a doubt is Personal, a guess, which scope_check.py checks against the mail once it is in. Returns
    {'ok', 'name'}."""
    import timeutil
    from machine.fleet import core as fleet
    from machine.sources import mail_grants
    name = GRANT_LABELS[provider]
    grant = args.get('grant') if isinstance(args.get('grant'), dict) else {}
    email = str(grant.get('email') or '').strip().lower()
    refresh = grant.get('refresh_token')
    shape = {'stripe': r'acct_[a-z0-9]{6,40}', 'slack': SLACK_KEY}.get(provider, r'[^@\s]{1,200}@[^@\s]{1,200}\.[^@\s]{2,63}')  # Stripe: the account id; Slack: team and user
    if (grant.get('provider') != provider or not re.fullmatch(shape, email)
            or not isinstance(refresh, str) or not 8 <= len(refresh) <= 4096):
        raise SetupError(f'No {name} sign-in came with it', 'sign in again from Connections, + Add')
    config = load(config_path)
    url, key = fleet.device_broker_url(config, provider), provider + '_broker'
    device_token = (config.get('credentials') or {}).get('fleet')
    if not url:
        raise SetupError('Only a paired self-hosted Machine signs in this way', 'pair this Machine first')
    if (config.get(key) or {}).get('url') not in (None, url):
        raise SetupError(f'This Machine gets {name} access from another place', f'disconnect those {name} accounts first')
    try:
        previous = mail_grants.get(config, provider, email)
    except mail_grants.GrantError:
        raise SetupError('This Machine cannot keep sign-ins yet', 'try again in a minute') from None
    config[key] = {'url': url}
    config.setdefault('credentials', {})[provider + '-broker'] = device_token  # its own device token, as for the Network
    tid = str(grant.get('tid') or '').lower() if provider == 'microsoft' else ''
    tid = tid if TENANT_ID.fullmatch(tid) else ''
    same = [a for a in config.get('accounts', []) if str(a.get('signin') or a.get('email', '')).lower() == email and a.get('boundary')]
    if same or provider not in ('google', 'microsoft'):
        boundary = same[0]['boundary'] if same else boundary_label(company_of(email) or ('work' if provider in ('zoom', 'google_meet', 'salesforce') or groups.group_of(provider) == 'analytics' else 'personal'))
        doubt = False
    else:
        boundary = guess_boundary(config, email, None, team_domains, tid)[0]
        boundary, doubt = boundary or 'personal:me', not boundary
    if provider == 'stripe':
        return _connect_stripe_grant(config_path, config, email, refresh, previous)
    if provider == 'slack':
        return _connect_slack_grant(config_path, config, email, refresh, previous)
    mail_grants.put(config, provider, email, refresh)
    checked = []
    try:
        for service in GRANT_SERVICES[provider]:
            account = zoom_existing(config, email) if service == 'zoom' else google_api.signed_in(config.get('accounts'), service, email)
            if account is None:
                account = new_account(config, service, ui=AnswersUI({'part of your life': boundary, 'company': boundary, 'sign-in': email,
                                                                     'address': email}))
                account['boundary'] = boundary
                account.update({} if service in BOTH else {'boundary_by': 'guess'})  # guessed from the address (a task app: nothing to set)
                if doubt:
                    account['scope_check'] = True
            account = {**account, 'email': account.get('email') if account.get('signin') else email, 'transport': 'broker'}
            for kept in ('client', 'credential', 'credential_variable'):
                account.pop(kept, None)  # gog's client, or a token pasted before: the sign-in reads it now
            if service == 'zoom':
                account.pop('connection_id', None)
            if service in ('calendar', 'outlook_calendar'):
                account.setdefault('calendar_id', 'primary')
            if tid:
                account['tenant_id'] = tid
            if provider == 'microsoft':  # a refused sign-in right after this is Microsoft still settling (machine/sources/ms_graph.py)
                account['connected_at'] = timeutil.clock().strftime('%Y-%m-%dT%H:%M:%S+00:00')
            error = check(config, account)
            if error and not error.startswith(BUSY) and not re.match(r'outlook:HTTP_5\d\d\b', error):  # Graph down, sign-in fine: kept
                raise SetupError(f'{label(service)} for {email} did not check out', 'sign in again from Connections, + Add', code=error)
            checked.append(account)
        for account in checked:
            known = any(a.get('id') == account['id'] for a in config.get('accounts', []))
            config['accounts'] = [account if a.get('id') == account['id'] else a for a in config.get('accounts', [])] + ([] if known else [account])
        save(config_path, config)
    except BaseException:
        if previous:
            mail_grants.put(config, provider, email, previous)
        else:
            mail_grants.forget(config, provider, email, revoke=False)
        raise
    return {'ok': True, 'name': email}


def zoom_existing(config, email):
    """Find the owner's Zoom by sign-in. An older Maton account can omit email: ask Zoom whose account it reads."""
    accounts = [a for a in config.get('accounts', []) if a.get('service') == 'zoom' and not a.get('shared')]
    found = google_api.signed_in(accounts, 'zoom', email)
    if found:
        return found
    for account in accounts:
        if account.get('transport') != 'maton' or account.get('email') or account.get('signin'):
            continue
        a = assistant()
        try:
            me = a.load_connector('zoom').Source(config, account, a.CONNECTOR_HELPERS).me()
        except a.SourceError:
            continue  # if its identity can't be verified, leave the existing connection alone
        if str(me.get('email') or '').strip().lower() == email:
            return account
    return None


def _connect_stripe_grant(config_path, config, key, refresh, previous):
    """connect_grant for Stripe: one account per Stripe account id (no address), checked with a real read first."""
    from machine.sources import mail_grants
    from machine.fleet.shared_connectors import lasts, received  # noqa: PLC0415
    mail_grants.put(config, 'stripe', key, refresh)
    try:
        # the owner's own one, also a signed-in one they share with a Fleet (it keeps its share, now with this sign-in's
        # tokens). Never one from a Fleet grant, which is someone else's sign-in, nor a pasted key they share: teammates
        # may hold that key, so its share stays on it (a holder who leaves still asks for a replace) and this comes in next
        # to it, until the owner stops that share and shares this one.
        account = next((a for a in config.get('accounts', []) if a.get('service') == 'stripe' and not received(a)
                        and not (a.get('shared') and lasts(a)) and str(a.get('stripe_account', '')).lower() == key), None)
        if account is None:
            account = new_account(config, 'stripe', ui=AnswersUI({'part of your life': 'work', 'company': 'work'}))
            account['boundary'] = account.get('boundary') or 'work'
        account = {**account, 'stripe_account': key, 'transport': 'broker'}
        for name in ('credential', 'credential_variable', 'connection_id', 'account_name'):
            account.pop(name, None)  # started from another Stripe account here: not its key (new_account leaves out its Fleet share)
        error = check(config, account)
        if error and not error.startswith(BUSY):
            raise SetupError('Stripe did not check out', 'sign in again from Connections, + Add', code=error)
        known = any(a.get('id') == account['id'] for a in config.get('accounts', []))
        config['accounts'] = [account if a.get('id') == account['id'] else a for a in config.get('accounts', [])] + ([] if known else [account])
        save(config_path, config)
    except BaseException:
        if previous:
            mail_grants.put(config, 'stripe', key, previous)
        else:
            mail_grants.forget(config, 'stripe', key, revoke=False)
        raise
    return {'ok': True, 'name': account.get('account_name') or 'Stripe'}


def slack_signed_in(config, key, boundary=''):
    """The Slack account for a sign-in with Slack (machine/sources/slack_api.py), its refresh token already kept in machine/sources/mail_grants.py under
    `key` ('<team id>:<user id>'): the one this Machine reads through Maton for the same person in the same workspace is
    switched over (same id, same history), else a new one. Who it is and the workspace come from
    Slack itself (auth.test, users.info), then the account is checked with a real read like any other. Returns the
    account, not saved yet; raises SetupError when it does not check out."""
    if not re.fullmatch(SLACK_KEY, str(key or '')):
        raise SetupError('No Slack sign-in came with it', 'sign in with Slack again')
    team_id, user_id = (part.upper() for part in key.split(':', 1))
    account = next((a for a in config.get('accounts', []) if a.get('service') == 'slack' and not a.get('shared')
                    and str(a.get('team_id', '')).upper() == team_id and str(a.get('user_id', '')).upper() == user_id), None)
    account = dict(account) if account else {'service': 'slack', 'new': True}
    account.update(transport='broker', team_id=team_id, user_id=user_id)
    for name in ('credential', 'credential_variable', 'connection_id'):
        account.pop(name, None)  # the Maton key and connection: not used for this account any more
    slack = assistant().Slack(config, account)
    try:
        me = slack.get('auth.test')
        user = slack.get('users.info', {'user': user_id}).get('user') or {}
    except assistant().SourceError as error:
        raise SetupError('Slack did not answer', hint(error) or FALLBACK, code=error) from None
    if str(me.get('team_id', '')).upper() != team_id or str(me.get('user_id', '')).upper() != user_id:
        raise SetupError('Slack answered for another account', 'sign in with Slack again')
    if account.pop('new', None):
        guess = boundary_label(boundary or me.get('team') or 'work')
        account = {**new_account(config, 'slack', ui=AnswersUI({'part of your life': guess, 'company': guess})), **account}
        account.pop('slack_host', None)  # the example's or a sibling's workspace: this one's comes from Slack below
        account['boundary'] = guess
        account['boundary_by'] = 'owner' if boundary else 'guess'
    for name in ('credential', 'credential_variable', 'connection_id'):
        account.pop(name, None)  # not even from the example or a sibling account it started from
    account.update(transport='broker', team_id=team_id, user_id=user_id)
    account['email'] = (user.get('profile') or {}).get('email') or ''
    account['slack_host'] = urllib.parse.urlparse(me.get('url') or '').netloc or account.get('slack_host', '')
    if me.get('team'):
        account['display_name'] = account.get('display_name') or f"{me['team']} Slack"
    error = check(config, account)
    if error and not error.startswith(BUSY):
        raise SetupError('Slack did not check out', 'sign in with Slack again', code=error)
    return account


def _connect_slack_grant(config_path, config, key, refresh, previous):
    """connect_grant for Slack: one account per workspace and person, checked with a real read first (slack_signed_in)."""
    from machine.sources import mail_grants
    mail_grants.put(config, 'slack', key, refresh)
    try:
        account = slack_signed_in(config, key)
        known = any(a.get('id') == account['id'] for a in config.get('accounts', []))
        config['accounts'] = [account if a.get('id') == account['id'] else a for a in config.get('accounts', [])] + ([] if known else [account])
        save(config_path, config)
    except BaseException:
        if previous:
            mail_grants.put(config, 'slack', key, previous)
        else:
            mail_grants.forget(config, 'slack', key, revoke=False)
        raise
    return {'ok': True, 'name': account.get('slack_host') or 'Slack'}


# ---------------------------------------------------------------- service, first sync

def service_active(config_path=None):
    """Is the service running (and, given a config path, running with that config)?"""
    if not service.active(UNIT_NAME, run=run):
        return False
    if config_path is None:
        return True
    env = service.environment(UNIT_NAME, run=run)
    # Without ASSISTANT_CONFIG the service reads the default under its own HOME (not this process's).
    used = Path(env['ASSISTANT_CONFIG']) if env.get('ASSISTANT_CONFIG') else \
        Path(env.get('HOME') or portable.home_of_user()) / '.local/share/personal-assistant/config.json'
    return used.expanduser().resolve() == Path(config_path).expanduser().resolve()


def healthy(config, timeout=0):
    deadline = time.time() + timeout
    while True:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{config.get('port', 8787)}/health", timeout=3) as response:
                if json.loads(response.read()).get('ok'):
                    return True
        except (OSError, ValueError):
            pass
        if time.time() >= deadline:
            return False
        time.sleep(1)


def now():
    import timeutil
    return timeutil.clock().isoformat()


def restart_and_sync(config, account_ids, ui, wait=90, config_path=None):
    if not service_active(config_path):
        ui.say(f'  The running service reads another config; restart the one that reads {config_path} to start syncing.'
               if config_path and service_active() else f'  Start syncing with: {service.hint("restart")}')
        return False
    since = now()
    if service.took_accounts(config, account_ids):
        return first_sync(config, account_ids, since, ui, wait)
    result = service.restart(UNIT_NAME, run=run)
    if result.returncode or not healthy(config, 30):
        ui.say(f'  The service did not come back; see: {service.hint("logs")}')
        return False
    return first_sync(config, account_ids, since, ui, wait)


def database(config):
    path = Path(config.get('database', '')).expanduser()
    if not path.is_file():
        return None
    db = sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=5)
    db.row_factory = sqlite3.Row
    return db


def first_sync(config, account_ids, since, ui, wait=90):
    """Wait for each account's first sync after `since` and show what came in. Read-only."""
    import timeutil
    ui.say('First sync (Ctrl+C stops waiting; syncing goes on in the background):')
    deadline, seen = time.monotonic() + wait, {}
    try:
        while True:
            db = database(config)
            if db:
                with closing(db):
                    for account_id in account_ids:
                        row = db.execute('SELECT status,signals,error FROM sync_activity WHERE account_id=? AND at>=? '
                                         'ORDER BY at DESC LIMIT 1', (account_id, since)).fetchone()
                        if row:
                            seen[account_id] = dict(row)
            if len(seen) == len(account_ids) or time.monotonic() >= deadline:
                break
            time.sleep(2)
    except KeyboardInterrupt:
        ui.say('')
    week = (timeutil.clock() - dt.timedelta(days=7)).isoformat()
    counts = {}
    db = database(config)
    if db:
        with closing(db):
            for account_id in account_ids:
                counts[account_id] = db.execute('SELECT count(*), sum(occurred_at>=?) FROM events WHERE account_id=? AND deleted=0',
                                                (week, account_id)).fetchone()
    ok = True
    for account_id in account_ids:
        row, (total, recent) = seen.get(account_id), counts.get(account_id) or (0, 0)
        if not row:
            ui.say(f'  … {account_id}: no sync finished yet; it may still be working. Check later: assistant sources')
        elif row['status'] == 'failed':
            ok = False
            ui.say(f'  ✗ {account_id}: {row["error"]}' + (f': {hint(row["error"])}' if hint(row['error']) else ''))
        else:
            ui.say(f'  ✓ {account_id}: {total} signals so far ({recent or 0} from the last 7 days)')
    return ok


# ---------------------------------------------------------------- dashboard, USER.md

def dashboard_served(config, found=None):
    """The tailnet URL that proxies to this service, from `tailscale serve status` (found: one read of it), or None."""
    status = (found if found is not None else importlib.import_module('machine.upkeep.serve_heal').status()) or {}
    port = str(config.get('port', 8787))
    for host, web in (status.get('Web') or {}).items():
        for path, handler in ((web or {}).get('Handlers') or {}).items():
            target = str((handler or {}).get('Proxy', '')).rstrip('/')
            if target.endswith(':' + port) and ('127.0.0.1' in target or 'localhost' in target):
                return f'https://{host.removesuffix(":443")}{path.rstrip("/")}/'
    return None


def reachable(url):
    return importlib.import_module('machine.web.serving').answer(url) is not None  # anything answers HTTPS there (401s count)


def dashboard_url(config, found=None):
    """Where the dashboard is reachable: your own dashboard_host (Caddy, a custom domain, another
    proxy) when it answers, else the tailnet address from tailscale serve (found: one read of it), else None."""
    served = dashboard_served(config, found)
    host = str(config.get('dashboard_host') or '')
    if host and (not served or urllib.parse.urlparse(served).netloc != host):
        url = dashboard_address(config)
        if reachable(url):
            return url
    return served


def serve_command(config, https=None, path=None):
    """tailscale serve for the dashboard: on its own port (machine.ts.net:8443), so it is its own origin and
    the installed dashboard app never collides with OpenClaw's web app or anything else on :443."""
    https = https or str(config.get('dashboard_host') or '').rpartition(':')[2]
    path = (path or config.get('dashboard_path', '/')).rstrip('/') or '/'
    return ['tailscale' if shutil.which('tailscale') else portable.tailscale() or 'tailscale', 'serve', '--bg', f'--https={https if https.isdigit() else 443}', '--set-path', path, f'http://127.0.0.1:{config.get("port", 8787)}']


def serve_dashboard(config, ui):
    """Offer to publish the dashboard on the tailnet (only your tailnet can reach it)."""
    served = dashboard_url(config)
    if served:
        ui.say(f'Dashboard: {served}')
        return served
    if not portable.tailscale():
        return None
    command = serve_command(config)
    if not ui.yes(f'Make the dashboard reachable on your tailnet? ({" ".join(command)})', True):
        return importlib.import_module('machine.upkeep.serve_heal').record(config, False)  # a No: the service never puts it back by itself
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output, failed = (result.stdout or '') + (result.stderr or ''), result.returncode
    except subprocess.TimeoutExpired as error:  # it waits when Serve still has to be enabled for the tailnet
        output, failed = ''.join(x.decode() if isinstance(x, bytes) else x or '' for x in (error.stdout, error.stderr)), 1
    except OSError as error:
        output, failed = str(error), 1
    served = dashboard_served(config)
    if failed or not served:
        link = re.search(r'https://login\.tailscale\.com/\S+', output)
        if link:
            ui.say(f'  Tailscale Serve is not enabled on your tailnet yet. Enable it at {link[0]}, then run:\n    ' + ' '.join(command))
        elif re.search(r'access denied|operator|permission', output, re.I):
            ui.say('  tailscale refused. Allow your user once with: sudo tailscale set --operator=$USER, then run:\n    ' + ' '.join(command))
        else:
            ui.say('  tailscale serve did not work' + (': ' + output.strip().splitlines()[-1][:300] if output.strip() else '')
                   + '\n    try it yourself: ' + ' '.join(command))
        return None
    importlib.import_module('machine.upkeep.serve_heal').record(config, [command[-2]])  # the service puts this one back if it goes (serve_heal)
    ui.say(f'  Dashboard: {served} (add it to your phone\'s home screen)')
    return served


def user_md_path(workspace=None):
    return Path(workspace or os.environ.get('OPENCLAW_WORKSPACE') or home() / '.openclaw/workspace') / 'USER.md'


USER_MD_CONTEXT_LIMIT = 40000  # reviews and Do it runs read this much (USER_MD_LIMIT in openclaw-plugin/review-recovery.ts)


def user_md_too_long(workspace=None, limit=USER_MD_CONTEXT_LIMIT):
    """The length of USER.md when reviews and Do it runs would leave its end out, else 0."""
    try:
        size = len(user_md_path(workspace).read_text().strip())
    except (OSError, UnicodeDecodeError):
        return 0
    return size if size > limit else 0


def user_md_is_template(path):
    """OpenClaw seeds USER.md with its template; that one still says nothing about the owner."""
    try:
        text = path.read_text()
    except OSError:
        return False
    return '# USER.md - User Model' in text and '- Prefer ...' in text and '# About me' not in text


def starter_user_md(config):
    companies = sorted({a['boundary'].split(':', 1)[1] for a in config.get('accounts', [])
                        if str(a.get('boundary', '')).startswith('work:') and ':' in a['boundary']})
    emails = sorted({a['email'] for a in config.get('accounts', []) if a.get('email') and a['email'] != PLACEHOLDERS['email']})
    first = (config.get('owner_name') or '').split(' ')[0]
    return '\n'.join([
        '# About me', '',
        f'- Name: {config.get("owner_name") or ""}',
        f'- Time zone: {config.get("timezone") or ""}',
        f'- Work: {", ".join(companies)}' if companies else '- Work: ',
        f'- Email: {", ".join(emails)}' if emails else '- Email: ',
        '- Role: ', '',
        '## How I write', '',
        '- Languages: ',
        '- Tone: (for example: short and friendly, first names, no exclamation marks)',
        f'- Sign-off: {first}', '',
        '## What matters to me', '',
        '- (customers, projects, people you never want to keep waiting)', '',
        '## Leave alone', '',
        '- (newsletters, tools or people the assistant should ignore)', ''])


PROFILE_HEADING = '## Observed from my messages'
PROFILE_MARK = '<!-- assistant profile '
# Empty starter lines a profile draft covers; they go when the draft is saved, so nothing says the same twice.
STARTER_BLANKS = {'role': r'- Role: *', 'languages': r'- Languages: *', 'tone': r'- Tone: *(?:\(for example[^\n]*\))? *',
                  'voices': r'- Tone: *(?:\(for example[^\n]*\))? *'}
STARTER_SECTIONS = {'matters': '## What matters to me\n\n- (customers, projects, people you never want to keep waiting)\n',
                    'leave_alone': '## Leave alone\n\n- (newsletters, tools or people the assistant should ignore)\n'}


def render_profile(profile, day):
    """The USER.md section for a profile draft (assistant profile)."""
    lines = [PROFILE_HEADING, f'{PROFILE_MARK}{day}' + (f' · from {profile["based_on"]}' if profile.get('based_on') else '')
             + ' · edit freely; delete this line to keep later drafts out -->', '']
    for key, title in (('role', 'Role'), ('tone', 'Tone'), ('greeting', 'Greeting'), ('sign_off', 'Sign-off'), ('habits', 'Habits')):
        if profile.get(key):
            lines.append(f'- {title}: {profile[key]}')
    if profile.get('languages'):
        lines.append('- Languages: ' + '; '.join(x.rstrip(' .;') for x in profile['languages']))
    if profile.get('examples'):
        lines.append('- Sounds like: ' + ' · '.join(f'"{e.strip(chr(34))}"' for e in profile['examples']))
    if profile.get('voices'):
        lines += ['', '### Per channel', *(f'- {channel}: {voice}' for channel, voice in profile['voices'].items())]
    for key, title in (('matters', 'What matters'), ('leave_alone', 'Leave alone')):
        if profile.get(key):
            lines += ['', f'### {title}', *(f'- {item}' for item in profile[key])]
    return '\n'.join(lines) + '\n'


def merge_profile(text, profile, day):
    """USER.md with the draft as its own section: replaces an earlier draft section whose marker line is
    still there, drops the empty starter lines it covers, and never touches anything the owner wrote.
    None when the owner made an earlier draft section their own (marker deleted)."""
    text = text or ''
    found = re.search(r'^' + re.escape(PROFILE_HEADING) + r'\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    if found:
        if PROFILE_MARK not in found[1]:
            return None
        text = text[:found.start()] + text[found.end():]
    for key, pattern in STARTER_BLANKS.items():
        if profile.get(key):
            text = re.sub(r'^' + pattern + r'\n', '', text, flags=re.M)
    for key, section in STARTER_SECTIONS.items():
        if profile.get(key):
            text = text.replace(section, '')
    text = re.sub(r'\n{3,}', '\n\n', text).rstrip()
    return (text + '\n\n' if text else '') + render_profile(profile, day)


USER_MD_BUDGET = 4000  # OpenClaw chat sessions load this much of USER.md
# What goes first when a draft doesn't fit: the last examples, then the last people and projects, … the tone last.
PROFILE_DROP = ('examples', 'matters', 'leave_alone', 'habits', 'role', 'languages', 'greeting', 'sign_off', 'voices', 'tone')


def without_profile(text):
    """USER.md without an earlier draft section that still has its marker (the part a new draft keeps)."""
    found = re.search(r'^' + re.escape(PROFILE_HEADING) + r'\n(.*?)(?=^## |\Z)', text or '', re.M | re.S)
    return text[:found.start()] + text[found.end():] if found and PROFILE_MARK in found[1] else text or ''


def profile_room(text, limit=USER_MD_BUDGET):
    """Characters a draft section can use before USER.md passes what OpenClaw loads."""
    return limit - len(re.sub(r'\n{3,}', '\n\n', without_profile(text)).rstrip()) - 2


def fit_profile(text, profile, day, limit=USER_MD_BUDGET):
    """(merged USER.md, what was left out) with the draft trimmed to fit within limit, least useful
    lines first. Keeps at least one line; (None, []) when the owner made the section their own."""
    profile, left_out = {k: (list(v) if isinstance(v, list) else dict(v) if isinstance(v, dict) else v) for k, v in profile.items()}, []
    merged = merge_profile(text, profile, day)
    lines = lambda: sum(len(v) if isinstance(v, (list, dict)) else 1 for k, v in profile.items() if k in PROFILE_DROP and v)
    for key in PROFILE_DROP:
        while merged and len(merged) > limit and profile.get(key) and lines() > 1:
            if isinstance(profile[key], dict):  # voices: the least used channel goes first (they come most used first)
                channel, voice = profile[key].popitem()
                left_out.append(f'{channel} voice: {voice}')
                if not profile[key]:
                    profile.pop(key)
            elif isinstance(profile[key], list):
                left_out.append(f'{key.replace("_", " ")}: {profile[key].pop()}')
                if not profile[key]:
                    profile.pop(key)
            else:
                left_out.append(f'{key.replace("_", " ")}: {profile.pop(key)}')
            merged = merge_profile(text, profile, day)
    return merged, left_out


def says_how_you_write(path):
    """False for a USER.md that is only the starter: no draft section and the tone still blank."""
    try:
        text = path.read_text()
    except OSError:
        return False
    return PROFILE_HEADING in text or not re.search(r'^' + STARTER_BLANKS['tone'] + r'$', text, re.M)


def offer_user_md(config, ui, workspace=None):
    path = user_md_path(workspace)
    template = user_md_is_template(path)
    if path.exists() and not template:
        return False
    if not ui.yes(f'{"Add an About me section to" if template else "Write a starter"} {path} so your agent knows who you are? (edit it afterwards)', True):
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    text = starter_user_md(config)
    if template:
        text = path.read_text().rstrip() + '\n\n' + text
    write_private(path, text)
    ui.say(f'  wrote {path}; fill in the empty lines when you have a minute')
    return True


# ---------------------------------------------------------------- doctor

def ago(stamp):
    import timeutil
    try:
        seconds = (timeutil.clock() - dt.datetime.fromisoformat(str(stamp).replace('Z', '+00:00'))).total_seconds()
    except ValueError:
        return str(stamp)
    for size, unit in ((86400, 'day'), (3600, 'hour'), (60, 'minute')):
        if seconds >= size:
            count = int(seconds // size)
            return f'{count} {unit}{"s" if count > 1 else ""} ago'
    return 'just now'


def doctor(config_path, workspace=None):
    """Every check as (mark, text, fix): ✓ fine, ! worth a look, ✗ broken. Contacts none of your
    accounts (only your own dashboard address); source health comes from the service's own sync records."""
    import timeutil
    results = []
    add = lambda mark, text, fix='': results.append((mark, text, fix))
    try:
        config = load(config_path)
    except SetupError as error:
        return [('✗', error.message, error.fix)]
    add('✓', f'config {config_path}')
    for key in ('tailscale_owner', 'dashboard_host'):
        if not config.get(key):
            add('✗', f'{key} is empty in config.json', './install.sh, or set it in config.json')
    # Service
    if service.available():
        active = service_active()
        add('✓' if active else '✗', 'service ' + ('running' if active else 'not running'),
            '' if active else f'{service.hint("restart")}; then {service.hint("logs")}')
    up = healthy(config)
    add('✓' if up else '✗', f'health on 127.0.0.1:{config.get("port", 8787)} ' + ('OK' if up else 'not answering'),
        '' if up else service.hint('logs'))
    # OpenClaw bridge
    openclaw = not openclaw_off.on(config) and tool(config, 'openclaw')
    if not openclaw:
        add(*openclaw_off.doctor(config, openclaw))
    else:
        listed = run([openclaw, 'plugins', 'list', '--json'], timeout=60)
        try:
            plugins = json.loads(listed.stdout).get('plugins', []) if listed.returncode == 0 else None
        except (ValueError, AttributeError):
            plugins = None
        bridge = next((p for p in plugins or [] if p.get('id') == 'personal-assistant-bridge'), None)
        settings = openclaw_settings()
        if plugins is None:
            # The CLI failed (on a hosted Machine OpenClaw 2026.10.7 refuses it from another PID namespace): an empty
            # answer is not "not installed". openclaw.json says what is installed; the Gateway log says what loaded.
            reason = next((line.strip() for line in (listed.stderr or listed.stdout or '').splitlines() if line.strip()), '')[:160]
            plugin = settings.get('plugins') or {}
            entry = (plugin.get('entries') or {}).get('personal-assistant-bridge')
            if entry is None and 'personal-assistant-bridge' not in (plugin.get('installs') or {}):
                add('✗', 'OpenClaw bridge plugin not installed', './install.sh')
            elif (entry or {}).get('enabled') is False:
                add('✗', 'OpenClaw bridge plugin disabled',
                    'openclaw plugins enable personal-assistant-bridge && openclaw plugins reload personal-assistant-bridge --wait')
            elif not hooks_allowed(settings):
                add('✗', 'OpenClaw skips the bridge plugin\'s review hooks, so checks never finish',
                    'openclaw config set plugins.entries.personal-assistant-bridge.hooks.allowConversationAccess true --strict-json'
                    ' && openclaw plugins reload personal-assistant-bridge --wait')
            else:
                add('✓', 'OpenClaw bridge plugin installed')
            add('!', 'could not ask OpenClaw which plugins loaded' + (f': {reason}' if reason else ''), 'openclaw plugins list')
        elif not bridge:
            add('✗', 'OpenClaw bridge plugin not installed', './install.sh')
        elif not bridge.get('enabled') or bridge.get('status') not in (None, 'loaded'):
            add('✗', f'OpenClaw bridge plugin {"disabled" if not bridge.get("enabled") else bridge.get("status")}',
                'openclaw plugins enable personal-assistant-bridge && openclaw plugins reload personal-assistant-bridge --wait')
        elif not hooks_allowed(settings):
            add('✗', 'OpenClaw skips the bridge plugin\'s review hooks, so checks never finish',
                'openclaw config set plugins.entries.personal-assistant-bridge.hooks.allowConversationAccess true --strict-json'
                ' && openclaw plugins reload personal-assistant-bridge --wait')
        else:
            add('✓', 'OpenClaw bridge plugin loaded')
        if service.model_runtime(openclaw, run, tries=1) is False:
            add('✗', 'the OpenClaw Gateway cannot run models (its model runtime is not loaded): chats, checks and to-dos fail until it restarts',
                service.gateway_restart_hint(gateway_units()))
    # Telegram (optional: without it cards reach you through the dashboard app)
    owners = telegram_owners(config)
    owner, ours = str(config.get('telegram_owner') or ''), importlib.import_module('machine.telegram_cache').own_bot(config)
    if not owner:
        add('✓', 'Telegram off: to-dos reach you through the dashboard app (add it to your home screen and turn on notifications)')
    elif openclaw_off.on(config) and not openclaw_off.unused(config) or ours:  # not OpenClaw's to approve
        add(*importlib.import_module('machine.delivery.telegram_bot').doctor(config))
    elif not owners:
        add('!', 'could not confirm your Telegram ID in OpenClaw', 'message your bot; if it asks for pairing: openclaw pairing approve telegram <code>')
    elif owner in owners: add('✓', f'Telegram {owner} is approved in OpenClaw')
    else:
        add('✗', f'telegram_owner {owner} is not an approved Telegram sender in OpenClaw (found {", ".join(owners)})',
            'set telegram_owner in config.json to your own ID, or approve it: openclaw pairing list telegram')
    bots = telegram_accounts(openclaw_settings()) if owner and not ours and not openclaw_off.on(config) else []
    configured = str(config.get('telegram_account') or 'default')
    if bots and configured not in bots:
        add('✗', f'telegram_account {configured} is not a Telegram account in OpenClaw (there: {", ".join(bots)})',
            f'set "telegram_account": "{telegram_account(owner)}" in config.json, then {service.hint("restart")}')
    elif bots and owner and telegram_account(owner) != configured and len(bots) > 1:
        add('!', f'you are approved on the Telegram account {telegram_account(owner)}, but to-dos go out through {configured}',
            f'set "telegram_account": "{telegram_account(owner)}" in config.json, then {service.hint("restart")}')
    # Credentials (a source's own missing credential is reported with that source below)
    for name, path in sorted(config.get('credentials', {}).items()):
        path = Path(path).expanduser()
        if not path.exists() and name in ('api-token', 'owner-token'):
            add('✗', f'credential {name} missing', './install.sh')
        elif path.exists() and path.stat().st_mode & 0o077:
            add('!', f'credential {name} is readable by others', f'chmod 600 {path}')
    # Message contents encrypted in the database: the key must survive with it
    if config.get('database'):
        db_path = Path(config['database']).expanduser()
        found = message_seal.problems(db_path)
        for name, text, fix in found:
            add('✗' if name == 'message-key-missing' else '!', text, fix)
        sealed, _ = message_seal.state(db_path)
        if sealed and not found and message_seal.in_keyring(db_path):
            add('✓', 'messages encrypted; the key is in your keyring (back to a file: assistant message-key to-file)')
        elif sealed and not found and message_seal.held_elsewhere(db_path):
            add('✓', 'messages encrypted; the key is kept off this disk by your hosting')
        elif sealed and not found:
            add('✓', f'messages encrypted; keep {message_seal.key_path(db_path)} in your backups with the database')
        elif sealed is False and not message_seal.wanted(config):
            add('!', 'messages are stored unencrypted ("message_protection": false in config.json)',
                f'remove that line, then {service.hint("restart")}')
        elif sealed is False:
            add('!', 'messages are not encrypted yet: that happens at the next start with nothing running', service.hint('restart'))
    # Sources
    db = database(config)
    checkpoints, counts, last_review = {}, {}, None
    if db:
        with closing(db):
            try:
                checkpoints = {r['account_id']: dict(r) for r in db.execute('SELECT * FROM checkpoints')}
                counts = dict(db.execute('SELECT account_id, count(*) FROM events WHERE deleted=0 GROUP BY account_id').fetchall())
                last_review = db.execute("SELECT max(started_at) FROM analyses").fetchone()[0]
            except sqlite3.Error:
                pass
    for account in config.get('accounts', []):
        name, title = connect_name(account, config), f'{account["id"]} ({label(account.get("service", "gmail"))})'
        reason = missing(config, account)
        point = checkpoints.get(account['id']) or {}
        if account.get('service') == 'gateway' and shutil.which('systemctl') and account.get('unit') not in gateway_units():
            add('✗', f'{title}: no systemd unit {account.get("unit")} here, so there is no Gateway log to read',
                f'assistant connect gateway (finds the unit), or remove {account["id"]} from config.json')
        elif reason:
            add('✗', f'{title}: not set up ({reason})', f'assistant connect {name}')
        elif not point.get('last_success') and point.get('error'):
            add('✗', f'{title}: {point["error"]}' + (f': {hint(point["error"], account)}' if hint(point['error'], account) else ''), f'assistant connect {name}')
        elif not point.get('last_success'):
            add('!', f'{title}: no sync yet', 'give it a few minutes after a restart; then assistant sources')
        elif point['last_success'] < (timeutil.clock() - dt.timedelta(days=2)).isoformat():
            add('✗' if point.get('error') else '!', f'{title}: last sync {ago(point["last_success"])}'
                + (f'; now failing with {point["error"]}' + (f': {hint(point["error"], account)}' if hint(point['error'], account) else '') if point.get('error') else ''),
                f'assistant connect {name}' if point.get('error') else 'assistant sources; ' + service.hint('logs'))
        elif point.get('error') and str(point.get('error_at') or '') >= str(point['last_success']):
            add('!', f'{title}: synced {ago(point["last_success"])}; the last try failed with {point["error"]}'
                + (f' ({hint(point["error"], account)})' if hint(point['error'], account) else ''), '' if hint(point['error'], account) else f'assistant connect {name}')
        else:
            add('✓', f'{title}: synced {ago(point["last_success"])}, {counts.get(account["id"], 0)} signals')
    if not config.get('accounts'):
        add('✗', 'no sources configured', 'assistant connect gmail (or any of: ' + ', '.join(sources()) + ')')
    results += importlib.import_module('machine.system_logs').doctor(config)  # the computer's own logs, read only
    # Reviews and delivery
    on = config.get('delivery_enabled') and (config.get('review_worker') or {}).get('enabled')
    if not on:
        add('!', 'checks and to-dos in Telegram are off', 'try one: assistant preview; turn them on: ./install.sh --activate')
    elif not last_review or last_review < (timeutil.clock() - dt.timedelta(days=2)).isoformat():
        add('!', 'no check in the last 2 days' if last_review else 'no check yet', 'assistant reviews; ' + openclaw_off.logs(config))
    else:
        add('✓', f'checks on, last one {ago(last_review)}')
    results += importlib.import_module('machine.run_counts').doctor(config)
    # Dashboard and USER.md
    found = importlib.import_module('machine.upkeep.serve_heal').status()
    if served := dashboard_url(config, found):
        add('✓', f'dashboard {served}')
    else:
        add('!', f'dashboard not reachable at {config.get("dashboard_host") or "your dashboard_host"} nor in tailscale serve', ' '.join(serve_command(config)) + ' (or a custom domain: deploy/Caddyfile)')
    if not importlib.import_module('machine.sources.gateway').hosted(config):  # your own Caddy, where Serve doesn't answer
        for line in importlib.import_module('machine.web.serving').own_proxy_checks(config, found, data_dir(config)):
            add(*line)
        results += importlib.import_module('machine.web.local_caller').doctor(config, found)
    if put_back := importlib.import_module('machine.upkeep.serve_heal').missing(config, found):
        add('!', "the dashboard's tailnet address on :8443 (the phone app) is missing from tailscale serve; the service puts it back by itself", '; '.join(' '.join(c) for c in put_back))
    path = user_md_path(workspace)
    known = path.exists() and not user_md_is_template(path)
    if known and not says_how_you_write(path):
        add('!', f'{path} does not say how you write yet', 'assistant profile (drafts it from your own messages; you see it first)')
    else:
        add('✓' if known else '!', f'{path} ' + ('exists' if known else
            ('is still the OpenClaw template' if path.exists() else 'missing') + ': the agent does not know who you are'),
            '' if known else 'rerun ./install.sh for a starter one, or write it yourself')
    return results


def print_doctor(results, ui):
    for mark, text, fix in results:
        ui.say(f'  {mark} {text}')
        if fix and mark != '✓':
            ui.say(f'      fix: {fix}')
    broken, warn = sum(m == '✗' for m, *_ in results), sum(m == '!' for m, *_ in results)
    ui.say('\n' + ('All good.' if not broken and not warn else
                   ', '.join(x for x in (f'{broken} to fix' if broken else '', f'{warn} worth a look' if warn else '') if x) + '.'))
    return 1 if broken else 0
