"""Where a slow request stood (machine/request_waits.py): the kind of wait and our own function, never what it was given."""
import http.client
import re
import socket
import threading
import time
import unittest
from unittest.mock import patch

import assistant as a
import test_slow_requests
from machine import request_waits, timing
from seams import patch_everywhere

HEAD = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@example.com'}


class RequestWaits(unittest.TestCase):
    # by the module: its class under a name here would run all its tests again
    setUp, serve, slow_line = (getattr(test_slow_requests.SlowRequests, name) for name in ('setUp', 'serve', 'slow_line'))

    def line(self, find, query='secretclient'):
        port = self.serve()
        with patch.multiple(request_waits, AFTER=0.1, EVERY=0.05), patch_everywhere(a, 'SLOW_REQUEST_SECONDS', 0.3), \
                patch.object(a.App, 'graph_find', find), self.assertLogs(a.LOG, 'WARNING') as logged:
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=20)
            conn.request('GET', '/api/graph?q=' + query, headers=HEAD)
            conn.getresponse().read(); conn.close()
            found = self.slow_line(logged, 'slow request method=GET path=/api/graph')
        self.assertNotIn(query, found)
        return found

    def test_a_lock_the_network_and_computing_each_say_so(self):
        def lock(*_, **__):
            threading.Event().wait(1.5)

        def network(*_, **__):
            one, other = socket.socketpair()
            with one, other:
                one.settimeout(1.5)
                with one.makefile('rb') as file:
                    try:
                        file.read(1)
                    except TimeoutError:
                        pass

        def code(*_, **__):
            end = time.monotonic() + 1.5
            while time.monotonic() < end:
                pass
        for find, kind in ((lock, 'lock'), (network, 'network'), (code, 'code')):
            with self.subTest(kind):
                self.assertRegex(self.line(find), rf' stood={kind}@test_request_waits\.{kind}:\d+\.\ds')

    def test_a_quick_request_costs_no_look_and_the_next_one_on_a_thread_starts_anew(self):
        request_waits.begin()
        self.assertEqual(request_waits.end(), '')
        self.assertNotIn(threading.get_ident(), request_waits._running)
        self.assertEqual(request_waits.end(), '')

    def test_it_sleeps_while_nobody_asks_and_wakes_for_the_next(self):
        with patch.multiple(request_waits, AFTER=0.05, EVERY=0.05, REST=0):
            request_waits.begin(); request_waits.end()
            until = time.monotonic() + 10
            while not request_waits._idle[0] and time.monotonic() < until:
                time.sleep(.05)
            self.assertTrue(request_waits._idle[0])
            request_waits.begin()
            threading.Event().wait(2.5)
            self.assertRegex(request_waits.end(), r'^ stood=lock@test_request_waits\.test_it_sleeps')


if __name__ == '__main__':
    unittest.main()
