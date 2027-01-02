"""Asked for what a source would know that isn't there yet (machine/app/ask_connect.py): the offer in Chat, and the question that goes on once it is
connected. Made-up accounts and messages, a stand-in for the model, and a sign-in that is only an account in the config."""
import datetime as dt
import json
import unittest
from unittest import mock

import timeutil
from machine import locale_prefs, owner_tools
from machine.app import ask_connect as ac, offers
from machine.owner_error import OwnerError
from machine.store import ai_asks
import test_main_chat

NOW = dt.datetime(2027, 1, 1, 8, 0, tzinfo=dt.timezone.utc)
MAIL = {'id': 'work', 'service': 'gmail', 'email': 'pat@acme.example', 'boundary': 'work:acme'}
CAL = {'id': 'wcal', 'service': 'calendar', 'boundary': 'work:acme', 'email': 'pat@acme.example', 'transport': 'gog', 'client': 'default'}
ADD = [{'service': 'calendar', 'name': 'Google Calendar', 'can_add': True}, {'service': 'outlook_calendar', 'name': 'Outlook Calendar', 'can_add': True},
       {'service': 'slack', 'name': 'Slack', 'can_add': True}, {'service': 'gmail', 'name': 'Gmail', 'can_add': True}, {'service': 'outlook', 'name': 'Outlook', 'can_add': True}]
ASK = 'When am I meeting Robin next?'
BOTH = {'sources': ['outlook_calendar', 'calendar']}
OFFER = {'is': 'question', 'answer': 'I can check that if you connect your calendar.', 'connect': BOTH}
FOUND = {'is': 'question', 'answer': 'Robin is on Tuesday at 10.'}


def load_tests(_loader, _tests, _pattern):
    """Only what is new here: the classes these build on run in their own files."""
    return unittest.TestSuite(AskConnect(name) for name in AskConnect.__dict__ if name.startswith('test_'))


