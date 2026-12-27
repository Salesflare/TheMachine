"""An answer kept for what a to-do's start says (machine/kept_answer.py): nobody waits for the program that gives it, but
what lets a write through never takes an old one."""
import subprocess
import threading
import time
import unittest
from unittest.mock import patch

from machine.sending import github_route
from machine.kept_answer import Kept

GITHUB = {'id': 'gh', 'service': 'github', 'login': 'sam-example'}


class KeptAnswer(unittest.TestCase):
    def setUp(self):
        self.now, self.asked = 0.0, []
        self.kept = Kept('test', 60, 3600, clock=lambda: self.now)

    def settled(self):
        end = time.monotonic() + 10
        while self.kept.finding and time.monotonic() < end:
            time.sleep(0.01)
        self.assertFalse(self.kept.finding)

    def ask(self, answer, **more):
        return self.kept.get('k', lambda: self.asked.append(answer) or answer, **more)

    def test_now_never_waits_for_the_first_answer_either(self):
        go = threading.Event()
        self.addCleanup(go.set)
        self.assertEqual(self.kept.now('k', lambda: go.wait(10) and 1, 'none yet'), 'none yet')
        self.assertEqual(self.kept.now('k', lambda: self.asked.append(2), 'none yet'), 'none yet')
        go.set()
        self.settled()
        self.assertEqual((self.kept.now('k', lambda: 3), self.asked), (1, []))
        self.now = 3601  # past old: not said any more, found again
        self.assertEqual(self.kept.now('k', lambda: 4, 'none yet'), 'none yet')
        self.settled()
        self.assertEqual(self.kept.now('k', lambda: 5), 4)

    def test_an_older_answer_is_given_at_once_and_found_again_beside_it(self):
        self.assertEqual((self.ask(1), self.ask(2), self.asked), (1, 1, [1]))
        self.now = 61
        go = threading.Event()
        self.addCleanup(go.set)
        self.assertEqual(self.kept.get('k', lambda: go.wait(10) and 3), 1)  # never waits for the new one
        self.assertEqual(self.ask(4), 1)
        self.assertEqual(self.asked, [1], 'one looks at a time')
        go.set()
        self.settled()
        self.assertEqual(self.ask(5), 3)

    def test_one_program_answers_all_who_ask_meanwhile(self):
        go, under_way, got = threading.Event(), threading.Event(), []
        self.addCleanup(go.set)

        def slow():
            under_way.set()
            go.wait(10)
            return self.asked.append(1) or 1
        both = [threading.Thread(target=lambda find=find: got.append(self.kept.get('k', find))) for find in (slow, lambda: self.asked.append(2) or 2)]
        both[0].start()
        self.assertTrue(under_way.wait(10))
        both[1].start()
        self.assertEqual(self.ask(3, fresh=True), 3)  # what acts on it never takes the answer to an earlier ask
        go.set()
        for one in both:
            one.join(10)
        self.assertEqual((got, self.asked), ([1, 1], [3, 1]))
        self.assertFalse(self.kept.finding)

    def test_the_one_who_waited_asks_itself_when_the_first_failed(self):
        under_way, go, got = threading.Event(), threading.Event(), []
        self.addCleanup(go.set)

        def fails():
            under_way.set()
            go.wait(10)
            raise OSError('no')

        def first():
            with self.assertRaises(OSError):
                self.kept.get('k', fails)
        one, two = threading.Thread(target=first), threading.Thread(target=lambda: got.append(self.ask(2)))
        one.start()
        self.assertTrue(under_way.wait(10))
        two.start()
        go.set()
        one.join(10)
        two.join(10)
        self.assertEqual(got, [2])
        self.assertFalse(self.kept.finding)

    def test_past_its_time_or_for_what_acts_on_it_it_is_found_first(self):
        self.ask(1)
        self.now = 61
        self.assertEqual(self.ask(2, fresh=True), 2)
        self.now = 61 + 3601
        self.assertEqual(self.ask(3), 3)

    def test_one_that_fails_keeps_the_answer_from_before(self):
        self.ask(1)
        self.now = 61

        def fails():
            raise OSError('no')
        with self.assertLogs(level='WARNING'):
            self.assertEqual(self.kept.get('k', fails), 1)
            self.settled()
        self.assertEqual(self.kept.get('k', fails), 1)
        self.settled()

    def test_another_set_of_accounts_never_gets_this_ones(self):
        self.ask(1)
        self.assertEqual(self.kept.get('other', lambda: 2), 2)


class GithubWay(unittest.TestCase):
    def test_a_start_is_told_what_was_seen_and_a_confirmed_step_looks_itself(self):
        github_route._cache.clear()
        self.addCleanup(github_route._cache.clear)
        config, at, codes = {'accounts': [GITHUB], 'openclaw_config': '/nonexistent'}, [0.0], [0, 1, 1]
        gh = lambda args, **kw: subprocess.CompletedProcess(args, codes.pop(0), '', '')
        with patch.object(github_route.shutil, 'which', return_value='/usr/bin/gh'):
            look = lambda **more: github_route.access(config, run=gh, clock=lambda: at[0], **more)['gh']
            self.assertEqual(look(), 'sam-example')
            at[0] = 601.0  # signed out since
            self.assertEqual(look(told=True), 'sam-example')
            end = time.monotonic() + 10
            while github_route._cache.finding and time.monotonic() < end:
                time.sleep(0.01)
            github_route._cache.found = {k: (0.0, v) for k, (_, v) in github_route._cache.found.items()}
            self.assertIsNone(look())


if __name__ == '__main__':
    unittest.main()
