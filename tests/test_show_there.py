"""Show it there (machine/app/show_there.py, flag hand_over): a to-do, a page or an answer opens on another device of the owner's. Made-up devices and
words, and a stand-in for the model."""
import json
import threading
import time
import unittest
from unittest import mock

from machine import actions, notify
from machine.app import main_chat_voice, show_there as st
from machine.owner_error import OwnerError
from machine.store import main_chat as lines
import test_main_chat
import test_night_presence

MAC, WIN, PHONE = 'a' * 24, 'b' * 24, 'c' * 24


def load_tests(_loader, _tests, _pattern):
    """Only what is new here: the classes these build on run in their own files."""
    return unittest.TestSuite(kind(name) for kind in (There, Served) for name in kind.__dict__ if name.startswith('test_'))


class There(test_main_chat.MainChat):
    def setUp(self):
        super().setUp()
        self.app.config.update(hand_over=True, living_pages=True)
        self.at = 1_800_000_000.0
        clock = mock.patch.object(notify, 'wall', lambda: self.at)
        clock.start()
        self.addCleanup(clock.stop)

    def look(self, device, kind='computer', system='mac', idle=0, **more):
        return self.act('show_there', do='look', device=device, kind=kind, system=system, idle=idle, **more)

    def take(self, device, key):
        return self.act('show_there', do='take', device=device, key=key)

    def show(self, text='Show that on my computer', after=(), **args):
        return self.say(text, {'is': 'question', 'calls': [{'tool': 'show_there', 'args': {'on': 'computer', 'what': 'answer', **args}}]}, *after)

    def last(self):
        return self.view()['lines'][-1]

    def test_off_nothing_is_different(self):
        self.app.config['hand_over'] = False
        self.say('Show that on my computer')
        self.assertNotIn('show_there', self.prompts[-1])
        self.assertEqual((self.app.show_there_on(), self.look(MAC)), ({}, {}))
        self.assertNotIn('_show_there', self.app.__dict__, 'no device is kept')
        self.app.config.update(hand_over=True, main_chat=False)
        self.assertEqual(self.app.show_there_on(), {})

    def test_an_answer_opens_on_the_computer_once(self):
        self.look(MAC)
        self.say('What do we pay for hosting?', {'is': 'question', 'answer': 'It is $570 in January.'})
        answer, asked = self.last()['id'], len(self.prompts)
        seen = self.show()
        self.assertEqual(len(self.prompts) - asked, 1, 'no second turn of the model')
        self.assertEqual([(r['who'], r['text'], r.get('undo')) for r in seen['lines'][-2:]], [('owner', 'Show that on my computer', None), ('event', 'Ready on your computer', True)])
        self.assertNotIn('key', self.look(PHONE, 'phone', 'other'), 'another device hears nothing of it')
        found = self.look(MAC)
        self.assertEqual(set(found), {'others', 'again', 'key'}, 'never what it is')
        self.assertEqual(self.take(PHONE, 'f' * 16), {}, 'without its key')
        self.assertEqual(self.take(MAC, found['key']), {'what': 'answer', 'ref': answer})
        self.assertEqual(self.take(MAC, found['key']), {}, 'a second tab of the same browser')
        self.assertNotIn('key', self.look(MAC))
        self.assertEqual((self.last()['text'], self.last().get('undo')), ('Shown on your computer', None))

    def test_a_to_do_by_its_id(self):
        self.look(PHONE, 'phone', 'other')
        self.show('Put it on my phone', on='phone', what='todo', id=self.sid)
        self.assertEqual(self.last()['text'], 'Ready on your phone')
        self.assertEqual(self.take(PHONE, self.look(PHONE, 'phone', 'other')['key']), {'what': 'todo', 'ref': self.sid})
        self.show('Put it on my phone', on='phone', what='todo', id='f' * 16, after=({'answer': 'Which one?'},))
        self.assertIn('No to-do with this id', self.prompts[-1])
        self.assertEqual(self.last()['text'], 'Which one?')

    def test_a_page_by_its_name_and_from_its_menu(self):
        node = self.app.living_action('living_page', {'op': 'new'}, True)['id']
        with self.store.connect() as db:
            db.execute("UPDATE note_pages SET title='Weekend away' WHERE id=?", (node.removeprefix('note:'),))
        self.look(MAC)
        self.look(PHONE, 'phone', 'other')
        self.show(what='page', after=({'calls': [{'tool': 'show_there', 'args': {'on': 'computer', 'what': 'page', 'id': node}}]},))
        self.assertIn('Weekend away', self.prompts[-1])
        self.assertEqual(self.take(MAC, self.look(MAC)['key']), {'what': 'page', 'ref': node.removeprefix('note:')})
        before = len(self.view()['lines'])
        got = self.act('show_there', do='page', device=MAC, on='phone', id=node)
        self.assertEqual(got['said'], 'Ready on your phone')
        self.assertEqual(len(self.view()['lines']), before, 'the page says it itself')
        self.assertEqual(self.act('show_there', do='undo', device=MAC, key=got['key']), {'undone': True})
        self.assertNotIn('key', self.look(PHONE, 'phone', 'other'))
        with self.assertRaises(OwnerError):
            self.act('show_there', do='page', device=MAC, on='phone', id='note:999')

    def test_ten_minutes_then_it_is_forgotten(self):
        self.look(MAC)
        self.say('Hello', {'is': 'question', 'answer': 'Hello.'})
        self.show()
        key = self.look(MAC)['key']
        self.at += st.WAIT - 1
        self.assertEqual(self.last()['text'], 'Ready on your computer')
        self.at += 1
        self.assertNotIn('key', self.look(MAC))
        self.assertEqual(self.take(MAC, key), {})
        self.assertEqual((self.last()['text'], self.last().get('undo')), ('Not opened on your computer', None))

    def test_undo(self):
        self.look(MAC)
        self.say('Hello', {'is': 'question', 'answer': 'Hello.'})
        self.show()
        self.act('main_chat_undo', id=self.last()['id'])
        self.assertTrue(self.last()['undone'])
        self.assertNotIn('key', self.look(MAC))
        self.show()  # opened meanwhile: nothing to take back
        self.take(MAC, self.look(MAC)['key'])
        self.act('main_chat_undo', id=self.last()['id'])
        self.assertEqual((self.last()['text'], self.last().get('undone')), ('Shown on your computer', None))

    def test_only_a_device_they_used_themselves_in_the_last_day(self):
        self.say('Hello', {'is': 'question', 'answer': 'Hello.'})
        none = 'I don’t see a computer you used today. It’s here in Chat.'
        self.show()
        self.assertEqual(self.last()['text'], none)
        self.look(MAC, idle=3600)                       # open, with nobody at it
        self.look(WIN, system='windows', automated=True)  # a browser no person sits at
        self.show()
        self.assertEqual(self.last()['text'], none)
        self.look(MAC)
        self.at += st.USED + 1
        self.show()
        self.assertEqual(self.last()['text'], none)

    def test_the_one_used_last_and_he_asks_between_two_in_use(self):
        self.say('Hello', {'is': 'question', 'answer': 'Hello.'})
        self.look(MAC)
        self.at += 300
        self.look(WIN, system='windows')
        self.show()
        self.assertNotIn('key', self.look(MAC, idle=300))
        self.assertIn('key', self.look(WIN, system='windows'))
        self.look(MAC)
        self.show(after=({'answer': 'The Mac or the Windows one?'},))
        self.assertEqual(self.last()['text'], 'The Mac or the Windows one?')
        self.show('The Mac', which='mac')
        self.assertIn('key', self.look(MAC))

    def test_a_restart_keeps_the_devices_and_forgets_what_waited(self):
        self.say('Hello', {'is': 'question', 'answer': 'Hello.'})
        self.look(MAC)
        self.show()
        del self.app._show_there
        self.assertEqual(self.last()['text'], 'Not opened on your computer')
        self.show()
        self.assertEqual(self.last()['text'], 'Ready on your computer')
        kept = json.loads(self.rows('SELECT value FROM notify_prefs WHERE key=?', st.KEY)[0][0])
        self.assertEqual(kept, {MAC: {'kind': 'computer', 'system': 'mac', 'at': self.at}}, 'an id, its kind and a time: no words, also on an encrypted Machine')

    def test_by_voice(self):
        self.look(PHONE, 'phone', 'other')
        with self.store.connect() as db:
            lines.add(db, 'said-before', 'machine', 'The reply is ready.', via='voice')
        self.assertIn(st.LIVE, self.app.talk_main_tools())
        got = st.in_talk(self.app, {'on': 'phone', 'what': 'todo', 'id': self.sid}, main_chat_voice.ident('t1', 'x'))
        self.assertTrue(got['ready'])
        self.assertEqual((self.last()['text'], self.last()['via']), ('Ready on your phone', 'voice'))
        self.assertIn('error', st.in_talk(self.app, {'on': 'computer', 'what': 'answer'}, main_chat_voice.ident('t1', 'y')))
        self.app.config['hand_over'] = False
        self.assertNotIn(st.LIVE, self.app.talk_main_tools())

    def held(self, device=MAC, **more):
        """A look on a thread of its own, held by then: a function that waits for its answer."""
        got, there = [], self.app._show_there
        thread = threading.Thread(target=lambda: got.append(self.look(device, hold=20, **more)), daemon=True)
        thread.start()
        for _ in range(300):
            if device in there.held or not thread.is_alive():
                break
            time.sleep(.01)
        def answer():
            thread.join(5)
            self.assertFalse(thread.is_alive())
            return got[0]
        return answer

    def test_a_look_is_held_until_there_is_something(self):
        self.say('Hello', {'is': 'question', 'answer': 'Hello.'})
        self.look(MAC)
        self.assertEqual((self.app.show_there_on(), self.look(MAC, hold=20)['again']), ({'show_there': 1}, st.ALONE), 'the only device: none is held')
        self.look(PHONE, 'phone', 'other')
        self.assertEqual(self.app.show_there_on(), {'show_there': 2})
        answer = self.held()
        self.show()
        got = answer()
        self.assertEqual((bool(got.get('key')), got['again'], self.app._show_there.held), (True, 0, {}))
        answer = self.held(key=got['key'])  # it says so in a line there: held until that changes
        self.act('main_chat_undo', id=self.last()['id'])
        self.assertEqual(set(answer()), {'others', 'again'})
        self.assertEqual(self.look(MAC, hold=0)['again'], st.AGAIN, 'none is held for one that can\'t')

    def test_a_newer_look_of_the_same_device_ends_the_older_one(self):
        self.look(PHONE, 'phone', 'other')
        self.look(MAC)
        first = self.held()
        mine = self.app._show_there.held[MAC]
        thread = threading.Thread(target=lambda: self.look(MAC, hold=1), daemon=True)
        thread.start()
        first()
        self.assertIsNot(self.app._show_there.held.get(MAC), mine)
        thread.join(5)
        self.assertEqual(self.app._show_there.held, {})

    def test_eight_at_most_and_a_stop_ends_them_at_once(self):
        self.look(PHONE, 'phone', 'other')
        answers = [self.held(f'{n:024x}') for n in range(st.HELD)]
        self.assertEqual(len(self.app._show_there.held), st.HELD)
        self.assertEqual(self.look(MAC, hold=20)['again'], st.AGAIN, 'one more gets its answer now')
        began = time.monotonic()
        self.app.stop_all()
        self.assertEqual({a()['again'] for a in answers}, {st.AGAIN})
        self.assertLess(time.monotonic() - began, 2)
        self.app.stop.clear()

    def test_the_apps_robot_says_it_where_no_dashboard_does(self):
        self.say('Hello', {'is': 'question', 'answer': 'Hello.'})
        self.look(WIN, robot=True)
        self.assertEqual(self.app.show_there_on(), {'show_there': 1})
        self.show()
        self.assertEqual(self.app.show_there_on(), {'show_there': 2}, 'the only device hears that it has to ask')
        key = self.look(WIN, robot=True)['key']
        self.assertEqual(self.take(PHONE, key)['what'], 'answer', 'in the app\'s window, which the robot gave the key')
        self.look(PHONE, 'phone', 'other')
        self.look(MAC)  # a browser on the same computer
        self.show()
        key = self.look(WIN, robot=True)['key']
        answer = self.held(WIN, robot=True, key=key)
        self.assertEqual(self.look(MAC)['key'], key)
        self.look(MAC, key=key)  # it has its line there
        self.assertNotIn('key', answer(), 'then not twice')

    def test_only_the_owners_dashboard(self):
        self.assertIn('show_there', actions.DASHBOARD_ACTIONS)
        self.assertIn('show_there', actions.OWNER_ACTIONS)
        with self.assertRaises(OwnerError):
            self.app.action('show_there', {'do': 'look', 'device': MAC, 'kind': 'computer'}, False)
        for wrong in ({'do': 'look', 'device': 'x'}, {'do': 'look', 'device': MAC, 'kind': 'tv'}, {'do': 'page', 'device': MAC, 'on': 'tv'}, {'do': 'else', 'device': MAC}):
            with self.assertRaises(ValueError):
                self.act('show_there', **wrong)


class Served(test_night_presence.NightPresence):
    """Through the real web server."""
    def setUp(self):
        super().setUp()
        self.app.config['hand_over'] = True

    def test_which_device_it_is_comes_with_the_request_and_it_never_wakes_the_night(self):
        look = {'do': 'look', 'device': MAC, 'kind': 'computer', 'idle': 0, 'system': 'mac'}
        self.action('show_there', {**look, 'device': WIN}, **{'User-Agent': test_night_presence.HEADLESS})
        self.assertNotIn('_show_there', self.app.__dict__)
        self.action('show_there', look)
        self.assertEqual({d: x['system'] for d, x in self.app._show_there.devices.items()}, {MAC: 'linux'}, 'the browser says it, not the page')
        self.assertTrue(self.held())
        other = {'Tailscale-User-Login': 'someone@example.com'}
        self.assertNotEqual(self.request('POST', '/api/action', {'action': 'show_there', 'args': look}, other), 200)
        self.assertNotEqual(self.request('POST', '/api/action', {'action': 'show_there', 'args': look}, {'Tailscale-User-Login': ''}), 200, 'its sign-in ended')


if __name__ == '__main__':
    unittest.main()
