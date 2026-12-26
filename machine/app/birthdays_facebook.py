"""Birthdays from Facebook, the App's part: the Birthdays template's Import birthdays from Facebook to-do, part of its
routine template (machine/main.py composes it with machine.app.birthdays.Birthdays into BirthdaysTemplate; docs/code-map.md).

When the Birthdays template runs on a Machine with a browser (the shared one the LinkedIn and X readers use), it
offers one to-do, once: Import birthdays from Facebook. Nothing happens until the owner taps Import there. Then, in a
thread of its own: the page in a tab of its own, scrolled and read, the tab closed (machine/routines/birthdays_facebook.py), and the to-do
shows what was found and who it matched. Only the owner's Save keeps them. Another import is the owner's tap again (Import
again on the to-do, also after Reopen).

Hosted Machines get it too: their browser is the same shared one, seen through the viewer, where the owner signs in to
Facebook themselves. A browser that isn't signed in is said on the to-do, with Sign in to Facebook (the dashboard's
sign-in dialog, connect_site_signin), and nothing is read until the owner is in.

A to-do read before the friends nobody in the Graph were kept gets them at start (birthdays_facebook_fill_old): the same
read in the background, and nothing else on it changes. A read that comes back short is read again a while later, a
few times at most (birthdays_facebook.fill_others); each read is one line in the log, with its counts."""
import datetime as dt
import logging
import secrets
import sqlite3
import subprocess
import sys
import threading
import time
import urllib.request

from machine.routines import birthdays_facebook
from machine.setup import browser_login
from machine.sources import enrichment
from machine import i18n
from machine import todo_areas
from machine.browser import browser_lease_script
from machine import todo_states
from machine.owner_error import OwnerError
from machine import timeutil

LOG = logging.getLogger('personal-assistant')
OFFERED = 'birthdays_facebook:offered'  # enrich_prefs: the to-do was offered once (also when the owner said Not needed)
KIND = 'routine.facebook_birthdays'
FILL_TRIES, FILL_WAIT = 10, 120  # an older to-do's fill at start: the browser may come up after the service
FILL_AGAIN = 900  # a fill's read that came back short: the next one after this many seconds (birthdays_facebook.FILL_READS)
POST_READ_SECONDS = 60  # the step after the page (matching, the preview): past this it stops and the to-do says it failed


