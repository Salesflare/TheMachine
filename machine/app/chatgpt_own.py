"""Settings, Model: The Machine's own ChatGPT sign-in (machine/credentials/own_chatgpt.py), with its two choices. Signing in
happens on OpenAI's page, in the owner's browser; here is only its address, and how it ended. It comes back to 127.0.0.1 of the
device with that browser: to the Machine itself on its own computer, else (`away`) to The Machine's app there, or the owner
pastes the address, and the dashboard hands it over ('answer')."""
import threading

import i18n
from machine import chatgpt_plan, openclaw_off
from machine.config import LOG
from machine.credentials import own_chatgpt
from machine.credentials.vault import VaultError
from machine.owner_error import OwnerError

# What the two choices mean, kept in the record of what the person agreed to
ASKED = 'The Machine sends what you ask it straight to ChatGPT, on your plan.'
BACKGROUND = 'Also for work it does by itself: reviews, briefs and drafts it prepares. The messages for these go to OpenAI too.'
OVER = {'canceled', 'signed_in', 'no_plan'}  # nothing to explain


class ChatGPTOwnApp:
    ACTIONS = {'chatgpt_own': 'chatgpt_own_action'}

    def chatgpt_own_view(self):
        """What the card shows; None where there is none: flag off, or no sign-in and an AI that isn't ChatGPT or a
        computer without what a sign-in needs (own_chatgpt.can_sign_in)."""
        if not own_chatgpt.offered(self.config):
            return None
        view = own_chatgpt.status(self.config)
        if not (view.get('signed_in') or own_chatgpt.can_sign_in(self.config) and (chatgpt_plan.takes(self.config) or openclaw_off.chooses_ai(self.config))):
            return None
        attempt = self.__dict__.get('_chatgpt_attempt')
        ended = self.__dict__.get('_chatgpt_ended')
        waiting = bool(attempt and not attempt.done.is_set())
        return {**view, 'waiting': waiting, 'away': waiting and attempt.away, 'limited': chatgpt_plan.limited(self.config),
                'problem': ended if ended not in OVER else None}

    def chatgpt_own_action(self, name, args, owner_dashboard=False):
        """{'do': 'sign_in', 'background', 'another', 'away'} -> {'url'}: OpenAI's page, to open in the browser; 'answer' with
        'address', what the browser came back with; 'cancel'; 'background'
        with 'on'; 'sign_out'; 'seen' (Got it). Only the owner, on the dashboard."""
        if not owner_dashboard:
            raise ValueError('Only the owner can do this, on the dashboard')
        if not own_chatgpt.offered(self.config):
            raise OwnerError(i18n.t('This isn’t available on this Machine.'))
        do, out = args.get('do'), {}
        background = args.get('background') is True
        words = i18n.t(ASKED) + (' ' + i18n.t(BACKGROUND) if background else '')
        try:
            if do == 'sign_in':
                self.chatgpt_own_stop()
                attempt = own_chatgpt.Attempt(self.config, background, words, args.get('another') is True, away=args.get('away') is True, works=chatgpt_plan.works)
                self._chatgpt_attempt, self._chatgpt_ended = attempt, None
                threading.Thread(target=self.chatgpt_own_wait, args=(attempt,), name='chatgpt-own', daemon=True).start()
                out = {'url': attempt.url}
            elif do == 'answer':
                self.chatgpt_own_answer(args.get('address'))
            elif do == 'cancel':
                self.chatgpt_own_stop()
            elif do == 'background':
                own_chatgpt.set_background(self.config, args.get('on') is True, i18n.t(BACKGROUND))
            elif do == 'seen':
                own_chatgpt.seen(self.config)
            elif do == 'sign_out':
                self.chatgpt_own_stop()
                out = {'confirmed': own_chatgpt.sign_out(self.config)}
                chatgpt_plan.forget()
            else:
                raise ValueError('do is sign_in, answer, cancel, background, seen or sign_out')
        except own_chatgpt.Refused:
            raise OwnerError(i18n.t('You’re signed out of ChatGPT here. Sign in again.')) from None
        except (VaultError, OSError) as error:
            LOG.warning('chatgpt own sign-in do=%s error=%s', do, type(error).__name__)
            raise OwnerError(i18n.t('Your Machine couldn’t save that. Try again.')) from None
        return {**out, 'chatgpt_own': self.chatgpt_own_view()}

    def chatgpt_own_answer(self, address):
        """The address OpenAI's page came back to, or only its query. Also of a sign-in here: a dashboard at localhost may be a
        tunnel from another computer, which then has the page that doesn't open. Never kept, logged or said again: it holds the code."""
        attempt = self.__dict__.get('_chatgpt_attempt')
        if not attempt or attempt.done.is_set():
            raise OwnerError(i18n.t('This sign-in has ended. Start again.'))
        text = address.strip() if isinstance(address, str) and len(address) <= 8000 else ''
        if not attempt.answered(text.rpartition('?')[2].partition('#')[0]):
            raise OwnerError(i18n.t('That isn’t the address of this sign-in. Copy all of it, from http://127.0.0.1 on.'))
        self._chatgpt_ended = attempt.outcome

    def chatgpt_own_wait(self, attempt):
        outcome = attempt.wait()
        LOG.info('chatgpt own sign-in ended=%s', outcome)
        if self.__dict__.get('_chatgpt_attempt') is attempt:
            self._chatgpt_ended = outcome
        if outcome in ('signed_in', 'no_plan'):
            chatgpt_plan.forget()
        if outcome == 'signed_in' and openclaw_off.chooses_ai(self.config):  # there the plan is the whole AI, not a faster way to it
            self.own_ai_use('chatgpt')

    def chatgpt_own_stop(self):
        attempt = self.__dict__.get('_chatgpt_attempt')
        if attempt and not attempt.done.is_set():
            attempt.cancel()
