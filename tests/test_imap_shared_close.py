"""A kept IMAP connection is closed by one thread at a time, never while another one is in it."""
import threading
import unittest
from unittest.mock import patch

from machine.sources import imap_mail

ACCOUNT = {'id': 'mail', 'imap_host': 'imap.example.test', 'username': 'a@example.test', 'credential': 'mail'}


class Conn:
    def __init__(self):
        self.closes, self.after_close = 0, 0

    def use(self):
        if self.closes:
            self.after_close += 1

    def noop(self):
        self.use()
        return 'OK', []

    def logout(self):
        self.closes += 1


class SharedCloseTest(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(imap_mail._sessions, clear=True))
        self.conns = []
        self.enterContext(patch.object(imap_mail, 'open_connection', side_effect=lambda *_: self.conns.append(Conn()) or self.conns[-1]))

    def use(self):
        return imap_mail._Use({}, lambda *_: 'fixture', ACCOUNT)

    def test_a_thread_waiting_for_a_connection_that_timed_out_opens_its_own(self):
        waiting, got = threading.Event(), []

        def second():
            waiting.set()
            with self.use() as session:
                session.conn.use()
                got.append(session.conn)

        thread = threading.Thread(target=second)
        with self.assertRaises(TimeoutError), self.use() as session:
            first = session.conn
            real = session.lock

            class Lock:  # the second thread gets the lock the moment the first one lets go
                def acquire(self, blocking=True):
                    return real.acquire(blocking)

                def release(self):
                    real.release()
                    if threading.current_thread() is not thread:
                        thread.join(0.3)
            thread.start()
            waiting.wait(5)
            thread.join(0.1)
            session.lock = Lock()
            raise TimeoutError
        thread.join(5)
        self.assertFalse(thread.is_alive())
        self.assertEqual([c is first for c in got], [False])
        self.assertEqual((first.closes, first.after_close), (1, 0))

    def test_forgetting_an_account_leaves_the_close_to_the_thread_in_it(self):
        with self.use() as session:
            thread = threading.Thread(target=imap_mail.forget, args=(ACCOUNT,))
            thread.start()
            thread.join(5)
            self.assertFalse(thread.is_alive())
            self.assertEqual(session.conn.closes, 0)
        self.assertEqual(session.conn.closes, 1)
        with self.use() as after:
            self.assertIsNot(after.conn, session.conn)

    def test_a_good_connection_is_kept(self):
        with self.use() as one:
            pass
        with self.use() as two:
            self.assertIs(one, two)
        self.assertEqual(one.conn.closes, 0)


if __name__ == '__main__':
    unittest.main()
