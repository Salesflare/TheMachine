"""The first look in the service (refactor PR 26c): the quick first review on a new install, the dig after it and its
ending on the dashboard, with their timing constants. Moved out of assistant.App as is. A mixin of assistant.App
(APP_MIXINS)."""
import collections
import datetime as dt
import json
import threading
import time

from machine import abilities
from machine.runs import activity
from machine.setup import open_setup
import chat_model
from machine.graph import core as graph
from machine import claude_signin, locale_prefs, night_pause, openclaw_cli, openclaw_off
from machine.app import first_ask, offers
from machine.config import LOG, ROOT
from machine.credentials import own_chatgpt
from machine.delivery.push import mailing_sources
from machine.sources.suggest import suggestions
from machine.store import history, look_back, review_wait
from machine.store.events import as_signals, RUN_SIGNAL_BUDGET, SET_ASIDE_AFTER
from machine.store.first_look import FIRST_ACTIONS, TIP_SOURCES, note_model_check, note_review_signed_out
from machine.store.review import FIRST_LOOK_READ, PREVIEW_DAYS
from machine.text import encoded
import model_check
import model_fallback
from machine import model_family
from machine.fleet import team_connections
from models import claude_plan_route, has_model, included, key_configured, main_model, model_ready
from machine.sources.reading import CALENDAR_SERVICES, MAIL_SERVICES
from timeutil import local_tz, now


# The first look (App.first_look): starts once no new signal came in for this long, tried at most this often, a failed
# try again at most this far apart (minutes, not half an hour: a new owner is waiting for their first to-do)
FIRST_LOOK_SETTLE_SECONDS, FIRST_LOOK_TRIES, FIRST_LOOK_RETRY_SECONDS = 180, 3, 300
FIRST_LOOK_LIMIT_SECONDS = 1800  # after a rate or usage limit: the limit holds that long anyway
FIRST_LOOK_MOVED = ('aborted', 'lost')  # a first look's run stopped from outside (a Gateway restart): not the model's failure
# Before it, a quick first look: as soon as the first page of mail is in, the QUICK_LOOK_SIGNALS of the week that most
# likely need the owner (Store.most_promising: newest first, whatever their age within the week), so the first cards
# come within minutes. A failed try is retried after this long, doubling per failure up to FIRST_LOOK_RETRY_SECONDS.
QUICK_LOOK_HOURS, QUICK_LOOK_SIGNALS, FIRST_LOOK_RETRY_MIN_SECONDS = PREVIEW_DAYS * 24, 20, 120
# The first review keeps digging, a batch of QUICK_LOOK_SIGNALS at a time (most promising first, each to-do shown as it is
# saved), until one of these: FIRST_DIG_CARDS to-dos; nothing of the week left to review; or it used FIRST_DIG_USAGE
# percent of the 5-hour window (a sign-in without usage windows, like an API key: FIRST_DIG_SIGNALS signals reviewed,
# about the same work).
FIRST_DIG_CARDS, FIRST_DIG_USAGE, FIRST_DIG_SIGNALS = 3, 60, 300
# On Included AI a first look with too few to-dos reads the week on to this many: a batch of 40 costs about half a cent
# there, and stopping early is what a new owner notices. Someone's own API key keeps FIRST_DIG_SIGNALS: it is their bill.
FIRST_DIG_SIGNALS_INCLUDED = 1000
# What went differently in a first look's batches, counted per code in the health report (look_reasons): a message too long
# to show whole, a call cut off for time and asked again in halves, a batch that ended unfinished, a run a limit refused
# (usage), a run that failed otherwise (error)
LOOK_REASON = 'first_look_batch:'
LOOK_REASONS = ('too_long', 'cut', 'unfinished', 'usage', 'error')


def look_reasons(marks, runs, unfinished):
    """{code: count} of LOOK_REASONS, without the ones that didn't happen. marks: the milestones, {name: (at, detail)};
    runs: the error code of each of its runs, or None; unfinished: how many of its batches ended unfinished."""
    found = {code: int((marks.get(LOOK_REASON + code) or (0, 0))[1]) for code in LOOK_REASONS}
    limits = sum(error in ('rate_limited', 'usage_limited') for error in runs)
    found.update(unfinished=unfinished, usage=limits, error=sum(bool(error) for error in runs) - limits)
    return {code: count for code, count in found.items() if count}
# The dashboard's bar while it digs (App.first_dig_live): one count over the whole week. The count is what its batches
# saved; between two saves only the bar moves, a signal's width at a time at the pace this install's first batches took
# (this many seconds per signal before one finished)
FIRST_DIG_PACE_SECONDS = 2
FIRST_DIG_HOURS = 24  # a first review that started longer ago than this digs no more (an install from before it dug)
# The first look's ending on the dashboard (App.first_look_done): shown this long after it stopped digging. What its
# reviewer sorted each signal into, by meaning (finish_analysis read), for a summary in counts only.
FIRST_LOOK_DONE_HOURS = 24
FIRST_LOOK_EMPTY_DAYS = 7  # and this long for someone who never had a to-do, with what was read since
# A first look that found this many to-dos or fewer: once the list is empty, its ending shows with its connect offers
# (the dashboard's firstLookEnd), not only after one that found none
FIRST_LOOK_FEW = 1


# While the first review digs (App.first_dig), each next review takes this many of the most promising signals of the
# week (twice the quick look: fewer turns, each with its fixed cost, and fewer pauses between them); the backlog after
# it goes in the regular reviews, spread out under the usage budget.
FIRST_LOOK_NEXT_SIGNALS = 2 * QUICK_LOOK_SIGNALS


# What is left of the week up to this many more goes in that same batch: a batch of a few signals still costs a whole
# turn and its start (2026-11-04: 106 signals went as 20, 40, 40 and 6; the 6 took 51 s)
FIRST_LOOK_TAIL_SIGNALS = FIRST_LOOK_NEXT_SIGNALS // 2


# The longest a new message waits for a review when fewer than min_signals (40) wait: 15 minutes since 2026-11-06,
# 60 before. Shorter batches cost a little more per message; the 10-minute gap between runs stays (gap_seconds).
REVIEW_MAX_WAIT_MINUTES = 15


def review_max_wait(settings):
    """review_worker max_wait_minutes, in minutes. 60 was the shipped default every install copied into its config.json
    (config.example.json), not an owner's choice, so it now means the new default too; any other value is kept."""
    value = (settings or {}).get('max_wait_minutes')
    return REVIEW_MAX_WAIT_MINUTES if value in (None, 60) else value


