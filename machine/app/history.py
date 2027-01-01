"""History backfill in the service: older WhatsApp, Slack and Teams messages, email, meetings and Notion pages brought
in slowly in the background, as history only (machine/store/history.py has the line between history and signal). A
mixin of assistant.App (APP_MIXINS); the source readers come from App.HISTORY_SOURCES (Gmail, Calendar and WhatsApp
stay in assistant.py; Slack reads through its collector's own client, Teams and Notion through their connectors'
history_page).

When it runs: only after the first look ended, never while a review, a first import or a sync read runs, with room on
the disk and in memory, at the lowest CPU and disk priority, one small step at a time (STEP_GAP_SECONDS apart), so
setup, Connected and the first to-dos never wait for it. Every Machine starts it by itself after an update; each step
saves where it got, so a restart goes on from there. No model reads what it brings in here; once a mailbox's history is
in, machine/learning/history_notes.py reads the owner's own mail in it once, for how they work. Every other step (each one with history
off) reads email files instead, new mail's and older mail's (machine/search/attachment_passages.py), under the same holds."""
import contextlib
import datetime as dt
import http.client
import json
import logging
import os
from pathlib import Path
import random
import re
import shutil
import sqlite3
import threading
import time

from machine import abilities, feature_flags, hosted_load
from machine.app.admin_reading import GIVE_WAY
from machine.search import embed_pace
from machine.child_oom import lowest_priority
from machine.search import attachment_passages
from machine import peak_work
from machine.meetings import bookings
from machine.people import bounces
from machine.todos import check_now
from machine.sources import doc_pages, gog_docs
from machine.search import asked_vectors, embeddings, local
from machine.graph import core as graph
from machine.knowledge import trip_notes
from machine.routines import look_further
from machine.store import findings, graph_history
from machine.store import history, look_back, mail_met, mail_spacing
from machine.owner_error import OwnerError
from machine.store.facts import FACT_VECTOR_BATCH
from machine.timing import StepCpu
from machine.sources.salesflare import Salesflare, salesflare_confirm, salesflare_reread_email
from machine.people import bounce_backfill
from machine.sources import read_gaps, signal_chats, telegram
from machine.sources.exclusions import routine_rules
from machine.sources.gmail import past
from machine.sources.rows import SKIPPED, Skips
from machine.sources.whatsapp import ONE_SECOND, page_rows
from machine.sources.reading import SourceError, rate_limited, upstream_busy
from machine.sources.slack import WAKE, slack_ask, slack_deleted
from timeutil import local_tz, now
from machine import todo_areas

LOG = logging.getLogger('personal-assistant')

STEP_GAP_SECONDS = 20  # between two steps; a step is one small page from one source
WAIT_SECONDS = 300  # after a step found a reason to wait
MAIL_MET_SECONDS = 5  # at a step: two million messages are in within a few hours
SHORT_WAITS = {'first_look', 'review', 'first_import', 'sync', 'run'}  # over soon: tried again after STEP_GAP_SECONDS, so steps slot in between them
LEAD_LIST, LEAD_MAILS = 100, 60  # history_lead: ids a list gives, and messages after which a step ends
MAIL_PAGE = 20  # messages per mail step: one list call and at most this many reads, far inside Gmail's and Graph's limits
IMAP_STRETCHES = (30, 90, 180, 365)  # days: an IMAP walk ends one before it starts the next (imap_stretch)
MAIL_SPACING_PAGE = 8  # one profile and up to eight full reads; IMAP and the CRM have one message per step
MAIL_SPACING_DAYS = 30  # do these before the ordinary history walk; older mail takes the gaps after it
MONTH_MAIL, MONTH_SECONDS = 200, 60  # history_month reads at most this many messages, for at most this long
CALENDAR_PAGE = 100
WHATSAPP_DAYS = 7  # one local read of the WhatsApp store per step covers this many days
WHATSAPP_LIMIT = 1000  # wacli's most rows per read: a fuller window is split
# Room on the data disk (free_disk): never under FREE_DISK_BYTES; a tenth of the disk on a small one, but never more
# than FREE_DISK_ENOUGH (a tenth of a big disk is far more than history ever writes); and DATABASE_HEADROOM times the
# database, so the database can still double while SQLite rewrites it (a VACUUM or a table rebuild needs a full copy).
FREE_DISK_BYTES = 2 * 1024 ** 3
FREE_DISK_SHARE = 0.10
FREE_DISK_ENOUGH = 5 * 1024 ** 3
DATABASE_HEADROOM = 2
FREE_MEMORY_BYTES = 500 * 1024 ** 2  # pauses with less memory available (a hosted Machine has 3.8 GB)
# The program for search by meaning leaves this much, or a quarter of the computer's memory where that is less (never under FREE_MEMORY_BYTES)
PROGRAM_MEMORY_BYTES = 800 * 1024 ** 2
IMAP_CUT = 2500  # an IMAP history that kept fewer rows was never cut at 5,000 messages a folder
MESSAGE_TRIES = 5  # how often one older message the service fails on is tried, an hour or more apart, before the walk goes on
ERROR_WAIT_DAYS = 1 / 24  # a connection whose step failed waits an hour, the others go on
FIRST_LOOK_GRACE = dt.timedelta(days=1)  # a Machine from before the first look: history waits this long after its first read
RATE_LIMIT_REST = 1800  # seconds all history work rests after a 429 or quota answer to it
LIVE_LIMIT_WINDOW = dt.timedelta(minutes=30)  # a live sync's 429 this recent holds history back too
HISTORY_WRITE = 4  # history events per write transaction (history_keep): its write lock is held seconds at most, not a page's worth
HISTORY_YIELD = 0.15  # seconds between those transactions: longer than SQLite's longest busy-wait sleep (100 ms), so a waiting writer gets in
EMBED_BATCH = 8  # history events per embedding request: small, so a live one never waits long behind it
WARM_DAYS = 7  # the vectors are read in after a start where someone searched by meaning this recently (warm_search_step)
EMBED_AHEAD = 400  # how many history messages are looked up at once: finding the next ones passes every one that is done
# With the program on this computer (`meaning_search`): fewer at a time, so it is out of the way in seconds when work starts,
# and hardly a rest. It has the lowest priority; how fast history goes: machine/search/embed_pace.py.
OWN_BATCH, OWN_GAP_SECONDS = 4, 0.1
FILES_REFUSED_SECONDS = 86400  # a file that is not the one the release names is asked for again a day later
# Passages of long meetings and conversations (embeddings.passage_pass, a few per pass): the next pass waits at least
# PASSAGE_GAP_SECONDS and PASSAGE_REST times as long as this one took, so the local model works a tenth of the time
# at most, on a small or busy server too (a passage took 0.3 s on an idle desktop, 1 to 2 s on a loaded one,
# November 2026). A pass that only looked (nothing long) is followed sooner.
PASSAGE_GAP_SECONDS, PASSAGE_REST, PASSAGE_LOOK_GAP_SECONDS = 20, 10, 5
# Slack's slow lane (history_slack). Slack allows a non-Marketplace app about one history or replies read a minute per
# workspace, and the collector spends one every few minutes (machine/sources/slack.py). History shares the collector's
# client and reads only while the collector rests with room for its own next read after it: at most one page (Slack's
# own page size for the connection, slack_limits) every SLACK_GAP_SECONDS, never in a minute the collector wants.
SLACK_GAP_SECONDS = 180
SLACK_WAIT_MAX = 60  # seconds a step may wait for the connection's minute of the round; longer: another step tries
SLACK_TURN_SECONDS, SLACK_TURN_ROUNDS = 1800, 10  # a collector that never rests leaves the lane one read this often, and at most one in ten
SLACK_THREADS_KEEP = 5000  # threads with replies queued for the walk's second pass
MAIL, CALENDAR, WHATSAPP, CONNECTOR_HISTORY, kind = history.MAIL, history.CALENDAR, history.WHATSAPP, history.CONNECTOR_HISTORY, history.kind
CALENDAR_WINDOW_DAYS = history.OLD_CAP_DAYS  # one calendar read spans at most this, as the deepest walk before "all" did
WHATSAPP_WIDE_DAYS = 365  # past the old cap, an empty WhatsApp read doubles the next one up to this
MIRRORS = ('telegram', 'signal')  # their local stores bring in no history, but what an outage left out is read there
MIRROR_DAYS = 1  # one local read of theirs covers this many days
PACED_STOP_DAYS = 1  # a paced connector (HISTORY_PACE) stops its history this long after any failed or odd read


class Wider(Exception):
    """A widened WhatsApp read (history_whatsapp) came back full: read that stretch again a week at a time."""


def connector_pace(account):
    """A connector's HISTORY_PACE (LinkedIn and X: read through the owner's own browser, where bulk reads could get the
    account restricted), else None: {'steps_per_day', 'pause_minutes': (least, most), 'hours': (start, end)}."""
    if account.get('service') not in CONNECTOR_HISTORY:
        return None
    from machine.sources.connectors import load_connector
    pace = getattr(load_connector(account.get('service')), 'HISTORY_PACE', None)
    return pace if isinstance(pace, dict) else None


def pace_wait(pace, account, state, current, default_hours=None):
    """Why a paced connector's history step waits now (a short code), or None: stopped for a day after a failed or odd
    read, its jittered pause since the last step not over, outside waking hours, or its steps for today used up.
    `current` is an aware datetime; waking hours are local (the account's active_hours narrowed to the pace's)."""
    stamp = current.isoformat()
    if state.get('stopped_until', '') > stamp:
        return 'stopped'
    if state.get('next_at', '') > stamp:
        return 'pause'
    local = current.astimezone(local_tz())
    start, end = pace['hours']
    own = account.get('active_hours') or default_hours
    if own:
        start, end = max(start, own[0]), min(end, own[1])
    if not start <= local.hour < end:
        return 'hours'
    if state.get('day') == local.date().isoformat() and int(state.get('steps') or 0) >= pace['steps_per_day']:
        return 'cap'
    return None


