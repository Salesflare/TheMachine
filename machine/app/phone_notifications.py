"""Android notifications from The Machine's own app (machine/sources/phone_app.py): a phone's device token, asked for
by the signed-in app, and Remove on the Android card. A mixin of assistant.App (APP_MIXINS)."""
import threading

from machine.config import LOG
from machine.owner_error import OwnerError
from machine.sources import phone_app


class PhoneNotificationsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'phone_notifications_register': 'phone_notifications_action', 'phone_notifications_remove': 'phone_notifications_action'}

    def phone_notifications_action(self, name, args, owner_dashboard=False):
        """register: a token for this phone, once, and the Android account it feeds (made the first time and taken by the
        running app, no restart). remove: that phone's token ends; the account and what it brought stay. With replaced
        (the app kept a new token for the same phone first): what the old one sent that wasn't read yet stays too. Only
        the owner's own dashboard origin (the app sends it with the page's sign-in and CSRF token), never an agent's call."""
        if not owner_dashboard:
            raise OwnerError('Only the owner adds a phone, from The Machine app')
        if name == 'phone_notifications_remove':
            device = str(args.get('id') or '')
            if not phone_app.DEVICE_ID.fullmatch(device):
                raise ValueError('Invalid phone')
            replaced = args.get('replaced') is True
            self.store.phone_revoke(device, 'replaced' if replaced else 'removed', drop_unread=not replaced)
            LOG.info('phone notifications removed')
            return {'removed': True}
        path = getattr(self, 'config_path', None)
        if not path:
            raise OwnerError('This Machine can’t save its settings')
        # One at a time with Connections (connect_remove holds it from the file's change until the running app let go):
        # a Disconnect under way never leaves the phone read without its account in the file, or the other way round
        with self.__dict__.setdefault('connect_lock', threading.Lock()):
            return self.phone_notifications_take(path, args)

    def phone_notifications_take(self, path, args):
        """register, under connect_lock: the Android account (made the first time), taken by the running app, then the
        phone's token."""
        import onboarding
        config = onboarding.load(path)
        account = phone_app.app_account(config)
        made = not account
        if made:
            account = phone_app.new_account(config)
            config['accounts'] = [*config.get('accounts', []), account]
            onboarding.save(path, config)
        # The running app must read the account before a token goes out: uploads are checked against the running
        # config, so a token for an account only in the file gets 410 turned_off and the app forgets it. accounts_follow
        # never takes an Android account (workers.LIVE_SKIP: the OpenClaw way needs a start), so this one, the app's
        # own with nothing to start, is taken here. Also one saved before but never taken (an earlier register). If it
        # can't be: no token, and an account made just now goes again; one saved before stays (only a start reads it).
        try:
            self.accounts_follow_action('accounts_follow', {})
            if not any(a.get('id') == account['id'] for a in self.config.get('accounts') or []):
                self.adopt_accounts([account], {}, {})
        except Exception as error:  # noqa: BLE001 - a token now would get 410 on every upload
            LOG.warning('phone account not taken live error=%s', type(error).__name__)
            if made:
                config['accounts'] = [a for a in config['accounts'] if a.get('id') != account['id']]
                onboarding.save(path, config)
            raise OwnerError('Your Machine couldn’t start reading this phone. Try again in a minute.') from None
        device, token = phone_app.register(self.store, args.get('label'), args.get('replaces'), args.get('notes') is not False)
        LOG.info('phone notifications registered')
        return {'id': device, 'token': token, 'account': account['id'], 'heartbeat_seconds': phone_app.HEARTBEAT_SECONDS,
                'batch_max': phone_app.BATCH_MAX}
