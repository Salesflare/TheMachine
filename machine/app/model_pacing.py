"""How much model use the background work may take (machine/models/budget.py, machine/upkeep/pacing.py): usage limits, the fallback model,
the pauses of background turns, reviews and a board's look through the history, and that look's ranking
(backfill_scores, backfill_text). Moved out of assistant.App as is. A mixin of assistant.App (APP_MIXINS)."""
import contextlib
import datetime as dt
import importlib
import logging
import math
import re
import sqlite3
import threading
import time

import i18n
from machine.search import embeddings
from machine.graph import core as graph
from machine.graph import board_reviews as graph_board_reviews
from machine import ai_training, chatgpt_plan, claude_plan, claude_signin, feature_flags, openclaw_off, ours_first, todo_states
from machine.app.card_chat import save_hours
from machine.credentials import openclaw_side, own_chatgpt
from machine.engine import gateway_ask
from machine.owner_error import OwnerError
from machine.models import claude_print
from machine.model_usage import model_resets, model_status, model_usage, usage_status, with_claude_usage
from machine.upkeep import model_discovery, newer_opus
from machine.models import budget as model_budget
import model_check
import model_fallback
from machine.runs import preparation_state
from machine.store import ahead_budget, decision_rows
from models import INCLUDED, claude_plan_route, included as models_included, included_beside, job_model, main_model, openclaw_model
from machine.upkeep import pacing
from timeutil import now

LOG = logging.getLogger('personal-assistant')
USAGE_FRESH = 30  # seconds: a usage reading this young still counts before the first look's next batch (fresh_usage)


def month_used_up(budget, now_s):
    """Included AI's month (included_budget's answer) is used up until its reset, as its account says (`used_up`: what
    is left can't cover one main-model call, so its proxy refuses reviews a few cents short of the cap; a large drafts
    call refused on its own leaves it open). An account that doesn't say: the cost at the cap."""
    if not budget or budget['resets_at'] <= now_s:
        return False
    return budget['used_up'] if isinstance(budget.get('used_up'), bool) else budget['used'] >= budget['cap'] > 0


def said_reset(pause):
    """When a limit resets, as the owner may read it: None while nobody said when, and `until` is only when to look again."""
    return None if pause.get('guess') else pause.get('until')


def hold(pause):
    """Why a queued to-do waits, as its card says it (dashboard/todos-cards.js holdNote)."""
    why = {'signin': 'signin', 'away': 'ai'}.get(pause.get('window')) or ('limit' if pause.get('limited') else 'budget')
    return {'why': why, 'until': said_reset(pause), **({'name': pause.get('name') or 'ChatGPT'} if why == 'signin' else {})}


TRY_GAP = 60  # seconds between two tries of what the owner pressed at a usage limit
SWITCH_WAIT = 30  # seconds a start waits for the AI the owner just switched to
SWITCH_SETTLE = 4  # after the new main model is in its config: OpenClaw has read it by then (2 s measured)
SWITCH_FAILED = 600  # a run that began on the AI before the switch and failed this soon after it starts again on the new one


SMALL_MODEL = re.compile(r'luna|haiku|mini\b|nano|flash', re.I)