def pace_after(pace, state, current, failed=None):
    """After a paced step at `current`: count it for today and pause a random few minutes (pace_minutes), so the reads
    never come at a fixed beat. A failed read (`failed`, its error code) stops for PACED_STOP_DAYS, unless only the
    browser was busy with another job (local, not the site): then just the pause."""
    day = current.astimezone(local_tz()).date().isoformat()
    if state.get('day') != day:
        state.update(day=day, steps=0)
    state['steps'] = int(state.get('steps') or 0) + 1
    least, most = pace['pause_minutes']
    state['next_at'] = (current + dt.timedelta(minutes=random.uniform(least, most))).isoformat()
    if failed and not str(failed).endswith('_browser_busy'):
        state['stopped_until'] = (current + dt.timedelta(days=PACED_STOP_DAYS)).isoformat()
        state.setdefault('failed_since', current.isoformat())  # off for days: told (machine/app/silent_stops.py)
    elif not failed:
        state.pop('failed_since', None)


def free_disk(database):
    """Room on the disk that holds the database file (see FREE_DISK_BYTES). Can't tell: no reason to wait."""
    database = Path(database)
    try:
        usage = shutil.disk_usage(database.parent)
    except OSError:
        return True
    size = 0
    for part in (database, database.with_name(database.name + '-wal')):
        with contextlib.suppress(OSError):
            size += part.stat().st_size
    return usage.free >= max(FREE_DISK_BYTES, min(usage.total * FREE_DISK_SHARE, FREE_DISK_ENOUGH), DATABASE_HEADROOM * size)


