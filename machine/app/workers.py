"""The service's background workers and their steps that aren't one feature's own: retention, embeddings, enrichment,
the spacing of background work, Help topics and error reports sent to the control plane, message protection at a
start and the restart that waits for it, and stopping them all. Moved out of assistant.App as is. A mixin of
assistant.App (APP_MIXINS)."""
import datetime as dt
import json
from pathlib import Path
import sqlite3
import threading
import time

from machine import abilities
from machine.backup import core as backup
from machine import chat_files
from machine.search import embeddings
from machine.sources import enrichment
from machine import error_feed
from machine.people import departures, edits_apart, fact_sort, fact_ties, signature_details
from machine.sources import google_api
from machine.learning import facts_once
from machine.learning import history_notes
from machine.learning import history_untie
from machine.learning import private_out
from machine.setup import service
from machine.skills import learned_renames
from machine.help import chat as help_chat
import model_check
import model_service
import help_topics
from machine.sources import imap_mail
from machine.people import linkedin_connections
import linkedin_sequences
from machine.app import booking_link, joined_calls, reconnect_asks, sequence_stops
from machine.browser import AGENT_DB
from machine.runs import quotes_left
from machine.cards import deadline_end, deadline_of
from machine.config import LOG
from machine.delivery.deliver import refresh_card
from machine.faults import fault_origin, restart_self
from machine.sources.calendar import calendar_owned
from machine.sources import browser_history, phone_app
from machine.sources.exclusions import default_exclusions
from machine.sources.telegram import telegram_photo_asker
from machine.sources.whatsapp import whatsapp_photo_asker
from machine.model_usage import node_bin
from machine.store import event_counts, plain_keys, read_times, review_missed, said_days
from machine.store.decisions import settle_sent
from machine.store.first_look import own_turns_waiting
from machine.store.review import bulk_kind
from machine.upkeep import memory_rebuild
from machine import backup_watch, fast_paths, feature_flags, memory_line, openclaw_off, openclaw_use, peak_work, speed_days, update_watch
from machine import message_seal, model_reply
from models import background_model, openclaw_model
from machine.people import ms_photos
import next_actions
from machine.routines import finding_steps, openclaw_records
import retention
from machine.fleet import shared_connectors
from machine.sources.reading import credential, gog_read, SourceError
from machine.timing import StepCpu
from machine.learning import team_learnings
from timeutil import local_tz, now
import timeutil


# Contact photos from the owner's Google contacts and Workspace directory, with the scopes the gog sign-in already has
# (a hosted sign-in through the broker has no Contacts scope, so it is never asked). Read only, once a day per account.
# The owner's contacts bring their birthdays along (the same scope), for the Birthdays template (machine/routines/birthdays.py).
GOOGLE_PHOTO_LISTS = (
    ('people.connections.list', {'resourceName': 'people/me', 'pageSize': 1000, 'personFields': 'emailAddresses,phoneNumbers,photos,organizations,birthdays'},
     'https://www.googleapis.com/auth/contacts', 'connections'),
    ('people.listDirectoryPeople', {'pageSize': 1000, 'readMask': 'emailAddresses,phoneNumbers,photos,organizations', 'sources': 'DIRECTORY_SOURCE_TYPE_DOMAIN_PROFILE'},
     'https://www.googleapis.com/auth/directory.readonly', 'people'),
    ('otherContacts.list', {'pageSize': 1000, 'readMask': 'emailAddresses,phoneNumbers,photos'},
     'https://www.googleapis.com/auth/contacts.other.readonly', 'otherContacts'))


GOOGLE_PHOTO_PAGES = 20


# Background turns beyond the first look (profile, voices, roles, organizations) start at most one per this many
# seconds, and only once the first card was shown, so the first cards come first and a new install's usage is spread
# out instead of spent in its first minutes. A draft prepared ahead is on the owner's board as Preparing, so it doesn't
# wait for this gap (2026-10-29: one waited 8 minutes behind a review's start); the usage budget still holds it.
VOICE_STUDY_AFTER = 1800  # seconds after a start before the month's voice study: up to a minute of work, beside the first pages
BACKGROUND_GAP_SECONDS = 600
BRIEFING_SECONDS = 60  # how long an open gap is kept for a meeting's briefing that waited for it
# The embedding server restarting or busy (embedding_worker): first retry after its own restart delay (30 s), then
# twice as long each time up to 30 minutes; an error is logged once only when it lasts an hour.
EMBED_RETRY_FIRST, EMBED_RETRY_MOST, EMBED_DOWN_ERROR_AFTER = 30, 1800, 3600
# How long to wait for Outlook to confirm the reply before leaving the thread alone.
SNOOZE_SENDING_GRACE = dt.timedelta(minutes=15)


def google_photo_offers(config, account, read=None, facts=None):
    """(identifiers, link, chosen) for each of the account's contacts with a real photo. A list the sign-in can't read
    is skipped. With a list as `facts`, their job title, company and phone from the same pages go there too, with the
    contact's id, and with `detail_sources` on their postal addresses (contacts only, the permission it has)."""
    read = read or gog_read
    offers = []
    for method, params, scope, key in GOOGLE_PHOTO_LISTS:
        details = feature_flags.on(config, 'detail_sources')
        if details:
            params = {**params, 'personFields': params['personFields'] + ',names,addresses'} if 'personFields' in params else {**params, 'readMask': params['readMask'] + ',names'}
        asked = tuple((params.get('personFields') or params['readMask']).split(',')) if details else ()
        token = None
        for _ in range(GOOGLE_PHOTO_PAGES):
            try:
                page = read(config, account, 'people', 'v1', method, {**params, **({'pageToken': token} if token else {})}, scope)
            except SourceError:
                break
            offers += [(*o, p.get('resourceName')) if details else o for p in page.get(key) or [] if isinstance(p, dict) and (o := enrichment.google_photo(p, details))]
            if facts is not None:
                facts += [(*f, p.get('resourceName')) for p in page.get(key) or [] if isinstance(p, dict) for f in enrichment.google_facts(p, asked)]
            token = page.get('nextPageToken')
            if not token:
                break
    return offers


def google_photo_accounts(config):
    """The owner's own Google sign-ins through gog, once per address (never one shared from a Fleet)."""
    seen = {}
    for account in config.get('accounts', []):
        if account.get('service', 'gmail') in ('gmail', 'calendar') and account.get('transport') == 'gog' and account.get('email') \
                and not account.get('shared'):
            seen.setdefault(account['email'].lower(), account)
    return list(seen.values())


def outlook_photos_ask(db, account, missing, at):
    """Outlook's colleague and contact photos (machine/people/ms_photos.py): reconnect once for the scopes its broker offers now."""
    reconnect_asks.note(db, account, reconnect_asks.OUTLOOK_PHOTOS, missing, at)


# Settings the app takes from config.json while it runs (App.follow_config), so turning reviews on needs no restart:
# the hosting agent's reviews on restarted the app 44 s into a first look (2026-11-04). The hosting agent checks this
# list before it restarts the app for them.
LIVE_CONFIG = ('delivery_enabled', 'review_worker', 'graph_lists', 'own_cards', browser_history.PREPARE)
# Which engine a new run goes to: also taken when it goes from config.json (a pilot switched off from the account page). The hosting agent
# writes these without a restart, and a run already going ends where it began. review_who_next and review_handled_next are every review's, on unless it says false.
LIVE_ENGINE = ('chatgpt_own_sign_in', 'chatgpt_own_hosted', 'chatgpt_own_moves', 'chatgpt_own_stands_in', 'own_loop', 'own_loop_first', 'own_loop_terra', 'own_loop_kinds', 'own_connector_writer',
               'own_loop_browser', 'do_it_quicker', 'same_ask', 'review_handled_next', 'review_who_next', 'own_loop_through_openclaw', 'openclaw_want',
               'talk_live_hosted', 'steering', 'talk_live_watch', 'time_drains', 'trip_line', 'routines_by_default', 'chat_plans', 'detail_sources', 'admin', 'spam_auto',
               'linkedin_catch_up', 'browser_whole_answers', 'promise_look', 'school_days', 'morning_story', 'ai_settings', 'robot_moods', 'robot_alive', 'robot_model', 'android_assistant', 'browser_half_loaded', 'chat_fixed_first', 'chat_first_words', 'voice_tiny', 'main_chat', 'chat_sticker_pick', 'answer_parts', 'ask_connect', 'capture', 'robot_invites', 'hand_over', 'talk_delivery', 'reveals',
               'findings', 'look_further', 'consequences', 'takeover', 'lookups_again', browser_history.ASK,
               'learn_private', 'voice_own', 'voice_own_model', 'voice_codex', 'openai_by', feature_flags.ALL_DATA)
