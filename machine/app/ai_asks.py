"""The page behind an ask link (machine/store/ai_asks.py): what a connected AI asks its owner for, and the owner's press
on it. A mixin of assistant.App (APP_MIXINS)."""
import timeutil
from machine.owner_error import OwnerError
from machine.store import ai_asks


class AiAsksApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = dict.fromkeys(('ai_ask', 'ai_ask_press', 'ai_ask_dismiss'), 'ai_ask_action')

    def ai_ask_action(self, name, args, owner_dashboard):
        """What is asked (ai_ask, reads only), the owner's press on it (ai_ask_press) and Not now (ai_ask_dismiss).
        {gone: true} for any link that no longer works."""
        if not owner_dashboard:
            raise OwnerError('Only the owner answers what a connected AI asks for, on the dashboard')
        if self.config.get('ai_setup') is not True:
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
            if name == 'ai_ask_press':
                return {'done': True, **(ai_asks.take(self, db, ask, current) or {})}
            return {'kind': ask['kind'], 'by': connection['name'], 'at': ask['created_at'], 'messages': bool(connection['messages']),
                    **ai_asks.KINDS[ask['kind']].view(self, connection, ask['what'])}

    def ai_ask_start(self, name, args):
        """connect_start or connect_signin, pressed under an ask link (args.ask, its id): starts the source that was
        asked for, whatever the request says, and uses the ask up. {gone: true}, and nothing starts, when the link no
        longer works. Used up before the start, so two presses start it once and no write waits on a provider; open
        again when the start fails, so the same link can be pressed again."""
        current = timeutil.clock()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            ask = ai_asks.find(self, db, args.get('ask'), current) if self.config.get('ai_setup') is True else None
            used = ai_asks.settle(db, ask, 'pressed', current) if ask and ask['kind'] == 'connect' else []
        if not used:
            return {'gone': True}
        started = False
        try:
            out = self.connect_action(name, {**{k: v for k, v in args.items() if k not in ('ask', 'account')}, 'name': ask['what']['source']})
            started = out.get('state') != 'unavailable'
            return out
        finally:
            if not started:
                with self.store.connect() as db:
                    ai_asks.reopen(db, used)
