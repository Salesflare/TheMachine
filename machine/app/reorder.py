"""Reorders, the App's part: its routine template (routine_templates.Template), listed in machine/main.py's
ROUTINE_TEMPLATES (docs/code-map.md).

Its run (run, from machine.app.routines.routine_template_run), every morning: plain code lists the Shopify stores' order mail
not read yet (reorder.candidates). Only when there is any does one small model call (reorder_pass: the background
model, no agent, no tools) read it, once the usage budget allows like any background turn; what holds up against the
mail is kept as purchases. Then plain code finds the items due again (reorder.due) and makes one quiet to-do per item:
it waits in the list and the morning summary, no buzz. An item ordered again closes its open to-do by itself. A test
run only lists what is due.

Each to-do is Work or Personal by what the order was for (the model's area). Do it hands the owner to the store to
review and pay. The local Shop prototype can also read their orders when they press Run now."""
import datetime as dt
import logging

from machine import feature_flags
from machine.admin import shop as admin_shop
from machine.help import chat as help_chat
import model_service
import i18n
from machine.routines import reorder
from machine.routines import templates as routine_templates
from machine.routines import core as routines
from machine import todo_areas
from connectors import shop
from machine import todo_states
from machine.app import shop_todos
from machine.owner_error import OwnerError
from machine.sources.connectors import CONNECTOR_HELPERS
from machine.store import outcomes
from models import background_model
import timeutil

LOG = logging.getLogger('personal-assistant')
REORDER_TIMEOUT = 120  # seconds the model call may take
SHOP_ORDER_PAGES = 3


