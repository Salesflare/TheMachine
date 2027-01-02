"""The dashboard's status (App.action 'status'): the store's snapshot with where this install is managed, its account,
workers, health and what the page needs to draw itself; the agent's compact view of it, sign-in help for a signed-out
source, and what only the owner can fix (needs_you). Moved out of assistant.py as is. A mixin of assistant.App
(APP_MIXINS)."""
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import threading
import time
import urllib.parse

from machine import abilities, openclaw_off
from machine.agents import jobs as agent_jobs
from machine.fleet import core as fleet
from machine.graph import core as graph
import i18n
from machine import bot, busy_threads, feature_flags, stickers
from machine.app import ai_signin, inbox, silent_stops, source_stopped, try_next
from machine.app.setup_card import phone_app_nudge, setup_card
from machine.browser import browser_link
from machine.cards import snooze_choices, snooze_due
from machine.store.history import CONNECTOR_HISTORY
from machine.people import person_birthday
from machine.store import reply_waits
from machine.chat import chat_draft
from machine.config import LOG, WORKSPACE
from machine.delivery.push import reminder_channels, reviews_start_by_themselves
from machine import action_basis, names as display_names
from machine import claude_signin, stamps
from machine.credentials import health as credentials_health, own_chatgpt
from machine.app import review_status
from machine.store.views import STATUS_NARROW, STATUS_QUIET, SYNC_TABLES, status_tables
from machine.timing import aside, answering, phase, view_is
from machine.sources.connectors import (calendar_reads_only, connector_says, docs_files_offered, docs_offered, docs_provider, docs_unset, docs_write_offered,
                                        reconnect_help, SIGNIN_ONLY)
from machine.text import clamp
from machine import message_seal
import model_check
from machine import notify
from machine.sources import gog_docs
from machine.learning import private_apart
from models import claude_plan_route, main_model, model_ready
from machine.sources.reading import gog_signin_command, NOT_INSTALLED, NOT_SET_UP
from timeutil import clock, now
from machine import todo_states


def agent_work_status(job):
    """A card's latest Claude Code or Codex job in the compact status: what it did (or is doing) and when."""
    if not isinstance(job, dict):
        return {}
    work = {'tool': job.get('name') or job.get('tool'), 'status': job.get('status'),
            'at': job.get('finished_at') or job.get('started_at') or job.get('created_at')}
    if str(job.get('summary') or '').strip():
        work['result'] = agent_jobs.gist(job['summary'], 500)
    if job.get('status') in ('running', 'waiting') and str(job.get('progress') or '').strip():
        work['progress'] = agent_jobs.gist(job['progress'], 200)
    if job.get('error'):
        work['error'] = clamp(job['error'], 200)
    return {'agent_work': work}


CLOSED = todo_states.CLOSED
QUALITY_FIRST = threading.Lock()  # one counts the first quality figures, the others wait for them
STATUS_RECENT = 180  # seconds a kept status may be a page's first read (StatusApp.status_recent)
# A build that takes this much CPU (seconds) rests before the polls start the next: at most a tenth of a core goes to it.
# While a Machine reads mail, something changes all the time, and each poll of an open dashboard started a new one. A
# changed to-do doesn't wait: its notification opens it.
STATUS_HEAVY, STATUS_REST = 0.5, 9
# seconds a poll after the owner acted on a to-do waits for the new list; then it takes the kept one with what changed in it
STATUS_WAIT = 1.0


def todo_counter(mark):
    """The to-dos' change counter in a status_mark; without counters, its count of all commits."""
    counted = mark[0][-1]
    return dict(counted[1]).get('suggestions') if isinstance(counted, tuple) else counted


def compact_card(s):
    """One to-do in the agent's status. An open one with its first 400 characters; a done or dismissed one only as
    much as tells it is the same matter (title, dedupe_key, when it closed): its body was most of a review's status
    (about 20k tokens a read, 2026-11-08) and pushed the open to-dos past OpenClaw's tool-result cut."""
    if s.get('status') in CLOSED:
        return {**{k: s[k] for k in ('id', 'status', 'title', 'dedupe_key', 'closed_at') if s.get(k)}, **agent_work_status(s.get('agent_job'))}
    return {**{k: s[k] for k in ('id', 'status', 'title', 'dedupe_key', 'created_at', 'deliver_after', 'snoozed_until', 'latest_feedback', 'preparation_status', 'handled_hint', 'done_when') if s.get(k)},
            'body': clamp(s.get('body') or '', 400), **agent_work_status(s.get('agent_job'))}


def checkpoint_state(connector):
    """A connection's sync state as its card row carries it (the checkpoint's JSON), {} when it has none."""
    try:
        state = json.loads(connector.get('state') or '{}')
    except (TypeError, ValueError):
        return {}
    return state if isinstance(state, dict) else {}


def compact_status(result, apart=()):
    """The agent's view of status, well under OpenClaw's tool-result cut: the open to-dos first, then the done ones in
    short. The CLI and dashboard read the full version."""
    keep = ('id', 'service', 'boundary', 'display_name', 'error', 'last_success', 'retry_at', 'failures_24h',
            'signals_24h', 'pending', 'total', 'deferred_threads', 'last_failure')
    quiet = lambda s: {**s, 'latest_feedback': None} if s['id'] in apart else s  # its notes tell something private
    cards = [quiet(s) for s in result['suggestions'] if s.get('status') not in CLOSED] + [s for s in result['suggestions'] if s.get('status') in CLOSED]
    return {
        'review_health': result['review_health'],
        'suggestion_counts': result['suggestion_counts'],
        'connectors': [{k: clamp(c[k], 200) for k in keep if c.get(k) not in (None, '', 0, [], {})} for c in result['connectors']],
        'suggestions': [compact_card(s) for s in cards],
        'decisions': [{k: clamp(d[k], 300) for k in ('id', 'suggestion_id', 'choice', 'source', 'feedback', 'created_at') if d.get(k) and not (k == 'feedback' and d['suggestion_id'] in apart)} for d in result['decisions'][:30]],
        'recent_reviews': [{'started_at': a['started_at'], 'status': a['status'], 'checked': a.get('checked_count'),
                            'claimed': len(json.loads(a['items'] or '[]')), 'summary': clamp(a.get('summary') or a.get('last_error') or '', 300)}
                           for a in result['analyses'][:8]],
        'note': 'Compact view. Read signals with events; open suggestions show their first 400 characters, done ones their title. '
                'status with suggestion_id gives one suggestion in full.'}


# What let a send through, in plain words (action_jobs.basis, action_basis.py)
SEND_OK = {'todo': 'the owner tapped Send in the dashboard', 'telegram': 'the owner tapped Send in Telegram', 'voice': 'the owner said yes by voice', 'card': "the owner pressed Send on The Machine's card in their AI's chat",
           'ai_approval': 'a connected AI reported approval in chat',
           'chat': 'the owner asked for it in words', 'doit': 'the owner tapped Do it', 'follow_up': "the owner's follow-up settings"}
SENDS_NOTE = ("sends is The Machine's own outbox for this to-do's messages, newest first, and settles whether one went out: "
              "a mailbox search that doesn't show the copy never makes a sent one unconfirmed.")


def card_sends(db, suggestion_id):
    """A to-do's messages from the outbox (action_jobs), newest first: to whom, whether and when each went, what allowed
    it and its text. Without it a run asked "did it go out?" could only search the mailbox, and called a send it had
    made itself unconfirmed. Reads only."""
    sends = []
    for r in db.execute('SELECT payload,status,created_at,updated_at,error,basis FROM action_jobs WHERE suggestion_id=? ORDER BY created_at DESC LIMIT 20', (suggestion_id,)):
        try:
            draft = chat_draft(json.loads(r['payload']))
        except ValueError:
            continue
        if not draft:
            continue
        sends.append({k: v for k, v in {
            'kind': draft['kind'], 'to': draft['to'], 'subject': draft['subject'], 'status': r['status'], 'approved_at': r['created_at'],
            'approved': SEND_OK.get((action_basis.read(r['basis']) or {}).get('kind')),
            'sent_at': r['updated_at'] if r['status'] == 'sent' else None, 'error': clamp(r['error'] or '', 200),
            'text': clamp(draft['body'], 400)}.items() if v})
    return sends[:8]


