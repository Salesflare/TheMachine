"""The page behind an ask link (machine/store/ai_asks.py): what a connected AI asks its owner for, and the owner's press
on it. A mixin of assistant.App (APP_MIXINS)."""
import json

from machine import ai_access
from machine import timeutil
from machine import feature_flags
from machine.app import offers
from machine.owner_error import OwnerError
from machine.sources.connectors import reconnect_help
from machine.store import ai_asks


class AiAsksApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = dict.fromkeys(('ai_ask', 'ai_ask_press', 'ai_ask_dismiss'), 'ai_ask_action')

    def ai_ask_action(self, name, args, owner_dashboard):
        """What is asked (ai_ask, reads only), the owner's press on it (ai_ask_press) and Not now (ai_ask_dismiss).
        {gone: true} for any link that no longer works."""
        if not owner_dashboard:
            raise OwnerError('Only the owner answers what a connected AI asks for, on the dashboard')
        if not feature_flags.on(self.config, 'ai_setup'):
            return {'gone': True}
        current = timeutil.clock()
        with self.store.connect() as db:
            if name != 'ai_ask':
                db.execute('BEGIN IMMEDIATE')
            ask = ai_asks.find(self, db, args.get('id'), current)
            if not ask:
                return {'gone': True}
            connection = ask['connection']
            if name == 'ai_ask_dismiss':
                ai_asks.settle(db, ask, 'dismissed', current)
                return {'dismissed': True}
            if name == 'ai_ask_press' and ask['kind'] in ai_asks.STARTS:  # hosted: the account runs the sign-in (ai_ask_start: any other)
                ai_asks.left(db, ask, current)
                self.ai_ask_wanted(db, ask, current)
                return {'done': True}
            kind = ai_asks.KINDS[ask['kind']]
            page = {'kind': ask['kind'], 'by': connection['name'], 'at': ask['created_at'], 'messages': bool(connection['messages'])}
            if not hasattr(kind, 'act'):
                if name == 'ai_ask_press':
                    return {'done': True, **(ai_asks.take(self, db, ask, current) or {})}
                return {**page, **kind.view(self, connection, ask['what'])}
            view = kind.view(self, connection, ask['what'], db)
            if not view:
                return {'gone': True}
            review = ai_access.digest(json.dumps(view, sort_keys=True))
            if name != 'ai_ask_press' or args.get('review') != review:
                return {**page, **view, 'review': review}
            used = ai_asks.settle(db, ask, 'pressed', current)
        if used:
            return self.ai_ask_act(ask, used)
        return {'gone': True}

    def ai_ask_act(self, ask, used):
        """The press on a change the dashboard has an action for, once the ask is used up, so two presses do it once. One
        that could not be done opens the link again."""
        try:
            ai_asks.KINDS[ask['kind']].act(self, ask['connection'], ask['what'])
        except Exception:
            with self.store.connect() as db:
                ai_asks.reopen(db, used)
            raise
        return {'done': True}

    def ai_ask_start(self, name, args):
        """connect_start or connect_signin, pressed under an ask link (args.ask, its id): starts the source that was
        asked for, or signs that connection in again, whatever the request says, and uses the ask up. {gone: true}, and nothing starts, when the link no
        longer works. Used up before the start, so two presses start it once and no write waits on a provider; open
        again when the start fails, so the same link can be pressed again."""
        current = timeutil.clock()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            ask = ai_asks.find(self, db, args.get('ask'), current) if feature_flags.on(self.config, 'ai_setup') else None
            used = ai_asks.settle(db, ask, 'pressed', current) if ask and ask['kind'] in ai_asks.STARTS else []
            if used:
                self.ai_ask_wanted(db, ask, current)
        if not used:
            return {'gone': True}
        started = False
        try:
            out = self.connect_action(name, {**{k: v for k, v in args.items() if k not in ('ask', 'account')}, **self.ai_ask_for(name, ask['what'])})
            started = out.get('state') != 'unavailable'
            return out
        finally:
            if not started:
                with self.store.connect() as db:
                    ai_asks.reopen(db, used)

    def ai_ask_wanted(self, db, ask, current):
        """The owner pressed to connect this source after all: an earlier no to it no longer holds."""
        source = ask['what'].get('source')
        if source:  # offers.py names any calendar by one key
            offers.raised(db, 'source:' + ('calendar' if source == 'outlook_calendar' else source), current)

    def ai_ask_for(self, name, what):
        """What connect_start or connect_signin gets for this ask: the source, or the connection as its card's Reconnect does."""
        if 'account' not in what:
            return {'name': what['source']}
        account = next(a for a in self.config['accounts'] if a['id'] == what['account'])  # there: its check just passed
        return {'name': reconnect_help(account, None)['connect_name'], **({'account': account['id']} if name == 'connect_start' else {})}
