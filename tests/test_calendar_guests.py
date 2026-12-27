"""machine/sending/calendar_guests.py: a to-do invites only people whose address is certain, and only after the owner's own approval.
Made-up people, no provider."""
import json
import time
import unittest

import test_calendar_writes as tcw
import test_preparation as p
import next_actions
import timeutil
from machine.sending import calendar_guests as cg

EVENT = {'kind': 'calendar', 'op': 'create', 'calendar': 'cal', 'title': 'Offsite', 'start': '2027-01-05T15:00:00+01:00', 'end': '2027-01-05T15:30:00+01:00'}


class Certain(unittest.TestCase):
    setUp = p.Preparation.setUp
    job = p.Preparation.job
    accept = p.Preparation.accept

    def person(self, node, name, *addresses, on=False):
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)", (node, name, json.dumps({'identifiers': ['email:' + a for a in addresses]})))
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

    def refused(self, address, why, **said):
        with self.assertRaisesRegex(ValueError, why):
            self.check(address, **said)

    def test_the_to_dos_own_people_and_what_the_owner_typed(self):
        self.headers(**{'from': 'Dana Reed <dana@acme.example>', 'to': 'owner@example.com', 'cc': 'Lee <lee@acme.example>'})
        self.assertEqual((self.check('dana@acme.example'), self.check('lee@acme.example')), ('Dana Reed', 'Lee'))
        self.refused('kim@acme.example', 'no address the owner gave')
        self.assertEqual(self.check('kim@acme.example', typed='Invite kim@acme.example too.'), '')
        self.refused('kim@acme.example', 'no address the owner gave', aloud='Invite kim@acme.example too.')   # heard, so not certain

    def test_somebody_with_two_addresses_is_asked(self):
        self.person('n1', 'Dana Reed', 'dana@acme.example', 'dana@home.example', on=True)
        self.refused('dana@acme.example', 'more than one address: dana@acme.example, dana@home.example')
        self.assertEqual(self.check('dana@acme.example', typed='use dana@acme.example'), 'Dana Reed')
        self.headers(**{'from': 'dana@acme.example'})   # the one this is about
        self.assertEqual(self.check('dana@acme.example'), 'Dana Reed')
        self.refused('dana@home.example', 'more than one address')

    def test_a_name_the_owner_said_has_to_be_one_person(self):
        self.person('n1', 'Zoë Vale', 'zoe@acme.example')
        self.refused('zoe@acme.example', 'no address the owner gave')
        self.assertEqual(self.check('zoe@acme.example', aloud='Invite Zoe as well.'), 'Zoë Vale')
        self.person('n2', 'Zoë Hart')
        self.refused('zoe@acme.example', 'no address the owner gave', aloud='Invite Zoe as well.')
        self.assertEqual(self.check('zoe@acme.example', typed='Invite Zoë Vale.'), 'Zoë Vale')

    def test_what_came_through_talk_is_not_the_owners_own_words(self):
        self.store.decide(self.sid, 'other', 'Invite kim@acme.example', 'chat-talk-1', 'dashboard')
        self.store.decide(self.sid, 'other', 'Invite lee@acme.example', 'chat-1', 'dashboard')
        with self.store.connect() as db:
            db.execute("INSERT INTO talk_lines(suggestion_id,talk_id,role,text,at) VALUES('other','t','user','Ask Kim along',?)", (int(time.time() * 1000) - 5000,))
            typed, aloud = cg.said(db, self.sid, ('chat-talk-',))
        self.assertIn('lee@acme.example', typed)
        self.assertNotIn('kim@', typed + aloud)
        self.assertIn('Ask Kim along', aloud)

    def saved(self, **extra):
        self.app.config = tcw.CONFIG
        self.accept();self.app.preparation_step(lambda r: {'status': 'admitted'})
        self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': self.job()['job_id'], 'body': 'Ready to add it.', 'next_actions': [{**EVENT, **extra}], 'outcome': 'needs_you', 'needs': 'Add it'})
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
            return next_actions.actions(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])[0]

    def test_from_the_to_do_to_one_invitation(self):
        self.headers(**{'from': 'Dana Reed <dana@acme.example>'})
        with self.assertRaisesRegex(ValueError, 'never guess it'):
            self.saved(guests=['kim@acme.example'])
        action = self.saved(guests=['dana@acme.example'])
        self.assertEqual((action['guests'], action['guest_names'], next_actions.label(action)), (['dana@acme.example'], {'dana@acme.example': 'Dana Reed'}, 'Add and invite 1'))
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


if __name__ == '__main__':
    unittest.main()