def card_status(result, suggestion_id, sends=()):
    """status with suggestion_id: that one to-do (its body in full), the owner's decisions on it and its messages in the
    outbox, for a to-do's own run (a preparation, Do it, its chat), which read the whole status (about 20k tokens) to
    find one card."""
    card = next((s for s in result['suggestions'] if s.get('id') == suggestion_id), None)
    if card is None:
        return {'suggestion': None, 'note': 'No such suggestion.'}
    keep = ('id', 'status', 'title', 'dedupe_key', 'created_at', 'closed_at', 'deliver_after', 'snoozed_until', 'latest_feedback',
            'preparation_status', 'handled_hint')
    return {'suggestion': {**{k: card[k] for k in keep if card.get(k)}, 'body': card.get('body') or '', **agent_work_status(card.get('agent_job'))},
            'decisions': [{k: clamp(d[k], 300) for k in ('id', 'suggestion_id', 'choice', 'source', 'feedback', 'created_at') if d.get(k)}
                          for d in result['decisions'] if d.get('suggestion_id') == suggestion_id][:30],
            **({'sends': list(sends), 'sends_note': SENDS_NOTE} if sends else {})}


def sign_in_help(service, error, manage):
    """For a source read through the shared browser that is signed out: where to sign in again (the hosted page that
    opens this server's browser on that site) or, without one, what to do in plain words."""
    if not (error or '').endswith('_signed_out'):
        return {}
    import onboarding
    try:
        setup = onboarding.setup_of(service)
    except Exception:
        return {}
    site = setup.get('browser')
    hint = next((text for prefix, text in (setup.get('hints') or {}).items() if error.startswith(prefix)), '')
    return {'signed_out': True, 'sign_in_hint': hint,
            'sign_in_url': urllib.parse.urljoin(manage, '/open?' + urllib.parse.urlencode({'to': 'browser', 'site': site}))
            if manage and site else None}


def claude_signin_item(config, manage, clock=time.time):
    """Needs you's line for the Claude sign-in the main model runs on (machine/claude_signin.py): signed out, or ending
    within three days, with the one step that signs in again. None off the Claude CLI route, or while it reads fine."""
    if not claude_plan_route(config):
        return None
    found = claude_signin.read(config, wait=False)  # the poll never waits on `claude auth status`
    left = claude_signin.days_left(found, clock())
    if found and not found['signed_in']:
        text = 'Claude is signed out, so nothing new gets checked or prepared.'
    elif left is not None:
        text = ('Your Claude sign-in ends today.', 'Your Claude sign-in ends tomorrow.')[left] if left < 2 else 'Your Claude sign-in ends in 2 days.'
    else:
        return None
    # signed out, nothing works: it stays through a new owner's hello too (`stay`, renderNeedsYou), like a signed-out connection
    return {'id': 'claude-signed-out' if not found['signed_in'] else 'claude-signin-ends', 'text': text,
            'url': ai_signin.ai_step(manage) if manage else None, 'action': 'Sign in again' if manage else 'Run: claude auth login',
            **({'sheet': 'claude'} if manage else {}),
            **({'stay': True} if not found['signed_in'] else {})}


LIST_SLOW = 3.0  # a list that took this many seconds to build leaves a line that says on what
SERVICE_EVERY = 30  # seconds between reads of the sign-in service's status for the dashboard
_service = {'at': 0.0, 'view': None, 'recorded': {}}


def sign_in_service(config, store=None, clock=time.time):
    """The sign-in service (machine/credentials/health.py) for Settings and Needs you, read at most every
    SERVICE_EVERY seconds; None with its flag off. With a store, a change into 'down' or 'failing' is counted once in
    that store's error reports (machine/error_feed.py, a fixed code: never a value), so the team hears of it. The state last
    counted is kept per store, apart from the cache: a read without a store (Needs you) never hides a change."""
    if clock() - _service['at'] >= SERVICE_EVERY:
        try:
            view = credentials_health.report(config)
        except Exception as error:  # noqa: BLE001 - the dashboard shows without it
            LOG.error('sign-in service status error=%s', type(error).__name__)
            view = None
        _service.update(at=clock(), view=view)
    view = _service['view']
    if store is not None:
        state = view and view['state']
        if state in ('down', 'failing') and state != _service['recorded'].get(id(store)):
            store.record_error('service', 'SignInService', f'sign-in service {state}', 'machine/app/status.py',
                               'sign_in_service')
        _service['recorded'][id(store)] = state
    return view


def chatgpt_signin_item(config, manage):
    """Needs you's line when the sign-in service says OpenAI ended the ChatGPT sign-in (only with the service on)."""
    view = sign_in_service(config)
    if not view or view['state'] != 'signed_out':
        return None
    return oauth_signin_item('chatgpt', manage, config)


def oauth_signin_item(provider, manage, config=None):
    if provider == 'chatgpt' and config and own_chatgpt.asks(config):  # The Machine's own sign-in, in Settings
        return {'id': 'chatgpt-signed-out', 'text': ai_signin.signout_text(provider)[1], 'url': '#settings/model', 'action': 'Sign in again', 'sheet': 'own', 'stay': True}
    here = not manage and openclaw_off.on(config)  # chosen and signed in to in Settings, Model
    return {'id': f'{provider}-signed-out', 'text': ai_signin.signout_text(provider)[1],
            'url': ai_signin.ai_step(manage) if manage else '#settings/model' if here else None, 'action': 'Sign in again' if manage or here else 'Run: openclaw models auth login',
            **({'sheet': provider if provider in ai_signin.SHEETS else 'pick'} if manage else {}), 'stay': True}


def ai_name(config, model):
    """The AI that is to do the work here, as its owner knows it."""
    from machine.engine import own_ai  # here only: most Machines never need it
    provider = model.partition('/')[0]
    if provider in ('openai', 'openai-codex'):
        provider = 'openai' if own_ai.uses(config) == 'openai' else 'chatgpt'
    return own_ai.NAMES.get({'claude-cli': 'claude'}.get(provider, provider)) or i18n.t('Your AI')