# A feature that went: a config.json that still has its setting, or drops it, changes nothing here
GONE = {'meeting_practice', 'one_turn_changes', 'prompt_cut', 'quick_try_wait', 'talk_still_looking'}

# Accounts in config.json the running app takes without a restart (follow_config): a connect from the account page,
# the dashboard or a terminal, a sign-in again, a Disconnect, Work or Personal, and the two abilities. The restart after
# a connect left a teammate's Connections page on "Can't reach your Machine" (2026-11-10), and the owner's dashboard
# showed Offline for about 15 s after connecting a task app. New keys (a broker's address, a credential's file) beside
# settings that stay as they were come along. A setting changed, a source with a process or store of its own, or a Fleet
# share that starts or stops resting behind the owner's own connection still restart. The services below keep a
# process or store of their own that only a start sets up.
LIVE_SKIP = frozenset({'android', 'gateway', 'telegram', 'signal', 'whatsapp', 'imessage'})
# Seconds a live change (a Disconnect, swap_accounts) waits for the reads under way, all of them together, before it
# restarts instead: one deadline, under the 10 s setup gives the running app to answer (service.took_accounts)
RETIRE_WAIT = 8


def live_removal(accounts, account):
    """Whether the running app can stop reading this account itself when it is disconnected (retire_account), with no
    restart. Not a source in LIVE_SKIP, which a start sets up (the app's own phone feed is not one of them: nothing of
    its own starts, and phone_notifications takes it live). Not the owner's own connection that a Fleet share rests
    behind (shared_connectors.covered_by): that share reads again then, and only a start sets it up."""
    if account.get('service') in LIVE_SKIP and not (account.get('service') == 'android' and account.get('transport') == phone_app.TRANSPORT):
        return False
    return not any(shared_connectors.covered_by(accounts, a) == account.get('id') for a in accounts)


def covered(accounts):
    """Which Fleet shares rest behind which of the owner's own connections (shared_connectors.covered_by): set up at a start."""
    return {(a.get('id'), shared_connectors.covered_by(accounts, a)) for a in accounts if shared_connectors.covered_by(accounts, a)}


def live_changes(running, saved):
    """What config.json changes in the running config, as (accounts added, accounts changed as saved, ids removed, new
    top-level keys, new keys inside a setting), or None when it takes a restart: a setting changed or removed, a source
    a start sets up (live_removal, LIVE_SKIP) added, changed or removed, or a Fleet share that rests differently."""
    if not isinstance(saved, dict) or not isinstance(saved.get('accounts'), list):
        return None
    same = lambda a, b: json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
    accounts = running.get('accounts') or []
    have = {a.get('id'): a for a in accounts}
    found = {a.get('id'): a for a in saved['accounts'] if isinstance(a, dict)}
    if len(found) != len(saved['accounts']) or any(not isinstance(i, str) or not i for i in found):
        return None
    added = [a for a in saved['accounts'] if a['id'] not in have]
    changed = [a for a in saved['accounts'] if a['id'] in have and not same(a, have[a['id']])]
    removed = [i for i in have if i not in found]
    if any(a.get('service') in LIVE_SKIP for a in added + changed) \
            or any(not live_removal(accounts, have[i]) for i in removed + [a['id'] for a in changed]) \
            or ((added or changed or removed) and covered(accounts) != covered(saved['accounts'])):
        return None
    keys, inside = {}, {}
    if set(running) - set(saved) - {*LIVE_CONFIG, *LIVE_ENGINE, *GONE}:
        return None  # a setting removed
    for key, value in saved.items():
        if key == 'accounts' or key in LIVE_CONFIG or key in LIVE_ENGINE or key in GONE:
            continue
        if key not in running:
            keys[key] = value
        elif isinstance(value, dict) and isinstance(running[key], dict):
            if any(k not in value or not same(v, value[k]) for k, v in running[key].items()):
                return None
            if extra := {k: v for k, v in value.items() if k not in running[key]}:
                inside[key] = extra
        elif not same(value, running[key]):
            return None
    return added, changed, removed, keys, inside


def account_settings(app, accounts, keys, inside):
    """What a start sets up for these accounts before any read: the changed settings, each one's exclusion rules, and a
    Slack connection's own user ID."""
    for key, value in keys.items():
        app.config[key] = value
    for key, extra in inside.items():
        app.config[key].update(extra)
    for account in accounts:
        rules = (account.get('exclude') or []) + default_exclusions(app.config, account)
        if rules:
            app.store.exclusions[account['id']] = rules
        if account.get('service') == 'slack' and account.get('user_id'):
            app.store.owner_user_ids.update(app.store.own_slack_ids([account]))


def own_notes_account(config):
    """The source The Machine's own notes go under: the Gateway's, else the first one."""
    accounts = [a for a in config.get('accounts', []) if isinstance(a, dict) and a.get('id')]
    return next((a['id'] for a in accounts if a.get('service') == 'gateway'), accounts[0]['id'] if accounts else 'machine')


