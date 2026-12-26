"""iMessage from The Machine's desktop app on a Mac (machine/sources/imessage.py, desktop/src/imessage.rs): the app turns
it on in its Settings (imessage_connect), then checks in every few seconds with what Messages has that is new
(imessage_rows), takes the replies the owner approved to send through Messages, and says what came of each. A mixin of
assistant.App (APP_MIXINS). Each action is the owner's own, from the app signed in to this Machine (api/action with the
dashboard's token), never an agent's call; every one after the first carries the connection id it was given. Only the
person turning it on in Settings makes or takes over a connection: a check-in of a disconnected account, or of a Mac
another one took over from, is refused and changes nothing."""
import datetime as dt
import threading

from machine.sending import imessage_send
from machine.app.obsidian import same_connection
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.sources import imessage
from machine.store.core import checkpoint
from machine.timeutil import now

NOT_CONNECTED = 'iMessage isn’t connected on this Machine. Turn it on again in Settings.'
OTHER_MAC = 'Another Mac reads iMessage for this Machine now. Turn it on again in Settings to read from this one.'


class ImessageApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'imessage_connect': 'imessage_action', 'imessage_rows': 'imessage_action'}

    def imessage_action(self, name, args, owner_dashboard=False):
        """connect: the account the app feeds (made the first time and taken by the running app, no restart), with where
        its reads stand. rows: a batch of what Messages has, kept in one commit with its cursors; the answers to the
        sends the app took; and the sends waiting for it. Only from the owner's own signed-in app."""
        if not owner_dashboard:
            raise OwnerError('Only the owner connects iMessage, from The Machine desktop app on their Mac')
        if name == 'imessage_connect':
            return self.imessage_connect(args.get('connection'), args.get('name'))
        account = imessage.app_account(self.config)
        if not account:
            raise OwnerError(NOT_CONNECTED)
        if not same_connection(account, args.get('connection')):
            raise OwnerError(OTHER_MAC)
        try:
            rows, names, after, since, since_row, problem = imessage.parse(args)
        except imessage.Refused as refused:
            raise ValueError(str(refused)) from None
        outbox = imessage_send.OUTBOX
        outbox.heard(account['id'])
        for sent in args.get('sent') or []:
            if isinstance(sent, dict) and isinstance(sent.get('id'), str):
                guid, error = sent.get('guid'), sent.get('error')
                outbox.answer(account['id'], sent['id'], guid if isinstance(guid, str) else None, error if isinstance(error, str) else None)
        stored = 0
        with self.account_fence(account) as live:
            if not live:  # disconnected while this batch came in: nothing of it kept
                raise OwnerError(NOT_CONNECTED)
            with self.store.connect() as db:
                state = checkpoint(db, account['id']) or {}
            imessage.heard(state, problem, now())
            if after is None:  # a check-in without a read: where the reads stand stays
                after, since, since_row = state.get('after'), state.get('since'), state.get('since_row') or 0
                self.store.commit_page(account['id'], state, [], empty_receipt=False)
            else:  # never back: a batch older than what is kept moves nothing
                after = max(int(state.get('after') or 0), after)
                since, since_row = max((int(state.get('since') or 0), int(state.get('since_row') or 0)), (since, since_row))
                if rows:
                    stored = imessage.take(self.store, account, rows, names, state, after, since, since_row)
                else:
                    state.update(mode='incremental', after=after, since=since, since_row=since_row, coverage=imessage.COVERAGE)
                    self.store.commit_page(account['id'], state, [], empty_receipt=False)
        if stored:
            LOG.info('imessage rows=%d stored=%d', len(rows), stored)
        # replaces: a new account that takes over from an own connector starts at Messages' newest row
        return {'after': after, 'since': since, 'since_row': since_row, 'replaces': bool(account.get('replaces')),
                'sends': outbox.take(account['id'])}

    def imessage_connect(self, connection=None, name=None):
        """The iMessage account the desktop app feeds, and its connection id for the app's requests. The same Mac again
        (its connection id) keeps its account; another Mac takes it over with a new id, and what the first one brought
        in stays. An own iMessage connector the owner built stops reading here (replaced_by), and this one starts at
        Messages' newest message, so nothing comes in twice. Returns its id, connection id and where its reads stand:
        after and since None for a new one (the app starts it BOOTSTRAP_DAYS back, or at the newest when it replaces)."""
        path = getattr(self, 'config_path', None)
        if not path:
            raise OwnerError('This Machine can’t save its settings')
        import onboarding
        with self.__dict__.setdefault('connect_lock', threading.Lock()):
            config = onboarding.load(path)
            account = imessage.app_account(config)
            made = not account
            if made:
                account = imessage.new_account(config, imessage.DESKTOP, name)
                replaced = imessage.own_connectors(config)
                if replaced:
                    account['replaces'] = [a['id'] for a in replaced]
                    for own in replaced:
                        own['replaced_by'] = account['id']
                config['accounts'] = [*config.get('accounts', []), account]
            elif not same_connection(account, connection):
                account['connection'] = imessage.new_account(config, imessage.DESKTOP)['connection']  # another Mac: a new id
            onboarding.save(path, config)
            try:
                self.accounts_follow_action('accounts_follow', {})
                if not imessage.app_account(self.config):
                    self.adopt_accounts([account], {}, {})
                running = imessage.app_account(self.config)
                running['connection'] = account['connection']
            except Exception as error:  # noqa: BLE001 - its batches would be refused
                LOG.warning('imessage account not taken live error=%s', type(error).__name__)
                raise OwnerError('Your Machine couldn’t start reading iMessage. Try again in a minute.') from None
        with self.store.connect() as db:
            state = checkpoint(db, account['id']) or {}
        LOG.info('imessage connected made=%s', made)
        return {'account': account['id'], 'connection': account['connection'], 'after': state.get('after'),
                'since': state.get('since'), 'replaces': bool(account.get('replaces')), 'rows': imessage.ROWS_MAX,
                'days': imessage.BOOTSTRAP_DAYS, 'silent': (dt.timedelta(minutes=imessage.SILENT_MINUTES)).seconds}
