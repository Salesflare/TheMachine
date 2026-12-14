"""A bug the owner reported, fixed: a paired self-hosted Machine says which release it runs and its language, and shows
the control plane's lines (fleet.Fleet.fixed, the bug_fixed action, the dashboard's #fixed-notice). No network: the
Network relay is a stand-in."""
import sys
import unittest
from pathlib import Path
import machine.actions as machine_actions
import machine.main as machine_main

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import fleet  # noqa: E402
import dashboard_parts
from machine import actions  # noqa: E402


class Relay:
    def __init__(self, answer):
        self.answer, self.calls = answer, []

    def call(self, method, path, body=None, timeout=40):
        self.calls.append((method, path, body))
        if isinstance(self.answer, Exception):
            raise self.answer
        return self.answer


def paired(answer):
    f = object.__new__(fleet.Fleet)
    f.relay, f.last = Relay(answer), {}
    f.release, f.language = (lambda: 'release-20261028-1442'), (lambda: 'nl')
    return f


class Fixed(unittest.TestCase):
    def test_it_says_its_release_and_language_and_keeps_only_clean_lines(self):
        f = paired({'fixed': [{'id': 's_045cc20be4f1c3e6', 'text': 'Fixed: the Projects tab opens. Thanks for reporting it.',
                               'at': '2026-10-28T15:00:00+00:00', 'extra': 'x'},
                              {'id': 7, 'text': 'not a report'}, 'junk'] + [{'id': f's_{i}', 'text': 'x' * 900} for i in range(9)]})
        got = f.fixed()
        method, path, _ = f.relay.calls[0]
        self.assertEqual((method, path), ('GET', '/fixed?release=release-20261028-1442&lang=nl'))
        self.assertEqual(got[0], {'id': 's_045cc20be4f1c3e6', 'text': 'Fixed: the Projects tab opens. Thanks for reporting it.',
                                  'at': '2026-10-28T15:00:00+00:00'})
        self.assertEqual(len(got), 3)  # the first 5 looked at, the odd ones dropped
        self.assertTrue(all(len(item['text']) <= 300 for item in got))
        self.assertEqual(f.fixed_now, got)  # what the dashboard's state shows, without a call of its own

    def test_it_says_whether_its_nightly_update_is_on(self):
        for on, said in ((True, 'on'), (False, 'off')):
            f = paired({'fixed': []})
            f.auto_update = lambda on=on: on
            f.fixed()
            self.assertEqual(f.relay.calls[0][1], f'/fixed?release=release-20261028-1442&lang=nl&auto_update={said}')

    def test_it_says_its_platform_and_nothing_more(self):
        from unittest.mock import patch
        from machine import update_watch
        f = paired({'fixed': []})
        f.platform = lambda: 'mac'
        f.fixed()
        self.assertTrue(f.relay.calls[0][1].endswith('&os=mac'))
        with patch('sys.platform', 'darwin'):
            self.assertEqual(update_watch.platform(), 'mac')
        with patch('sys.platform', 'linux'), patch.object(update_watch.Path, 'read_text', return_value='6.6.87.2-microsoft-standard-WSL2'):
            self.assertEqual(update_watch.platform(), 'windows-wsl')
        with patch('sys.platform', 'linux'), patch.object(update_watch.Path, 'read_text', return_value='7.2.5-arch1'):
            self.assertEqual(update_watch.platform(), 'linux')

    def test_seen_closes_one(self):
        f = paired({'fixed': []})
        f.fixed_now = [{'id': 's_045cc20be4f1c3e6', 'text': 'Fixed: x.', 'at': ''}]
        self.assertEqual(f.fixed('s_045cc20be4f1c3e6'), [])
        self.assertEqual(f.fixed_now, [])
        self.assertEqual(f.relay.calls, [('POST', '/fixed', {'seen': 's_045cc20be4f1c3e6'})])

    def test_works_now_and_still_not_right_answer_and_close_it(self):
        f = paired({'fixed': [{'id': 's_c09e28545b5e9226', 'text': 'Fixed: y.', 'at': ''}], 'follow_up': 's_00000000000000aa'})
        f.fixed_now = [{'id': 's_045cc20be4f1c3e6', 'text': 'Fixed: x.', 'at': ''}, {'id': 's_c09e28545b5e9226', 'text': 'Fixed: y.', 'at': ''}]
        works = {'answer': 'works', 'report': 's_045cc20be4f1c3e6', 'text': '', 'screenshot': None}
        self.assertEqual([i['id'] for i in f.fixed(answer=works)], ['s_c09e28545b5e9226'])
        off = {'answer': 'not_right', 'report': 's_c09e28545b5e9226', 'text': 'still empty after adding one', 'screenshot': 'data:image/png;base64,AAAA'}
        f.relay.answer = {'fixed': []}
        self.assertEqual(f.fixed(answer=off), [])
        self.assertEqual(f.relay.calls, [('POST', '/fixed', works), ('POST', '/fixed', off)])

    def test_the_action_checks_the_answer_and_says_a_refusal(self):
        app = object.__new__(machine_main.App)
        app.fleet = paired(ValueError('You sent a few reports just now; we have them. Write to support by email if there is more.'))
        app.fleet.fixed_now = [{'id': 's_045cc20be4f1c3e6', 'text': 'Fixed: x.', 'at': ''}]
        with self.assertRaises(ValueError):
            app.support_action('bug_fixed', {'answer': 'maybe', 'report': 's_045cc20be4f1c3e6'})
        with self.assertRaises(ValueError):
            app.support_action('bug_fixed', {'answer': 'not_right', 'report': 's_045cc20be4f1c3e6', 'screenshot': 'javascript:alert(1)'})
        with self.assertRaisesRegex(ValueError, 'a few reports'):
            app.support_action('bug_fixed', {'answer': 'not_right', 'report': 's_045cc20be4f1c3e6', 'text': 'still off'})
        self.assertEqual(len(app.fleet.relay.calls), 1)  # only the good one was asked
        self.assertIn('bug_fixed', actions.UPLOAD_ACTIONS)  # its screenshot fits

    def test_the_round_asks_once_an_hour_and_never_fails(self):
        f = paired(fleet.Unavailable('down'))
        f.fixed_round()
        f.fixed_round()
        self.assertEqual(len(f.relay.calls), 1)
        f.last['fixed'] -= fleet.Fleet.FIXED_EVERY + 1
        f.fixed_round()
        self.assertEqual(len(f.relay.calls), 2)

    def test_the_dashboard_can_ask(self):
        self.assertIn('bug_fixed', machine_actions.SUPPORT_ACTIONS)
        page = dashboard_parts.assemble(ROOT)
        self.assertIn('<div id="fixed-notice" role="status" hidden></div>', page)
        self.assertIn("action:'bug_fixed'", page)
        self.assertIn('state.fixed', page)  # self-hosted: from the state, no call of its own on each render
        self.assertIn("'fixed': list(getattr(getattr(app, 'fleet', None), 'fixed_now', None) or ())", (ROOT / 'machine/web/handler.py').read_text())
        self.assertIn("'/_machine/fixed'", page)
        for hook in ('data-fixed-works', 'data-fixed-off', 'data-fixed-form', "answer:'works'", "answer:'not_right'"):
            self.assertIn(hook, page)  # the question: Works now, Still not right with its box; × still closes without an answer


if __name__ == '__main__':
    unittest.main()
