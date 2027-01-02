"""Settings, Model: The Machine's own ChatGPT sign-in (machine/credentials/own_chatgpt.py), with its two choices. Signing in
happens on OpenAI's page, in the owner's browser; here is only its address, and how it ended. It comes back to 127.0.0.1 of the
device with that browser: to the Machine itself on its own computer, else (`away`) to The Machine's app there, or the owner
pastes the address, and the dashboard hands it over ('answer')."""
import datetime as dt
import json
import threading
import time

import i18n
import model_check
import models
import timeutil
from machine import chatgpt_plan, openclaw_off, openclaw_switch
from machine.app import ai_signin
from machine.config import LOG
from machine.credentials import own_chatgpt
from machine.credentials.vault import VaultError
from machine.engine import own_ai
from machine.owner_error import OwnerError
from machine.store.first_look import note_chatgpt_later, note_chatgpt_switch, note_chatgpt_try
from models import openclaw_model

# What the two choices mean, kept in the record of what the person agreed to
ASKED = 'The Machine sends what you ask it straight to ChatGPT, on your plan.'
BACKGROUND = 'Also for work it does by itself: reviews, briefs and drafts it prepares. The messages for these go to OpenAI too.'
# What someone reads above the button who uses their plan through OpenClaw already: one yes to both, the page's own words (shell-chatgpt-ask.js)
MOVED = 'It uses your plan as it does now, also for the reviews, briefs and drafts it does by itself.'
RETURNS = 'It then uses your plan as before, also for the reviews, briefs and drafts it does by itself.'
# And on Included AI, with a ChatGPT sign-in in OpenClaw that takes over at the end of its month (the hosting service switches over and back)
BACKUP = 'Your ChatGPT plan then takes over when Included AI is used up, also for the reviews, briefs and drafts it does by itself.'
# Someone new to it here, on Included AI or with no AI yet: one yes to both, and from then on their plan does the work
START = 'Your Machine then works on your ChatGPT plan: what you ask it, and the reviews, briefs and drafts it does by itself. The messages for these go to OpenAI.'
KEPT = 'Signed in again with the same account. The earlier yes goes on.'
LOOK_EVERY = 3600  # seconds between looks whether OpenClaw is still needed
TRY_EVERY = 900  # seconds between short questions to a sign-in that hasn't answered one yet
MOVES = own_chatgpt.MOVES
SWITCHED = 'chatgpt_own_switch'  # its milestone
TRY = own_chatgpt.TRY  # its milestone: a sign-in that is open in the browser, and the last thing that went wrong
BACK = 3  # how often the card comes back after Later
AGAIN = dt.timedelta(days=7)
SOON = 3600  # seconds in which the switch normally happens; one that waits longer isn't said to be minutes away
OVER = {'canceled', 'signed_in', 'no_plan'}  # nothing to explain
EXPLAINED = 900  # seconds a sign-in that failed is still explained where the card has nothing else to offer
DAY = dt.timedelta(days=1)


FREE = 'free'  # as OpenClaw's usage names it: a plan OpenAI doesn't let any app use this way


def hosted(config):
    return str(config.get('manage_url') or '').startswith('https://')


