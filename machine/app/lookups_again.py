"""The turn of what is looked up again and again in the browser (machine/routines/lookups_again.py): once a day it looks, judges at most
JUDGED new repeats with the small model, and keeps one offer. Off without its flag."""
import datetime as dt
import json
import logging
import threading

import timeutil
from machine import hosted_load, steps_apart, todo_areas
from machine.app.small_ask import ask
from machine.owner_error import OwnerError
from machine.routines import core as routines, lookups_again
from machine.sources import browser_history
from machine.store import findings

LOG = logging.getLogger('personal-assistant')
JUDGED = 5  # repeats a day the model is asked about


class LookupsApp:
    ACTIONS = {}  # its answer comes with the other offers above the to-dos (routine_offer)

    def lookups_step(self):
        """Its turn (machine/routines/finding_steps.py). True when it began to look."""
        now = timeutil.clock()
        thread = getattr(self, '_lookups_thread', None)
        if thread and thread.is_alive():
            return False
        self.lookups_gone()
        account = browser_history.app_account(self.config)
        if not account or not browser_history.prepare_on(self.config) or hosted_load.night(self.config, now.isoformat()):
            return False
        day = now.astimezone(timeutil.local_tz()).date().isoformat()
        with self.store.connect() as db:
            if findings.state(db, lookups_again.MAKER, 'looked') == day or not browser_history.prepare_allowed(db, account['id']):
                return False
            offered = findings.state(db, lookups_again.MAKER, 'offered')
            waits = lookups_again.offer(db) or offered and (now - dt.datetime.fromisoformat(offered)).days < lookups_again.REST_DAYS
            if waits or findings.left(db, self.config) <= 0:
                return False
        if self.background_pause(job=lookups_again.MAKER) or not self.background_spaced():
            return False
        self.background_started()
        self._lookups_thread = threading.Thread(target=self.lookups_look, args=(account, now, day), name='lookups', daemon=True)
        self._lookups_thread.start()
        return True

    def lookups_look(self, account, now, day):
        """The first repeat that holds becomes the offer. Its id, or None."""
        found = steps_apart.finder(self.store, lookups_again.MAKER, account['id'], now.isoformat(), str(timeutil.local_tz()))
        if found is None:
            return None  # no free slot: on its next turn
        made = None
        for _ in range(JUDGED):
            with self.store.connect() as db:
                x = lookups_again.fresh(db, found)
            why = x and lookups_again.judge(self.lookups_ask, x)
            if not why:
                break  # nothing left, or no model now: what wasn't judged comes back
            made = self.lookups_keep(account, x, why, now)
            if why == 'ok':
                break
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.set_state(db, lookups_again.MAKER, 'looked', day)
        LOG.info('lookups: repeats=%d offered=%d', len(found), bool(made))
        return made

    def lookups_ask(self, text, parse):
        return ask(self, text, parse, lookups_again.MAKER, getattr(self, 'lookups_model', None))

    def lookups_keep(self, account, x, why, now):
        """The subject is kept as asked about, and a good one becomes a suggested routine, unless its searches were deleted meanwhile."""
        because = {'kind': lookups_again.KEY, 'page': x['page'], 'n': x['n'], 'since': x['since'], 'events': x['events']}
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if lookups_again.gone(db, because):
                return None
            lookups_again.keep(db, x, why)
            if why != 'ok':
                return None
            findings.set_state(db, lookups_again.MAKER, 'offered', now.isoformat())
            here = self.routines_now()
            return routines.create(db, lookups_again.instructions(x), lookups_again.RULE, here.date() + dt.timedelta(days=-here.weekday() % 7), lookups_again.AT, here,
                                   self.routines_stamp(), name=x['text'], work=todo_areas.area_of_account(account) not in (None, todo_areas.PERSONAL),
                                   origin=lookups_again.ORIGIN + x['key'], state='suggested', why=because)

    def lookups_gone(self):
        """One the owner said no to leaves with its words, and so does one whose searches they deleted."""
        with self.store.connect() as db:
            ids = [r['id'] for r in lookups_again.waiting(db) if r['state'] == 'stopped' or lookups_again.gone(db, json.loads(r['why']))]
        if ids:
            with self.routines_lock(), self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for i in ids:
                    routines.drop_offer(db, i)

    def lookups_answer(self, rid, yes):
        """The line above the to-dos: the yes makes it run, a no is for good."""
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            open_ = lookups_again.offer(db)
            if not open_ or open_['id'] != rid:
                raise OwnerError('That suggestion is gone')
            if yes:
                routines.accept(db, rid, self.routines_now(), self.routines_stamp())
            else:
                routines.drop_offer(db, rid)
        return {'key': lookups_again.KEY, 'added': rid if yes else None}
