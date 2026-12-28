"""Talk's steps by voice: what the voice is told about a to-do is what is true, and what it may offer a clear yes does."""
import json
import unittest

import test_talk_live as base

a, t, SID = base.a, base.t, base.SID
MAIL = base.Api.DRAFT
EVENT = {'kind': 'calendar', 'op': 'create', 'account_id': 'cal', 'calendar_name': 'Work', 'title': 'Viewing Elm Street', 'all_day': False,
         'start': '2027-01-05T15:00:00+01:00', 'end': '2027-01-05T15:30:00+01:00', 'when': 'Tue, Jan 5, 2027, 15:00 to 15:30',
         'guests': ['sam@example.com'], 'revision': 'c1'}

LAST = {'kind': 'finish', 'label': 'Send the invites', 'instructions': 'Press Send on each of the two events.', 'preview': 'Two dinners, for sam@example.com and kim@example.com.', 'revision': 'f1'}

SAME = 'english: Shall I do it?\nasks: do_it\nwhat: same\nwhen: now\nversion: same\nway: same\nto: none\npeople: same\nwho: assistant\nbesides: no\nchoice: no'


class Steps(base.Api):
    """On the same made-up Machine, as on GPT-Live: what was said has its time, and a question counts from when it was asked."""
    LIVE = True

    def setUp(self):
        super().setUp()
        self.clock = self.asked_at = 0
        self.app.own_question = lambda prompt: self.heard_as(prompt)   # its reading of what the voice asked last (talk_asked_it)

    @staticmethod
    def heard_as(prompt):
        said = prompt.split('<said>')[1].split('</said>')[0]
        return '' if any(x in said for x in ('read it again', 'nog eens', 'something else', 'tomorrow')) else SAME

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

    def test_a_yes_counts_only_right_after_the_steps_own_question(self):
        self.put(EVENT)
        question = 'Shall I add “Viewing Elm Street” to the “Work” calendar, Tuesday, January 5, from 3 to 3:30 pm, and send sam@example.com an invitation by email?'
        for said, right in ((question, True), ('So, ' + question, True), (question.replace('sam@example.com', 'sam at example dot com').replace('January 5', 'January fifth').replace('from 3 to 3:30 pm', 'from three to three thirty p.m.'), True),
                            (question.replace('5', '6', 1), False), (question.replace('sam@', 'kim@'), False), (question.replace('3:30 pm', '4 pm'), False), (question.replace('3:30 pm', '3:30'), False),
                            (question.replace('Elm Street', 'Elm Road'), False), (question.replace('“Work”', '“Home”'), False), ('Shall I add it to your calendar?', False), (question + ' Or shall I wait?', False),
                            ('I won’t do this yet: ' + question, False), (question[:-1] + ', without telling Kim?', False)):
            with self.subTest(said=said):
                talk_id = self.talk()
                asked = self.act('talk_ask_send', {'id': talk_id})
                self.assertEqual(asked['question'], question)
                self.assertEqual(self.answer(talk_id, said)['status'], 'queued' if right else 'asked_wrong')
                self.assertEqual(bool(self.jobs()), right)
                self.clear(talk_id)

    def clear(self, talk_id):
        self.act('talk_end', {'id': talk_id})
        with self.store.connect() as db:
            db.execute('DELETE FROM action_jobs')

    def test_after_a_right_reading_a_question_about_another_guest_or_day_never_counts(self):
        read = 'Dinner on Work, Tuesday January 5th, 15:00 to 15:30, inviting sam@example.com and kim@example.com. '
        for said in ('Shall I add it and invite Sam and Tim?', 'Shall I add it on Wednesday January 6 and invite Sam and Kim?',
                     'Add “Dinner” on Work, Tue, Jan 5, 2027, 15:00 to 15:30, and send sam@example.com and tim@example.com an invitation by email?'):
            with self.subTest(said=said):
                self.put({**EVENT, 'title': 'Dinner', 'guests': ['sam@example.com', 'kim@example.com']})
                talk_id = self.talk()
                self.act('talk_ask_send', {'id': talk_id})
                self.assertEqual(self.answer(talk_id, read + said)['status'], 'asked_wrong')
                self.assertEqual(self.jobs(), [])
                self.act('talk_end', {'id': talk_id})

    def test_asked_wrong_twice_it_waits_on_the_screen(self):
        self.put(EVENT)
        talk_id = self.talk()
        question = self.act('talk_ask_send', {'id': talk_id})['question']
        first = self.answer(talk_id, 'Shall I put it in your calendar?')
        self.assertEqual((first['status'], first['question']), ('asked_wrong', question))
        self.asked_at = self.clock + 600
        self.say(talk_id, 'assistant', question)
        self.assertEqual(self.send(talk_id)['status'], 'no_answer')   # that yes isn't kept
        self.say(talk_id, 'user', 'Yes.')
        self.assertEqual(self.send(talk_id)['status'], 'queued')
        self.clear(talk_id)
        talk_id = self.talk()
        self.act('talk_ask_send', {'id': talk_id})
        self.answer(talk_id, 'Shall I put it in your calendar?')
        self.asked_at = self.clock + 600
        second = self.answer(talk_id, 'Is that fine?')
        self.assertEqual((second['status'], second['on_screen'], second['open']), ('approve_on_screen', True, SID))
        self.assertIn('Please approve this one on the screen', second['say'])
        self.assertEqual(self.answer(talk_id, question)['status'], 'not_asked')
        self.assertEqual(self.jobs(), [])

    def test_a_no_counts_whatever_was_asked(self):
        self.put(EVENT)
        talk_id = self.talk()
        self.act('talk_ask_send', {'id': talk_id})
        self.assertEqual(self.answer(talk_id, 'Shall I put it in your calendar?', 'No.')['status'], 'no')

    def test_the_note_the_place_and_the_calendar_are_said(self):
        self.put({**EVENT, 'guests': [], 'notes': 'Bring the keys.', 'location': 'Elm Street 12'})
        talk_id = self.talk()
        question = self.act('talk_ask_send', {'id': talk_id})['question']
        for part in ('with the note: “Bring the keys.”', 'at Elm Street 12', 'the “Work” calendar'):
            self.assertIn(part, question)
        for left_out in (', with the note: “Bring the keys.”', ', at Elm Street 12', ' to the “Work” calendar'):
            self.assertEqual(self.answer(talk_id, question.replace(left_out, ''))['status'] in ('asked_wrong', 'approve_on_screen'), True)
            self.act('talk_ask_send', {'id': talk_id})
        self.assertEqual(self.jobs(), [])
        for change, why in (({'notes': 'Long. ' * 60}, 'too long to read out'), ({'notes': 'See https://example.com/x'}, 'a link in it')):
            self.act('talk_end', {'id': talk_id})
            self.put({**EVENT, **change})
            talk_id = self.talk()
            self.assertIn(why, self.act('talk_ask_send', {'id': talk_id})['error'])

    def test_what_a_change_takes_away_is_said(self):
        was = {'title': 'Viewing', 'when': '', 'start': EVENT['start'], 'end': EVENT['end'], 'all_day': False}
        self.put({'kind': 'calendar', 'op': 'update', 'calendar_name': 'Work', 'title': 'Viewing Elm Street', 'was': was, 'changed': ['location', 'title'], 'location': '', 'when': '', 'revision': 'c9'})
        question = self.act('talk_ask_send', {'id': self.talk()})['question']
        self.assertIn('change “Viewing” to “Viewing Elm Street”', question)
        self.assertIn('without a place', question)
        self.assertIn('from 3 to 3:30 pm', question)

    def test_it_asks_in_the_language_they_speak(self):
        self.put(EVENT)
        talk_id = self.talk()
        self.app._talk.get(talk_id)['languages'] = ['en', 'nl']
        self.say(talk_id, 'user', 'Kan je dat voor mij in de agenda zetten?')
        question = self.act('talk_ask_send', {'id': talk_id})['question']
        self.assertTrue(question.startswith('Zal ik “Viewing Elm Street” toevoegen aan de agenda “Work”, dinsdag 5 januari'), question)
        self.assertEqual(self.answer(talk_id, question.replace('van 3 uur tot half 4 ’s middags', 'van vijftien uur tot vijftien uur dertig'), 'Ja, doe maar.')['status'], 'queued')

    def test_a_yes_to_another_question_never_adds_the_event_or_moves_the_issue(self):
        issue = {'kind': 'linear', 'op': 'state', 'identifier': 'ENG-12', 'issue_title': 'Login fails', 'state': 'Done', 'revision': 'c1'}
        for step in (EVENT, issue):
            for after in ('Want me to read it again?', 'Zal ik het nog eens voorlezen?', 'Or wait?'):
                with self.subTest(step=step['kind'], after=after):
                    self.put(step)
                    talk_id = self.talk()
                    question = self.act('talk_ask_send', {'id': talk_id})['question']
                    self.assertEqual(self.answer(talk_id, question + ' ' + after)['status'], 'asked_wrong')
                    self.assertEqual(self.jobs(), [])
                    self.act('talk_end', {'id': talk_id})

    def test_nine_invitations_with_one_yes(self):
        nine = [{**EVENT, 'title': 'Viewing %d Elm Street' % n, 'start': '2027-01-%02dT15:00:00+01:00' % (n + 4),
                 'when': 'Jan %d, 2027, 15:00 to 15:30' % (n + 4), 'revision': 'c%d' % n} for n in range(1, 10)]
        self.put(*nine)
        talk_id = self.talk()
        self.assertEqual(len(self.details(talk_id)['steps']), 9)
        self.assertIn('more than one', self.act('talk_ask_send', {'id': talk_id})['error'])
        asked = self.act('talk_ask_send', {'id': talk_id, 'all': True})
        self.assertLess(len(asked['question']), 300)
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
        self.assertEqual(self.judged([('delete', 'add'), ('from the “Work”', 'to the “Work”')], gone), 'asked_wrong')
        self.assertEqual(self.judged([], gone), 'queued')

    def test_an_issue_is_what_was_said(self):
        base_ = {'kind': 'linear', 'account_id': 'lin', 'workspace': 'Acme', 'identifier': 'ENG-42', 'issue_id': 'i1', 'issue_title': 'Login fails', 'url': 'https://linear.app/x'}
        state, assign = {**base_, 'op': 'state', 'state': 'Done', 'state_id': 's1', 'revision': 'l1'}, {**base_, 'op': 'assign', 'assignee': 'Kim Vale', 'assignee_id': 'u1', 'revision': 'l2'}
        self.assertEqual(self.judged([('“Done”', '“In Progress”')], state), 'asked_wrong')
        self.assertEqual(self.judged([('ENG-42', 'E N G forty-two')], state), 'queued')
        self.assertEqual(self.judged([('Kim Vale', 'Tim Vale')], assign), 'asked_wrong')
        both = {**state, 'revision': 'l4'}, {**assign, 'revision': 'l5'}
        self.assertEqual(self.judged([('; and Assign ENG-42 to Kim Vale', '')], *both), 'asked_wrong')
        self.assertEqual(self.judged([('do these 2 together:', 'do these two together:')], *both), 'queued')
        new = {**base_, 'op': 'create', 'title': 'Login fails on Safari', 'team': 'Mobile', 'team_id': 't1', 'assignee': 'Kim Vale', 'assignee_id': 'u1', 'revision': 'l3'}
        self.assertEqual(self.judged([], new, read='Login fails on Safari.'), 'not_read')
        self.assertEqual(self.judged([], new, read='Login fails on Safari. Team: Mobile. Assignee: Kim Vale.'), 'queued')

    THREE = [{**EVENT, 'title': 'Viewing ' + street, 'start': '2027-01-%02dT15:00:00+01:00' % day, 'end': '2027-01-%02dT15:30:00+01:00' % day, 'revision': 'c%d' % day}
             for day, street in ((5, 'Elm Street'), (7, 'Oak Lane'), (12, 'Mill Road'))]

    def test_several_events_are_never_mixed_up(self):
        self.assertEqual(self.judged([('Elm Street', 'X'), ('Oak Lane', 'Elm Street'), ('X', 'Oak Lane')], *self.THREE), 'asked_wrong')
        self.assertEqual(self.judged([('add these 3', 'add these three'), ('January 5', 'January fifth'), ('3 to 3:30 pm', 'three to three-thirty p.m.')], *self.THREE), 'queued')

    def test_both_is_two(self):
        for owner in ('Both of them.', 'Yes, both.', 'Ja, allebei.'):
            self.assertEqual(self.judged([], *self.THREE, owner=owner), 'ask_again', owner)
        self.assertEqual(self.jobs(), [])
        self.assertEqual(self.judged([], *self.THREE[:2], owner='Both of them.'), 'queued')

    def test_what_follows_a_yes_over_an_okay_of_the_voice_counts(self):
        self.put(EVENT)
        talk_id = self.talk()
        self.say(talk_id, 'assistant', self.act('talk_ask_send', {'id': talk_id})['question'])
        for role, text in (('user', 'Yes'), ('assistant', 'Okay'), ('user', 'but not Sam')):
            self.say(talk_id, role, text)
        self.assertEqual(self.send(talk_id)['status'], 'ask_again')
        self.assertEqual(self.jobs(), [])

    def test_the_question_says_an_invitation_goes_by_email(self):
        self.put({**EVENT, 'guests': ['sam@example.com']})
        self.assertIn('send sam@example.com an invitation by email', self.act('talk_ask_send', {'id': self.talk()})['question'])

    def test_guests_are_named_and_more_than_five_wait_on_the_screen(self):
        off = {**EVENT, 'op': 'update', 'changed': ['removed'], 'guests': [], 'removed': ['sam@example.com'], 'was': {'title': EVENT['title'], 'when': '', 'guests': ['sam@example.com'], 'start': EVENT['start'], 'end': EVENT['end'], 'all_day': False}}
        self.assertEqual(self.judged([('and take sam@example.com off the guest list, with a cancellation by email', 'and send sam@example.com an invitation by email')], off), 'asked_wrong')
        self.assertEqual(self.judged([('sam@example.com', 'pam@example.com')], {**EVENT, 'guests': ['sam@example.com']}), 'asked_wrong')
        self.assertEqual(self.judged([], off), 'queued')
        self.put({**EVENT, 'revision': 'c6', 'guests': ['g%d@example.com' % n for n in range(6)]})
        asked = self.act('talk_ask_send', {'id': self.talk()})
        self.assertIn('more than 5 guests', asked['error'])

    def test_a_minus_left_out_is_another_question(self):
        self.assertEqual(self.judged([('−5', '5')], {**EVENT, 'notes': 'Check the samples at −5 °C.'}), 'asked_wrong')
        self.assertEqual(self.judged([('-5', '5')], {**EVENT, 'notes': 'Check the samples at -5 °C.'}), 'asked_wrong')
        self.assertEqual(self.judged([('-5', 'minus five')], {**EVENT, 'notes': 'Check the samples at -5 °C.'}), 'queued')

    def test_asked_again_unchanged_the_short_question_will_do(self):
        self.put(*self.THREE)
        talk_id = self.talk()
        full = self.act('talk_ask_send', {'id': talk_id, 'all': True})['question']
        self.assertEqual(self.answer(talk_id, full, 'Hm.')['status'], 'ask_again')
        self.assertEqual(self.act('talk_ask_send', {'id': talk_id, 'all': True})['question'], 'One more time: shall I add all 3 now?')
        self.assertEqual(self.answer(talk_id, 'Shall I add all 4 now?')['status'], 'asked_wrong')
        self.asked_at = self.clock + 600
        self.assertEqual(self.answer(talk_id, 'Shall I add all three now?', 'Hm.')['status'], 'ask_again')
        self.put(*self.THREE[:2], {**self.THREE[2], 'title': 'Viewing Hill Road', 'revision': 'c13'})   # one changed: all of it again
        self.assertIn('Hill Road', self.act('talk_ask_send', {'id': talk_id, 'all': True})['question'])
        self.act('talk_end', {'id': talk_id})
        self.put(*self.THREE)
        talk_id = self.talk()   # another talk, or not heard in full yet
        self.act('talk_ask_send', {'id': talk_id, 'all': True})
        self.assertEqual(self.act('talk_ask_send', {'id': talk_id, 'all': True})['question'], full)
        self.assertEqual(self.answer(talk_id, full, 'Hm.')['status'], 'ask_again')
        self.act('talk_ask_send', {'id': talk_id, 'all': True})
        self.assertEqual(self.answer(talk_id, 'One more time: shall I add all three now?')['status'], 'queued')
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

    def test_in_a_language_without_real_rounds_another_way_to_say_the_time_goes_to_the_screen(self):
        for change, owner, status in ((('von 15 Uhr bis 15 Uhr 30', 'von drei bis halb vier nachmittags'), 'Ja.', 'approve_on_screen'), (None, 'Ja, aber.', 'ask_again'), (None, 'Ja, bitte.', 'queued')):
            with self.subTest(owner=owner):
                self.put(EVENT)
                talk_id = self.talk()
                self.app._talk.get(talk_id)['languages'] = ['de']
                question = self.act('talk_ask_send', {'id': talk_id})['question']
                self.assertTrue(question.startswith('Soll ich „Viewing Elm Street“ in den Kalender „Work“ eintragen, Dienstag, 5. Januar'), question)
                said = question.replace(*change) if change else question
                got = self.answer(talk_id, said, owner)['status']
                if change:
                    self.assertNotEqual(said, question)
                    self.assertEqual(got, 'asked_wrong')
                    self.asked_at = self.clock + 600
                    got = self.answer(talk_id, said, owner)['status']
                self.assertEqual(got, status)
                self.assertEqual(len(self.jobs()), int(status == 'queued'))
                self.act('talk_end', {'id': talk_id})

    def test_the_same_moment_in_another_zone_is_said_in_the_owners_time(self):
        at_home, asked = {**EVENT, 'location': ''}, []
        for start, end in (('2027-01-05T15:00:00+01:00', '2027-01-05T15:30:00+01:00'), ('2027-01-05T14:00:00+00:00', '2027-01-05T14:30:00+00:00'), ('2027-01-05T19:00:00+05:00', '2027-01-05T19:30:00+05:00')):
            self.put({**at_home, 'start': start, 'end': end})
            talk_id = self.talk()
            asked.append((self.act('talk_ask_send', {'id': talk_id})['question'], self.details(talk_id)['steps'][0]['what'].partition(', and send')[0]))
            self.act('talk_end', {'id': talk_id})
        self.assertIn('from 3 to 3:30 pm', asked[0][0])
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


for case in (Steps, Truth, Yes):   # Api's own tests run in test_talk_live.py
    for name in [n for n in dir(base.Api) if n.startswith('test_') and n not in case.__dict__]:
        setattr(case, name, None)

del Steps, case, name

if __name__ == '__main__':
    unittest.main()