class AskConnect(test_main_chat.MainChat):
    def setUp(self):
        super().setUp()
        self.addCleanup(locale_prefs._current.update, dict(locale_prefs._current))
        locale_prefs._current.update(locale='en-US', language='en')
        self.now = NOW
        for p in (mock.patch.object(timeutil, 'clock', lambda tz=None: self.now.astimezone(tz or dt.timezone.utc)),
                  mock.patch.object(timeutil, 'now', lambda: self.now.isoformat()),
                  mock.patch.object(ac.ai_connections, 'available', lambda app: ADD)):
            p.start()
            self.addCleanup(p.stop)
        self.app.config.update(ask_connect=True, accounts=[dict(MAIL)])
        self.store.accounts = self.app.config['accounts']
        self.read('work')

    # ---- the sign-in, stood in for
    def connect(self, account=CAL, read=True):
        self.app.config['accounts'] = [a for a in self.app.config['accounts'] if a['id'] != account['id']] + [dict(account)]
        self.store.accounts = self.app.config['accounts']
        if read:
            self.read(account['id'])
        self.look()

    def read(self, account, error=None):
        self.store.commit_page(account, {'mode': 'incremental'}, [])
        with self.store.connect() as db:
            db.execute('UPDATE checkpoints SET last_success=?,error=? WHERE account_id=?', (self.now.isoformat(), error, account))
        self.look()

    def look(self):
        self.app.__dict__.pop('_parts_read', None)

    def later(self, **delta):
        self.now += dt.timedelta(**delta)
        for a in self.app.config['accounts']:
            with self.store.connect() as db:
                db.execute('UPDATE checkpoints SET last_success=? WHERE account_id=? AND last_success IS NOT NULL', (self.now.isoformat(), a['id']))
        self.look()

    def open(self, *replies):
        """The page is looked at, and what waits is answered."""
        self.replies = list(replies)
        self.view()
        self.until_quiet()
        return self.view()

    def offer(self):
        found = [r['connect'] for r in self.view()['lines'] if r.get('connect')]
        return found[-1] if found else None

    def states(self):
        return [r[0] for r in self.rows("SELECT state FROM main_chat WHERE who='owner' ORDER BY id")]

    def answers(self):
        return [text for who, text in self.texts() if who == 'machine']

    # ---- the offer
    def test_off_nothing_is_different(self):
        self.app.config['ask_connect'] = False
        self.say(ASK, OFFER)
        self.assertIsNone(self.offer())
        self.assertEqual(self.states(), [None])
        self.assertNotIn('The button shows under it', self.prompts[-1])
        self.assertIn('- connect_source: ', self.prompts[-1])

    def test_one_sentence_with_the_two_choices_under_it_their_own_kind_first(self):
        self.say(ASK, OFFER)
        made = self.offer()
        self.assertEqual([(o['do'], o['source'], o['label']) for o in made['offers']], [('connect', 'calendar', 'Google Calendar'), ('connect', 'outlook_calendar', 'Outlook Calendar')])
        self.assertEqual(self.answers(), ['I can check that if you connect your calendar.'])
        self.assertEqual(self.states(), ['needs'])
        self.assertNotIn('"connect_source"', self.prompts[-1])
        self.assertIn('gmail: works', self.prompts[-1])

    def test_a_calendar_named_without_whose_is_both_and_named_it_is_that_one(self):
        for mail, first in (('gmail', 'calendar'), ('outlook', 'outlook_calendar')):
            self.app.config['accounts'][:] = [{**MAIL, 'service': mail}]
            self.look()
            made = ac.Turn(self.app, ()).check({'sources': ['calendar']})[0]['offers']
            self.assertEqual(([o['source'] for o in made][0], len(made)), (first, 2))
        made = ac.Turn(self.app, ()).check({'sources': ['Google Calendar'], 'asked': True})[0]['offers']
        self.assertEqual([o['source'] for o in made], ['calendar'])

    def test_someone_with_outlook_mail_gets_outlook_first(self):
        self.app.config['accounts'][:] = [{**MAIL, 'service': 'outlook'}]
        self.look()
        self.say(ASK, {**OFFER, 'connect': {'sources': ['calendar', 'outlook_calendar']}})
        self.assertEqual([o['source'] for o in self.offer()['offers']], ['outlook_calendar', 'calendar'])

    def test_a_calendar_that_works_is_used_never_offered(self):
        self.connect()
        self.say(ASK, OFFER, FOUND)
        self.assertEqual(self.answers(), ['Robin is on Tuesday at 10.'])
        self.assertIsNone(self.offer())
        self.assertIn('calendar is connected and is read: use it', self.prompts[-1])

    def test_a_source_that_can_not_be_connected_goes_back(self):
        self.say('What is in my Foo app?', {**OFFER, 'connect': {'sources': ['foo']}}, {'answer': 'I can’t read Foo.'})
        self.assertEqual(self.answers(), ['I can’t read Foo.'])
        self.assertIsNone(self.offer())

    def test_signed_out_is_reconnect_of_that_account_and_no_new_one(self):
        self.connect()
        self.read('wcal', 'google_signin_expired_run_gog_auth_add')
        self.say(ASK, OFFER)
        self.assertEqual([(o['do'], o['account']) for o in self.offer()['offers']], [('reconnect', 'wcal')])

    def test_its_reading_off_is_turn_on(self):
        self.connect({**CAL, 'signals': False})
        self.say(ASK, OFFER)
        self.assertEqual([(o['do'], o['account']) for o in self.offer()['offers']], [('on', 'wcal')])
        self.connect()  # the button is Connections' own switch
        self.open(FOUND)
        self.assertEqual(self.answers()[-1], 'Robin is on Tuesday at 10.')

    def test_one_of_two_calendars_signed_out_is_that_one_whatever_else_was_named(self):
        self.connect({**CAL, 'id': 'home'})
        self.connect()
        self.read('wcal', error='google_signin_expired_run_gog_auth_add')
        self.say(ASK, {**OFFER, 'connect': {'sources': ['calendar', 'outlook_calendar']}})
        self.assertEqual([(o['do'], o['account']) for o in self.offer()['offers']], [('reconnect', 'wcal')])

    def test_a_missing_permission_is_reconnect_and_an_organizations_no_is_said(self):
        self.connect()
        self.read('wcal', error='HTTP_403: permission denied')
        self.say(ASK, {**OFFER, 'connect': {'sources': ['calendar']}})
        self.assertEqual([o['do'] for o in self.offer()['offers']], ['reconnect'])
        self.connect({**CAL, 'id': 'ocal', 'service': 'outlook_calendar'})
        self.read('ocal', error='microsoft_signin_blocked')
        self.say('And in Outlook?', {**OFFER, 'connect': {'sources': ['outlook_calendar']}}, {'answer': 'Your organization’s admin has to allow it first.'})
        self.assertIn('until its Microsoft 365 admin allows', self.prompts[-1])
        self.assertEqual(self.answers()[-1], 'Your organization’s admin has to allow it first.')

    def test_what_an_organization_keeps_out_is_not_swapped_for_another(self):
        self.connect({**CAL, 'id': 'ocal', 'service': 'outlook_calendar'})
        self.read('ocal', error='microsoft_signin_blocked')
        self.say(ASK, {**OFFER, 'connect': {'sources': ['calendar', 'outlook_calendar']}}, {'answer': 'Your organization’s admin has to allow it first.'})
        self.assertEqual(self.answers()[-1], 'Your organization’s admin has to allow it first.')

    def test_a_source_is_known_by_part_of_its_name(self):
        self.say(ASK, {**OFFER, 'connect': {'sources': ['Google calendar', 'Outlook Calendar']}})
        self.assertEqual([o['source'] for o in self.offer()['offers']], ['calendar', 'outlook_calendar'])
        named = ac.Turn(self.app, ()).named
        self.assertEqual([(named(n) or {}).get('service') for n in ('Google', 'OUTLOOK', 'outlook_calendar', 'Plantwise', '')], ['calendar', 'outlook', 'outlook_calendar', None, None])

    def test_an_app_that_is_not_in_the_list_can_be_built_where_that_is(self):
        other = {**OFFER, 'answer': 'I can look if I build a connection to Plantwise first.', 'connect': {'sources': ['Plantwise']}}
        self.say('Which plants did I log?', other, {'answer': 'I can’t look in there.'})
        self.assertIsNone(self.offer())
        self.assertIn('can not be connected here', self.prompts[-1])
        self.app.config['manage_url'] = 'https://machine.example'
        self.say('Which plants did I log?', other)
        self.assertEqual(self.offer()['offers'], [{'do': 'build', 'source': 'plantwise', 'label': 'Plantwise'}])
        self.connect({**CAL, 'id': 'own', 'service': 'plantwise'})
        self.open({'is': 'question', 'answer': 'Two ferns.'})
        self.assertEqual(self.answers()[-1], 'Two ferns.')

    def test_a_share_from_a_fleet_is_not_theirs_to_sign_in(self):
        self.app.config['accounts'].append({**CAL, 'id': 'shared', 'shared': {'fleet': 'f1', 'by': 'Sam'}})
        self.look()
        self.say(ASK, OFFER)
        self.assertEqual([o['do'] for o in self.offer()['offers']], ['connect', 'connect'])

    # ---- going on
    def test_once_connected_the_question_goes_on_by_itself(self):
        self.say(ASK, OFFER)
        self.connect()
        self.open(FOUND)
        self.assertEqual(self.texts(), [('owner', ASK), ('machine', 'I can check that if you connect your calendar.'), ('event', 'Google Calendar is connected'), ('machine', 'Robin is on Tuesday at 10.')])
        self.assertIsNone(self.offer())
        self.assertEqual(self.states(), [None])
        self.assertIn(ASK, self.prompts[-1])
        self.assertIn('Google Calendar is connected', self.prompts[-1])

    def test_with_no_page_open_the_worker_goes_on(self):
        self.say(ASK, OFFER)
        self.connect()
        self.replies = [FOUND]
        self.app.main_chat_connected()
        self.until_quiet()
        self.assertEqual(self.answers()[-1], 'Robin is on Tuesday at 10.')

    def test_many_looks_and_a_restart_answer_once(self):
        self.say(ASK, OFFER)
        self.connect()
        self.assertEqual([ac.wake(self.app) for _ in range(3)], [True, False, False])  # two tabs and the worker
        self.assertEqual(self.states(), ['waits'])  # the app stops here
        self.app.__dict__.pop('_main_chat_on', None)
        n = len(self.prompts)
        self.open(FOUND, FOUND)
        self.open()
        self.assertEqual(len(self.prompts) - n, 1)
        self.assertEqual(self.answers().count('Robin is on Tuesday at 10.'), 1)
        self.assertEqual(sum(w == 'event' for w, _ in self.texts()), 1)

    def test_an_hour_later_still_and_a_day_later_not(self):
        self.say(ASK, OFFER)
        self.later(hours=1)
        self.open()
        self.assertEqual(self.states(), ['needs'])
        self.later(hours=24)
        self.connect()
        n = len(self.prompts)
        self.open()
        self.assertEqual((self.states(), len(self.prompts)), ([None], n))
        self.assertIsNone(self.offer())

    def test_signed_in_again_goes_on_and_another_source_does_not(self):
        self.connect()
        self.read('wcal', 'google_signin_expired_run_gog_auth_add')
        self.say(ASK, OFFER)
        self.connect({'id': 'chat', 'service': 'slack', 'boundary': 'work:acme'})
        self.open()
        self.assertEqual(self.states(), ['needs'])
        self.read('wcal')
        self.open(FOUND)
        self.assertEqual(self.answers()[-1], 'Robin is on Tuesday at 10.')

    def test_the_first_read_is_waited_for_and_then_it_says_it_is_still_coming_in(self):
        self.say(ASK, OFFER)
        self.connect(read=False)
        self.open()
        self.assertEqual(self.states(), ['needs'])
        self.assertTrue(self.offer()['reading'])
        self.later(minutes=4)
        self.open({'is': 'question', 'answer': 'Your calendar is still coming in.', 'connect': {'sources': ['calendar']}})
        self.assertIn('never that there is nothing', self.prompts[-1])
        self.assertEqual(self.states(), ['needs'])  # and it goes on once more when it is in
        self.later(minutes=30)
        self.open()
        self.assertEqual(self.states(), ['needs'])
        self.read('wcal')
        self.open(FOUND)
        self.assertEqual(self.answers()[-2:], ['Your calendar is still coming in.', 'Robin is on Tuesday at 10.'])
        self.assertEqual(self.states(), [None])

    def test_what_it_changed_before_is_never_changed_again(self):
        self.say('Add a to-do to call Robin, and when do I see them?',
                 {'is': 'question', 'calls': [{'tool': 'create_todo', 'args': {'text': 'Call Robin'}}]}, {k: v for k, v in OFFER.items() if k != 'is'})
        count = lambda: sum(r[0] == 'Call Robin' for r in self.rows('SELECT title FROM suggestions'))  # noqa: E731
        self.assertEqual(count(), 1)
        self.connect()
        self.open({'is': 'question', 'calls': [{'tool': 'create_todo', 'args': {'text': 'Call Robin'}}]}, {'answer': 'You see Robin on Tuesday.'})
        self.assertEqual(count(), 1)
        self.assertIn('change nothing more', self.prompts[-2])
        self.assertEqual(self.answers()[-1], 'You see Robin on Tuesday.')

    def test_undo_and_a_places_own_tools_ask_the_guard_first(self):
        todo = {'is': 'question', 'calls': [{'tool': 'create_todo', 'args': {'text': 'Call Robin'}}]}
        self.say('Add a to-do to call Robin, and when do I see them?', todo, {k: v for k, v in OFFER.items() if k != 'is'})
        before = self.rows('SELECT title,status FROM suggestions ORDER BY id')
        self.connect()
        self.open({'is': 'question', 'calls': [{'tool': 'undo_in_chat', 'args': {}}, {'tool': 'look_in_chat', 'args': {'words': ['Robin']}}]}, {'answer': 'You see Robin on Tuesday.'})
        self.assertEqual(self.rows('SELECT title,status FROM suggestions ORDER BY id'), before)
        self.assertIn('1. undo_in_chat: {"error":"Nothing changed: you did this', self.prompts[-1])
        self.assertIn('2. look_in_chat: {"lines"', self.prompts[-1])  # looking stays

    def test_the_guard_is_asked_before_any_tool_runs(self):
        ran = []
        own = {n: ({'name': n}, lambda args, n=n: ran.append(n) or {}) for n in ('undo_in_chat', 'change_rows', 'made_tomorrow', 'free_times')}
        held = ac.done_already([{'data': {'went': {'did': ['Added Call Robin']}}}])
        for name in own:
            owner_tools.call(self.app, 'chat', name, 'not a dict', list(own), own=own, sure=held)
        self.assertEqual(ran, ['free_times'])

    def test_two_questions_go_on_one_at_a_time(self):
        self.say(ASK, OFFER)
        self.say('And when is the dentist?', {**OFFER, 'connect': {**BOTH, 'asked': True}})
        self.assertEqual(self.states(), ['needs', 'needs'])
        self.connect()
        n = len(self.prompts)
        self.open(FOUND, {'is': 'question', 'answer': 'The dentist is on Friday.'})
        self.assertEqual(len(self.prompts), n + 2)
        self.assertEqual(self.answers()[-2:], ['Robin is on Tuesday at 10.', 'The dentist is on Friday.'])
        self.assertEqual(self.states(), [None, None])
        self.assertEqual([text for who, text in self.texts() if who == 'event'], ['Google Calendar is connected'])
        self.open()
        self.assertEqual(len(self.prompts), n + 2)

    def test_the_account_it_waited_for_is_removed_and_another_works(self):
        self.connect()
        self.connect({**CAL, 'id': 'home', 'email': 'pat@home.example', 'boundary': 'personal'})
        self.read('wcal', error='invalid_grant')
        self.say(ASK, OFFER)
        self.assertEqual([(o['do'], o['account']) for o in self.offer()['offers']], [('reconnect', 'wcal')])
        self.app.config['accounts'] = self.store.accounts = [a for a in self.app.config['accounts'] if a['id'] != 'wcal']
        self.look()
        n = len(self.prompts)
        self.open()
        self.open()
        self.assertEqual(len(self.prompts), n)
        self.assertEqual((self.states(), self.offer()), ([None], None))
        self.assertEqual(self.answers()[1:], ['Google Calendar was disconnected. Ask again if you still want to know.'])

    def test_connecting_sends_nothing_what_goes_out_still_waits_for_its_ok(self):
        self.app.config['accounts'] = self.store.accounts = [{**MAIL, 'transport': 'broker', 'scope': 'work'}]
        self.say('Mail Robin the time of our next meeting', OFFER)
        self.connect()
        self.open({'is': 'question', 'calls': [{'tool': 'create_draft', 'args': {'to': ['robin@example.com'], 'subject': 'Our meeting', 'body': 'Hi Robin, we meet on Tuesday at 10.', 'why': 'Robin gets the time'}}]},
                  {'answer': 'The mail to Robin is ready.'})
        self.assertIn('1. create_draft: {"id"', self.prompts[-1])
        self.assertEqual(self.rows('SELECT d.suggestion_id FROM decisions d UNION ALL SELECT suggestion_id FROM deliveries WHERE status NOT IN (?)', 'queued'), [])

    def test_a_deleted_question_never_goes_on(self):
        self.say(ASK, OFFER)
        self.act('main_chat_remove', id=self.view()['lines'][0]['id'])
        self.connect()
        n = len(self.prompts)
        self.open()
        self.assertEqual(len(self.prompts), n)

    # ---- not again
    def test_not_now_leaves_one_link_for_a_month_and_still_goes_on(self):
        self.say(ASK, OFFER)
        self.act('main_chat_connect', id=self.offer()['id'], do='later')
        self.assertTrue(self.offer()['quiet'])
        self.say('And when do I see Sam?', OFFER)
        self.assertTrue(self.offer()['quiet'])
        self.later(days=31)
        self.say('And when do I see Kim?', OFFER)
        self.assertNotIn('quiet', self.offer())

    def test_buttons_they_left_are_not_shown_again(self):
        self.say(ASK, OFFER)
        self.say('And when do I see Sam?', OFFER)
        offers_ = [r['connect'] for r in self.view()['lines'] if r.get('connect')]
        self.assertEqual([bool(o.get('quiet')) for o in offers_], [False, True])
        self.connect()
        self.open(FOUND, {'is': 'question', 'answer': 'Sam is on Friday.'})
        self.assertEqual(self.states(), [None, None])  # each with its own answer
        self.assertEqual(self.answers()[-2:], ['Robin is on Tuesday at 10.', 'Sam is on Friday.'])

    def test_asking_to_connect_it_lifts_a_no(self):
        with self.store.connect() as db:
            offers.answer(db, 'source:calendar', 'no', 'chat', self.now)
        self.say(ASK, {**OFFER, 'connect': {'sources': ['calendar']}})
        self.assertTrue(self.offer()['quiet'])
        self.say('Connect my calendar', {**OFFER, 'connect': {'sources': ['calendar'], 'asked': True}})
        self.assertNotIn('quiet', self.offer())

    def test_a_press_on_what_is_gone_says_so(self):
        for wrong in ({'id': 99, 'do': 'later'}, {'id': '1', 'do': 'later'}, {}):
            with self.assertRaises(OwnerError):
                self.act('main_chat_connect', **wrong)
        self.say(ASK, OFFER)
        with self.assertRaises(OwnerError):
            self.act('main_chat_connect', id=self.offer()['id'], do='on')

    # ---- facts beside it
    def test_no_calendar_at_all_is_said_to_whoever_asks(self):
        found = self.app.ai_tool(owner_tools.connection('chat'), 'list_events', {})[0]
        self.assertIn('No calendar is connected', found['note'])
        self.connect()
        self.assertNotIn('note', self.app.ai_tool(owner_tools.connection('chat'), 'list_events', {})[0])

    def test_the_link_their_own_ask_gives_opens(self):
        for surface in ('chat', 'telegram', 'slack', 'siri'):
            with self.store.connect() as db:
                ident = ai_asks.make(self.app, db, owner_tools.connection(surface), 'connect', {'source': 'calendar'}, self.now)
                self.assertEqual(ai_asks.find(self.app, db, ident, self.now)['what'], {'source': 'calendar'})
                self.assertIsNone(ai_asks.live(db, 'owner:nobody', self.now.isoformat()))

    def test_what_waits_is_kept_sealed_with_its_line(self):
        self.say(ASK, OFFER)
        kept = json.loads(self.rows("SELECT data FROM main_chat WHERE who='owner'")[0][0])
        self.assertEqual([o['source'] for o in kept['needs']['offers']], ['calendar', 'outlook_calendar'])


if __name__ == '__main__':
    unittest.main()
