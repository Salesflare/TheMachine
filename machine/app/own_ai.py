"""Settings, Model: choosing the AI on a Machine that has no OpenClaw or took its AI over from there (machine/engine/own_ai.py), from any device: the owner's
ChatGPT plan (signing in is machine/app/chatgpt_own.py's), their Claude plan through the `claude` program on the Machine's computer,
or an API key. A try takes up to some minutes, so it runs beside the request and the dashboard reads how it went. A key is in the one
request that brings it, never in an answer, an error or the log."""
import threading

import i18n
from machine import openclaw_off
from machine.config import LOG
from machine.engine import claude_program, own_ai
from machine.owner_error import OwnerError


class OwnAiApp:
    ACTIONS = {'own_ai': 'own_ai_action'}

    def own_ai_view(self):
        """What the choice shows; None on a Machine that takes its AI from OpenClaw or its hosting."""
        if not openclaw_off.chooses_ai(self.config):
            return None
        now = self.__dict__.get('_own_ai') or {}
        return {'uses': own_ai.uses(self.config), 'claude': bool(claude_program.program(self.config)), 'trying': now.get('trying'), 'problem': now.get('problem'), 'failed': now.get('failed'),
                'keys': [{'provider': name, 'name': own_ai.NAMES[name], 'link': link} for name, link in own_ai.KEYS.items()]}

    def own_ai_tidy(self):
        if openclaw_off.ours(self.config):
            try:
                own_ai.tidy(self.config)
            except OSError as error:
                LOG.warning('own ai folder left as it is: %s', type(error).__name__)

    def own_ai_action(self, name, args, owner_dashboard=False):
        """{'provider', 'key'}: works with this AI once it answered a short test. Only the owner, on the dashboard."""
        if not owner_dashboard:
            raise ValueError('Only the owner can do this, on the dashboard')
        if not openclaw_off.chooses_ai(self.config):
            raise OwnerError(i18n.t('This isn’t available on this Machine.'))
        provider, key = args.get('provider'), args.get('key')
        if provider not in own_ai.NAMES or key is not None and not isinstance(key, str):
            raise ValueError('provider is one of ' + ', '.join(own_ai.NAMES))
        self.own_ai_use(provider, key.strip() if key else None)
        return {'own_ai': self.own_ai_view()}

    def own_ai_use(self, provider, key=None):
        lock = self.__dict__.setdefault('_own_ai_lock', threading.Lock())
        if not lock.acquire(blocking=False):
            raise OwnerError(i18n.t('Your Machine is still trying the last one. Wait a moment.'))
        self._own_ai = {'trying': provider}
        threading.Thread(target=self.own_ai_try, args=(provider, key, lock), name='own-ai', daemon=True).start()

    def own_ai_try(self, provider, key, lock):
        from machine.engine import own_move  # here only: it loads the engine's half, which an app with it off never does
        problem = None
        try:
            own_move.choose(getattr(self, 'config_path', None), self.config, provider, key)
        except own_ai.Refused as refused:
            problem = str(refused)
        except Exception as error:  # noqa: BLE001 - whatever it is, the screen must not wait on it for ever
            LOG.warning('own ai not chosen provider=%s error=%s', provider, type(error).__name__)
            problem = i18n.t('Your Machine couldn’t save that. Try again.')
        finally:
            self._own_ai = {'problem': problem, 'failed': provider} if problem else {}
            lock.release()
        LOG.info('own ai provider=%s chosen=%s', provider, not problem)
