"""How far The Machine's own ChatGPT sign-in is with taking over from OpenClaw, and when the dashboard's card about it comes
back after Later (machine/app/chatgpt_own.py)."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import assistant
import timeutil
from machine.app import ai_signin, chatgpt_own, status
from machine.credentials import own_chatgpt as own
from machine.engine import own_move

HOSTED = {'manage_url': 'https://box.example/setup'}
READY = {'signed_in': True, 'plan': True, 'answered': True, 'background': True}


class Move(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = chatgpt_own.ChatGPTOwnApp()
        self.app.config, self.app.store = {}, assistant.Store(Path(temp.name) / 'a.sqlite')
        self.at, self.lapse = dt.datetime(2026, 12, 1, 9, tzinfo=dt.timezone.utc), None
        self.app.config_path, self.finished, self.left, self.family = '/nowhere/config.json', False, {}, False
        for patch in (mock.patch.object(chatgpt_own.openclaw_switch, 'finished_off', lambda _: self.finished),
                      mock.patch.object(chatgpt_own.openclaw_switch, 'unanswered', lambda _: self.left),
                      mock.patch.object(chatgpt_own.openclaw_switch, 'family_asks', lambda _: self.family),
                      mock.patch.object(timeutil, 'clock', lambda: self.at),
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

    def test_a_free_plan_is_never_asked(self):
        self.app.config = moves = {**HOSTED, chatgpt_own.MOVES: True}
        self.app.shown_model_status = lambda: self.app.model_status
        view = {'offered': True, 'signed_in': False, 'plan': False, 'background': False, 'ended': False}
        with mock.patch.object(own, 'status', lambda _: view), mock.patch.object(own, 'can_sign_in', lambda _: True), mock.patch.object(chatgpt_own.chatgpt_plan, 'takes', lambda *_: True):
            for status, move in (({'chatgpt': True, 'plan': 'free'}, None), ({'chatgpt': True, 'plan': 'plus'}, 'sign_in'), ({'chatgpt': True, 'plan': None}, 'sign_in'),
                                 ({'chatgpt': False, 'plan': 'free'}, 'sign_in'), (None, 'sign_in')):
                self.app.model_status = status
                self.assertEqual(((self.app.chatgpt_own_view() or {}).get('move'), self.move(moves, **view)), (move, move), status)

    def test_on_included_ai_it_is_asked_as_the_backup(self):
        """Only where the hosting service says so and OpenClaw has their ChatGPT sign-in; once signed in nothing is switched."""
        folder = Path(self.app.store.path).parent
        def config(main='included/gpt-6-luna', mode='oauth', **more):
            path = folder / 'openclaw.json'
            path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': main}}}, 'auth': {'profiles': {'openai:a': {'provider': 'openai', 'mode': mode}} if mode else {}}}))
            return {**HOSTED, chatgpt_own.MOVES: True, 'openclaw_config': str(path), **more}
        out = {'offered': True, 'signed_in': False, 'plan': False, 'background': False, 'ended': False}
        def shown(settings, view=out):
            self.app.config = settings
            with mock.patch.object(own, 'status', lambda _: {'offered': True, **view}):
                found = self.app.chatgpt_own_view()
            return found and (found['move'], found['backup'])
        with mock.patch.object(own, 'can_sign_in', lambda _: True):
            self.assertEqual(shown(config()), ('sign_in', True))
            self.assertIsNone(shown(config(mode=None)))       # no ChatGPT there: nothing to be a backup
            self.assertIsNone(shown(config(mode='api_key')))
            self.assertIsNone(shown({**config(), chatgpt_own.MOVES: False}))
            self.assertIsNone(shown({**config(), 'chatgpt_own_hosted': False}))
            self.assertEqual(shown(config(main='openai/gpt-6.2-sol')), ('sign_in', False))  # it took over, or was chosen
            self.family = True
            for change, move in (({}, None), ({'background': False}, None), ({'answered': False}, 'answer')):
                self.assertEqual(shown(config(), {**READY, **change}), (move, True))
            self.assertEqual(shown({**config(mode=None), 'openclaw_off': True}, READY), (None, True))
        self.app.config = config()
        self.assertEqual(self.act(out, background=True), (True, chatgpt_own.BACKUP))

    def test_turned_down_puts_the_card_away_for_good(self):
        self.app.config = {**HOSTED, chatgpt_own.MOVES: True}
        view = {'offered': True, 'signed_in': False, 'plan': False, 'background': False, 'ended': False}
        self.app._chatgpt_attempt = attempt = mock.Mock(wait=lambda: 'turned_down', step='code', code='invalid_grant')
        with mock.patch.object(own, 'status', lambda _: view):
            self.app.chatgpt_own_wait(attempt)
        self.at += dt.timedelta(days=60)
        self.assertEqual((self.app._chatgpt_ended, self.away()), ('turned_down', True))
        self.lapse = 'gone'
        self.assertFalse(self.away())  # nothing answers now: said again

    def test_without_openclaw_it_asks_only_while_included_ai_stands_in(self):
        never = {**HOSTED, chatgpt_own.MOVES: True, 'openclaw_off': 'never'}
        self.assertIsNone(self.move(never, signed_in=False))
        self.assertEqual([self.move({**never, own.STANDS_IN: True}, **view) for view in ({'signed_in': False}, READY)], ['sign_in', 'switching'])

    def test_without_openclaw_a_sign_in_that_ended_goes_on_in_the_app(self):
        # the notice opens the dashboard's sheet, which takes this one for ChatGPT there: `dead` says so (shell-ai-signin.js)
        config = self.app.config = {**HOSTED, 'openclaw_off': 'never'}
        checked = {'model': 'openai/gpt-6.2-sol', 'ok': False, 'error': 'Sign in to ChatGPT again.'}
        view = {'offered': True, 'signed_in': False, 'plan': False, 'background': True, 'ended': True, 'signed_in_at': 7}
        with mock.patch.object(own, 'status', lambda _: view), mock.patch.object(own, 'can_sign_in', lambda _: True), mock.patch.object(chatgpt_own.chatgpt_plan, 'takes', lambda *_: True), \
                mock.patch.object(chatgpt_own, 'openclaw_model', lambda _: checked['model']), mock.patch.object(chatgpt_own.model_check, 'last', lambda _: checked):
            shown = self.app.chatgpt_own_view()
        self.assertEqual((shown['dead'], shown['waiting'], shown['move']), (True, False, None))
        self.assertEqual(status.oauth_signin_item('chatgpt', HOSTED['manage_url'], config)['sheet'], 'chatgpt')
        self.assertEqual(self.act({'ended': True, 'background': True}), (True, chatgpt_own.KEPT))  # its one press starts it here

    def test_a_model_or_family_that_keeps_it_as_it_is(self):
        moves = {**HOSTED, chatgpt_own.MOVES: True}
        for left, family, step in (({'openai/a': None}, False, 'answer'), ({'openai/a': None, 'openai/b': False}, False, 'model'), ({}, True, 'family'), ({}, False, 'switching')):
            self.left, self.family = left, family
            self.assertEqual(self.move(moves, **READY), step)

    def act(self, view, **args):
        """What a sign-in was started with: (background, words)."""
        view = {'offered': True, 'signed_in': False, 'plan': True, 'background': False, 'ended': False, 'signed_in_at': 7, **view}
        with mock.patch.object(own, 'status', lambda _: view), mock.patch.object(own, 'Attempt') as attempt, mock.patch.object(own, 'can_sign_in', lambda _: True), \
                mock.patch.object(self.app, 'chatgpt_own_wait'):
            attempt.return_value.url = 'https://auth.openai.com/x'
            self.app.chatgpt_own_action('chatgpt_own', {'do': 'sign_in', **args}, owner_dashboard=True)
        return attempt.call_args.args[1:3]

    def test_signed_in_again_the_earlier_yes_goes_on(self):
        for config in ({'openclaw_off': True}, {'openclaw': 'never'}, {}):
            self.app.config = config
            self.assertEqual(self.act({'ended': True, 'background': True}), (True, chatgpt_own.KEPT))
            self.assertEqual(self.act({'ended': True}, background=True), (False, chatgpt_own.KEPT))
            self.assertEqual(self.act({'ended': True, 'background': True}, another=True)[0], False)  # another account says yes itself
        self.app.config = {'openclaw_off': True}
        self.assertEqual(self.act({})[0], False)

    def test_a_late_answer_still_makes_it_the_ai_of_a_new_machine(self):
        view = {'signed_in': True, 'plan': True, 'answered': False, 'background': True}
        for never, model, answered, chosen in ((True, None, True, 1), (True, 'included/x', True, 0), (True, None, False, 0), (False, None, True, 0)):
            with self.subTest(never=never, model=model, answered=answered), mock.patch.object(own, 'status', lambda _: view), \
                    mock.patch.object(chatgpt_own.openclaw_off, 'can_choose', lambda _, never=never: never), mock.patch.object(chatgpt_own, 'openclaw_model', lambda _, model=model: model), \
                    mock.patch.object(own, 'try_again', lambda *_, answered=answered: answered), mock.patch.object(chatgpt_own.openclaw_switch, 'on_plan', lambda _: {}), \
                    mock.patch.object(own_move, 'choose') as choose, mock.patch.object(chatgpt_own.threading, 'Thread', lambda target, **_: mock.Mock(start=target)):
                self.app.chatgpt_own_test()
                self.assertEqual(choose.call_count, chosen)

    def test_without_openclaw_a_first_sign_in_makes_it_the_ai(self):
        """Never had it or off since, on Included AI or with no AI yet: offered, with one yes to all of it. Nowhere else."""
        out, folder = {'offered': True, 'signed_in': False, 'plan': False, 'background': False, 'ended': False}, Path(self.app.store.path).parent
        off = {**HOSTED, 'openclaw_off': True, 'openclaw_want': 'off'}
        for name, main in (('new', None), ('included', 'included/gpt-6-luna'), ('plan', 'openai/gpt-6.1-sol')):
            (folder / f'{name}.json').write_text(json.dumps({'agents': {'defaults': {'model': {'primary': main}}}} if main else {}))
        def start(name, config, view=out):
            self.app.config = {**config, 'openclaw_config': str(folder / f'{name}.json')}
            with mock.patch.object(own, 'status', lambda _: view):
                return bool((self.app.chatgpt_own_view() or {}).get('start'))
        with mock.patch.object(own, 'can_sign_in', lambda _: True):
            for config, name, offered in ((off, 'new', True), (off, 'included', True), (off, 'plan', False), ({**HOSTED, 'openclaw_off': 'never'}, 'included', True), ({**HOSTED, 'openclaw_off': 'lean', 'openclaw_want': 'off'}, 'included', False),
                                          (HOSTED, 'included', False), ({**off, 'openclaw_want': 'lean'}, 'included', False), ({'openclaw_off': True, 'openclaw_want': 'off'}, 'included', False)):
                self.assertEqual(start(name, config), offered, (config, name))
            self.assertTrue(start('included', off, {**out, 'signed_in': True, 'plan': True}))  # it didn't answer: tried again with 'use'
            tried = []
            self.app.config, self.app.own_ai_use = {**off, 'openclaw_config': str(folder / 'included.json')}, tried.append
            with mock.patch.object(own, 'Attempt') as attempt, mock.patch.object(chatgpt_own.threading, 'Thread') as thread, mock.patch.object(own, 'status', lambda _: out):
                attempt.return_value = mock.Mock(url='https://auth.example/x', away=True, wait=lambda: 'signed_in')
                attempt.return_value.done.is_set.return_value = False
                for args, yes in (({'background': True}, chatgpt_own.START), ({}, chatgpt_own.ASKED)):
                    self.app.chatgpt_own_action('chatgpt_own', {'do': 'sign_in', 'away': True, **args}, True)
                    self.assertEqual(attempt.call_args.args[1:3], (bool(args), yes))
                    self.app.chatgpt_own_test = lambda: tried.append('asked only')
                    self.app.chatgpt_own_wait(*thread.call_args.kwargs['args'])
            self.assertEqual(tried, ['chatgpt', 'asked only'])
            with mock.patch.object(own, 'status', lambda _: {**out, 'signed_in': True, 'plan': True}), mock.patch.object(own, 'set_background') as yes:
                self.app.chatgpt_own_action('chatgpt_own', {'do': 'use'}, True)
                self.assertEqual((yes.call_args.args[1:], tried[-1]), ((True, chatgpt_own.START), 'chatgpt'))
                # OpenClaw's way, no first sign-in to offer: only the one that just failed is tried again, without a new yes
                self.app.config, yes.call_count, tried[:] = HOSTED, 0, []
                self.app.chatgpt_own_action('chatgpt_own', {'do': 'use'}, True)
                self.app._own_ai = {'problem': 'no_answer', 'failed': 'claude'}
                self.app.chatgpt_own_action('chatgpt_own', {'do': 'use'}, True)
                self.assertEqual(tried, [])
                self.app._own_ai = {'problem': 'no_answer', 'failed': 'chatgpt'}
                self.app.chatgpt_own_action('chatgpt_own', {'do': 'use'}, True)
                self.assertEqual((tried, yes.call_count), (['chatgpt'], 0))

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
        self.assertFalse(said(READY))  # the app started again, OpenClaw is still to stop
        self.finished = True
        self.assertTrue(said(READY))
        self.finished, self.app.config = False, moves
        self.assertFalse(said({**READY, 'answered': False}))  # it went back
        self.app.config = {**moves, 'openclaw_off': True}
        self.assertFalse(said(READY))
        self.finished = True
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