def free_memory(path='/proc/meminfo', program=False):
    """Whether enough memory is available for history, or with `program` for search by meaning's own program."""
    try:
        with open(path) as f:
            found = {name: int(size.split()[0]) * 1024 for name, _, size in (line.partition(':') for line in f) if name in ('MemTotal', 'MemAvailable')}
    except (OSError, ValueError, IndexError):
        found = {}
    if 'MemAvailable' not in found:
        return True  # not Linux, or no figure: no reason to wait
    least = max(FREE_MEMORY_BYTES, min(PROGRAM_MEMORY_BYTES, found.get('MemTotal', 0) // 4)) if program else FREE_MEMORY_BYTES
    return found['MemAvailable'] >= least


class HistoryApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'history_depth': 'history_depth_action', 'pdf_again_counts': 'pdf_again_counts'}

    def history_depth_action(self, name, args, owner_dashboard=False):
        """How far back one connection's history goes, from its card: one of history.CHOICES. Deeper walks on from
        where it stopped, after the first look and its own first week as always; shallower keeps what came in."""
        if not owner_dashboard:
            raise OwnerError('Only the owner changes how far back history goes, on Connections')
        account = next((a for a in self.history_accounts() if a['id'] == args.get('account')), None)
        if not account or not history.card(self.config, account, None):
            raise OwnerError('That connection has no history to change here')
        if str(args.get('choice')) not in history.CHOICES:
            raise OwnerError('Pick how far back')
        with self.store.connect() as db:
            choice = history.choose(db, account['id'], args.get('choice'), now())
        LOG.info('history account=%s depth=%s', account['id'], choice)
        return history.card(self.config, account, choice)

    def history_worker(self):
        lowest_priority()
        wait = STEP_GAP_SECONDS
        while not self.stop.wait(wait):
            self.history_cpu().begin()
            try:
                wait = STEP_GAP_SECONDS if self.history_step() or self.history_why in SHORT_WAITS else WAIT_SECONDS
            except sqlite3.OperationalError as error:
                LOG.info('history waits error=%s', type(error).__name__); wait = WAIT_SECONDS
            except Exception as error:  # noqa: BLE001 - tried again later, never stops the service
                LOG.error('history error=%s', type(error).__name__); wait = WAIT_SECONDS

    def history_cpu(self):
        """Where the history thread's CPU goes (timing.StepCpu)."""
        return self.__dict__.setdefault('_history_cpu', StepCpu('history'))

    def history_part(self, part, run, *args):
        """run(*args), its CPU under this name on the `worker cpu` line: a kind of source, or the pass it is."""
        with self.history_cpu().step(part):
            return run(*args)

    def history_accounts(self):
        # Own connections only: a shared one is read by its owner's Machine, and WhatsApp needs its local store
        return [a for a in self.config.get('accounts') or [] if kind(a, self.config) and abilities.signals_on(a) and not a.get('shared')
                and (kind(a, self.config) != 'whatsapp' or a.get('store'))]

    history_why = None  # why the last step waited (a code from history_wait, or 'sync'), None when it went
    history_rested = 0.0  # time.monotonic() until which history rests after a source or the embedding server said slow down

    def history_wait(self, current=None):
        """Why history waits now (a short code), or None when a step may go: it is off, the first look hasn't ended,
        a review or a first import runs, a source asked to slow down, or the disk or memory is short. A connection's
        own sync read, or its own first import not being in yet, only holds back that connection (history_step), so on
        a Machine with many sources there's always a gap to step in."""
        if not any(self.history_depths().values()):
            return 'off'
        return self.history_hold(current)

    def history_depths(self):
        """{account id: how many days back} for history_accounts: the owner's choice on its card, else the setting."""
        with self.store.connect() as db:
            chosen = history.choices(db)
        return {a['id']: history.depth(self.config, a, chosen.get(a['id'])) for a in self.history_accounts()}

    def history_order(self, db, accounts, stamp):
        """The connections in the order their next step goes: one still inside the old cap (OLD_CAP_DAYS) before any
        that walks further back ("all"), and among those the one whose last step is longest ago first, so a deep
        walk of one mailbox never holds back another connection's history."""
        rows = {r[0]: (r[1] or '', r[2]) for r in db.execute('SELECT account_id,updated_at,oldest FROM history_backfill')}
        def key(account):
            at, oldest = rows.get(account['id'], ('', None))
            return (bool(oldest) and history.wide(stamp, oldest), at)
        return sorted(accounts, key=key)

    def history_rest(self, error):
        """A 429 or quota answer to a history read: all history work (backfill, Graph passes, embeddings) rests for
        RATE_LIMIT_REST (or longer when the source says so), so the budget stays for live sync. True when it was one."""
        if not (rate_limited(error) or upstream_busy(error)):
            return False
        self.history_rested = time.monotonic() + max(RATE_LIMIT_REST, int(getattr(error, 'retry_after', None) or 0))
        return True

    def first_look_holds(self, db, current=None):
        """The first look hasn't ended, so work that can wait spends nothing it needs (history here, a memory import's
        model turn in machine/app/memory_import.py): no first_dig_done yet, and no source read yet, a first look running, or
        the first read under FIRST_LOOK_GRACE ago (a Machine from before the first look is held that long at most)."""
        if db.execute("SELECT 1 FROM milestones WHERE name='first_dig_done'").fetchone():
            return False
        current = current or dt.datetime.fromisoformat(now())
        # any read from before then will do, and the first row is one: the earliest took going through every read there was
        before = (current - FIRST_LOOK_GRACE).astimezone(dt.timezone.utc).isoformat()
        return not db.execute("SELECT 1 FROM sync_activity WHERE status='success' AND at<=? LIMIT 1", (before,)).fetchone() or bool(
            db.execute("SELECT 1 FROM review_runs WHERE preview=1 AND auto=1 AND status IN ('starting','running','recovering') LIMIT 1").fetchone())

    def history_hold(self, current=None):
        """What holds back every kind of history work (the backfill, a Graph pass over history, history embeddings),
        or None: the first look hasn't ended, a review or a first import runs, a source asked to slow down (a history
        read's own 429, or a live sync's), or the disk or memory is short."""
        if time.monotonic() < self.history_rested:
            return 'rate_limit'
        current = current or dt.datetime.fromisoformat(now())
        with self.store.connect() as db:
            if self.first_look_holds(db, current):
                return 'first_look'
            if check_now.reviewing(db):
                return 'review'
            for (state,) in db.execute('SELECT state FROM checkpoints'):
                with contextlib.suppress(ValueError, TypeError, AttributeError):
                    state = json.loads(state)
                    if state.get('mode') in ('bootstrap', 'resync') or state.get('page_token'):
                        return 'first_import'
            # a live sync the service asked to slow down: history spends none of what it has left
            for error, at in db.execute('SELECT error,error_at FROM checkpoints WHERE error IS NOT NULL AND error_at>?',
                                        ((current - LIVE_LIMIT_WINDOW).isoformat(),)):
                if 'HTTP_429' in str(error) or re.search(r'rate_?limit|quota', str(error), re.I):
                    return 'rate_limit'
        if not free_disk(self.store.path):
            return 'disk'
        if not free_memory():
            return 'memory'
        return None

    @peak_work.mark('history')
    def history_step(self, current=None):
        """One small step for the first connection whose history isn't in yet. True when it did one (the next follows
        soon), False when there is nothing to do or a reason to wait."""
        why = self.history_part('wait', self.history_wait, current)
        if why and why != 'off':
            return self.history_waits(why)
        if (why != 'off' or not self.history_hold(current)) and self.history_part('bounces', self.history_bounces, current or dt.datetime.fromisoformat(now())):
            self.history_waits(None)
            return True
        if (why != 'off' or not self.history_hold(current)) and self.history_part('gaps', self.history_gaps, current or dt.datetime.fromisoformat(now())):
            self.history_waits(None)
            return True
        if why != 'off' or not self.history_hold(current):
            self.history_part('mail_met', self.history_mail_met)  # beside the rest: it reads no source
        # every other step, or each with history off: email files (machine/search/attachment_passages.py), new mail's first
        turn = self.__dict__['attachments_turn'] = not self.__dict__.get('attachments_turn')
        if (turn and not self.__dict__.get('history_leads') if why != 'off' else not self.history_hold(current)) and self.history_part('attachments', self.history_attachments):
            self.history_waits(None)
            return True
        stamp = now()
        repair = stamp >= mail_spacing.BEFORE
        if why == 'off' and (not repair or self.history_hold(current)):
            return self.history_waits(why)
        if repair and self.history_part('mail_spacing', self.history_mail_spacing, history.before(stamp, MAIL_SPACING_DAYS)):
            self.history_waits(None)
            return True
        if why == 'off':
            # Depth zero prevents importing more history, not fixing the mail already held.
            if self.history_part('mail_spacing', self.history_mail_spacing, None):
                self.history_waits(None)
                return True
            return self.history_waits(why)
        resting, reading = self.__dict__.get('collector_resting'), False
        depths = self.history_depths()
        with self.store.connect() as db:
            accounts = self.history_order(db, self.history_accounts(), stamp)
        for account in accounts:
            days = depths.get(account['id'])
            if not days:
                continue  # its kind of history is off (history_days, or social_history_days for LinkedIn and X)
            with self.store.connect() as db:
                found = history.get(db, account['id'])
                imported = history.first_import_done(db, account['id'])
                live = db.execute('SELECT error FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
            # Teams from before channel history (only Teams: LinkedIn's and X's walks have no channels)
            reopen = bool(found and found['done_at'] and account.get('service') == 'teams' and 'channels' not in found['state'])
            # Docs from before a format was kept (doc_pages.FORMATS): its window once more, for those formats only
            formats = bool(found and found['done_at'] and account.get('service') == 'docs'
                           and found['state'].get('formats') != doc_pages.FORMATS)
            # An IMAP mailbox from before a walk read past its newest 5,000 messages: once more, for what it left out
            uncut = bool(found and found['done_at'] and account.get('service') == 'imap' and not found['state'].get('uncut')
                         and (found['kept'] or 0) >= IMAP_CUT)
            # Notion signed in to again: the owner may have picked more pages there, older ones too, so it is walked once more
            again = bool(found and account.get('service') == 'notion' and account.get('connected_at') and found['state'].get('signin') != account['connected_at'])
            if found and found['done_at'] and (found['depth_days'] or 0) >= days and not reopen and not formats and not uncut and not again:
                continue
            if not imported:
                reading = reading or 'first_import'
                continue  # its own first week isn't in yet (a connection added later too): never before that
            if gog_docs.reads_here(account) and self.run_works():
                reading = reading or 'run'
                continue  # the owner's Google Docs rest while a to-do is worked on
            state = dict(found['state']) if found else {}
            if state.get('error_at', '') > history.before(stamp, ERROR_WAIT_DAYS):
                continue  # failed a while ago: the others first
            if resting is not None and account['id'] not in resting:
                reading = 'sync'
                continue  # its own sync reads it now: another one, or this one once that read is done
            pace = connector_pace(account)
            if pace:  # LinkedIn and X: never while its own sync fails, and only at its own slow, waking-hours pace
                if live and live[0]:
                    reading = reading or 'live_error'
                    continue
                from machine.sources.connectors import load_connector
                held = pace_wait(pace, account, state, dt.datetime.fromisoformat(stamp),
                                 getattr(load_connector(account.get('service')), 'READ_HOURS', None))
                if held:
                    reading = reading or 'pace'
                    continue
            if reopen:  # Teams from before channel history: its chats are in, its channels' walk follows
                state['chats'] = []
            elif formats:  # from now back as deep as it goes, a fresh listing
                state = {'formats': doc_pages.FORMATS, 'new_only': True}
            elif again:
                state = {**{k: v for k, v in state.items() if k == 'bookings'}, 'signin': account['connected_at']}
            elif uncut:  # what is here already is only listed, not read again; its bookings pass (state['bookings']) stays
                for key in ('upper', 'target', 'token', 'stretch'):
                    state.pop(key, None)
            elif found and found['done_at']:  # a deeper setting since: walk on from where it stopped
                state.update(upper=state.get('target'), target=None, cursor=None, token=None)
                state.pop('new_only', None)  # every format again, deeper
                for key in ('chats', 'channels', 'threads', 'link', 'page'):
                    state.pop(key, None)  # a connector's, Slack's, LinkedIn's or X's walk lists its conversations again
            if not found and account.get('service') == 'docs':
                state['formats'] = doc_pages.FORMATS  # a first walk reads every format kept now
            if not found and account.get('connected_at') and account.get('service') == 'notion':
                state['signin'] = account['connected_at']
            if account.get('service') == 'imap':
                state['uncut'] = True  # imap_mail.walk reads it all, also from a page number of before (from the top)
            state['upper'] = state.get('upper') or self.history_upper(account, stamp)
            state['target'] = state.get('target') or history.target(stamp, days)  # fixed for the walk: a page token holds its query
            if not found:
                state['joined'] = True  # it begins where the first import did (note_missing_days)
                if account.get('service', 'gmail') == 'gmail' and feature_flags.on(self.config, 'look_further'):
                    state['lead'] = {}  # what the owner wrote comes first (history_lead)
            state.pop('error_at', None)
            try:
                source = kind(account, self.config)
                stepped = self.history_part(source, getattr(self, 'history_' + source), account, state)
                if stepped is None:  # not its turn yet (Slack's slow lane): the others go
                    reading = reading or 'sync'
                    continue
                kept, oldest, done = stepped
            except SourceError as error:  # tried again later; the connection's own sync reports its errors
                LOG.info('history account=%s waits error=%s', account['id'], error)
                if pace:  # any failed or odd answer: a day off for this one, the others go on
                    pace_after(pace, state, dt.datetime.fromisoformat(stamp), failed=error.category)
                with self.account_fence(account) as live, self.store.connect() as db:
                    if live:
                        history.save(db, account['id'], {**state, 'error_at': stamp}, stamp)
                if pace:
                    return self.history_waits('error')
                return self.history_waits('rate_limit' if self.history_rest(error) else 'error')
            if pace:
                pace_after(pace, state, dt.datetime.fromisoformat(stamp))
            # Disconnected while it read: history_keep kept nothing, so its cursor stays where it was too, and the same
            # account connected again reads that page instead of walking on past it
            with self.account_fence(account) as live, self.store.connect() as db:
                if not live:
                    LOG.info('history account=%s disconnected during its step: nothing saved', account['id'])
                    return True
                history.save(db, account['id'], state, now(), kept, oldest, done, days)
            self.look_further_came(found and found['oldest'], oldest, done)
            self.history_waits(None)
            if kept or done:
                LOG.info('history account=%s kept=%d done=%s', account['id'], kept, done)
            return True
        if (repair and self.history_part('mail_spacing', self.history_mail_spacing, None)) or self.history_part('set_aside', self.history_set_aside, stamp) or self.history_part('bookings', self.history_bookings, stamp) or (not turn and self.history_part('attachments', self.history_attachments)):
            self.history_waits(None)
            return True
        return self.history_waits(reading or 'done')

    def mail_before_docs(self):
        """Whether documents still wait for their vectors: a whole Drive came with Read my Google Docs, and a mailbox's
        history is still coming in. Search finds them by their words meanwhile."""
        if not any(gog_docs.reads_here(a) for a in self.config.get('accounts') or []):
            return False
        depths = self.history_depths()
        with self.store.connect() as db:
            found = {a['id']: history.get(db, a['id']) for a in self.history_accounts() if kind(a, self.config) == 'mail' and depths.get(a['id'])}
        failing = history.before(now(), ERROR_WAIT_DAYS)  # one whose walk keeps failing holds nothing up
        return any(not f or (not f['done_at'] or (f['depth_days'] or 0) < depths[i]) and (f['state'] or {}).get('error_at', '') <= failing
                   for i, f in found.items())

    def run_works(self):
        """Whether a to-do is being worked on now (a Do it, or a draft ahead)."""
        with self.store.connect() as db:
            return db.execute("SELECT 1 FROM preparations WHERE status IN ('starting','running') LIMIT 1").fetchone() is not None

    def history_bounces(self, current):
        """Repair filtered delivery reports after live mail is in, under the ordinary history rate holds."""
        resting = self.__dict__.get('collector_resting')
        for account in self.history_accounts():
            aid = account['id']
            if kind(account, self.config) != 'mail' or (resting is not None and aid not in resting):
                continue
            rules = routine_rules(account.get('exclude'))[0]
            if not rules:
                continue
            with self.store.connect() as db:
                if not history.first_import_done(db, aid):
                    continue
                if db.execute('SELECT 1 FROM checkpoints WHERE account_id=? AND error IS NOT NULL', (aid,)).fetchone():
                    continue
                state = bounces.backfill_state(db, aid) or bounce_backfill.start(db, aid, rules, current)
            if not state or not state['senders'] or state.get('next_at', '') > current.isoformat():
                continue
            reports = []
            try:
                reports, token = bounce_backfill.page(self.config, account, *self.HISTORY_SOURCES['mail'], state)
            except SourceError as error:
                self.history_rest(error)
                if error.status == 400 and state.get('token'):
                    state.pop('token')  # the provider expired that page token; repeat this sender
                state['next_at'] = (current + dt.timedelta(seconds=WAIT_SECONDS)).isoformat()
            else:
                state['token'] = token
                if not token:
                    state['senders'].pop(0)
                state['next_at'] = (current + bounce_backfill.GAP).isoformat()
            with self.account_fence(account) as live, self.store.connect() as db:
                if live:
                    db.execute('BEGIN IMMEDIATE')
                    bounce_backfill.keep(db, self.config, aid, routine_rules(account.get('exclude'))[0], reports)
                    bounces.save_backfill(db, aid, state)
            return True
        return False

    def gap_kind(self, account):
        """How a stretch of a connection's time is read: as its history is, or from a mirror's store, which has none."""
        return kind(account, self.config) or (account.get('service') if account.get('service') in MIRRORS else None)

    def note_missing_days(self):
        """Once per connection: history used to begin a day before the first import did (history_upper), and that day was
        never read. A walk begun since then says so (state['joined'])."""
        days = int(self.config.get('bootstrap_days', 7))
        for account in self.history_accounts():
            if kind(account, self.config) in ('mail', 'slack') or self.connector_upper(account) is not None:
                continue
            with self.store.connect() as db:
                found = history.get(db, account['id'])
                if not found or found['state'].get('joined'):
                    continue
                row = db.execute('SELECT at FROM milestones WHERE name=?', ('first_import:' + account['id'],)).fetchone()
                first = row[0] if row else history.before(found['state']['upper'], -days - 1) if found['state'].get('upper') else None
                if first:  # when the first import was in: it began up to a day before
                    read_gaps.note(db, account['id'], history.before(first, days + 2), history.before(first, days), now(), signals=False)
                history.set_state(db, account['id'], {**found['state'], 'joined': True})

    def history_gaps(self, current):
        """One step of a stretch the live reads left out (machine/sources/read_gaps.py), before any older history and also
        with history off: read by the source's own history reader, new to the owner unless it is over a month old. True
        when it did one."""
        if not self.__dict__.get('missing_days_noted'):
            self.note_missing_days()
            self.missing_days_noted = True
        with self.store.connect() as db:
            gaps = read_gaps.open_gaps(db)
        if not gaps:
            return False
        stamp, resting, depths = current.isoformat(), self.__dict__.get('collector_resting'), self.history_depths()
        accounts = {a['id']: a for a in self.config.get('accounts') or [] if self.gap_kind(a) and abilities.signals_on(a) and not a.get('shared')}
        for gap in gaps:
            account = accounts.get(gap['account_id'])
            state = {**gap['state'], 'upper': gap['before'], 'target': gap['after'], 'signals': bool(gap['signals'])}
            if not account or not gap['signals'] and not depths.get(account['id']) or resting is not None and account['id'] not in resting \
                    or state.get('error_at', '') > history.before(stamp, ERROR_WAIT_DAYS):
                continue
            pace = connector_pace(account)
            with self.store.connect() as db:
                if not history.first_import_done(db, account['id']):
                    continue
                walk = (history.get(db, account['id']) or {}).get('state') or {}  # LinkedIn's and X's steps a day are counted there
                if pace and (pace_wait(pace, account, walk, current)
                             or db.execute('SELECT 1 FROM checkpoints WHERE account_id=? AND error IS NOT NULL', (account['id'],)).fetchone()):
                    continue
            state.pop('error_at', None)
            failed = None
            try:
                stepped = getattr(self, 'history_' + self.gap_kind(account))(account, state)
                if stepped is None:
                    continue  # not its turn yet (Slack's slow lane)
            except SourceError as error:
                failed, stepped = error, (0, None, False)
                state['error_at'] = stamp
                LOG.info('read gap account=%s waits error=%s', account['id'], error)
            with self.account_fence(account) as live, self.store.connect() as db:
                if live:
                    read_gaps.save(db, gap['id'], state, stamp, stepped[2])
                    if pace:
                        pace_after(pace, walk, current, failed=failed and failed.category)
                        history.set_state(db, account['id'], walk)
            if failed:
                self.history_rest(failed)
                return False
            LOG.info('read gap account=%s read=%d done=%s', account['id'], stepped[0], stepped[2])
            return True
        return False

    def history_mirror(self, account, state):
        """One local read of the Telegram or Signal mirror's store, MIRROR_DAYS further back; an empty one doubles the next."""
        reader, event = ((telegram.Telegram, telegram.telegram_event) if account['service'] == 'telegram'
                         else (signal_chats.Signal, signal_chats.signal_event))
        end, target = dt.datetime.fromisoformat(state.get('cursor') or state['upper']), dt.datetime.fromisoformat(state['target'])
        span = int(state.get('span') or MIRROR_DAYS)
        start = max(target, end - dt.timedelta(days=span))
        source = reader(self.config, account)
        source.profile()  # still this account, and not stopped
        rows = source.messages(start.isoformat(), end.isoformat())
        events = {e['source_id']: e for e, _ in Skips('invalid_message').every(rows, event, account) if not e['deleted']}
        kept, oldest = self.history_keep(account, list(events.values()), state)
        state.update(cursor=start.isoformat(), span=MIRROR_DAYS if rows else min(span * 2, 14))
        return kept, oldest, start <= target

    history_telegram = history_signal = history_mirror

    def history_mail_met(self):
        """Read a little more mail for who the owner wrote to and who wrote to them (machine/store/mail_met.py): small
        transactions, for MAIL_MET_SECONDS at most. Nothing to read: one look at what is left."""
        end = time.monotonic() + MAIL_MET_SECONDS
        while time.monotonic() < end:
            with self.store.connect() as db:
                more = mail_met.step(db)
            if not more:
                return
            time.sleep(0.02)  # others write in between

    def pdf_again_counts(self, name, args, owner_dashboard=False):
        """What the setting `pdf_again` would read once more: numbers only (attachment_passages.again_counts). It counts in a thread of its own; asked again
        it says what it found, {"again": true} counts anew."""
        held = self.__dict__.setdefault('pdf_again_found', {})
        if held.get('counting') or held and not args.get('again'):
            return dict(held)
        held.clear()
        held['counting'] = True

        def count():
            try:
                found = attachment_passages.again_counts(self)
            except Exception as error:  # noqa: BLE001 - said to who asked, by its kind only
                LOG.warning('pdf again counts error=%s', type(error).__name__)
                found = {'failed': type(error).__name__}
            self.pdf_again_found = found
        threading.Thread(target=count, name='pdf-again-counts', daemon=True).start()
        return dict(held)

    def history_attachments(self):
        """One step of reading email files (machine/search/attachment_passages.py). True when it did one. A 429 rests all history work. While PDFs
        from before are read again it rests at night on a hosted Machine, and gives way to a person's work and to a review, for GIVE_WAY at most."""
        with self.store.connect() as db:
            again = attachment_passages.rereads(db)
        if again:
            self.pdf_waits = since = self.admin_gives_way(self.__dict__.get('pdf_waits'))
            if hosted_load.night(self.config, now()) or since and time.monotonic() - since < GIVE_WAY:
                return False
        try:
            return attachment_passages.step(self)
        except SourceError as error:
            LOG.info('attachments wait error=%s', error.category)
            self.history_rest(error)
            return False

    def mail_spacing_resting(self, account_id):
        resting = self.__dict__.get('collector_resting')
        until = (self.__dict__.get('collector_rest_until') or {}).get(account_id)
        return ((resting is None or account_id in resting)
                and (until is None or until - time.monotonic() > 5)
                and account_id not in (self.__dict__.get('collector_pending') or ()))

    def history_mail_spacing(self, recent):
        """One repair step on an idle connection, using only the source's existing read access."""
        retry = self.__dict__.setdefault('mail_spacing_retry', {})
        for account in self.config.get('accounts') or ():
            service, account_id = account.get('service', 'gmail'), account['id']
            if (service not in (*MAIL, 'salesflare') or account.get('shared') or not abilities.signals_on(account)
                    or not self.mail_spacing_resting(account_id) or time.monotonic() < retry.get(account_id, 0)):
                continue
            with self.store.connect() as db:
                rows = mail_spacing.pending(db, account_id, recent, 1 if service in ('imap', 'salesflare') else MAIL_SPACING_PAGE)
                if not rows or not history.first_import_done(db, account_id):
                    continue
                checkpoint = db.execute('SELECT state,error FROM checkpoints WHERE account_id=?', (account_id,)).fetchone()
            state = json.loads(checkpoint[0]) if checkpoint else {}
            if not checkpoint or checkpoint[1] or state.get('stopped') or state.get('feed_off') or state.get('window'):
                continue
            checked = changed = 0
            try:
                if service == 'salesflare':
                    source = Salesflare(self.config, account)
                    salesflare_confirm(source, account)
                else:
                    reader, event = self.HISTORY_SOURCES['mail']
                    source = reader(self.config, account)
                    source.profile()
                for row in rows:
                    if not self.mail_spacing_resting(account_id) or not self.account_live(account):
                        break  # a live read woke up, or the account went away since the profile check
                    found = None
                    try:
                        if not row['body']:
                            pass  # the stored reading has no paragraphs to space
                        elif service == 'salesflare' and row['kind'] == 'salesflare.email':
                            found = salesflare_reread_email(source, account, row, self.config)
                        elif service in MAIL and row['kind'] in mail_spacing.MAILBOX_KINDS:
                            found = event(account, source.get('messages/' + row['source_id'], {'format': 'full'}), self.config)
                    except SourceError as error:
                        if (error.status != 404 and error.category != 'invalid_message_encoding'
                                and not (service == 'salesflare' and error.status == 403)):
                            raise
                    with self.account_fence(account) as live:
                        if live:
                            result = self.store.refresh_mail_spacing(account_id, row, found)
                            if result is not None:
                                checked += 1
                                changed += result
            except SourceError as error:
                self.history_rest(error)
                retry[account_id] = time.monotonic() + max(ERROR_WAIT_DAYS * 86400, error.retry_after or 0)
                LOG.info('history mail spacing waits error=%s', error)
            if checked:
                LOG.info('history mail spacing checked=%d refreshed=%d', checked, changed)
            return True
        return False

    def history_bookings(self, stamp):
        """After a mailbox's own history walk: the mail it holds read once more for bookings (trip_notes.WALK_VERSION),
        one page a step at history's pace and under history's holds, so mail held from before The Machine read bookings
        (or read them as it does now) makes trips and events too. Only held mail without bookings is read again; nothing
        is kept as a message, except that a booking-like mail without structured data waits for the model with the text
        read now (trip_notes.queue: a stub text kept before reads in full now). Personal mailboxes go first: bookings
        come there mostly, and a work mailbox can take days.
        True when it did a step."""
        resting = self.__dict__.get('collector_resting')
        depths = self.history_depths()
        personal_first = sorted(self.history_accounts(), key=lambda a: todo_areas.area_of_account(a) != todo_areas.PERSONAL)
        for account in personal_first:
            if kind(account, self.config) != 'mail' or (resting is not None and account['id'] not in resting):
                continue  # its own sync reads now: another time
            with self.store.connect() as db:
                found = history.get(db, account['id'])
            if not (found and found['done_at']):
                continue  # its history walk first: mail it brings in is read for bookings as it comes
            state = dict(found['state'])
            walk = dict(state.get('bookings') or {})
            if walk.get('version') != trip_notes.WALK_VERSION:
                walk = {'version': trip_notes.WALK_VERSION, 'upper': stamp,
                        'target': state.get('target') or history.target(stamp, depths.get(account['id']) or 0)}
            if walk.get('done') or walk.get('error_at', '') > history.before(stamp, ERROR_WAIT_DAYS):
                continue
            walk.pop('error_at', None)
            try:
                kept = self.history_bookings_page(account, walk)
            except SourceError as error:  # tried again later; a 429 rests all history work
                LOG.info('history bookings account=%s waits error=%s', account['id'], error)
                self.history_rest(error)
                with self.account_fence(account) as live, self.store.connect() as db:
                    if live:
                        history.set_state(db, account['id'], {**state, 'bookings': {**walk, 'error_at': stamp}})
                return False
            with self.account_fence(account) as live, self.store.connect() as db:
                if kept is None or not live:
                    LOG.info('history bookings account=%s disconnected during its page: nothing saved', account['id'])
                    return True
                history.set_state(db, account['id'], {**state, 'bookings': walk})
            if kept:
                self.trip_bookings_added = True  # trip_notes_step brings the trips and events up to date
            if kept or walk['done']:
                LOG.info('history bookings account=%s kept=%d done=%s', account['id'], kept, walk['done'])
            return True
        return False

    def history_bookings_page(self, account, walk):
        """One page of the bookings walk: the held mail on it that has no bookings kept yet, read again (a mail the
        mailbox no longer has is passed). Returns how many had bookings; walk gets its next page or done."""
        reader, event = self.HISTORY_SOURCES['mail']
        source = reader(self.config, account)
        source.profile()  # the right mailbox, as every sync checks
        after = int(dt.datetime.fromisoformat(walk['target']).timestamp())
        before = int(dt.datetime.fromisoformat(walk['upper']).timestamp())
        params = {'q': f'after:{after} before:{before}', 'maxResults': MAIL_PAGE}
        page = self.mail_page(source, params, walk)
        if page is None:
            walk['done'] = False
            return 0
        refs = [r['id'] for r in page.get('messages') or [] if isinstance(r, dict) and r.get('id')]
        held = {}
        if refs:
            with self.store.connect() as db:
                held = {r[0]: (r[1], r[2]) for r in db.execute(
                    'SELECT e.source_id,e.id,e.occurred_at FROM events e WHERE e.account_id=? AND e.source_id IN (SELECT value FROM json_each(?)) '
                    'AND NOT EXISTS (SELECT 1 FROM trip_bookings b WHERE b.event_id=e.id) '
                    'AND NOT EXISTS (SELECT 1 FROM trip_pending p WHERE p.event_id=e.id AND p.text IS NOT NULL)', (account['id'], json.dumps(list(refs))))}
        found, booked = [], []
        for ref in refs:
            if ref not in held:
                continue  # not held (outside what the Machine keeps) or its bookings are in already
            try:
                message = event(account, source.get('messages/' + ref, {'format': 'full'}), self.config)
            except SourceError as error:
                if error.status != 404:
                    raise
                continue
            meta = (message or {}).get('metadata') or {}
            if meta.get('bookings'):
                found.append((*held[ref], meta['bookings']))
            elif message and bookings.looks_booked(message.get('title'), meta.get('from'), message.get('body')):
                booked.append((*held[ref], message.get('body')))  # for the model (TripsApp.trip_extract_step), with the text read now
        kept = 0
        with self.account_fence(account) as live:  # disconnected while it read: nothing kept, and the walk stays on this page
            if not live:
                return None
            if found or booked:
                with self.store.connect() as db:
                    for event_id, occurred_at, rows in found:
                        kept += trip_notes.keep(db, event_id, account['id'], occurred_at, rows)
                    for event_id, occurred_at, text in booked:
                        trip_notes.queue(db, event_id, account['id'], occurred_at, text)
        walk['token'] = page.get('nextPageToken')
        walk['done'] = not walk['token']
        return kept

    def history_waits(self, why):
        """Note why it waits (None: it goes), logged once per change rather than every step. Always False."""
        if why != self.history_why:
            LOG.info('history %s', f'waits reason={why}' if why else 'goes')
            self.history_why = why
        return False

    def history_graph_step(self):
        """After a graph build (graph_worker): the Graph takes in one more slice of history (graph_history.advance),
        only while nothing holds history back. True when it did, so the next build counts it soon."""
        if self.__dict__.pop('_look_further_graph', False):
            self._look_further_due = True  # it waited for this build (machine/app/findings.py)
        if self.history_hold():
            return False
        stamp = now()
        horizon = (dt.datetime.fromisoformat(stamp) - dt.timedelta(days=graph.HORIZON_DAYS)).isoformat()
        with self.store.connect() as db:
            graph_history.ensure(db)
            return graph_history.advance(db, horizon, stamp)

    def makes_vectors(self):
        """Whether embedding_worker has work here: something makes vectors, or its files are still to come (`meaning_search`)."""
        return bool(embeddings.settings(self.config) or local.wanted(self.config))

    def embed_pass(self, settings):
        """One pass of embedding_worker: vectors for facts just learned, edited or brought back (Store.embed_new_facts,
        a few), for new and changed signals, newest first, then history's at a slower pace once none waits. Seconds
        until the next pass."""
        if not settings:
            wait = self.search_files_step()
            return WAIT_SECONDS if wait is None else wait
        own = bool(settings.get('program'))
        if own and self.computer_needed():
            return STEP_GAP_SECONDS
        self.warm_search_step(settings)
        embeddings.keep_up(self.store.connect, settings)
        facts = self.store.embed_new_facts(settings)
        batch = OWN_BATCH if own else 16
        done = embeddings.embed_pending(self.store.connect, settings, batch)
        if own and done == batch:
            return OWN_GAP_SECONDS
        if done == batch or facts == FACT_VECTOR_BATCH:
            return 5
        if self.store.asked_ahead(settings, self.notes_asked) == asked_vectors.AT_ONCE:  # what the open to-dos are about, after every new message
            return OWN_GAP_SECONDS if own else 5
        return min(60, self.passage_step(settings), self.history_embed_step(settings))

    def computer_needed(self, program=True):
        """What the program that makes vectors here waits for, or None: a review, a Do it (or a draft ahead), a Graph build,
        or too little memory. Its search for someone who asks does not wait. program: False for a server of the owner's own."""
        with self.store.connect() as db:
            if check_now.reviewing(db):
                return 'review'
            if db.execute("SELECT 1 FROM preparations WHERE status IN ('starting','running') LIMIT 1").fetchone():
                return 'run'
        if self.__dict__.get('graph_builds'):
            return 'graph'
        return None if free_memory(program=program) else 'memory'

    def search_files_step(self):
        """With `meaning_search` on and no embedding server set up: a step towards its program and model
        (machine/app/search_files.py). Seconds until the next pass, or None when there is nothing to fetch."""
        if not local.wanted(self.config) or time.monotonic() < self.__dict__.get('search_files_rest', 0):
            return None
        from machine.app import search_files  # only with the flag: an app that has it off loads none of it
        said = self.__dict__.get('search_files_said')
        try:
            done = search_files.ready(self.config, lambda: self.stop.is_set() or self.computer_needed())
            self.search_files_said = None
            return OWN_GAP_SECONDS if done else STEP_GAP_SECONDS if self.computer_needed() else WAIT_SECONDS
        except search_files.Short as short:
            why = str(short)
        except RuntimeError as error:
            why = f'search by meaning: {error}'
            self.search_files_rest = time.monotonic() + FILES_REFUSED_SECONDS
        except (OSError, http.client.HTTPException) as error:  # the network, mostly: it goes on where it was
            why = f'search by meaning: its files are not in yet ({type(error).__name__})'
        self.search_files_said = why
        if why != said:
            LOG.info(why)
        return WAIT_SECONDS

    def warm_search_step(self, settings):
        """Once after a start: read the vectors into memory quietly (embeddings.warm), so the first search doesn't wait for
        that. Only where someone searched by meaning in the past WARM_DAYS: nobody pays that memory for nothing. The day of the
        last such search is all that is kept for it."""
        if not settings:
            return
        warmed, searched = getattr(self, 'search_warmed', False), embeddings.SEARCHED[0]
        day = dt.datetime.fromtimestamp(searched, dt.timezone.utc).date().isoformat() if searched else ''
        if warmed and day <= getattr(self, 'searched_day', ''):
            return
        self.search_warmed, self.searched_day = True, self.store.searched_by_meaning(day)
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=WARM_DAYS)).date().isoformat()
        if not warmed and self.searched_day >= since:
            embeddings.warm(self.store.connect, settings)

    def passage_step(self, settings):
        """A few more passages for long signals (embedding_worker calls it only when no signal waits for its first
        vector), held back by all that holds history back: never during the first look, a review or a first import.
        Seconds until the next one, which it keeps to when it is called sooner (for history's messages)."""
        if not settings or self.history_hold():
            return WAIT_SECONDS
        started = time.monotonic()
        if (left := self.__dict__.get('passages_at', started) - started) > 0:
            return left
        done, more = embeddings.passage_pass(self.store.connect, settings)
        ended = time.monotonic()
        wait = max(PASSAGE_GAP_SECONDS, PASSAGE_REST * (ended - started)) if done else PASSAGE_LOOK_GAP_SECONDS
        self.passages_at = ended + (wait if more else 60)
        return wait if more else WAIT_SECONDS

    def history_embed_step(self, settings):
        """Batches of history vectors for Search by meaning (embedding_worker calls it only when no signal waits for one),
        newest first, for ROUND_SECONDS at most, so a new message comes first again. Between them it rests as long as the
        computer's other work asks for (embed_pace.Pace). Seconds until it may go on: longer while held back, after a 429 or
        when all are in."""
        if not settings or self.history_hold():
            return WAIT_SECONDS
        own = bool(settings.get('program'))
        pace = self.__dict__.setdefault('embed_pace', embed_pace.Pace())
        until = time.monotonic() + embed_pace.ROUND_SECONDS
        while True:
            if rest := pace.rest(self.computer_needed(own), fast=own):
                break
            began = time.monotonic()
            try:
                done = self.history_embed_batch(settings, OWN_BATCH if own else EMBED_BATCH)
            except embeddings.EmbeddingError as error:
                status = str(error)[5:] if str(error).startswith('http_') else ''
                if status.isdigit() and self.history_rest(SourceError('embeddings', int(status))):
                    LOG.info('history embeddings rest error=%s', error)
                return WAIT_SECONDS
            if not done:
                return WAIT_SECONDS
            pace.ran(began, done)
            if self.stop.wait(embed_pace.LOOK_SECONDS) or time.monotonic() >= until or self.history_hold():
                rest = OWN_GAP_SECONDS
                break
        if line := pace.line():
            LOG.info('search by meaning fill %s', line)
        return rest

    def history_embed_batch(self, settings, limit):
        """The next `limit` history messages get their vectors: how many did, 0 when none waits. The next EMBED_AHEAD are
        found at once and kept by id; one that got its vector or went away meanwhile is passed over."""
        fresh = False
        while True:
            ahead = self.__dict__.get('embed_ahead')
            if not ahead:
                if fresh:
                    return 0
                later = {'but': doc_pages.KIND} if self.mail_before_docs() else {}
                ahead = self.embed_ahead = embeddings.pending_ids(self.store.connect, settings, EMBED_AHEAD, history=True, **later)
                fresh = True
                continue
            ids, self.embed_ahead = ahead[:limit], ahead[limit:]
            if done := embeddings.embed_pending(self.store.connect, settings, limit, history=True, ids=ids):
                return done
            fresh = False

    def history_upper(self, account, stamp):
        """Where a connection's history ends: where its own import starts (a mailbox's first import, the week a
        calendar or WhatsApp rereads). That week was read before history begins, so the two meet or overlap: a message
        that is here already is never touched."""
        state = self.store.checkpoint(account['id']) or {}
        if kind(account, self.config) == 'mail' and str(state.get('after') or '').isdigit():
            return dt.datetime.fromtimestamp(int(state['after']), dt.timezone.utc).isoformat()
        if kind(account, self.config) == 'slack' and re.fullmatch(r'\d+(\.\d+)?', str(state.get('after') or '')):
            return dt.datetime.fromtimestamp(float(state['after']), dt.timezone.utc).isoformat()  # its first import's window
        days = self.connector_upper(account)
        return history.before(stamp, int(self.config.get('bootstrap_days', 7)) if days is None else days)

    def connector_upper(self, account):
        """HISTORY_UPPER_DAYS of a connector whose sync reads a window of its own (Notion: its owner's fresh pages), else None."""
        if kind(account, self.config) != 'connector':
            return None
        from machine.sources.connectors import load_connector
        days = getattr(load_connector(account.get('service')), 'HISTORY_UPPER_DAYS', None)
        return days if isinstance(days, int) else None

    def history_keep(self, account, events, state=None, since=0.0):
        """Kept as history (Store.commit_page history=True): new rows only, reviewed from the start. (kept, oldest).
        For a stretch the live reads left out (state['signals'], history_gaps): new rows too, but for the review, except
        those over a month old (gmail.past). since: when their read began (time.monotonic): a document removed after
        that is not brought back (doc_pages.keeping)."""
        signals = bool((state or {}).get('signals'))
        if signals and events:
            with self.store.connect() as db:
                have = {r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))',
                                                 (account['id'], json.dumps([e['source_id'] for e in events])))}
            events = past([e for e in events if e['source_id'] not in have], self.config, now())
        if not events:
            return 0, None
        # Under its sync lock, like a collector's read: a Disconnect (retire_account) waits for this commit, and a step
        # that read before it keeps nothing after it (its rows would get no side once the account left the running list)
        # A few events per write transaction, with a pause between them: one page in one transaction held the write lock
        # for over half a minute on a large, busy database, and a press on a to-do waited past its busy timeout and failed
        kept = 0
        with self.account_fence(account) as live:
            if not live:
                return 0, None
            size = 1 if any(e.get('kind') == doc_pages.KIND for e in events) else HISTORY_WRITE  # a document's parts are many rows: one a write
            for start in range(0, len(events), size):
                if start:
                    time.sleep(HISTORY_YIELD)  # a writer waiting on the lock gets it here
                part = events[start:start + size]
                with doc_pages.keeping(account, part, since) as part:
                    kept += self.store.commit_page(account['id'], None, part, record_sync=False, history=not signals) if part else 0
        return kept, min(e['occurred_at'] for e in events)

    def history_gone(self, account, events):
        """Older messages their source says were deleted: those kept here go as in a live read, one a write; one never kept
        stays out."""
        if not events:
            return
        with self.account_fence(account) as live, self.store.connect() as db:
            have = {r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=? AND deleted=0 AND source_id IN (SELECT value FROM json_each(?))',
                                             (account['id'], json.dumps([e['source_id'] for e in events])))} if live else set()
            for event in events:
                if event['source_id'] in have:
                    self.store.commit_page(account['id'], None, [event], record_sync=False)

    def history_whatsapp(self, account, state):
        """One local read of the WhatsApp store (wacli, read-only): WHATSAPP_DAYS further back. A full window splits.
        Past the old cap ("all"), an empty read doubles the next one (up to WHATSAPP_WIDE_DAYS), so the years before the
        chats began take a few steps, not hundreds."""
        reader, event = self.HISTORY_SOURCES['whatsapp']
        source = reader(self.config, account)
        end = dt.datetime.fromisoformat(state.get('cursor') or state['upper'])
        target = dt.datetime.fromisoformat(state['target'])
        if end <= target:
            return 0, None, True
        span = int(state.get('span') or WHATSAPP_DAYS) if history.wide(now(), end.isoformat()) else WHATSAPP_DAYS
        start = max(target, end - dt.timedelta(days=span))

        def read(a, b):
            rows = page_rows(source.read(['messages', 'list', '--after', a.isoformat(), '--before', b.isoformat(), '--limit', str(WHATSAPP_LIMIT)]))
            if len(rows) < WHATSAPP_LIMIT or b - a <= dt.timedelta(hours=1):
                return rows  # a saturated hour keeps what it has: history needs no proof of completeness
            if span > WHATSAPP_DAYS:
                raise Wider  # a widened read that found the chats: the next step reads that stretch a week at a time
            middle = a + (b - a) / 2
            return read(a, middle) + read(middle - ONE_SECOND, b)

        events = {}
        try:
            found = read(start - ONE_SECOND, end)
        except Wider:
            state['span'] = WHATSAPP_DAYS
            return 0, None, False
        for raw in found:
            try:
                e = event(account, raw if isinstance(raw, dict) else {})
            except SourceError:
                continue  # a row it can't take (a Channel post, an odd timestamp): skipped, as the sync does
            if not e['deleted']:
                events[e['source_id']] = e
        kept, oldest = self.history_keep(account, list(events.values()), state)
        state['cursor'] = start.isoformat()
        state['span'] = WHATSAPP_DAYS if found else min(span * 2, WHATSAPP_WIDE_DAYS)
        return kept, oldest, start <= target

    def history_set_aside(self, stamp):
        """Reads the older messages a finished walk passed by because the service failed on them once more, a day later."""
        for account in self.history_accounts():
            with self.store.connect() as db:
                found = history.get(db, account['id'])
            aside = (found or {}).get('state', {}).get('set_aside') or {}
            if not found or not found['done_at'] or not aside or max(aside.values()) > history.before(stamp, 1):
                continue
            reader, event = self.HISTORY_SOURCES['mail']
            source, events = reader(self.config, account), []
            skipped = Skips('invalid_message')
            try:
                source.profile()  # the right mailbox, as every sync checks
                for ref in list(aside)[:MAIL_PAGE]:
                    try:
                        raw = source.get('messages/' + ref, {'format': 'full'})
                    except SourceError as error:
                        if error.status != 404 and (error.status or 0) < 500:
                            raise
                        continue
                    read = skipped.take(event, account, raw, self.config)
                    if read and read is not SKIPPED:
                        events.append(read)
            except SourceError as error:
                LOG.info('history account=%s waits error=%s', account['id'], error)
                self.history_rest(error)
                return False
            kept, _ = self.history_keep(account, events)
            state = {k: v for k, v in found['state'].items() if k != 'set_aside'}
            if left := dict(list(aside.items())[MAIL_PAGE:]):
                state['set_aside'] = left
            with self.account_fence(account) as live, self.store.connect() as db:
                if live:
                    history.set_state(db, account['id'], state)
            LOG.info('history account=%s read again=%d kept=%d', account['id'], len(aside) - len(left), kept)
            return True
        return False

    def history_connector(self, account, state):
        """One step of a connector's older messages (its history_page: Teams chats, LinkedIn and X messages), newest
        first, back to the target. Only what happened before `upper` is kept: the live sync owns the rest."""
        from machine.sources.connectors import CONNECTOR_HELPERS, load_connector
        module = load_connector(account.get('service'))
        if not module or not hasattr(module, 'history_page'):
            return 0, None, True
        since = time.monotonic()
        events, done = module.history_page(self.config, account, CONNECTOR_HELPERS, state, state['upper'], state['target'],
                                           **({'store': self.store} if getattr(module, 'HISTORY_STORE', False) is True else {}))  # Docs: purges a refused doc
        kept, oldest = self.history_keep(account, [e for e in events if not e.get('deleted') and e['occurred_at'] < state['upper']], state, since)
        return kept, oldest, done

    def history_slack(self, account, state):
        """One page of a Slack connection's older messages, newest first. The conversations are the collector's own
        list (users.conversations: the channels, private channels, direct and group messages the owner is in, never one
        more), most recently active first, each back to the target; then the replies of the threads found on the way.
        Reads only in Slack's slow lane (SLACK_GAP_SECONDS): None when it isn't its turn, so the others go."""
        from machine.bot import collector as bot_collector
        from machine.sources.slack import slack_activity, slack_error, slack_limits, slack_page_names, slack_refused
        event = self.HISTORY_SOURCES['slack'][1]
        live = self.store.checkpoint(account['id']) or {}
        known = {c['id']: c for c in live.get('channels') or [] if isinstance(c, dict) and c.get('id') and not c.get('error')}
        if 'chats' not in state:  # no Slack call: the collector's list as it is now
            state.update(chats=[c['id'] for c in sorted(known.values(), key=slack_activity, reverse=True)], threads=[], cursor=None)
            return 0, None, not state['chats']
        while state['chats'] and state['chats'][0] not in known:
            state.update(chats=state['chats'][1:], cursor=None)  # left it since, or Slack refused it: never read here
        state['threads'] = [t for t in state.get('threads') or [] if t[0] in known]
        if not state['chats'] and not state['threads']:
            return 0, None, True
        if time.time() < float(state.get('next_at') or 0):
            return None
        source = self.slack_source(account)
        left = (self.__dict__.get('collector_rest_until') or {}).get(account['id'], 0) - time.monotonic()
        wait = source.limited_wait()
        if wait > SLACK_WAIT_MAX or left < wait + source.limited_gap():
            return None  # the collector reads now or soon: its read comes first, history takes a later minute
        state['next_at'] = time.time() + SLACK_GAP_SECONDS
        oldest = f"{dt.datetime.fromisoformat(state['target']).timestamp():.6f}"
        latest = f"{dt.datetime.fromisoformat(state['upper']).timestamp():.6f}"
        thread = None if state['chats'] else state['threads'][0]
        channel = known[thread[0] if thread else state['chats'][0]]
        if since := (state.get('from') or {}).get(channel['id']):  # a stretch the live reads left out: from its own last read
            oldest = f'{float(since):.6f}'
        params = {'channel': channel['id'], 'oldest': oldest, 'latest': latest, 'limit': slack_limits(account)['page']}
        if thread:
            params['ts'] = thread[1]
        if state.get('cursor'):
            params['cursor'] = state['cursor']
        try:
            page = source.get('conversations.replies' if thread else 'conversations.history', params)
        except SourceError as error:
            if slack_error(error) == 'slack_invalid_cursor':
                state['cursor'] = None
            elif slack_error(error) != 'slack_thread_not_found' and not slack_refused(error):
                raise
            else:  # gone, no longer the owner's, or refused for this one conversation: on to the next one
                state.update(cursor=None, **({'threads': state['threads'][1:]} if thread else {'chats': state['chats'][1:]}))
            return 0, None, False
        messages = [m for m in page.get('messages') or [] if isinstance(m, dict)]
        names = slack_page_names(self.store, channel, messages)
        left_out = bot_collector.skipped(self.store, self.config, source, account, state, channel, messages, live.get('bot_users'))
        events, went = [], []
        for raw in messages:
            if raw.get('subtype') == 'message_deleted':
                went.append(self.store.tombstone(account['id'], f'{channel["id"]}:{slack_deleted(raw)}'))
                continue
            if thread and raw.get('ts') == thread[1]:
                continue  # the thread's own first message: its conversation's walk has it
            try:
                found = event(account, channel, raw, names)
            except SourceError:
                continue  # a message it can't take, as the sync skips it
            if found['deleted']:
                went.append(found)
            elif found['metadata']['message_ts'] not in left_out:
                events.append(found)
            if not thread and raw.get('reply_count') and len(state['threads']) < SLACK_THREADS_KEEP:
                state['threads'].append([channel['id'], found['metadata']['message_ts']])
        self.history_gone(account, [e for e in went if e])
        kept, found_oldest = self.history_keep(account, events, state)
        state['cursor'] = (page.get('response_metadata') or {}).get('next_cursor') or None
        if not state['cursor']:
            state.update(**({'threads': state['threads'][1:]} if thread else {'chats': state['chats'][1:]}))
        return kept, found_oldest, not state['chats'] and not state['threads']

    def slack_lane_turn(self, account, source, state):
        """Seconds the collector rests before its next read although more is due, or 0. The slow lane (history_slack) only
        reads while the collector rests, and in a busy workspace something is always due: its reads followed each other
        for hours and older messages stood still (2026-12-26). Once in SLACK_TURN_SECONDS (SLACK_TURN_ROUNDS rounds in a
        shared workspace) the lane gets the next minute. Never during a first import, or while a run waits on a read."""
        every, turns, aid = max(SLACK_TURN_SECONDS, SLACK_TURN_ROUNDS * source.round), self.__dict__.setdefault('slack_turns', {}), account['id']
        if state.get('mode') != 'incremental' or time.monotonic() - turns.get(aid, float('-inf')) < every \
                or any((slack_ask(aid, c) or (WAKE,))[0] != WAKE for c in state.get('channels') or ()):
            return 0
        days = self.history_depths().get(aid)
        with self.store.connect() as db:
            found = history.get(db, aid)
            gaps = [r[0] for r in db.execute('SELECT updated_at FROM read_gaps WHERE done_at IS NULL AND account_id=?', (aid,))]
        waits = gaps or days and not (found and found['done_at'] and (found['depth_days'] or 0) >= days)
        if not waits or max([found['updated_at'] if found else '', *gaps]) > history.before(now(), every / 86400) or self.history_hold():
            return 0
        turns[aid] = time.monotonic()
        return source.limited_wait() + source.limited_gap() + STEP_GAP_SECONDS

    def mail_page(self, source, params, state):
        """The page of the mailbox's list the walk is at, or None when its page token is refused (an IMAP folder the
        server numbered again): the next step starts from the top, and what is here already isn't read again."""
        try:
            return source.get('messages', {**params, **({'pageToken': state['token']} if state.get('token') else {})})
        except SourceError as error:
            if error.status != 400 or not state.get('token'):
                raise
            state['token'] = None
            return None

    def history_month(self, accounts, current):
        """The past month's mail for the look back (machine/store/look_back.py), read at once while the new owner waits:
        history like any other, newest first, without Gmail's promotions, social and forums. True when all of it is in;
        False when a mailbox failed or asked to slow down (nothing more is asked then), or MONTH_MAIL or MONTH_SECONDS was
        reached. The ordinary walk starts later from its own place and skips what is here."""
        depths, start, whole = self.history_depths(), time.monotonic(), bool(accounts)
        if start < self.history_rested:
            return False
        for n, account in enumerate(accounts, 1):
            until, left = start + MONTH_SECONDS * n / len(accounts), MONTH_MAIL // len(accounts)
            state = {'upper': self.history_upper(account, current.isoformat()),
                     'target': history.before(current.isoformat(), min(look_back.DAYS, depths.get(account['id']) or 0))}
            done = False
            try:
                while not done and left > 0 and time.monotonic() < until:
                    kept, _, done = self.history_mail(account, state, until)
                    left -= kept
            except Exception as error:  # noqa: BLE001 - the look back goes on with what is in
                LOG.info('look back account=%s waits error=%s', account['id'], error if isinstance(error, SourceError) else type(error).__name__)
                if isinstance(error, SourceError):
                    self.history_rest(error)
            whole = whole and done
        return whole

    @staticmethod
    def imap_stretch(state):
        """The stretch of an IMAP walk's days it is at, (from, to). A folder is listed in the order mail came into it, so what was moved in
        from elsewhere is anywhere between the rest: only a whole stretch says that all of it is here (state `through`), which the server
        picks by date. None for a walk from before the stretches, which ends as it began."""
        if not state.get('stretch'):
            if state.get('token'):
                return None
            state['stretch'] = [state['upper'], state['upper']]
        top, begin = state['stretch']
        found = next((at for days in IMAP_STRETCHES if (at := history.before(begin, days)) < top), state['target'])
        return max(found, state['target']), top

    def history_lead(self, account, source, event, state):
        """Before the ordinary walk, for the look back (machine/app/findings.py): the conversations the owner wrote in during its first stretch, a thread a
        call, and then, when it asks, what the people of its findings sent since. The walk itself goes as ever and skips what is here. It tells no
        `oldest`, since not all of those days are in. A step's (kept, None, False), or None when it is the walk's turn."""
        lead = state.get('lead')
        if lead is None:
            return None
        with self.store.connect() as db:
            if 'begin' not in lead:
                lead['begin'] = max(history.before(now(), look_further.STRETCHES[0]), state['target'])
                lead['over'] = lead['begin'] >= state['upper'] or look_back.whole(db, account['id'], lead['begin'])
            wanted = json.loads(findings.state(db, look_further.MAKER, 'wants:' + account['id']) or '{}') if lead['over'] else {}
        self.history_leads = not lead['over'] or bool(wanted)  # the first to-do waits for this: email files come after it
        if not self.history_leads:
            return None
        after, before = (int(dt.datetime.fromisoformat(at).timestamp()) for at in (lead['begin'], state['upper']))
        words = f'after:{after} before:{before}'
        if wanted:
            kept, more = self.history_from(account, source, event, state, wanted, words)
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.set_state(db, look_further.MAKER, 'wants:' + account['id'], json.dumps(more) if more else None)
            self._look_further_due = not more or self.__dict__.get('_look_further_due', False)
            return kept, None, False
        queue = lead.setdefault('threads', [])
        if len(queue) < MAIL_PAGE and not lead.get('listed'):
            page = self.mail_page(source, {'q': words + ' in:sent', 'maxResults': LEAD_LIST}, lead)
            if page is None:
                return 0, None, False
            had = set(lead.setdefault('had', []))
            new = list(dict.fromkeys(r['threadId'] for r in page.get('messages') or [] if r.get('threadId') and r['threadId'] not in had))
            queue += new
            lead['had'] += new
            lead['token'] = page.get('nextPageToken')
            lead['listed'] = not lead['token']
        raws, taken = [], 0
        for thread in queue[:MAIL_PAGE]:
            try:
                raws += source.get('threads/' + thread, {'format': 'full'}).get('messages') or []
            except SourceError as error:
                if error.status != 404 and ((error.status or 0) < 500 or lead.get('tries', 0) + 1 < MESSAGE_TRIES):
                    if (error.status or 0) >= 500:
                        lead['tries'] = lead.get('tries', 0) + 1
                    if not raws:
                        raise
                    break  # what was read is kept; this one is first in the next step
            lead.pop('tries', None)  # the walk reads it later, message by message, if it has to
            taken += 1
            if len(raws) >= LEAD_MAILS:
                break
        kept = self.history_take(account, event, state, raws)
        lead['threads'] = queue[taken:]
        if lead['listed'] and not lead['threads']:
            state['lead'] = {'begin': lead['begin'], 'over': True}
            self._look_further_due = True
        return kept, None, False

    def history_take(self, account, event, state, raws):
        """Keeps those of these messages that are in the walk's days and not here yet, out of spam, the bin and the drafts."""
        first, last = (dt.datetime.fromisoformat(state[k]).timestamp() * 1000 for k in ('target', 'upper'))
        raws = [m for m in raws if first <= int(m.get('internalDate') or 0) < last and not {'SPAM', 'TRASH', 'DRAFT'} & set(m.get('labelIds') or ())]
        with self.store.connect() as db:
            have = {r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))',
                                             (account['id'], json.dumps([m['id'] for m in raws])))}
        skipped = Skips('invalid_message')  # the walk meets and counts it
        found = [skipped.take(event, account, m, self.config) for m in raws if m['id'] not in have]
        return self.history_keep(account, [e for e in found if e and e is not SKIPPED], state)[0]

    def history_from(self, account, source, event, state, wanted, words):
        """(kept, what is still wanted or None): a page of what these people sent."""
        who = ' '.join('from:' + a for a in wanted['people'])
        page = self.mail_page(source, {'q': words + ' {' + who + '}', 'maxResults': LEAD_LIST}, wanted)
        if page is None:
            return 0, {'people': wanted['people']}
        ids = [r['id'] for r in page.get('messages') or [] if r.get('id')]
        with self.store.connect() as db:
            have = {r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))', (account['id'], json.dumps(ids)))}
        left = [i for i in ids if i not in have and i not in wanted.get('passed', ())]
        raws, passed = [], list(wanted.get('passed', ()))
        for ref in left[:MAIL_PAGE]:
            try:
                raws.append(source.get('messages/' + ref, {'format': 'full'}))
            except SourceError as error:
                if error.status != 404:
                    raise
            passed.append(ref)  # one that is left out (excluded words, a draft) is not asked again
        kept = self.history_take(account, event, state, raws)
        if left[MAIL_PAGE:]:
            return kept, {**wanted, 'passed': passed}
        return kept, {'people': wanted['people'], 'token': page['nextPageToken']} if page.get('nextPageToken') else None

    def history_mail(self, account, state, until=None):
        """One page of the mailbox's older mail (Gmail or Outlook, the read-only sign-in it has), newest first. until:
        history_month's, by time.monotonic(): then no more is read, and Gmail leaves out what the look back never chooses."""
        reader, event = self.HISTORY_SOURCES['mail']
        source = reader(self.config, account)
        source.profile()  # the right mailbox, as every sync checks
        if not until and (led := self.history_lead(account, source, event, state)) is not None:
            return led
        by_stretch = account.get('service') == 'imap' and not until and feature_flags.on(self.config, 'look_further')
        if state.get('stretch') and not until and not by_stretch:  # switched off halfway: the whole walk again, where what is here is only listed
            state.pop('stretch'), state.pop('token', None)
        stretch = self.imap_stretch(state) if by_stretch else None
        after, before = (int(dt.datetime.fromisoformat(at).timestamp()) for at in stretch or (state['target'], state['upper']))
        if before <= after:
            return 0, None, True
        aside = ' -category:promotions -category:social -category:forums' if until and account.get('service', 'gmail') == 'gmail' else ''
        params = {'q': f'after:{after} before:{before}{aside}', 'maxResults': MAIL_PAGE}
        page = self.mail_page(source, params, state)
        if page is None:
            return 0, None, False
        refs = [r['id'] for r in page.get('messages') or [] if isinstance(r, dict) and r.get('id')]
        with self.store.connect() as db:
            have = {r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))',
                                             (account['id'], json.dumps(list(refs))))} if refs else set()
        events, skipped = [], Skips('invalid_message')  # a message it can't take is counted, as the live sync does: the page goes on
        failed, late = None, False
        for ref in refs:
            if ref in have:
                continue  # here already (a signal, or an earlier try of this page): not read again
            if until and time.monotonic() >= until:
                late = True
                break
            try:
                raw = source.get('messages/' + ref, {'format': 'full'})
            except SourceError as error:
                if error.status == 404:
                    continue
                if failed or (error.status or 0) < 500:
                    raise
                failed = ref, error  # the only one: the rest of the page is read, then this one is tried again
                continue
            found = skipped.take(event, account, raw, self.config)
            if found and found is not SKIPPED:
                events.append(found)
        kept, oldest = self.history_keep(account, events, state)
        if late:
            return kept, oldest, False
        before = state.pop('failing', None) or {}  # this page's earlier tries: the message, how often, what they kept
        kept += before.get('kept', 0)
        if failed:
            tries = before.get('tries', 0) + 1 if before.get('id') == failed[0] else 1
            if tries < MESSAGE_TRIES:
                state['failing'] = {'id': failed[0], 'tries': tries, 'kept': kept}
                raise failed[1]
            skipped['failed_message'] += 1
            state['set_aside'] = {**state.get('set_aside', {}), failed[0]: now()}  # read once more later (history_set_aside)
        if skipped.check().note(state):
            LOG.info('history account=%s skipped=%s', account['id'], ','.join(f'{k}:{n}' for k, n in sorted(skipped.items())))
        state['token'] = page.get('nextPageToken')
        if stretch and not state['token']:  # all of it is here: the next one
            state['through'], state['stretch'] = stretch[0], [stretch[0], state['stretch'][1]]
            return kept, oldest, stretch[0] <= state['target']
        return kept, oldest, not state['token']

    def history_calendar(self, account, state):
        """One page of the calendar's earlier meetings (the read-only sign-in it has), over the history window, at most
        CALENDAR_WINDOW_DAYS of it at a time (the window before "all" is one read, as it was), newest window first."""
        reader, event, excluded = self.HISTORY_SOURCES['calendar']
        source = reader(self.config, account)
        timezone = source.profile().get('timeZone') or 'UTC'
        end = state.get('cursor') or state['upper']
        if end <= state['target']:
            return 0, None, True
        earliest = dt.datetime.fromisoformat(end) - dt.timedelta(days=CALENDAR_WINDOW_DAYS)
        start = state['target'] if earliest <= dt.datetime.fromisoformat(state['target']) else earliest.isoformat()
        params = {'singleEvents': True, 'showDeleted': False, 'maxResults': CALENDAR_PAGE,
                  'timeMin': start, 'timeMax': end}
        if state.get('token'):
            params['pageToken'] = state['token']
        page = source.get('events.list', params)
        events = []
        for raw in page.get('items') or []:
            if raw.get('status') == 'cancelled' or excluded(account, raw.get('summary')):
                continue
            e = event(account, raw, timezone)
            if e['occurred_at'] < state['upper']:
                events.append(e)
        kept, oldest = self.history_keep(account, events, state)
        state['token'] = page.get('nextPageToken')
        if state['token']:
            return kept, oldest, False
        if start == state['target']:
            return kept, oldest, True
        state['cursor'] = start  # this window is in: the one before it next
        return kept, oldest, False

    def history_view(self, db, account_ids):
        """For the Connected cards: {account id: {'back_to': 'YYYY-MM', 'done', 'kept'}} (history.progress)."""
        return history.progress(db, account_ids)