# A new person's first day, until their first to-do: new mail waits this long instead (a person's, and what can wait for a
# batch), for this many reviews after the first look; then the usual waits. With a to-do already: only the pause between
# two reviews is this short, while a full review's worth still waits (the same reading, sooner)
FIRST_DAY_WAIT, FIRST_DAY_BATCH_WAIT, FIRST_DAY_REVIEWS = 3, 15, 12


def first_day_waits(db, settings, current):
    """review_worker's settings with the first day's shorter waits, while they hold; else the settings as they are."""
    marks = dict(db.execute("SELECT name,at FROM milestones WHERE name IN ('tracking_since','first_dig_done')").fetchall())
    ended = marks.get('first_dig_done')
    if not ended or marks.get('tracking_since', '') < (current - dt.timedelta(hours=night_pause.NEW_INSTALL_HOURS)).isoformat() \
            or db.execute('SELECT count(*) FROM review_runs WHERE started_at>=?', (ended,)).fetchone()[0] >= FIRST_DAY_REVIEWS:
        return settings
    gap = {'gap_seconds': min(FIRST_DAY_WAIT * 60, settings.get('gap_seconds', 600))}
    if db.execute('SELECT 1 FROM suggestions LIMIT 1').fetchone():
        full = db.execute('SELECT count(*) FROM (SELECT 1 FROM events WHERE analyzed_version<version AND deferrals<? LIMIT ?)',
                          (SET_ASIDE_AFTER, RUN_SIGNAL_BUDGET)).fetchone()[0] >= RUN_SIGNAL_BUDGET
        return {**settings, **gap} if full else settings
    usual = review_wait.batch_wait(settings)
    return {**settings, 'max_wait_minutes': min(FIRST_DAY_WAIT, review_max_wait(settings)), 'batch_wait_minutes': usual and min(FIRST_DAY_BATCH_WAIT, usual),
            **gap}


SYSTEM_SERVICES = {'gateway'}  # The Machine's own logs: not a source of the owner's


LOOKED_BACK = ' I also looked through the past month for open questions, bills and bookings.'


def read_since(facts):
    """What a connected AI says while someone never had a to-do: the page's own words (firstLookEnd)."""
    since = dt.datetime.fromisoformat(facts['since']) - dt.timedelta(days=facts['days'])
    return f"Read {facts['read']} messages since {locale_prefs.day_text(since.astimezone(local_tz()).date(), weekday=False)}. Nothing needs you so far."


def first_look_batch(left):
    """How many signals the first look's next batch takes: FIRST_LOOK_NEXT_SIGNALS, or all that is left of the week
    when that is at most FIRST_LOOK_TAIL_SIGNALS more, so no batch of a few comes after it."""
    return max(FIRST_LOOK_NEXT_SIGNALS, left) if left <= FIRST_LOOK_NEXT_SIGNALS + FIRST_LOOK_TAIL_SIGNALS else FIRST_LOOK_NEXT_SIGNALS


def first_look_spent(runs):
    """Tried enough: FIRST_LOOK_TRIES tries; a run stopped from outside (a Gateway restart) is not a try, up to twice as many runs in all."""
    return sum(r['status'] not in ('aborted', 'lost') for r in runs) >= FIRST_LOOK_TRIES or len(runs) >= 2 * FIRST_LOOK_TRIES


def first_look_retry_at(runs, current):
    """When a first look that failed last may be tried again (None: now). A few minutes after the first failure, doubling
    per failure in a row up to FIRST_LOOK_RETRY_SECONDS; a rate limit waits FIRST_LOOK_LIMIT_SECONDS at once."""
    if not runs or runs[-1]['status'] == 'ok' or not runs[-1]['finished_at']:
        return None
    failed = 0
    for run in reversed(runs):
        if run['status'] == 'ok':
            break
        failed += 1
    wait = FIRST_LOOK_LIMIT_SECONDS if runs[-1].get('error') in ('rate_limited', 'usage_limited') else min(
        FIRST_LOOK_RETRY_MIN_SECONDS * 2 ** (failed - 1), FIRST_LOOK_RETRY_SECONDS)
    at = dt.datetime.fromisoformat(runs[-1]['finished_at']) + dt.timedelta(seconds=wait)
    return at.isoformat() if at > current else None


def signal_family(kind):
    """What a signal kind is to the owner, for a count in words: email, meeting (calendar events, meeting notes and
    transcripts), message (chats) or other (notifications, a CRM or payment update)."""
    kind = str(kind or '')
    if kind in ('gmail.message', 'outlook.message', 'ms_graph.message'):
        return 'email'
    if kind.endswith(('.event', '.meeting', '.transcript')) and kind not in ('stripe.event',):
        return 'meeting'
    if kind.endswith('.message'):
        return 'message'
    return 'other'


def signal_unit(config):
    """'email' when every non-system source is a mailbox, else 'message', for first-look counts."""
    services = {a.get('service') for a in (config or {}).get('accounts', []) if a.get('service') not in SYSTEM_SERVICES}
    return 'email' if services and services <= set(MAIL_SERVICES) else 'message'


