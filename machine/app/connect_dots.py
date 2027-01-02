"""Connect the dots, the App's part: its routine template (routine_templates.Template), listed in machine/main.py's
ROUTINE_TEMPLATES (docs/code-map.md).

Its run (run, from machine.app.routines.routine_template_run), every week or on Run now: the weekly pass across threads as it
was (machine/routines/opportunities.py through App.opportunity_pass), unchanged: the ledger of checked facts, candidate groups in code,
two judging turns per area that must agree, never across Work and Personal, every quote, date and earlier join checked
in code, at most opportunities.CAP to-dos. The same tables keep what was read, judged and made, so nothing the old
weekly worker proposed or judged is proposed again. Weak evidence: nothing new, no to-do. A test run (Try it) makes no
to-do and keeps no group as judged: its result lists what it would make.

At start (start): an owner who had config `opportunities` on gets this routine once, its first run a week after the
old worker's last one (tomorrow at the soonest). The old worker (App.opportunity_step) never runs while the routine
exists in any state, so there is one runner, and a stopped routine stays stopped."""
import datetime as dt
import logging

import i18n
from machine import feature_flags
from machine.routines import defaults, discoveries, opportunities
from machine.routines import templates as routine_templates
from machine.routines import core as routines
from machine.owner_error import OwnerError
from machine.store import findings
import timeutil

LOG = logging.getLogger('personal-assistant')
KEY = 'dots'


class ConnectDots(routine_templates.Template):
    KEYS = (KEY, 'revisit')
    START = 'connect the dots start'

    def run(self, run, key):
        """A Connect the dots run (routine_template_run): always done here, never an agent turn (True). The pass in a
        thread of its own once the usage budget allows."""
        if run['id'] in self.app.__dict__.get('_routine_steps', ()):
            return True  # its pass is running
        if key == 'revisit' and not routine_templates.shown(self.config, key):  # its flag turned off since: no pass, no to-do
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                routines.report(db, run['id'], nothing=True, why=i18n.t('Nothing clear enough to connect'), stamp=self.routines_stamp())
            return True
        if key == 'revisit' and (self.history_hold() or any(self.sync_lock(a['id']).locked() for a in self.history_accounts())):
            return True
        if self.routine_held(run):  # the usage budget, or another wait of its (App.routine_held)
            return True  # a next step
        self.background_started()
        self.routine_spawn(lambda _: self.dots_pass(run, key), run['id'])
        return True

    def dots_pass(self, run, key=KEY):
        """The weekly pass, then the run's result: the to-dos made, or nothing new."""
        test = routines.is_test(run)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            opportunities.ensure(db)
            discoveries.ensure(db)
            left = None if test else defaults.week_left(db, timeutil.clock(), feature_flags.on(self.config, findings.FLAG))
            if left == 0:
                routines.report(db, run['id'], nothing=True, why=i18n.t('Enough new to-dos for this week'), stamp=self.routines_stamp())
                return
            run_id = opportunities.begin(db)
        words = self.routine_words(run) if key == 'revisit' else ''
        wish = words if words and not routine_templates.is_own(key, words) else ''
        titles, error = self.opportunity_pass(run_id, dry=test, revisit=key == 'revisit', wish=wish, most=left)
        stamp = self.routines_stamp()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if error:
                self.routine_failed(db, run['id'], 'runtime_error', stamp)
            elif titles:
                routines.report(db, run['id'], text='\n'.join('- ' + t for t in titles), stamp=stamp)
            else:
                routines.report(db, run['id'], nothing=True, why=i18n.t('Nothing clear enough to connect'), stamp=stamp)

    def start(self):
        """Config `opportunities` on and this template never had a routine: its routine, on, once."""
        if not opportunities.on(self.config):
            return
        now, stamp = self.routines_now(), self.routines_stamp()
        template = routine_templates.TEMPLATES[KEY]
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            routines.ensure(db)
            if routine_templates.ever(db, KEY):
                return
            opportunities.ensure(db)
            last = db.execute('SELECT max(started_at) FROM opportunity_runs').fetchone()[0]
            anchor = now.date() + dt.timedelta(days=1)
            if last:
                anchor = max(anchor, dt.date.fromisoformat(last[:10]) + dt.timedelta(days=opportunities.EVERY_DAYS))
            try:
                routines.create(db, template['words'], routine_templates.rule(KEY), anchor, routine_templates.AT, now, stamp,
                                name=i18n.t(template['name']), origin='template:' + KEY)
            except OwnerError:  # the routines list is full: the old weekly worker keeps running it
                LOG.info('connect the dots routine not added: routines full')