class ModelPacingApp:
    ACTIONS = {'ai_switch': 'ai_switch_action', 'model_trial': 'model_trial_action'}

    def note_usage_limit(self, receipt, draft_model=None):
        """A run ended on the sign-in's usage limit: everything the service starts waits until it resets (the time the
        provider named, else the window's), instead of trying again every few minutes. One that ended rate limited while
        the plan's usage reads full hit that limit too (2026-11-25, after a start: OpenClaw's message said neither which
        limit nor when, and a to-do stopped instead of waiting): its receipt says so from here on. So did a generic
        failure with no reason of its own (runtime_error, unclassified) while the plan read full (2026-12-01: a new owner's
        first preparations spent their one automatic retry on it, and a run cut off minutes later left a to-do stuck)."""
        if not isinstance(receipt, dict):
            return None
        provider = model_budget.provider_of(draft_model)
        separate = provider and provider != model_budget.provider_of(openclaw_model(self.config))
        if separate:
            # A draft-only provider's refusal must not hold the owner's own model.
            if receipt.get('error') not in ('usage_limited', 'rate_limited'):
                return None
            usage = model_budget.for_model(getattr(self, 'model_usage', None), draft_model, exact=True)
            until = model_budget.limit_until(receipt.get('retry_at'), usage)
            if provider == INCLUDED and hasattr(self, 'included_budget'):
                budget = self.included_budget(fresh=True)
                if month_used_up(budget, time.time()):
                    until = int(budget['resets_at'])
            receipt['error'] = 'usage_limited'
            self.__dict__.setdefault('draft_provider_limits', {})[provider] = until
            return until
        vague = receipt.get('error') == 'rate_limited' or (receipt.get('error') == 'runtime_error' and receipt.get('reason') == 'unclassified')
        # Included AI's refusal at the month's end reads as a rate limit too (December 2026: a to-do tried twice and stayed stuck)
        if vague and (self.plan_full() or self.check_limited() or self.included_month_over()):
            receipt['error'] = 'usage_limited'
            receipt.pop('reason', None)
        if receipt.get('error') != 'usage_limited':
            return None
        model = openclaw_model(self.config)
        until = model_budget.limit_until(receipt.get('retry_at'), model_budget.for_model(getattr(self, 'model_usage', None), model))
        guess = abs(until - time.time() - model_budget.LIMIT_WAIT) < 5 and not receipt.get('retry_at')  # no reset known (OpenAI names none): when to look again, never said as one
        # Included AI's month used up: it waits for the month's reset its account names (included_budget). Its proxy's
        # message names a reset weeks out, past what limit_until believes, so the wait rolled on 30 minutes at a time.
        # The account's word on it (month_used_up), read again now: the cost behind this refusal is in it
        budget = models_included(self.config) and hasattr(self, 'included_budget') and self.included_budget(fresh=True)
        month = month_used_up(budget, time.time())
        if month:
            until, guess = int(budget['resets_at']), False
        known = getattr(self, 'usage_limit', None)
        if not known or known['until'] < until:
            LOG.warning('usage limit reached until=%s', dt.datetime.fromtimestamp(until, dt.timezone.utc).isoformat(timespec='minutes'))
        self.usage_limit = {'until': until, 'at': int(time.time()), 'provider': model_budget.provider_of(model), **({'month': True} if month else {}), **({'guess': True} if guess else {})}
        if not receipt.get('fallback_left'):  # our own engine has none for it: OpenClaw's wasn't tried
            self.fallback_health().doubt()  # the fallback didn't carry this run: the usage rules hold until a check passes
        getattr(self, 'model_usage_wake', threading.Event()).set()
        return until

    def included_month_over(self):
        """The main model is Included AI and its month is used up, as its account says now."""
        return models_included(self.config) and hasattr(self, 'included_budget') and month_used_up(self.included_budget(fresh=True), time.time())

    def plan_full(self):
        """The main model's plan has a full window, as read again now (at most once a minute: the last reading can be from
        before the limit, or missing after a start). Never while a working fallback carries the work."""
        if self.fallback_covers():
            return False
        if time.monotonic() - getattr(self, 'plan_read_at', -60) >= 60:
            self.plan_read_at = time.monotonic()
            try:
                self.read_model_usage()
            except Exception as error:  # noqa: BLE001 - the last reading counts
                LOG.error('usage reading error=%s', type(error).__name__)
        return bool(model_budget.full_windows(model_budget.for_model(getattr(self, 'model_usage', None), openclaw_model(self.config))))

    def check_limited(self):
        """The main model's last check (model_check.py) failed on the provider's own limit (model_check.limit: a usage
        or rate limit, or no credits). An API key has no usage windows to read (plan_full), so this is how a run that
        ended rate limited on one is known for a limit, not a hiccup (2026-12-06: a new owner's free-tier key refused
        every turn, and reviews tried again every few minutes with nothing on the dashboard to say why or to offer
        Included AI). Never while a working fallback carries the work."""
        return bool(self.main_check_limited())

    def main_check_limited(self):
        """check_limited's failed check itself (its free_tier among it), else None."""
        store = getattr(self, 'store', None)
        if store is None or self.fallback_covers():
            return None
        try:
            with store.connect() as db:
                found = model_check.last(db) or {}
        except (sqlite3.Error, OSError):
            return None
        return found if found.get('ok') is False and found.get('limit') and found.get('model') == main_model(self.config) else None

    def fallback_health(self):
        health = getattr(self, '_fallback_health', None)
        if health is None:
            health = self._fallback_health = model_fallback.Health()
        return health

    def fallback_models(self):
        """OpenClaw's fallbacks billed apart from the main model (model_fallback.separate)."""
        primary, fallbacks = model_fallback.configured(self.config)
        return model_fallback.separate(primary or openclaw_model(self.config), fallbacks, self.config)

    def fallback_covers(self, *, provider_failure=False):
        """The fallback that carries work past the main model's usage limits or a provider failure, when known to work
        (model_fallback.py); None: the usage rules apply. Included AI as a fallback is the stand-in the owner picked at a
        limit (the account's "Use Included AI"): it carries work only while that limit is reached
        (limit_reached), unless it is already configured and asked to cover a provider failure."""
        try:
            found = self.fallback_health().working(self.fallback_models())
        except Exception as error:  # noqa: BLE001 - the usage rules apply
            LOG.error('fallback check error=%s', type(error).__name__)
            return None
        if found and model_budget.provider_of(found) == INCLUDED and not provider_failure and not self.limit_reached() and not self.plan_waits():
            return None
        return found

    def observe_fallback(self, receipt):
        model = receipt.get('served_model')
        ok = receipt.get('status') == 'ok'
        if model and (ok or receipt.get('reason') in preparation_state.PROVIDER_REASONS) and model in self.fallback_models():
            self.fallback_health().observed(model, ok)

    def limit_now(self):
        """The usage limit known now ({'until', 'provider'...}): the one a run ended on, or the one a question of one
        turn was told (chatgpt_plan.pause, claude_print.pause: a batched review, the notes), which counts for everything on that plan too."""
        limit, told = getattr(self, 'usage_limit', None), chatgpt_plan.pause(self.config) or claude_print.pause(self.config)
        if told and limit and not limit.get('guess') and told.get('at', limit['until']) < limit['until']:
            told = None  # heard while a limit held whose end was named: over with it
        if told and not (limit and limit['until'] > time.time()):
            limit = self.usage_limit = {'until': told['until'], 'at': int(time.time()), 'provider': model_budget.provider_of(openclaw_model(self.config)), **({'guess': True} if told.get('guess', True) else {})}
            self.fallback_health().doubt()
        return limit

    def plan_waits(self):
        """The AI here is the owner's ChatGPT or Claude plan, its sign-in ended and there is no OpenClaw with another one: nothing on it
        can go until they sign in again ('signin'). Or OpenAI gives no new token for it now ('away'). Everything waits for that then,
        also what they asked for, and goes on by itself after it. None: neither."""
        if not openclaw_off.on(self.config):
            return None
        if claude_plan_route(self.config):
            return 'signin' if claude_signin.out(self.config) else None
        if not chatgpt_plan.takes(self.config):
            return None
        view = own_chatgpt.status(self.config)
        if view.get('signed_in') is False and view.get('vault') is not False:  # one that can't be read now isn't one that ended
            return 'signin'
        return 'away' if own_chatgpt.away_until(self.config) else None

    def ai_away(self, db=None):
        """Our own engine's AI doesn't answer its check, and it is no limit, sign-in or refused key: its provider is down. Work nobody waits
        for is held then, so that only the check goes on asking (model_check.due: every five minutes at most, one tiny question), and goes on once
        it answers. Nothing is held on an old check, nor where another AI or another model of the plan stands in."""
        if not openclaw_off.on(self.config):
            return False
        model = main_model(self.config) or ''
        with contextlib.nullcontext(db) if db else self.store.connect() as reads:
            found = model_check.last(reads)
        return bool(found) and found.get('model') == model and model_check.away(found, model.split('/')[0], now()) and not self.model_instead()

    def limit_reached(self, now_s=None):
        """The main model's usage limit is reached now: a run ended on it (usage_limit, for this provider), or one of its
        windows reads full."""
        now_s, model = now_s or time.time(), openclaw_model(self.config)
        limit = self.limit_now()
        return bool(limit and limit['until'] > now_s and limit.get('provider') in (None, model_budget.provider_of(model))) or \
            bool(model_budget.full_windows(model_budget.for_model(getattr(self, 'model_usage', None), model), now_s))

    def standin_offer(self):
        """Whether the limit banner offers Included AI as a stand-in (the dashboard asks the account whether it offers
        Included AI at all): a hosted Machine, any time, its main model not Included AI's, and no Included AI fallback
        set yet (one that is set but doesn't answer, its month's cap used, say, leaves the banner as it was)."""
        if not self.config.get('manage_url') or models_included(self.config):
            return False
        return not any(model_budget.provider_of(m) == INCLUDED for m in self.fallback_models())

    def limit_fallback(self):
        """The working fallback (a model ref) a background run goes on while the main model's usage limit is reached;
        None otherwise. OpenClaw moves only the main model to its fallbacks: a run that names a cheaper model on the
        same sign-in (background_model) has none, hit the limit again, and the next fallback check let the next one go
        (2026-11-22: reviews ended on the limit every few minutes)."""
        return self.fallback_covers() if self.limit_reached() or self.plan_waits() else None

    def paced_usage(self):
        """The main model's usage windows the usage rules go by (model_budget.for_model); None (no rules) while a
        working fallback carries work past them."""
        if self.fallback_covers():
            return None
        return model_budget.for_model(getattr(self, 'model_usage', None), openclaw_model(self.config))

    def check_fallback(self):
        """From the usage worker: checks the fallback (model_fallback.Health.refresh) only while the main model's
        limits would hold work back (the earliest rule: follow-ups), or a preparation waits on a provider failure."""
        models = self.fallback_models()
        if not models:
            return None
        now_s = time.time()
        usage = model_budget.for_model(getattr(self, 'model_usage', None), openclaw_model(self.config))
        limit = self.limit_now()
        if not (model_budget.follow_up_pause(usage, now_s) or (limit and limit['until'] > now_s) or self.plan_waits()):
            store = getattr(self, 'store', None)
            if not store:
                return None
            with store.connect() as db:
                if not db.execute("SELECT 1 FROM preparations WHERE status='queued' AND error IN (?,?) LIMIT 1",
                                  tuple(preparation_state.PROVIDER_REASONS)).fetchone():
                    return None
        found = self.fallback_health().refresh(self.config, models, now_s)
        LOG.info('fallback check working=%s', bool(found))
        return found

    def background_pause(self, first=False, owner=False, job=None, db=None, signals=False, model=None):
        """None when a turn the service starts may go now; else why it waits ({'window', 'until', 'limited'...}). A
        usage limit holds everything; the budget (model_budget.pause) holds background work only, `first` for the
        first look and its first draft, `signals` for a review of new signals (the week holds it only at WEEK_CAP). A sign-in that reports no usage windows (an API key) is never paused here,
        nor one with a working fallback billed apart (fallback_covers): OpenClaw moves to it once the limit is reached.
        Each budget check is counted (machine/upkeep/pacing.py): how often background work paces, how long, how many jobs (`job`,
        an id that stays here) waited."""
        explicit = model is not None
        covered = None if explicit else self.fallback_covers()
        model = model or openclaw_model(self.config)
        now_s, usage = time.time(), None if covered else model_budget.for_model(getattr(self, 'model_usage', None), model, exact=explicit)
        separate_limit = getattr(self, 'draft_provider_limits', {}).get(model_budget.provider_of(model), 0)
        if separate_limit > now_s:
            return {'window': 'limit', 'until': separate_limit, 'limited': True}
        if not explicit and not covered and (waits := self.plan_waits()):
            return {'window': waits, 'until': own_chatgpt.away_until(self.config) if waits == 'away' else None, 'name': self.model_name(), 'limited': False}
        limit = None if covered else self.limit_now()
        kept = getattr(self, 'included_budget_seen', (None, None))[1]  # as ahead_hold_step last read it, no request here
        if limit and limit.get('month') and kept and not month_used_up(kept, now_s):  # the account gave room again (a raised cap)
            self.usage_limit = limit = None
        if limit and limit['until'] > now_s and (limit.get('provider') == model_budget.provider_of(model)
                                                or not explicit and limit.get('provider') is None):
            return {'window': 'limit', 'until': limit['until'], 'limited': True, **({'guess': True} if limit.get('guess') else {})}
        full = [{'window': '5h' if model_budget.window_kind(w['label']) == 'short' else 'week', 'until': w.get('reset'), 'limited': True}
                for w in model_budget.full_windows(usage, now_s)]
        if full:
            return max(full, key=lambda f: f['until'] or 0)
        if owner:
            return None
        if not explicit and not covered and self.ai_away(db):
            return {'window': 'away', 'until': None, 'name': self.model_name(), 'limited': False}
        hold = getattr(self, 'memory_rebuild_hold', None)  # a quiet night for OpenClaw's memory rebuild (memory_rebuild.py)
        held = hold() if hold else None
        if held:
            return held
        if self.signed_out_hold(db):
            return {'window': 'signin', 'until': None, 'limited': False}
        found = model_budget.pause(usage, now_s, first=first, signals=signals)
        tracker = getattr(self, 'pacing', None)
        if tracker is None and getattr(self, 'store', None) is not None:
            tracker = self.pacing = pacing.Tracker(self.store.connect)
        # A review of new signals that goes while the day's share holds heavier work doesn't end that work's stretch
        if tracker and not (signals and not found and model_budget.pause(usage, now_s, first=first)):
            tracker.note(found, job, first=first, now_s=now_s, db=db)  # db: a caller's write transaction (preparation_step)
        return {**found, 'limited': False} if found else None

    def tries_now(self, limited):
        """Whether what the owner presses at this limit is tried at once (pressed_at_limit)."""
        limit, tried = getattr(self, 'usage_limit', None) or {}, getattr(self, 'limit_try', None) or {}
        return bool(limited and limited.get('limited')) and not limit.get('month') and time.time() - tried.get('at', 0) >= TRY_GAP

    def pressed_at_limit(self, db, limited):
        """The to-do the owner pressed (Do it, a word in its chat) since the limit was last heard: it is tried at once, one a minute, as a
        limit can be over before the time we had. None: what waits goes by the planned time. Not at the end of Included AI's month: its
        account says itself when there is room again."""
        if not self.tries_now(limited):
            return None
        limit, tried = getattr(self, 'usage_limit', None) or {}, getattr(self, 'limit_try', None) or {}
        since = dt.datetime.fromtimestamp(max(limit.get('at', -1) + 1, tried.get('at', 0)), dt.timezone.utc).isoformat()
        row = db.execute(f"""SELECT p.suggestion_id FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id JOIN decisions d ON d.suggestion_id=p.suggestion_id
            WHERE p.status='queued' AND s.status IN {todo_states.sql(todo_states.PREPARING)} AND s.early=0 AND d.actor=?
              AND d.choice IN ('accept','other','retry','reopen') AND d.created_at>? ORDER BY d.created_at DESC LIMIT 1""",
                         (decision_rows.OWNER, since)).fetchone()
        if not row:
            return None
        for plan in (chatgpt_plan, claude_print):  # else a turn of it is refused here, before anyone is asked
            plan.ask_again()
        return row[0]

    def limit_lifted(self, db):
        """Once the AI answers the run tried at the limit (it called a tool, or ended well), what waited for the limit goes on. A run on a
        model picked for its chat says nothing of the rest."""
        tried = getattr(self, 'limit_try', None) or {}
        if not tried.get('job') or not db.execute("""SELECT 1 FROM preparation_runs r WHERE r.job_id=? AND (r.status='ok'
                OR EXISTS(SELECT 1 FROM preparation_calls c WHERE c.job_id=r.job_id))""", (tried['job'],)).fetchone():
            return
        self.limit_try = None
        if self.chat_turn_args(tried['suggestion']).get('model'):
            return
        self.usage_limit = None
        preparation_state.limit_over(db)
        getattr(self, 'model_usage_wake', threading.Event()).set()  # the plan's own reading can still say full

    def signed_out_hold(self, db=None):
        """Claude Code is signed out and nothing else can stand in (first_look.claude_signed_out_hold): every background
        turn would fail the same way, so none starts until the AI's check answers again (reviews hold the same way, and
        Needs you tells the owner). Asked only while this process holds a refusal (claude_signin.refusing), so the usual
        case costs no read. The owner's own turns still go (background_pause's `owner`)."""
        check = getattr(self, 'claude_signed_out_hold', None)
        if not check or not claude_signin.refusing():
            return False
        try:
            if db is not None:
                return bool(check(db))
            with self.store.connect() as own:
                return bool(check(own))
        except (sqlite3.Error, OSError, ValueError) as error:  # unknown: the turn goes and fails as before
            LOG.info('signed out hold error=%s', type(error).__name__)
            return False

    def background_started(self):
        self.background_at = time.time()

    def model_pause(self):
        """What the dashboard's limit banner shows: a usage limit reached (which one, when it resets), else None. The
        budget's own pauses are not shown: nothing is wrong then. `standin`: the banner may offer Included AI until the
        limit resets (standin_offer); `included`: Included AI is the fallback answering meanwhile."""
        found = self.background_pause(owner=True)
        if self.plan_waits():
            return None  # not a limit: a sign-in that ended is in Needs you
        if found:
            # A free-tier key (model_check.free_tier) never gets room by waiting: Needs you offers a paid key or Included
            # AI for good (shell-needs-you.js), not a stand-in until a reset
            free = found.get('limited') and (self.main_check_limited() or {}).get('free_tier')
            offer = found.get('limited') and not free and self.standin_offer()
            return {'window': found['window'], 'until': said_reset(found), 'name': self.model_name(),
                    **({'free_tier': True} if free else {}), **({'standin': True} if offer else {})}
        covered = self.fallback_covers()
        if not covered:
            # Included AI's month, as its account says, also when no run was refused yet: a question in Help or a chat
            # (ahead_hold_step). Only said here: work still tries, as a fallback nobody checked yet may take it
            kept = getattr(self, 'included_budget_seen', (None, None))[1]
            if models_included(self.config) and month_used_up(kept, time.time()) and not kept.get('over'):
                return {'window': 'limit', 'until': int(kept['resets_at']), 'name': self.model_name()}
            return None
        status = getattr(self, 'model_status', None) or {}
        limit = getattr(self, 'usage_limit', None)
        included = model_budget.provider_of(covered) == INCLUDED  # it covers only while the limit is reached (fallback_covers)
        if included or status.get('limit_reached') or (limit and limit['until'] > time.time()):  # the fallback answers meanwhile
            until = status.get('limit_resets_at') or said_reset(limit or {})
            if included and not until:  # a full window, read from the plan's usage: its reset
                until = max((w.get('reset') or 0 for w in model_budget.full_windows(model_budget.for_model(
                    getattr(self, 'model_usage', None), openclaw_model(self.config)))), default=None) or None
            return {'window': 'limit', 'until': until, 'name': self.model_name(), 'fallback': True, **({'included': True} if included else {})}
        return None

    def included_over(self):
        """The owner's own AI does the work because Included AI's month is used up, by the account's word (included_budget's
        `over`): {'until': the month's reset, 'name'}, else None. The banner says so; a usage limit of their own comes first."""
        kept = getattr(self, 'included_budget_seen', (None, None))[1]
        if not kept or not kept.get('over') or kept['resets_at'] <= time.time() or not included_beside(self.config):
            return None
        return {'until': int(kept['resets_at']), 'name': self.model_name()}

    def included_better(self):
        """(model ref, thinking) of the drafts model for what the owner says in Chat, while the month has room as for Do it (preparation.own_model), whatever `own_loop_terra` says:
        with Included AI, in our own engine, and while its month has room for it. None: the usual model."""
        swap = feature_flags.on(self.config, 'own_loop') and models_included(self.config) and job_model(self.config, 'drafts')
        if not swap or swap[0] != INCLUDED or not ahead_budget.better_room(getattr(self, 'included_budget_seen', (None, None))[1], time.time()):
            return None
        from machine.engine.kinds import once
        return ('/'.join(swap), None) if once.takes(self.config, '/'.join(swap), 'chat') else None

    def chat_model_small(self):
        """Whether what the owner says in Chat goes to a small model now, which guesses where a larger one asks (machine/app/which_todo.py)."""
        model = None if self.included_better() else self.search_ask_model()[0] or openclaw_model(self.config)
        return bool(model and SMALL_MODEL.search(model))

    def why_no_answer(self, error=None):
        """Why the owner's AI gives no answer now, where it is known, in words that say what to do. None: nobody knows."""
        if self.included_month_over():
            return i18n.t('Included AI is used up for this month. Connect your own model to keep going.')
        if getattr(error, 'reason', None) == 'signed_out' or self.plan_waits() == 'signin':
            return i18n.t('Your AI is signed out. Sign in again in Settings, Model.')
        return i18n.t('Your AI’s usage limit is reached. Try again once it resets.') if self.limit_reached() else None

    def reset_nudge(self):
        """The quiet line on To-dos that offers a usage limit reset before work stops: a window holds background work
        back (model_budget.held_back), or a limit is reached, and the sign-in has resets left (model_status can_reset).
        {'window': '5h'|'week'|None, 'used', 'until', 'name', 'resets', 'reached'}, else None. Only for the plan the
        resets are for (today ChatGPT's, through the Codex CLI), and never while a working fallback carries the work.
        Never uses a reset itself: its button is Settings' own Use a reset, with its confirm. On a hosted Machine whose
        Codex CLI isn't signed in to that account yet, 'resets' is None and 'setup' links to where it gets signed in
        (model_status reset_setup)."""
        status = getattr(self, 'model_status', None) or {}
        setup = None if status.get('can_reset') else status.get('reset_setup')
        if not (status.get('can_reset') or setup) or model_budget.provider_of(openclaw_model(self.config)) != 'openai' or self.fallback_covers():
            return None
        found = model_budget.held_back(self.paced_usage())
        reached = bool(self.model_pause())
        if not found and not reached:
            return None
        return {'window': (found or {}).get('window'), 'used': (found or {}).get('used'), 'until': (found or {}).get('until'),
                'name': self.model_name(), 'resets': None if setup else status['resets']['available'], 'reached': reached,
                **({'setup': setup} if setup else {})}

    def model_name(self):
        """The sign-in's name for the owner: Claude, ChatGPT, Included AI, or None when it is none of them."""
        model = openclaw_model(self.config) or ''
        if models_included(self.config):
            return 'Included AI'
        return 'Claude' if model.startswith(('claude-cli/', 'anthropic/')) or claude_plan_route(self.config) else 'ChatGPT' if model.startswith(('openai', 'codex')) else None

    def review_pause(self):
        """What the dashboard says while reviews of new signals wait for the budget (review_step), with its Review now:
        which window, until when, the sign-in's name. None when they don't wait, or a usage limit holds them (model_pause
        says that)."""
        found = getattr(self, 'review_paused', None)
        if not found or found.get('limited') or found.get('window') in ('memory', 'signin') or not (self.config.get('review_worker') or {}).get('enabled') \
                or self.fallback_covers():
            return None
        if found.get('until') and found['until'] <= time.time():
            return None
        return {'window': found['window'], 'until': found.get('until'), 'name': self.model_name()}

    def history_paced(self):
        """A board's look through the history keeps the daily share of the week (model_budget.pause without `signals`),
        also when it rides along with a review of new signals. Not counted in machine/upkeep/pacing.py: the review's own check is."""
        return bool(model_budget.pause(self.paced_usage()))

    def model_room(self, most=80):
        """The model's limits have room for extra work (a board's look through the history): no window the sign-in reports
        is past `most` percent used. Unknown usage counts as room."""
        return all(w['used'] < most for p in self.paced_usage() or [] for w in p.get('windows') or [])

    def backfill_scores(self, board, text):
        """How likely each counterpart belongs on the board by meaning, from local embeddings: its messages against the
        board's description and the messages of projects on it. None without embeddings."""
        settings = embeddings.settings(self.config)
        if not settings:
            return None
        model, dims = settings.get('model', ''), int(settings.get('dims', 256))
        asked = embeddings.embed(settings, [embeddings.QUERY_PREFIX + text[:embeddings.BODY_CHARS]], 30)[0]
        with self.store.connect() as db:
            found = graph_board_reviews.backfill_counterparts(db)
            vector = lambda ids: [embeddings.unpack(r[0]) for r in db.execute(
                f"SELECT v.vector FROM event_vectors v JOIN events e ON e.id=v.event_id WHERE e.deleted=0 AND v.version=e.version AND v.model=? AND v.dims=? "
                f"AND e.id IN ({','.join('?' * len(ids))})", (model, dims, *ids))] if ids else []
            probes = vector([r[0] for r in db.execute('SELECT ep.event_id FROM event_projects ep JOIN projects p ON p.id=ep.project_id WHERE p.board_id=? '
                                                      'ORDER BY ep.event_id DESC LIMIT 300', (board['id'],))])
            centre = [sum(x) / len(probes) for x in zip(*probes)] if probes else None
            if centre:
                norm = math.sqrt(sum(x * x for x in centre)) or 1
                centre = [x / norm for x in centre]
            floor, query_floor = float(settings.get('floor', embeddings.FLOOR)), float(settings.get('query_floor', embeddings.QUERY_FLOOR))
            scores = {}
            for key, c in found.items():
                best = None
                for v in vector(c['event_ids'][:8]):
                    score = max(embeddings.cosine(asked, v) - query_floor, (embeddings.cosine(centre, v) - floor) if centre else -9)
                    best = score if best is None else max(best, score)
                if best is not None:
                    scores[key] = best
        return scores

    def backfill_text(self, run_id, chars=graph_board_reviews.BACKFILL_CHARS):
        """The next round of a new board's look through the history for this review (machine.graph.board_reviews.backfill_brief), ranked by
        meaning first when there are local embeddings, in about chars characters (the room the review's prompt has left).
        Empty while the model's limits are nearly used."""
        try:
            if not self.model_room() or self.history_paced():
                return ''
            with self.store.connect() as db:
                pending = graph_board_reviews.backfill_pending(db)
            for board, text in pending:
                try:
                    scores = self.backfill_scores(board, text)
                except (embeddings.EmbeddingError, OSError, ValueError) as error:
                    LOG.info('backfill ranking without embeddings error=%s', type(error).__name__)
                    scores = None
                with self.store.connect() as db:
                    graph_board_reviews.rank_backfill(db, board['id'], scores)
            with self.store.connect() as db:
                return graph_board_reviews.backfill_brief(db, run_id, now(), self.graph_event_lines, chars=chars)
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
            LOG.error('backfill brief error=%s', type(error).__name__)
            return ''

    def ai_switch_action(self, name, args, owner_dashboard=False):
        """Settings, Model: the owner is switching between Included AI and their own. Said before the account is asked, so a
        Do it, chat message or review pressed right after waits for the new AI (switch_hold)."""
        if not owner_dashboard:
            raise OwnerError('Only the owner picks the model, on the dashboard')
        if args.get('to') not in (INCLUDED, 'own'):
            raise OwnerError('Pick your AI')
        self.switch_hold()
        if models_included(self.config) != (args['to'] == INCLUDED):
            self.ai_switching = time.monotonic() + SWITCH_WAIT
        return {'status': 'ok'}

    def switch_hold(self):
        """Whether a start waits a moment for the AI being switched to: until its model is in place and read, SWITCH_WAIT
        at most. Also notes when the main model moved to or from Included AI, whoever switched it (the account's page)."""
        here, at = models_included(self.config), time.monotonic()
        if here != self.__dict__.setdefault('ai_included', here):
            self.ai_included, self.ai_switched, self.ai_switching = here, (at, now()), None
        until, switched = self.__dict__.get('ai_switching'), self.__dict__.get('ai_switched')
        if until and at >= until:
            self.ai_switching = until = None
        return bool(until) or bool(switched) and at - switched[0] < SWITCH_SETTLE

    def failed_in_switch(self, started):
        """Whether a run that failed now began on the AI before a switch: it says nothing about the new one, so it starts
        again there and counts as no failure."""
        held, switched = self.switch_hold(), self.__dict__.get('ai_switched')
        if self.__dict__.get('ai_switching'):
            return True
        if not switched or time.monotonic() - switched[0] > SWITCH_FAILED or not started:
            return False
        begun = (dt.datetime.fromisoformat(started) - dt.datetime.fromisoformat(switched[1])).total_seconds()
        return held or begun < SWITCH_SETTLE

    def usage_before_switch(self):
        """Whether the last usage reading is from before a switch that is settled now, or there is none yet: read again
        at once."""
        held, switched = self.switch_hold(), self.__dict__.get('ai_switched')
        return not held and bool(switched) and getattr(self, 'model_usage_read_at', -math.inf) < switched[0]

    def shown_model_status(self):
        """The model and its plan's usage for Settings; None while the last reading is of the AI before a switch."""
        status = getattr(self, 'model_status', None)
        if not status or (status.get('provider') == INCLUDED) != models_included(self.config):
            return None
        other = self.model_instead()
        return {**status, 'instead': other} if other else status

    def model_instead(self):
        """The model that does the work while the owner's plan doesn't have the one that is chosen, else None."""
        ref = main_model(self.config) or ''
        chosen, other = claude_plan.bare(ref), None
        if claude_print.ref(self.config, ref):
            other = claude_plan.there(self.config, chosen)
        elif openclaw_off.on(self.config) and chatgpt_plan.takes(self.config, ref):
            other = chatgpt_plan.instead(self.config, ref)
        elif ref.startswith('anthropic/') and claude_plan.on_a_key():
            way = importlib.import_module('machine.engine.route').way_to(self.config, *ref.split('/', 1))
            other = way and way.model
        return other if other and other != chosen else None

    def model_trials(self):
        """quiet_trial.view, at most once a minute; [] unless our own engine is the default of this self-hosted Machine."""
        if not feature_flags.first(self.config):
            return []
        at, found = self.__dict__.get('_model_trials') or (None, [])
        if at is None or time.monotonic() - at > 60:
            from machine import quiet_trial  # only where our engine is used
            try:
                found = quiet_trial.view(self.config)
            except Exception as error:  # noqa: BLE001 - Settings shows without it
                LOG.error('model trials error=%s', type(error).__name__)
            self._model_trials = (time.monotonic(), found)
        pressed = self.__dict__.get('_model_trial') or {}
        return [{**row, **pressed['said']} if row['model'] == pressed.get('model') else row for row in found]

    def model_trial_action(self, name, args, owner_dashboard=False):
        """Settings, Model: the whole trial of one of the models shown there, at the owner's press."""
        if not owner_dashboard:
            raise OwnerError('Only the owner picks the model, on the dashboard')
        ref = args.get('model')
        if ref not in [row['model'] for row in self.model_trials()]:
            raise ValueError('model is one of those in model_trials')
        if ((self.__dict__.get('_model_trial') or {}).get('said') or {}).get('state') != 'testing':
            self._model_trial = {'model': ref, 'said': {'state': 'testing'}}
            threading.Thread(target=self.model_trial_run, args=(ref,), name='model-trial-whole', daemon=True).start()
        return {'model_trials': self.model_trials()}

    def model_trial_run(self, ref):
        code = 'rate_limited'
        try:
            from machine import quiet_trial  # as in model_trials
            code = quiet_trial.whole(self.config, ref)
        except Exception as error:  # noqa: BLE001 - the owner reads that it gave no answer
            LOG.error('model trial error=%s', type(error).__name__)
        # What says nothing of the model isn't kept (trial.PASSES_BY), so it is said here
        self._model_trials = None
        self._model_trial = {'model': ref, 'said': {'now': 'timed_out' if code is None else code} if code != '' else {}}

    def model_usage_worker(self):
        """Reads the AI sign-in's usage limits every five minutes, and a minute after a run ends (OpenClaw makes the
        model calls, so its usage reading is the one to ask; that reading never costs model usage; for a Claude plan
        through Claude Code, Claude Code's own reading, since OpenClaw has none for it). A failed read
        keeps the last one; with none to show (the Gateway was still starting) it tries again after half a minute, three
        times. The resets come from the Codex CLI's own sign-in when it is the same account."""
        soon = 0
        self.model_usage_wake = getattr(self, 'model_usage_wake', None) or threading.Event()
        def check_fallback():
            try:
                self.check_fallback()
            except Exception as error:  # noqa: BLE001 - never stops the worker
                LOG.error('fallback check error=%s', type(error).__name__)

        while not self.stop.is_set():
            self.model_usage_wake.clear()
            try:
                if not openclaw_off.on(self.config) and model_discovery.step(self.config, self.store.path.parent):
                    catalog = getattr(self, 'chat_catalog', None)
                    if catalog:
                        catalog.read_at = 0.0
            except Exception as error:  # noqa: BLE001 - upkeep never stops the worker
                LOG.warning('model discovery error=%s', type(error).__name__)
            try:
                if newer_opus.step(self, save_hours) and getattr(self, 'chat_catalog', None):
                    self.chat_catalog.read_at = 0.0
            except Exception as error:  # noqa: BLE001 - 5.5 stays until a next round
                LOG.warning('newer model error=%s', type(error).__name__)
            self.refresh_model_usage()
            check_fallback()
            try:  # the models a chat can pick (chat_model.py): read again every ten minutes
                self.chat_models()
            except Exception as error:  # noqa: BLE001 - never stops the worker
                LOG.error('model list error=%s', type(error).__name__)
            woken = False
            soon = soon + 1 if self.shown_model_status() is None else 0
            for seconds in range(30 if 0 < soon <= 3 else 300):
                if self.stop.wait(1):
                    break
                if self.usage_before_switch():
                    self.model_usage_read_at = time.monotonic()  # one early reading for a switch, also when it fails
                    if getattr(self, 'chat_catalog', None):
                        self.chat_catalog.read_at = 0.0
                    break
                if self.model_usage_wake.is_set():
                    woken = True
                    if seconds < 59:  # an outage needs a fallback now; keep usage reads at least a minute apart
                        self.model_usage_wake.clear()
                        check_fallback()
                if woken and seconds >= 59:
                    break

    def read_model_usage(self):
        """The plan's usage, read now; its reply, or None (the last reading stays)."""
        reply = self.plan_usage()
        if claude_plan_route(self.config):  # OpenClaw reads no usage for the Claude CLI route: Claude Code's own reading of the plan
            reply = with_claude_usage(self.config, reply)
        if reply is None:
            return None
        self.model_usage = model_usage(self.config, reply=reply) or getattr(self, 'model_usage', None)
        self.model_usage_reply = reply
        self.model_usage_read_at = time.monotonic()
        return reply

    def plan_usage(self):
        """What OpenClaw reads of a plan's usage: asked over a connection, by its command only when that gives nothing. Nobody is
        asked when our own engine does the work and no sign-in is kept there: a key has no plan to read."""
        if openclaw_off.lean(self.config):
            return gateway_ask.usage(self.config)
        if openclaw_off.on(self.config):
            return usage_status(self.config)
        if ours_first.works(self.config, model_fallback.configured(self.config)[0]):
            if not any(kind != 'api_key' for _, kind, _ in openclaw_side.profile_routes(self.config)):
                return None
            if (found := gateway_ask.usage(self.config)) is not None:
                return found
        return usage_status(self.config)

    def fresh_usage(self):
        """Before the first look's next batch: the plan's usage read again, unless the last reading is under USAGE_FRESH
        seconds old. Its stop (FIRST_DIG_USAGE) and pause (FIRST_PAUSE) then go by what the batch that just ended used,
        not by a reading from before it: the worker's own reading comes a minute or more after a run, while the next
        batch starts at once (2026-12-03: batches back to back went past both and used up a new owner's whole 5-hour
        window). One `usage.status` call, no model call; skipped while another `openclaw` command runs."""
        if time.monotonic() - getattr(self, 'model_usage_read_at', -USAGE_FRESH) < USAGE_FRESH:
            return None
        try:
            return self.read_model_usage()
        except Exception as error:  # noqa: BLE001 - the last reading counts
            LOG.error('usage reading error=%s', type(error).__name__)
            return None

    def refresh_model_usage(self):
        on_claude, reply = claude_plan_route(self.config), self.read_model_usage()
        if reply is None:
            return
        try:
            resets = model_resets(self.config, reply) if self.config.get('codex') is not False and not on_claude else None
        except (OSError, ValueError):
            resets = None
        claude = ai_training.claude_plan(self.config) if on_claude else None
        self.model_status = model_status(self.config, reply, self.model_usage, resets, claude_plan=claude)
        self.ai_training = ai_training.state(self.model_status, ai_training.done_for(self.config, getattr(self, 'config_path', None)))

    def pacing_send(self):
        """Once a day, with error reports on: the finished days' pacing counts and minutes to the control plane."""
        try:
            return pacing.send(self.store.connect, self.fleet.relay.call)
        except Exception as error:  # the Network or the control plane is away: next time
            LOG.warning('pacing report error=%s', type(error).__name__)
            return 0

    def short_window(self):
        """The main model's 5-hour usage window as last read (model_usage): {'used', 'reset'}, or None (an API key, a
        sign-in that reports no windows, or nothing read yet)."""
        usage = self.paced_usage()  # None while a working fallback carries work: the first review counts signals then
        found = [w for p in usage or [] for w in p.get('windows') or []
                 if model_budget.window_kind(w.get('label')) == 'short' and isinstance(w.get('used'), (int, float))]
        if not found:
            return None
        window = max(found, key=lambda w: w['used'])
        return {'used': window['used'], 'reset': window.get('reset')}
