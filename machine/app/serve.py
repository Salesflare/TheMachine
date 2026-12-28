"""The service itself: serve() starts every worker, the collectors and the loopback web server (machine/web/handler.py)
and runs until stopped; packed_page keeps the dashboard page compressed once per page and coding. Moved out of
assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
from pathlib import Path
import signal
import sqlite3
import sys
import threading
import time

from machine import abilities, openclaw_off
from machine.agents import jobs as agent_jobs
from machine.setup import browser_login
import dashboard_parts
from machine.search import embeddings, newest
from machine import error_feed
from machine import grant_history
from machine.actions import DASHBOARD_ACTIONS
from machine.app import telegram_taps
from machine import browser_control, browser_exit, peak_work, speed_days
from machine.browser import AGENT_DB
from machine.config import LOG
from machine.delivery import telegram_bot
from machine.model_usage import node_bin
from machine.runs import preparation_state
from machine.store import kinds_held, review_requeue
from machine.store.views import DONE_FIRST
from machine.faults import watch_faults
from machine.web import loopback
from machine.web.handler import make_handler
from machine.web.serving import compress_body
from machine.fleet import same_account, shared_connectors
from machine import work_removal


# Compressed pages and scripts kept (packed_page): a page, its main script and each LAZY group's file, twice over (a
# coding or two, a page or two), about 0.8 MB each time. Counted from LAZY: a fixed number fell one short when a group
# was added, and since the least recently used goes first, a load then pushed out each file just before it was asked for.
PACKED_KEEP = 2 * (len(dashboard_parts.LAZY) + 2)

FIRST_LIST = 10  # seconds what carries out a press waits at most for the first to-do list after a start (App.first_list)
FIRST_LIST_SLOW = 5  # seconds: a first list that took longer is in the log
WHOLE_LIST = 60  # and everything else (App.start_workers)
PAGES_FIRST = 120  # seconds since the start that what nobody waits for lets the pages go first, at most (App.pages_first)
PAGES_QUIET = 15  # and it starts sooner when no page asked anything for this long

# How long a busy thread keeps Python's one lock while another waits for it. A request gives the lock back at each of its
# hundreds of database reads and then waited out a whole turn of a busy background thread (Python's own: 5 ms), so a
# to-do list of half a second took ten beside one. Shorter turns cost the background work nothing measurable.
TURN_SECONDS = 0.001


class ServeApp:
    ACTIONS = {'client_error': 'client_error_action'}

    def packed_page(self, etag, coding, page):
        """The dashboard page compressed in `coding`, made once per page (its ETag) and coding: the best compression,
        since it goes to every device opening the app. Also its main script and each group of parts that loads later
        (machine/web/serving.py dashboard_bytes, one per dashboard_parts.LAZY group): enough kept for all of them in a coding or two, a page or
        two, so a fresh page's files are never compressed again (with 6, they pushed each other out on every load)."""
        key = (etag, coding)
        with self._packed_lock:
            if key in self._packed:
                self._packed[key] = self._packed.pop(key)  # the least recently used goes first
                return coding, self._packed[key]
        data = compress_body(page, coding, best=True)
        with self._packed_lock:
            self._packed[key] = data
            while len(self._packed) > PACKED_KEEP:
                self._packed.pop(next(iter(self._packed)))
        return coding, data

    def serve(self):
        app = self
        self._packed, self._packed_lock = {}, threading.Lock()
        try:  # saved sign-ins kept with a key of their own (or opened by an import) go over to the message key, and
            # one sign-in per site becomes accounts per site (the older file stays as the backup)
            if browser_login.LoginStore(Path(self.config['database']).expanduser().parent).migrate():
                LOG.info('saved sign-ins moved: message key and accounts per site')
        except Exception as error:  # they stay as they were; the next start tries again
            LOG.warning('saved sign-ins not moved to the message key: %s', type(error).__name__)

        self.own_ai_tidy()
        Handler = make_handler(app)

        reply_workers = []
        with self.store.keep_open():
            try:
                with loopback.Server(('127.0.0.1', self.config.get('port', 8787)), Handler) as server:
                    self._serve(server, reply_workers)
            finally:
                # A caller can set stop directly, and startup or request handling can raise. Wake idle lanes on every exit.
                self.stop_all()
                peak_work.stop()
                for worker in reply_workers:
                    worker.join()

    def _serve(self, server, reply_workers):
        sys.setswitchinterval(TURN_SECONDS)
        peak_work.start(self.config.get('database'))  # before the workers
        # the browser's way out through the owner's computer, while browser_exit is on (machine/browser_exit.py)
        if self.config.get('browser_exit'):
            browser_exit.start(self.config, Path(self.config['database']).expanduser().parent)
        # the browser tool's switch: the Machine's own browser, or the owner's Chrome (machine/browser_control.py)
        if self.config.get('browser_control', True):
            browser_control.start(self.config)
        watch_faults(self.store)
        if getattr(self, 'agents', None):
            self.agents.version = self.store.code_version  # failed jobs in the error reports carry it
            try:
                self.agents.recover()  # a job that ran when the service stopped, or one still waiting for a slot
            except Exception as error:  # noqa: BLE001 - never stops the service
                LOG.error('agent jobs recover error=%s', type(error).__name__)
            if getattr(self, 'fleet', None) and not self.config.get('manage_url') and agent_jobs.find('codex'):
                # Paired with the owner's account on their own computer: Codex jobs their hosted Machine hands here
                # (Where Codex runs: On my computer) run with this computer's own Codex (agent_remote.serve)
                from machine.agents import remote as agent_remote
                threading.Thread(target=agent_remote.serve, args=(self.agents, self.stop), daemon=True, name='agent-serve').start()
        if getattr(self, 'skills', None):
            self.skills.sync()  # the workspace has the skills that are on, also after edits made while this was off
        signal.signal(signal.SIGTERM, lambda *_: self.stop_all())
        signal.signal(signal.SIGINT, lambda *_: self.stop_all())
        try:  # a work removal that was going on: what a sync stored meanwhile goes too; old safety copies go
            if work_removal.settle(self.config, self.store):
                self.graph_dirty.set()
            work_removal.prune(self.config)
        except Exception as error:  # noqa: BLE001 - never stops the service
            LOG.error('work removal settle error=%s', type(error).__name__)
        try:  # permissions changed with no writer telling (config.json edited by hand): recorded as found (machine/grant_history.py)
            grant_history.reconcile(self.store.connect, self.config)
        except Exception as error:  # noqa: BLE001 - a record only: never stops the service
            LOG.error('grant history reconcile error=%s', type(error).__name__)
        try:  # a Fleet-shared Intercom or Stripe the owner also connected themselves: one reader, its messages kept once
            shared_connectors.merge_covered(self.config['accounts'], self.store)
        except Exception as error:  # noqa: BLE001 - never stops the service; the next start tries again
            LOG.error('shared connector merge error=%s', type(error).__name__)
        try:  # one account connected twice from before a sign-in renewed the one that was here
            same_account.join_doubles(self)
        except Exception as error:  # noqa: BLE001 - as above
            LOG.error('double connection join error=%s', type(error).__name__)
        # The running service checks on its Machine turns through one long-running helper (run_status.py); an App
        # made elsewhere (tests, tools) runs the program for each check, as before.
        self.status_helper = True
        self.prep_apart = True  # each start on its own thread, a press looked at right away (prep_starts.py)
        self.ready_ahead = True  # what an opened to-do's Do it needs is read ahead (prep_context.py)
        accounts, fleet = self.config['accounts'], getattr(self, 'fleet', None)  # one connected or paired from here on starts its own
        if fleet:
            self.fleet_stop = threading.Event()  # set by Unpair (fleet_drop) and when the service stops
        # Pages are answered from here on: what works in the background starts beside that (start_workers)
        failed = []

        def start():
            try:
                self.start_workers(reply_workers, accounts, fleet)
            except BaseException as error:  # noqa: BLE001 - raised below, as when a start failed before the first page
                failed.append(error)
                self.stop_all()
        starting = threading.Thread(target=start, name='starting', daemon=True)
        starting.start()
        server.timeout = 1
        LOG.info('service started; loopback only; accounts=%d', len(self.config['accounts']))
        try:
            while not self.stop.is_set():
                server.handle_request()
        finally:
            self.stop_all()
            starting.join()  # it starts no more by now, and serve() waits for the reply workers it started
        if failed:
            raise failed[0]

    def start_workers(self, reply_workers, accounts, fleet):
        """What works in the background, after the to-do list for the first page. On a thread of its own, so a page is
        answered meanwhile: with many accounts the starts alone took 5 s, beside everything that had started already.
        What sends and runs what the owner pressed waits FIRST_LIST seconds for that list at most. The rest waits longer:
        started beside a list that was not ready yet, it made a list of some ten seconds take over a minute. What nobody
        waits for starts last, after the pages (pages_first)."""
        self.workers_since = time.monotonic()
        self.presses_resume()  # a press the last stop cut off (presses.py)
        began = time.monotonic()
        made = self.first_list()
        threading.Thread(target=self.delivery_worker, daemon=True).start()
        if openclaw_off.unused(self.config) and telegram_bot.direct(self.config) and not telegram_bot.reads(self.config):
            threading.Thread(target=self.telegram_links, name='telegram-links', daemon=True).start()
        if telegram_bot.reads(self.config):  # The Machine's own bot, or OpenClaw's without it
            threading.Thread(target=telegram_taps.listen, args=(self,), name='telegram', daemon=True).start()
        threading.Thread(target=self.preparation_press_worker, name='preparation-press', daemon=True).start()
        threading.Thread(target=self.action_worker, daemon=True).start()
        for lane in self.reply_wakes:
            name = 'approved-replies' if lane is True else 'approved-' + lane
            worker = threading.Thread(target=self.reply_worker, args=(lane,), daemon=True, name=name)
            worker.start()
            reply_workers.append(worker)
        self.list_wait(made, began + WHOLE_LIST)
        threading.Thread(target=self.late_indexes, name='late-indexes', daemon=True).start()
        threading.Thread(target=self.programs_ready, name='start-answers', daemon=True).start()  # so the first press doesn't wait for a program
        self.watch_first_look()
        for account in accounts:
            if shared_connectors.covered_by(accounts, account):
                continue  # it rests while the owner's own connection reads that workspace (its card says so)
            # Brings in signals off (machine/abilities.py): no sync; a Docs connection still checks what it may do, now and then
            threading.Thread(target=self.collector if abilities.signals_on(account) else self.ability_checker, args=(account,),
                             daemon=True).start()
        from machine.sources import coding_chats
        if any(coding_chats.enabled(self.config, tool) for tool in coding_chats.SERVICES):
            threading.Thread(target=coding_chats.collect, args=(self,), name='coding-chats', daemon=True).start()
        threading.Thread(target=self.live_arrival_worker, name='live-arrival', daemon=True).start()  # chats within seconds
        threading.Thread(target=self.preparation_worker, daemon=True).start()
        threading.Thread(target=self.voice_warm_worker, name='voice-warm', daemon=True).start()
        # each routine template's part of the start, never stopping it (an older Import birthdays from Facebook to-do: the
        # friends nobody in the Graph has, read once in the background)
        self.routine_templates_start()
        try:  # once: messages whose to-do save failed before the fix of 2026-11-07 go back to the review (review_requeue.py)
            back = review_requeue.requeue(self.store, AGENT_DB, node_bin(self.config))
            if back:
                LOG.info('Sent %d message(s) whose to-do save had failed back to the review', back)
        except Exception as error:  # noqa: BLE001 - never stops the service; the next start tries again
            LOG.error('failed saves requeue error=%s', type(error).__name__)
        threading.Thread(target=self.review_worker, daemon=True).start()
        paired = fleet and getattr(self, 'fleet', None) is fleet  # else unpaired (and paired again) while this started
        if paired:
            threading.Thread(target=fleet.run, args=(self.fleet_stop,), daemon=True).start()
            self.ai_reach_start(self.fleet_stop)
        threading.Thread(target=self.ai_events_worker, name='ai-events', daemon=True).start()  # MCP Events (machine/ai_events.py)
        threading.Thread(target=self.bot_worker, name='bot', daemon=True).start()  # messages to the bot (machine/app/bot.py); idle while off
        threading.Thread(target=self.model_usage_worker, daemon=True).start()
        if paired:
            threading.Thread(target=self.bug_queue_worker, name='bug-queue', daemon=True).start()
        self.meeting_write_resume()  # The Machine's meeting notes that were going when the service stopped
        self.gbrain_start()  # GBrain (machine/knowledge/gbrain.py): only when the owner turned it on
        threading.Thread(target=self.claude_trial_worker, name='claude-trial', daemon=True).start()  # a Claude plan proves itself to our own engine; idle while own_loop is off
        threading.Thread(target=self.model_trial_worker, name='model-trial', daemon=True).start()  # an unchecked model proves itself; idle unless our engine is the default
        threading.Thread(target=self.mail_wake_worker, name='mail-wake', daemon=True).start()  # Outlook new-mail wakes (machine/fleet/mail_wake.py)
        threading.Thread(target=self.linkedin_sequences_worker, name='linkedin-sequences', daemon=True).start()  # linkedin_sequences.py
        threading.Thread(target=self.recurring_worker, name='recurring', daemon=True).start()  # recurring to-dos (machine/app/recurring.py)
        threading.Thread(target=self.routines_worker, name='routines', daemon=True).start()  # routines (machine/app/routines.py)
        if getattr(self, 'protection_waits', False):
            threading.Thread(target=self.protection_waiter, daemon=True).start()
        self.pages_first()
        if self.stop.is_set():
            return
        threading.Thread(target=self.whatsapp_photo_worker, name='whatsapp-photos', daemon=True).start()
        threading.Thread(target=self.follow_worker, name='follow', daemon=True).start()
        threading.Thread(target=self.graph_worker, daemon=True).start()
        threading.Thread(target=self.retention_worker, daemon=True).start()
        threading.Thread(target=self.grant_sweep_worker, name='grant-sweep', daemon=True).start()  # sign-ins no connection uses
        threading.Thread(target=self.plain_keys_worker, name='plain-keys', daemon=True).start()  # once (machine/store/plain_keys.py)
        threading.Thread(target=self.run_import_worker, name='run-import', daemon=True).start()  # once (machine/runs/run_import.py)
        threading.Thread(target=self.result_files_worker, name='result-files', daemon=True).start()  # once (machine/runs/result_files.py)
        threading.Thread(target=self.history_worker, name='history', daemon=True).start()  # older messages, as history (machine/app/history.py)
        if getattr(self, 'skills', None) and self.skills.catalog:  # what OpenClaw has, for Learning > Skills and skill hints
            threading.Thread(target=self.skills.catalog.worker, args=(self.stop,), daemon=True).start()
        if self.makes_vectors():
            threading.Thread(target=self.embedding_worker, daemon=True).start()
        threading.Thread(target=self.recall_worker, name='recall', daemon=True).start()  # for memory_search of our own engine; idle while own_loop is off
        # Always: photos and facts from the owner's own connections need no look-up service (its steps skip themselves).
        threading.Thread(target=self.enrichment_worker, daemon=True).start()
        threading.Thread(target=self.linkedin_connections_worker, name='linkedin-connections', daemon=True).start()  # machine/people/linkedin_connections.py

    def pages_first(self):
        """After a start, until no page asked anything for PAGES_QUIET seconds, PAGES_FIRST at most: whoever opened one
        then waited 5 to 23 s for each beside the first round of everything that works in the background. Not before the
        first look is done: a new owner is on a page waiting for just that work."""
        end = self.workers_since + PAGES_FIRST
        try:
            with self.store.connect() as db:
                if not self.store.first_magic_done(db):
                    return
        except sqlite3.Error:
            return
        while time.monotonic() < min(end, self.__dict__.get('page_asked', float('-inf')) + PAGES_QUIET) and not self.stop.wait(0.5):
            pass

    def late_indexes(self):
        """What an update brings that reads a table that can be large: made while pages are answered."""
        try:
            preparation_state.calls_index(self.store.connect)
            kinds_held.fill(self.store.connect)
            newest.late(self.store.connect)
            if embeddings.settings(self.config):
                embeddings.left_indexes(self.store.connect)
        except sqlite3.Error as error:  # a busy or full disk: the next start makes it
            LOG.warning('index not made error=%s', type(error).__name__)

    def first_list(self):
        """The to-do list for the first page, made before the workers start: right after a restart every open page asks for
        it, and beside some fifty threads that all begin at once it took 10 to 30 s on a Machine with a lot of data,
        where alone it takes a few. Waits for it FIRST_LIST seconds at most; the event it returns is set once it is made."""
        def make():
            began, cpu = time.monotonic(), time.thread_time()
            try:
                self.status_kept(DONE_FIRST)
                self.status_quality()  # and the figures that go with the first answer
                speed_days.note('first_list', time.monotonic() - began)  # each start's, for the hosted health report
            except Exception as error:  # noqa: BLE001 - the first page has it built then, as before
                LOG.error('first to-do list error=%s', type(error).__name__)
            finally:
                made.set()
                if time.monotonic() - began > FIRST_LIST_SLOW:
                    LOG.info('first to-do list slow seconds=%.1f cpu=%.1f', time.monotonic() - began, time.thread_time() - cpu)
        made, end = threading.Event(), time.monotonic() + FIRST_LIST
        threading.Thread(target=make, name='first-list', daemon=True).start()
        self.list_wait(made, end)
        return made

    def list_wait(self, made, end):
        while not made.wait(0.2) and time.monotonic() < end and not self.stop.is_set():
            pass

    def client_error_action(self, name, args, owner_dashboard=False):
        # the dashboard's own errors, as signatures for the error reports (machine/error_feed.py)
        with self.store.connect() as db:
            return {'ok': True, 'counted': error_feed.record_client(db, args.get('errors'), self.store.code_version, DASHBOARD_ACTIONS)}
