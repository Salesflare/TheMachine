"""Talk's steps by voice: what the voice is told about a to-do is what is true, and what it may offer a clear yes does."""
import json
import unittest

import test_talk_live as base

a, t, SID = base.a, base.t, base.SID
MAIL = base.Api.DRAFT
EVENT = {'kind': 'calendar', 'op': 'create', 'account_id': 'cal', 'calendar_name': 'Work', 'title': 'Viewing Elm Street', 'all_day': False,
         'start': '2027-01-05T15:00:00+01:00', 'end': '2027-01-05T15:30:00+01:00', 'when': 'Tue, Jan 5, 2027, 15:00 to 15:30',
         'guests': ['sam@example.com'], 'revision': 'c1'}

INVITES = {'kind': 'finish', 'label': 'Send the invites', 'instructions': 'Press Send on each of the two events.', 'binding': 'none',
           'preview': 'Two dinners of 50 euros each, on May 3 and May 10 at 19:00, for sam@example.com and kim@example.com.', 'revision': 'f1'}


class Steps(base.Api):
    """On the same made-up Machine, with GPT-Live's spans left out: the rules are the same for both voices."""

    def put(self, *actions, status='prepared'):
        value = actions[0] if len(actions) == 1 else {'kind': 'menu', 'actions': list(actions)}
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET status=?,next_action=? WHERE id=?', (status, json.dumps(value) if actions else None, SID))

    def went(self, action, status='sent', at='2027-01-04T00:25:00+00:00'):
        with self.store.connect() as db:
            db.execute('INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) VALUES(?,?,?,?,?,?,?,?,?,?)',
                       ('j' + action['revision'], SID, action['revision'], json.dumps(action), status, at, at, 'x:' + action['revision'], 'dashboard', ''))

    def talk(self):
        return self.act('talk_start', {'suggestion_id': SID})['id']

    def details(self, talk_id):
        return self.act('talk_tool', {'id': talk_id, 'name': 'todo_details', 'args': {}})['output']

    def say(self, talk_id, role, text):
        self.act('talk_line', {'id': talk_id, 'role': role, 'text': text})

    def answer(self, talk_id, voice, owner='Yes.'):
        self.say(talk_id, 'assistant', voice)
        self.say(talk_id, 'user', owner)
        return self.act('talk_send', {'id': talk_id})


