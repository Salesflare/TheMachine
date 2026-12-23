"""Talk's steps by voice: what the voice is told about a to-do is what is true, and what it may offer a clear yes does."""
import json
import unittest

import test_talk_live as base

a, t, SID = base.a, base.t, base.SID
MAIL = base.Api.DRAFT
EVENT = {'kind': 'calendar', 'op': 'create', 'account_id': 'cal', 'calendar_name': 'Work', 'title': 'Viewing Elm Street', 'all_day': False,
         'start': '2027-01-05T15:00:00+01:00', 'end': '2027-01-05T15:30:00+01:00', 'when': 'Tue, Jan 5, 2027, 15:00 to 15:30',
         'guests': ['sam@example.com'], 'revision': 'c1'}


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

    def test_a_last_step_is_read_out_and_starts_without_a_wait(self):
        self.put({'kind': 'finish', 'label': 'Submit the form', 'instructions': 'Press submit.', 'preview': 'Parking permit for 2027, 120 euros.',
                  'revision': 'f1'})
        talk_id = self.talk()
        asked = self.act('talk_ask_send', {'id': talk_id})
        self.assertEqual(asked['draft']['text'], 'Parking permit for 2027, 120 euros.')
        self.assertEqual(self.answer(talk_id, asked['question'])['status'], 'not_read')   # the amount wasn't said
        asked = self.act('talk_ask_send', {'id': talk_id})
        done = self.answer(talk_id, asked['draft']['text'] + ' ' + asked['question'])
        self.assertEqual(done['status'], 'started')
        self.assertNotIn('done', done['say'].split('.')[0].lower())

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
