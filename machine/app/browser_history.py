"""Browser history from The Machine's browser extension (machine/sources/browser_history.py): a pairing code for a
new browser, asked for on Connections, and Remove on the Browser history card. A mixin of assistant.App (APP_MIXINS)."""
import threading
import time

from machine.config import LOG
from machine import browser_control
from machine.dashboard_link import dashboard_address
from machine.owner_error import OwnerError
from machine.sources import browser_history


class BrowserHistoryApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'browser_history_pair': 'browser_history_action', 'browser_history_remove': 'browser_history_action',
               'browser_history_forget': 'browser_history_action',
               'browser_control_prefer': 'browser_history_action'}

    def browser_history_action(self, name, args, owner_dashboard=False):
        """pair: a one-time code for a new browser, and the account it feeds (made the first time and taken by the
        running app, no restart). remove: that browser's token ends; the account and what it brought stay. Only the
        owner's own dashboard, never an agent's call."""
        if not owner_dashboard:
            raise OwnerError('Only the owner connects a browser, from Connections')
        if name == 'browser_control_prefer':  # Browse with: kept by the Machine, a hint to the extension (browser_control)
            if args.get('prefer') not in browser_control.PREFER:
                raise ValueError('Invalid choice')
            # the row's own browser: a choice made on one computer's row never lands on another that connected since
            device = str(args.get('device') or '')
            if not browser_history.kept_prefer(self.store, device, args['prefer']):
                raise OwnerError('That browser isn’t connected here any more')
            browser_control.set_prefer(args['prefer'], device)
            return {'prefer': args['prefer'], 'saved': True}
        if name == 'browser_history_forget':  # Delete shared history: all of it, from every browser (forget_all)
            account = browser_history.app_account(self.config)
            if not account:
                raise OwnerError('Browser history isn’t connected here')
            browser_history.forget_all(self.store, account['id'], int(time.time() * 1000))
            if hasattr(self, 'collector_wake'):
                self.collector_wake(account['id'])
            LOG.info('browser history shared history deleted')
            return {'deleted': True}
        if name == 'browser_history_remove':
            device = str(args.get('id') or '')
            if not browser_history.DEVICE_ID.fullmatch(device):
                raise ValueError('Invalid browser')
            browser_history.revoke(self.store, device)
            LOG.info('browser history browser removed')
            return {'removed': True}
        path = getattr(self, 'config_path', None)
        if not path:
            raise OwnerError('This Machine can’t save its settings')
        # One at a time with Connections (connect_remove holds it), as phone_notifications_take
        with self.__dict__.setdefault('connect_lock', threading.Lock()):
            account = self.browser_history_account(path)
        code = browser_history.new_code(self.store, account['id'])
        LOG.info('browser history pairing code made')
        return {'code': code, 'expires_in': browser_history.CODE_SECONDS, 'address': dashboard_address(self.config) or '',
                'account': account['id']}

    def browser_history_account(self, path):
        """The Browser history account (made the first time), taken by the running app before a code goes out: uploads
        are checked against the running config, so a browser paired to an account only in the file would get 410."""
        import onboarding
        config = onboarding.load(path)
        account = browser_history.app_account(config)
        made = not account
        if made:
            account = browser_history.new_account(config)
            config['accounts'] = [*config.get('accounts', []), account]
            onboarding.save(path, config)
        try:
            self.accounts_follow_action('accounts_follow', {})
            if not any(a.get('id') == account['id'] for a in self.config.get('accounts') or []):
                self.adopt_accounts([account], {}, {})
        except Exception as error:  # noqa: BLE001 - a code now would pair a browser whose uploads get 410
            LOG.warning('browser history account not taken live error=%s', type(error).__name__)
            if made:
                config['accounts'] = [a for a in config['accounts'] if a.get('id') != account['id']]
                onboarding.save(path, config)
            raise OwnerError('Your Machine couldn’t start reading browsers. Try again in a minute.') from None
        return account
