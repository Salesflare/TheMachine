"""Drafts ahead while reviews are far behind (machine/store/ahead_hold.py): whether a draft a review asks for waits, and the
step that starts the ones that waited. A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import json
import time
import urllib.parse
import urllib.request
import uuid

from connectors.todoist import NoRedirect  # never forwards the credential to a redirect target
from machine.app.model_pacing import month_used_up
from machine.config import LOG
import model_service
import models
from machine.sources import reading as sources
from machine.store import ahead_budget, ahead_hold, ahead_rank, review_catch_up
from machine.store.cards import pressing
from machine.store.review import signal_weight
from timeutil import now

CHECK_SECONDS = 60  # how often the step asks again whether the Machine is still behind
BUDGET_SECONDS = 900  # how often Included AI's month is asked for (included_budget)
BUDGET_KEPT_HOURS = 24  # the last answer counts this long while the control plane can't be reached; none after
RUN_HOURS = 1  # a draft ahead started this long before the answer is in its cost; later ones are kept aside


class AheadHoldApp:
    ACTIONS = {}  # no actions: suggest asks, the preparation worker runs the step

    def ahead_per_day(self):
        """(drafts ahead a day, why): 0 and 'off' with prepare_ahead off or a room of 0; the config's room
        (ahead_budget.day_room) and 'cap'; on Included AI no more than its month allows (ahead_budget.included_room),
        'included_budget', which may be 0."""
        per_day = ahead_budget.day_room(self.config)
        if per_day <= 0:
            return 0, 'off'
        if not self.drafts_included():
            return per_day, 'cap'
        return min(per_day, self.included_per_day()), 'included_budget'

    def drafts_included(self):
        return models.included(self.config) or (self.background_override('preparation') or ('',))[0] == models.INCLUDED

    def note_ahead_open(self):
        """The first authenticated status read of a page, not a poll or the desktop robot's look."""
        self.ahead_open_until = time.monotonic() + ahead_rank.OPEN_SECONDS
        self.ahead_rank_at = -ahead_rank.CHECK_SECONDS

    def ahead_rank_step(self):
        """Keep the first few ready. After an open, fill down in the same order, one draft at a time."""
        top = max(0, min(10, int(self.config.get('prepare_ahead_top', ahead_rank.TOP))))
        tick = time.monotonic()
        if not top or tick - getattr(self, 'ahead_rank_at', -ahead_rank.CHECK_SECONDS) < ahead_rank.CHECK_SECONDS:
            return
        opened = tick < getattr(self, 'ahead_open_until', 0)
        current = dt.datetime.fromisoformat(now())
        since = (current - dt.timedelta(days=1)).isoformat()
        concurrent = int(self.config.get('preparation_concurrency', 3))
        with self.store.connect() as db:
            if self.owner_preparation_waiting(db) or ahead_rank.busy(db, concurrent):
                return
        per_day, why = self.ahead_per_day()
        if not per_day:
            return
        self.ahead_rank_at = tick
        with self.store.connect() as db:
            if (not self.store.first_magic_done(db) or ahead_rank.spent(db, since) >= ahead_rank.DAILY
                    or not self.store.ahead_started_room(db, per_day, follow_ups=why == 'included_budget')
                    or self.ahead_pause(db=db) or self.reviews_behind(db)):
                return
            cards = ahead_rank.candidates(db, current, self.goals_lift)
            for card in cards if opened else cards[:top]:
                sid = card['id']
                key = ahead_rank.decision(db, sid, card['event_ids'])
                ids = json.loads(card['event_ids'])
                part = key and self.store.ahead_part(db, card['urgent'], card['due'], ids)
                if key and self.store.ahead_room(per_day, _db=db, why=why, part=part):
                    break
            else:
                return
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if self.owner_preparation_waiting(db) or ahead_rank.busy(db, concurrent):
                return
            if (ahead_rank.decision(db, sid, card['event_ids']) == key
                    and self.store.ahead_room(per_day, _db=db, why=why, part=part)):
                self.store.start_ahead(db, sid, key, told=True)
                LOG.info('draft ahead started why=%s', 'dashboard' if opened else 'ranked')
                # Look again as soon as that draft is ready, with the latest order.
                self.ahead_rank_at = -ahead_rank.CHECK_SECONDS
                return sid

    def included_per_day(self):
        """Drafts a day Included AI's month allows (ahead_budget.included_room): drafts ahead and automated follow-ups
        together, since both run on its drafts model. 0 while its month is unknown."""
        # Read as last asked (the preparation worker asks, never a save), so a save never waits on the control plane
        budget = getattr(self, 'included_budget_seen', (None, None))[1]
        current = dt.datetime.fromisoformat(now())
        if budget and current - dt.datetime.fromisoformat(budget['at']) > dt.timedelta(hours=BUDGET_KEPT_HOURS):
            budget = None
        room = 0
        if budget:
            month = current.astimezone(dt.timezone.utc).replace(day=1, hour=0, minute=0, second=0, microsecond=0).isoformat()
            covered = (dt.datetime.fromisoformat(budget['at']) - dt.timedelta(hours=RUN_HOURS)).isoformat()
            with self.store.connect() as db:
                pending = ahead_budget.drafts_since(db, covered)
                room = ahead_budget.included_room(budget, ahead_budget.drafts_since(db, month) - pending, pending,
                                                  ahead_budget.idle_days(db, current), current.timestamp())
        return room

    def included_budget(self, fresh=False):
        """This Machine's Included AI month from its control plane (GET /api/included-ai/budget, with its broker
        credential, as Todoist's refresh), asked at most every BUDGET_SECONDS from ahead_hold_step, or now when `fresh`
        (a refusal for its cap: model_pacing.note_usage_limit): its amounts and reset as numbers, whether the account
        counts the month as used up ('used_up', once it says) and has their own AI doing the work meanwhile ('over'), and
        when it was asked ('at'). The last answer while it
        can't be reached; None before any."""
        at, kept = getattr(self, 'included_budget_seen', (None, None))
        if at is not None and time.monotonic() - at < BUDGET_SECONDS and not fresh:
            return kept
        try:
            parts = urllib.parse.urlsplit(str((self.config.get('google_broker') or {}).get('url') or ''))
            if parts.scheme != 'https' or not parts.netloc:
                raise ValueError  # no control plane to ask
            request = urllib.request.Request(f'https://{parts.netloc}/api/included-ai/budget',
                                             headers={'Authorization': 'Bearer ' + sources.credential(self.config, 'google-broker')})
            with urllib.request.build_opener(NoRedirect()).open(request, timeout=10) as answer:
                found = json.loads(answer.read(10_000))
            kept = {k: float(found[k]) for k in ('used', 'drafts_used', 'cap', 'resets_at')} | {'at': now()} \
                | {k: found[k] for k in ('used_up', 'over') if isinstance(found.get(k), bool)}
        except (OSError, ValueError, KeyError, TypeError) as error:
            LOG.info('included budget unavailable error=%s', type(error).__name__)
        self.included_budget_seen = (time.monotonic(), kept)
        return kept

    def plan_windows(self):
        """Whether the AI sign-in reports usage windows that count now. An API key, Azure or a local model has none, and
        neither has a Machine whose fallback billed apart carries the work: nothing to keep for reviews, no hold. None:
        not read yet (a restart)."""
        if getattr(self, 'model_usage', None) is None and not self.fallback_covers():
            return None
        return any(isinstance(w.get('used'), (int, float)) for p in self.paced_usage() or [] for w in p.get('windows') or [])

    def reviews_behind(self, db):
        """Reviews are on, on a plan, and far behind (review_catch_up.waits); while drafts already wait, until caught up."""
        if not (self.config.get('review_worker') or {}).get('enabled') or not self.plan_windows():
            return False
        runs = ahead_hold.EASE_RUNS if ahead_hold.under_way(db) else review_catch_up.BEHIND_RUNS
        return review_catch_up.waits(db, [a['id'] for a in self.config['accounts']], signal_weight, dt.datetime.fromisoformat(now()), runs)

    def ahead_waits(self, args):
        """Whether the draft a review asked for with this to-do waits: never pressing work, one that closes soon, a new
        owner's first ones or a to-do another turn saves."""
        current = dt.datetime.fromisoformat(now())
        if pressing(args.get('urgent') is True, args.get('due')) or args.get('expires_at') and ahead_hold.soon(args['expires_at'], current):
            return False
        with self.store.connect() as db:
            return (ahead_hold.from_review(db, args['event_ids']) and self.store.first_magic_done(db) and not ahead_hold.new_owner(db, current)
                    and self.reviews_behind(db))

    def ahead_hold_step(self):
        """Every few seconds: the drafts that waited, dropped or started (ahead_hold.ready), inside the usage budget and
        the day's room, as many as can run. Pressing ones and those the owner opened first, the others one after
        another. Returns the to-dos started."""
        beside = models.included_beside(self.config)
        if beside or self.drafts_included():
            # asked at once when the main model changes between the two: their own took over, or Included AI is back
            fresh, self.included_was_beside = beside != getattr(self, 'included_was_beside', beside), beside
            # and once a question went unanswered since: the month may be used up, and the banner says so within a minute or two
            asked = getattr(self, 'included_budget_seen', (None, None))[0]
            again = asked is not None and time.monotonic() - asked >= CHECK_SECONDS and (
                model_service.failed_at > asked or month_used_up(self.included_budget_seen[1], time.time()))  # room again shows as soon
            self.included_budget(fresh=fresh or again)
        current = dt.datetime.fromisoformat(now())
        with self.store.connect() as db:
            if ahead_hold.empty(db):
                return []
        per_day, room = self.ahead_per_day()
        with self.store.connect() as db:
            ended = False
            if time.monotonic() - getattr(self, 'ahead_behind_at', -CHECK_SECONDS) >= CHECK_SECONDS:
                self.ahead_behind_at = time.monotonic()
                ended = self.plan_windows() is not None and ahead_hold.under_way(db) and not self.reviews_behind(db)
            if ended:
                LOG.info('drafts ahead let go why=caught_up count=%s', ahead_hold.let_go(db, now()))
            if room == 'off':
                LOG.info('drafts ahead dropped why=off count=%s', ahead_hold.clear(db))
                return []
            stale, ready = ahead_hold.stale(db, current), ahead_hold.ready(db, current, pressing)
        # What holds a draft ahead once it is queued (preparation_step): held back there, its to-do would only show as
        # waiting, so until one can start it stays as it is
        if ready and (self.owner_preparation_waiting() or self.ahead_pause(job='ahead:' + ready[0][0])):
            ready = []
        if not stale and not ready:
            return []
        started = []
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for sid, why in ahead_hold.stale(db, current).items():
                ahead_hold.gone(db, sid)
                LOG.info('draft ahead dropped why=%s', why)
            for sid, why in ahead_hold.ready(db, current, pressing) if ready and not self.owner_preparation_waiting(db) else []:
                free, going = ahead_hold.slots(db, current, int(self.config.get('preparation_concurrency', 3)))
                if not free or why not in ('pressing', 'opened') and going:
                    continue
                if not self.store.ahead_started_room(db, per_day, follow_ups=room == 'included_budget'):
                    break
                ahead_hold.gone(db, sid)
                self.store.start_ahead(db, sid, ahead_hold.DECISION + uuid.uuid4().hex, told=True)
                LOG.info('draft ahead started why=%s', why)
                started.append(sid)
        return started
