"""Talk's steps by voice: what the voice is told about a to-do is what is true, and what it may offer a clear yes does."""
import datetime as dt
import json
import threading
import unittest
from unittest.mock import patch

import test_talk_live as base

from machine.app import talk_steps

a, t, SID = base.a, base.t, base.SID
MAIL = base.Api.DRAFT
means = base.means
EVENT = {'kind': 'calendar', 'op': 'create', 'account_id': 'cal', 'calendar_name': 'Work', 'title': 'Viewing Elm Street', 'all_day': False,
         'start': '2027-01-05T15:00:00+01:00', 'end': '2027-01-05T15:30:00+01:00', 'when': 'Tue, Jan 5, 2027, 15:00 to 15:30',
         'guests': ['sam@example.com'], 'revision': 'c1'}

LAST = {'kind': 'finish', 'label': 'Send the invites', 'instructions': 'Press Send on each of the two events.', 'preview': 'Two dinners, for sam@example.com and kim@example.com.', 'revision': 'f1'}


class Steps(base.Api):
    """On the same made-up Machine, as on GPT-Live: what was said has its time, and a question counts from when it was asked."""
    LIVE = True

    def setUp(self):
        super().setUp()
        self.clock = self.asked_at = 0
        today = patch.object(talk_steps, 'clock', lambda zone: dt.datetime(2027, 1, 2, 10, tzinfo=dt.timezone.utc).astimezone(zone))   # a Saturday
        today.start()
        self.addCleanup(today.stop)
        self.means, self.prompts = means('else', 'other'), []   # what it reads, fixed for each test: evals/spoken-yes holds the real one to its calls
        self.app.spoken_yes = lambda prompt: self.prompts.append(prompt) or self.means

    def put(self, *actions, status='prepared'):
        value = actions[0] if len(actions) == 1 else {'kind': 'menu', 'actions': list(actions)}
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET status=?,next_action=? WHERE id=?', (status, json.dumps(value) if actions else None, SID))

    def went(self, action, status='sent', at='2027-01-04T00:25:00+00:00'):
        with self.store.connect() as db:
            db.execute('INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) VALUES(?,?,?,?,?,?,?,?,?,?)',
                       ('j' + action['revision'], SID, action['revision'], json.dumps(action), status, at, at, 'x:' + action['revision'], 'dashboard', ''))

    def talk(self):
        talk_id = self.act('talk_start', {'suggestion_id': SID})['id']
        if self.LIVE:
            self.app._talk.get(talk_id)['spans'] = []
        return talk_id

    def details(self, talk_id):
        return self.act('talk_tool', {'id': talk_id, 'name': 'todo_details', 'args': {}})['output']

    def act(self, name, args, *more, **kw):
        if name == 'talk_ask_send':
            self.asked_at = self.clock + 1
        return super().act(name, args, *more, **kw)

    def say(self, talk_id, role, text):
        self.clock += 1000
        self.act('talk_line', {'id': talk_id, 'role': role, 'text': text, 'from': self.clock, 'to': self.clock + 500})

    def send(self, talk_id):
        return self.act('talk_send', {'id': talk_id, 'clock': self.asked_at})

    def answer(self, talk_id, voice, owner='Yes.', read=''):
        if read:   # read out before the question is asked
            self.say(talk_id, 'assistant', read)
            self.asked_at = self.clock + 600
        self.say(talk_id, 'assistant', voice)
        self.say(talk_id, 'user', owner)
        return self.send(talk_id)


class Truth(Steps):
    LIVE = False   # the page's voice before GPT-Live: it gets the drafts' text itself

    def test_sent_and_back_on_the_list_is_told_as_sent(self):
        for status in ('pending', 'prepared', 'snoozed'):
            with self.subTest(status=status):
                self.put(MAIL, status=status)
                if status == 'pending':
                    self.went(MAIL)
                talk_id = self.talk()
                told = self.details(talk_id)
                self.assertEqual(told['drafts'], [])
                self.assertNotIn('steps', told)
                self.assertIn('Dana', told['sent'][0]['what'])
                self.assertIn('4 Jan', told['sent'][0]['at'].replace('Jan 4', '4 Jan'))
                asked = self.act('talk_ask_send', {'id': talk_id, 'read': True})
                self.assertIn('went out already', asked['error'])
                self.assertEqual(asked['sent'], told['sent'])
                read = self.act('talk_ask_send', {'id': talk_id, 'read': True, 'sent': True})
                self.assertEqual(read['draft']['text'], MAIL['body'])
                self.assertNotIn('question', read)
                self.assertEqual(self.answer(talk_id, 'Send it?')['status'], 'not_asked')   # nothing to say yes to
                self.act('talk_end', {'id': talk_id})

    def test_two_drafts_of_which_one_went(self):
        other = {**MAIL, 'to': ['kim@example.com'], 'to_name': 'Kim', 'revision': 'r2'}
        self.put(MAIL, other)
        self.went(MAIL)
        talk_id = self.talk()
        told = self.details(talk_id)
        self.assertEqual([d['to'] for d in told['drafts']], [['kim@example.com']])
        self.assertEqual(len(told['sent']), 1)
        read = self.act('talk_ask_send', {'id': talk_id, 'read': True, 'sent': True})
        self.assertIn('Kim', read['then'])   # what is still ready comes after it
        self.assertEqual(self.act('talk_ask_send', {'id': talk_id})['revision'], 'r2')

    def test_a_draft_that_cant_be_sent_by_voice_is_still_read_with_why(self):
        for status, why in (('pending', 'back on the list'), ('snoozed', 'snoozed')):
            with self.subTest(status=status):
                self.put(MAIL, status=status)
                talk_id = self.talk()
                told = self.details(talk_id)
                self.assertFalse(told['steps'][0]['by_voice'])
                self.assertIn(why, told['steps'][0]['why_not'])
                read = self.act('talk_ask_send', {'id': talk_id, 'read': True})
                self.assertEqual(read['draft']['text'], MAIL['body'])
                self.assertIn(why, read['then'])
                self.assertIn(why, self.act('talk_ask_send', {'id': talk_id})['error'])
                self.act('talk_end', {'id': talk_id})

    def test_a_draft_still_being_worked_on_is_read_but_not_offered(self):
        self.put(MAIL, status='accepted')
        with self.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,'d','jp','running',?,?)",
                       (SID, '2027-01-04T00:25:00+00:00', '2027-01-04T00:25:00+00:00'))
        talk_id = self.talk()
        step = self.details(talk_id)['steps'][0]
        self.assertFalse(step['by_voice'])
        self.assertIn('still working', step['why_not'])
        self.assertEqual(self.act('talk_ask_send', {'id': talk_id, 'read': True})['draft']['text'], MAIL['body'])
        self.assertIn('still working', self.act('talk_ask_send', {'id': talk_id})['error'])

    def test_nothing_there_says_what_can_be_done(self):
        self.put(status='pending')
        self.assertIn('ask_chat', self.act('talk_ask_send', {'id': self.talk()})['note'])
        self.put({'kind': 'prepare', 'label': 'Compare prices', 'instructions': 'Compare.', 'revision': 'p1'})
        self.assertIn('do_it', self.act('talk_ask_send', {'id': self.talk_again()})['note'])

    def talk_again(self):
        self.act('talk_end', {'id': next(iter(self.app._talk.open))})
        return self.talk()