class ChatGPTOwnApp:
    ACTIONS = {'chatgpt_own': 'chatgpt_own_action'}

    def chatgpt_own_view(self):
        """What the card shows; None where there is none: switched off, or no sign-in and an AI that isn't ChatGPT or a
        computer without what a sign-in needs (own_chatgpt.can_sign_in)."""
        if not own_chatgpt.offered(self.config):
            return None
        view = own_chatgpt.status(self.config)
        self.chatgpt_own_restarted(view)
        going = self.chatgpt_own_going()
        if not view.get('signed_in') and self.chatgpt_own_free() and not going:
            return None  # it can't have this one, and what it has goes on
        if not (view.get('signed_in') or going or own_chatgpt.can_sign_in(self.config) and (chatgpt_plan.takes(self.config) or openclaw_off.chooses_ai(self.config) or own_chatgpt.stands_in(self.config) or self.chatgpt_own_backup(view) or self.chatgpt_own_start(view))):
            return None
        attempt = self.__dict__.get('_chatgpt_attempt')
        ended = self.__dict__.get('_chatgpt_ended')
        waiting = bool(attempt and not attempt.done.is_set())
        dead, now = self.chatgpt_own_dead(), self.__dict__.get('_own_ai') or {}
        return {**view, 'start': self.chatgpt_own_start(view), 'taking': now.get('trying') == 'chatgpt', 'not_taken': now.get('problem') if now.get('failed') == 'chatgpt' else None, 'waiting': waiting, 'away': waiting and attempt.away, 'limited': chatgpt_plan.limited(self.config),
                'problem': ended if ended not in OVER else None, 'move': (move := self.chatgpt_own_move(view)), 'dead': dead, 'spare': bool(view.get('signed_in') and self.__dict__.get('_openclaw_spare')), 'stands_in': own_chatgpt.stands_in(self.config), 'backup': self.chatgpt_own_backup(view), 'without': self.chatgpt_own_without(), 'trying': bool(self.__dict__.get('_chatgpt_trying')),
                'no_model': next((ref.split('/', 1)[1] for ref, said in openclaw_switch.unanswered(self.config).items() if said is False), None) if move == 'model' else None,
                'later': self.chatgpt_own_later(view, move), 'done': self.chatgpt_own_switched(view), 'slow': move == 'switching' and time.time() - (view.get('background_at') or 0) > SOON}

    def chatgpt_own_going(self):
        """Whether a sign-in waits on OpenAI's page, or ended a moment ago with something to explain: that shows whichever AI
        does the work, also Included AI."""
        attempt = self.__dict__.get('_chatgpt_attempt')
        if attempt and not attempt.done.is_set():
            return True
        ended = self.__dict__.get('_chatgpt_ended')
        return bool(ended) and ended not in OVER and time.monotonic() - self.__dict__.get('_chatgpt_ended_at', 0) < EXPLAINED

    def chatgpt_own_end(self, outcome):
        self._chatgpt_ended, self._chatgpt_ended_at = outcome, time.monotonic()

    def chatgpt_own_note(self, failed=None, code=None, opened=False):
        """Kept: whether a sign-in is open now, so a restart in between can be told, and the step and code of what went wrong last,
        for the hosting service's alert (openclaw_switch.follow). Fixed words, never an address or anything OpenAI gave. The same thing again is news after a day."""
        if not getattr(self, 'store', None):
            return
        now = timeutil.clock()
        with self.store.connect() as db:
            row = db.execute('SELECT detail FROM milestones WHERE name=?', (TRY,)).fetchone()
            was = json.loads(row['detail']) if row else {}
            last = was.get('failed') or {}
            if failed and not (last.get('step') == failed and last.get('code') == code and now - dt.datetime.fromisoformat(last['at']) < DAY):
                last = {'step': failed, 'code': code, 'at': now.isoformat(timespec='seconds')}
                LOG.warning('chatgpt own sign-in failed step=%s code=%s', failed, code)
            new = {'open': opened, 'failed': last or None}
            if new != was:
                note_chatgpt_try(db, TRY, now.isoformat(), new)

    def chatgpt_own_restarted(self, view):
        """Once after a start: a sign-in that was open in the browser when The Machine stopped can't end any more, and its page says so."""
        if self.__dict__.get('_chatgpt_since_start') or not getattr(self, 'store', None):
            return
        self._chatgpt_since_start = True
        with self.store.connect() as db:
            row = db.execute('SELECT at,detail FROM milestones WHERE name=?', (TRY,)).fetchone()
        if not row or not json.loads(row['detail']).get('open') or self.__dict__.get('_chatgpt_attempt'):
            return
        at = dt.datetime.fromisoformat(row['at'])
        whole = view.get('signed_in') and (view.get('signed_in_at') or 0) >= int(at.timestamp())  # it was kept just before
        if whole or timeutil.clock() - at > DAY:
            return self.chatgpt_own_note()
        self.chatgpt_own_end('restarted')
        self.chatgpt_own_note('browser', 'restarted')

    def chatgpt_own_free(self):
        """Whether the ChatGPT account OpenClaw is signed in to here is on the free plan."""
        status = (getattr(self, 'model_status', None) and self.shown_model_status()) or {}
        return bool(status.get('chatgpt')) and status.get('plan') == FREE

    def chatgpt_own_backup(self, view):
        """Whether this sign-in is only the backup here: Included AI does the work, and their ChatGPT plan takes over when its month is used
        up. Offered to someone OpenClaw is signed in with ChatGPT for, where the hosting service says so (MOVES)."""
        return hosted(self.config) and self.config.get(MOVES) is True and not own_chatgpt.stands_in(self.config) \
            and (openclaw_model(self.config) or '').split('/')[0] == models.INCLUDED and bool(view.get('signed_in') or models.oauth_configured(self.config, 'openai/'))

    def chatgpt_own_without(self):
        """Who does the work here without this sign-in, for what Sign out says: 'included', 'other' (another AI of theirs), 'openclaw' (the
        same plan through OpenClaw's own sign-in, a little slower) or 'none'."""
        provider = (openclaw_model(self.config) or '').split('/')[0]
        if provider == models.INCLUDED:
            return 'included'
        if openclaw_off.can_choose(self.config):
            return 'other' if own_ai.uses(self.config) not in (None, 'chatgpt') else 'none'
        if provider != 'openai':
            return 'other' if provider else 'none'
        if models.openai_by(self.config) == 'key':
            return 'other'
        gateway = not openclaw_off.on(self.config) or openclaw_off.lean(self.config)
        return 'openclaw' if gateway and models.oauth_configured(self.config, 'openai/') else 'none'

    def chatgpt_own_start(self, view):
        """Whether a sign-in now makes their plan the AI here: a hosted Machine without OpenClaw that works on another AI, or on none yet. Also
        once they signed in and the plan didn't answer: 'use' tries it again. On their own computer Settings has the choice (own_ai.py)."""
        return hosted(self.config) and openclaw_off.can_choose(self.config) and own_ai.uses(self.config) != 'chatgpt' and not own_chatgpt.stands_in(self.config) \
            and not self.chatgpt_own_backup(view) and (bool(view.get('signed_in')) or own_chatgpt.can_sign_in(self.config))

    def chatgpt_own_dead(self):
        """Whether nothing answers: ChatGPT is the AI here and every sign-in to it has ended."""
        if not getattr(self, 'store', None):
            return False
        with self.store.connect() as db:
            return model_check.oauth_signed_out(self.config, model_check.last(db), openclaw_model(self.config)) == 'chatgpt'

    def chatgpt_own_move(self, view):
        """Where OpenClaw still does work or keeps the sign-in: how far taking it over is, else None. sign_in, answer (it didn't
        answer the short question yet, or not on each model in use), background (that part is off, in Settings), model (the plan doesn't have
        one of those), family (OpenClaw stays for their questions), or switching: all is there, and the
        control plane switches this Machine over, also back from Included AI that stood in. On the owner's own computer nothing is switched for them."""
        if not (own_chatgpt.moves(self.config) or own_chatgpt.stands_in(self.config)) or hosted(self.config) and self.config.get(MOVES) is not True:
            return None
        if not (view.get('signed_in') and view.get('plan')):
            return None if self.chatgpt_own_free() else 'sign_in'
        if not view.get('answered'):
            return 'answer'
        if self.chatgpt_own_backup(view):
            return None  # nothing to take over until the month is used up
        if not view.get('background'):
            return 'background'
        left = openclaw_switch.unanswered(self.config)
        if left:  # the models that will do the work, not only the one of the short question
            return 'model' if False in left.values() else 'answer'
        if openclaw_switch.family_asks(self.config):
            return 'family'
        return 'switching' if hosted(self.config) else None

    def chatgpt_own_lapse(self, view, db):
        """The sign-in that stopped working, by a key of its own, or None: this one, or OpenClaw's."""
        if view.get('ended'):
            return f"own:{view.get('signed_in_at')}"
        if own_chatgpt.stands_in(self.config):
            return 'stands_in'
        return ai_signin.oauth_lapse(self.config, openclaw_model(self.config), model_check.last(db))[1]

    def chatgpt_own_later(self, view, move, note=False, away_for_good=False):
        """Whether the card is put away: AGAIN after each Later, as often as BACK says, then only Settings has it.
        A sign-in that stops working after that brings it back. note: Later was pressed now; away_for_good: OpenAI turned them down."""
        if move != 'sign_in' or not getattr(self, 'store', None):
            return False
        name, now = 'chatgpt_own_later', timeutil.clock()
        with self.store.connect() as db:
            row = db.execute('SELECT at,detail FROM milestones WHERE name=?', (name,)).fetchone()
            was = json.loads(row['detail']) if row else {}
            times, lapse = was.get('times', 0), self.chatgpt_own_lapse(view, db) if row or note else None
            away = bool(row) and not (lapse and lapse != was.get('lapse')) and (times > BACK or now - dt.datetime.fromisoformat(row['at']) < AGAIN)
            if note and not away:  # pressed on two pages: once
                note_chatgpt_later(db, name, now.isoformat(), BACK + 1 if away_for_good else times + 1, lapse)
                away = True
        return away

    def chatgpt_own_switched(self, view, told=False):
        """Whether to say that the switch is done: once, on the day it happened, and no more when it was undone."""
        if not getattr(self, 'store', None):
            return False
        move, path = self.chatgpt_own_move(view), getattr(self, 'config_path', None)
        off = not own_chatgpt.moves(self.config) and bool(view.get('signed_in') and path) and openclaw_switch.finished_off(path)
        with self.store.connect() as db:
            row = db.execute('SELECT at,detail FROM milestones WHERE name=?', (SWITCHED,)).fetchone()
            was, now = row['detail'] if row else None, timeutil.clock().astimezone(timeutil.local_tz())
            new = 'told' if told else 'switching' if move == 'switching' or was == 'done' and not off else 'done' if off and was == 'switching' else was
            if new != was:
                note_chatgpt_switch(db, SWITCHED, now.isoformat(), new)
            return new == 'done' and (new != was or row['at'][:10] == now.date().isoformat())

    def chatgpt_own_step(self):
        """Now and then: an unused sign-in kept alive, and the short question again to one that hasn't answered it."""
        own_chatgpt.keep_alive(self.config)
        view = own_chatgpt.status(self.config)
        self.chatgpt_own_switched(view)
        if time.monotonic() - self.__dict__.get('_openclaw_looked', -LOOK_EVERY) >= LOOK_EVERY:
            self._openclaw_looked, self._openclaw_spare = time.monotonic(), self.openclaw_spare()
        if view.get('ended') and view.get('signed_in_at') != self.__dict__.get('_chatgpt_checked') and getattr(self, 'store', None):
            self._chatgpt_checked = view.get('signed_in_at')  # whether OpenClaw's own still answers: asked now, not when the next review fails
            with self.store.connect() as db:
                model_check.ask_recheck(db)
        if view.get('signed_in') and view.get('plan') and (not view.get('answered') or self.chatgpt_own_asks(view)) and time.monotonic() - self.__dict__.get('_chatgpt_tried', -TRY_EVERY) >= TRY_EVERY:
            self.chatgpt_own_test()

    def chatgpt_own_asks(self, view):
        """Whether a model in use is still to answer on this sign-in."""
        return bool(view.get('background')) and not openclaw_off.never(self.config) and not all(openclaw_switch.on_plan(self.config).values())

    def openclaw_spare(self):
        """On the owner's own computer: whether nothing here needs OpenClaw anymore, so Settings may name the command that turns it off."""
        if hosted(self.config) or not own_chatgpt.moves(self.config) or not chatgpt_plan.ready(self.config):
            return False
        try:
            return not openclaw_switch.unanswered(self.config) and not openclaw_switch.needs(self.config, untried=False, busy=False)
        except Exception as error:  # noqa: BLE001 - then it says nothing
            LOG.info('openclaw spare not read error=%s', type(error).__name__)
            return False

    def chatgpt_own_test(self):
        """The short question, and one to each model in use, beside whatever asks for it."""
        if self.__dict__.get('_chatgpt_trying'):
            return
        self._chatgpt_trying, self._chatgpt_tried = True, time.monotonic()

        def ask():
            try:
                view = own_chatgpt.status(self.config)
                if not view.get('answered'):
                    LOG.info('chatgpt own sign-in answered=%s', (answered := own_chatgpt.try_again(self.config, chatgpt_plan.works)))
                    if answered and openclaw_off.can_choose(self.config) and not openclaw_model(self.config):
                        from machine.engine import own_move  # here only: it loads the engine's half, which an app with it off never does
                        own_move.choose(getattr(self, 'config_path', None), self.config, 'chatgpt')  # its sign-in on the setup page asked for that, and ended before this answer
                    if not answered:
                        self.chatgpt_own_note('question', 'no_answer')
                view = own_chatgpt.status(self.config)
                if view.get('answered') and self.chatgpt_own_asks(view):
                    openclaw_switch.ask_plan(self.config)
                    if left := openclaw_switch.unanswered(self.config):
                        self.chatgpt_own_note('model', 'not_on_plan' if False in left.values() else 'no_answer')
            except (own_chatgpt.Refused, own_ai.Refused, VaultError, OSError) as error:
                LOG.info('chatgpt own sign-in not tried error=%s', type(error).__name__)
            finally:
                self._chatgpt_trying = False
        threading.Thread(target=ask, name='chatgpt-own-try', daemon=True).start()

    def chatgpt_own_action(self, name, args, owner_dashboard=False):
        """{'do': 'sign_in', 'background', 'another', 'away'} -> {'url'}: OpenAI's page, to open in the browser; 'answer' with
        'address', what the browser came back with; 'cancel'; 'background'
        with 'on'; 'sign_out'; 'seen' (Got it); 'test' (the short question again); 'later' (on the dashboard's card); 'told' (that the switch is done); 'use' (try again to work on the plan). Only the owner, on the dashboard."""
        if not owner_dashboard:
            raise ValueError('Only the owner can do this, on the dashboard')
        if not own_chatgpt.offered(self.config):
            raise OwnerError(i18n.t('This isn’t available on this Machine.'))
        do, out = args.get('do'), {}
        background = args.get('background') is True
        words = i18n.t(ASKED) + (' ' + i18n.t(BACKGROUND) if background else '')
        view = own_chatgpt.status(self.config)
        start = do == 'sign_in' and background and self.chatgpt_own_start(view)
        if start:
            words = i18n.t(START)
        elif do == 'sign_in' and view.get('ended') and args.get('another') is not True:  # own_chatgpt.Attempt takes no other account then
            background, words = view['background'], i18n.t(KEPT)
        elif do == 'sign_in' and background and self.chatgpt_own_move(view) == 'sign_in':
            words = i18n.t(RETURNS if own_chatgpt.stands_in(self.config) or self.chatgpt_own_dead() else BACKUP if self.chatgpt_own_backup(view) else MOVED)
        try:
            if do == 'sign_in':
                self.chatgpt_own_stop()
                attempt = own_chatgpt.Attempt(self.config, background, words, args.get('another') is True, away=args.get('away') is True, works=chatgpt_plan.works)
                self._chatgpt_attempt, self._chatgpt_ended = attempt, None
                self.chatgpt_own_note(opened=True)
                threading.Thread(target=self.chatgpt_own_wait, args=(attempt, start), name='chatgpt-own', daemon=True).start()
                out = {'url': attempt.url}
            elif do == 'answer':
                self.chatgpt_own_answer(args.get('address'))
            elif do == 'cancel':
                self.chatgpt_own_stop()
            elif do == 'background':
                own_chatgpt.set_background(self.config, args.get('on') is True, i18n.t(BACKGROUND))
                if args.get('on') is True:
                    self.chatgpt_own_test()
            elif do == 'use':
                start = self.chatgpt_own_start(view)
                if view.get('signed_in') and (start or (self.__dict__.get('_own_ai') or {}).get('failed') == 'chatgpt'):
                    if start and not view.get('background'):
                        own_chatgpt.set_background(self.config, True, i18n.t(START))
                    self.own_ai_use('chatgpt')
            elif do == 'seen':
                own_chatgpt.seen(self.config)
            elif do == 'test':
                self.chatgpt_own_test()
            elif do == 'later':
                self.chatgpt_own_later(view, self.chatgpt_own_move(view), note=True)
            elif do == 'told':
                self.chatgpt_own_switched(view, told=True)
            elif do == 'sign_out':
                self.chatgpt_own_stop()
                out = {'confirmed': own_chatgpt.sign_out(self.config)}
                chatgpt_plan.forget()
            else:
                raise ValueError('do is sign_in, answer, cancel, background, seen, test, later, told, use or sign_out')
        except own_chatgpt.Refused:
            raise OwnerError(i18n.t('You’re signed out of ChatGPT here. Sign in again.')) from None
        except (VaultError, OSError) as error:
            LOG.warning('chatgpt own sign-in do=%s error=%s', do, type(error).__name__)
            self.chatgpt_own_note('save', type(error).__name__)
            raise OwnerError(i18n.t('Your Machine couldn’t save that. Try again.')) from None
        return {**out, 'chatgpt_own': self.chatgpt_own_view()}

    def chatgpt_own_answer(self, address):
        """The address OpenAI's page came back to, or only its query. Also of a sign-in here: a dashboard at localhost may be a
        tunnel from another computer, which then has the page that doesn't open. Never kept, logged or said again: it holds the code."""
        attempt = self.__dict__.get('_chatgpt_attempt')
        if not attempt or attempt.done.is_set():
            self.chatgpt_own_note('address', 'too_late')
            raise OwnerError(i18n.t('This sign-in has ended. Start again.'))
        text = address.strip() if isinstance(address, str) and len(address) <= 8000 else ''
        if not attempt.answered(text.rpartition('?')[2].partition('#')[0]):
            self.chatgpt_own_note('address', 'another', opened=True)
            raise OwnerError(i18n.t('That isn’t the address of this sign-in. Copy all of it, from http://127.0.0.1 on.'))
        self.chatgpt_own_end(attempt.outcome)

    def chatgpt_own_wait(self, attempt, start=False):
        outcome = attempt.wait()
        LOG.info('chatgpt own sign-in ended=%s', outcome)
        if self.__dict__.get('_chatgpt_attempt') is attempt:
            self.chatgpt_own_end(outcome)
            self.chatgpt_own_note(*(() if outcome in OVER else (attempt.step, attempt.code or outcome)))
        if outcome == 'turned_down':
            view = own_chatgpt.status(self.config)
            self.chatgpt_own_later(view, self.chatgpt_own_move(view), note=True, away_for_good=True)
        if outcome in ('signed_in', 'no_plan'):
            chatgpt_plan.forget()
            self.chatgpt_own_switched(own_chatgpt.status(self.config))
        if outcome == 'signed_in' and (start or openclaw_off.chooses_ai(self.config)):  # there the plan is the whole AI, not a faster way to it
            self.own_ai_use('chatgpt')
        elif outcome == 'signed_in':
            self.chatgpt_own_test()

    def chatgpt_own_stop(self):
        attempt = self.__dict__.get('_chatgpt_attempt')
        if attempt and not attempt.done.is_set():
            attempt.cancel()
