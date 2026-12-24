"""New IMAP mail at once (imap_mail.idle, CheckNowApp.imap_idler): IDLE on a connection of its own wakes the account's
read when the server says a message came in, is sent again every IDLE_SECONDS, waits out a failed read's retry, comes
back after a drop and leaves a server without IDLE to the 5-minute reads. The fake IMAP server of test_imap.py on this
computer, with made-up mail; no other server is reached and nothing is sent."""
import json
import socket
import threading
import time
from unittest import mock

from machine.todos import check_now
from machine.sources import imap_mail
import machine.app.check_now as machine_check_now
import machine.main as machine_main
from machine.sources import reading as sources
from test_imap import Base, Handler, USER, mime, when


class IdleHandler(Handler):
    def capabilities(self):
        return super().capabilities() + (' IDLE' if self.server.idle else '')

    def do_IDLE(self, tag, rest):
        self.send('+ idling\r\n')
        self.server.idling.append(self)
        try:
            line = self.rfile.readline()
        finally:
            self.server.idling.remove(self)
        if line.strip().upper() != b'DONE':
            return 'bye'
        self.send(f'{tag} OK idle done\r\n')


class IdleBase(Base):
    def setUp(self):
        super().setUp()
        self.server.RequestHandlerClass = IdleHandler
        self.server.idle, self.server.idling = True, []
        self.woken, self.on = [], threading.Event()
        self.on.set()

    def new_mail(self, subject='Lunch'):
        inbox = self.server.folders['INBOX']
        inbox.add(mime(subject, 'Di <di@client.test>', USER, 'Lunch Friday?', f'<{subject}@client.test>', when(0)), when(0))
        for handler in list(self.server.idling):
            handler.send(f'* {len(inbox.messages)} EXISTS\r\n')

    def run_idle(self):
        def go():
            try:
                self.result = imap_mail.idle(self.config, imap_mail_credential, self.account, lambda: self.woken.append(time.monotonic()), self.on.is_set)
            except imap_mail.ImapError as error:
                self.result = error.category
        self.result = None
        thread = threading.Thread(target=go, daemon=True)
        thread.start()
        self.addCleanup(thread.join, 5)
        self.addCleanup(self.on.clear)
        return thread

    def wait(self, test, seconds=5):
        end = time.monotonic() + seconds
        while time.monotonic() < end and not test():
            time.sleep(0.02)
        return test()


class Idle(IdleBase):
    def test_new_mail_wakes_at_once_and_the_idle_is_sent_again(self):
        with mock.patch.object(imap_mail, 'IDLE_SECONDS', 0.3), mock.patch.object(imap_mail, 'IDLE_LOOK', 0.1):
            thread = self.run_idle()
            self.assertTrue(self.wait(lambda: self.server.idling))
            sent = time.monotonic()
            self.new_mail()
            self.assertTrue(self.wait(lambda: self.woken))
            self.assertLess(self.woken[0] - sent, 1)
            self.assertTrue(self.wait(lambda: sum(v == 'IDLE' for v, _ in self.server.commands) >= 3))  # sent again, same login
            self.on.clear()
            thread.join(5)
        self.assertEqual(self.result, 'stopped')
        verbs = [v for v, _ in self.server.commands]
        self.assertEqual(self.server.logins, 1)
        self.assertIn('EXAMINE', verbs)
        self.assertNotIn('SELECT', verbs)  # read-only: nothing marked read
        self.assertEqual(verbs[-1], 'LOGOUT')
        self.assert_no_password()

    def test_a_server_without_idle_keeps_the_reads(self):
        self.server.idle = False
        self.run_idle().join(5)
        self.assertEqual((self.result, self.woken), ('unsupported', []))
        self.assertNotIn('IDLE', [v for v, _ in self.server.commands])


def imap_mail_credential(config, name):
    from machine.sources import reading as sources  # noqa: PLC0415
    return sources.credential(config, name)


class Idler(IdleBase):
    """The service's side: the real collector and the real idler, with the read the dashboard makes (sync_gmail)."""

    def setUp(self):
        super().setUp()
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.stop = self.store, self.config, threading.Event()
        self.app.check, self.app.collector_wakes, self.app.collector_reads, self.app.collector_resting = check_now.Check(), {}, {}, set()
        self.addCleanup(self.app.stop.set)

    def arrived(self, subject):
        with self.store.connect() as db:
            return any(json.loads(r[0]).get('subject') == subject or subject in (r[1] or '')
                       for r in db.execute("SELECT metadata,title FROM events WHERE kind='gmail.message'"))

    def test_new_mail_is_an_event_within_a_second(self):
        self.account['poll_seconds'] = 300
        with mock.patch.object(machine_main.App, 'resume_wait', return_value=0):
            threading.Thread(target=self.app.collector, args=(self.account,), daemon=True).start()
            self.assertTrue(self.wait(lambda: 'acme-imap' in self.app.collector_resting and self.server.idling, 20))
            sent = time.monotonic()
            self.new_mail('Quarterly numbers')
            self.assertTrue(self.wait(lambda: self.arrived('Quarterly numbers'), 15))
            delay = time.monotonic() - sent
        self.assertLess(delay, 5)
        print(f'\nimap idle: new mail was an event {delay:.2f} s after the server had it')

    def test_it_waits_while_reads_fail_and_comes_back_after_a_drop(self):
        self.store.failed('acme-imap', sources.SourceError('imap_auth_failed', 401, retry_after=3600))
        with mock.patch.object(machine_check_now, 'IMAP_IDLE_BACKOFF', (0.05, 0.05)), mock.patch.object(imap_mail, 'IDLE_LOOK', 0.1):
            thread = threading.Thread(target=self.app.imap_idler, args=(self.account,), daemon=True)
            thread.start()
            time.sleep(0.5)
            self.assertEqual(self.server.logins, 0)  # a refused password gets no logins of its own
            with self.store.connect() as db:
                db.execute("UPDATE checkpoints SET retry_at=NULL WHERE account_id='acme-imap'")
            self.assertTrue(self.wait(lambda: self.server.idling))
            self.server.idling[0].request.shutdown(socket.SHUT_RDWR)  # the server drops it
            self.assertTrue(self.wait(lambda: self.server.logins == 2 and self.server.idling))
            self.new_mail()
            self.assertTrue(self.wait(lambda: 'acme-imap' in self.app.__dict__.get('collector_pending', set())))
            self.config['accounts'].remove(self.account)  # disconnected: it ends
            thread.join(5)
        self.assertFalse(thread.is_alive())
