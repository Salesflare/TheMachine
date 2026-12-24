"""Check now in the service (machine/todos/check_now.py has the check itself): the action, the collectors' early wake, and the status
the To-dos head shows (docs/help/cards.md#check-now). A mixin of assistant.App (APP_MIXINS)."""
import logging
import threading
import time

from machine.todos import check_now
from machine.sources import imap_mail
from machine.sources import reading as sources
from machine.sources import live_arrival
LOG = logging.getLogger('personal-assistant')
# seconds an IMAP IDLE waits before it connects again: index 0 after a clean end or while reads are held, then by
# failures in a row
IMAP_IDLE_BACKOFF = (60, 30, 60, 120, 300, 900)


class CheckNowApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'check_now': 'check_now_action'}

    def check_now_action(self, name, args, owner_dashboard):
        """Check now: the To-dos page head, the phone app, or chat (assistant check); {'status': True} only looks."""
        return {'check': self.check_view()} if args.get('status') is True else self.check_start()

    def collector_rest(self, account_id, seconds):
        """Wait until the next read. True if Check now or a push woke the collector early."""
        wakes = self.__dict__.get('collector_wakes')
        if wakes is None:  # an App made without __init__ (a test's): no Check now
            self.stop.wait(seconds)
            return
        wake = wakes.setdefault(account_id, threading.Event())
        wake.clear()
        end = time.monotonic() + seconds
        until = self.__dict__.setdefault('collector_rest_until', {})  # history's Slack lane reads only with room before it
        until[account_id] = end
        self.collector_resting.add(account_id)
        try:
            if self.collector_pushed(account_id):  # after wake.clear(): a push past this check sets wake again
                return True
            while not self.stop.is_set() and (left := end - time.monotonic()) > 0:
                if wake.wait(min(left, 60)):
                    self.collector_pushed(account_id)
                    return True
        finally:
            self.collector_resting.discard(account_id)
            until.pop(account_id, None)

    def collector_pushed(self, account_id):
        """Whether a push (collector_wake) came since the collector last looked; it looks once per wait."""
        pending = self.__dict__.setdefault('collector_pending', set())
        if account_id in pending:
            pending.discard(account_id)
            return True
        return False

    def collector_wake(self, account_id):
        """A source that pushes (a phone's upload, phone_app.accept): its collector reads now instead of at its next
        round. A push while it reads is kept (collector_pending) and read right after, never lost to the next round; one
        waiting out an error reads too (wait_for_retry)."""
        self.__dict__.setdefault('collector_pending', set()).add(account_id)  # before the set: collector_rest clears it
        wakes = self.__dict__.get('collector_wakes')
        if wakes is not None:
            wakes.setdefault(account_id, threading.Event()).set()

    def live_arrival_worker(self):
        """WhatsApp, Telegram and Signal: a new message in a helper's local store wakes its collector within seconds
        (machine/sources/live_arrival.py), instead of waiting for the next round."""
        watch = live_arrival.Watch()
        while not self.stop.wait(live_arrival.LOOK_SECONDS):
            try:
                watch.look(self.config.get('accounts') or [], self.collector_wake)
                self.queued_phone_reads()
            except Exception as error:  # noqa: BLE001 - the rounds still read them
                LOG.error('live arrival error=%s', type(error).__name__)

    def wake_collectors(self, wanted):
        """Check now (check_now.run): every resting collector whose account `wanted` takes reads now. Returns their ids;
        one waiting out an error, or reading already, isn't woken."""
        woken = []
        for account in self.config.get('accounts') or []:
            if account.get('id') in self.collector_resting and wanted(account):
                self.collector_wakes[account['id']].set()
                woken.append(account['id'])
        LOG.info('check now: woke %d sources', len(woken))
        return woken

    def check_start(self):
        """Check now, from the dashboard, the phone app or chat (`assistant check`): a new check, or the one running or
        just ended (check_now.Check.start), so repeated presses never stack."""
        view = self.check_view() or {}
        if not self.check.phase() and (view.get('reviewing') or view.get('reading')):
            return {'started': False, 'check': view}  # a review or a first import runs already: it brings what a check would
        started = self.check.start(time.time())
        if started:
            threading.Thread(target=check_now.run, args=(self.check, self), name='check-now', daemon=True).start()
        return {'started': started, 'check': self.check_view()}

    def mail_check_view(self):
        """The line on To-dos after a check that saw new messages, from any source (check_now.mail_check): what it read
        and why nothing needed the owner."""
        try:
            own = [a.get('email') for a in self.config.get('accounts') or [] if a.get('email')]
            with self.store.connect() as db:
                return check_now.mail_check(db, own=own)
        except Exception as error:  # noqa: BLE001 - the dashboard shows without it
            LOG.error('mail check view error=%s', type(error).__name__)
            return None

    def imap_idler(self, account):
        """An IMAP mailbox's new mail wakes its read at once (imap_mail.idle), for as long as the account is connected.
        It logs in only while the account's reads work (no error waiting out its retry), so a refused password never
        gets logins of its own; a dropped connection is opened again after IMAP_IDLE_BACKOFF. A server without IDLE
        keeps the 5-minute reads."""
        failures = 0
        while not self.stop.is_set() and self.account_live(account):
            with self.store.connect() as db:
                held = db.execute('SELECT retry_at FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
            if not (held and held['retry_at']):
                try:
                    if imap_mail.idle(self.config, sources.credential, account, lambda: self.collector_wake(account['id']),
                                      lambda: not self.stop.is_set() and self.account_live(account)) == 'unsupported':
                        LOG.info('imap idle account=%s not offered: reads every few minutes', account['id'])
                        return
                    failures = 0
                except Exception as error:  # noqa: BLE001 - the rounds still read it
                    failures += 1
                    LOG.info('imap idle account=%s error=%s', account['id'], getattr(error, 'category', type(error).__name__))
            if self.stop.wait(IMAP_IDLE_BACKOFF[min(failures, len(IMAP_IDLE_BACKOFF) - 1)]):
                return

    def check_view(self):
        try:
            with self.store.connect() as db:
                queue = self.review_queue(db)
                return self.check.view(check_now.reviews(db, queue, (self.config.get('review_worker') or {}).get('min_signals', 40)))
        except Exception as error:  # noqa: BLE001 - the dashboard shows without it
            LOG.error('check view error=%s', type(error).__name__)
            return None
