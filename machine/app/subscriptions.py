"""Subscriptions and trials, the App's part: its routine template (routine_templates.Template), listed in
machine/main.py's ROUTINE_TEMPLATES (docs/code-map.md).

The template's own run (subs_template_run, from machine.app.routines.routine_template_run), every month: plain code finds
the candidates (subscriptions.scan) and leaves out what the owner decided (subscriptions.fresh); none ends the run as
nothing new, without a model. Else one small model call confirms and labels them (subs_pass: the background model, no
agent, no tools), once the usage budget allows like any background turn. What it confirms, checked against the mail,
becomes one to-do, quiet like the cleanup to-dos: it waits in the list and the morning summary, no buzz. A new monthly
to-do replaces the open one. A test run only shows its rows.

Between monthly runs, a daily check (subs_soon_step, its step in machine.app.routines.routines_worker) does the same in plain code
over a shorter look back, for a trial that converts or a renewal that charges within SOON_DAYS and wasn't on a to-do
with that date: only then a model call, and a to-do with just those. Nothing due: no model, no to-do.

Each row is Work or Personal by what it is (a SaaS tool the company pays for is Work); the to-do is Work only when every
row is, so a Personal row never lands in a Work to-do.

On the to-do (subs_pick): Keep or Cancel per row, remembered (subscriptions.pick). Cancel only hands the owner a draft
to the merchant, or the merchant's cancel page: nothing is sent, opened or changed here. The draft goes out only from
the send dialog, on the owner's own Send (todos-subs.js, todos-compose.js)."""
import datetime as dt
import json
import logging

from machine.graph import core as graph
from machine.help import chat as help_chat
import model_service
import i18n
from machine.routines import templates as routine_templates
from machine.routines import core as routines
from machine.admin import subs as admin_subs
from machine.routines import defaults, offers as routine_offers, subscriptions
from machine import feature_flags, todo_areas
from machine import owner_name
from machine import todo_states
from machine.store import outcomes, reveals
from models import background_model
from machine.owner_error import OwnerError
import timeutil

LOG = logging.getLogger('personal-assistant')
SUBS_TIMEOUT = 120  # seconds the model call may take
SOON_EVERY = 20 * 3600  # the daily check: about once a day


