"""Settings, Model: The Machine's own ChatGPT sign-in (machine/credentials/own_chatgpt.py), with its two choices. Signing in
happens on OpenAI's page, in a browser on the computer The Machine runs on; here is only its address, and how it ended."""
import threading

import i18n
from machine import chatgpt_plan
from machine.config import LOG
from machine.credentials import own_chatgpt
from machine.credentials.vault import VaultError
from machine.owner_error import OwnerError

# What the two choices mean, kept in the record of what the person agreed to
ASKED = 'The Machine sends what you ask it straight to ChatGPT, on your plan.'
BACKGROUND = 'Also for work it does by itself: reviews, briefs and drafts it prepares. The messages for these go to OpenAI too.'
OVER = {'declined', 'canceled', 'expired'}  # they stopped it themselves: nothing went wrong


class ChatGPTOwnApp:
    ACTIONS = {'chatgpt_own': 'chatgpt_own_action'}

    def chatgpt_own_view(self):
        """What the card shows; None where there is none: flag off, hosted, or no sign-in and an AI that isn't ChatGPT or a
        computer without what a sign-in needs (own_chatgpt.can_sign_in)."""
        if not own_chatgpt.offered(self.config):
            return None
        view = own_chatgpt.status(self.config)
        if not (view.get('signed_in') or own_chatgpt.can_sign_in() and chatgpt_plan.takes(self.config)):
            return None
        attempt = self.__dict__.get('_chatgpt_attempt')
        ended = self.__dict__.get('_chatgpt_ended')
        return {**view, 'waiting': bool(attempt and not attempt.done.is_set()), 'limited': chatgpt_plan.limited(self.config),
                'problem': ended if ended and ended not in OVER | {'signed_in', 'no_plan'} else None}

    def chatgpt_own_action(self, name, args, owner_dashboard=False):
        """{'do': 'sign_in', 'background', 'another'} -> {'url'}: OpenAI's page, to open in the browser; 'cancel'; 'background'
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
                attempt = own_chatgpt.Attempt(self.config, background, words, args.get('another') is True)
                self._chatgpt_attempt, self._chatgpt_ended = attempt, None
                threading.Thread(target=self.chatgpt_own_wait, args=(attempt,), name='chatgpt-own', daemon=True).start()
                out = {'url': attempt.url}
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
                raise ValueError('do is sign_in, cancel, background, seen or sign_out')
        except own_chatgpt.Refused:
            raise OwnerError(i18n.t('You’re signed out of ChatGPT here. Sign in again.')) from None
        except (VaultError, OSError) as error:
            LOG.warning('chatgpt own sign-in do=%s error=%s', do, type(error).__name__)
            raise OwnerError(i18n.t('Your Machine couldn’t save that. Try again.')) from None
        return {**out, 'chatgpt_own': self.chatgpt_own_view()}

    def chatgpt_own_wait(self, attempt):
        outcome = attempt.wait()
        LOG.info('chatgpt own sign-in ended=%s', outcome)
        if self.__dict__.get('_chatgpt_attempt') is attempt:
            self._chatgpt_ended = outcome
        if outcome in ('signed_in', 'no_plan'):
            chatgpt_plan.forget()

    def chatgpt_own_stop(self):
        attempt = self.__dict__.get('_chatgpt_attempt')
        if attempt and not attempt.done.is_set():
            attempt.cancel()
