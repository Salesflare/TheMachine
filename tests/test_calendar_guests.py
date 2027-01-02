"""machine/sending/calendar_guests.py: a to-do invites only people whose address is certain, and only after the owner's own approval.
Made-up people, no provider."""
import datetime as dt
import json
import time
import unittest

import test_calendar_writes as tcw
import test_preparation as p
import next_actions
import timeutil
from machine.sending import calendar_guests as cg, calendar_writes as cw
from machine.graph import core as graph
from machine.runs import run_record
from machine.sources import calendar
from machine.store import main_chat, row_sides

NOW = dt.datetime(2026, 12, 20, tzinfo=dt.UTC)
EVENT = {'kind': 'calendar', 'op': 'create', 'calendar': 'cal', 'title': 'Offsite', 'start': '2027-01-05T15:00:00+01:00', 'end': '2027-01-05T15:30:00+01:00'}


class Certain(unittest.TestCase):
    setUp = p.Preparation.setUp
    job = p.Preparation.job
    accept = p.Preparation.accept

    def person(self, node, name, *addresses, on=False, strength=1, **info):
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,?,1,?)", (node, name, strength, json.dumps({'identifiers': ['email:' + a for a in addresses], **info})))
            if on:
                event = json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])[0]
                db.execute("INSERT INTO graph_events(node_id,event_id,at,direct) VALUES(?,?,'2026-12-01',1)", (node, event))

    def headers(self, **metadata):
        with self.store.connect() as db:
            event = json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])[0]
            kept = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (event,)).fetchone()[0])
            db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**kept, **metadata}), event))

    def check(self, address, typed='', aloud=''):
        with self.store.connect() as db:
            return cg.certain(db, db.execute('SELECT event_ids FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0], [address], typed, aloud)[address]

    def who(self, *guests, typed='', aloud='', personal=True, questions=()):
        """The addresses these guests stand for, or the question to ask."""
        with self.store.connect() as db:
            found, _, asks, gone = cg.resolve(db, db.execute('SELECT event_ids FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0], guests, typed, aloud,
                                        questions=questions, close=graph.closeness, personal=personal, mine=('owner@example.com',))
        return asks or [f'no: {g}' for g in gone] or list(found.values())

    def refused(self, address, why, **said):
        with self.assertRaisesRegex(ValueError, why):
            self.check(address, **said)

    def test_the_to_dos_own_people_and_what_the_owner_typed(self):
        self.headers(**{'from': 'Dana Reed <dana@acme.example>', 'to': 'owner@example.com', 'cc': 'Lee <lee@acme.example>'})
        self.assertEqual((self.check('dana@acme.example'), self.check('lee@acme.example')), ('Dana Reed', 'Lee'))
        self.refused('kim@acme.example', 'no address the owner gave')
        self.assertEqual(self.check('kim@acme.example', typed='Invite kim@acme.example too.'), '')
        self.refused('kim@acme.example', 'no address the owner gave', aloud='Invite kim@acme.example too.')   # heard, so not certain

    def test_somebody_with_two_addresses_is_never_asked_which(self):
        self.person('n1', 'Dana Reed', 'dana@acme.example', 'dana@home.example', on=True)
        self.assertEqual(self.check('dana@acme.example'), 'Dana Reed')   # one person: either is theirs
        self.headers(**{'from': 'dana@home.example'})   # the one this is about
        self.assertEqual(self.who('Dana'), ['dana@home.example'])
        self.assertEqual(self.who('Dana', typed='Invite Dana, use dana@acme.example'), ['dana@acme.example'])

    def test_two_addresses_of_one_name_are_asked(self):
        self.headers(**{'from': 'Sam Lee <sam@acme.example>', 'cc': 'Sam LEE <sam@home.example>, Dana Reed <dana@acme.example>'})
        self.refused('sam@acme.example', 'which address of Sam Lee is right: sam@acme.example or sam@home.example')
        self.assertEqual(self.check('sam@home.example', typed='use sam@home.example'), 'Sam LEE')
        self.assertEqual(self.check('dana@acme.example'), 'Dana Reed')

    def meeting(self, *guests, mine=True):
        """An event on the owner's calendar with these guests, synced; its events id."""
        times = {k: {'dateTime': EVENT[k]} for k in ('start', 'end')}
        event = calendar.calendar_event(tcw.OWN, tcw.raw('off', 'Offsite', **times, organizer={'email': 'owner@example.com', 'self': mine},
                                                         attendees=[{'email': a, 'displayName': n} for n, a in guests]), 'Europe/Brussels')
        self.store.commit_page('cal', {}, [event])
        with self.store.connect() as db:
            return db.execute("SELECT id FROM events WHERE source_id='off'").fetchone()[0]

    def test_two_guests_of_one_name_on_the_event_are_asked(self):
        self.headers(**{'from': 'Sam Lee <sam@third.example>'})
        event = self.meeting(('Sam Lee', 'sam@acme.example'), ('Sam Lee', 'sam@home.example'), ('Kim', 'kim@acme.example'))
        change = {'kind': 'calendar', 'op': 'update', 'event': event}
        def check(typed='', **who):
            with self.store.connect() as db:
                return cg.check(db, self.sid, '[]', [{**change, **who}], calendar.calendar_write_events(db, [event]), (), ('chat-talk-',), typed)
        with self.assertRaisesRegex(ValueError, 'sam@acme.example, sam@home.example. Ask the owner which one to take off'):
            check(remove_guests=['sam@acme.example'])
        self.assertEqual(check('take sam@acme.example off', remove_guests=['sam@acme.example']), {})
        self.assertEqual(check(remove_guests=['kim@acme.example']), {})
        self.person('n1', 'Sam Lee', 'sam@third.example')
        with self.assertRaisesRegex(ValueError, 'which address of Sam Lee'):
            check('Invite Sam Lee', guests=['sam@third.example'])
        self.assertEqual(check(remove_guests=['Kim']), {})
        with self.assertRaisesRegex(ValueError, 'who Sam is on that event'):
            check(remove_guests=['Sam'])

    def test_an_event_that_is_there_gets_the_missing_guest_instead(self):
        self.headers(**{'from': 'Dana Reed <dana@acme.example>', 'cc': 'Sam Lee <sam@acme.example>'})
        event = self.meeting(('Sam Lee', 'sam@acme.example'))
        with self.assertRaisesRegex(ValueError, "there already \\(events id %d\\), with sam@acme.example. Offer no second one; .*'update', event %d, guests \\[\"dana@acme.example\"\\]" % (event, event)):
            self.saved(guests=['dana@acme.example', 'sam@acme.example'])

    def test_somebody_elses_event_is_no_second_one_either(self):
        self.headers(**{'from': 'Sam Lee <sam@acme.example>'})
        self.meeting(('Sam Lee', 'sam@acme.example'), mine=False)
        with self.assertRaisesRegex(ValueError, 'someone else organizes it'):
            self.saved(guests=['sam@acme.example'])

    def test_a_name_the_owner_said_has_to_be_one_person(self):
        self.person('n1', 'Zoë Vale', 'zoe@acme.example')
        self.refused('zoe@acme.example', 'should Zoë Vale be invited too')
        self.assertEqual(self.check('zoe@acme.example', aloud='Invite Zoe as well.'), 'Zoë Vale')
        self.person('n2', 'Zoë Hart')   # without an address, so nobody to invite
        self.assertEqual(self.check('zoe@acme.example', aloud='Invite Zoe as well.'), 'Zoë Vale')
        self.person('n3', 'Zoë Lind', 'zoe@lind.example')
        self.refused('zoe@acme.example', 'which one do they mean: Zoë Vale or Zoë Lind', aloud='Invite Zoe as well.')
        self.assertEqual(self.check('zoe@acme.example', typed='Invite Zoë Vale.'), 'Zoë Vale')

    def test_first_names_many_people_share(self):
        self.person('p1', 'Kim Vale', 'kim@home.example', role='partner', side='personal', side_why='owner')
        self.person('p2', 'Kim Reed')
        self.assertEqual(self.who('Kim', aloud='invite Kim'), ['kim@home.example'])   # 2 of that name, one without an address
        self.person('d1', 'Helena', 'helena@home.example', role='daughter')
        self.person('h2', 'Helena Lind', 'helena@lind.example')
        self.person('h3', 'Helena Moss')
        self.assertEqual(self.who('Helena', aloud='invite Helena'), ['helena@home.example'])   # 3: family first
        self.assertEqual(self.who('Helena', aloud='invite Helena', personal=False), ['which one do they mean: Helena (daughter) or Helena Lind?'])
        self.assertEqual(self.who('Helena', aloud='invite my daughter', personal=False), ['helena@home.example'])
        self.assertEqual(self.who('h2', typed='Invite Helena Lind'), ['helena@lind.example'])
        for n in range(11):
            self.person(f's{n}', f'Sam Number{n}', f'sam{n}@acme.example', strength=0.2, org='org:acme.example')
        self.assertIn('Sam Number0 (acme.example) or Sam Number1', self.who('Sam', typed='Invite Sam')[0])
        self.person('s99', 'Sam Close', 'sam@close.example', strength=9)
        self.assertEqual(self.who('Sam', typed='Invite Sam'), ['sam@close.example'])   # far ahead
        self.person('s98', 'Sam Regular', 'sam@regular.example', strength=2)
        self.assertIn('which one', self.who('Sam', typed='Invite Sam')[0])
        self.assertEqual(self.who('Sam', typed='Invite Sam. Sam Regular.'), ['sam@regular.example'])
        self.assertEqual(self.who('s98', typed='Invite Sam, the Regular one'), ['sam@regular.example'])

    def test_family_without_an_address_is_never_swapped_for_a_stranger(self):
        self.person('d1', 'Helena', role='daughter')
        self.person('h2', 'Helena Lind', 'helena@lind.example')
        self.assertEqual(self.who('Helena', aloud='invite Helena'), ['which one do they mean: Helena (daughter) or Helena Lind?'])
        self.assertIn("what is Helena (daughter)'s email address", self.who('Helena', aloud='invite my daughter')[0])

    def test_two_cousins_of_one_name(self):
        self.person('c1', 'Robin Vale', 'robin@vale.example', role='cousin')
        self.person('c2', 'Robin Hart', 'robin@hart.example', role='neef')
        self.assertEqual(self.who('Robin', typed='Invite my cousin Robin'), ['which one do they mean: Robin Vale (cousin) or Robin Hart (neef)?'])
        self.assertEqual(self.who('Robin Hart', typed='Invite my cousin Robin\nHart'), ['robin@hart.example'])

    def test_what_somebody_is_to_the_owner_in_any_language(self):
        self.person('p1', 'Kim Vale', 'kim@home.example', role='wife')
        self.person('d1', 'Helena Vale', 'helena@home.example', role='daughter')
        self.person('x1', 'Dana Reed', 'dana@acme.example', role='business partner')
        for partner, daughter in (('my wife', 'my daughter'), ('mijn vrouw', 'mijn oudste dochter'), ('ma femme', 'ma fille'), ('minha mulher', 'a minha filha'), ('meine Frau', 'meiner Tochter')):
            with self.subTest(partner):
                self.assertEqual(self.who(partner, daughter, aloud=f'{partner}, {daughter}'), ['kim@home.example', 'helena@home.example'])
                self.assertEqual(self.who('p1', 'Helena', aloud=f'{partner}, {daughter}'), ['kim@home.example', 'helena@home.example'])
        self.assertIn('should Kim Vale (wife) be invited too', self.who('my wife', typed="My brother's wife says hi")[0])

    def test_a_name_that_was_heard_as_one_like_it(self):
        self.person('d1', 'Helena Vale', 'helena@home.example', role='daughter')
        for given in ('Elena', 'Helena', 'd1'):
            self.assertEqual(self.who(given, aloud='invite Elena as well'), ['do they mean Helena Vale (daughter)?'])
            self.assertEqual(self.who(given, aloud='invite my daughter Elena'), ['helena@home.example'])
            self.assertEqual(self.who(given, aloud='invite Elena as well', questions=['Should I use Helena?']), ['helena@home.example'])
        self.person('e1', 'Elena Ruiz', 'elena@acme.example')
        self.assertEqual(self.who('Elena', aloud='invite Elena as well'), ['which one do they mean: Helena Vale (daughter) or Elena Ruiz?'])
        self.assertEqual(self.who('Elena', typed='Invite Elena'), ['elena@acme.example'])   # typed, so not misheard

    def test_a_yes_counts_for_one_person_only(self):
        self.person('d1', 'Helena Vale', 'helena@home.example')
        self.person('k1', 'Kim Reed', 'kim@home.example')
        for question, counts in (('Should I use Helena?', True), ('Should I invite Helena Vale from Acme?', True), ('Shall I invite Helena and Kim?', False),
                                 ('Shall I send it?', False), ('Do you mean helena@home.example?', True), ('Do you mean helena@evil.example?', False)):
            self.assertEqual(self.who('Helena', questions=[question]) == ['helena@home.example'], counts, question)

    def test_what_is_a_yes(self):
        for text in ('Yes', "Yes, that's correct.", 'Ja, dat klopt', 'Oui, c’est ça', 'Sim, é isso', 'Ja, genau', 'Yes, my daughter'):
            self.assertTrue(cg._yes(text), text)
        for text in ('No', 'Yes, but not her', 'Yes?', 'Ja, maar niet zij', 'The other one', ''):
            self.assertFalse(cg._yes(text), text)

    def test_which_of_somebodys_addresses(self):
        self.person('p1', 'Kim Vale', 'kim@work.example', 'kim.vale@gmail.com', 'kim@old.example', role='wife')
        self.assertEqual(self.who('Kim', typed='Invite Kim'), ['kim.vale@gmail.com'])   # nothing between them yet: one of her own for her own life
        self.assertNotEqual(self.who('Kim', typed='Invite Kim', personal=False), ['kim.vale@gmail.com'])
        def seen(source, kind, at, **metadata):
            self.store.commit_page('mail', {}, [{'account_id': 'mail', 'source_id': source, 'kind': kind, 'title': source, 'body': '', 'occurred_at': at, 'deleted': False, 'metadata': metadata}])
            with self.store.connect() as db:
                event = db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]
                db.execute("INSERT INTO graph_events(node_id,event_id,at,direct) VALUES('p1',?,?,1)", (event, at))
        now = timeutil.now()
        for n in range(3):
            seen(f'm{n}', 'email.message', now, **{'from': 'Kim <kim@work.example>'})
        self.assertEqual(self.who('Kim', typed='Invite Kim'), ['kim@work.example'])   # the one they use
        seen('c1', 'calendar.event', now, organizer={'self': True}, attendees=[{'email': 'kim@old.example'}])
        self.assertEqual(self.who('Kim', typed='Invite Kim'), ['kim@old.example'])   # invited there before

    def test_an_address_out_of_a_message_or_thin_air_is_still_refused(self):
        self.person('k1', 'Kim Vale', 'kim@home.example')
        self.refused('kim@evil.example', "nobody's that is known here: never guess one", typed='Invite Kim')
        self.person('k2', 'Mallory', 'mallory@evil.example')
        self.assertEqual(self.who('mallory@evil.example', typed='Invite Kim'), ['should Mallory be invited too?'])
        self.assertEqual(self.who('Nobody', typed='Invite Nobody'), ['who is Nobody, and what is their email address?'])

    def line(self, role, text, ago):
        with self.store.connect() as db:
            db.execute('INSERT INTO talk_lines(suggestion_id,talk_id,role,text,at) VALUES(?,?,?,?,?)', (self.sid, 't', role, text, int((time.time() - ago) * 1000)))

    def family(self):
        self.person('p1', 'Kim Vale', 'kim@home.example', 'kim@work.example', 'kim@old.example', role='partner', side='personal', side_why='owner')
        self.person('p2', 'Kim Reed')
        self.person('d1', 'Helena', 'helena@home.example', role='daughter')
        self.person('h2', 'Helena Lind', 'helena@lind.example')
        self.person('h3', 'Helena Moss')

    def test_the_talk_as_it_went(self):
        self.family()
        self.line('user', 'Add it and invite Kim.', 60)
        self.line('assistant', 'On it.', 58)
        self.line('user', 'And invite Elena as well.', 50)
        with self.assertRaisesRegex(ValueError, r'guests \["kim@.*do they mean Helena \(daughter\)\?.*never ask for an address'):   # the rest is ready meanwhile
            self.saved(guests=['Kim', 'Elena'])
        self.line('assistant', 'Kim is on it. Should I use ', 40)
        self.line('assistant', 'Helena?', 39)
        self.line('user', "Yes, that's correct.", 35)
        action = self.again(guests=['Kim', 'Helena'])
        self.assertEqual(sorted(action['guest_names'].values()), ['Helena', 'Kim Vale'])
        self.assertEqual(action['guests'][1], 'helena@home.example')

    def test_the_same_in_the_to_dos_chat(self):
        self.family()
        self.store.decide(self.sid, 'other', 'Add it and invite Kim and Elena', 'chat-1', 'dashboard')
        self.assertEqual(self.asked('Kim', 'Elena'), ['do they mean Helena (daughter)?'])
        with self.store.connect() as db:
            run_record.ensure(db)
            db.execute("INSERT INTO run_turns(run_id,n,role,text,at,ref,suggestion_id) VALUES('r1',1,'reply','It is ready with Kim. Do you mean Helena, your daughter?',?,'x',?)", (timeutil.now(), self.sid))
        time.sleep(0.01)
        self.store.decide(self.sid, 'other', 'yes', 'chat-2', 'dashboard')
        self.assertEqual(self.asked('Kim', 'Helena'), [])

    def test_the_same_in_chat(self):
        self.family()
        with self.store.connect() as db:
            main_chat.ensure(db)
            main_chat.add(db, 'o1', 'owner', 'Add it and invite Kim and Elena', suggestion_id=self.sid)
            self.assertEqual(self.asked('Kim', 'Elena', db=db), ['do they mean Helena (daughter)?'])
            main_chat.add(db, 'm1', 'machine', 'Kim is invited. Do you mean Helena?', suggestion_id=self.sid)
        time.sleep(0.01)
        self.store.decide(self.sid, 'other', 'Ja, dat klopt', 'chat-2', 'dashboard')
        self.assertEqual(self.asked('Kim', 'Helena'), [])

    def asked(self, *guests, db=None):
        if db is None:
            with self.store.connect() as db:
                return self.asked(*guests, db=db)
        lines = cg.owner_lines(cg.told(db, self.sid, ('chat-talk-',)), cg.answered(db, self.sid, ('chat-talk-',)))
        _, _, asks, gone = cg.resolve(db, '[]', guests, lines=lines, close=graph.closeness, personal=True)
        return asks + [f'no: {g}' for g in gone]

    def test_the_latest_words_win(self):
        for n, name in (('a1', 'Anna Reed'), ('b1', 'Ben Hart'), ('d1', 'Dana Moss')):
            self.person(n, name, f'{n}@home.example')
        for words, out in (('No, only Anna, not Ben', 'Ben'), ('Only Anna', 'Ben'), ('Not Ben', 'Ben'), ('Leave Ben out', 'Ben'), ('without b1@home.example please', 'Ben Hart'), ('Toch niet Ben', 'Ben'), ('alleen Anna', 'Ben'),
                           ('ohne Ben', 'Ben'), ('sans Ben', 'Ben'), ('sem o Ben', 'Ben'), ("don't forget Ben", None), ('not only Anna', None), ('niet alleen Anna', None), ('not Ben but Anna', 'Ben'), ('no sábado, Ben', None)):
            with self.subTest(words):
                got = self.who('Anna', 'Ben', typed=f'Invite Anna and Ben\n{words}')
                self.assertEqual(got, [f'no: {out}'] if out else ['a1@home.example', 'b1@home.example'])
        self.assertEqual(self.who('b1@home.example', typed='Invite Anna and Ben. Not Ben.'), ['no: Ben Hart'])
        self.assertEqual(self.who('Ben', typed='Invite Anna and Ben. Not Ben. Oh, Ben can come too.'), ['b1@home.example'])
        self.headers(**{'from': 'Ben Hart <b1@home.example>'})   # also somebody of the to-do itself
        self.assertEqual(self.who('b1@home.example', typed='Invite only Anna'), ['no: Ben Hart'])
        self.assertEqual(self.who('b1@home.example', typed='Add it'), ['b1@home.example'])

    def test_a_yes_to_something_else_invites_nobody(self):
        self.person('a1', 'Anna Reed', 'anna@home.example')
        self.person('a2', 'Anna Smith', 'anna@smith.example')
        for question, asks in (('Did Anna send the agenda?', True), ('Should I invite Anna Reed or Anna Smith?', True), ('Should I invite Anna Reed? It is at 8.', True), ("Should I use Anna Reed's contact?", False)):
            with self.subTest(question), self.store.connect() as db:
                db.execute('DELETE FROM talk_lines')
            self.line('assistant', question, 20)
            self.line('user', 'Yes', 10)
            self.assertEqual(bool(self.asked('a1')), asks, question)

    def test_what_they_said_goes_before_who_is_on_the_to_do(self):
        self.headers(**{'from': 'Anna Smith <anna@smith.example>'})
        self.person('a2', 'Anna Smith', 'anna@smith.example', on=True)
        self.person('a1', 'Anna Reed', 'anna@home.example', role='daughter')
        self.assertEqual(self.who('my daughter Anna', typed='Invite my daughter Anna'), ['anna@home.example'])
        self.assertEqual(self.who('Anna', typed='Invite my daughter Anna'), ['anna@home.example'])
        self.assertEqual(self.who('anna@smith.example', typed='Invite my daughter Anna'), ['do they mean Anna Reed (daughter)?'])
        self.assertEqual(self.who('Anna', typed='Invite Anna'), ['anna@smith.example'])

    def test_somebody_close_without_an_address_is_asked(self):
        self.person('a1', 'Anna Reed', strength=5)
        self.person('a2', 'Anna Smith', 'anna@smith.example', strength=0.4)
        self.assertEqual(self.who('Anna', typed='Invite Anna'), ['which one do they mean: Anna Reed or Anna Smith?'])
        self.assertIn("what is Anna Reed's email address", self.who('Anna', typed='Invite Anna Reed')[0])

    def test_without_a_graph_yet(self):
        self.headers(**{'from': 'Dana Reed <dana@acme.example>'})
        with self.store.connect() as db:
            db.execute('DROP TABLE graph_nodes')
        self.assertEqual(self.who('kim@acme.example', 'Dana', typed='Invite kim@acme.example'), ['kim@acme.example', 'dana@acme.example'])
        self.assertEqual(self.who('Kim', typed='Invite Kim'), ['who is Kim, and what is their email address?'])

    def test_what_came_through_talk_is_not_the_owners_own_words(self):
        self.store.decide(self.sid, 'other', 'Invite kim@acme.example', 'chat-talk-1', 'dashboard')
        self.store.decide(self.sid, 'other', 'Invite lee@acme.example', 'chat-1', 'dashboard')
        with self.store.connect() as db:
            db.execute("INSERT INTO talk_lines(suggestion_id,talk_id,role,text,at) VALUES('other','t','user','Ask Kim along',?)", (int(time.time() * 1000) - 5000,))
            typed, aloud = ('\n'.join(t for _, t, heard, _ in cg.told(db, self.sid, ('chat-talk-',)) if heard is x) for x in (False, True))
        self.assertIn('lee@acme.example', typed)
        self.assertNotIn('kim@', typed + aloud)
        self.assertIn('Ask Kim along', aloud)

    def saved(self, **extra):
        self.app.config = tcw.CONFIG
        self.accept();self.app.preparation_step(lambda r: {'status': 'admitted'})
        return self.again(**extra)

    def again(self, **extra):
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready to add it.', 'next_actions': [{**EVENT, **extra}], 'outcome': 'needs_you', 'needs': 'Add it'})
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
            return next_actions.actions(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])[0]

    def test_from_the_to_do_to_one_invitation(self):
        self.headers(**{'from': 'Dana Reed <dana@acme.example>'})
        with self.assertRaisesRegex(ValueError, 'never guess one'):
            self.saved(guests=['kim@acme.example'])
        action = self.saved(guests=['dana@acme.example'])
        self.assertEqual((action['guests'], action['guest_names'], next_actions.label(action)), (['dana@acme.example'], {'dana@acme.example': 'Dana Reed'}, 'Add and invite Dana'))
        for source in ('assistant', 'auto', 'ai:c1'):   # nobody but the owner approves an invitation
            with self.assertRaisesRegex(ValueError, 'Inviting people waits'):
                self.store.confirm_action(self.sid, action['revision'], 'x-' + source, source)
        google = tcw.FakeGoogle()
        transport = next_actions.ActionTransport(None, None, calendar=google.transport())
        with tcw.granted(google):
            self.assertIsNone(self.app.action_step(transport))
            self.app.action('confirm_action', {'suggestion_id': self.sid, 'revision': action['revision'], 'approval_id': 'tap'}, owner_dashboard=True)
            self.assertEqual(self.app.action_step(transport), 'sent')
            self.assertIsNone(self.app.action_step(transport))
        [(method, params, payload, _)] = google.writes
        self.assertEqual((method, params['sendUpdates'], payload['attendees']), ('calendar.events.insert', 'all', [{'email': 'dana@acme.example'}]))

    def test_invite_somebody_too_in_words_on_an_event_from_a_chat(self):
        """A step made without a run (machine/app/plan_todos.py): the owner asks for somebody the Graph knows, and the next run saves it."""
        self.app.config = self.store.config = tcw.CONFIG
        self.person('n1', 'Kim Vale', 'kim@home.example')
        with self.store.connect() as db:
            made = self.store.code_draft(self.sid, next_actions.validate(EVENT, tcw.CONFIG, ['cal']))
        self.assertTrue(made)
        self.store.decide(self.sid, 'other', 'invite Kim too', 'chat-1', 'dashboard')
        self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Kim is on it.', 'next_actions': [{**EVENT, 'guests': ['kim@home.example']}], 'outcome': 'needs_you', 'needs': 'Add it', 'note_kind': 'new_ask'})
        with self.store.connect() as db:
            action = next_actions.actions(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])[0]
        self.assertEqual((action['guests'], action['guest_names'], next_actions.label(action)), (['kim@home.example'], {'kim@home.example': 'Kim Vale'}, 'Add and invite Kim'))

    def test_my_partner_is_who_the_owner_said_it_is(self):
        self.person('n1', 'Kim Vale', 'kim@home.example')
        self.refused('kim@home.example', 'should Kim Vale be invited too', typed='invite my girlfriend too')
        self.role('n1', 'girlfriend')
        self.assertEqual(self.check('kim@home.example', typed='invite my girlfriend too'), 'Kim Vale')
        self.person('n2', 'Lou Hart', 'lou@home.example')
        self.role('n2', 'wife')   # two: nobody can tell
        self.refused('kim@home.example', 'which one do they mean: Kim Vale .girlfriend. or Lou Hart .wife.', typed='invite my girlfriend too')

    def role(self, node, role, by='owner', **info):
        with self.store.connect() as db:
            kept = json.loads(db.execute('SELECT info FROM graph_nodes WHERE id=?', (node,)).fetchone()[0])
            db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps({**kept, 'role': role, 'role_by': by, **info}), node))

    def past(self, n, *guests, mine=True, series=None, account='cal', day=1):
        """An event the owner had, with these guests."""
        raw = tcw.raw('p%s' % n, 'Outing', start={'dateTime': '2026-11-%02dT15:00:00+01:00' % day}, end={'dateTime': '2026-11-%02dT16:00:00+01:00' % day}, organizer={'email': 'owner@example.com', 'self': mine},
                      attendees=[{'email': a, 'displayName': a.partition('@')[0].title()} for a in guests], **({'recurringEventId': series} if series else {}))
        self.store.commit_page(account, {}, [{**calendar.calendar_event(tcw.OWN, raw, 'Europe/Brussels'), 'account_id': account}])

    def usual(self, owner=('owner@example.com',)):
        with self.store.connect() as db:
            return [(p['email'], p['name']) for p in cg.usual(db, ['cal'], owner, NOW)]

    def test_who_they_usually_take_along(self):
        self.assertEqual(self.usual(), [])
        for n in range(3):
            self.past(n, 'kim@home.example', 'owner@example.com')
        for n in range(3, 5):
            self.past(n, 'lou@home.example')
        self.past(5, 'once@home.example')
        for n in range(6, 9):   # every Tuesday is one time, somebody else's event none, and a crowd says nothing
            self.past(n, 'trainer@home.example', series='s1')
            self.past(n + 10, 'host@home.example', mine=False)
            self.past(n + 20, *['g%d@home.example' % i for i in range(9)])
        self.assertEqual(self.usual(), [('kim@home.example', 'Kim'), ('lou@home.example', 'Lou')])
        self.person('n1', 'Lou Hart', 'lou@home.example')   # somebody from work is left out
        self.role('n1', 'colleague', side='work')
        self.assertEqual(self.usual(), [('kim@home.example', 'Kim')])

    def test_the_partner_comes_first_at_the_address_they_use(self):
        for n in range(2):
            self.past(n, 'kim@home.example')
        self.person('n1', 'Lou Hart', 'lou@home.example')
        self.assertEqual(self.usual(), [('kim@home.example', 'Kim')])
        self.role('n1', 'wife', by='review')   # a guess of a review is nobody's word
        self.assertEqual(self.usual(), [('kim@home.example', 'Kim')])
        self.role('n1', 'partner')   # as often one in business
        self.assertEqual(self.usual(), [('kim@home.example', 'Kim')])
        self.role('n1', 'partner', side='personal', side_why='owner')
        self.assertEqual(self.usual(), [('lou@home.example', 'Lou Hart'), ('kim@home.example', 'Kim')])
        self.person('n2', 'Ada Moss', 'ada@home.example', 'ada@old.example')
        self.role('n1', 'friend')
        self.role('n2', 'wife')
        self.assertEqual([name for _, name in self.usual()], ['Ada Moss', 'Kim'])
        self.past(9, 'ada@old.example')
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_events(node_id,event_id,at,direct) SELECT 'n2',id,occurred_at,1 FROM events WHERE source_id='p9'")
        self.assertEqual(self.usual(), [('ada@old.example', 'Ada Moss'), ('kim@home.example', 'Kim')])   # the one that was used

    def test_the_form_on_a_to_do(self):
        self.enterContext(tcw.granted(tcw.FakeGoogle()))
        for n in range(2):
            self.past(n, 'kim@home.example')
        action, able = self.saved(), cw.calendars(tcw.CONFIG)
        def field(config=tcw.CONFIG, calendar_id='', revision=action['revision']):
            with self.store.connect() as db:
                return cg.field(db, config, able, self.sid, revision, calendar_id, ('owner@example.com',), row_sides.todo_side(db, self.sid, config['accounts']))
        mine = {**tcw.CONFIG, 'accounts': [{**a, 'boundary': 'personal:home', 'scope': 'personal'} for a in tcw.CONFIG['accounts']]}
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET area='personal'")
        self.assertEqual(field(mine), {'can': True, 'people': [{'email': 'kim@home.example', 'name': 'Kim'}]})
        self.assertEqual(field(mine, 'kid-cal'), {'can': False, 'people': []})   # it sends no invitations
        self.assertEqual(field(mine, revision='old'), {'can': False, 'people': []})
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET area='work'")
        self.assertEqual(field(mine), {'can': True, 'people': []})   # never on a Work event

    def test_the_owner_adds_somebody_in_the_form(self):
        self.person('n1', 'Kim Vale', 'kim@home.example')
        self.store.config = tcw.CONFIG
        action = self.saved()
        edit = lambda event: self.app.action('revise_draft', {'suggestion_id': self.sid, 'revision': action['revision'], 'event': event}, owner_dashboard=True)  # noqa: E731
        with self.assertRaises(ValueError):
            edit({'guests': ['kim@home.example'], 'calendar': 'kid-cal'})
        with self.assertRaises(ValueError):
            edit({'guests': ['not an address']})
        saved = edit({'guests': ['Kim@home.example', 'lee@home.example']})['action']
        self.assertEqual((saved['guests'], saved['guest_names'], next_actions.label(saved)), (['kim@home.example', 'lee@home.example'], {'kim@home.example': 'Kim Vale'}, 'Add and invite 2'))

    def test_only_an_event_the_owner_organizes_gets_guests_in_the_form(self):
        for mine in (True, False):
            event = self.alone(mine)
            with self.subTest(mine=mine), self.store.connect() as db:
                known = {event: {**calendar.calendar_write_events(db, [event])[event], 'guests': 0}}
                action = next_actions.validate({'kind': 'calendar', 'op': 'update', 'event': event, 'title': 'Other'}, tcw.CONFIG, ['cal'], calendar_events=known)
                asked = cg.picked(db, action, {'guests': ['lee@home.example']})
                if mine:
                    self.assertEqual(next_actions.revise(action, event={'guests': ['lee@home.example']}, config=tcw.CONFIG, asked=asked)['guests'], ['lee@home.example'])
                else:
                    with self.assertRaisesRegex(ValueError, 'you organize'):
                        next_actions.revise(action, event={'guests': ['lee@home.example']}, config=tcw.CONFIG, asked=asked)

    def alone(self, mine):
        times = {k: {'dateTime': EVENT[k]} for k in ('start', 'end')}
        self.store.commit_page('cal', {}, [calendar.calendar_event(tcw.OWN, tcw.raw('alone%s' % mine, 'Offsite', **times, organizer={'email': 'owner@example.com', 'self': mine}), 'Europe/Brussels')])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', ('alone%s' % mine,)).fetchone()[0]


if __name__ == '__main__':
    unittest.main()