class BirthdaysFacebook:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'birthdays_facebook': 'birthdays_facebook_action'}
    FACEBOOK_BIRTHDAYS = birthdays_facebook.PAGE  # tests point it at a made-up page
    START = 'facebook birthdays fill'

    def start(self):
        self.birthdays_facebook_fill_old()  # an older Import birthdays from Facebook to-do: the friends nobody in the Graph has

    def birthdays_facebook_base(self):
        """The shared browser's DevTools address when it answers, else None."""
        base = (browser_login.endpoints(self.config) or [None])[0]
        if not base:
            return None
        try:
            urllib.request.urlopen(base + '/json/version', timeout=5).close()
        except (OSError, ValueError):
            return None
        return base

    def birthdays_facebook_offer(self, run):
        """The to-do, once per Machine, when it has a browser. Returns its id, or None."""
        with self.store.connect() as db:
            if enrichment.pref(db, OFFERED):
                return None
        if not self.birthdays_facebook_base():
            return None
        accounts = self.config.get('accounts', [])
        account = next((a for a in accounts if todo_areas.area_of_account(a) == todo_areas.PERSONAL), None) or \
            next((a for a in accounts if todo_areas.area_of_account(a)), None)
        if not account:
            return None
        title = i18n.t('Import birthdays from Facebook')
        text = i18n.t('Reads the birthdays on Facebook’s birthdays page once, in The Machine’s browser. Nothing is saved before you say so.')
        key = 'birthdays-facebook'
        event_id = self.store.reviewed_event(account['id'], key, KIND, title, text,
                                             {'sender_display': i18n.t('Birthdays'), 'routine': run.get('routine_id'), 'facebook_birthdays': True})
        try:
            sid = self.store.suggest(key, title, text, [event_id], when='now', work=False, personal=True, owner_step=True)['id']
        except ValueError as error:
            LOG.info('facebook birthdays to-do not saved error=%s', type(error).__name__)
            return None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not birthdays_facebook.get(db, sid):
                birthdays_facebook.put(db, sid, 'new', {}, self.routines_stamp())
            enrichment.set_pref(db, OFFERED, sid)
        return sid

    def birthdays_facebook_spawn(self, target, *args):
        """In a thread of its own (tests run it inline: birthdays_facebook_inline)."""
        if getattr(self, 'birthdays_facebook_inline', False):
            return target(*args)
        threading.Thread(target=target, args=args, daemon=True, name='birthdays-facebook').start()

    def birthdays_facebook_action(self, name, args, owner_dashboard):
        """The owner's tap on the to-do: step read (Import, Try again, Import again), save (Save on the preview), add (Add
        them as people: the friends nobody in the Graph has, also after Save) or undo_add (its Undo)."""
        if not owner_dashboard:
            raise OwnerError('Only the owner imports birthdays, on the dashboard')
        sid, step = str(args.get('suggestion_id') or ''), args.get('step')
        stamp = self.routines_stamp()
        picks = seen = photos = None
        if step == 'save':  # which birthdays and pictures are news: worked out from reads only, before the write lock (thousands of people)
            with self.store.connect() as db:
                got = birthdays_facebook.get(db, sid)
                if got and got[0] == 'preview':
                    picks, photos, seen = birthdays_facebook.to_save(db, got[1]), birthdays_facebook.to_photos(db, got[1]), got[2]
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            got = birthdays_facebook.get(db, sid)
            row = db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()
            if not got or not row or row['status'] == 'rejected':
                raise OwnerError('That to-do is gone')
            state = birthdays_facebook.view(db, sid)['state']
            if step == 'read':
                if state == 'reading':
                    return {'state': 'reading'}
                birthdays_facebook.put(db, sid, 'reading', birthdays_facebook.carried(got[1]), stamp)  # Undo keeps who Add added
            elif step == 'save':
                if state != 'preview':
                    raise OwnerError('Import again first')
                if picks is None or got[2] != seen:  # the preview changed in between: worked out again
                    picks, photos = birthdays_facebook.to_save(db, got[1]), birthdays_facebook.to_photos(db, got[1])
                people = birthdays_facebook.write_saved(db, picks, stamp)  # one short write
                saved = len(people)
                # the rest read goes with the preview; the friends nobody in the Graph has stay, for the Add button
                kept = {k: got[1][k] for k in ('found', 'unmatched', 'capped', 'missing', 'read', 'fill') if k in got[1]}  # the read's report
                birthdays_facebook.put(db, sid, 'saved', {'saved': saved, 'photos': len(photos), 'people': people, 'others': got[1].get('others') or [],
                                                          'added': got[1].get('added') or [], **kept}, stamp)
            elif step in ('add', 'undo_add'):
                if state not in ('preview', 'saved'):
                    raise OwnerError('Import again first')
                data = got[1]
                if step == 'add':
                    if data.get('added'):
                        raise OwnerError('They were added already')
                    data['added'] = [p['node_id'] for p in birthdays_facebook.add(db, data, stamp)]
                    done = {'added': len(data['added'])}
                else:
                    if not data.get('added'):
                        raise OwnerError('Nothing to undo.')
                    done = {'undone': birthdays_facebook.remove(db, data.pop('added'))}
                birthdays_facebook.put(db, sid, state, data, stamp)
            else:
                raise ValueError('step is read, save, add or undo_add')
        if step == 'read':
            self.birthdays_facebook_spawn(self.birthdays_facebook_read, sid)
            return {'state': 'reading'}
        if step in ('add', 'undo_add'):
            self.graph_later()  # their pages show already; the rest of the Graph follows in one build, in the worker
            return {'state': state, **done}
        if row['status'] not in todo_states.CLOSED:
            self.store.decide(sid, 'complete', '', 'facebook-birthdays-saved:' + sid + ':' + stamp, 'dashboard')
        if photos:  # the pictures after, in a thread of their own: one at a time with a pause
            self.birthdays_facebook_spawn(self.birthdays_facebook_photos, sid, photos, stamp)
        return {'state': 'saved', 'saved': saved, 'photos': len(photos), 'people': people[:birthdays_facebook.SHOWN]}

    def birthdays_facebook_photos(self, sid, photos, stamp):
        """Save's profile pictures (birthdays_facebook.save_photos), then how many came on the to-do, and the rest of
        the Graph in one build. A picture that didn't come is there for Import again."""
        try:
            saved = birthdays_facebook.save_photos(self.store.connect, photos, stamp)
        except Exception as error:  # noqa: BLE001 - the birthdays are saved already
            LOG.info('facebook birthdays pictures stopped error=%s', type(error).__name__)
            saved = 0
        LOG.info('facebook birthdays pictures saved=%s of=%s', saved, len(photos))
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            got = birthdays_facebook.get(db, sid)
            if got and got[0] == 'saved':
                birthdays_facebook.put(db, sid, 'saved', {**got[1], 'photos': saved}, got[2])
        if saved:
            self.graph_later()
        return saved

    def birthdays_facebook_fetch(self):
        """The page read under the shared browser lease: read()'s result, or None when the browser or its lease isn't free."""
        base = self.birthdays_facebook_base()
        if not base:
            return None
        owner = 'facebook-birthdays-' + secrets.token_hex(6)
        lease = [sys.executable, str(browser_lease_script(self.config))]
        claim = subprocess.run([*lease, 'claim', '--owner', owner, '--minutes', '8', '--wait', '1'], capture_output=True, text=True, timeout=90)
        if claim.returncode != 0:
            return None
        try:
            return birthdays_facebook.read(base, self.FACEBOOK_BIRTHDAYS)
        finally:
            try:
                subprocess.run([*lease, 'release', '--owner', owner], capture_output=True, text=True, timeout=30)
            except (OSError, subprocess.SubprocessError):
                pass  # the lease runs out by itself

    def birthdays_facebook_preview(self, result):
        """The step after the page: the preview, from the database read only (no write lock held), and bounded: past
        POST_READ_SECONDS a query stops, and so does the step (TimeoutError)."""
        deadline = time.monotonic() + POST_READ_SECONDS
        with self.store.connect() as db:
            db.set_progress_handler(lambda: time.monotonic() > deadline, 20000)
            try:
                return birthdays_facebook.preview(db, result.get('items'), timeutil.clock(None).date(), result.get('capped'),
                                                  result.get('missing'), deadline=deadline)
            except sqlite3.OperationalError:
                if time.monotonic() > deadline:
                    raise TimeoutError from None
                raise
            finally:
                db.set_progress_handler(None, 0)

    def birthdays_facebook_read(self, sid):
        """The read itself, then the preview (or why there is none) on the to-do, in one short write. What the to-do
        keeps through Import again (birthdays_facebook.carried: who Add added, for Undo) stays, whatever comes of it. A
        failure keeps a short reason (timeout, no browser, or the error's type)."""
        state, data, reason = 'failed', {}, ''
        try:
            result = self.birthdays_facebook_fetch()
            if result is None:
                reason = 'browser'
            elif result.get('error') == 'signed-out':
                state = 'signed_out'
            else:
                data = self.birthdays_facebook_preview(result)
                data['read'] = birthdays_facebook.report(result)
                state = 'preview' if data['found'] else 'failed'
                data = data if data['found'] else {'empty': True}
        except TimeoutError:
            reason = 'timeout'
        except Exception as error:  # noqa: BLE001 - whatever went wrong, the to-do says it didn't work
            reason = type(error).__name__
        if reason:
            data = {'reason': reason}
            LOG.info('facebook birthdays read failed reason=%s', reason)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            got = birthdays_facebook.get(db, sid)
            birthdays_facebook.put(db, sid, state, {**birthdays_facebook.carried(got[1] if got else {}), **data}, self.routines_stamp())
        return state

    def birthdays_facebook_fill_old(self):
        """At start: a to-do read before the friends nobody in the Graph were kept gets them, without a tap, from the same
        read as Import again, in the background. Nothing else on it changes. Until the browser and its lease are free it
        waits (the next start tries again). A read that comes back short (birthdays_facebook.fill_others) is read again
        FILL_AGAIN s later, up to FILL_READS reads, also across starts; the last one's friends stay."""
        with self.store.connect() as db:
            old = birthdays_facebook.to_fill(db)
        if old:
            self.birthdays_facebook_spawn(self.birthdays_facebook_fill, old)

    def birthdays_facebook_fill(self, sids, tries=FILL_TRIES):
        while sids:
            result = None
            for attempt in range(tries):
                try:
                    result = self.birthdays_facebook_fetch()
                except Exception as error:  # noqa: BLE001 - a broken read: it came back short
                    result = {'error': type(error).__name__}
                if result is not None or self.stop.wait(FILL_WAIT if attempt < tries - 1 else 0):
                    break
            if result is None:
                return  # the browser never came: the next start tries again
            again = []
            with self.store.connect() as db:
                for sid in sids:
                    fill = birthdays_facebook.fill_others(db, sid, result, timeutil.clock(None).date())
                    if fill is None:
                        continue
                    LOG.info('facebook birthdays fill %s found=%s others=%s capped=%s missing=%s woke=%s rounds=%s ms=%s try=%s%s',
                             'done' if fill['complete'] else 'short, kept as it is' if fill['done'] else 'short, read again later',
                             fill['found'], fill['others'], fill['capped'], len(fill['missing']), fill['woke'], fill['rounds'],
                             fill['ms'], fill['tries'], ' error=' + fill['error'] if fill['error'] else '')
                    if not fill['done']:
                        again.append(sid)
            if not again or self.stop.wait(FILL_AGAIN):
                return
            sids = again
