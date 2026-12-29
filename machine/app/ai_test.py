"""After the owner signed in to their AI again on the account's page: one short real question, and the answer in
Settings, Model. A sign-in that worked before is otherwise never checked again (model_check.due), so nothing said
whether it worked. The account says a sign-in finished (`signed_in` in its Included AI view), the dashboard asks for the
test once per sign-in. A ChatGPT sign-in restarts the Gateway right after (agent gateway_after_signin): the test waits
for that, or a yes would be followed by a minute without answers. A mixin of assistant.App (APP_MIXINS)."""
import datetime as dt
import logging
import threading
import time

from machine import openclaw_gateway, openclaw_off, system_logs
from machine.owner_error import OwnerError
import model_check
from models import included as models_included, main_model
from timeutil import now

LOG = logging.getLogger('personal-assistant')
RECENT = 1800  # seconds: only a sign-in this fresh is tested
RESTART_WAIT = 180  # the Gateway's restart after a ChatGPT sign-in: waited for this long, then tested anyway
SHOWN = 900  # the answer stays in Settings this long
POLL = 3
TRIES = 3  # a test that never reached the AI (the Gateway still starting) is made again


def restarted_since(config, at, since=system_logs.running_since):
    """Whether the Gateway started after `at` and takes connections."""
    unit = openclaw_gateway.unit()
    if not unit:
        return True  # nothing here restarts it
    up = since([unit]).get(unit)
    return bool(up and up >= at) and not openclaw_gateway.starting(config)


class AiTestApp:
    ACTIONS = {'ai_test': 'ai_test_action'}

    def ai_test_action(self, name, args, owner_dashboard=False):
        """Starts the test of the sign-in that finished at `at` (the account's word), once; `again`: Try again."""
        if not owner_dashboard:
            raise OwnerError('Only the owner picks the model, on the dashboard')
        try:
            at = dt.datetime.fromisoformat(str(args.get('at')))
            age = (dt.datetime.fromisoformat(now()) - at).total_seconds()
        except (TypeError, ValueError):
            raise OwnerError('Invalid time') from None
        held = self.__dict__.get('_ai_test')
        going = bool(held) and held['state'] in ('starting', 'testing')
        if age > RECENT or models_included(self.config) or going or held and held['at'] == args['at'] and args.get('again') is not True:
            return {'status': 'ok', 'ai_test': self.ai_test_view()}
        restarts = args.get('name') == 'ChatGPT' and args.get('again') is not True and not openclaw_off.on(self.config)
        self._ai_test = {'state': 'starting' if restarts else 'testing', 'at': args['at'], 'since': time.monotonic()}
        threading.Thread(target=self.ai_test_run, args=(at if restarts else None,), name='ai-test', daemon=True).start()
        return {'status': 'ok', 'ai_test': self.ai_test_view()}

    def ai_test_view(self):
        held = self.__dict__.get('_ai_test')
        if not held or time.monotonic() - held['since'] > SHOWN:
            return None
        return {k: held[k] for k in ('state', 'at', 'why') if k in held}

    def ai_test_say(self, state, why=None):
        self._ai_test = {'state': state, 'at': self._ai_test['at'], 'since': time.monotonic(), **({'why': why} if why else {})}

    def ai_test_run(self, restart_after=None, restarted=restarted_since, sleep=time.sleep):
        """The test itself (its own thread). The check is model_check_run's: stored, so Needs you and the reviews hear it too."""
        try:
            waited = 0
            while restart_after and waited < RESTART_WAIT and not restarted(self.config, restart_after):
                sleep(POLL)
                waited += POLL
            found = None
            for left in reversed(range(TRIES)):
                self.ai_test_say('testing')
                other = getattr(self, '_model_check_thread', None)
                if other and other is not threading.current_thread() and other.is_alive():
                    other.join(model_check.TIMEOUT)
                self._model_check_thread = threading.current_thread()  # no second check beside this one (model_check_kick)
                found = self.model_check_run(main_model(self.config))
                if found and not model_check.unreached(found):
                    break
                if left:
                    self.ai_test_say('starting')
                    sleep(4 * POLL)
            if found and found.get('ok'):
                self.ai_test_say('works')
            elif found and found.get('limit') == 'limit':
                self.ai_test_say('limit')  # the sign-in works, its plan rests
            else:
                error = str((found or {}).get('error') or '')
                out = found and not found.get('no_model') and (found.get('signed_out') or found.get('key_refused') or model_check.AUTH.search(error))
                self.ai_test_say('failed', 'auth' if out else 'billing' if found and found.get('limit') else 'timeout')
        except Exception as error:  # noqa: BLE001 - the owner reads that it didn't answer, with Try again
            LOG.error('ai test error=%s', type(error).__name__)
            self.ai_test_say('failed', 'timeout')