class SubscriptionsTemplate(routine_templates.Template):
    KEYS = ('subscriptions',)
    KIND = 'subs'
    STEP = 'subscriptions soon'

    def run(self, run, key):
        return self.subs_template_run(run)  # plain code first, one small model call only over candidates

    def ready(self):
        """Their older mail is in and holds a charge, trial or renewal."""
        accounts = [a['id'] for a in self.cleanup_accounts()]
        with self.store.connect() as db:
            if not accounts or not routine_offers.older(db, accounts):
                return False
        return bool(self.subs_found())

    def step(self):
        self.subs_soon_step()  # once a day: a trial or renewal within 7 days

    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {
        'subs_pick': 'subs_pick_action',
        'reveal_seen': 'reveal_seen_action',
    }

    # --- the owner's taps ----------------------------------------------------------------------------------------

    def subs_pick_action(self, name, args, owner_dashboard):
        """Keep, Cancel, or none to take it back, on a row. Cancel returns the draft to show (subscriptions.draft):
        nothing is sent or changed."""
        if not owner_dashboard:
            raise OwnerError('Only the owner decides this, on the dashboard')
        choice = args.get('choice') or None
        try:
            n = int(args.get('item'))
        except (TypeError, ValueError):
            raise OwnerError(i18n.t('That subscription is gone')) from None
        sid = str(args.get('suggestion_id') or '')
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            subscriptions.ensure(db)
            rows = self.subs_rows(db, sid)
            row = subscriptions.pick(db, sid, n, choice, self.routines_stamp(), rows)
            if row.get('contract') and self.admin_on():
                admin_subs.note(db, row['contract'], choice, row.get('amount'), row.get('currency'), self.routines_stamp())
        out = {'saved': True, 'choice': choice}
        if choice == 'cancel':
            out['draft'] = subscriptions.draft(row, graph.person_name(owner_name.full_name(self.config)).strip()[:80])
        return out

    def reveal_seen_action(self, name, args, owner_dashboard):
        """Its reveal starts on this page (machine/store/reveals.py): once per to-do, on whichever device."""
        if not owner_dashboard:
            raise OwnerError('Only the owner opens a to-do, on the dashboard')
        if args.get('admin') is True:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                found = admin_subs.section(db, self.routines_stamp()[:10], 1, self.config.get('accounts') or [], graph.person_name(owner_name.full_name(self.config)))
                return reveals.admin_seen(db, found['groups'])
        return self.store.reveal_seen(str(args.get('suggestion_id') or ''))

    @staticmethod
    def subs_rows(db, suggestion_id):
        """The rows a Subscriptions to-do was made with (its event's metadata)."""
        return subscriptions.made_with(db, suggestion_id)

    # --- a run -----------------------------------------------------------------------------------------------------

    def subs_found(self, soon=False):
        """The candidates still to ask about, plain code (subscriptions.scan, fresh), and the accounts' areas."""
        accounts = [a['id'] for a in self.cleanup_accounts()]
        now = timeutil.clock()
        with self.store.connect() as db:
            subscriptions.ensure(db)
            found = subscriptions.scan(db, accounts, now, soon)
        today, admin = self.routines_now().date(), self.admin_on()
        if admin:  # Admin's list goes along with what this look found, and gives what it knows itself (machine/admin/subs.py)
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                admin_subs.update(db, found)
        with self.store.connect() as db:
            return subscriptions.fresh(db, admin_subs.joined(db, found, today.isoformat()) if admin else found, soon, today)

    def subs_template_run(self, run):
        """The monthly run (routine_template_run): always done here, never an agent turn (True). No candidates: nothing
        new at once, no model. Else the model call in a thread of its own once the usage budget allows."""
        if run['id'] in self.app.__dict__.get('_routine_steps', ()):
            return True  # its pass is running
        found = self.subs_found()
        if not found:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                routines.report(db, run['id'], nothing=True, why=i18n.t('No subscriptions to look at'), stamp=self.routines_stamp())
            return True
        if self.routine_held(run):  # the usage budget, or another wait of its (App.routine_held)
            return True  # a next step
        self.background_started()
        self.routine_spawn(lambda _: self.subs_pass(run, found), run['id'])
        return True

    def subs_soon_step(self):
        """The daily check between monthly runs: plain code, and a model call and a to-do only for a trial or renewal
        within SOON_DAYS that no to-do showed with that date. Only while the template's routine is on with its own
        words."""
        with self.store.connect() as db:
            routine = routine_templates.live(db, 'subscriptions')
            if not routine or routine['state'] != 'on' or not routine_templates.own(routine['origin'], routine['instructions'], routines.steps_of(routine)):
                return
            subscriptions.ensure(db)
            if not db.execute("SELECT 1 FROM routine_runs WHERE routine_id=? AND state IN ('ready','nothing')", (routine['id'],)).fetchone():
                return  # its first run looks at everything
            db.execute('BEGIN IMMEDIATE')
            if not subscriptions.soon_due(db, timeutil.clock(), SOON_EVERY):
                return
        found = self.subs_found(soon=True)
        if not found or self.background_pause(owner=False, job='routine') or not self.background_spaced():
            return
        self.background_started()
        self.subs_pass({'id': None, 'routine_id': routine['id'], 'name': routine['name'], 'period': 'soon'}, found, soon=True)

    def subs_ask(self, prompt):
        ask = getattr(self, 'subs_model', None)  # tests and the sandbox: (prompt) -> reply
        try:
            if ask:
                return ask(prompt)
            model = background_model(self.config)
            return model_service.run(self.config, prompt, '/'.join(model) if model else None, timeout=SUBS_TIMEOUT, purpose='subscriptions')
        except help_chat.Unavailable:
            return None

    def subs_pass(self, run, found, soon=False):
        """The one model call over the candidates; what it confirms, checked against the mail, becomes the to-do after
        the run is settled. None confirmed: nothing new, no to-do. A reply that isn't one: didn't work."""
        areas = {}
        checked = [c for c in found if c.get('checked')]  # a contract of Admin's: its papers were checked when they were read
        found = [c for c in found if not c.get('checked')]
        for c in found:
            account = self.cleanup_account(c['account'])
            areas[c['id']] = 'personal' if not account or todo_areas.area_of_account(account) == todo_areas.PERSONAL else 'work'
        test = run['id'] is not None and routines.is_test(run)
        text = self.subs_ask(subscriptions.prompt(found, areas, feature_flags.on(self.config, reveals.FLAG))) if found else '{"rows": []}'
        answer = subscriptions.reply(text)
        rows = subscriptions.confirmed(found, answer, self.routines_now().date()) if answer is not None else []
        if rows and self.admin_on() and not test:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                admin_subs.feed(db, rows)
        if answer is not None and checked:
            keep = ('key', 'name', 'amount', 'currency', 'period', 'next', 'change', 'area', 'account', 'event', 'link', 'reply', 'contract')
            rows = sorted([*rows, *({k: c[k] for k in keep} for c in checked)], key=lambda r: r['next'])[:subscriptions.MAX_ROWS]
        stamp = self.routines_stamp()
        if run['id'] is not None:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                if answer is None:
                    self.routine_failed(db, run['id'], 'no_result' if text else 'runtime_error', stamp)
                    return
                if not rows:
                    routines.report(db, run['id'], nothing=True, why=i18n.t('No subscriptions to look at'), stamp=stamp)
                else:
                    routines.report(db, run['id'], text='\n'.join('- ' + subscriptions.line(r) for r in rows) if test
                                    else i18n.t('Found {} subscriptions to look at.', len(rows)), stamp=stamp)
        if rows and not test and not self.subs_todo(run, rows, soon) and run['id'] is not None:
            with self.store.connect() as db:
                routines.restate(db, run['id'], 'failed', i18n.t('Couldn’t make the to-do. The next run tries again.'))

    def subs_todo(self, run, rows, soon=False):
        """The one to-do with its rows. Work only when every row is; a monthly one replaces the open one. Returns its
        id, or None."""
        accounts = self.config.get('accounts', [])
        work = all(r['area'] == 'work' for r in rows)
        mine = [self.cleanup_account(r['account']) for r in rows]
        account = next((a for a in mine if a and (todo_areas.area_of_account(a) != todo_areas.PERSONAL) == work), None) \
            or next((a for a in mine if a), None)
        if not account:
            return None
        area = todo_areas.area_of_account(account)
        companies = todo_areas.companies(accounts)
        title = i18n.t('A trial or renewal charges this week') if soon else i18n.t('Subscriptions to review')
        text = '\n'.join([i18n.t('Keep or cancel each one. Nothing is sent or changed without your OK.'), ''] +
                         ['- ' + subscriptions.line(r)[:160] for r in rows])[:700]
        source = f'routine-subs:{run["id"] or "soon-" + self.routines_stamp()[:10]}'
        with self.store.connect() as db:
            older = [] if soon else subscriptions.open_todos(db)
        event_id = self.store.reviewed_event(account['id'], source, subscriptions.KIND, title, text,
                                             {'sender_display': run.get('name') or i18n.t('Subscriptions and trials'),
                                              'routine': run['routine_id'], 'subs': True, 'rows': rows})
        try:
            sid = self.store.suggest(source, title, text, [event_id], when='now', company=area if work and area in companies else None,
                                     work=work, personal=not work)['id']
        except ValueError as error:
            LOG.warning('subscriptions to-do not saved rows=%d error=%s', len(rows), type(error).__name__)
            return None
        with self.store.connect() as db:
            subscriptions.ensure(db)
            subscriptions.record(db, sid, rows, self.routines_stamp())
            defaults.first(db, run['routine_id'], sid)
            reason, stamp = i18n.t('newer list'), self.routines_stamp()
            for old in older:  # closes by itself, not as the owner's Done: "Closed by itself: newer list", with Undo
                row = db.execute(f"SELECT * FROM suggestions WHERE id=? AND status NOT IN {todo_states.sql(todo_states.CLOSED)}", (old,)).fetchone()
                if old == sid or not row or db.execute('SELECT 1 FROM decisions WHERE id=?', ('subs-replaced:' + old,)).fetchone():
                    continue
                outcomes.close_replaced(db, row, 'subs-replaced:' + old, reason, stamp)
        return sid