def needs_you(config, checked=None):
    """What only the owner can fix, for the top of the dashboard: sources that are not fully set up, and notes that a
    hosting layer leaves in `needs_you_file` (a JSON list of {id, text, url}). Connections whose sign-in fails are added
    by the dashboard itself, from their sync errors."""
    import onboarding
    manage = str(config.get('manage_url') or '')
    manage = manage if manage.startswith('https://') else ''
    items = []
    for account in config.get('accounts', []):
        try:
            why = onboarding.missing(config, account)
            name = display_names.account_name(account, config.get('accounts', []), onboarding.label(account.get('service', 'gmail')))
        except Exception:
            continue
        if why:
            items.append({'id': 'setup-' + account['id'], 'text': f'{name} is not fully set up yet ({why}).',
                          'url': '#connections=add' if manage else None, 'action': 'Finish it' if manage else 'Run: assistant connect'})
    # The main model can't run (no sign-in or key for its provider): nothing gets reviewed, the first look neither
    model = main_model(config)
    provider = model_check.oauth_signed_out(config, checked, model)
    choose = openclaw_off.chooses_ai(config) or not manage and openclaw_off.on(config)  # in Settings (machine/app/own_ai.py), else on the host's setup page
    if openclaw_off.ours(config) and not model:
        items.append({'id': 'no-ai', 'text': 'Choose your AI. Nothing gets checked until your Machine has one.', 'url': ai_signin.ai_step(manage) if manage else '#settings/model', 'action': 'Choose', **({'sheet': 'pick'} if manage else {}), 'stay': True})
    if config.get(openclaw_off.AI):  # its AI was taken over from OpenClaw, whose folder still holds the notes and skills
        from machine.engine import own_move
        if own_move.lost(config):  # the command says what exactly
            items.append({'id': 'openclaw-folder', 'text': 'OpenClaw’s folder is missing or not complete. Your Machine still needs the notes, skills and tool rules in it.', 'url': None, 'action': 'Run: assistant openclaw status', 'stay': True})
    signed_out = oauth_signin_item(provider, manage, config) if provider else chatgpt_signin_item(config, manage)
    if not signed_out and model and model_ready(config, wait=False) is False:  # never waits on `openclaw models status`
        items.append({'id': 'model-signed-out', 'text': f'{ai_name(config, model)} isn’t connected. Nothing gets checked until you connect it or choose another AI.', 'url': ai_signin.ai_step(manage) if manage else '#settings/model' if choose else None,
                      'action': 'Fix it' if manage or choose else 'Run: openclaw models auth login', **({'sheet': 'pick'} if manage else {}), 'stay': True})
    for item in (claude_signin_item(config, manage), signed_out):
        if item:
            items.append(item)
    # The message key (machine/message_seal.py): without it, the messages can't be read after a restart
    try:
        for key, text, fix in message_seal.problems(config['database']) if config.get('database') else []:
            items.append({'id': key, 'text': text, 'url': None, 'action': 'Run: ' + (fix if fix.startswith('chmod') else 'assistant doctor')})
    except OSError:
        pass
    # Your own Caddy still lets you in without its key (handler.py caddy_peer): it works, the key makes it airtight
    from machine.web import serving
    if time.time() - serving.older_caddy['at'] < 7 * 86400 and not serving.proxy_key(config):
        items.append({'id': 'caddy-proxy-key', 'text': 'Your own Caddy reaches the dashboard without its key. It still '
                      'works; add the key so only your Caddy can vouch for you.', 'url': None, 'action': 'Run: assistant doctor'})
    # USER.md past what reviews and Do it runs read: one line, so the owner shortens it instead of losing its end unseen
    import onboarding
    size = onboarding.user_md_too_long(config.get('openclaw_workspace') or WORKSPACE)
    if size:
        items.append({'id': 'user-md-long', 'text': f'Your USER.md is {size:,} characters. Checks and Do it read the first '
                      f'{onboarding.USER_MD_CONTEXT_LIMIT:,}, so the end is left out.', 'url': None, 'action': None})
    # `needs_you_file`: optional JSON list of notes from a hosting layer (a hosted machine), shown as they are.
    path = config.get('needs_you_file')
    if path:
        try:
            notes = json.loads(Path(path).expanduser().read_text())
        except (OSError, ValueError):
            notes = []
        for note in notes if isinstance(notes, list) else []:
            if isinstance(note, dict) and isinstance(note.get('text'), str) and note['text'].strip():
                url = str(note.get('url') or '')
                items.append({'id': str(note.get('id') or len(items))[:80], 'text': note['text'][:500],
                              'url': url if url.startswith('https://') else None, 'action': str(note.get('action') or 'Open')[:40]})
    return items


class StatusApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'status': 'status_action'}

    def heartbeat_health(self, health):
        """Read only the existing heartbeat's runtime facts, never conversation
        content or scheduler configuration. Missing evidence stays unknown."""
        try:
            with sqlite3.connect('file:' + str(Path.home() / '.openclaw/state/openclaw.sqlite') + '?mode=ro', uri=True, timeout=1) as db:
                # `heartbeat_job_id`: the OpenClaw cron job id of the main heartbeat (optional).
                row = db.execute('SELECT state_json FROM cron_jobs WHERE job_id=?', (self.config.get('heartbeat_job_id', ''),)).fetchone()
                if row:
                    scheduler = json.loads(row[0])
                    reason = scheduler.get('lastError', '')
                    health['heartbeat'] = {k: scheduler.get(k) for k in ['lastRunAtMs', 'nextRunAtMs', 'lastRunStatus', 'consecutiveSkipped']}
                    health['heartbeat']['reason'] = 'busy' if reason in ['heartbeat skipped: cron-in-progress','heartbeat skipped: requests-in-flight','heartbeat skipped: active-run','heartbeat skipped: plugin-operation-in-progress','heartbeat skipped: runtime-draining'] else 'failed' if scheduler.get('lastRunStatus')=='error' else None
        except (sqlite3.Error, OSError, ValueError):
            pass

    def status_action(self, name, args, owner_dashboard=False):
        if not args.get('full'):  # an agent: only what compact_status reads, so it stays fast on a busy Machine
            one = str(args.get('suggestion_id') or '').strip() or None
            if one is None and review_status.is_review(args):  # a signal review: light, and read once (review_status.py)
                return review_status.read_once(self.run_reads, str(args['_review_session']), review_status.light(self.agent_status()),
                                               again=args.get('again') is True)
            return self.agent_status(one)
        # done: how many done to-dos (the dashboard: its Done list's first page, it loads the rest itself); else the last 100
        done = args.get('done')
        done = max(0, min(int(done), 100)) if isinstance(done, int) else None
        early = args.get('recent')
        with phase('status_cache'):
            recent = self.status_recent(done, early=early) if early or answering() else None
            recent = recent or early and self.status_older(done)
            built = recent[0] if recent else answering() and self.status_after_press(done)
            if not built:
                if answering():
                    view_is(self.status_waits(done, early))
                built = self.status_kept(done)
        with phase('status_live'):
            result = self.status_fresh(built, str(args.get('agent') or ''))
        if recent and early:
            result['_kept'] = recent[1]
        return result

    def status_config(self):
        """A fingerprint of the config, part of what keeps a built status (status_mark)."""
        return hashlib.blake2b(json.dumps(self.config, sort_keys=True, default=str).encode(), digest_size=16).digest()

    def status_recent(self, done, *, early=True):
        """(kept status, age in seconds) for a warm poll. A separate pass checks the database and rebuilds if needed.
        The builder publishes a whole entry at once: a poll need not take its condition or read the SQLite watch,
        which could put several polls behind one slow read. A changed config or owner action needs a fresh check,
        except for the page's explicit X-Status-Kept first paint."""
        last = (self.__dict__.get('_status_kept') or {}).get('each', {}).get(done)
        if not last:
            return None
        age = time.monotonic() - last['started']
        if not 0 <= age < STATUS_RECENT:
            return None
        if not early and (last['checked'] <= self.__dict__.get('_status_written', float('-inf')) or
                          last['mark'][0][2] != self.status_config()):
            return None
        aside(lambda: self.status_kept(done, side=True), 'status')
        return last['result'], int(age)

    def status_after_press(self, done):
        """A poll after the owner did something to a to-do: the new list when it is built within STATUS_WAIT, else the
        kept one with the to-dos that changed since made again (status_patched), while the build goes on for the next
        poll. With a lot of data on a busy computer each such poll, of every open page, waited for a whole build begun
        after the press, up to 50 s. None: nothing kept from a moment ago, a changed config, an action that isn't about
        one to-do: they wait for the build (status_kept), as what they changed is not in the to-dos."""
        kept = self.__dict__.get('_status_kept')
        last, whole = (kept or {}).get('each', {}).get(done), self.__dict__.get('_status_whole', float('-inf'))
        if not last or time.monotonic() - last['started'] >= STATUS_RECENT or last['checked'] <= whole \
                or last['mark'][0][2] != self.status_config():
            return None
        written = self._status_written
        aside(lambda: self.status_kept(done, side=True), 'status')
        with phase('status_wait'), kept['news']:  # its own condition: kept['lock'] is held while the database is read
            kept['news'].wait_for(lambda: (kept['each'].get(done) or last)['checked'] > written, STATUS_WAIT)
        last = kept['each'].get(done)
        if not last:  # two other lengths were asked meanwhile
            return None
        if last['checked'] > written:
            return last['result']
        return self.status_patch(kept, last)

    def status_patch(self, kept, last):
        """status_patched, made once for every page that asks after the same press or at the same time."""
        with phase('status_patch'), kept['patch_lock']:
            made = kept.get('patched')
            if not made or made[0] is not last or made[1] <= self.__dict__.get('_status_written', float('-inf')) or time.monotonic() - made[1] >= STATUS_WAIT * 2:
                made = kept['patched'] = (last, time.monotonic(), self.status_patched(last))
            return made[2]

    def status_older(self, done):
        """A page's first read after a while without one (nothing kept from the last STATUS_RECENT): (the kept status with
        its to-dos and connections as they are now, its age). The page shows it as a copy and asks again at once; that ask
        waits for the whole status, 5 to 22 s on a busy computer, and starts its build, which would slow this answer down.
        None: nothing kept, another config, an action since that isn't about one to-do."""
        kept = self.__dict__.get('_status_kept') or {}
        last = kept.get('each', {}).get(done)
        if not last or last['checked'] <= self.__dict__.get('_status_whole', float('-inf')) or last['mark'][0][2] != self.status_config():
            return None
        return {**self.status_patch(kept, last), 'connectors': self.status_connectors()}, int(time.monotonic() - last['started'])

    def status_waits(self, done, early):
        """Why this ask waits for a whole build, for the slow-request line (timing.view_is): a fixed word, nothing of the owner's."""
        last = (self.__dict__.get('_status_kept') or {}).get('each', {}).get(done)
        why = ('none' if not last else 'action' if last['checked'] <= self.__dict__.get('_status_whole', float('-inf')) else
               'config' if last['mark'][0][2] != self.status_config() else 'old')
        return ('first_' if early else 'poll_') + why

    def status_patched(self, last):
        """The kept status with the to-dos made again that changed since its build began: the ones the owner acted on, and
        every one that is new, closed or otherwise than it was. With them the counts that show a press. The rest is as
        it was then."""
        result = last['result']
        touched = {card for card, at in list(self.__dict__.get('_status_cards', {}).items()) if at >= last['started']}
        with self.store.connect() as db:
            touched |= {r[0] for r in db.execute('SELECT DISTINCT suggestion_id FROM decisions WHERE rowid>?', (last['decided'],))}
            touched |= {r[0] for r in db.execute('SELECT suggestion_id FROM preparations WHERE updated_at>=?', (last['at'],))}  # a run that went on
            there = {r[0] for r in db.execute('SELECT id FROM decisions WHERE id IN (SELECT value FROM json_each(?))',
                                              (json.dumps([d['id'] for d in result['decisions']]),))}  # a removed to-do's are gone with it
            cards, gone = self.store.cards_since(db, result['suggestions'], last['open'], touched, last['done'])
            counts = self.store.press_parts(db, newest=last['done'] is not None)
        self.status_cards(cards, more=True)
        made = {c['id']: c for c in cards}
        shown = [made.pop(c['id'], c) for c in result['suggestions'] if c['id'] not in gone]
        if made:  # new on the list: newest first, as Store.snapshot has them
            shown = sorted([*made.values(), *shown], key=lambda c: c['created_at'], reverse=True)
        try:
            counts['done_tally'] = self.store.done_tally()
        except (sqlite3.Error, ValueError, TypeError) as error:
            LOG.warning('done tally error=%s', type(error).__name__)
        return {**result, **counts, 'suggestions': shown, 'decisions': [d for d in result['decisions'] if d['id'] in there]}

    def status_mark(self, done, kept):
        """What the kept status was built from, as (the rest, the connections' cards): the database, the config, and the
        minute (what depends on the time of day, a snoozed to-do coming back). The database by the change counters of
        the tables the status reads (status_counters), so a commit elsewhere (meaning search, a graph run, the
        Network) keeps it; the cards also by SYNC_TABLES, which each sync round writes. Without those counters, by a
        count of the commits seen (SQLite's data_version on a connection of its own, which changes with each commit by
        any other connection, this process's own included), for both. None when the store has no file or can't be read
        that way: then nothing is kept. Called with kept['lock'] held."""
        path = getattr(getattr(self, 'store', None), 'path', None)
        if not path:
            return None
        try:
            if kept.get('watch') is None or kept.get('watch_path') != str(path):
                kept['watch'] = sqlite3.connect(Path(path).resolve().as_uri() + '?mode=ro', uri=True, timeout=1,
                                                check_same_thread=False, isolation_level=None)
                kept['watch_path'], kept['seen'], kept['commits'], kept['schema'] = str(path), None, kept.get('commits', 0) + 1, None
            seen = kept['watch'].execute('PRAGMA data_version').fetchall()[0][0]  # all of it: no read left open
            counted = self.status_counters(kept)
        except sqlite3.Error:
            kept['watch'] = None
            return None
        if seen != kept['seen']:
            kept['seen'], kept['commits'] = seen, kept['commits'] + 1
        config = self.status_config()
        mark = (done, str(path), config, now()[:16], self.status_inputs())
        if counted is None:
            return (*mark, kept['commits']), (*mark, kept['commits'])
        return (*mark, counted[0]), (*mark, counted[0], counted[1])

    def status_counters(self, kept):
        """(the counters of every table the status reads but SYNC_TABLES, and those of SYNC_TABLES), with the schema
        version; None while a table it may read has no counter yet (made on the side, then counted from the next ask).
        Which tables those are is worked out once per schema version."""
        db = kept['watch']
        schema = db.execute('PRAGMA schema_version').fetchall()[0][0]
        if kept.get('schema') != schema:
            tables = status_tables(db)
            made = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name LIKE 'stamp\\_%' ESCAPE '\\'")}
            kept['schema'], kept['tables'] = schema, tables
            kept['unwatched'] = [t for t in tables if not stamps.IDENTIFIER.fullmatch(t)
                                 or any(f'stamp_{t}_{op}' not in made for op in ('insert', 'update', 'delete'))]
            if kept['unwatched']:
                aside(self.watch_status_tables, 'status counters')
                if db.execute('PRAGMA schema_version').fetchall()[0][0] != schema:  # made at once (no request on this thread)
                    return self.status_counters(kept)
        if kept['unwatched']:
            return None
        counters = dict(db.execute('SELECT name,n FROM data_stamps').fetchall())
        if any(t not in counters for t in kept['tables']):
            return None
        # every counter but quiet tables' (another module may count one): graph_who and fleet_view too, which the status reads
        # a STATUS_NARROW table's own counter (made before it was narrowed) is left out: its part's counter is in
        rest = tuple(sorted((k, v) for k, v in counters.items() if k not in STATUS_QUIET and k not in SYNC_TABLES
                            and k not in STATUS_NARROW))
        return (schema, rest), tuple(counters.get(t) for t in SYNC_TABLES)

    def status_inputs(self):
        """What the status reads besides the database, the config and the minute that changes by itself: the to-dos'
        preparations held back in memory (a usage limit, busy slots), a team brief's lines (brief_later), USER.md (the owner's name, also in Learning) and the
        disconnect receipts beside the database (Connections, Disconnected lately). The rest it reads outside the
        database changes with the config, or is kept longer inside it as before (card_views' CARDS, setup_hints_view)."""
        from machine.sources import mail_grants
        holds = getattr(getattr(self, 'store', None), 'preparation_holds', None)
        files = []
        for where in (self.user_md, lambda: mail_grants._receipts_path(self.config)):
            try:
                found = os.stat(where())
                files.append((found.st_mtime_ns, found.st_size))
            except (OSError, ValueError, mail_grants.GrantError):
                files.append(None)
        return json.dumps(holds, sort_keys=True, default=str), tuple(files), getattr(getattr(self, 'fleet', None), 'brief_shown_at', 0)

    def watch_status_tables(self):
        """The change counters of the tables the status reads (stamps.watch): on the side, never on a request's read."""
        with self.store.connect() as db:
            stamps.watch(db, [t for t in status_tables(db) if stamps.IDENTIFIER.fullmatch(t)])
            stamps.watch_activity_opened(db)  # STATUS_NARROW's part: activity_seen's opens of a to-do

    def status_written(self, card=None):
        """The owner's dashboard or app posted an action (api/action, called as it starts and as it ends): a status asked
        after it waits for a build begun after it (status_kept), so what they just did shows. card: the to-do it was
        about, which a poll can have made again by itself (status_after_press); '' for an action that shows in the to-dos
        only and names none (handler TODOS_ONLY): the ones it decided on or added are found by themselves."""
        at = time.monotonic()
        if card == '':
            pass
        elif isinstance(card, str):
            cards = self.__dict__.setdefault('_status_cards', {})
            cards[card] = at
            made = [e['started'] for e in (self.__dict__.get('_status_kept') or {}).get('each', {}).values()]
            for old in [c for c, was in list(cards.items()) if was < min(made, default=at - STATUS_RECENT)]:  # no kept list is that old
                cards.pop(old, None)
        else:
            self.__dict__['_status_whole'] = at
        self.__dict__['_status_written'] = at

    def status_kept(self, done, side=False):
        """The status as built from the database and config (status_built), kept until either changes: the dashboard
        asks on every load, poll and action, and from each open tab, and built each one in full (half a second quiet, up
        to half a minute while the Machine was busy). One build at a time: a request that comes while one runs waits for
        it, and takes it when nothing changed since or when it started after the request came; a change during a build
        makes the next request build again. While a build runs, a request takes the kept one at once when the owner did
        nothing since it began (status_written) and it is under STATUS_RECENT old: on a busy Machine the Network, syncs
        and reviews commit every few seconds, so builds ran back to back and each request waited for the one running
        and then its own (up to 45 s, past the desktop robot's 20 s). Warm web polls take the kept one before entering
        here (status_recent), which has the next one built on the side: after a heavy build, not before it rested
        (STATUS_REST). Shared by threads; handed out as is, so status_fresh copies what it changes.

        One is kept for each length of the Done list, the last two asked (`each`; `last`: the newest). The command line and
        the plugin ask for another length than the dashboard, all day: with one kept, each of theirs took the dashboard's
        away, and its next poll and every request beside it waited for a whole build."""
        kept = self.__dict__.setdefault('_status_kept', {'lock': threading.Condition(), 'news': threading.Condition(), 'patch_lock': threading.Lock(), 'busy': False, 'last': None, 'each': {}})

        def keep(entry):  # with kept['lock'] held; a new dict each time, as status_recent reads it without
            others = [e for d, e in kept['each'].items() if d != entry['done']]
            with kept['news']:
                kept['patched'] = None
                kept['last'], kept['each'] = entry, {e['done']: e for e in (*others[-1:], entry)}
                kept['news'].notify_all()
        came, written, waited = time.monotonic(), self.__dict__.get('_status_written', float('-inf')), False
        with kept['lock']:
            while True:
                with phase('status_mark'):
                    checked = time.monotonic()
                    mark, last = self.status_mark(done, kept), kept['each'].get(done)
                if last and mark is not None:
                    if last['mark'] == mark:
                        if last['checked'] <= written:
                            keep({**last, 'checked': checked})  # this action left the snapshot unchanged
                        return last['result']
                    if last['started'] >= came or side and last['checked'] > written and checked < last['next'] and todo_counter(last['mark']) == todo_counter(mark):
                        return last['result']
                recent = last and last['started'] > max(written, came - STATUS_RECENT)
                if (kept['busy'] or waited) and recent:
                    return last['result']  # the build that runs (or just ran) is for the next ask
                if not kept['busy']:
                    break
                with phase('status_wait'):
                    kept['lock'].wait(30)
                waited = True
            kept['busy'], at, started, cpu = True, now(), time.monotonic(), time.thread_time()
        result = None
        try:
            # only the connections' cards changed (a sync round): the rest as it was, the cards made again
            rest = last['result'] if last and mark is not None and last['mark'][0] == mark[0] else None
            with phase('status_build'), busy_threads.Parts() as parts:
                was_open, decided = (last['open'], last['decided']) if rest else self.store.open_cards()  # before the build reads them (status_patched)
                result = {**rest, 'connectors': self.status_connectors()} if rest else self.status_built(done)
        finally:
            cpu = time.thread_time() - cpu
            with kept['lock']:
                kept['busy'] = False
                if result is not None and mark is not None:
                    keep({'done': done, 'mark': mark, 'at': at, 'started': started, 'checked': started, 'result': result, 'open': was_open, 'decided': decided,
                          'next': time.monotonic() + STATUS_REST * cpu if cpu >= STATUS_HEAVY else 0.0})
                kept['lock'].notify_all()
        if parts.at[0] - parts.first[0] >= LIST_SLOW:
            LOG.info('to-do list built slowly %s', parts.line())
        if not rest:
            self.quality_later()
            self.brief_later()
        return result

    def brief_later(self):
        """A team brief's lines on the to-dos (BriefTodos.brief_shown_again), after the answer like quality_later: a
        status with one read the whole Team Graph and every work mail first, two to four seconds on a big team.
        The first look since the start on a thread of its own: the start's own list isn't a request, so it would wait for
        it with the workers behind it (App.first_list), half a minute when the mail with each company isn't saved yet."""
        group = getattr(self, 'fleet', None)
        if group and not self.__dict__.get('_brief_looked'):
            self._brief_looked = True

            def look():
                try:
                    group.brief_shown_again()
                except Exception as error:  # noqa: BLE001 - the next build looks again
                    LOG.warning('brief lines error=%s', type(error).__name__)
            threading.Thread(target=look, name='brief-lines', daemon=True).start()
        elif group:
            aside(group.brief_shown_again, 'brief lines', once=False)

    def sign_in_service_report(self, db=None, config=None):
        """The sign-in service for the Machine's health (the cloud's agent: owner step, then its ops alerts when it is
        signed out, failing or down): credentials/health.report, codes and times only. None with the flag off."""
        return credentials_health.report(config or self.config)

    def quality_later(self):
        """How it's going's figures (Store.quality_report) for the status: worked out after the answer, which shows the
        ones before; the page's next poll has the new ones (status_fresh). Nobody waits for them, and each to-do pressed
        and each new minute's build waited while two months of to-dos were counted again. Called once a build is handed
        out, so no request waits for the count either. Not `once`: a to-do changed while they are counted is counted after."""
        if '_status_quality' in self.__dict__:  # else the first ask since the start counts them (status_quality)
            aside(self.status_quality_count, 'quality', once=False)

    def status_quality_count(self):
        self.__dict__['_status_quality'] = self.store.quality_report()

    def status_quality(self):
        if '_status_quality' not in self.__dict__:
            with QUALITY_FIRST:  # once: right after a start every open page asks
                if '_status_quality' not in self.__dict__:
                    self.status_quality_count()
        return self.__dict__['_status_quality']

    def status_fresh(self, built, agent=''):
        """The kept status with what changes without the database or config: the workers' and model's state in memory,
        reviews and checks running, the heartbeat, the quality figures, what only the owner can fix (files outside the database) and the
        skills and agents in use. agent: the page's User-Agent (phone_app.settle_open)."""
        result = dict(built)
        result['quality'] = self.status_quality()  # counted after the build (quality_later)
        result['browser_link'] = browser_link(self.config)  # the sign-in dialog's way out to the browser itself
        from machine.sources import phone_app
        result['connectors'] = phone_app.settle_open(result.get('connectors') or [], agent)
        checked = (result.get('review_health') or {}).get('model_check')
        result['needs_you'] = needs_you(self.config, checked) + phone_app.access_off_items(result.get('connectors') or [])
        if result.get('notify'):  # who is connecting their Telegram is kept in memory: Settings' row waits for it
            result['notify'] = {**result['notify'], 'telegram_own': self.telegram_own_view()}
        result['model_usage'] = getattr(self, 'model_usage', None)
        result['model_status'] = self.shown_model_status()
        result['sign_in_service'] = sign_in_service(self.config, self.store)  # Settings, AI: one line (never a value)
        own = self.chatgpt_own_view()
        if own:  # The Machine's own ChatGPT sign-in, only where it is offered
            result['chatgpt_own'] = own
        if choice := self.own_ai_view():  # which AI, only where it is chosen here (openclaw_off.ours)
            result['own_ai'] = choice
        if tools := self.tool_sign_ins_view():  # its own sign-ins to the owner's tools, only without OpenClaw
            result['tool_sign_ins'] = tools
        if test := self.ai_test_view():  # the sign-in just made, tested
            result['ai_test'] = test
        if tried := self.model_trials():  # models none of us checked: what was tested, when and how it went (quiet_trial.view)
            result['model_trials'] = tried
        result['ai_training'] = getattr(self, 'ai_training', None)  # the plan's training switch: todo, done or na (ai_training.py)
        result['chat_model'] = self.chat_model_view()
        if back := self.stepped_back_view():  # work our engine leaves to OpenClaw for now
            result['stepped_back'] = back
        try:  # the limit banner: a usage limit reached, which one and when it resets
            result['model_pause'] = self.model_pause()
            if silent := self.silent_item(result['needs_you'], (result.get('review_health') or {}).get('last_completed'), result['model_pause']):
                result['needs_you'].append(silent)
        except Exception as error:  # noqa: BLE001 - the dashboard shows without it
            LOG.error('model pause error=%s', type(error).__name__); result['model_pause'] = None
        result['review_pause'] = self.review_pause()
        result['included_over'] = self.included_over()  # Included AI used up, their own AI does the work: the banner's line
        try:  # To-dos' line offering a usage limit reset while work is held back
            result['reset_nudge'] = self.reset_nudge()
        except Exception as error:  # noqa: BLE001 - the dashboard shows without it
            LOG.error('reset nudge error=%s', type(error).__name__); result['reset_nudge'] = None
        result['check']= self.check_view()
        result['inbox'] = inbox.on(self.config)  # the Inbox tab, on by default
        result['mail_check'] = self.mail_check_view()  # "Checked 13 messages at 16:11 · no new to-dos" on To-dos
        result['skills'] = self.skills.view() if getattr(self, 'skills', None) else None
        result['review_live'] = self.review_live()
        result['started_at'] = self.started_at()
        result['review_health'] = dict(result['review_health'])
        self.heartbeat_health(result['review_health'])
        if getattr(self, 'agents', None):
            try:
                result['agent_tools'] = self.agents.tools()
            except (sqlite3.Error, ValueError) as error:
                LOG.error('agent tools status error=%s', type(error).__name__)
        self.presses_shown(result)  # a press still waiting for the database shows as pressed (presses.py)
        return result

    def settings_views(self):
        """What only Settings shows, for api/settings when Settings opens: not built for every status."""
        return {'agents_settings': self.agents_view(), 'signatures': self.signature_view(), 'lookups': self.lookups_view(),
                'own_addresses': self.own_addresses_view()}

    def status_manage_url(self):
        # `manage_url`: where this install is set up when that is a web page (a hosted machine); the dashboard links to it.
        manage = str(self.config.get('manage_url') or '')
        return manage if manage.startswith('https://') else None

    def status_connectors(self):
        """The connections' cards as the status shows them: Store.connector_views with how each signs in again and is
        named. Made apart from the rest of the status, as a sync round changes them and little else (status_kept)."""
        with self.store.connect() as db:
            connectors = self.store.connector_views(db, self.config['accounts'])
        manage, by_id = self.status_manage_url(), {a['id']: a for a in self.config['accounts']}
        from machine.work_or_personal import work_labels
        labels = work_labels(self.config)
        from connectors import shop
        paired_url = fleet.device_broker_url(self.config, 'google')
        paired_google = paired_url and (self.config.get('google_broker') or {}).get('url') == paired_url
        connectors = [c for c in connectors if not docs_unset(c) and (c.get('service') != 'shop' or shop.enabled(self.config))]
        for connector in connectors:
            connector.update(sign_in_help(connector.get('service', ''), connector.get('error'), manage))
            account = by_id.get(connector['id'])
            told = checkpoint_state(connector)
            if connector.get('transport') == 'app-feed':  # The Machine app's phones: named by their models
                told = {**told, 'device_names': [p.get('label') for p in connector.get('phones') or ()]}
            try:  # its card's title and subtitle, made the same way for every kind (names.account_card)
                connector.update(display_names.account_card(account, self.config['accounts'], told, labels) if account else {})
                if account and account.get('service') != 'shop':
                    connector.update(display_names.scope_choices(account, self.config['accounts'], labels))
            except Exception as error:  # noqa: BLE001 - a name never costs the status: the card falls back to its own
                LOG.error('card name error=%s', type(error).__name__)
            connector.update(connector_says(account, connector.get('service', 'gmail')))
            connector.update(abilities.view(account) if account else {})
            if account and calendar_reads_only(self.config, account):  # no switch for what it can't do; one that is off can go on again
                connector.pop('acts', None)
                connector['ability_labels'].pop(abilities.ACTIONS, None)
                connector.update(abilities=[abilities.SIGNALS], ability_switches=[] if connector['signals'] else [abilities.SIGNALS])
            if 'browser_prepare' in connector:  # its one switch, with what it does (connect.py saves it)
                connector.update(ability_switches=['browser_prepare'],
                                 ability_labels={'browser_prepare': i18n.t('Use it to prepare to-dos')},
                                 ability_note=i18n.t('After you agree in the extension, matching history goes to the AI preparing your to-dos.'))
            kind = docs_provider(self.config, account)
            connector.update(reconnect_help(account, manage, docs_offered(self.config, kind)))
            if account and account.get('service') in CONNECTOR_HISTORY and not connector.get('error'):  # connections or older messages not read for days
                with self.store.connect() as db:
                    off = silent_stops.reads_off(db, account, clock())
                if off:
                    connector['reads_off'] = silent_stops.reads_off_text(account, off)
            if account and (connector.get('error') or connector.get('reads_off')):  # the sign-in or card a notice about it links to (#reconnect=)
                connector['stop_ref'] = source_stopped.ref(account, connector.get('error') or '')
            if connector.get('error') == 'connector_code':  # an own connector whose code doesn't load: signing in again can't help, so no Reconnect
                connector['code_note'] = i18n.t('This connector’s code needs an update: ask The Machine in chat to fix it.')
            if account and account.get('service') == 'notion' and isinstance(told.get('visible'), int):  # a pasted token sees only what is shared with it
                seen = told['visible']
                connector['share_note'] = (i18n.t('Notion shares no pages with this connection yet.') if not seen
                                           else i18n.t('Notion shares only {} pages with this connection.', seen)) \
                    + ' ' + i18n.t('In Notion, open a page at the top of your sidebar, press ••• and Connections, and add this one. The pages under it come along.')
            if gog_docs.reads_here(account):  # its sign-in is a Gmail account's here: signed in again there
                connector['reconnect_account'] = next((a['id'] for a in self.config['accounts'] if gog_docs.mailbox(a) and a['email'] == account['email']
                                                       and a['client'] == account['client']), None)
                if connector.get('error') and not connector['reconnect_account']:
                    connector['code_note'] = i18n.t('Connect this Gmail account again to read its Google Docs.')
                if (connector.get('error') or '').startswith('docs_api_off'):
                    connector['code_note'] = i18n.t('The Google Drive API is off in this sign-in’s own Google project. Turn it on there, and this starts by itself.')
            if account and account.get('service') == 'ticktick':
                expires = told.get('ticktick_expires_at')
                if not connector.get('error') and isinstance(expires, (int, float)) and 0 < expires - clock().timestamp() <= 7 * 86400:
                    connector['ticktick_reconnect'] = i18n.t('TickTick’s sign-in expires within a week.')
                elif (account.get('ticktick_taken_over') and 'actions' in connector['ability_switches']
                      and not connector['actions'] and not connector.get('error')):
                    connector['ticktick_reconnect'] = i18n.t('This TickTick connection still only reads tasks. Turn on “{}” or reconnect to sync changes back.',
                                                           i18n.t(connector['ability_labels']['actions']))
            if kind == 'microsoft' and not manage and 'connect_name' in connector:
                connector['signin'] = fleet.SIGNIN_OF['docs']  # self-hosted: Connect Microsoft documents signs in through the control plane
            if kind and 'edit' not in (connector.get('docs_writes') or ()) and not account.get('shared') and docs_write_offered(self.config, kind):
                connector['docs_write_signin'] = 'microsoft_docs_write'  # Allow edits: Files.ReadWrite.All, its own consent
            if kind == 'google' and len(connector.get('docs_files') or ()) < 2 and docs_files_offered(self.config, account):
                connector['docs_files_signin'] = 'google_docs_files'  # Allow Sheets and Slides: its own consent, only when pressed
            # (their edits need no consent of their own: drive.file and Give access per file, machine/sending/file_writes.py)
            if connector.get('service') in ('teams', 'ms_todo') and not manage and 'connect_name' in connector:
                connector['signin'] = fleet.SIGNIN_OF[connector['service']]  # Reconnect starts its own Microsoft consent
            if connector.get('service') == 'search_console' and not manage and account and account.get('transport') == 'broker' and 'connect_name' in connector:
                connector['signin'] = 'search_console'  # it came through the control plane: Reconnect does too
            if connector.get('service') in SIGNIN_ONLY and not manage and 'connect_name' in connector:
                connector['signin'] = connector['service']  # self-hosted: Reconnect is Sign in with it, through the control plane
            if manage or connector.get('switch_signin'):
                continue  # a hosted machine: no terminal there, its account page signs in again
            if 'google_signin_expired' in (connector.get('error') or '') and by_id.get(connector['id'], {}).get('transport') != 'broker' and connector['id'] in by_id:
                connector['sign_in_command'] = gog_signin_command(self.config, by_id[connector['id']])
            elif paired_google and account and account.get('transport') == 'broker' and connector.get('service') in ('gmail', 'calendar'):
                connector['signin'] = 'google'
            elif (connector.get('error') or '').endswith((NOT_SET_UP, NOT_INSTALLED)) and connector['id'] in by_id:
                import onboarding
                connector['sign_in_command'] = onboarding.fix_command(self.config, by_id[connector['id']], connector['error'])
            elif 'microsoft_signin_expired' in (connector.get('error') or '') and by_id.get(connector['id'], {}).get('transport') == 'graph':
                import onboarding
                connector['sign_in_command'] = 'assistant connect ' + onboarding.connect_name(by_id[connector['id']], self.config)
        try:  # two cards on one tab never read the same: each says what tells it apart (names.tell_apart)
            display_names.tell_apart(connectors, self.config['accounts'])
        except Exception as error:  # noqa: BLE001 - a name never costs the status
            LOG.error('card names apart error=%s', type(error).__name__)
        return connectors

    def status_built(self, done):
        result = self.store.snapshot(self.config['accounts'], connectors=False, **({'done': done, 'newest': True} if done is not None else {}))
        busy_threads.part('settings')
        result['manage_url'] = self.status_manage_url()
        result['account_url'] = fleet.account_url(self.config)  # the CP Account page, when linked to one (Settings, Account ↗)
        group = getattr(self, 'fleet', None)  # The Machine in Slack's row in Connections (docs/slack-bot.md#adding-it)
        result['slack_bot'] = bot.connection(self.config, group.fleets() if group else {}, result['account_url'])
        result['learning_changes'] = self.learning_changes_shown(result.get('learning_changes') or [])
        from machine.work_or_personal import work_labels
        result['work_labels'] = work_labels(self.config)  # how each company reads on its cards: never a capitalized domain
        for area in result.get('areas') or []:  # the to-do area picker names a company the same way
            named = result['work_labels'].get(area.get('id'), '').partition(' · ')[2]
            if named and area.get('name'):
                area['label'] = area['label'].replace(area['name'], named) if area['label'] != 'Work' else 'Work'
                area['name'] = named
        busy_threads.part('connections')
        result['connectors'] = self.status_connectors()
        busy_threads.part('settings')
        result['reviews_on'] = bool((self.config.get('review_worker') or {}).get('enabled'))  # off until activated
        result['reviews_auto'] = reviews_start_by_themselves(self.config)
        result['hours'] = self.hours()
        result['locale'] = self.locale_view()
        result['reminders'] = reminder_channels(self.store, self.config)  # how a snooze comes back (Telegram, notifications)
        result['todo_channels'] = reminder_channels(self.store, self.config, 'todo')  # where a to-do held for later goes (its deliver_after chip)
        result['notify'] = self.notify_view()
        result['digest_row'] = self.digest_row_view()  # To-dos' Digest row: the last digest sent, or today's; None once opened or set aside
        result['setup_hints'] = self.setup_hints_view()
        result['phone_app_store'] = phone_app_nudge(self.store)
        busy_threads.part('first_look')
        try:  # what the first look read and what came of it, for its ending on the list (first_look_done)
            result['first_look_done'] = self.first_look_shown()
        except (sqlite3.Error, ValueError, TypeError) as error:
            LOG.warning('first look done error=%s', type(error).__name__); result['first_look_done'] = None
        try:  # the setup to-do at the top of To-dos (setup_card)
            result['setup_card'] = setup_card(self.store, self.config)
            # its one suggestion with a reason (setup_nudge.py), which takes the place of that source's setup hint;
            # while the first look's ending with its own next steps is on, only a quiet mailbox's
            nudge = result['setup_card']['nudge'] = self.setup_nudge_view(result['setup_card'], result['first_look_done'])
            result['first_look_done'] = self.setup_nudge_beside(result['setup_card'], result['first_look_done'])
            if nudge:
                result['setup_hints'] = [h for h in result['setup_hints'] if h.get('id') != 'source-' + nudge['id'].rpartition('-')[2]]
        except sqlite3.Error as error:
            LOG.warning('setup card error=%s', type(error).__name__); result['setup_card'] = None
        try:
            with self.store.connect() as db:
                if person_birthday.hat_today(db):
                    result['hat'] = True  # the robot's party hat, all day: a yes, never the date (wear_todos says the same)
        except sqlite3.Error as error:
            LOG.warning('hat error=%s', type(error).__name__)
        if self.config.get('living_pages') is True:
            result['living_pages'] = True
        if self.admin_shows():
            result['admin_page'] = True
        if feature_flags.on(self.config, 'screenshot_todos'):
            result['screenshot_todos'] = True
        if feature_flags.on(self.config, 'android_assistant'):
            result['android_assistant'] = True
        if feature_flags.on(self.config, 'robot_at_work'):
            result['robot_at_work'] = True
            if feature_flags.on(self.config, 'robot_moods'):
                result['robot_moods'] = True
                if feature_flags.on(self.config, 'robot_alive'):
                    result['robot_alive'] = True
                    if feature_flags.on(self.config, 'robot_model'):
                        result['robot_model'] = True
        if feature_flags.on(self.config, stickers.PICK):
            result['chat_sticker_pick'] = [{'id': name, **stickers.shown(name)} for name in stickers.STICKERS]
        owner = self.owner_full_name()
        result['first_name'] = notify.first_name(owner)  # as the digest greets them ('' when none is known)
        result['profile'] = self.profile_lines_view()  # What I've learned, Your profile: USER.md's profile lines (status_mark watches the file)
        try:
            result['goals'] = self.goals_view()  # What I've learned, Goals: None with goals off (machine/routines/goals.py)
        except Exception as error:
            LOG.warning('goals status error=%s', type(error).__name__); result['goals'] = None
        busy_threads.part('top')
        try:  # the hello on a new owner's first views, with who has waited longest on them (Store.greeting)
            result['greeting'] = self.store.greeting(owner)
        except sqlite3.Error as error:
            LOG.warning('greeting error=%s', type(error).__name__); result['greeting'] = None
        try:  # the first-use tips on a new person's first to-dos (Store.first_tips)
            result['first_tips'] = self.store.first_tips()
        except sqlite3.Error as error:
            LOG.warning('first tips error=%s', type(error).__name__); result['first_tips'] = []
        try:  # What's new: one notice for bigger changes since they got started (machine/store/whats_new.py)
            result['whats_new'] = self.store.whats_new(config=self.config)
        except (sqlite3.Error, ValueError, TypeError) as error:
            LOG.warning('whats new error=%s', type(error).__name__); result['whats_new'] = None
        try:  # Try next: one feature to try, at most one every few days (machine/app/try_next.py)
            result['try_next'], result['try_next_on'] = try_next.view(self.store), self.try_next_on()
        except (sqlite3.Error, ValueError, TypeError) as error:
            LOG.warning('try next error=%s', type(error).__name__); result['try_next'], result['try_next_on'] = None, True
        if feature_flags.on(self.config, 'care_hints'):  # Take care of this: says what it does, and where it fits (machine/app/care_hints.py)
            result['care_hints'] = True
            try:
                result['care_hint'] = try_next.care_view(self.store)
            except (sqlite3.Error, ValueError, TypeError) as error:
                LOG.warning('care hint error=%s', type(error).__name__); result['care_hint'] = None
        try:  # Settings, General: archive the email when its last to-do is done (machine/app/archive_on_done.py)
            result['archive_on_done'], result['archive_stays'] = self.archive_when(), self.archive_stays()
        except (sqlite3.Error, ValueError, TypeError) as error:
            LOG.warning('archive on done error=%s', type(error).__name__); result['archive_on_done'] = result['archive_stays'] = None
        try:  # a milestone on done to-dos, celebrated once on To-dos (machine/store/done_milestones.py)
            result['done_milestone'] = self.store.done_milestone((result.get('done_counts') or {}).get('all'))
        except (sqlite3.Error, ValueError, TypeError) as error:
            LOG.warning('done milestone error=%s', type(error).__name__); result['done_milestone'] = None
        if feature_flags.on(self.config, 'reveals'):
            try:  # which Subscriptions to-dos unroll as a receipt when they are opened (machine/store/reveals.py)
                result['reveals'] = self.store.reveals(result.get('suggestions') or [])
            except (sqlite3.Error, ValueError, TypeError, KeyError) as error:
                LOG.warning('reveals error=%s', type(error).__name__)
        try:  # the counters on top of To-dos and today's celebration (machine/store/done_tally.py)
            result['done_tally'] = self.store.done_tally()
        except (sqlite3.Error, ValueError, TypeError) as error:
            LOG.warning('done tally error=%s', type(error).__name__); result['done_tally'] = None
        try:  # the trips ahead, one line each above the to-dos (trip_notes.ahead)
            result['trips'] = self.trip_line_view()
        except (sqlite3.Error, ValueError, TypeError, KeyError) as error:
            LOG.warning('trip line error=%s', type(error).__name__); result['trips'] = []
        busy_threads.part('fleet')
        result['team_learnings'] = self.learnings_view()
        result['rules_waiting'] = self.ai_rules_waiting()  # Learning, How to do things: a connected AI's rule, Approve or Dismiss
        result['security'] = self.security_view()
        if getattr(self, 'fleet', None):
            try:
                result['fleet'] = {**self.fleet.summary(), 'family_invites': self.fleet.family_invite_on()}
                with self.store.connect() as db:
                    result['fleet']['stamp'] = stamps.fleet_view_stamp(db)  # api/fleet changed: the dashboard fetches it again
            except (sqlite3.Error, ValueError) as error:
                LOG.error('fleet status error=%s', type(error).__name__)
        busy_threads.part('cards_after')
        self.status_cards(result.get('suggestions', []))
        if isinstance(result.get('fleet'), dict):
            try:
                result['fleet']['take_line'] = self.handoff_mail.take_line()
            except (sqlite3.Error, ValueError) as error:
                LOG.error('take line error=%s', type(error).__name__)
        busy_threads.part('graph_counts')
        try:  # the sidebar's People, Organizations and Projects counts, kept by the graph's stamp: a page load no longer
            # fetches the whole Graph overview (some 600 KB) for three numbers; the overview comes when Graph opens
            with self.store.connect() as db:
                result['graph_counts'] = graph.counts(db)
        except sqlite3.Error as error:
            LOG.warning('graph counts error=%s', type(error).__name__); result['graph_counts'] = None
        return result

    def status_cards(self, cards, more=False):
        """What the status adds to its to-dos after the store (Store.snapshot, Store.cards_since): when they can be
        snoozed to, their agent's work, the Fleet, their pages. more: a few beside the ones shown (status_patched)."""
        choices = {}  # the same few moments on every Work to-do and every Personal one
        for suggestion in cards:
            work = self.is_work(suggestion.get('account_ids'))
            if work not in choices:
                choices[work] = snooze_choices(work)
            suggestion['snooze_choices'] = choices[work]
            before = suggestion.get('due') and suggestion.get('status') not in todo_states.CLOSED and snooze_due(suggestion['due'], suggestion.get('due_at'), work)
            if before:
                suggestion['snooze_due'] = before
        try:
            with self.store.connect() as db:
                answers = reply_waits.names(db, cards, self.config['accounts'], self.__dict__.setdefault('_reply_names', {}))
            for suggestion in cards:
                if suggestion['id'] in answers:
                    suggestion['snooze_reply'] = True  # its Snooze menu also has When they reply
        except (sqlite3.Error, ValueError) as error:
            LOG.warning('snooze until a reply error=%s', type(error).__name__)
        if getattr(self, 'agents', None):
            try:
                with self.store.connect() as db:
                    self.agents.annotate(db, cards)
            except (sqlite3.Error, ValueError) as error:
                LOG.error('agent jobs status error=%s', type(error).__name__)
        if getattr(self, 'fleet', None):
            try:
                with self.store.connect() as db:
                    self.fleet.annotate(db, cards, kept='more' if more else True)
                    self.fleet.family_invite_annotate(db, cards)
            except (sqlite3.Error, ValueError) as error:
                LOG.error('fleet status error=%s', type(error).__name__)
        try:
            with self.store.connect() as db:
                self.task_pages.annotate(db, cards)
                self.handoff_mail.annotate(db, cards)
        except (sqlite3.Error, ValueError) as error:
            LOG.error('task pages status error=%s', type(error).__name__)

    def agent_status(self, suggestion_id=None):
        """The agent's compact status, built from a lean snapshot without the dashboard's views: the whole status took
        longer than the tool's 30 seconds on a busy Machine, while an agent reads only this. suggestion_id: only that
        to-do and the decisions on it (card_status), read by themselves: a to-do's run waits for this one."""
        if suggestion_id:
            result = self.store.card_snapshot(suggestion_id) or {'suggestions': [], 'decisions': []}
        else:
            result = self.store.snapshot(self.config['accounts'], lean=True)
            result['connectors'] = [c for c in result['connectors'] if not docs_unset(c)]
            self.heartbeat_health(result['review_health'])
        if getattr(self, 'agents', None):
            try:
                with self.store.connect() as db:
                    self.agents.annotate(db, result.get('suggestions', []))
            except (sqlite3.Error, ValueError) as error:
                LOG.error('agent jobs status error=%s', type(error).__name__)
        if not suggestion_id:
            with self.store.connect() as db:
                return compact_status(result, private_apart.apart(db))
        sends = []
        try:
            with self.store.connect() as db:
                sends = card_sends(db, suggestion_id)
        except (sqlite3.Error, ValueError) as error:
            LOG.error('card sends error=%s', type(error).__name__)
        return card_status(result, suggestion_id, sends)
