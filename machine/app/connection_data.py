"""Delete data for one connection, from Connections (machine/connection_data.py): what it would take in numbers, the owner's press,
and the worker that carries it out beside the service's own work. A mixin of assistant.App."""
import sqlite3
import threading

import onboarding
from machine import connection_data
from machine.config import LOG
from machine.fleet import left_accounts
from machine.owner_error import OwnerError
from machine.sources.connectors import reconnect_help
from machine.store import connections_left

LOOK = 5       # seconds between two looks at a disconnect that is under way
AGAIN = 600    # after an error


class ConnectionDataApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = dict.fromkeys(('connection_data', 'connection_delete_data'), 'connection_data_action')

    def connection_data_action(self, name, args, owner_dashboard=False):
        """connection_data: what Delete data would take of `account` and leave (connection_data.counts). connection_delete_data: do it;
        a connected one is disconnected first, by this very press, and only then is anything noted. `hosted`: the control plane
        holds its sign-in and has just agreed to end it (the page asked it first)."""
        if not owner_dashboard:
            raise OwnerError('Only the owner deletes data, from the dashboard')
        accounts, connected = self.connection_data_accounts(args.get('account'))
        ids = [a['id'] for a in accounts]
        if name == 'connection_data':
            with self.store.connect() as db:
                return connection_data.counts(db, ids)
        if not getattr(self, 'config_path', None):
            raise OwnerError('This service cannot save its settings')
        try:
            connection_data.room(self.config)
        except connection_data.NoRoom:
            raise OwnerError('There is no room for the safety copy. Free up some space first.') from None
        LOG.info('delete data asked account=%s connected=%s', ids[0], connected)
        card, before, out = connections_left.card(accounts[0]), self.config_path.read_text(), {'state': 'deleting'}
        if connected:
            out = {**self.connect_action('connect_remove', {'account': ids[0]}, account_page=args.get('hosted') is True), **out}
        with self.__dict__.setdefault('connect_lock', threading.Lock()):
            if not connection_data.ask(self.config_path, self.config, accounts, card, before):
                raise OwnerError('It is connected again. Disconnect it first.')
        self.connection_data_start()
        return out

    def connection_data_accounts(self, account_id):
        """([the account whose data goes], whether it is connected), or a disconnected one whose data is here. Never its Google Docs, which
        stop with it: what those brought in stays, with a Delete data of its own."""
        account = next((a for a in self.config.get('accounts') or [] if a.get('id') == account_id), None)
        if account:
            help_ = reconnect_help(account, None)
            if help_.get('shared_by'):
                raise OwnerError(f"Shared by {help_['shared_by']}: only its admins can change it")
            if help_.get('shared_with'):
                raise OwnerError(f"Stop sharing it with {help_['shared_with']} first")
            return [account], True
        with self.store.connect() as db:
            found = next((a for a in connections_left.left(db, self.config) if a['id'] == account_id), None)
        if not found:
            raise OwnerError('Nothing of that connection is left here')
        return [found], False

    def connection_data_start(self):
        """The worker, while there is something to do; also at the service's start (serve.py), which goes on where the last one stopped."""
        with self.__dict__.setdefault('connection_data_lock', threading.Lock()):
            running = self.__dict__.get('connection_data_thread')
            if connections_left.items(self.config) and not (running and running.is_alive()):
                self.connection_data_thread = threading.Thread(target=self.connection_data_worker, name='delete-data', daemon=True)
                self.connection_data_thread.start()

    def connection_data_worker(self):
        wait = 0
        while not self.stop.wait(wait):
            wait = LOOK
            with self.connection_data_lock:
                left = connections_left.items(self.config)
                if not left:
                    self.connection_data_thread = None  # a press from here on starts another
                    return
            for item in left:
                try:
                    lock = self.__dict__.setdefault('connect_lock', threading.Lock())
                    with lock:
                        state = connection_data.ready(self.config, onboarding.load(self.config_path), item)
                        if state == 'over':
                            LOG.info('delete data dropped: connected again account=%s', item['accounts'][0])
                            connection_data.drop(self.config_path, self.config, item)
                    if state == 'go':
                        connection_data.run(self.store, self.config_path, self.config, item, self.stop, lock)
                        self.graph_later()  # people and projects without what went, in the graph worker's own build
                except connection_data.Stopped:
                    return
                except (sqlite3.Error, OSError, ValueError, KeyError, TypeError, onboarding.SetupError) as error:
                    LOG.error('delete data not finished, tried again in ten minutes error=%s', type(error).__name__)
                    wait = AGAIN