class FirstLookApp:
    ACTIONS = {}  # its actions are still App.action's own branches

    def mail_backfill(self, db):
        """The first import of a newly connected mailbox, for when the first review of its mail starts.
        'filling': mailboxes whose first import is still going (paging through the last days); one that failed
        is not waited for. 'fresh': mailboxes whose first import is in and that no review has
        finished since. Mailboxes imported before this was recorded count as reviewed."""
        filling, fresh = [], []
        last_ok = db.execute("SELECT max(started_at) FROM review_runs WHERE status='ok'").fetchone()[0] or ''
        for account in self.config.get('accounts', []):
            if account.get('service', 'gmail') not in MAIL_SERVICES:
                continue
            row = db.execute('SELECT state,error FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
            try:
                state = json.loads(row['state'] or '{}') if row else {}
            except (TypeError, ValueError):
                state = {}
            if not row or row['error']:
                continue
            if state.get('mode') == 'bootstrap':
                filling.append(account['id'])
            elif state.get('backfilled_at') and state['backfilled_at'] > last_ok:
                fresh.append(account['id'])
        return {'filling': filling, 'fresh': fresh}

    def first_mail_pending(self, db, mail):
        """Wait for live mail from one mailbox, or for the connected mailboxes to finish empty or fail."""
        boxes = [a['id'] for a in self.config['accounts'] if a.get('service', 'gmail') in MAIL_SERVICES and abilities.signals_on(a)]
        if not boxes:
            return False
        ids = json.dumps(boxes)
        waiting = any(a in boxes for a in mail['filling']) or db.execute(
            'SELECT count(*) FROM checkpoints WHERE account_id IN (SELECT value FROM json_each(?))', (ids,)).fetchone()[0] < len(boxes)
        return waiting and not db.execute('SELECT 1 FROM events WHERE history=0 AND account_id IN (SELECT value FROM json_each(?)) LIMIT 1',
                                          (ids,)).fetchone()

    def first_look(self, db, current=None, wait=True):
        """The first look: on a new install with reviews still off, previews start by itself once a model and a source
        are connected. First a quick one: the QUICK_LOOK_SIGNALS of the week that most likely need the owner, as soon
        as the first page of mail is in, so the first cards come within minutes. Then it digs on, a batch at a time, until
        first_dig stops it; what one batch reviewed is not reviewed again, so no card comes twice. A failed try comes back
        within FIRST_LOOK_RETRY_SECONDS, however often it failed.
        Read-only like any preview: its cards show on the dashboard, nothing is sent, nothing is prepared while reviews
        are off (Store.prepare_first_look, after), nothing is done in any account; turning reviews on stays the owner's choice. None when it is not (or no longer) for this
        install, else its state: 'due' (with `quick` for the quick one), or 'waiting' with why (model, sources,
        settling, mail, retry, or quiet: the mailbox had nothing from the week; a retry with `failing`: Store.reviews_failing).
        wait=False (the dashboard's live view): whether the model can run is the last reading of `models status`, never
        a new one on the request (that goes on beside it): on a busy Machine one took 20 s or more, and the page said
        the Machine was slow. Before the first reading for a main model it says `model` with `starting: True`, as while
        the Gateway starts. Also reported when `review_worker.enabled` is already on (hosted setup turns reviews on
        right after install), until the first look ends, so the dashboard and setup report keep its waiting state."""
        settings = self.config.get('review_worker') or {}
        if settings.get('first_look') is False or not settings.get('enabled') and open_setup.opened(ROOT):  # setup in a terminal asks first
            return None
        enabled = settings.get('enabled')
        if enabled and self.first_look_over(db):
            return None
        runs = [dict(r) for r in db.execute('SELECT status,auto,finished_at,error,window_hours,promising FROM review_runs ORDER BY started_at')]
        quick_runs = [r for r in runs if r['window_hours']]
        if any(not (r['auto'] or enabled and r['promising']) for r in runs):
            return None  # the owner ran their own preview
        if any(r['status'] in ('starting', 'running', 'recovering') for r in runs):
            return None
        current = current or dt.datetime.fromisoformat(now())
        dig = self.first_dig(db, current) if not enabled else None
        if (dig and 'done' in dig) or (not enabled and not dig and any(r['status'] == 'ok' for r in runs)):
            return None  # the first look found enough, looked through the week or used its share; or reviewed before
        digging = bool(quick_runs if enabled else dig)
        quick_done = any(r['status'] == 'ok' for r in quick_runs) or first_look_spent(quick_runs)
        sources = [a['id'] for a in self.config.get('accounts', []) if a.get('service') not in SYSTEM_SERVICES]
        since = (current - dt.timedelta(days=PREVIEW_DAYS)).isoformat()
        marks = ','.join('?' for _ in sources)
        waiting, newest = db.execute(f'SELECT count(*),max(ingested_at) FROM events WHERE analyzed_version<version AND deferrals<? AND occurred_at>=? '
                                     f'AND account_id IN ({marks})', (SET_ASIDE_AFTER, since, *sources)).fetchone() if sources else (0, None)
        batch = min(waiting, QUICK_LOOK_SIGNALS if not quick_done else first_look_batch(waiting))
        out = {'waiting': min(waiting, RUN_SIGNAL_BUDGET), 'total': min(waiting, self.first_dig_signals()), 'batch': batch,
               'days': PREVIEW_DAYS, 'unit': signal_unit(self.config)}
        # With reviews on, model_check_kick already refreshes model readiness. Reporting it must not request a read.
        model_wait = None if enabled else wait
        ready = has_model(self.config, wait=model_wait, unknown=True if wait and model_wait is not None else None)
        answered = ready is None and has_model(self.config, wait=None, answered=db)
        if not (ready or answered):  # not read yet for a new main model: still connecting (or Gateway starting)
            return {**out, 'state': 'waiting', 'why': 'model', **({'starting': True} if ready is None else {})}
        if not (answered or has_model(self.config, wait=model_wait, answered=db)):
            # Signed in, but the AI hasn't answered its real check yet (model_check.py): still checking, or it failed,
            # with the provider's own error for Details, and a usage limit or no credits said as such (model_check.limit_note,
            # kept with the check: the health report says the same to the setup page)
            found = model_check.last(db) or {}
            failed = found.get('model') == main_model(self.config) and found.get('ok') is False
            status = getattr(self, 'model_status', None)
            return {**out, 'state': 'waiting', 'why': 'model_check',
                    **({'error': found.get('error') or '', 'checked_at': found.get('at'),
                        **({'limit': found['limit']} if found.get('limit') else {}), **({'free_tier': True} if found.get('free_tier') else {}),
                        **({'key_refused': True} if found.get('key_refused') else {}),
                        **model_check.no_model(found), **({'unreached': True} if model_check.unreached(found) else {}),
                        **model_check.plan_note(found, status)} if failed else {})}
        mail = self.mail_backfill(db)
        if not quick_done and sources:
            recent = self.quick_first_review(db) if enabled else db.execute(
                f'SELECT count(*) FROM events WHERE analyzed_version<version AND deferrals<? AND occurred_at>=? AND account_id IN ({marks})',
                (SET_ASIDE_AFTER, (current - dt.timedelta(hours=QUICK_LOOK_HOURS)).isoformat(), *sources)).fetchone()[0]
            first_page = (recent or mail['filling']) and self.first_mail_pending(db, mail)
            if first_page:
                return {**out, 'state': 'waiting', 'why': 'mail'}
            if recent:  # with what the look back of a quiet week chose
                quick = {**out, 'waiting': min(recent, QUICK_LOOK_SIGNALS), 'batch': min(recent, QUICK_LOOK_SIGNALS), 'quick': True, 'hours': QUICK_LOOK_HOURS}
                retry = first_look_retry_at(runs, current)
                return {**quick, 'state': 'waiting', 'why': 'retry', 'retry_at': retry, 'failing': self.store.reviews_failing(db)} if retry else {**quick, 'state': 'due'}
        if mail['filling'] and (not waiting or newest > (current - dt.timedelta(minutes=review_max_wait(settings))).isoformat()) \
                and not (digging and waiting):
            return {**out, 'state': 'waiting', 'why': 'mail'}
        if not waiting:
            # After a quick look that left nothing of the week to review, the first look is done
            if any(r['status'] == 'ok' for r in quick_runs):
                return None
            # The mailbox was read and the week had nothing: not "once a source has brought in its first messages"
            boxes = json.dumps([a['id'] for a in self.config['accounts'] if a.get('service', 'gmail') in MAIL_SERVICES])
            read = not mail['filling'] and db.execute("SELECT 1 FROM checkpoints WHERE error IS NULL AND last_success IS NOT NULL AND account_id IN "
                                                      '(SELECT value FROM json_each(?)) LIMIT 1', (boxes,)).fetchone()
            if read and self.look_back_ahead(db, current):  # still reading: the month before it (look_back_step)
                return {**out, 'state': 'waiting', 'why': 'mail', 'month': True}
            return {**out, 'state': 'waiting', 'why': 'quiet' if read else 'sources'}
        if (waiting < RUN_SIGNAL_BUDGET and not mail['fresh'] and not digging and
                newest > (current - dt.timedelta(seconds=FIRST_LOOK_SETTLE_SECONDS)).isoformat()):
            return {**out, 'state': 'waiting', 'why': 'settling',
                    'starts_at': (dt.datetime.fromisoformat(newest) + dt.timedelta(seconds=FIRST_LOOK_SETTLE_SECONDS)).isoformat()}
        retry = first_look_retry_at(runs, current)  # also after a failed quick look: a rate limit holds for both
        if retry:
            return {**out, 'state': 'waiting', 'why': 'retry', 'retry_at': retry, 'failing': self.store.reviews_failing(db)}
        return {**out, 'state': 'due'}

    def look_back_boxes(self, db):
        """The mailboxes the look back reads: the owner's own, with history on."""
        chosen = history.choices(db)
        return [a for a in self.history_accounts() if history.kind(a, self.config) == 'mail' and history.depth(self.config, a, chosen.get(a['id']))]

    def look_back_ahead(self, db, current):
        """Whether the look back is the first look's next part: reviews are on, it never ran, a mailbox is there to read,
        and this Machine is new."""
        since = db.execute("SELECT at FROM milestones WHERE name='tracking_since'").fetchone()
        return bool((self.config.get('review_worker') or {}).get('enabled') and look_back.chosen(db) is None
                    and not (since and since[0] < (current - dt.timedelta(days=look_back.NEW_DAYS)).isoformat()) and self.look_back_boxes(db))

    def look_back_step(self, current, look=None):
        """Once per new person whose week held little for them: a few older mails go to the next review
        (machine/store/look_back.py), read right now when the ordinary history isn't that far yet. look: App.first_look,
        for a week with no message at all. Never an error: the reviews go on without it."""
        boxes = [a['id'] for a in self.config.get('accounts', []) if a.get('service', 'gmail') in MAIL_SERVICES and abilities.signals_on(a)]
        try:
            with self.store.connect() as db:
                way = look_back.due(db, boxes, current, lambda: (look or {}).get('month') or (self.first_dig(db, current) or {}).get('month') == 'ahead')
                if not way:
                    return None
                whole, read = way == 'again' or look_back.reached(db, boxes, current), self.look_back_boxes(db)
            started = time.monotonic()
            whole = whole or self.history_month(read, current)
            try:
                with self.store.connect() as db:
                    ids = look_back.pick(self.store, db, boxes, current, current.astimezone(local_tz()).date())
            except Exception as error:  # noqa: BLE001 - never read the month again and again, or hold up the first look's end
                LOG.warning('look back choice error=%s', type(error).__name__)
                ids, whole = [], way == 'again'
            LOG.info('look back whole=%s seconds=%.1f', whole, time.monotonic() - started)
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                before = look_back.chosen(db)
                db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (look_back.MARK, current.isoformat(), json.dumps(
                    {'ids': sorted({*(before or ()), *ids}), **({} if whole else {'again': True})})))
                as_signals(db, ids)
        except Exception as error:  # noqa: BLE001 - tried again on the next round
            LOG.warning('look back error=%s', type(error).__name__)
            return None
        LOG.info('look back signals=%s', len(ids))
        self._setup_nudge = None  # a mailbox this quiet may get its suggestion now (setup_nudge.quiet_mailbox)
        return len(ids)

    def look_back_ids(self):
        """What the look back chose and no review read yet, for that review's prompt."""
        with self.store.connect() as db:
            return look_back.unread(db) or set()

    def first_look_over(self, db):
        """The first look ended (first_dig_done), or this install reviewed before it had one."""
        return bool(db.execute("SELECT 1 FROM milestones WHERE name='first_dig_done'").fetchone() or (
            db.execute("SELECT 1 FROM review_runs WHERE status='ok' LIMIT 1").fetchone()
            and not db.execute("SELECT 1 FROM milestones WHERE name='first_dig'").fetchone()))

    def first_look_failing(self, db):
        """The first look's last pass failed (not one a restart cut off), so its next may go to another model."""
        row = db.execute("SELECT status FROM review_runs WHERE ((preview=1 AND auto=1) OR window_hours IS NOT NULL OR promising=1) "
                         "AND finished_at IS NOT NULL ORDER BY finished_at DESC LIMIT 1").fetchone()
        return bool(row) and row['status'] not in ('ok', *FIRST_LOOK_MOVED)

    def first_look_model(self, run_id, db):
        """The model a first look's run goes to: None (the main model), or another AI the owner signed in that answered
        its check (model_check.fallback), while the main model fails its check or failed the first look's last pass."""
        if not self.store.first_look_run(run_id, db):
            return None
        model = main_model(self.config)
        fallback = model_check.fallback(db, model)
        if not fallback or not chat_model.REF.fullmatch(fallback) or model_family.astra(fallback):
            return None
        return fallback if not model_check.passed(db, model) or self.first_look_failing(db) else None

    def model_check_kick(self):
        """From the review worker, never blocking it: the AI's real check (model_check.py) in a thread of its own when
        one is due (an AI connected, or a failed check comes round again), and while the first look is still ahead and
        the main model fails it or the first look's last pass failed, a look for another AI to fall back to. Nothing
        while no sign-in or key exists yet (has_model): there is nothing to check."""
        thread = getattr(self, '_model_check_thread', None)
        if thread and thread.is_alive():
            return None
        model = main_model(self.config)
        ended = openclaw_off.on(self.config) and own_chatgpt.status(self.config).get('ended')  # then the check says that, for the owner and the host
        if not model or model_ready(self.config, wait=False) is False and not ended:
            return None
        current = dt.datetime.fromisoformat(now())
        claude, stamp = claude_plan_route(self.config), model_check.sign_in_stamp(self.config)
        with self.store.connect() as db:
            found = model_check.last(db)
            main = model_check.due(found, model, stamp, current, claude)
            # Checked hourly while signed out: after a restart the stored check says it until then (Needs you, reviews held)
            if claude and not main and model_check.signed_out(found, model) and found.get('stamp') == stamp and not claude_signin.refusing():
                claude_signin.refused()
            other = not main and bool(found) and found.get('model') == model and not self.first_look_over(db) and (
                not found.get('ok') or self.first_look_failing(db)) and model_check.due_fallback(found, current) \
                and not model_check.key_refused(db, model)
        if not (main or other):
            if getattr(self, '_agent_warm_again', False):  # a warm-up that got no slot: tried again on a later round
                self._model_check_thread = threading.Thread(target=self.agent_warm_up, name='agent-warm-up', daemon=True)
                self._model_check_thread.start()
                return self._model_check_thread
            return None
        self._model_check_thread = threading.Thread(target=self.model_check_run, args=(model, main), name='model-check', daemon=True)
        self._model_check_thread.start()
        return self._model_check_thread

    def claude_signed_out_hold(self, db):
        """Reviews wait while the main model's last check failed because Claude Code is signed out
        (model_check.signed_out) and no other AI could stand in (an OpenClaw fallback billed apart, or the first look's
        fallback): each would fail the same way. The check's comeback (model_check.recovered_since) starts the next one
        at once. True while they wait."""
        model = main_model(self.config)
        found = model_check.last(db)
        if not model_check.signed_out(found, model) or not claude_plan_route(self.config):
            return False
        primary, fallbacks = model_fallback.configured(self.config)
        return not model_fallback.separate(primary or model, fallbacks, self.config) and not model_check.fallback(db, model)

    def review_signed_out(self):
        """The AI's check just said its sign-in ended: the review that failed last without a reason failed for that, so its
        row says so too (Settings, a hosted Machine's health report)."""
        with self.store.connect() as db:
            note_review_signed_out(db)

    def model_check_run(self, model, main=True, run=None):
        """The check itself (model_check_kick's thread): the main model's when `main`, then, when it failed or the first
        look's last pass did, the other AIs the owner signed in, the first that answers kept as the fallback."""
        try:
            with self.store.connect() as db:
                found = model_check.last(db)
            if main:
                found = model_check.check(found, self.config, model, now(), run, getattr(self, 'model_status', None))
                with self.store.connect() as db:
                    note_model_check(db, found)
                LOG.info('model check ok=%s failed=%s', found['ok'], found['failed'])
                if not found['ok'] and claude_plan_route(self.config) and claude_signin.said_signed_out(found.get('error')):
                    # Claude Code says its sign-in can't be used: the owner's to fix, not a bug, so not in the error reports
                    # (as a usage limit isn't). Needs you says it and the owner is told once (machine/app/ai_signin.py),
                    # also when `claude auth status` still says signed in (claude_signin.refused).
                    claude_signin.refused()
                    self.review_signed_out()
                    LOG.info('model check signed out')
                elif model_check.oauth_signed_out(self.config, found, model):
                    self.review_signed_out()
                    LOG.info('model check signed out')  # the delivery worker tells the owner once per lapse
                elif not found['ok'] and model_check.limit(found.get('error')) == 'limit':
                    # the owner's plan resting, not a bug: it lifts by itself. Only for a limit in the provider's own words:
                    # one read from a full plan alone (model_check.plan_full) still reaches the error reports
                    LOG.info('model check usage limit')
                elif found.get('key_refused'):
                    LOG.info('model check key refused')  # the owner's own key: theirs to replace, not a bug (Needs you says so)
                elif found.get('no_model') or found.get('resting'):
                    LOG.info('model check: this key does not have the model, or OpenClaw rests it')  # the owner's project to change, not a bug
                elif found.get('limit') == 'quota' and key_configured(self.config, model):
                    LOG.info('model check out of credits')  # the owner's own key's account: theirs to top up (Needs you says so)
                elif not found['ok']:
                    # In the error reports too (a signature, the provider's words normalized): a log line alone never
                    # reached them, and a check that failed on every Machine on a Claude sign-in went unseen (2026-11-16)
                    self.store.record_error('service', 'ModelCheckFailed', found.get('error') or '', 'machine/app/first_look.py', 'model_check_run')
                    claude_signin.stale()  # a Claude sign-in that ended shows on Needs you at the next poll, not an hour later
                if found['ok']:
                    claude_signin.answered()
                    wake = getattr(self.store, 'first_look_wake', None)
                    if wake is not None:
                        wake.set()
                    self.agent_warm_up(run)
            with self.store.connect() as db:
                look = not self.first_look_over(db) and (not found['ok'] or self.first_look_failing(db)) and not found.get('key_refused')
            if not look:
                return found
            catalog = getattr(self, 'chat_catalog', None)
            models = catalog.refresh(self.config) if catalog else chat_model.read_catalog(self.config)
            other = model_check.look_for_fallback(found, self.config, model, models, now(), dt.datetime.fromisoformat(now()), run)
            if other is not None:
                with self.store.connect() as db:
                    note_model_check(db, other)
                wake = getattr(self.store, 'first_look_wake', None)
                if wake is not None and other.get('fallback'):
                    wake.set()
                LOG.info('model check fallback=%s', bool(other.get('fallback')))
                found = other
            return found
        except openclaw_cli.SlotBusy:
            # Another `openclaw` command held the slot all along: nothing was checked, nothing saved, so the check (or
            # the look for a fallback) is due again on the next round. Not a failure: no error report, no stale sign-in.
            LOG.info('model check busy')
            return None
        except Exception as error:  # noqa: BLE001 - checked again on a later round
            LOG.error('model check error=%s', type(error).__name__)
            return None

    def agent_warm_up(self, run=None):
        """Once per start, after the AI's check passed and before any review ran: the Gateway's agent runtime readied
        for the first look (model_check.warm_up, no model call), so the first review reaches the model sooner. A stand-in
        check (`run`, the tests') warms only through `self.model_warm_up`, never the real Gateway. Background work: while
        another `openclaw` command runs it waits for a later round of model_check_kick (openclaw_cli.SlotBusy)."""
        warm = getattr(self, 'model_warm_up', None) or (model_check.warm_up if run is None else None)
        self._agent_warm_again = False
        if not warm or getattr(self, '_agent_warmed', False):
            return None
        with self.store.connect() as db:
            if self.first_look_over(db) or db.execute('SELECT 1 FROM review_runs LIMIT 1').fetchone():
                return None
        self._agent_warmed = True
        try:
            ok, seconds = warm(self.config)
        except openclaw_cli.SlotBusy:
            self._agent_warmed, self._agent_warm_again = False, True
            LOG.info('agent warm-up busy')
            return None
        LOG.info('agent warm-up ok=%s seconds=%.1f', ok, seconds)
        return ok

    def quick_first_review(self, db):
        """How many signals the first review after reviews turned on looks at, quickly: the week's most promising (the
        last QUICK_LOOK_HOURS, at most QUICK_LOOK_SIGNALS). 0 once any review or look finished well, or after
        FIRST_LOOK_TRIES tries (first_dig carries on from there), so an install that has reviewed before never gets one."""
        if db.execute("SELECT 1 FROM review_runs WHERE status='ok'").fetchone():
            return 0
        tries = [dict(r) for r in db.execute('SELECT status FROM review_runs WHERE preview=0 AND window_hours IS NOT NULL')]
        if tries and first_look_spent(tries):
            return 0
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=QUICK_LOOK_HOURS)).isoformat()
        recent = db.execute(f'SELECT count(*) FROM events WHERE analyzed_version<version AND deferrals<? AND occurred_at>=? AND {review_wait.CONNECTED}',
                            (SET_ASIDE_AFTER, since, review_wait.connected(self.config.get('accounts')))).fetchone()[0]
        return min(recent + len(look_back.unread(db) or ()), QUICK_LOOK_SIGNALS)

    def first_dig(self, db, current=None):
        """The first review digging on until it has something to show (FIRST_DIG_CARDS etc.). None when this install
        had no quick first review (it reviewed before); {'done': why} once it stopped, for good: 'cards' (FIRST_DIG_CARDS
        to-dos since it started), 'covered' (nothing of the last PREVIEW_DAYS left to review), 'usage' (first_dig_spent) or
        'expired' (it started more than FIRST_DIG_HOURS ago); else {'cards', 'left'}: it digs on, next with the most promising of the `left` signals of the week.
        With the week read and fewer than FIRST_DIG_CARDS to-dos it goes on with the look back (machine/store/look_back.py): 'month' is
        'ahead' until App.look_back_step read and chose its mails, then 'on', those mails among the `left`."""
        done = db.execute("SELECT detail FROM milestones WHERE name='first_dig_done'").fetchone()
        if done and not self.first_dig_reopen(db, done[0]):
            return {'done': done[0]}
        start = db.execute('SELECT min(started_at) FROM review_runs WHERE window_hours IS NOT NULL').fetchone()[0]
        if not start:
            return None
        current = current or dt.datetime.fromisoformat(now())
        reopened = db.execute("SELECT at FROM milestones WHERE name='first_dig_reopened'").fetchone()
        since = max(start, reopened[0] if reopened else '')  # a reopened look gets its own FIRST_DIG_HOURS
        cards = db.execute('SELECT count(*) FROM suggestions WHERE created_at>=?', (start,)).fetchone()[0]
        sources = [a['id'] for a in self.config.get('accounts', []) if a.get('service') not in SYSTEM_SERVICES]
        left = db.execute(f"SELECT count(*) FROM events WHERE analyzed_version<version AND deferrals<? AND occurred_at>=? "
                          f"AND account_id IN ({','.join('?' for _ in sources)})",
                          (SET_ASIDE_AFTER, (current - dt.timedelta(days=PREVIEW_DAYS)).isoformat(), *sources)).fetchone()[0] if sources else 0
        older = look_back.unread(db, sources)
        left, month = left + len(older or ()), None if older is None else 'on'
        why = 'cards' if cards >= FIRST_DIG_CARDS else 'usage' if self.first_dig_spent(db, start) else \
            'expired' if since < (current - dt.timedelta(hours=FIRST_DIG_HOURS)).isoformat() else None
        if why != 'cards' and (why or not left and not self.mail_backfill(db)['filling']):
            active = db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') "
                                "AND (window_hours IS NOT NULL OR promising=1) LIMIT 1").fetchone()
            if not active and not why and self.look_back_ahead(db, current):
                month = 'ahead'
            else:
                why = None if active else why or 'covered'
        if why:
            db.execute("INSERT OR IGNORE INTO milestones(name,at,detail) VALUES('first_dig_done',?,?)", (now(), why))
            LOG.info('first review done why=%s cards=%s', why, cards)
            return {'done': why}
        return {'cards': cards, 'left': left, **({'month': month} if month else {})}

    def first_dig_reopen(self, db, why):
        """A first look that ended as 'usage' with no to-do, on runs the provider refused for a limit, digs again, once,
        as soon as the AI answers its check (model_check.answering). Before 2026-12-06 first_dig_spent counted refused
        runs, so a key that refused every turn ended the first look as "used its share" with nothing found; today's
        count says whether its share was really used. True when it reopened (first_dig_reopened, kept)."""
        if why != 'usage' or not model_check.answering(db) or \
                db.execute("SELECT 1 FROM milestones WHERE name='first_dig_reopened'").fetchone():
            return False
        start = db.execute('SELECT min(started_at) FROM review_runs WHERE window_hours IS NOT NULL').fetchone()[0]
        if not start or self.first_dig_spent(db, start) \
                or db.execute('SELECT 1 FROM suggestions WHERE created_at>=? LIMIT 1', (start,)).fetchone() \
                or not db.execute("SELECT 1 FROM review_runs WHERE started_at>=? AND error IN ('rate_limited','usage_limited') LIMIT 1",
                                  (start,)).fetchone():
            return False
        ended = db.execute("SELECT at FROM milestones WHERE name='first_dig_done'").fetchone()[0]
        db.execute("DELETE FROM milestones WHERE name='first_dig_done'")
        db.execute("INSERT OR IGNORE INTO milestones(name,at,detail) VALUES('first_dig_reopened',?,?)",  # the ending it replaces
                   (now(), encoded({'why': why, 'at': ended})))
        LOG.info('first review reopened why=refused')
        return True

    def first_dig_live(self, db, current=None):
        """While the first look digs (first_dig, from its quick first review on, also between its batches): how far it got
        over the week, so the dashboard shows one bar that keeps moving until it has its to-dos or has read the week,
        instead of All clear between batches. {'read': signals its batches saved so far, 'total': read plus the week's
        signals left (at most first_dig_signals in all while more are left), 'todos', 'goal': FIRST_DIG_CARDS, 'days' (the look
        back's once it is at it, with 'month': first_dig),
        'pace': seconds per signal of the batch that runs now, at the time its last finished batch took (FIRST_DIG_PACE_SECONDS before one finished), 'unit': 'email' when
        every source is a mailbox, else 'message', 'names': who it reads about (Store.first_look_names), 'first': the first
        to-do it found, {'id', 'title'}, or None}. None once it stopped, or on an install that had no first look. Counts,
        names and a to-do title only, never a message's text. 'failing': Store.reviews_failing."""
        dig = self.first_dig(db, current)
        if not dig or 'left' not in dig:
            return None
        # What a batch saved counts at once, also while its run is still ending: its signals have left `left` by then, so
        # counting them only after the run ended made the total dip by a batch for a moment (2026-11-04: 82, then 102)
        # A batch takes about as long whatever its size (its turn's steps, not its signals: 2026-11-04, 20 signals took
        # 135 s, 40 took 91 s), so the pace is the last batch's time spread over the batch that runs now
        read, last, size, runs = 0, None, None, []
        for run in db.execute("SELECT run_id,status,started_at,finished_at,planned FROM review_runs WHERE (preview=1 AND auto=1) OR window_hours IS NOT NULL OR promising=1 "
                              "ORDER BY started_at"):
            runs.append(run['run_id'])
            items = sum(len(json.loads(row[0] or '[]')) for row in db.execute(
                "SELECT items FROM analyses WHERE owner_run=? AND status='complete'", (run['run_id'],)))
            read += items
            if items and run['finished_at']:
                last = max(0.0, (dt.datetime.fromisoformat(run['finished_at']) - dt.datetime.fromisoformat(run['started_at'])).total_seconds())
            if run['status'] in ('starting', 'running', 'recovering'):
                size = run['planned']
        size = size or min(dig['left'], first_look_batch(dig['left']))
        pace = min(30, max(1, round(last / size))) if last and size else FIRST_DIG_PACE_SECONDS
        total = read + dig['left']
        if dig['left'] and total > self.first_dig_signals():
            total = max(self.first_dig_signals(), read + min(dig['left'], FIRST_LOOK_NEXT_SIGNALS))
        # The live first look: who it reads about, the first to-do's title the moment it is saved, and whether all it
        # reads is mail ('email') or also other messages; from what its batches already wrote, no model call
        start = db.execute('SELECT min(started_at) FROM review_runs WHERE window_hours IS NOT NULL').fetchone()[0]
        first = db.execute('SELECT id,title FROM suggestions WHERE created_at>=? AND ' + activity.SHOWN + ' ORDER BY created_at LIMIT 1',
                           (start, now())).fetchone() if dig['cards'] else None
        return {'read': read, 'total': total, 'todos': dig['cards'], 'goal': FIRST_DIG_CARDS, 'pace': pace,
                'days': look_back.DAYS if dig.get('month') else PREVIEW_DAYS, **({'month': dig['month']} if dig.get('month') else {}),
                'unit': signal_unit(self.config), 'names': self.store.first_look_names(db, runs, self.config.get('owner_name')),
                'first': {'id': first['id'], 'title': first['title']} if first else None, 'failing': self.store.reviews_failing(db)}

    def first_look_ending(self, db, current=None):
        """An ending still shown in To-dos: a day, or FIRST_LOOK_EMPTY_DAYS until the first to-do ever. An expired look only
        shows if it failed."""
        current = current or dt.datetime.fromisoformat(now())
        row = db.execute("SELECT at,detail FROM milestones WHERE name='first_dig_done' AND at>=?",
                         ((current - dt.timedelta(days=FIRST_LOOK_EMPTY_DAYS)).isoformat(),)).fetchone()
        if row and row['at'] < (current - dt.timedelta(hours=FIRST_LOOK_DONE_HOURS)).isoformat() and db.execute('SELECT 1 FROM suggestions LIMIT 1').fetchone():
            return None
        return row if row and (row['detail'] != 'expired' or self.first_look_failing(db)) else None

    def first_look_done(self, current=None):
        """The first look's ending, for the dashboard: what it read and what came of it, so an empty list says what the
        Machine did instead of only "Nothing to report". Shown for FIRST_LOOK_DONE_HOURS after it stopped digging, longer without a to-do (first_look_ending)
        (first_dig: found its to-dos, looked through the week, used its share or failed). Counts
        and codes only, never a message's text: {'at', 'days', 'kinds': {email, meeting, message, other}, 'read': the
        groups its reviewer sorted them into (FIRST_LOOK_READ, finish_analysis read; empty when it gave none), 'todos',
        'acted' (the owner decided a to-do since), 'next': the setup steps that would help most ('calendar': no calendar
        connected; 'inbox': one mailbox only), 'since': when its reading began, once later reviews' messages count along (no to-do
        yet), 'month': the look back went through the whole month (machine/store/look_back.py; its mails don't count in 'kinds'), 'connect': with FIRST_LOOK_FEW to-dos or fewer, sources that mail the owner
        often and aren't connected (first_look_connect)}. None before, after, or on an install that had no first look."""
        current = current or dt.datetime.fromisoformat(now())
        with self.store.connect() as db:
            ending = self.first_look_ending(db, current)
            if not ending:
                return None
            ended = ending['at']
            runs = [r[0] for r in db.execute('SELECT run_id FROM review_runs WHERE ((preview=1 AND auto=1) OR window_hours IS NOT NULL OR promising=1) '
                                             'AND started_at<=?', (ended,))]
            if not runs:
                return None
            start = db.execute("SELECT min(started_at) FROM review_runs WHERE run_id IN (SELECT value FROM json_each(?))", (json.dumps(list(runs)),)).fetchone()[0]
            seen = {}
            for row in db.execute("SELECT items FROM analyses WHERE status='complete' AND owner_run IN (SELECT value FROM json_each(?))", (json.dumps(list(runs)),)):
                for item in json.loads(row['items'] or '[]'):
                    if not item.get('deferred'):
                        seen[int(item['id'])] = item.get('read') or seen.get(int(item['id']))
            older = look_back.chosen(db) or set()
            kinds, read = collections.Counter(), collections.Counter(g for i, g in seen.items() if g in FIRST_LOOK_READ and i not in older)
            ids = sorted(set(seen) - older)
            for n in range(0, len(ids), 500):
                chunk = ids[n:n + 500]
                kinds.update(signal_family(r[0]) for r in db.execute(f"SELECT kind FROM events WHERE id IN ({','.join('?' * len(chunk))})", chunk))
            # Its to-dos up to when its last batch ended: a batch still running as it stopped digging saves its to-dos
            # after that, and its reads already count above (2026-11-09: "found 3 to-dos" over a list of 4)
            last = db.execute(f"SELECT max(CASE WHEN status IN ('starting','running','recovering') THEN ? ELSE coalesce(finished_at,?) END) "
                              f"FROM review_runs WHERE run_id IN ({','.join('?' * len(runs))})", (current.isoformat(), ended, *runs)).fetchone()[0]
            todos = db.execute('SELECT count(*) FROM suggestions WHERE created_at>=? AND created_at<=?', (start, max(ended, last or ''))).fetchone()[0]
            acted = bool(db.execute('SELECT 1 FROM decisions WHERE source IN (' + ','.join('?' * len(TIP_SOURCES)) + ') AND choice IN ('
                                    + ','.join('?' * len(FIRST_ACTIONS)) + ') AND created_at>=? LIMIT 1', (*TIP_SOURCES, *FIRST_ACTIONS, start)).fetchone())
            # After its first day, someone who never had a to-do sees what was read up to now: the regular reviews' messages
            # count along, by kind (they sort none into groups)
            since, month = None, look_back.looked(db)
            if not todos and ended < (current - dt.timedelta(hours=FIRST_LOOK_DONE_HOURS)).isoformat():  # shown that long: none ever (first_look_ending)
                more = {int(i['id']) for r in db.execute("SELECT items FROM analyses WHERE status='complete' AND finished_at>?", (ended,))
                        for i in json.loads(r['items'] or '[]') if not (i.get('deferred') or i.get('excluded'))} - set(seen) - older
                if more:
                    kinds.update(signal_family(r[0]) for r in db.execute('SELECT kind FROM events WHERE id IN (SELECT value FROM json_each(?))', (encoded(sorted(more)),))
                                 if not str(r[0]).startswith(('machine.', 'gateway.')))
                    read, since = collections.Counter(), start
            failed = (not seen or ending['detail'] == 'expired') and self.first_look_failing(db)
        services = [a.get('service') for a in self.config.get('accounts', []) if a.get('service') not in SYSTEM_SERVICES]
        nxt = [step for step, missing in (('calendar', not any(s in CALENDAR_SERVICES for s in services)),
                                          ('inbox', sum(s in MAIL_SERVICES for s in services) == 1)) if missing]
        connect = self.first_look_connect(services) if todos <= FIRST_LOOK_FEW else []
        return {'at': ended, 'days': PREVIEW_DAYS, 'kinds': dict(kinds), 'read': dict(read), 'todos': todos, 'acted': acted, 'next': nxt,
                'connect': connect, **({'since': since} if since else {}),
                **({'month': True} if month else {}), **({'failed': True} if failed else {})}

    def first_look_shown(self):
        """first_look_done for the owner's own dashboard: with what to ask and the next meeting (first_ask.py), names and a
        title, which the counts alone (a connected AI's get_started) never carry."""
        done = self.first_look_done()
        ask = first_ask.view(self, done)
        return {**done, 'ask': ask} if ask else done

    def first_look_connect(self, services):
        """For an ending with few to-dos: the services that mail the owner often and aren't connected (mailing_sources), at
        most two as [{service, label}], so it offers "Connect Slack" rather than an empty ask. Worked out at most every 10
        minutes (the dashboard asks every few seconds); connecting one drops it at once."""
        key = tuple(sorted(str(s) for s in services))
        cached = getattr(self, '_first_look_connect', None)
        if cached and cached[1] == key and time.monotonic() - cached[0] < 600:
            return cached[2]
        with self.store.connect() as db:
            no = offers.declined_sources(db)
            found = [{'service': s, 'label': label} for s, label in mailing_sources(db, self.config) if s not in no][:2]
        self._first_look_connect = (time.monotonic(), key, found)
        return found

    def connect_suggested(self, sources, unfinished=()):
        """Connections, + Add: Suggested for you (machine/sources/suggest.py), [] when nothing has a signal. Worked out at
        most every 10 minutes for the same tiles; connecting one, or a setup failing, works it out again at once."""
        if getattr(self, 'store', None) is None:
            return []
        with self.store.connect() as db:
            no = offers.declined_sources(db)  # said to a connected AI: no here too
        sources, unfinished = [s for s in sources if s.get('name') not in no], [u for u in unfinished if u not in no]
        team = team_connections.used(getattr(self, 'fleet', None))
        key = (tuple(sorted(str(s.get('name')) for s in sources if not s.get('connected'))), tuple(sorted(set(unfinished))), tuple(sorted(team.items())))
        cached = getattr(self, '_connect_suggested', None)
        if cached and cached[1] == key and time.monotonic() - cached[0] < 600:
            return cached[2]
        try:
            with self.store.connect() as db:
                found = suggestions(db, sources, unfinished, team=team)
        except Exception as error:  # noqa: BLE001 - + Add shows its list without them
            LOG.warning('connect suggestions error=%s', type(error).__name__)
            return []
        self._connect_suggested = (time.monotonic(), key, found)
        return found

    def note_dig_start(self, db):
        """Where the 5-hour window stood when the first review started, so first_dig_spent counts only its own share."""
        db.execute("INSERT OR IGNORE INTO milestones(name,at,detail) VALUES('first_dig',?,?)", (now(), encoded(self.short_window() or {})))

    def note_look_reason(self, code):
        """Counts a LOOK_REASONS code that happened in a batch of the first look, for first_cards_report: never content."""
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES(?,?,'1') ON CONFLICT(name) DO UPDATE SET detail=CAST(detail AS INTEGER)+1",
                       (LOOK_REASON + code, now()))

    def first_dig_spent(self, db, start):
        """The first review used its share: FIRST_DIG_USAGE percent of the 5-hour window since it started (all of the
        window's use when it reset since), or first_dig_signals signals on a sign-in without usage windows."""
        window = self.short_window()
        if window:
            row = db.execute("SELECT detail FROM milestones WHERE name='first_dig'").fetchone()
            try:
                before = json.loads(row[0] or '{}') if row else {}
            except ValueError:
                before = {}
            same = before.get('used') is not None and (before.get('reset') == window['reset'] or (
                isinstance(before.get('reset'), (int, float)) and isinstance(window['reset'], (int, float)) and abs(before['reset'] - window['reset']) < 600))
            return window['used'] - (before['used'] if same else 0) >= FIRST_DIG_USAGE
        # Only what was really read counts, not what its runs set out to read: runs the provider refused ended a first look
        # with nothing found (2026-12-06), and a batch that ended unfinished counted as 160 signals for its 40 (2026-12-23)
        read = db.execute("SELECT coalesce(sum(json_array_length(items)),0) FROM analyses WHERE status='complete' AND owner_run IN "
                          '(SELECT run_id FROM review_runs WHERE started_at>=?)', (start,)).fetchone()[0]
        return read >= self.first_dig_signals()

    def first_dig_signals(self):
        """How many signals a first look reads at most on a sign-in without usage windows."""
        return FIRST_DIG_SIGNALS_INCLUDED if included(self.config) else FIRST_DIG_SIGNALS
