"""How far The Machine's own ChatGPT sign-in is with taking over from OpenClaw, and when the dashboard's card about it comes
back after Later (machine/app/chatgpt_own.py)."""
import datetime as dt
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import assistant
import timeutil
from machine.app import ai_signin, chatgpt_own, status
from machine.credentials import own_chatgpt as own

HOSTED = {'manage_url': 'https://box.example/setup'}
READY = {'signed_in': True, 'plan': True, 'answered': True, 'background': True}


class Move(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = chatgpt_own.ChatGPTOwnApp()
        self.app.config, self.app.store = {}, assistant.Store(Path(temp.name) / 'a.sqlite')
        self.at, self.lapse = dt.datetime(2026, 12, 1, 9, tzinfo=dt.timezone.utc), None
        for patch in (mock.patch.object(timeutil, 'clock', lambda: self.at),
                      mock.patch.object(chatgpt_own.ai_signin, 'oauth_lapse', lambda *_: ('chatgpt', self.lapse))):
            patch.start()
            self.addCleanup(patch.stop)

    def move(self, config, **view):
        self.app.config = config
        return self.app.chatgpt_own_move(view)

    def away(self, move='sign_in', press=False, **view):
        return self.app.chatgpt_own_later(view, move, note=press)

    def test_the_steps(self):
        moves = {**HOSTED, chatgpt_own.MOVES: True}
        self.assertEqual([self.move(moves, **{**READY, **change}) for change in ({'signed_in': False}, {'plan': False}, {'answered': False}, {'background': False}, {})],
                         ['sign_in', 'sign_in', 'answer', 'background', 'switching'])
        self.assertEqual(self.move({}, signed_in=False), 'sign_in')
        self.assertIsNone(self.move({}, **READY))  # the owner's own computer: nobody switches it for them
        self.assertIsNone(self.move(HOSTED, signed_in=False))  # nor here, so the card promises nothing
        self.assertIsNone(self.move({**moves, 'openclaw_off': True}, **READY))
        self.assertEqual(self.move({**moves, 'openclaw_off': 'lean'}, signed_in=False), 'sign_in')

    def test_both_sign_ins_ended(self):
        """Nothing answers: Needs you says so, with the sign-in in Settings. Included AI standing in: the card says that."""
        moves = {**HOSTED, chatgpt_own.MOVES: True}
        self.app.config = moves
        ended = {'model': 'openai/gpt-6', 'ok': False, 'at': '2026-12-01T09:00:00+00:00', 'error': 'x'}
        with mock.patch.object(chatgpt_own, 'openclaw_model', lambda _: 'openai/gpt-6'), mock.patch.object(chatgpt_own.model_check, 'last', lambda _: ended):
            for said, dead in (('chatgpt', True), (None, False)):
                with mock.patch.object(chatgpt_own.model_check, 'oauth_signed_out', lambda *_, said=said: said):
                    self.assertIs(self.app.chatgpt_own_dead(), dead)
        with mock.patch.object(own, 'can_sign_in', lambda _: True):
            self.assertEqual(status.oauth_signin_item('chatgpt', 'https://box.example/setup', moves)['url'], '#settings/model')
            self.assertIn('/setup', status.oauth_signin_item('chatgpt', 'https://box.example/setup', HOSTED)['url'])  # not offered there
        self.app.config = {**moves, own.STANDS_IN: True}
        self.assertEqual(self.app.chatgpt_own_move({'signed_in': False}), 'sign_in')
        self.assertTrue(self.away(press=True))
        self.app.config = moves
        self.assertTrue(self.away())

    def test_the_other_sign_in_is_asked_at_once(self):
        view = {'offered': True, 'ended': True, 'signed_in': False, 'signed_in_at': 7}
        with mock.patch.object(own, 'keep_alive', lambda _: None), mock.patch.object(own, 'status', lambda _: view), \
                mock.patch.object(chatgpt_own.model_check, 'ask_recheck') as asked:
            self.app.chatgpt_own_step()
            self.app.chatgpt_own_step()
        self.assertEqual(asked.call_count, 1)

    def test_settings_names_the_command_only_where_nothing_needs_openclaw(self):
        with mock.patch.object(chatgpt_own.chatgpt_plan, 'ready', lambda _: True), mock.patch.object(chatgpt_own.openclaw_switch, 'needs') as needs:
            needs.return_value = []
            self.assertTrue(self.app.openclaw_spare())
            needs.return_value = ['A chat of yours.']
            self.assertFalse(self.app.openclaw_spare())
            needs.side_effect = OSError
            self.assertFalse(self.app.openclaw_spare())
            needs.side_effect, needs.return_value, self.app.config = None, [], HOSTED
            self.assertFalse(self.app.openclaw_spare())

    def test_nothing_is_said_while_included_ai_may_take_over(self):
        now, key = dt.datetime(2026, 12, 1, 9, 20, tzinfo=dt.timezone.utc), '2026-12-01T09:00:00+00:00'
        soon = lambda config, at=now, key=key: ai_signin.soon_solved(config, 'chatgpt', key, at)  # noqa: E731
        moves = {**HOSTED, chatgpt_own.MOVES: True}
        self.assertTrue(soon(moves))
        self.assertFalse(soon(moves, now + dt.timedelta(minutes=10)))
        self.assertFalse(soon(HOSTED))
        self.assertFalse(soon(moves, key='unchecked'))

    def test_later_comes_back_after_a_week_three_times(self):
        self.assertFalse(self.away())
        for _ in range(3):
            self.assertTrue(self.away(press=True))
            self.at += dt.timedelta(days=6)
            self.assertTrue(self.away())
            self.at += dt.timedelta(days=1)
            self.assertFalse(self.away())
        self.away(press=True)
        self.at += dt.timedelta(days=90)
        self.assertTrue(self.away())
        self.lapse = 'ended-1'  # the sign-in it works with stopped: asked again, until Later
        self.assertFalse(self.away())
        self.assertTrue(self.away(press=True))
        self.lapse = None
        self.assertTrue(self.away())
        self.assertFalse(self.away(ended=True, signed_in_at=5))

    def test_a_second_press_on_another_page_counts_once(self):
        self.away(press=True)
        self.away(press=True)
        with self.app.store.connect() as db:
            self.assertIn('"times": 1', db.execute("SELECT detail FROM milestones WHERE name='chatgpt_own_later'").fetchone()[0])

    def test_done_is_said_once_on_the_day_of_the_switch(self):
        moves = {**HOSTED, chatgpt_own.MOVES: True}
        self.app.config = {**moves, 'openclaw_off': True}
        said = self.app.chatgpt_own_switched
        self.assertFalse(said(READY))  # it never switched here
        self.app.config = moves
        self.assertFalse(said(READY))
        self.app.config = {**moves, 'openclaw_off': 'lean'}
        self.assertFalse(said(READY))
        self.app.config = {**moves, 'openclaw_off': True}
        self.assertTrue(said(READY))
        self.assertTrue(said(READY))  # until a page showed it
        self.at += dt.timedelta(days=1)
        self.assertFalse(said(READY))
        self.at -= dt.timedelta(days=1)
        said(READY, told=True)
        self.assertFalse(said(READY))

    def test_offered_everywhere_unless_switched_off(self):
        self.assertTrue(own.offered({}) and own.offered(HOSTED))
        self.assertFalse(own.offered({own.FLAG: False}) or own.offered({**HOSTED, own.HOSTED: False}))
        self.assertTrue(own.offered({own.HOSTED: False}))


if __name__ == '__main__':
    unittest.main()