class Truth(Steps):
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

    def test_an_event_needs_its_day_and_who_it_invites_said(self):
        self.put(EVENT)
        for said, status in (('Shall I add it to your calendar?', 'not_read'),
                             ('Shall I add Viewing Elm Street on January 5th at 4, and invite sam at example dot com?', 'not_read'),
                             ('Zal ik de Viewing Elm Street op 5 januari om half vier toevoegen, en sam at example punt com uitnodigen?', 'not_read'),
                             ('Zal ik de Viewing Elm Street op dinsdag 5 januari om drie uur toevoegen, en sam at example punt com uitnodigen?', 'queued')):
            talk_id = self.talk()
            asked = self.act('talk_ask_send', {'id': talk_id})
            self.assertIn('invite', asked['question'])
            self.assertEqual(self.answer(talk_id, said)['status'], status, said)
            self.act('talk_end', {'id': talk_id})
        self.assertGreater(self.jobs()[0]['retry_at'], a.now())   # held for Undo like a send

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

    def test_a_last_step_that_binds_stays_on_the_screen(self):
        for change, why in (({'binding': 'payment'}, 'it costs money'), ({'binding': 'terms'}, 'accepts terms'), ({'label': 'Pay the invoice'}, 'it costs money'),
                            ({'label': 'Sign the lease'}, 'signs something'), ({'binding': None}, 'before The Machine could do a step like this by voice')):
            with self.subTest(change=change):
                self.put({k: v for k, v in {**INVITES, **change}.items() if v is not None})
                talk_id = self.talk()
                step = self.details(talk_id)['steps'][0]
                self.assertFalse(step['by_voice'])
                self.assertIn(why, step['why_not'])
                asked = self.act('talk_ask_send', {'id': talk_id})
                self.assertTrue(asked['on_screen'])
                self.assertIn(why, asked['error'])
                self.assertEqual(self.answer(talk_id, 'Send the invites?')['status'], 'not_asked')
                self.assertEqual(self.jobs(), [])
                self.act('talk_end', {'id': talk_id})

    def judged(self, said, *actions, owner='Yes.'):
        """The status of a yes after the voice asked about these steps in these words."""
        self.put(*actions)
        talk_id = self.talk()
        asked = self.act('talk_ask_send', {'id': talk_id, 'all': len(actions) > 1})
        self.assertIn('question', asked, asked)
        status = self.answer(talk_id, said or asked['question'], owner)['status']
        self.act('talk_end', {'id': talk_id})
        return status

    def test_an_event_is_what_was_said(self):
        there = {**EVENT, 'guests': [], 'location': 'Elm Street 12, Ghent'}
        for said, status in (('Add Viewing Elm Street on February 5th at three, at Elm Street 12 in Ghent?', 'not_read'),          # another month
                             ('Add Viewing Elm Street on January 5th from three to five, at Elm Street 12 in Ghent?', 'not_read'),   # a wrong end
                             ('Add Viewing on January 5th at three?', 'not_read'),                                                  # no place
                             ('Add Viewing Elm Street on January 5th from three to half past three, at Elm Street 12 in Ghent?', 'queued')):
            self.assertEqual(self.judged(said, there), status, said)

    def test_deleting_is_said(self):
        gone = {**EVENT, 'op': 'delete', 'guests': []}
        self.assertEqual(self.judged('Shall I add Viewing Elm Street on January 5th at three?', gone), 'not_read')
        self.assertEqual(self.judged('Zal ik Viewing Elm Street op 5 januari om drie uur verwijderen?', gone), 'queued')

    def test_an_issue_is_what_was_said(self):
        base_ = {'kind': 'linear', 'account_id': 'lin', 'workspace': 'Acme', 'identifier': 'ENG-42', 'issue_id': 'i1', 'issue_title': 'Login fails', 'url': 'https://linear.app/x'}
        state, assign = {**base_, 'op': 'state', 'state': 'Done', 'state_id': 's1', 'revision': 'l1'}, {**base_, 'op': 'assign', 'assignee': 'Kim Vale', 'assignee_id': 'u1', 'revision': 'l2'}
        self.assertEqual(self.judged('Move ENG 42 to In Progress?', state), 'not_read')
        self.assertEqual(self.judged('Move ENG 42 to Done?', state), 'queued')
        self.assertEqual(self.judged('Assign ENG 42 to Dana?', assign), 'not_read')
        both = {**state, 'revision': 'l4'}, {**assign, 'revision': 'l5'}
        self.assertEqual(self.judged('Assign ENG 42 to Kim?', *both), 'not_read')   # one of the two wasn't said
        self.assertEqual(self.judged('Move ENG 42 to Done, and assign it to Kim?', *both), 'queued')
        new = {**base_, 'op': 'create', 'title': 'Login fails on Safari', 'team': 'Mobile', 'team_id': 't1', 'assignee': 'Kim Vale', 'assignee_id': 'u1', 'revision': 'l3'}
        self.assertEqual(self.judged('Login fails on Safari. Shall I create it?', new), 'not_read')
        self.assertEqual(self.judged('Login fails on Safari. Team: Mobile. Assignee: Kim Vale. Shall I create it?', new), 'queued')

    def test_two_events_are_not_mixed_up(self):
        one, two = {**EVENT, 'guests': []}, {**EVENT, 'guests': [], 'title': 'Viewing Oak Lane', 'start': '2027-01-06T16:00:00+01:00', 'end': '2027-01-06T16:30:00+01:00', 'revision': 'c2'}
        self.assertEqual(self.judged('Add Viewing Elm Street on January 6th at four, and Viewing Oak Lane on January 5th at three?', one, two), 'not_read')
        self.assertEqual(self.judged('Add Viewing Elm Street on January 5th at three, and Viewing Oak Lane on the 6th at four?', one, two), 'queued')

    def test_three_events_as_heard_in_a_call(self):
        three = [{**EVENT, 'title': 'Viewing ' + street, 'start': '2027-01-%02dT15:00:00+01:00' % day, 'end': '2027-01-%02dT15:30:00+01:00' % day,
                  'when': 'Jan %d, 2027, 15:00 to 15:30' % day, 'revision': 'c%d' % day} for day, street in ((5, 'Elm Street'), (7, 'Oak Lane'), (12, 'Mill Road'))]
        said = ', '.join('%sadd “Viewing %s” on Work, January %s, twenty twenty-seven, three to three-thirty, and invite sam at example dot com' % x
                         for x in (('', 'Elm Street', 'fifth'), ('', 'Oak Lane', 'seventh'), ('and ', 'Mill Road', 'twelfth')))
        self.assertEqual(self.judged('Do these three together? ' + said + '?', *three), 'queued')

    def test_just_that_one_is_a_new_choice(self):
        one, two = {**EVENT, 'guests': []}, {**EVENT, 'guests': [], 'title': 'Viewing Oak Lane', 'revision': 'c2'}
        for owner in ('Yes, just that one.', 'Yes, only the first.', 'Ja, alleen die ene.', 'Yes, the last one.'):
            self.assertEqual(self.judged('', one, two, owner=owner), 'some', owner)
        self.assertEqual(self.jobs(), [])
        self.assertEqual(self.judged('', one, two, owner='Yes, just do it.'), 'queued')

    def test_a_yes_to_another_question_is_no_yes(self):
        self.put({**EVENT, 'guests': []})
        talk_id = self.talk()
        asked = self.act('talk_ask_send', {'id': talk_id})['question']
        self.say(talk_id, 'assistant', asked)
        self.say(talk_id, 'user', 'Can you say that again?')
        self.assertEqual(self.answer(talk_id, 'Shall I read it again?')['status'], 'unclear')
        self.assertEqual(self.answer(talk_id, 'Shall I read it again?')['status'], 'unclear')
        self.assertEqual(self.jobs(), [])
        self.assertEqual(self.answer(talk_id, asked + ' Shall I read it again?')['status'], 'unclear')
        self.assertEqual(self.answer(talk_id, asked)['status'], 'queued')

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
class LastStep(Steps):
    """A step The Machine takes itself (Send the invites, Submit…), by a yes in Talk: its own approval and its own run."""

    def ask(self, *actions, **args):
        self.put(*(actions or (INVITES,)))
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET early=1 WHERE id=?', (SID,))
        talk_id = self.talk()
        return talk_id, self.act('talk_ask_send', {'id': talk_id, **args})

    def yes(self):
        talk_id, asked = self.ask()
        return talk_id, self.answer(talk_id, INVITES['preview'] + ' ' + asked['question'])

    def jobs(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM action_jobs ORDER BY created_at')]

    def row(self, table, where='suggestion_id'):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM %s WHERE %s=?' % (table, where), (SID,)).fetchone() or {})

    def early(self):
        with self.store.connect() as db:
            return db.execute('SELECT early,status FROM suggestions WHERE id=?', (SID,)).fetchone()

    def finished(self, status, state='', body=''):
        job = self.jobs()[0]
        payload = {**json.loads(job['payload']), **({'finish_result': {'state': state, 'body': body}} if state else {})}
        with self.store.connect() as db:
            db.execute('UPDATE action_jobs SET status=?,payload=?,retry_at=NULL WHERE id=?', (status, json.dumps(payload), job['id']))

    def test_it_says_all_of_it_then_a_clear_yes_starts_its_own_run(self):
        talk_id, asked = self.ask()
        self.assertEqual(asked['draft']['text'], INVITES['preview'])
        for part in ('Send the invites', 'sam', 'kim'):
            self.assertIn(part, asked['question'])
        self.assertTrue(asked['does'])
        done = self.answer(talk_id, INVITES['preview'] + ' ' + asked['question'])
        self.assertEqual((done['status'], done['does']), ('queued', True))
        job = self.jobs()[0]
        self.assertEqual((job['status'], job['source'], json.loads(job['payload'])['revision']), ('local_preparation', 'voice', 'f1'))
        self.assertGreater(job['retry_at'], a.now())
        run = self.row('preparations')
        self.assertEqual((run['action_id'], run['status'], run['retry_at']), (job['id'], 'queued', job['retry_at']))
        self.assertEqual(tuple(self.early()), (0, 'accepted'))   # out of the prepared-ahead queue with the same yes
        status = self.act('talk_tool', {'id': talk_id, 'name': 'send_status', 'args': {'id': SID}})['output']
        self.assertEqual(status['state'], 'waiting')
        self.assertIn('Not started yet', status['say'])

    def test_only_a_clear_yes_to_all_of_it(self):
        for voice, owner, status in ((None, 'Yes, but not Kim.', 'unclear'), (None, 'No.', 'no'), (None, 'Hm.', 'unclear'), ('', 'Yes.', 'not_read'),
                                     ('Two dinners of 50 euros each, on May 3 at 19:00, for sam@example.com and kim@example.com.', 'Yes.', 'not_read')):
            with self.subTest(voice=voice, owner=owner):
                talk_id, asked = self.ask()
                self.assertEqual(self.answer(talk_id, (INVITES['preview'] if voice is None else voice) + ' ' + asked['question'], owner)['status'], status)
                self.assertEqual(self.jobs(), [])
                self.act('talk_end', {'id': talk_id})

    def test_a_step_that_changed_after_the_question_is_not_done(self):
        for change in ({'instructions': 'Press Send, also for the third event.'}, {'binding': 'payment'}, {'url': 'https://other.example/'}):
            with self.subTest(change=change):
                talk_id, asked = self.ask()
                self.put({**INVITES, **change})
                self.assertEqual(self.answer(talk_id, INVITES['preview'] + ' ' + asked['question'])['status'], 'changed')
                self.assertEqual(self.jobs(), [])
                self.act('talk_end', {'id': talk_id})

    def test_undo_takes_it_back_and_a_new_yes_works(self):
        talk_id, done = self.yes()
        self.act('talk_undo', {'suggestion_id': SID, 'approval_id': done['approval_id']})
        self.assertEqual((self.jobs()[0]['status'], self.early()['status']), ('cancelled', 'prepared'))
        self.assertNotIn(self.row('preparations')['status'], ('queued', 'running'))
        self.assertIn('canceled', self.act('talk_tool', {'id': talk_id, 'name': 'send_status', 'args': {'id': SID}})['output']['say'])
        asked = self.act('talk_ask_send', {'id': talk_id})
        self.assertEqual(self.answer(talk_id, INVITES['preview'] + ' ' + asked['question'])['status'], 'queued')
        self.assertEqual(self.jobs()[-1]['status'], 'local_preparation')

    def test_snoozing_or_closing_drops_the_yes(self):
        for choice, more in (('snooze', {'snooze_option': '1w', 'snooze_said': True}), ('complete', {}), ('reject', {})):
            with self.subTest(choice=choice):
                with self.store.connect() as db:
                    for table in ('action_jobs', 'preparations'):
                        db.execute('DELETE FROM %s WHERE suggestion_id=?' % table, (SID,))
                talk_id, _ = self.yes()
                self.act('decide', {'suggestion_id': SID, 'choice': choice, 'feedback': '', 'decision_id': 'd-' + choice, **more})
                self.assertEqual(self.jobs()[0]['status'], 'cancelled')
                self.assertNotIn(self.row('preparations')['status'], ('queued', 'running'))
                self.act('talk_end', {'id': talk_id})

    def test_how_it_went_is_told_as_it_is(self):
        talk_id, done = self.yes()
        status = lambda: self.act('talk_tool', {'id': talk_id, 'name': 'send_status', 'args': {'id': SID, 'approval_id': done['approval_id']}})['output']  # noqa: E731
        for job, state, body, told, words in (('local_preparation', '', '', 'sending', 'isn’t done yet'), ('needs_input', 'not_performed', 'The page was closed.', 'failed', 'The page was closed.'),
                                              ('finish_uncertain', 'uncertain', 'The page froze.', 'unsure', 'can’t be confirmed'), ('done', 'completed', 'Both sent.', 'sent', 'It went through')):
            self.finished(job, state, body)
            out = status()
            self.assertEqual(out['state'], told)
            self.assertIn(words, out['say'])
        self.assertNotIn('Sent to', status()['say'])

    def test_an_earlier_try_that_may_have_gone_through_is_said_first(self):
        talk_id, _ = self.yes()
        self.finished('finish_uncertain', 'uncertain', 'The page froze.')
        self.put(INVITES)
        self.assertIn('earlier try', self.details(talk_id)['steps'][0]['earlier_try'])
        asked = self.act('talk_ask_send', {'id': talk_id})
        self.assertTrue(asked['question'].startswith('An earlier try may have gone through already'))
        self.assertEqual(self.answer(talk_id, INVITES['preview'] + ' Send the invites?')['status'], 'not_read')   # the doubt left out
        asked = self.act('talk_ask_send', {'id': talk_id})
        heard = self.answer(talk_id, asked['draft']['text'] + ' ' + asked['question'])
        self.assertEqual(heard['status'], 'queued', heard)
        self.assertEqual(self.jobs()[0]['status'], 'local_preparation')
        self.assertEqual(json.loads(self.jobs()[0]['payload'])['finish_result']['state'], 'uncertain')   # so its run checks first

    def test_it_never_goes_along_with_others_under_one_yes(self):
        talk_id, asked = self.ask(MAIL, INVITES, all=True)
        self.assertNotIn('Send the invites', asked['question'])
        self.assertIn('a yes of its own', asked['skipped'][0]['why'])
        self.act('talk_end', {'id': talk_id})

    def test_its_text_on_screen_never_counts_as_read(self):
        self.ask()
        self.assertEqual(self.act('draft_seen', {'suggestion_id': SID, 'revision': 'f1', 'body': INVITES['preview']}), {'ok': False})


del Steps, case, name

if __name__ == '__main__':
    unittest.main()