class ReorderTemplate(routine_templates.Template):
    KEYS = ('reorder',)
    KIND = 'reorder'
    ACTIONS = {'reorder_checkout': 'checkout_action'}

    def run(self, run, key):
        """A Reorders run (routine_template_run): always done here, never an agent turn (True). No order mail to read:
        only plain code, no model. Else the model call in a thread of its own once the usage budget allows."""
        if run['id'] in self.app.__dict__.get('_routine_steps', ()):
            return True  # its pass is running
        found = self.reorder_found()
        account = shop.personal_account(self.config) if str(run['period']).startswith('now:') else None
        if not found:
            if account:
                self.routine_spawn(lambda _: self.reorder_finish(run, account), run['id'])
            else:
                self.reorder_finish(run)
            return True
        if self.routine_held(run):  # the usage budget, or another wait of its (App.routine_held)
            return True  # a next step
        self.background_started()
        self.routine_spawn(lambda _: self.reorder_pass(run, found, account), run['id'])
        return True

    def checkout_action(self, name, args, owner_dashboard):
        if not owner_dashboard:
            raise OwnerError('Open it at the store from the to-do.')
        sid = args.get('suggestion_id')
        if not isinstance(sid, str):
            raise ValueError('Invalid to-do')
        with self.store.connect() as db:
            row = db.execute('SELECT status,area,title,body,event_ids FROM suggestions WHERE id=?', (sid,)).fetchone()
            shown = reorder.saved(db, sid)
            names = shop_todos.todo_names(db, self.config, row) if row else []
        if not shown or not row or row['status'] not in todo_states.OPEN_NOT_SNOOZED:
            raise OwnerError('That to-do is no longer open')
        return reorder.way(shown, shop.checkout_client(self.config, row['area'], CONNECTOR_HELPERS), names)

    def shop_orders(self, account, today, since=None):
        """The orders Shop tracks, kept as evidence for Reorders and, with the flag `admin`, for where their parcels are.
        since: their first day (App.admin_shop); else as far back as Reorders looks."""
        grant = shop.read_grant(self.config, account, CONNECTOR_HELPERS)
        if not grant:
            return
        aid = account['id']
        client, events, bought, page = shop.Client(grant), [], [], {'limit': 10}
        parcels = feature_flags.on(self.config, 'admin')
        dates = {'from': (since or today - dt.timedelta(days=reorder.LOOK_DAYS)).isoformat(), 'to': today.isoformat()}
        try:
            for _ in range(SHOP_ORDER_PAGES):
                found = client.call('search_orders', {'orders': {'filters': {'status': 'all', 'date': dates}, 'pagination': page}})
                for order in shop.rows(found.get('orders')):
                    event = reorder.shop_order(aid, order, today)
                    if event:
                        events.append(event)
                    held = event or parcels and admin_shop.event(aid, order)
                    if parcels and held:
                        bought.append((order, held))
                pagination = shop.obj(found.get('pagination'))
                if not pagination.get('has_next_page') or not pagination.get('cursor'):
                    break
                page = {'limit': 10, 'cursor': pagination['cursor']}
        except shop.ShopError:
            pass  # keep the pages read so far, and still run over mail
        def after(db, rules, left):
            reorder.ensure(db)  # Reorders may never have run here
            reorder.record_shop(db, aid, events)
            if bought:
                admin_shop.keep(db, aid, [order for order, _ in bought])
        page = events + [held for _, held in bought if held not in events]
        if page:
            self.store.commit_page(aid, None, page, record_sync=False, history=True, after=after)

    def reorder_found(self):
        accounts = [a['id'] for a in self.cleanup_accounts()]
        with self.store.connect() as db:
            reorder.ensure(db)
            return reorder.candidates(db, accounts, timeutil.clock()) if accounts else []

    def reorder_ask(self, prompt):
        ask = getattr(self, 'reorder_model', None)  # tests and the sandbox: (prompt) -> reply
        try:
            if ask:
                return ask(prompt)
            model = background_model(self.config)
            return model_service.run(self.config, prompt, '/'.join(model) if model else None, timeout=REORDER_TIMEOUT, purpose='reorder')
        except help_chat.Unavailable:
            return None

    def reorder_pass(self, run, found, account=None):
        """The one model call over the new order mail; what holds up is kept, then the run ends as reorder_finish. A
        reply that isn't one: didn't work, and the next run reads the same mail again."""
        areas = {}
        for c in found:
            mailbox = self.cleanup_account(c['account'])
            areas[c['id']] = 'personal' if not mailbox or todo_areas.area_of_account(mailbox) == todo_areas.PERSONAL else 'work'
        text = self.reorder_ask(reorder.prompt(found, areas))
        answer = reorder.reply(text)
        if answer is None:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                self.routine_failed(db, run['id'], 'no_result' if text else 'runtime_error', self.routines_stamp())
            return
        if not routines.is_test(run):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                reorder.record(db, found, reorder.confirmed(found, answer), self.routines_stamp())
        self.reorder_finish(run, account)

    def reorder_finish(self, run, account=None):
        """Plain code: close what was ordered again, make a to-do per item due, and the run's result."""
        today, stamp, test = self.routines_now().date(), self.routines_stamp(), routines.is_test(run)
        if account and not test:
            self.shop_orders(account, today)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            reorder.ensure(db)
            if not test:
                for row, day in reorder.bought_again(db):
                    outcomes.close_replaced(db, row, 'reorder-bought:' + row['id'], i18n.t('ordered again'), stamp)
            due = reorder.due(db, today)
        if test:
            made = [reorder.text(d)[0] for d in due]
        else:
            made = [reorder.literal(d['row']['title']) for d in due if self.reorder_todo(d)]
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if made:
                routines.report(db, run['id'], text='\n'.join('- ' + m for m in made), stamp=self.routines_stamp())
            else:
                routines.report(db, run['id'], nothing=True, why=i18n.t('Nothing due for a reorder'), stamp=self.routines_stamp())

    def reorder_todo(self, found):
        """One item's to-do, quiet, Work or Personal by the order; its id, or None when it couldn't be made."""
        title, body = reorder.text(found)
        row, work = found['row'], found['row']['area'] == 'work'
        until = found['last'] + dt.timedelta(days=2 * found['usual'])
        try:
            saved = self.store.suggest(f"{reorder.KEY}{found['store']}:{found['item']}:{found['last'].isoformat()}"[:300], title, body,
                                       [row['event_id']], 'now', work=work, personal=not work, quiet=True,
                                       expires_at=until.isoformat(), expires_what=i18n.t('the reorder of {}', reorder.literal(row['title']))[:80])
        except ValueError as error:
            LOG.info('reorder to-do not saved error=%s', type(error).__name__)
            return None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            reorder.save(db, saved['id'], found, self.routines_stamp())
        return saved['id']