class Yes(Steps):
    def test_a_yes_typed_on_the_watch_is_never_the_spoken_yes(self):
        for live in (True, False):   # GPT-Live, and the voice before it
            with self.subTest(live=live):
                self.put(MAIL)
                self.LIVE = live
                talk_id = self.talk()
                asked = self.act('talk_ask_send', {'id': talk_id})
                self.say(talk_id, 'assistant', 'To Dana, by email. %s. %s' % (MAIL['subject'], MAIL['body']))
                self.asked_at = self.clock + 600
                self.say(talk_id, 'assistant', asked['question'])
                for typed in ('Yes, send it.', 'yes'):
                    self.say(talk_id, 'typed', typed)
                    self.assertEqual(self.send(talk_id)['status'], 'no_answer')
                self.assertEqual(self.jobs(), [])
                self.assertEqual([i['kind'] for i in self.app.card_chat(SID)['items'] if i.get('text') == 'yes'][-1:], ['you'])   # theirs, in the to-do's chat
                self.say(talk_id, 'user', 'Yes, send it.')   # the same words said aloud do count
                self.assertEqual(self.send(talk_id)['status'], 'queued')
                self.clear(talk_id)

    def test_who_gets_it_is_picked_by_voice(self):
        self.put({**{k: v for k, v in MAIL.items() if k != 'to_name'}, 'to': [], 'to_options': ['dana@example.com', 'kim@example.com']})
        talk_id = self.talk()
        self.assertEqual(self.act('talk_ask_send', {'id': talk_id})['choose_who'], ['dana@example.com', 'kim@example.com'])
        self.assertIn('error', self.act('talk_ask_send', {'id': talk_id, 'to': ['example.com']}))   # fits both: asked again
        asked = self.act('talk_ask_send', {'id': talk_id, 'to': ['Kim']})
        self.assertIn('kim', asked['question'].lower())
        sent = self.answer(talk_id, 'To kim at example dot com, %s. %s %s' % (MAIL['subject'], MAIL['body'], asked['question']))
        self.assertEqual(sent['status'], 'queued')
        with self.store.connect() as db:
            self.assertEqual(json.loads(db.execute('SELECT payload FROM action_jobs').fetchone()[0])['to'], ['kim@example.com'])

    QUESTION = 'Shall I add “Viewing Elm Street”, Tuesday, January 5, from 3 to 3:30, and invite sam@example.com?'

    def asked(self, *actions, **args):
        """A new talk with these steps, and the question the app has asked."""
        self.put(*(actions or (EVENT,)))
        talk_id = self.talk()
        return talk_id, self.act('talk_ask_send', {'id': talk_id, **args})

    def test_a_plain_yes_to_the_apps_own_question_needs_no_second_reading(self):
        for said in (self.QUESTION, self.QUESTION.replace('sam@example.com', 'sam at example dot com').replace('January 5', 'January fifth').replace('from 3 to 3:30', 'from three to three thirty p.m.')):
            for owner in ('Yes.', 'Yes, do it.', 'Yes, add and invite, please.', 'Okay, add it.', 'Ja, doe maar.'):
                with self.subTest(said=said, owner=owner):
                    talk_id, asked = self.asked()
                    self.app._talk.get(talk_id)['languages'] = ['en', 'nl']
                    self.assertEqual(asked['question'], self.QUESTION)
                    self.assertEqual(self.answer(talk_id, said, owner)['status'], 'queued')
                    self.clear(talk_id)
        self.assertEqual(self.prompts, [])

    def test_a_yes_at_any_word_of_the_question_asks_only_for_what_was_not_said(self):
        words = self.QUESTION.split()
        for n in range(4, len(words) + 1):
            with self.subTest(heard=' '.join(words[:n])):
                talk_id, _ = self.asked()
                self.means = means(told='none')
                got = self.answer(talk_id, ' '.join(words[:n]), 'Yes, do it.')
                if n == len(words):
                    self.assertEqual(got['status'], 'queued')
                else:   # its guest comes last, and nobody gets an email without being named
                    self.assertEqual((got['status'], self.jobs()), ('ask_rest', []))
                    self.assertIn('sam@example.com', got['question'])
                    self.assertEqual('Elm Street' in got['question'], n < 6, got['question'])
                    self.assertEqual('January' in got['question'], n < 7 or n == 8, got['question'])   # "Tuesday" alone is enough this week, "Tuesday January" isn't
                    self.asked_at = self.clock + 600
                    self.assertEqual(self.answer(talk_id, got['question'], 'Yes.')['status'], 'queued')
                self.clear(talk_id)

    def test_another_question_about_it_counts_by_its_facts(self):
        known = 'It’s Viewing Elm Street on Tuesday January 5th from 3 to 3:30, with sam@example.com. '
        for said, reading, status in ((known + 'Do you want me to go ahead?', means(), 'queued'), (known + 'Just say yes to confirm.', means(), 'queued'), (self.QUESTION, means(), 'queued'),
                                      ('Shall I add it to your calendar?', means(), 'ask_rest'),   # none of it was said
                                      (known + 'Shall I add it and invite Tim?', means(differs='the guest is Tim'), 'ask_rest'),
                                      (known + 'Want me to read it again?', means(asked='other'), 'ask_again'), (known + 'Want me to read it again?', means('order', 'other'), 'queued'),
                                      (known + 'Shall I add it tomorrow?', means('order', 'other', 'tomorrow'), 'ask_rest'), (known + 'Shall I add it at four?', means('change'), 'change'),
                                      (known + 'Shall I go ahead?', means('else'), 'ask_again'), (known + 'Shall I go ahead?', means('no'), 'no'),
                                      (known + 'Shall I go ahead?', '', 'ask_rest')):
            with self.subTest(said=said, reading=reading):
                talk_id, _ = self.asked()
                self.means = reading
                got = self.answer(talk_id, said, 'Okay, go for it then.')
                self.assertEqual((got['status'], bool(self.jobs())), (status, status == 'queued'))
                self.clear(talk_id)

    def test_a_yes_takes_two_readings_that_agree_and_never_waits_for_a_slow_one(self):
        asked, slow = [], threading.Event()
        self.addCleanup(slow.set)

        def reads(prompt):
            asked.append(prompt)
            if len(asked) == 1:
                slow.wait(20)
                return means('no')
            return means()
        self.app.spoken_yes = reads
        with patch.object(talk_steps, 'ASKED_AGAIN_SECONDS', .05):
            self.assertEqual(self.app.talk_means('Add it', [], [('user', 'Yes.')])['owner'], 'yes')
        self.assertEqual((len(asked), len(set(asked))), (3, 1))
        for third, yes in ((means(), True), (means('else'), False), ('', False)):   # the first two disagree
            left = [means(), means(room='Tom, the red mug'), third]
            self.app.spoken_yes = lambda prompt, left=left: left.pop(0)
            self.assertIs(self.app.talk_means('Add it', [], [('user', 'Yes.')])['yes'], yes)
        self.app.spoken_yes = lambda prompt, left=[means(), '', '']: left.pop(0)   # one yes alone is none
        self.assertIsNone(self.app.talk_means('Add it', [], [('user', 'Yes.')]))

    def test_hang_on_never_does_it_whatever_the_reading_says(self):
        for owner in ('Okay okay, hang on a sec, let me check.', 'Yes, one moment.', 'Ja, wacht even.', 'Oui, attends.', 'Sim, espera um momento.', 'はい、ちょっと待って。', '네, 잠깐만요.', '好，等一下。', 'Да, подожди.'):
            with self.subTest(owner=owner):
                talk_id, asked = self.asked()
                self.app._talk.get(talk_id)['languages'] = ['en', 'nl', 'fr', 'pt', 'ja', 'ko', 'zh', 'ru']
                self.means = means()
                self.assertIn(self.answer(talk_id, asked['question'], owner)['status'], ('no', 'ask_again'))
                self.assertEqual(self.jobs(), [])
                self.clear(talk_id)

    def test_what_the_reading_of_it_claims_never_names_a_guest(self):
        talk_id, _ = self.asked()
        self.means = means(told='1, 2, 3, 4')
        got = self.answer(talk_id, 'Shall I add the viewing on Tuesday and invite Tim?', 'Yes, go for it.')
        self.assertEqual((got['status'], self.jobs()), ('ask_rest', []))
        self.assertIn('sam@example.com', got['question'])

    def test_a_guest_not_named_yet_is_the_only_thing_asked(self):
        two = {**EVENT, 'guests': ['sam@example.com', 'kim@example.org']}
        talk_id, asked = self.asked(two)
        self.means = means()
        got = self.answer(talk_id, asked['question'].partition(' and kim')[0], 'Yes, add it and invite them both.')
        self.assertEqual(got['status'], 'ask_rest')
        self.assertIn('kim@example.org', got['question'])
        for known in ('sam@example.com', 'Elm Street', 'January', '3:30'):
            self.assertNotIn(known, got['question'])
        self.asked_at = self.clock + 600
        self.assertEqual(self.answer(talk_id, got['question'], 'Yes.')['status'], 'queued')
        self.assertEqual(len(self.jobs()), 1)

    def test_after_a_change_only_the_change_is_asked(self):
        two = {**EVENT, 'guests': ['sam@example.com', 'kim@example.org']}
        for lang, until, both, yes in (('en', 'four', 'them both', 'Yes.'), ('nl', '4 uur', 'allebei', 'Ja, doe maar.')):
            with self.subTest(lang=lang):
                self.put(two)
                talk_id = self.talk()
                self.app._talk.get(talk_id)['languages'] = [lang]
                asked = self.act('talk_ask_send', {'id': talk_id})
                self.means = means('change')
                self.assertEqual(self.answer(talk_id, asked['question'], 'Yes, but until ' + until)['status'], 'change')
                self.put({**two, 'end': '2027-01-05T16:00:00+01:00', 'when': 'Tue, Jan 5, 2027, 15:00 to 16:00', 'revision': 'c2'})
                again = self.act('talk_ask_send', {'id': talk_id})
                self.assertIn('4', again['question'])
                self.assertIn(both, again['question'])
                for known in ('Elm Street', 'January', 'januari', 'sam@', 'kim@'):
                    self.assertNotIn(known, again['question'])
                self.assertEqual(self.answer(talk_id, again['question'], yes)['status'], 'queued')
                self.clear(talk_id)

    def test_a_step_seen_on_screen_in_this_talk_needs_nothing_more(self):
        shown = '%s %s %s' % (EVENT['title'], EVENT['when'], EVENT['guests'][0])
        for step, counts in ((shown, True), (shown.replace('sam@', 'kim@'), False), (shown.replace('15:30', '16:30'), False)):
            with self.subTest(step=step):
                talk_id, _ = self.asked()
                self.assertEqual(self.act('draft_seen', {'suggestion_id': SID, 'revision': 'c1', 'step': step})['ok'], counts)
                self.means = means()
                self.assertEqual(self.answer(talk_id, 'Everything is ready. Shall I?', 'Yes, do it.')['status'], 'queued' if counts else 'ask_rest')
                self.clear(talk_id)
                with self.store.connect() as db:
                    db.execute('DELETE FROM draft_seen')

    def clear(self, talk_id):
        self.act('talk_end', {'id': talk_id})
        with self.store.connect() as db:
            db.execute('DELETE FROM action_jobs')

    def test_after_a_right_reading_a_question_about_another_guest_or_day_never_counts(self):
        read = 'Dinner, Tuesday January 5th, 3 to 3:30, inviting sam@example.com and kim@example.com. '
        for said in ('Shall I add it and invite Sam and Tim?', 'Shall I add it on Wednesday January 6 and invite Sam and Kim?'):
            with self.subTest(said=said):
                talk_id, _ = self.asked({**EVENT, 'title': 'Dinner', 'guests': ['sam@example.com', 'kim@example.com']})
                self.means = means(differs='another guest or day')
                got = self.answer(talk_id, read + said)
                self.assertEqual((got['status'], self.jobs()), ('ask_rest', []))
                self.assertIn(said, self.prompts[-1])
                self.clear(talk_id)

    def test_twice_without_a_yes_that_counts_it_waits_on_the_screen(self):
        talk_id, _ = self.asked()
        self.means = means(differs='another day')
        first = self.answer(talk_id, 'Shall I put it in on Friday?')
        self.assertEqual(first['status'], 'ask_rest')
        self.asked_at = self.clock + 600
        self.say(talk_id, 'assistant', first['question'])
        self.assertEqual(self.send(talk_id)['status'], 'no_answer')   # that yes isn't kept
        second = self.answer(talk_id, 'Or on Saturday?')
        self.assertEqual((second['status'], second['on_screen'], second['open']), ('approve_on_screen', True, SID))
        self.assertTrue(second['button'])
        self.assertEqual(self.answer(talk_id, self.QUESTION)['status'], 'not_asked')
        self.assertNotIn('question', self.act('talk_ask_send', {'id': talk_id}))   # and it isn't asked again
        self.assertEqual(self.jobs(), [])

    def test_a_no_counts_whatever_was_asked(self):
        self.put(EVENT)
        talk_id = self.talk()
        self.act('talk_ask_send', {'id': talk_id})
        self.assertEqual(self.answer(talk_id, 'Shall I put it in your calendar?', 'No.')['status'], 'no')

    def test_a_long_note_or_a_link_in_it_is_for_the_screen(self):
        talk_id, asked = self.asked({**EVENT, 'guests': [], 'notes': 'Bring the keys.', 'location': 'Elm Street 12'})
        self.assertIn('with a note', asked['question'])
        self.assertNotIn('Work', asked['question'])   # their usual one
        for change, why in (({'notes': 'See https://example.com/x'}, 'a link in it'),):
            self.act('talk_end', {'id': talk_id})
            talk_id, asked = self.asked({**EVENT, **change})
            self.assertIn(why, asked['error'])

    def test_a_note_to_guests_is_heard_or_seen_before_it_goes_out(self):
        self.means = means()
        talk_id, asked = self.asked({**EVENT, 'notes': 'Bring the keys.'})
        self.assertIn('with the note: “Bring the keys.”', asked['question'])
        cut = self.answer(talk_id, asked['question'].replace(', with the note: “Bring the keys.”', ''), 'Yes.')
        self.assertIn('question', cut, cut)
        self.assertEqual((cut['status'], cut['question']), ('ask_rest', 'With the note: “Bring the keys.”. Shall I add it and invite sam@example.com?'))
        self.asked_at = self.clock + 1
        self.assertEqual(self.answer(talk_id, cut['question'])['status'], 'queued')
        self.clear(talk_id)
        long = {**EVENT, 'notes': 'Long. ' * 60}
        talk_id, asked = self.asked(long)
        self.assertEqual(asked['look'], SID)
        self.assertTrue(asked['question'].startswith('It’s on your screen. Shall I add'), asked['question'])
        self.assertNotIn('Long.', asked['question'])
        self.assertEqual(self.answer(talk_id, asked['question'])['status'], 'ask_rest')
        self.assertEqual(self.jobs(), [])
        self.clear(talk_id)
        for read in ('keys', 'long'):   # seen in this talk: nothing of it is read out
            step = long if read == 'long' else {**EVENT, 'notes': 'Bring the keys.'}
            self.put(step)
            talk_id = self.talk()
            self.app.record_draft_seen(SID, step)
            asked = self.act('talk_ask_send', {'id': talk_id})
            self.assertIn('with a note', asked['question'])
            self.assertEqual(self.answer(talk_id, 'Shall I add it?')['status'], 'queued')
            self.clear(talk_id)
        talk_id, asked = self.asked({**long, 'guests': []})   # it goes to nobody
        self.assertNotIn('look', asked)
        self.assertEqual(self.answer(talk_id, asked['question'])['status'], 'queued')

    def over(self, talk_id, question, began, **heard):
        """The voice asks its whole question, ten seconds long, and they say yes this far into it."""
        at = self.clock = self.clock + 1000
        self.act('talk_line', {'id': talk_id, 'role': 'assistant', 'text': question, 'from': at, 'to': at + 10000})
        self.act('talk_line', {'id': talk_id, 'role': 'user', 'text': 'Yes.', 'from': at + began, 'to': at + began + 400, **{k: at + x for k, x in heard.items()}})
        self.clock = at + 12000
        return self.send(talk_id)

    def test_a_yes_over_the_question_is_for_what_was_heard_by_then(self):
        two = {**EVENT, 'guests': ['kim@example.com', 'anna@example.com']}
        self.means = means(told='1 yes, 2 yes, 3 yes, 4 yes, 5 yes')   # a name is never the model's to say
        whole = None
        for began in range(1500, 10001, 500):
            with self.subTest(began=began):
                talk_id, asked = self.asked(two)
                question = whole = asked['question']
                place = lambda x: question.index(x) * 10000 / len(question)  # noqa: E731
                left = [x for x in two['guests'] if place(x) >= began + 1000]
                got = self.over(talk_id, question, began)
                self.assertEqual(got['status'], 'ask_rest' if left else 'queued')
                if left:
                    self.assertEqual([x for x in two['guests'] if x in got['question']], left, got['question'])
                    self.assertLess(len(got['question']), len(whole))
                    self.assertEqual(self.jobs(), [])
                    self.asked_at = self.clock + 1
                    self.assertEqual(self.answer(talk_id, got['question'])['status'], 'queued')
                self.clear(talk_id)
        # its words are written down ahead of its sound: the page says how far they had heard
        talk_id, asked = self.asked(two)
        self.assertEqual(self.over(talk_id, asked['question'], 9999, heard=3000)['status'], 'ask_rest')

    def test_what_a_change_takes_away_is_said(self):
        was = {'title': 'Viewing', 'when': '', 'start': EVENT['start'], 'end': EVENT['end'], 'all_day': False}
        self.put({'kind': 'calendar', 'op': 'update', 'calendar_name': 'Work', 'title': 'Viewing Elm Street', 'was': was, 'changed': ['location', 'title'], 'location': '', 'when': '', 'revision': 'c9'})
        question = self.act('talk_ask_send', {'id': self.talk()})['question']
        self.assertIn('change “Viewing” to “Viewing Elm Street”', question)
        self.assertIn('without a place', question)
        self.assertIn('from 3 to 3:30', question)

    def test_it_asks_in_the_language_they_speak(self):
        self.put(EVENT)
        talk_id = self.talk()
        self.app._talk.get(talk_id)['languages'] = ['en', 'nl']
        self.say(talk_id, 'user', 'Kan je dat voor mij in de agenda zetten?')
        question = self.act('talk_ask_send', {'id': talk_id})['question']
        self.assertTrue(question.startswith('Zal ik “Viewing Elm Street” toevoegen, dinsdag 5 januari'), question)
        self.assertEqual(self.answer(talk_id, question.replace('van 3 uur tot half 4', 'van vijftien uur tot vijftien uur dertig'), 'Ja, doe maar.')['status'], 'queued')

    def test_a_yes_to_another_question_never_adds_the_event_or_moves_the_issue(self):
        issue = {'kind': 'linear', 'op': 'state', 'identifier': 'ENG-12', 'issue_title': 'Login fails', 'state': 'Done', 'revision': 'c1'}
        for step in (EVENT, issue):
            for after in ('Want me to read it again?', 'Zal ik het nog eens voorlezen?', 'Or wait?'):
                with self.subTest(step=step['kind'], after=after):
                    self.put(step)
                    talk_id = self.talk()
                    question = self.act('talk_ask_send', {'id': talk_id})['question']
                    self.assertEqual(self.answer(talk_id, question + ' ' + after)['status'], 'ask_again')
                    self.assertEqual(self.jobs(), [])
                    self.act('talk_end', {'id': talk_id})

    def test_nine_invitations_with_one_yes(self):
        self.means = means()
        nine = [{**EVENT, 'title': 'Viewing %d Elm Street' % n, 'start': '2027-01-%02dT15:00:00+01:00' % (n + 4),
                 'when': 'Jan %d, 2027, 15:00 to 15:30' % (n + 4), 'revision': 'c%d' % n} for n in range(1, 10)]
        self.put(*nine)
        talk_id = self.talk()
        self.assertEqual(len(self.details(talk_id)['steps']), 9)
        self.assertIn('more than one', self.act('talk_ask_send', {'id': talk_id})['error'])
        asked = self.act('talk_ask_send', {'id': talk_id, 'all': True})
        self.assertLess(len(asked['question']), 300)
        self.assertEqual((asked['look'], asked['question'][:24]), (SID, 'It’s on your screen. Sha'))
        for step in nine[:-1]:
            self.app.record_draft_seen(SID, step)
        again = self.answer(talk_id, asked['question'], 'Yes, all of them.')   # the last was never on their screen, and its day wasn't said
        self.assertEqual((again['status'], self.jobs()), ('ask_rest', []), again)
        self.app.record_draft_seen(SID, nine[-1])
        asked = self.act('talk_ask_send', {'id': talk_id, 'all': True})
        self.assertNotIn('look', asked)
        self.assertNotIn('screen', asked['question'])
        sent = self.answer(talk_id, asked['question'], 'Yes, all of them.')
        self.assertEqual((sent['status'], len(sent['sent']), len(self.jobs())), ('queued', 9, 9))
        self.assertIn('Undo', sent['say'].replace('undo', 'Undo'))

    def judged(self, change, *actions, owner='Yes.', read=''):
        """The status of a yes after the voice asked about these steps, its question changed like this."""
        self.put(*actions)
        talk_id = self.talk()
        asked = self.act('talk_ask_send', {'id': talk_id, 'all': len(actions) > 1})
        self.assertIn('question', asked, asked)
        said = asked['question']
        for old, new in change:
            self.assertIn(old, said)
            said = said.replace(old, new, 1)
        status = self.answer(talk_id, said, owner, read)['status']
        self.act('talk_end', {'id': talk_id})
        return status

    def test_deleting_is_said(self):
        gone = {**EVENT, 'op': 'delete', 'guests': []}
        self.means = means(differs='to add it')
        self.assertEqual(self.judged([('delete', 'add')], gone), 'ask_rest')
        self.assertEqual(self.judged([], gone), 'queued')

    def test_an_issue_is_what_was_said(self):
        base_ = {'kind': 'linear', 'account_id': 'lin', 'workspace': 'Acme', 'identifier': 'ENG-42', 'issue_id': 'i1', 'issue_title': 'Login fails', 'url': 'https://linear.app/x'}
        state, assign = {**base_, 'op': 'state', 'state': 'Done', 'state_id': 's1', 'revision': 'l1'}, {**base_, 'op': 'assign', 'assignee': 'Kim Vale', 'assignee_id': 'u1', 'revision': 'l2'}
        self.means = means(differs='another state or name')
        self.assertEqual(self.judged([('“Done”', '“In Progress”')], state), 'ask_rest')
        self.assertEqual(self.judged([('ENG-42', 'E N G forty-two')], state), 'queued')
        self.assertEqual(self.judged([('Kim Vale', 'Tim Vale')], assign), 'ask_rest')
        both = {**state, 'revision': 'l4'}, {**assign, 'revision': 'l5'}
        self.assertEqual(self.judged([('; and Assign ENG-42 to Kim Vale', '')], *both), 'ask_rest')
        self.assertEqual(self.judged([('do these 2 together:', 'do these two together:')], *both), 'queued')
        new = {**base_, 'op': 'create', 'title': 'Login fails on Safari', 'team': 'Mobile', 'team_id': 't1', 'assignee': 'Kim Vale', 'assignee_id': 'u1', 'revision': 'l3'}
        self.assertEqual(self.judged([], new, read='Login fails on Safari.'), 'not_read')
        self.assertEqual(self.judged([], new, read='Login fails on Safari. Team: Mobile. Assignee: Kim Vale.'), 'queued')

    THREE = [{**EVENT, 'title': 'Viewing ' + street, 'start': '2027-01-%02dT15:00:00+01:00' % day, 'end': '2027-01-%02dT15:30:00+01:00' % day, 'revision': 'c%d' % day}
             for day, street in ((5, 'Elm Street'), (7, 'Oak Lane'), (12, 'Mill Road'))]

    def test_several_events_are_never_mixed_up(self):
        self.means = means(differs='the days')
        self.assertEqual(self.judged([('Elm Street', 'X'), ('Oak Lane', 'Elm Street'), ('X', 'Oak Lane')], *self.THREE), 'ask_rest')
        self.assertEqual(self.judged([('January 5', 'January fifth'), ('3 to 3:30', 'three to three-thirty p.m.')], *self.THREE), 'queued')

    def test_both_is_two(self):
        self.means = means('else')
        for owner in ('Both of them.', 'Yes, both.', 'Ja, allebei.'):
            self.assertEqual(self.judged([], *self.THREE, owner=owner), 'ask_again', owner)
        self.assertEqual(self.jobs(), [])
        self.means = means()
        self.assertEqual(self.judged([], *self.THREE[:2], owner='Both of them.'), 'queued')

    def test_what_follows_a_yes_over_an_okay_of_the_voice_counts(self):
        self.put(EVENT)
        talk_id = self.talk()
        self.say(talk_id, 'assistant', self.act('talk_ask_send', {'id': talk_id})['question'])
        for role, text in (('user', 'Yes'), ('assistant', 'Okay'), ('user', 'but not Sam')):
            self.say(talk_id, role, text)
        self.means = means('change')
        self.assertEqual(self.send(talk_id)['status'], 'change')
        self.assertEqual(self.jobs(), [])

    def test_who_is_invited_by_name_when_they_are_known(self):
        self.assertIn('and invite sam@example.com', self.asked({**EVENT, 'guests': ['sam@example.com']})[1]['question'])

    def test_guests_are_named_and_more_than_five_wait_on_the_screen(self):
        off = {**EVENT, 'op': 'update', 'changed': ['removed'], 'guests': [], 'removed': ['sam@example.com'], 'was': {'title': EVENT['title'], 'when': '', 'guests': ['sam@example.com'], 'start': EVENT['start'], 'end': EVENT['end'], 'all_day': False}}
        self.means = means(differs='the guest')
        self.assertEqual(self.judged([('take sam@example.com off the guest list', 'invite sam@example.com')], off), 'ask_rest')
        self.assertEqual(self.judged([('sam@example.com', 'pam@example.com')], {**EVENT, 'guests': ['sam@example.com']}), 'ask_rest')
        self.assertEqual(self.judged([], off), 'queued')
        self.put({**EVENT, 'revision': 'c6', 'guests': ['g%d@example.com' % n for n in range(6)]})
        asked = self.act('talk_ask_send', {'id': self.talk()})
        self.assertIn('more than 5 guests', asked['error'])

    def test_asked_again_unchanged_the_short_question_will_do(self):
        talk_id, asked = self.asked(*self.THREE, all=True)
        self.assertEqual(self.act('talk_ask_send', {'id': talk_id, 'all': True})['question'], asked['question'])   # not heard yet
        self.assertEqual(self.answer(talk_id, asked['question'], 'Hm.')['status'], 'ask_again')
        short = self.act('talk_ask_send', {'id': talk_id, 'all': True})['question']
        self.assertEqual(short, 'Shall I add all 3 now?')
        self.put(*self.THREE[:2], {**self.THREE[2], 'title': 'Viewing Hill Road', 'revision': 'c13'})   # one changed: that one is said again
        self.assertIn('Hill Road', self.act('talk_ask_send', {'id': talk_id, 'all': True})['question'])
        self.put(*self.THREE)
        self.act('talk_ask_send', {'id': talk_id, 'all': True})
        self.assertEqual(self.answer(talk_id, 'Shall I add all three now?')['status'], 'queued')
        self.assertEqual(len(self.jobs()), 3)

    def test_many_events_that_differ_in_more_than_their_day_are_for_the_screen(self):
        many = [{**EVENT, 'title': 'Viewing %d' % n, 'revision': 'c%d' % n, **({'notes': 'Ring twice.'} if n == 5 else {})} for n in range(8)]
        self.put(*many)
        asked = self.act('talk_ask_send', {'id': self.talk(), 'all': True})
        self.assertTrue(asked['on_screen'])
        self.assertNotIn('question', asked)

    def test_a_message_and_an_event_each_have_their_question(self):
        self.put(MAIL, EVENT)
        talk_id = self.talk()
        asked = self.act('talk_ask_send', {'id': talk_id, 'all': True})
        self.assertIn('a question of their own', asked['skipped'][0]['why'])
        self.assertEqual(self.answer(talk_id, asked['question'])['status'], 'queued')
        self.assertIn('Send this', self.act('talk_ask_send', {'id': talk_id, 'all': True})['question'])

    def test_just_that_one_is_a_new_choice(self):
        one, two = {**EVENT, 'guests': []}, {**EVENT, 'guests': [], 'title': 'Viewing Oak Lane', 'revision': 'c2'}
        for owner in ('Yes, just that one.', 'Yes, only the first.', 'Ja, alleen die ene.', 'Yes, the last one.'):
            self.assertEqual(self.judged([], one, two, owner=owner), 'some', owner)
        self.assertEqual(self.jobs(), [])
        self.assertEqual(self.judged([], one, two, owner='Yes, just do it.'), 'queued')

    def test_only_a_plain_yes_does_it(self):
        for owner, status in (('Yes, and do that', 'ask_again'), ('Ja, maar.', 'ask_again'), ('Yes, but not Sam.', 'ask_again'), ('Yes, add it tomorrow.', 'ask_again'), ('Stop. Yes.', 'no'),
                              ('Yes?', 'ask_again'), ('Yes, just', 'no_answer'), ('Yes, go ahead and…', 'no_answer'), ('No.', 'no'), ('Yes, add it.', 'queued'), ('Okay, do it.', 'queued')):
            with self.subTest(owner=owner):
                self.assertEqual(self.judged([], EVENT, owner=owner), status)
                self.assertEqual(len(self.jobs()), int(status == 'queued'))
                with self.store.connect() as db:
                    db.execute('DELETE FROM action_jobs')

    def why(self, *actions, **found):
        """Why these can't go by voice in a talk, as todo_details and ask_to_send both say it."""
        self.put(*actions)
        talk_id = self.talk()
        self.app._talk.get(talk_id).update(found)
        if found.get('spans', 1) is None:
            del self.app._talk.get(talk_id)['spans']
        asked, step = self.act('talk_ask_send', {'id': talk_id}), self.details(talk_id)['steps'][0]
        self.act('talk_end', {'id': talk_id})
        self.assertEqual(step['by_voice'], 'question' in asked)
        if 'question' in asked:
            return ''
        self.assertTrue(asked['on_screen'])
        self.assertIn(step['why_not'], asked['error'])
        return step['why_not']

    def test_a_last_step_on_a_site_is_always_for_the_screen(self):
        self.assertIn('last step on a site', self.why(LAST))

    def test_an_event_goes_by_voice_only_on_the_new_voice(self):
        self.assertEqual(self.why(EVENT, languages=['de']), '')
        self.assertIn('the voice in use now', self.why(EVENT, spans=None))

    def test_in_a_language_without_real_rounds_a_time_said_otherwise_is_read_by_meaning(self):
        for change, owner, reading, status in ((('von 15 Uhr bis 15 Uhr 30', 'von drei bis halb vier nachmittags'), 'Ja.', means(told='1, 2, 3, 4'), 'queued'),
                                               (('von 15 Uhr bis 15 Uhr 30', 'von vier bis halb fünf'), 'Ja.', means(differs='vier Uhr'), 'ask_rest'),
                                               (None, 'Ja, aber.', means('change'), 'change'), (None, 'Ja, bitte.', '', 'queued')):
            with self.subTest(owner=owner, change=change):
                self.put(EVENT)
                talk_id = self.talk()
                self.app._talk.get(talk_id)['languages'] = ['de']
                question = self.act('talk_ask_send', {'id': talk_id})['question']
                self.assertTrue(question.startswith('Soll ich „Viewing Elm Street“ eintragen, Dienstag, 5. Januar'), question)
                said, self.means = question.replace(*change) if change else question, reading
                self.assertEqual(said == question, not change)
                self.assertEqual(self.answer(talk_id, said, owner)['status'], status)
                self.assertEqual(len(self.jobs()), int(status == 'queued'))
                self.clear(talk_id)

    def test_the_same_moment_in_another_zone_is_said_in_the_owners_time(self):
        at_home, asked = {**EVENT, 'location': ''}, []
        for start, end in (('2027-01-05T15:00:00+01:00', '2027-01-05T15:30:00+01:00'), ('2027-01-05T14:00:00+00:00', '2027-01-05T14:30:00+00:00'), ('2027-01-05T19:00:00+05:00', '2027-01-05T19:30:00+05:00')):
            self.put({**at_home, 'start': start, 'end': end})
            talk_id = self.talk()
            asked.append((self.act('talk_ask_send', {'id': talk_id})['question'], self.details(talk_id)['steps'][0]['what'].partition(', and send')[0]))
            self.act('talk_end', {'id': talk_id})
        self.assertIn('from 3 to 3:30', asked[0][0])
        self.assertEqual(len({q for q, _ in asked}), 1, asked)
        self.assertEqual(asked[1][1], asked[2][1])
        self.assertIn('15:00', asked[1][1])

    def test_what_its_question_leaves_out_is_for_the_screen(self):
        was = {'title': 'Fair', 'when': '', 'start': '2027-01-05', 'end': '2027-01-05', 'all_day': True}
        change = {'kind': 'calendar', 'op': 'update', 'calendar_name': 'Work', 'title': 'Fair', 'was': was, 'when': '', 'revision': 'c9'}
        for step, words in (({**EVENT, 'location': 'Karachi', 'start': '2027-01-05T16:00:00+05:00', 'end': '2027-01-05T17:00:00+05:00'}, 'a time zone of its own'),
                            ({**change, 'was': {**was, 'away': True}, 'changed': ['title']}, 'a time zone of its own'), ({**change, 'changed': ['busy'], 'busy': True}, 'changes more'),
                            ({**change, 'changed': ['reminders', 'title']}, 'changes more'), ({**EVENT, 'start': '2027-01-05', 'end': '2027-01-05', 'all_day': True, 'busy': True}, 'changes more')):
            with self.subTest(words=words):
                self.assertIn(words, self.why(step))
        self.assertEqual(self.why({**change, 'changed': ['title'], 'title': 'Big fair'}), '')

    def test_what_needs_the_screen_is_never_offered(self):
        self.put({'kind': 'merge', 'label': 'Merge fix', 'revision': 'm1'})
        talk_id = self.talk()
        told = self.details(talk_id)
        self.assertEqual((told['steps'][0]['by_voice'], told['screen']), (False, 'its button Merge fix'))
        self.assertIn('first sentence', told['screen_note'])
        self.assertTrue(self.act('talk_ask_send', {'id': talk_id})['on_screen'])
        self.assertEqual(self.jobs(), [])

    def test_a_yes_that_fails_says_what_didnt_happen(self):
        self.put(EVENT, {**EVENT, 'title': 'Viewing Oak Lane', 'revision': 'c2'})
        talk_id = self.talk()
        asked = self.act('talk_ask_send', {'id': talk_id, 'all': True})
        kept = self.store.confirm_action
        self.store.confirm_action = lambda sid, rev, *x, **k: kept(sid, rev, *x, **k) if rev == 'c1' else (_ for _ in ()).throw(ValueError('The calendar is read only.'))
        self.addCleanup(setattr, self.store, 'confirm_action', kept)
        got = self.answer(talk_id, asked['question'])
        self.assertEqual((got['status'], len(got['sent']), len(got['failed'])), ('queued', 1, 1))
        self.assertIn('Oak Lane', got['say'])
        self.assertIn('read only', got['say'])


class Hosted(Steps):
    SEALED = True
    QUESTION = Yes.QUESTION
    asked, clear = Yes.asked, Yes.clear

    def test_a_guest_not_named_yet_is_the_only_thing_asked(self):
        Yes.test_a_guest_not_named_yet_is_the_only_thing_asked(self)

    def test_a_step_seen_on_screen_in_this_talk_needs_nothing_more(self):
        Yes.test_a_step_seen_on_screen_in_this_talk_needs_nothing_more(self)


for case in (Steps, Truth, Yes, Hosted):   # Api's own tests run in test_talk_live.py
    for name in [n for n in dir(base.Api) if n.startswith('test_') and n not in case.__dict__]:
        setattr(case, name, None)

del Steps, case, name

if __name__ == '__main__':
    unittest.main()