class WorkersApp:
    ACTIONS = {'accounts_follow': 'accounts_follow_action'}  # its other actions are still App.action's own branches

    def accounts_follow_action(self, name, args, owner_dashboard=False):
        """Setup (onboarding.restart_and_sync) asks the running app to take what it just saved: the accounts it reads
        now, and whether it has all of config.json (taken). Both mean no restart. Only the local API token reaches it."""
        before = list(self.config.get('accounts') or [])
        self.follow_config()
        try:
            left = live_changes(self.config, google_api.upgrade(json.loads(self.config_path.read_text())))
        except (OSError, ValueError, AttributeError, TypeError):
            left = None
        live = [a['id'] for a in self.config.get('accounts') or []]
        # signed in (again): a sign-in alone may leave config.json as it was (only its grant changed), so nothing
        # above looks new; it reads now, whatever error it was waiting out. One swapped above already does (at_once).
        signed_in = {str(i) for i in (args or {}).get('signed_in') or ()}
        for account in self.config.get('accounts') or []:
            if account['id'] in signed_in:
                if any(a is account for a in before):
                    self.read_now(account['id'])
                self.emojis_now(account)
        # taken: nothing in the file the running app doesn't have (a changed setting, a bridge's source: a restart)
        return {'accounts': live, 'taken': left is not None and not any(left)}

    def take_accounts(self, delay=3, account_ids=()):
        """After a change to config.json's accounts here (a connect, Work or Personal, the abilities): the running app
        takes it (follow_config), with account_ids among what it reads, else it restarts (restart_self). (taken,
        restarting). account_ids were signed in (again): they read now (read_now)."""
        try:
            answer = self.accounts_follow_action('accounts_follow', {'signed_in': list(account_ids)})
            taken = answer['taken'] and set(account_ids) <= set(answer['accounts'])
        except Exception as error:  # noqa: BLE001 - a restart reads it, as before
            LOG.warning('accounts not taken live error=%s', type(error).__name__)
            taken = False
        return taken, False if taken else restart_self(delay)

    def swap_accounts(self, saved, added, changed, removed, keys, inside):
        """live_changes applied: the removed and changed accounts stop as at a Disconnect (retire_accounts: the reads under
        way all finish first, so nothing they read is lost, and each old collector ends before its new one starts, so
        never two), and in the same turn each changed one is replaced where it is in the list, so none is ever missing;
        then the changed and added ones start as at a start (adopt_accounts), in config.json's order. A changed one
        (signed in again, moved) reads now, whatever error it was waiting out. False when a read held on past
        RETIRE_WAIT: nothing changed, and it is taken at the next look, or by the restart the caller makes."""
        fresh = {a['id']: a for a in changed}
        # the new ones' settings (their exclusions) go in in the same turn as the old ones leave, before any read can
        # see the list: never a moment without rules (an excluded "Private" event read as ordinary)
        if not self.retire_accounts(removed + list(fresh), replace=fresh, settle=lambda: account_settings(self, changed, keys, inside)):
            return False
        for account_id in fresh:
            self.read_now(account_id, wake=False)
        self.adopt_accounts(added + changed, keys, inside, placed=fresh, now=fresh)
        order = {a.get('id'): i for i, a in enumerate(saved['accounts'])}
        with self.__dict__.setdefault('config_following', threading.Lock()):
            self.config['accounts'].sort(key=lambda a: order.get(a.get('id'), len(order)))  # in place: the store's list
        if removed or changed:
            LOG.info('accounts changed without a restart: %d, removed: %d', len(changed), len(removed))
        return True

    def adopt_accounts(self, accounts, keys, inside, placed=(), now=()):
        """New accounts start syncing now, as at a start (serve): their settings first, then a collector each. placed:
        ids already in the running list (swap_accounts put them there); now: ids whose collector reads at once."""
        account_settings(self, [a for a in accounts if a['id'] not in placed], keys, inside)  # placed: already in
        for account in accounts:
            if account['id'] not in placed:
                self.config['accounts'].append(account)  # the store reads the same list (App.__init__)
        self.note_connections()
        if getattr(self, 'stop', None) is None:
            return
        for account in accounts:
            if abilities.signals_on(account):
                threading.Thread(target=self.collector, args=(account,), kwargs={'at_once': True} if account['id'] in now else {}, daemon=True).start()
            else:
                threading.Thread(target=self.ability_checker, args=(account,), daemon=True).start()
        LOG.info('accounts added without a restart: %d', len(accounts))


    def retire_account(self, account_id):
        """A disconnected account (connect_remove, after config.json lost it) stops in the running app: it leaves the
        running config, the start's settings for it go, and its collector (or ability check) ends at its next look,
        never reading again; one resting between reads, as the phone's does, looks now. Returns False when it takes a
        restart instead (live_removal). Connecting it again afterwards starts a new collector (adopt_accounts)."""
        return self.retire_accounts([account_id])

    def retire_accounts(self, account_ids, replace=None, settle=None):
        """retire_account for several at once, with one deadline (RETIRE_WAIT) for all: every read under way finishes
        first, then they all leave the running config in one turn. replace: {id: account} that takes that one's place in
        the list in the same turn (swap_accounts), so it is never missing; settle(): installs their settings in that turn,
        after the old ones' go. False, with nothing changed, when it takes a restart instead."""
        accounts = self.config.get('accounts') or []
        gone = [a for a in accounts if a.get('id') in account_ids]
        if any(not live_removal(accounts, a) for a in gone):
            return False
        # A read under way finishes first, while the account is still in the running config (its rows get their side
        # as any read's); one that starts after finds it retired inside the same lock (sync_retrying) and reads nothing.
        # A read that runs past the deadline: the restart stops it, as before.
        deadline, held = time.monotonic() + RETIRE_WAIT, []
        store = getattr(self, 'store', None)  # an App made without one (a tool's, a test's): only the config
        try:
            for account in gone:
                lock = self.sync_lock(account['id'])
                if not lock.acquire(timeout=max(0, deadline - time.monotonic())):
                    LOG.info('live change waits on a read account=%s: restarting instead', account['id'])
                    return False
                held.append(lock)
            with self.__dict__.setdefault('config_following', threading.Lock()):  # follow_config adds to the same list
                for account in gone:
                    self.__dict__.setdefault('retired_accounts', []).append(account)  # the collector's own object (collector_retired)
                    # in the same turn as the removal: the same id connected again (follow_config adopts under this
                    # lock) keeps its own settings and Slack client. Its Slack user ID stays the owner's (own_slack_ids).
                    getattr(store, 'exclusions', {}).pop(account['id'], None)
                    self.__dict__.get('slack_sources', {}).pop(account['id'], None)
                if settle:
                    settle()  # a replacement's rules are in before the list shows it, and before any read lock is free
                # in place: the store reads the same list
                accounts[:] = [(replace or {}).get(a.get('id'), a) for a in accounts if not any(a is g for g in gone) or a.get('id') in (replace or {})]
        finally:
            for lock in held:
                lock.release()
        for account in gone:
            imap_mail.forget(account)  # its kept IMAP connection closes: connected again, it signs in afresh
            self.collector_wake(account['id'])  # its rest (or its wait for a push) ends now: it sees it is retired and stops
        if store is not None and gone and not replace:
            self.note_connections()  # a swap notes them once, with the new ones in (adopt_accounts)
        for account in gone:
            LOG.info('account %s without a restart account=%s', 'changed' if account['id'] in (replace or {}) else 'removed', account['id'])
        return True

    def plain_keys_worker(self):
        """Once after the update: the messages kept before get their routing keys in the clear (machine/store/plain_keys.py),
        in batches beside the service's own work. Waits for the message key when it is not there yet; an error is tried
        again in ten minutes. Never stops the service. It begins half a minute after the start: the start's own work
        and the first requests go first."""
        wait = 30
        while not self.stop.wait(wait):
            wait = 600
            try:
                report = plain_keys.run(self.store, self.stop)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.error('plain keys pass error=%s', type(error).__name__)
                continue
            if report is None or report['state'] != 'waiting':
                if report and report['state'] == 'done':
                    LOG.info('Routing keys of %d kept message(s) are readable in SQL now; %d did not open and were left as they are',
                             report['changed'], report['unread'])
                return
            wait = 60

    def run_import_worker(self):
        """Once after the update: the runs from before The Machine kept its own record get their start, replies and
        models from OpenClaw's store (machine/runs/run_import.py), in paced batches beside the service's own work, from where it
        stopped. Begins ten minutes after the start; an error is tried again in an hour. Never stops the service."""
        from machine.runs import run_import
        wait = 600
        while not self.stop.wait(wait):
            wait = 3600
            try:
                report = run_import.run(self.store, self.config, self.stop)
                if report is None or report['state'] in ('done', 'waiting'):  # waiting: no OpenClaw here
                    run_import.old_steps(self.store, self.config, self.stop)
            except Exception as error:  # noqa: BLE001 - tried again in an hour
                LOG.error('run import error=%s', type(error).__name__)
                continue
            if report and report['state'] == 'done':
                LOG.info('run import done runs=%d turns=%d', report['runs'], report['turns'])
            if report is None or report['state'] in ('done', 'off', 'waiting'):
                return

    def result_files_worker(self):
        """Once after the update: the Do it result files every to-do links, as records (machine/runs/result_files.py), read-only
        from the workspace, in paced batches. Begins fifteen minutes after the start; an error is tried again in an
        hour. Never stops the service."""
        from machine.runs import result_files
        from machine.store import views
        wait = 900
        while not self.stop.wait(wait):
            wait = 3600
            try:
                report = result_files.backfill(self.store, views.WORKSPACE, self.config, self.stop)
            except Exception as error:  # noqa: BLE001 - tried again in an hour
                LOG.error('result files import error=%s', type(error).__name__)
                continue
            if report and report['state'] == 'done':
                LOG.info('result files import done todos=%d kept=%d', report['todos'], report['kept'])
            if report is None or report['state'] in ('done', 'off', 'waiting'):
                return

    def whats_new_team(self):
        """Whether this Machine is in a Work Fleet, so What's new may pick what only a team can use."""
        fleet = getattr(self, 'fleet', None)
        return bool(fleet and fleet.work_fleets())

    def whats_new_model(self):
        """This Machine's main model (openclaw.json), so What's new may pick what only that model's owners can use;
        None when it can't be read (then nothing tied to a model is picked)."""
        return openclaw_model(getattr(self, 'config', None) or {})

    def review_missed_step(self, now=None):
        """The count, once, in a quiet hour and never beside a review; the numbers go to the log. With the flag
        reread_cut_answers, then, a day's share of what still needs a look goes back to the review."""
        reread, now = feature_flags.on(self.config, 'reread_cut_answers'), now or timeutil.clock()
        local = now.astimezone(local_tz())
        with self.store.connect() as db:
            due = review_missed.due(db, now, local, retention.QUIET_HOURS)
            going = db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') LIMIT 1").fetchone()
        if going:
            return
        if due:
            LOG.info('missed messages %s', json.dumps(review_missed.count(self.store, AGENT_DB, node_bin(self.config))))
        elif reread and retention.QUIET_HOURS[0] <= local.hour < retention.QUIET_HOURS[1] and (back := review_missed.unread(self.store, now)):
            LOG.info('missed messages sent back to the review: %d', back)

    def retention_worker(self):
        """Once a day at a quiet hour: old sync history and preparation logs go, the space goes back to the disk and
        local copies of the database rotate (retention.py). Also the morning's What's new pick and the dashboard's Serve
        entry (machine/upkeep/serve_heal.py). Checks every ten
        minutes; never stops the service."""
        # what a backup killed half way left goes now, not at the next night's; on its own, as it can be a lot
        threading.Thread(target=backup.clear_leftover, args=(self.config,), name='backup-leftover', daemon=True).start()
        quotes_left.settle_soon(self.store)  # what quotes messages that went, when the app stopped before it was cleared
        cpu, memory = StepCpu('upkeep'), memory_line.Hourly()
        databases = (self.store.path,)
        read_times.leave(databases)
        while not self.stop.wait(600):
            cpu.begin()
            memory.step()
            read_times.leave(databases)  # a restore put other files there
            try:
                openclaw_use.daily()
            except (OSError, ValueError) as error:
                LOG.warning('openclaw use not said error=%s', type(error).__name__)
            try:
                with cpu.step('log_file'):
                    self.store.log_gone()
                    self.store.empty_wal()  # text deleted for good doesn't stay readable in the log file
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('database log upkeep error=%s', type(error).__name__)
            try:  # sign-ins older versions kept only to revoke at Google again: dropped, never revoked (mail_grants.retry)
                with cpu.step('sign_outs'):
                    from machine.sources import mail_grants
                    mail_grants.retry(self.config, due_only=True)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('sign-out retry error=%s', type(error).__name__)
            try:  # tool calls that quote messages that went, not cleared yet (machine/runs/quotes_left.py)
                with cpu.step('quotes'):
                    quotes_left.settle_all(self.store)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('quotes of messages that went error=%s', type(error).__name__)
            try:  # a chat store Delete permanently could not open yet drops those people now (graph_actions.retry_chats)
                with cpu.step('chat_stores'):
                    from machine.app import graph_actions
                    graph_actions.retry_chats(self.store, self.config)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('chat store delete retry error=%s', type(error).__name__)
            try:  # the built-in backup, when it is on: before retention, so a copy made before a change is kept as a snapshot first (machine/backup/core.py)
                with cpu.step('backup'):
                    if backup.settings(self.config)['on'] and getattr(self, 'config_path', None):
                        peak_work.mark('backup')(backup.step)(self.config_path, timeutil.clock(), local_tz())
                    on = backup.settings(self.config)['on']
                    self.store.backup_card(own_notes_account(self.config), backup_watch.check(on, backup.load_state(self.config['database']) if on else {}, timeutil.clock()))
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.error('backup error=%s', type(error).__name__)
            try:
                with cpu.step('retention'):
                    if retention.due(self.store.connect, timeutil.clock(), local_tz()):
                        report = peak_work.mark('cleanup')(retention.run)(self.store.connect, str(self.store.path), local_tz=local_tz(), config=self.config)
                        LOG.info('retention %s', json.dumps(report, sort_keys=True))
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.error('retention error=%s', type(error).__name__)
            try:  # tonight's compaction, once its run is done and outside 01:30-03:30 (retention.compact_tick)
                with cpu.step('compaction'):
                    compacted = peak_work.mark('cleanup')(retention.compact_tick)(self.store.connect, timeutil.clock(), local_tz(), self.config)
                    if compacted is not None:
                        LOG.info('retention compaction %s', json.dumps(compacted, sort_keys=True))
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.error('retention compaction error=%s', type(error).__name__)
            try:  # once: how many messages reviews missed while OpenClaw cut long answers (review_missed.py)
                with cpu.step('missed'):
                    self.review_missed_step()
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('missed messages count error=%s', type(error).__name__)
            try:  # documents and notes kept before passages (machine/search/passages.py): a batch split each ten minutes until all are
                with cpu.step('passages'):
                    from machine.search import passages
                    passages.backfill(self.store)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('passages backfill error=%s', type(error).__name__)
            try:  # the days older messages name, back from the newest, a few seconds each ten minutes (machine/store/said_days.py)
                with cpu.step('said_days'):
                    said_days.walk(self.store.connect)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('days in messages error=%s', type(error).__name__)
            try:  # text without spaces (Japanese, Chinese, Thai) found by the words in it, older messages too (machine/unspaced.py)
                with cpu.step('unspaced'):
                    from machine.app import unspaced_step
                    unspaced_step.step(self.store, self.stop.is_set)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('text without spaces error=%s', type(error).__name__)
            try:  # the documents in messages, older ones back from the newest, a few seconds each ten minutes (machine/graph/doc_links.py)
                with cpu.step('doc_links'):
                    from machine.graph import doc_links
                    doc_links.walk(self.store, self.config)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('documents in messages error=%s', type(error).__name__)
            try:  # which people, organizations and projects the kept documents and notes are about (machine/graph/doc_about.py)
                with cpu.step('doc_about'):
                    from machine import steps_apart
                    from machine.graph import doc_about
                    doc_about.step(self.store, self.config, look=steps_apart.documents_about)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('documents about records error=%s', type(error).__name__)
            try:  # those that name no project, onto the one they are close to (machine/graph/doc_meaning.py; `docs_by_meaning`, off)
                with cpu.step('doc_meaning'):
                    from machine import steps_apart
                    from machine.graph import doc_meaning
                    doc_meaning.step(self.store, self.config, look=steps_apart.documents_meaning, again=steps_apart.documents_again)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('documents by meaning error=%s', type(error).__name__)
            try:  # Do it results kept before they were found by later work (machine/search/result_search.py): a batch each ten minutes
                with cpu.step('result_passages'):
                    from machine.search import result_search
                    result_search.backfill(self.store)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('result passages backfill error=%s', type(error).__name__)
            try:  # what the owner does again and again, counted once a day (machine/routines/drains.py; `time_drains`, off)
                with cpu.step('time_drains'):
                    self.time_drains_step()
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('time drains error=%s', type(error).__name__)
            try:  # What's new: the morning's pick from the pool, once a day (machine/store/whats_new.py)
                with cpu.step('whats_new'):
                    self.store.whats_new_pick(team=self.whats_new_team(), model=self.whats_new_model(), config=self.config)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('whats new pick error=%s', type(error).__name__)
            try:  # Try next: today's one feature to try, after What's new's pick (machine/app/try_next.py)
                with cpu.step('try_next'):
                    self.try_next_pick()
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('try next pick error=%s', type(error).__name__)
            try:  # files added to a chat message and never sent, and those of cards that are gone (machine/chat_files.py)
                with cpu.step('chat_files'):
                    with self.store.connect() as db:
                        db.execute('BEGIN IMMEDIATE')
                        chat_files.sweep(db, self.config, now())
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.error('chat files sweep error=%s', type(error).__name__)
            try:  # the dashboard's :8443 Serve entry (the phone app) that another tool's Serve config dropped
                with cpu.step('serve_heal'):
                    from machine.upkeep import serve_heal
                    serve_heal.heal(self.config)
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.warning('serve heal error=%s', type(error).__name__)
            try:  # OpenClaw's memory rebuild that never ends by itself: a quiet night for it (machine/upkeep/memory_rebuild.py)
                with cpu.step('memory_rebuild'):
                    self.memory_rebuild_step()
            except Exception as error:  # noqa: BLE001 - tried again in ten minutes
                LOG.error('memory rebuild window error=%s', type(error).__name__)

    def memory_rebuild_hours(self):
        """The quiet window's local hours ([start, end], config `memory_rebuild_hours`), or None when turned off."""
        found = self.config.get('memory_rebuild_hours', list(memory_rebuild.WINDOW))
        if isinstance(found, (list, tuple)) and len(found) == 2 and all(isinstance(h, int) and 0 <= h < 24 for h in found) and found[0] != found[1]:
            return tuple(found)
        return None

    def memory_rebuild_step(self):
        if openclaw_off.on(self.config):return None  # its index isn't used
        import onboarding
        return memory_rebuild.step(Path(self.store.path).parent, str(self.config.get('openclaw') or 'openclaw'),
                                   onboarding.openclaw_settings(), onboarding.openclaw_dir(), time.time(),
                                   timeutil.clock(local_tz()), self.memory_rebuild_hours())

    def memory_rebuild_hold(self):
        """While the quiet window for OpenClaw's memory rebuild is open: why background turns wait (background_pause)."""
        store = getattr(self, 'store', None)
        found = memory_rebuild.holding(Path(store.path).parent) if store is not None and getattr(store, 'path', None) else None
        return {'window': 'memory', 'until': found['until'], 'limited': False} if found else None

    def embedding_worker(self):
        """Small background passes (embed_pass): signals first, then history, each request after any search waiting
        for the server (embeddings.background). Never blocks ingestion (no transaction spans the embedding call). The
        server restarting or busy (embeddings.WAITS) is a wait: tried again after 30 seconds, twice as long each time
        up to 30 minutes, logged as an error once only when it lasts EMBED_DOWN_ERROR_AFTER. Other failures are errors
        and wait five minutes."""
        wait,down,told=10,None,False
        while not self.stop.wait(wait):
            try:
                with embeddings.background(),peak_work.mark('meaning'):wait=self.embed_pass(embeddings.settings(self.config))
                down,told=None,False
            except Exception as error:
                if not embeddings.waiting(error):
                    LOG.error('embeddings error=%s',error if isinstance(error,embeddings.EmbeddingError) else type(error).__name__);wait=300;continue
                down=down or (time.monotonic(),0)
                down=(down[0],down[1]+1);wait=min(EMBED_RETRY_MOST,EMBED_RETRY_FIRST*2**(down[1]-1))
                if not told and time.monotonic()-down[0]>=EMBED_DOWN_ERROR_AFTER:
                    told=True;LOG.error('embeddings error=%s',error)  # one error per outage, not one per try
                else:LOG.info('embeddings waits error=%s retry=%ds',error,wait)

    def recall_worker(self):
        """What our own engine's memory_search finds, kept current in small steps (machine/search/recall_index.py), so no run
        waits for it: each minute, sooner while more waits. Nothing while `own_loop` is off. Vectors wait for all that holds
        history back, and five minutes when the embedding server doesn't answer: words are found meanwhile."""
        wait, rest = 5, 0
        while not self.stop.wait(wait):
            wait = 60
            try:
                if not feature_flags.on(self.config, 'own_loop'):
                    continue
                from machine.engine.tools import memory  # only with the flag: an app that has it off loads none of it
                from machine.search import recall_index
                on, conversations = memory.reach(self.config)
                settings = embeddings.settings(self.config) if time.monotonic() >= rest and not self.history_hold() else None
                with embeddings.background():
                    if on and recall_index.step(self.store.connect, memory.workspace_of(self.config), conversations, settings):
                        wait = 5
            except embeddings.EmbeddingError as error:
                rest = time.monotonic() + 300
                LOG.info('recall vectors wait error=%s', error)
            except Exception as error:  # noqa: BLE001 - tried again in a minute; never stops the service
                LOG.error('recall index error=%s', type(error).__name__)

    def claude_trial_worker(self):
        """With `own_loop` on and OpenClaw on too, a Claude plan does its short trial here, so our own engine may take the work it is switched on
        for. With OpenClaw off or never there, turning it off tried what was in use then: a plan connected after that, on a hosted Machine's
        account page, is tried here within a minute, since nobody else can do its work. Never beside other work; one that failed is tried
        again after an hour, then a day (an hour without OpenClaw).
        Where our engine is the default of a self-hosted Machine, model_trial_worker does it for every model."""
        wait, failed = 60, 0
        while not self.stop.wait(wait):
            off = openclaw_off.on(self.config)
            wait = 60 if off else 300
            try:
                if not feature_flags.on(self.config, 'own_loop') or not off and feature_flags.first(self.config):
                    continue
                from machine import openclaw_switch  # only with the flag, as in recall_worker
                with self.store.connect() as db:
                    busy = (openclaw_switch.running_here if off else openclaw_switch.running)(db)  # off: what waits for this trial isn't work going on
                    found = model_check.last(db)
                    away = any(model_check.away(found, name, now()) for name in ('claude-cli', 'anthropic'))  # down: a try now would only make it wait longer
                if busy:
                    wait = 60
                    continue
                if away:
                    continue
                code = openclaw_switch.prove_claude(self.config)
                if code:
                    wait, failed = 3600 if off or not failed else 86400, failed + 1
            except Exception as error:  # noqa: BLE001 - tried again; never stops the service
                wait = 3600
                LOG.error('claude trial error=%s', type(error).__name__)

    def model_trial_worker(self):
        """A model none of us checked proves itself to our own engine once, at a quiet moment (machine/quiet_trial.py)."""
        while not self.stop.wait(300):
            try:
                if feature_flags.first(self.config):
                    from machine import quiet_trial  # as in recall_worker
                    quiet_trial.step(self.config, self.store.connect)
            except Exception as error:  # noqa: BLE001 - looked at again; never stops the service
                LOG.error('model trial error=%s', type(error).__name__)

    def enrichment_worker(self):
        """Organization and work contact data from the configured enrichment service: a few domains (and people) every ten minutes, each
        looked up again after three months. A service error waits an hour (a day for that domain)."""
        wait = 120
        while not self.stop.wait(wait):
            try:
                # new profiles and photos show with the graph worker's next timed rebuild (GRAPH_EVERY_SECONDS): one
                # build for all a half hour finds, not one straight after another
                enrichment.detail_sources_step(self.store.connect, self.config, now(), stop=self.stop.is_set)
                enrichment.step(self.store.connect, self.config, now(), paired=bool(getattr(self, 'fleet', None)))
                found = enrichment.people_step(self.store.connect, self.config, now(), paired=bool(getattr(self, 'fleet', None)), stop=self.stop.is_set)
                photos = enrichment.photos_step(self.store.connect, now())  # straight after the lookups (hosted ones too, through the agent)
                photos += enrichment.site_logos_step(self.store.connect, now())  # organizations that show no logo: their own site's
                found += self.google_photos_step()
                photos += enrichment.contact_photos_step(self.store.connect, now())
                saved, changed = ms_photos.step(self.store.connect, self.config, credential, now(), stop=self.stop.is_set, ask=outlook_photos_ask)
                photos, found = photos + saved, found + changed
                reconnect_asks.intercom(self.store, self.config, now())  # Intercom contacts its last sync was refused
                reconnect_asks.todos(self.store, self.config)  # a to-do for a sign-in that lacks what its service offers now
                wa_accounts, ask = whatsapp_photo_asker(self.config)
                if wa_accounts and not self.stop.is_set():
                    photos += enrichment.whatsapp_photos_step(self.store.connect, now(), ask, wa_accounts)
                tg_accounts, ask = telegram_photo_asker(self.config)
                if tg_accounts and not self.stop.is_set():
                    photos += enrichment.telegram_photos_step(self.store.connect, now(), ask, tg_accounts)
                found += enrichment.facts_from_signals(self.store.connect, now())  # once: facts already in stored signals
                if found or photos:
                    LOG.info('enrichment people found=%s photos=%s', found, photos)
                wait = 600
            except enrichment.EnrichmentError as error:
                LOG.error('enrichment error=%s', error)
                wait = 3600
            except Exception as error:
                LOG.error('enrichment error=%s', type(error).__name__)
                wait = 3600

    def google_photos_step(self, read=None):
        """The owner's Google contacts' photos and facts, each sign-in's when its run is due (enrichment_worker). A
        sign-in disconnected since the pass began is never read, and one disconnected while it read keeps nothing
        (account_live). Returns how many facts it found."""
        found = 0
        for account in google_photo_accounts(self.config):
            with self.store.connect() as db:
                due = enrichment.contact_run_due(db, 'google:' + account['email'].lower(), now())
            if not due or self.stop.is_set() or not self.account_live(account):
                continue
            facts = []
            offers = google_photo_offers(self.config, account, read=read, facts=facts)
            if not self.account_live(account):
                continue  # its run isn't marked done: the same sign-in connected again reads it in full
            with self.store.connect() as db:
                known = enrichment.graph_people(db)  # only contacts the Machine knows
            offers = [([i for i in o[0] if i in known], *o[1:]) for o in offers if any(i in known for i in o[0])]
            for some in enrichment.writes(offers):
                with self.store.connect() as db:
                    enrichment.offer_photos(db, some, 'google', now(), known_only=False, account=account.get('id'))
            for some in enrichment.writes([f for f in facts if any(i in known for i in f[0])]):
                with self.store.connect() as db:
                    found += enrichment.offer_facts(db, some, 'google', now(), account=account.get('id'))
            with self.store.connect() as db:
                enrichment.contact_run_done(db, 'google:' + account['email'].lower(), now())
        return found

    def linkedin_connections_worker(self):
        """LinkedIn connections' titles and companies onto the Graph's people (machine/people/linkedin_connections.py), and its
        Catch Up once a day (machine/app/linkedin_catch_up.py): checks every five minutes; each account's own slow pace, one for
        both, decides whether a page is read."""
        while not self.stop.wait(300):
            for account in linkedin_connections.accounts(self.config):
                if self.stop.is_set():
                    break
                if not self.account_live(account):
                    continue  # disconnected since this round began: never read again
                try:  # first: it is one page of each kind a day, and the connections wait their next turn after it
                    self.linkedin_catch_up(account)
                except Exception as error:  # noqa: BLE001 - as below
                    LOG.error('linkedin catch up error=%s', type(error).__name__)
                try:
                    found = linkedin_connections.step(self.store.connect, self.config, account, connected=lambda: self.account_live(account))
                except Exception as error:  # noqa: BLE001 - its pace waits; never stops the service
                    LOG.error('linkedin connections error=%s', type(error).__name__)
                    continue
                if found.get('error') or found.get('seen') is not None:
                    LOG.info('linkedin connections account=%s %s', account['id'], json.dumps(found, sort_keys=True))
                # a changed title or company shows with the graph worker's next timed rebuild (GRAPH_EVERY_SECONDS)

    def linkedin_sequences_worker(self):
        """LinkedIn sequences, the welcome among them (linkedin_sequences.py): one step every two minutes, while a flag
        is on. Each pass writes at most once; the limits and send hours space the writes out."""
        while not self.stop.wait(linkedin_sequences.PASS_SECONDS):
            if not linkedin_sequences.account(self.config) or not (
                    feature_flags.on(self.config, 'linkedin_sequences') or feature_flags.linkedin_welcome_on(self.config)):
                self.sequence_todos()  # one from before closes itself
                continue
            try:
                did = linkedin_sequences.step(self.store.connect, self.config)
            except Exception as error:  # noqa: BLE001 - the next step tries again; never stops the service
                LOG.error('linkedin sequences error=%s', type(error).__name__)
                continue
            finally:
                self.sequence_todos()
            if did and not did.get('wait'):
                LOG.info('linkedin sequences %s', json.dumps(did, sort_keys=True))

    def sequence_todos(self):
        """The to-dos about sequences that stopped by themselves (machine/app/sequence_stops.py)."""
        try:
            sequence_stops.todos(self.store, self.config)
        except Exception as error:  # noqa: BLE001 - looked at again with the next pass
            LOG.error('sequence to-dos error=%s', type(error).__name__)

    def background_spaced(self):
        """At most one background turn beyond the first look per BACKGROUND_GAP_SECONDS. While one of The Machine's own
        turns waits for the gap (profile, voices, roles: profile_step), the gap is its: other background work waits
        behind it (2026-12-03: a booking-mail read every ten minutes took each gap as it opened, and a new install's How
        you write stayed empty for over an hour after its first look)."""
        return self.background_gap() and not self.briefing_waits() and not self.own_turn_waits()

    def briefing_waits(self):
        """A meeting's briefing is due and waits for the gap: the next one is its (meeting_prep_step), also before The
        Machine's own turns. Over soon after the gap opened, whatever came of it, so it never holds the others for long."""
        return bool(getattr(self, 'briefing_first', False)) and time.time() - getattr(self, 'background_at', 0) < BACKGROUND_GAP_SECONDS + BRIEFING_SECONDS

    def background_gap(self):
        """The gap since the last background turn has passed (profile_step's own check)."""
        return time.time() - getattr(self, 'background_at', 0) >= BACKGROUND_GAP_SECONDS

    def own_turn_waits(self):
        store = getattr(self, 'store', None)
        if store is None:
            return False
        try:
            with store.connect() as db:
                return own_turns_waiting(db)
        except sqlite3.Error as error:  # unknown: the other work goes, as before
            LOG.info('own turn check error=%s', type(error).__name__)
            return False

    def help_topics_send(self):
        """Now and then: the finished days of Help topics to the control plane (help_topics.send), when sharing is on."""
        due = getattr(self, '_help_topics_at', 0)
        if time.monotonic() < due:
            return 0
        self._help_topics_at = time.monotonic() + self.HELP_TOPICS_SECONDS
        try:
            return help_topics.send(self.store.connect, self.fleet.relay.call)
        except Exception as error:  # the Network or the control plane is away: next time
            LOG.warning('help topics error=%s', type(error).__name__)
            return 0

    def error_reports_step(self):
        """Every ten minutes, over the Network: the errors counted since the last batch, as signatures (machine/error_feed.py).
        The names this Machine knows are taken out once more first."""
        def names():
            with self.store.connect() as db:
                return [name for name, _ in team_learnings.known_names(db, self.config)]
        try:
            return error_feed.send(self.store.connect, self.fleet.relay.call, names)
        except Exception as error:  # the Network or the control plane is away: next time
            LOG.warning('error reports error=%s', type(error).__name__)
            return 0

    def update_watch_step(self, every=3600):
        """About once an hour: whether the nightly update goes in (machine/update_watch.py). A failed one or a Machine
        behind brings the owner one to-do, closed once the update is in, and once per stretch a signature for each
        thing found goes to the error reports (when they are on). Works without the Network and on every platform."""
        if time.monotonic() < getattr(self, '_update_watch_at', 0):
            return None
        self._update_watch_at = time.monotonic() + every
        try:
            app = next_actions.app_dir(self.config)
            if update_watch.cut_off(self.config, app, timeutil.clock()):  # a power cut in the middle: its install runs now, not tonight
                LOG.info('update was cut off, so it runs again')
                service.start_soon(service.UPDATE_UNIT)
            found = update_watch.check(self.config, app, timeutil.clock())
            self.store.update_watch_card(own_notes_account(self.config), found)
            if (found or {}).get('status') == 'needs':
                with self.store.connect() as db:
                    for kind, message in update_watch.signatures(found):
                        key = f"{kind}:{found['key']}:{found['tried']}"
                        if error_feed.on(db) and error_feed.pref(db, 'update_' + kind) != key:
                            error_feed.record(db, 'service', kind, message, *update_watch.WHERE, None, self.store.code_version)
                            error_feed.set_pref(db, 'update_' + kind, key)
            return found
        except Exception as error:  # noqa: BLE001 - the next hour tries again; never stops the service
            LOG.info('update watch error=%s', type(error).__name__)
            return None

    def fact_ties_step(self, pass_=fact_ties, job='fact-ties'):
        """Start a one-time pass over the facts learned before (machine/people/fact_ties.py: loose facts tied to who they are about;
        machine/learning/history_untie.py: notes about the owner taken off someone's page), when it is due and the budget allows; it
        runs in its own thread. True when started."""
        running = getattr(self, 'fact_ties_thread', None)
        wait = model_reply.waiting(self, job)
        if running and running.is_alive() or wait.resting() or wait.spent(job):
            return False
        with self.store.connect() as db:
            if not pass_.due(db):
                return False
        if self.background_pause(job=job) or not self.background_spaced():
            return False
        self.background_started()
        self.fact_ties_thread = threading.Thread(target=self.fact_ties_run, kwargs={'pass_': pass_, 'job': job}, daemon=True, name=job)
        self.fact_ties_thread.start()
        return True

    def fact_ties_run(self, ask=None, pass_=fact_ties, job='fact-ties'):
        """The pass: what to ask in one short read, one small turn per batch outside any connection, then written together."""
        ask = ask or getattr(self, 'fact_ties_model', None)  # tests and the sandbox: (prompt) -> reply
        try:
            with self.store.connect() as db:
                state = pass_.prepare(db, self.store.own_config())
            model = None if ask or not state['batches'] else background_model(self.config)
            replies = []
            for batch in state['batches']:
                try:
                    replies.append(ask(batch['prompt']) if ask else model_service.run(
                        self.config, batch['prompt'], '/'.join(model) if model else None, timeout=pass_.TIMEOUT, purpose='fact_ties'))
                except help_chat.Unavailable:
                    replies.append(None)
                if pass_.read(replies[-1], batch) is None:
                    break  # a missing or malformed answer ends the try here: conclude counts it, the rest aren't paid for
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                found = pass_.conclude(db, state, replies)
            if found.get('renamed') and getattr(self, 'skills', None):
                self.skills.sync()  # machine/skills/learned_renames.py: the renamed skills' SKILL.md files say so too
        except Exception as error:  # noqa: BLE001 - a pass that fails is tried again later; nothing depends on it
            model_reply.waiting(self, job).failed([job], error)
            LOG.info('%s error=%s', pass_.__name__, type(error).__name__)
            return {'error': type(error).__name__}
        LOG.info('%s status=%s asked=%s found=%s', pass_.__name__, found.get('error') or 'ok', state['asked'], found)
        return found

    def signatures_step(self):
        """Reads some signatures (machine/people/signature_details.py), or, switched off, takes away what they gave, a few people a write."""
        with self.store.connect() as db:
            if not signature_details.on(db, self.config):
                signature_details.clear(db)
                return False
        return not backup.RUNNING.locked() and self.fact_ties_step(signature_details, 'signatures')

    def departures_step(self):
        """Reads what automatic replies say (machine/people/departures.py), or, switched off, takes away what they gave."""
        with self.store.connect() as db:
            if not departures.on(db, self.config):
                departures.clear(db)
                return False
        return not backup.RUNNING.locked() and self.fact_ties_step(departures, 'departures')

    def openclaw_records_step(self):
        """OpenClaw's own skills and the jobs routine_imports does not take, kept read-only as records, at most once a
        day (machine/routines/openclaw_records.py). Plain code, no model turn. A pass that fails is tried again the next day."""
        found = getattr(self, 'skills', None)
        if found is None:
            return None
        try:
            return openclaw_records.run(self.store.connect, self.config, found.workspace, self.routines_now().date(), self.routines_tz())
        except Exception as error:  # noqa: BLE001 - nothing depends on it; the next pass is a day away
            LOG.info('openclaw records error=%s', type(error).__name__)
            return None

    def calls_once_step(self):
        joined = joined_calls.join_doubled(self.store)
        if joined:
            LOG.info('calls joined=%d %s', sum(joined.values()), ' '.join(f'{k}={n}' for k, n in sorted(joined.items())))
            self.graph_later()

    def style_step(self):
        """Every ten minutes: a finished profile's channel lines fill voices still empty, and a draft the owner
        answered themselves instead of sending becomes a lesson for the next drafts, and that to-do closes by itself."""
        self.store.drop_wrong_answers_once()  # one time: lessons from a message that answered something else go (voices.answers)
        seeded, learned = self.store.seed_voices(), self.store.learn_sent_elsewhere()
        self.store.answered_elsewhere()
        self.store.imports_unquoted_once()  # one time: imported lines lose the quote marks around them (memory_import.parse)
        self.calls_once_step()  # one time: a call kept more than once becomes one (machine/app/joined_calls.py)
        self.store.name_links_once()  # one time: facts already learned are tied to the record they name (machine/people/fact_links.py)
        with self.store.connect() as db:
            facts_once.run(db)  # one time: facts saved again from the same words of the owner's are one (machine/learning/facts_once.py)
        with self.store.connect() as db:
            history_notes.plain_once(db)  # one time: old notes on what can't change no longer say they may have (machine/learning/history_notes.py)
        with self.store.connect() as db:  # one time: what a save on a merged page dropped unseen (machine/people/edits_apart.py)
            given = edits_apart.give_back_once(db, now())
        if given:
            LOG.info('merged pages given back count=%d', len(given))
            self.graph_later()
        if self.store.contacts_once():  # one time: contact details saved as facts go on the person's record (machine/people/contact_facts.py)
            self.graph_later()
        try:
            self.meeting_prep_step()  # a briefing to-do before a meeting (machine/briefings/prep.py): it has a deadline, so before every other background turn
        except Exception as error:
            LOG.warning('meeting prep step error=%s', type(error).__name__)
        if (self.config.get('review_worker') or {}).get('enabled'):  # read how they write from their own messages, now and then
            since = self.__dict__.get('workers_since')
            self.store.voice_study_due(starting=since is not None and time.monotonic() - since < VOICE_STUDY_AFTER)
            self.store.tune_due()  # keep learning from edits, dismissals, snoozes and chat corrections (machine/learning/loop.py)
            self.fact_ties_step(private_out, 'private-out')  # one time, first: private notes kept from their own messages go (machine/learning/private_out.py)
            self.fact_ties_step()  # one time, after the name pass: loose facts tied to who they are about (machine/people/fact_ties.py)
            self.fact_ties_step(history_untie, 'history-untie')  # one time: notes about the owner off the pages of whoever heard them
            if feature_flags.on(self.config, fact_sort.FLAG):
                self.fact_ties_step(fact_sort, 'facts-sorted')  # the facts on people's pages: all once, then the new ones, once a day at most
            self.signatures_step()  # contact details from the signatures under people's mails (machine/people/signature_details.py)
            self.departures_step()  # who left their organization, by their automatic reply (machine/people/departures.py)
            self.learned_step()  # what Do it runs handed in, checked by meaning before it becomes a skill (machine/skills/learned.py)
            self.fact_ties_step(learned_renames, 'learned-renames')  # one time: learned skills named before the naming rules get a plain name
            self.bring_in_step({'model': background_model})  # once a day at most: new lines in the owner's OpenClaw notes worth keeping (machine/learning/bring_in.py)
            self.notes_people_step({'model': background_model})  # facts kept from those notes: on who they are about, in the owner's words (machine/people/notes_people.py)
            self.history_notes_step({'model': background_model})  # once per connection, after its history is in: how the owner works, from their older email (machine/learning/history_notes.py)
            self.learn_older_step({'model': background_model})  # only after `assistant learn older`: more of their older messages, once (machine/learning/learn_older.py)
            self.missed_work_step({'owned': calendar_owned, 'bulk': bulk_kind, 'model': background_model})  # once a week: how many reviewed signals without a to-do needed one (machine/learning/missed_work.py)
            if self.fleet:  # learnings go to the team over the Network: without it there is nobody to offer them to
                self.store.learnings_due()
                self.team_votes_due()  # and other Machines' learnings come to be judged, when voting is on
                self.fleet_learn_due()  # and team learnings from team conversations, in a Standard Work Fleet
        booking_link.make_ready(self)  # the owner's own booking link, found beside this so no draft waits for it (machine/app/booking_link.py)
        self.openclaw_records_step()  # once a day at most: OpenClaw's own skills and jobs, kept as records (machine/routines/openclaw_records.py)
        self.chatgpt_own_step()  # The Machine's own ChatGPT sign-in: renewed when unused for a week, and tried (machine/app/chatgpt_own.py)
        self.update_watch_step()  # once an hour: a nightly update that failed or a Machine behind (machine/update_watch.py)
        if self.fleet:
            self.learnings_take_back()  # sent, and made from a note found too private since
            self.learnings_auto_send()  # Send learnings automatically: a batch that couldn't get through yet
            self.help_topics_send()  # what Help was asked, as topics (help_topics.py)
            self.error_reports_step()
            self.pacing_send()  # how often background work paced, counts only (machine/upkeep/pacing.py)
        self.apply_skill_clusters()  # a Create skill tapped on Telegram
        self.summary_step()  # people's summaries, when their evidence changed (machine/people/person_summary.py)
        self.about_step()  # project descriptions, when their evidence changed (machine/projects/about.py)
        self.stall_step()  # once a week: a next step for a few projects that went quiet with nothing on them (machine/projects/stall.py)
        self.opportunity_step()  # once a week, when turned on: work that only shows across separate threads (machine/routines/opportunities.py)
        try:
            self.goals_step()  # a weekly goal from the owner's own words (machine/routines/goals.py)
        except Exception as error:
            LOG.warning('goals step error=%s', type(error).__name__)
        try:
            self.experiments_step()  # experiments on goals: proposals closed or grown old (machine/experiments)
        except Exception as error:
            LOG.warning('experiments step error=%s', type(error).__name__)
        self.meeting_prep_late_step()  # briefings in an older format, written again (machine/briefings/prep.py)
        self.meeting_notes_step()  # The Machine's own notes of a meeting whose notes or transcript arrived (machine/briefings/writer.py)
        self.trip_extract_step()  # booking mail without structured data, read by a small model call (machine/app/trips.py)
        self.school_read_step()  # mail from a school, daycare, club or camp that names a day, read in one call (machine/app/school_days.py)
        self.school_todo_step()
        self.admin_step()  # purchases, subscriptions and utilities read from mail, with `admin` on (machine/app/admin.py)
        self.trip_notes_step()  # trips and events from booking and ticket mail, plain code (machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py)
        finding_steps.step(self)  # the look back, what follows from a change, work to take over: each behind its flag (machine/routines/finding_steps.py)
        if seeded or learned:
            LOG.info('style learned voices=%s replies=%s', seeded, learned)

    def expire_step(self, every=30):
        """To-dos whose moment passed close by themselves (Store.expire_passed), about every half minute; Intercom to-dos a
        teammate took (Store.close_taken_intercom) or the team closed or answered there (Store.close_handled_intercom), and
        ones that have looked done for a day (Store.close_looks_done),
        about every five minutes, the first time right after a start."""
        if time.monotonic() - self.__dict__.get('expired_swept', -every) < every:
            return
        self.expired_swept = time.monotonic()
        self.store.expire_passed()
        if time.monotonic() - self.__dict__.get('intercom_swept', -300) >= 300:  # a teammate took it: within five minutes
            self.intercom_swept = time.monotonic()
            self.store.close_taken_intercom()
            self.store.close_handled_intercom()
            self.store.close_done_notion()  # a task assigned to the owner that Notion shows done
            self.store.close_done_linear()  # an issue Linear shows done
            self.task_sync_step()  # the owner's tasks in a task app that matter now, and what they did there (machine/app/task_sync.py)
            self.store.close_looks_done()
            speed_days.keep(self.store.connect)  # how fast its own work went, for the health report
            fast_paths.told(self.store.connect)  # yesterday's quick ways to a draft, a line each
            event_counts.save(self.store.connect)  # the messages counted, for the next start's first list

    def thread_snooze_step(self,gmail=None):
        """Archive a replied thread under a label, then return it to the inbox when due."""
        with self.store.connect() as db:
            row=db.execute("SELECT t.*,j.message_id sent_message_id,j.payload,j.revision,j.suggestion_id,s.due,s.due_at FROM thread_snoozes t LEFT JOIN action_jobs j ON j.id=t.job_id LEFT JOIN suggestions s ON s.id=j.suggestion_id WHERE (t.status IN ('queued','restore') OR (t.status='snoozed' AND t.until<=?)) AND (t.retry_at IS NULL OR t.retry_at<=?) ORDER BY t.created_at LIMIT 1",(now(),now())).fetchone()
            if row and row['status']=='snoozed':
                later=db.execute("SELECT max(until) FROM thread_snoozes WHERE account_id=? AND thread_id=? AND status IN ('queued','snoozed') AND until>?",(row['account_id'],row['thread_id'],now())).fetchone()[0]
                # A later reply's own snooze keeps the thread away longer, never past this one's deadline (hide_until)
                due=deadline_of(row,json.loads(row['payload'] or '{}')) if later else (None,None)
                end=deadline_end(*due)
                if later and not (end and dt.datetime.fromisoformat(row['created_at'])<end<=dt.datetime.fromisoformat(later)):
                    db.execute('UPDATE thread_snoozes SET until=? WHERE job_id=?',(later,row['job_id']))
                    return
        if not row:return
        checking=next_actions.snooze_send_status(row['status'],row['account_id'],self.config.get('accounts',[]))=='confirming'
        if not any(a['id']==row['account_id'] for a in self.config.get('accounts',[])):
            # Its connection was removed: there is no mailbox left to move the thread in. Close it, so it stops retrying.
            with self.store.connect() as db:
                db.execute("UPDATE thread_snoozes SET status='account_removed',error=NULL,retry_at=NULL,updated_at=? WHERE job_id=?",(now(),row['job_id']))
            return
        account=next(a for a in self.config['accounts'] if a['id']==row['account_id'])
        if not next_actions.moves_threads(account,row['operation']):
            # A mailbox this can't move threads in (IMAP; Outlook for an Inbox choice): the choice stays in The Machine only.
            with self.store.connect() as db:
                db.execute("UPDATE thread_snoozes SET status='not_moved',error=NULL,retry_at=NULL,updated_at=? WHERE job_id=?",(now(),row['job_id']))
            return
        gmail=gmail or next_actions.ThreadSnooze(self.config,credential,gog_read)
        try:
            if row['status']=='restore':
                status=gmail.inbox_restore(row['account_id'],row['thread_id'])
            elif row['status']=='queued':
                if row['operation'] and (row['operation']!='snoozed' or row['until']>now()):
                    status=gmail.inbox_move(row['account_id'],row['thread_id'],row['anchor'],row['operation'])
                elif row['until']<=now():status='returned'  # Too late to snooze; leave the thread alone.
                else:status=gmail.snooze(row['account_id'],row['thread_id'],row['sent_message_id'])
            else:status=gmail.wake(row['account_id'],row['thread_id'])
            if status=='sending':  # Outlook accepted the request, but the sent copy isn't visible yet.
                if dt.datetime.fromisoformat(now())-dt.datetime.fromisoformat(row['created_at'])<SNOOZE_SENDING_GRACE:
                    with self.store.connect() as db:
                        db.execute('UPDATE thread_snoozes SET retry_at=?,updated_at=? WHERE job_id=?',
                                   ((dt.datetime.fromisoformat(now())+dt.timedelta(minutes=1)).isoformat(),now(),row['job_id']))
                    return
                status='send_unconfirmed'
            outlook=next((a for a in self.config.get('accounts',[]) if a['id']==row['account_id'] and a.get('service')=='outlook'),None)
            error={'no_permission':'Outlook can’t move this thread yet: connect the account again with sending on.' if outlook else 'Gmail can’t move this thread yet: the account needs the modify permission.'}.get(status)
            with self.store.connect() as db:
                if row['operation']:
                    from machine.store.thread_snoozes import inbox_result
                    db.execute('BEGIN IMMEDIATE')
                    status = inbox_result(db, row['job_id'], status, now())
                db.execute('UPDATE thread_snoozes SET status=?,error=?,retry_at=NULL,updated_at=? WHERE job_id=?',
                           ('failed' if error else status,error,now(),row['job_id']))
                if status=='returned' and not row['operation']:
                    # Other Outlook replies still need their own confirmation before their to-dos can close.
                    db.execute("UPDATE thread_snoozes SET status='returned',error=NULL,retry_at=NULL,updated_at=? WHERE account_id=? AND thread_id=? AND (status='snoozed' OR (status='queued' AND ?))",(now(),row['account_id'],row['thread_id'],not outlook))
                if checking:
                    self.finish_snoozed_reply(db,row,status)
        except Exception as error:
            # Retry with backoff; a thread that can't come back stays labeled in Gmail.
            attempts=row['attempts']+1
            status=row['status'] if attempts<12 or row['status']=='snoozed' else 'failed'
            with self.store.connect() as db:
                db.execute('UPDATE thread_snoozes SET attempts=?,error=?,retry_at=?,status=?,updated_at=? WHERE job_id=?',
                           (attempts,type(error).__name__,(dt.datetime.fromisoformat(now())+dt.timedelta(minutes=min(5*2**attempts,360))).isoformat(),
                            status,now(),row['job_id']))
                if checking and status=='failed':
                    self.finish_snoozed_reply(db,row,status)
            # Outlook or Gmail failing for a moment (a 5xx, a timeout) is retried here, not a bug in this code: a warning,
            # like a sync's, so it doesn't reach the error reports. Our own errors, and a snooze that gave up, stay errors.
            outside=fault_origin(error) and status!='failed'
            (LOG.warning if outside else LOG.error)('thread snooze status=%s error=%s',row['status'],type(error).__name__)

    def finish_snoozed_reply(self, db, row, status):
        current=db.execute('SELECT next_action FROM suggestions WHERE id=?',(row['suggestion_id'],)).fetchone()
        if not current or not next_actions.selected(current['next_action'],row['revision']):
            return
        if status!='send_unconfirmed':
            settle_sent(self.store,db,row['suggestion_id'],row['job_id'],next_actions.label(json.loads(row['payload'])))
        refresh_card(db,row['suggestion_id'])

    def follow_config(self):
        """Settings in LIVE_CONFIG that changed in config.json since the last look (the hosting agent's reviews on, while
        the first look runs) apply at once, without a restart. Best effort: an unreadable file changes nothing."""
        path = getattr(self, 'config_path', None)
        if not path:
            return False
        # One look at a time (the review worker's, setup's ask). Its own lock: retire_account takes an account's sync
        # lock and then config_following, as a Disconnect does, so this never holds config_following while it waits.
        with self.__dict__.setdefault('config_follow', threading.Lock()):
            try:
                stamp = path.stat().st_mtime_ns
                if stamp == getattr(self, 'config_stamp', None):
                    return False
                if getattr(self, 'config_stamp', None) is None:
                    self.config_stamp = stamp
                    return False  # what the app started with
                saved = google_api.upgrade(json.loads(path.read_text()))  # in the form the running config has (App start)
            except (OSError, ValueError):
                return False  # a file being written: the next look reads it again
            changed = False
            for key in LIVE_CONFIG:
                if isinstance(saved, dict) and key in saved and saved[key] != self.config.get(key):
                    self.config[key] = saved[key]
                    changed = True
            if changed:
                LOG.info('settings applied without a restart: %s', ','.join(LIVE_CONFIG))
            engine = [key for key in LIVE_ENGINE if isinstance(saved, dict) and saved.get(key) != self.config.get(key)]
            for key in engine:
                if key in saved:
                    self.config[key] = saved[key]
                else:
                    self.config.pop(key, None)
            if engine:
                LOG.info('settings applied without a restart: %s', ','.join(engine))
                changed = True
            found = live_changes(self.config, saved)
            if found and any(found[:3]):
                if not self.swap_accounts(saved, *found):
                    return changed  # the same file is looked at again next time
                changed = True
            self.config_stamp = stamp
            return changed

    def stop_all(self):
        self.stop.set()
        wake = getattr(self, 'review_wake', None)
        if wake is not None:
            wake.set()
        self.wake_replies()
        self.bot_wake().set()
        if there := self.__dict__.get('_show_there'):
            there.wake()  # the looks it holds (show_there.wait)
        for wake in list(getattr(self, 'collector_wakes', {}).values()):
            wake.set()  # a collector resting till its next read stops now too
        if self.__dict__.get('fleet_stop') is not None:
            self.fleet_stop.set()

    def protection_now(self, config):
        """What the Store does with message protection at this start: on unless config.json says false. A change to an
        existing database (an upgrade that turns it on by default, say) waits while a review, preparation or profile
        turn runs, so none is cut off: the app starts as it was and restarts itself once they are done
        (`protection_waiter`). The change itself keeps a copy until it checks out (Store.message_protection)."""
        self.protection_waits = False
        want = message_seal.wanted(config)
        sealed, _ = message_seal.state(config['database'])
        if sealed is None or sealed == want:
            return want
        running = message_seal.work_running(config['database'])
        if running == 0:
            return want
        self.protection_waits = True
        LOG.info('message contents will be %s once The Machine is idle (%s running)', 'sealed' if want else 'opened',
                 running if running is not None else 'unknown')
        return None

    def protection_waiter(self, every=30):
        """Restart once nothing runs, so the next start seals (or opens) the database with nothing cut off."""
        while not self.stop.wait(every):
            if message_seal.work_running(self.config['database']) == 0:
                if restart_self():
                    LOG.info('idle: restarting to apply message protection')
                else:
                    LOG.info('idle: message protection applies at the next start')
                return
