"""Connections: The Machine's own sign-ins to the owner's tool servers (machine/credentials/tool_sign_in.py), once it doesn't use OpenClaw,
which keeps its own. Signing in happens on the server's own page, in the owner's browser; here is only its address, and how it ended.
It comes back to 127.0.0.1 of the device with that browser: to the Machine itself on its own computer, else (`away`) the owner pastes it."""
import threading

import i18n
from machine import openclaw_off, own_address
from machine.app import tool_servers
from machine.config import LOG
from machine.credentials import tool_sign_in
from machine.credentials.vault import VaultError
from machine.dashboard_link import dashboard_opened_at
from machine.owner_error import OwnerError
from machine.sources import live_lookup

WHY = {'unreachable': 'That tool can’t be reached right now. Try again in a few minutes.', 'declined': 'It wasn’t allowed on the tool’s page. You can try again.',
       'expired': 'Nothing came back. Try again.', 'not_saved': 'Your Machine couldn’t save the sign-in. Try again.',
       'no_registration': 'This tool doesn’t let new apps sign in by themselves.', 'not_offered': 'This tool doesn’t offer a sign-in The Machine can use.'}
OTHER = 'The sign-in didn’t finish. Try again.'


class ToolSignInsApp:
    ACTIONS = {'tool_sign_in': 'tool_sign_in_action'}

    def tool_sign_in_servers(self):
        """{name: its settings} of the servers that want a sign-in of the owner's, less what The Machine is connected to itself."""
        return {name: s for name, s in tool_servers.configured(self.config).items() if s.get('auth') == 'oauth' and tool_sign_in.safe(s.get('url'))
                and not live_lookup.covers(self.config, s) and not own_address.ours(self.config, s, name)}

    def tool_sign_ins_offered(self):
        return openclaw_off.on(self.config) or bool(self.config.get(openclaw_off.WANT))  # told to work without it: first these, then it switches

    def tool_sign_ins_view(self):
        """[{'name', 'title': what the owner calls it, 'state', 'waiting', 'away', 'problem', 'works': through OpenClaw, until then}], or None while OpenClaw signs in for both."""
        if not self.tool_sign_ins_offered():
            return None
        servers = self.tool_sign_in_servers()
        attempt, ended = self.__dict__.get('_tool_attempt'), self.__dict__.get('_tool_ended') or {}
        waiting = attempt.name if attempt and not attempt.done.is_set() else None
        state = tool_sign_in.status(self.config, {name: s['url'] for name, s in servers.items()}) if servers else {}
        return [{'name': name, 'title': tool_sign_in.title(self.config, name) or None, 'state': state[name], 'waiting': name == waiting, 'away': name == waiting and attempt.away and not attempt.home, 'works': not openclaw_off.on(self.config),
                 'problem': i18n.t(WHY.get(ended[name], OTHER)) if ended.get(name) else None} for name in servers] or None

    def tool_sign_in_action(self, name, args, owner_dashboard=False):
        """{'do': 'sign_in', 'server', 'away', 'origin'} -> {'url'}: the page to open in the browser, which comes back by itself to the dashboard
        at `origin` when that is its own address; 'answer' with 'address', what the browser came
        back with; 'cancel'; 'sign_out' with 'server'. Only the owner, on the dashboard."""
        if not owner_dashboard:
            raise ValueError('Only the owner can do this, on the dashboard')
        do, server, out = args.get('do'), args.get('server'), {}
        servers = self.tool_sign_in_servers() if self.tool_sign_ins_offered() else {}
        if do in ('sign_in', 'sign_out') and server not in servers:
            raise OwnerError(i18n.t('This isn’t available on this Machine.'))
        try:
            if do == 'sign_in':
                self.tool_sign_in_stop()
                attempt = tool_sign_in.Attempt(self.config, server, servers[server]['url'], servers[server].get('oauth'), away=args.get('away') is True,
                                               home=self.tool_sign_in_home(args.get('origin')))
                self._tool_attempt, self._tool_ended = attempt, {}
                threading.Thread(target=self.tool_sign_in_wait, args=(attempt,), name='tool-sign-in-wait', daemon=True).start()
                out = {'url': attempt.url, 'home': bool(attempt.home)}
            elif do == 'answer':
                self.tool_sign_in_answer(args.get('address'))
            elif do == 'cancel':
                self.tool_sign_in_stop()
            elif do == 'sign_out':
                tool_sign_in.forget(self.config, server)
            else:
                raise ValueError('do is sign_in, answer, cancel or sign_out')
        except tool_sign_in.Refused as refused:
            LOG.info('tool sign-in not started why=%s', refused)
            raise OwnerError(i18n.t(WHY.get(str(refused), OTHER))) from None
        except (VaultError, OSError) as error:
            LOG.warning('tool sign-in do=%s error=%s', do, type(error).__name__)
            raise OwnerError(i18n.t('Your Machine couldn’t save that. Try again.')) from None
        return {**out, 'tool_sign_ins': self.tool_sign_ins_view()}

    def tool_sign_in_home(self, origin):
        """Where a tool's page can send this browser back to: the dashboard at the address it is open at. '' when that isn't one of its own."""
        address = dashboard_opened_at(self.config, origin)
        if origin and not address:
            LOG.info('sign-in can not come back by itself why=address_not_configured')
        return address + tool_sign_in.HOME if address else ''

    def tool_sign_in_answer(self, address):
        """The address the tool's page came back to, or only its query. Never kept, logged or said again: it holds the code."""
        attempt = self.__dict__.get('_tool_attempt')
        if not attempt or attempt.done.is_set():
            raise OwnerError(i18n.t('This sign-in has ended. Start again.'))
        text = address.strip() if isinstance(address, str) and len(address) <= 8000 else ''
        if not attempt.answered(text.rpartition('?')[2].partition('#')[0]):
            raise OwnerError(i18n.t('That isn’t the address of this sign-in. Copy all of it, from http://127.0.0.1 on.'))
        self.tool_sign_in_ended(attempt)

    def tool_sign_in_wait(self, attempt):
        attempt.done.wait()
        LOG.info('tool sign-in ended=%s', attempt.outcome)
        self.tool_sign_in_ended(attempt)

    def tool_sign_in_ended(self, attempt):
        if self.__dict__.get('_tool_attempt') is attempt:
            self._tool_ended = {} if attempt.outcome in ('signed_in', 'canceled') else {attempt.name: attempt.outcome}

    def tool_sign_in_stop(self):
        attempt = self.__dict__.get('_tool_attempt')
        if attempt and not attempt.done.is_set():
            attempt.end()
