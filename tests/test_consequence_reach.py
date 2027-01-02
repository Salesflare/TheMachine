"""A to-do about a plan that something on the other side, Work or Personal, ran into (machine/app/consequences.py, `apart`): what of it a Work Fleet, a
teammate, a connected AI or a message gets never says or hints at the other side. Everything is made up, nothing is sent."""
import json
import threading
import unittest

import test_ai_access as ai
import test_consequence_step as base
import test_fleet as tf
from machine import ai_access
from machine.learning import private_apart
from machine.shared_graph import core as shared_graph
from machine.store import findings, matters
from pinned import pinned
from test_fleet import fleet

# The flight home, its times and who wrote about it; and the words that only hint at it
NAMED = r'(?i)TP ?617|QX7|Lisbon|flight|21:30|23:40|20:30|22:40|air\.example|sam@home|sea\.example'
HINTS = r'(?i)something (else|came)|came up|private|personal|other side|on purpose|family|at home|\btrip\b|travel'
MATE = {'member_id': 'pat1', 'name': 'Pat', 'role': 'member', 'emails': ['pat@harbor.example']}


class Reach(base.Setup):
    protect = False  # the Fleet's and the AI's own setups

    def setUp(self):
        super().setUp()
        self.meeting = self.event('2027-02-01T09:00:00+00:00', 'review', '2027-03-08T22:00:00+00:00', '2027-03-08T23:00:00+00:00', title='Review with Mira', account='workcal', attendees=[
            {'email': 'sam@harbor.example', 'self': True, 'responseStatus': 'accepted'}, {'email': 'mira@fernway.example', 'displayName': 'Mira Holt', 'responseStatus': 'accepted'}])
        self.moved(account='home')
        self.assertEqual(self.turn(base.JUST_AFTER), 'shown')
        self.row, self.lines = self.todo()

    def quiet(self, what):
        said = what if isinstance(what, str) else json.dumps(what, ensure_ascii=False, default=str)
        self.assertNotRegex(said, NAMED)
        self.assertNotRegex(said, HINTS)
        return said

    def test_only_the_owners_dashboard_says_what_it_is(self):
        self.assertEqual((self.row['title'], self.row['body'], self.row['due']), ('Review with Mira no longer fits', 'Ask Mira for another evening.', '2027-03-08'))
        self.assertNotEqual(self.row['area'], 'personal')
        with self.store.connect() as db:
            card = {'id': self.row['id'], 'status': self.row['status']}
            matters.annotate(db, [card])
            self.assertIn('TP 617', card['clash']['title'])
            self.assertIn(self.row['id'], private_apart.apart(db))  # so the shared Graph, team learnings and examples leave it out
        self.quiet({k: v for k, v in self.row.items() if k != 'area'})
        self.quiet(self.lines)

    def test_a_message_is_asked_for_without_a_reason_or_a_hint_at_one(self):
        with self.store.connect() as db:
            brief = matters.brief(db, self.row['id'])
        told, _, rule = brief.partition('\nA message or body here only says')
        self.quiet(told)
        self.assertNotRegex(rule, NAMED)
        self.assertIn('Give no reason', rule)

    def test_on_a_machine_in_a_work_fleet(self):
        relay = tf.FakeRelay()
        relay.directory['fleets'][0].update(name='Harbor', asks=list(fleet.ASKS['work']), members=[
            {'member_id': 'me1', 'name': 'Sam', 'role': 'owner', 'me': True, 'emails': ['sam@harbor.example']}, MATE])
        config = {**base.CONFIG, 'fleet': {'url': 'https://cp.example/api/fleet'}, 'credentials': {}, 'owner_name': 'Sam Visser'}
        with pinned(base.JUST_AFTER):
            net = fleet.Fleet(self.store.connect, config, lambda: 'token', relay=relay)
            net.directory(refresh=True)
            ref = net.ref('work')
            self.app.config, self.app.fleet = config, net
            net.make_card, net.tell = self.app.fleet_card, lambda *_: None
            draft = net.handoff_draft(self.row['id'])  # what Hand off offers
            self.assertEqual(draft['title'], 'Review with Mira no longer fits')
            self.quiet({k: v for k, v in draft.items() if k != 'fleets'})
            net.set_rule('work', 'pat1', 'meeting', 'always')
            net.meeting_round()
            net.claims_round()
            net.take_ask({'id': 'q1', 'fleet': 'work', 'from': 'pat1', 'kind': 'meeting', 'question': {'emails': ['mira@fernway.example'], 'when': '2027-03-08'}})
            net.hand_off(self.row['id'], ref, 'pat1', draft['title'], draft['summary'])
            sent = [body for _, path, body in relay.calls if path != '/directory']
            self.assertTrue(relay.sent('/ask'))
            self.assertIn('Review with Mira', self.quiet(sent))
            self.quiet(net.lines(self.row['id']))

    def test_for_a_connected_ai(self):
        app = self.app
        app.token, app.stop, app.graph_dirty, app.owner_token, app.ai_limiter = ai.TOKEN, threading.Event(), threading.Event(), 'owner-key', ai_access.Limiter()
        app.config = {**base.CONFIG, 'tailscale_owner': 'owner@example.com', 'dashboard_host': ai.HOST, 'port': 0, 'http_timeout': 2, 'admin': False}
        with pinned(base.JUST_AFTER):
            with self.store.connect() as db:
                db.execute('UPDATE suggestions SET deliver_after=NULL')
            bearer = ai.Base.signed_in(self, 'draft', 'work')[1]['access_token']
            (one,) = self.good(bearer, 'list_todos')['todos']
            self.assertEqual(one['id'], self.row['id'])
            self.assertIn('Review with Mira no longer fits', one['title'])
            self.quiet(one)
            for args in ({}, {'history': True}):
                got = self.good(bearer, 'get_todo', id=one['id'], **args)
                self.assertFalse(got.pop('private_context', None))  # the owner's own notes, a field every to-do has
                self.quiet(got)
            for name, args in (('get_brief', {}), ('list_promises', {}), ('search_graph', {'query': 'Mira'}), ('search_graph', {'query': 'Lisbon'})):
                said = self.good(bearer, name, **args)
                said.pop('query', None)
                self.quiet(said)
            home = ai.Base.signed_in(self, 'draft', 'personal')[1]['access_token']  # one for Personal only doesn't get the work to-do
            self.assertEqual(self.good(home, 'list_todos')['todos'], [])

    register, connect, token, call, tool = ai.Base.register, ai.Base.connect, ai.Base.token, ai.Base.call, ai.Base.tool

    def good(self, bearer, name, **args):
        error, result = self.tool(bearer, name, **args)
        self.assertFalse(error, result)
        return result


if __name__ == '__main__':
    unittest.main()
