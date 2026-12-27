"""Intercom to-dos follow who the conversation is assigned to. Made-up data, no live calls.

A to-do comes only from a conversation assigned to the owner's own Intercom admin, to nobody, or only to a team inbox.
One a teammate was assigned is context for the review, not a to-do, and an open to-do made only from Intercom closes by
itself once a teammate takes the conversation: Done, with an event line and Undo, once per teammate."""
import json
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

from connectors import intercom
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
import machine.store.review as machine_store_review
from machine.store import action_outcomes
from machine.sources import reading as sources
from test_shared_connectors import shared_as
import timeutil

ROOT = Path(__file__).parent.parent

OWN = {'id': 'ic', 'service': 'intercom', 'transport': 'api', 'workspace_id': 'ws1', 'admin_id': '42', 'region': 'us',
       'email': 'owner@example.com'}
SHARED = {'id': 'ic', 'service': 'intercom', 'transport': 'api', 'workspace_id': 'ws1', 'admin_id': '42', 'region': 'us',
          'shared': {'fleet': 'f1', 'service': 'intercom', 'grant': 'g1'}}  # a teammate's token: admin 42 is theirs
MAIL = {'id': 'mail', 'service': 'gmail', 'email': 'owner@example.com'}


def conversation(assignee=None, team=None, parts=()):
    return {'id': '7', 'updated_at': 100, 'created_at': 50, 'title': 'Export question', 'state': 'open', 'open': True,
            'admin_assignee_id': assignee, 'team_assignee_id': team,
            'source': {'body': '<p>Can I export?</p>', 'author': {'type': 'user', 'email': 'customer@example.com', 'name': 'Casey'}},
            'conversation_parts': {'conversation_parts': list(parts), 'total_count': len(parts)}}


def said(admin, name, email, at=90):
    return {'id': 'p' + admin, 'created_at': at, 'part_type': 'comment', 'body': '<p>On it</p>',
            'author': {'type': 'admin', 'id': admin, 'name': name, 'email': email}}


HELPERS = types.SimpleNamespace(SourceError=sources.SourceError, iso=machine_sources_connectors.CONNECTOR_HELPERS.iso)


class Connector(unittest.TestCase):
    def test_it_keeps_the_assignee_and_who_the_admins_are(self):
        m = intercom.event(OWN, conversation('51', parts=[said('51', 'Sam  Lee', 'Sam@Example.com')]), HELPERS)['metadata']
        self.assertEqual((m['admin_assignee_id'], m['assignee_name'], m['assignee_email']), ('51', 'Sam Lee', 'sam@example.com'))
        self.assertEqual(m['admin_emails'], {'51': 'sam@example.com'})
        for nobody in (None, 0, '0', 'x'):
            m = intercom.event(OWN, conversation(nobody, team=nobody), HELPERS)['metadata']
            self.assertEqual((m['admin_assignee_id'], m['team_assignee_id'], m['assignee_name']), (None, None, None))
        self.assertEqual(intercom.event(OWN, conversation(None, team=9), HELPERS)['metadata']['team_assignee_id'], '9')


class Latest(unittest.TestCase):
    """intercom_latest: who answered or closed it, in one line, only when Intercom says so for certain."""

    def line(self, *parts, state='open', cut=0, ids=('42',)):
        raw = {**conversation('42', parts=parts), 'state': state}
        raw['conversation_parts']['total_count'] = len(parts) + cut
        with patch.object(machine_store_review, 'local_when', lambda v: 'at ' + v[14:19]):
            return machine_store_review.intercom_latest(intercom.event(OWN, raw, HELPERS)['metadata'], set(ids))

    def test_who_answered_or_closed_it(self):
        sam, me = said('51', 'Sam Lee', 'sam@example.com', 90), said('42', 'Robin', 'owner@example.com', 95)
        again = {'id': 'c2', 'created_at': 120, 'part_type': 'comment', 'body': '<p>Still not</p>', 'author': {'type': 'user', 'name': 'Casey'}}
        shut = {**said('51', 'Sam Lee', 'sam@example.com', 130), 'part_type': 'close', 'body': None}
        self.assertEqual(self.line(), 'The customer wrote on at 00:50: no one on the team answered yet')
        self.assertEqual(self.line(sam), 'Answered by Sam Lee (a colleague) on at 01:30, nothing from the customer since')
        self.assertEqual(self.line(sam, me), 'Answered by the owner on at 01:35, nothing from the customer since')
        self.assertEqual(self.line(sam, again), 'The customer wrote on at 02:00, after the last answer by Sam Lee (a colleague): no one on the team answered that yet')
        self.assertEqual(self.line(sam, again, shut, state='closed'), 'Closed by Sam Lee (a colleague) on at 02:10, nothing from the customer since')
        self.assertIn('no one on the team answered that yet', self.line(sam, again, shut))  # open again

    def test_a_note_or_a_bot_is_no_answer_and_what_was_cut_off_says_nothing(self):
        note = {**said('51', 'Sam Lee', 'sam@example.com'), 'part_type': 'note'}
        bot = {'id': 'b', 'created_at': 95, 'part_type': 'comment', 'body': '<p>Hi</p>', 'author': {'type': 'bot', 'name': 'Fin'}}
        self.assertIn('no one on the team answered yet', self.line(note, bot))
        self.assertIsNone(self.line(note, cut=3))
        self.assertIsNone(machine_store_review.intercom_latest({}, {'42'}))  # kept before these were


class Assignment(unittest.TestCase):
    def test_owner_nobody_team_or_a_teammate(self):
        mine = ({'42'}, {'owner@example.com'})
        self.assertEqual(machine_store_review.intercom_assignment({'admin_assignee_id': '42'}, *mine), 'owner')
        self.assertEqual(machine_store_review.intercom_assignment({}, *mine), 'nobody')
        self.assertEqual(machine_store_review.intercom_assignment({'team_assignee_id': '9'}, *mine), 'team')
        self.assertEqual(machine_store_review.intercom_assignment({'admin_assignee_id': '51', 'team_assignee_id': '9', 'assignee_name': 'Sam'}, *mine), ('teammate', 'Sam'))
        self.assertEqual(machine_store_review.intercom_assignment({'admin_assignee_id': '51'}, *mine), ('teammate', ''))
        # The owner's own address on the assignee: theirs, whatever the id
        self.assertEqual(machine_store_review.intercom_assignment({'admin_assignee_id': '77', 'assignee_email': 'owner@example.com'}, *mine), 'owner')
        # Who the owner is in Intercom unknown, and the assignee unnamed: left as it was, never closed on a guess
        self.assertEqual(machine_store_review.intercom_assignment({'admin_assignee_id': '51'}, set(), {'owner@example.com'}), 'unknown')


    def test_the_owners_own_last_message_says_answered(self):
        mine = ({'42'}, {'owner@example.com'})
        last = lambda admin, by='admin': machine_store_review.intercom_assignment(
            {'admin_assignee_id': '42', 'last_author_type': by, 'last_admin_id': admin}, *mine)
        self.assertEqual((last('42'), last('51'), last('', 'user')), ('answered', 'owner', 'owner'))
        self.assertIn('a step that message leaves open', machine_store_review.INTERCOM_ASSIGNED['answered'])


class Store(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.accounts = [OWN, MAIL]
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': self.store.accounts, 'database': str(Path(self.temp.name) / 'events.sqlite'),
                           'openclaw_config': str(Path(self.temp.name) / 'openclaw.json')}

    def sync(self, *raws, account=OWN):
        self.store.commit_page(account['id'], {}, [intercom.event(account, r, HELPERS) for r in raws])

    def card(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def test_no_to_do_from_a_conversation_a_teammate_was_assigned(self):
        self.sync(conversation('51', parts=[said('51', 'Sam', 'sam@example.com')]))
        with self.assertRaisesRegex(ValueError, 'assigned to Sam, not the owner'):
            self.store.suggest('c7', 'Answer Casey about export', 'Casey asks whether they can export.', [1])
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM events WHERE id=1').fetchone())
            view = machine_store_review.review_view(row, assigned=self.store.intercom_assignments(db, [row])[1])
        self.assertIn('Assigned in Intercom to Sam, not the owner', view['assigned'])
        self.assertFalse({'admin_assignee_id', 'assignee_email', 'admin_emails', 'assignee_name'} & set(view.get('metadata', {})))

    def test_a_review_reads_where_each_conversation_stands_but_not_on_a_colleagues(self):
        theirs = {**conversation('51', parts=[said('51', 'Sam', 'sam@example.com')]), 'id': '8'}
        self.sync(conversation('42', parts=[said('51', 'Sam', 'sam@example.com')]), theirs)
        claim = self.store.begin_analysis(['ic'])
        pages = claim['events'], self.store.analysis_page(claim['analysis_id'], 0)['events']
        for views in pages:
            shown = {v['id']: v.get('latest', '') for v in views}
            self.assertRegex(shown[1], r'^Answered by Sam \(a colleague\) on .+, nothing from the customer since$')
            self.assertEqual(shown[2], '')
            self.assertNotIn('last_admin_id', str(views))

    def test_two_customers_of_one_inbox_are_two_matters_whatever_project_the_review_names(self):
        other = conversation('42')
        other.update(id='8', title='Refund', source={'body': '<p>Please refund me</p>', 'author': {'type': 'user', 'email': 'kim@other.example', 'name': 'Kim'}})
        self.sync(conversation('42'), other)
        first = self.store.suggest('c7', 'Answer Casey about export', 'Casey asks whether they can export.', [1], project='Customer support', match=True)
        second = self.store.suggest('c8', 'Refund Kim', 'Kim asks for a refund.', [2], project='Customer support', match=True)
        self.assertNotEqual(first['id'], second['id'])
        # the same customer in a new conversation is still asked about: it may be the same matter
        again = conversation('42')
        again.update(id='9', title='Export, again')
        self.sync(again)
        with self.assertRaisesRegex(ValueError, 'Not saved yet'):
            self.store.suggest('c9', 'Help Casey export', 'Casey asks again.', [3], project='Customer support', match=True)

    def test_the_owners_unassigned_and_team_inbox_conversations_make_to_dos(self):
        for n, raw in enumerate((conversation('42'), conversation(None), conversation(None, team='9'))):
            raw['id'] = str(10 + n)
            self.sync(raw)
            self.assertIn('id', self.store.suggest(f'c{n}', 'Answer Casey about export', 'Casey asks whether they can export.', [n + 1]))

    def test_an_open_to_do_closes_quietly_once_a_teammate_takes_it_with_undo_once(self):
        self.sync(conversation(None))
        sid = self.store.suggest('c7', 'Answer Casey about export', 'Casey asks whether they can export.', [1])['id']
        self.assertEqual(self.store.close_taken_intercom(), [])
        self.sync(conversation('42'))  # the owner's own: stays
        self.assertEqual(self.store.close_taken_intercom(), [])
        self.sync(conversation('51', parts=[said('51', 'Sam', 'sam@example.com')]))
        self.assertEqual(self.store.close_taken_intercom(), [sid])
        self.assertEqual(self.store.close_taken_intercom(), [])
        card = self.card(sid)
        self.assertEqual((card['status'], card['closed_from']), ('completed', 'pending'))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT status FROM deliveries WHERE suggestion_id=?", (sid,)).fetchone()[0], 'cancelled')
            lines = [i for i in self.app.card_chat_service(db, sid)[0] if i['kind'] == 'event']
            taken = action_outcomes.of(db, 'todo', sid)
        self.assertEqual([i['text'] for i in lines], ['Closed by itself: Sam took it in Intercom'])
        self.assertEqual([(o['kind'], o['class'], o['judged_by']) for o in taken], [('taken', 'completion', 'rule:intercom_assigned')])
        # Undo brings it back and it stays, for this teammate
        self.assertEqual(self.store.decide(sid, 'undo', '', 'u1', 'dashboard')['status'], 'pending')
        self.assertEqual(self.store.close_taken_intercom(), [])
        self.assertEqual(self.card(sid)['status'], 'pending')

    def test_a_to_do_with_other_evidence_too_stays(self):
        self.sync(conversation(None))
        self.store.commit_page('mail', {}, [{'account_id': 'mail', 'source_id': 'm1', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Export', 'body': 'Also by mail', 'deleted': False, 'metadata': {'from': 'customer@example.com'}}])
        sid = self.store.suggest('c7', 'Answer Casey about export', 'Casey asks whether they can export.', [1, 2])['id']
        self.sync(conversation('51'))
        self.assertEqual(self.store.close_taken_intercom(), [])
        self.assertEqual(self.card(sid)['status'], 'pending')

    def test_assignment_that_changes_before_the_write_lock_does_not_close_the_to_do(self):
        self.sync(conversation(None))
        sid = self.store.suggest('recheck', 'Check the export', 'Read what the export needs.', [1])['id']
        self.sync(conversation('51', parts=[said('51', 'Sam', 'sam@example.com')]))
        check = self.store.intercom_taken_decision
        changed = False

        def reassign(db, row, owners):
            nonlocal changed
            match = check(db, row, owners)
            if not db.in_transaction:
                self.assertIsNotNone(match)
                self.sync(conversation('42'))
                changed = True
            return match

        with patch.object(self.store, 'intercom_taken_decision', side_effect=reassign):
            self.assertEqual(self.store.close_taken_intercom(), [])
        self.assertTrue(changed)
        self.assertEqual(self.card(sid)['status'], 'pending')

    def test_a_shared_intercom_finds_its_owner_by_address_never_by_the_sharers_admin(self):
        self.store.accounts = [SHARED, MAIL]
        # Admin 42 is the teammate whose token it is: assigned to them, it's not the owner's
        self.sync(conversation('42', parts=[said('42', 'Robin', 'robin@example.com')]), account=SHARED)
        with self.store.connect() as db:
            self.assertEqual(self.store.intercom_owner(db, 'ic')[0], set())
        with self.assertRaisesRegex(ValueError, 'assigned to Robin'):
            self.store.suggest('c7', 'Answer Casey about export', 'Casey asks whether they can export.', [1])
        # The owner wrote in another conversation as admin 63: that one is theirs from then on
        other = conversation('63', parts=[said('63', 'Owner', 'owner@example.com')])
        other['id'] = '8'
        self.sync(other, account=SHARED)
        with self.store.connect() as db:
            self.assertEqual(self.store.intercom_owner(db, 'ic')[0], {'63'})
        self.assertIn('id', self.store.suggest('c8', 'Answer Casey about import', 'Casey asks about import.', [2]))

    def test_the_owners_own_intercom_they_share_finds_them_by_its_sign_in_and_a_fleet_grants_does_not(self):
        teammate = conversation('63', parts=[said('63', 'Owner', 'owner@example.com')])
        own = {**OWN, 'shared': shared_as('intercom', origin=True)}
        self.store.accounts = [own]  # no mailbox: the Intercom sign-in's own address is the owner's
        self.sync(teammate, account=own)
        with self.store.connect() as db:
            self.assertEqual(self.store.intercom_owner(db, 'ic'), ({'42', '63'}, {'owner@example.com'}))
        self.store.accounts = [{**own, 'shared': shared_as('intercom', origin=False)}]  # someone else's sign-in
        with self.store.connect() as db:
            self.assertEqual(self.store.intercom_owner(db, 'ic'), (set(), set()))

    def test_the_line_is_in_every_language(self):
        for lang in ('nl', 'fr', 'de', 'es', 'it', 'pt-BR', 'zh-CN', 'ja', 'ko', 'ru'):
            catalog = json.loads((ROOT / 'i18n' / f'{lang}.json').read_text())
            self.assertIn('Closed by itself: {} took it in Intercom', catalog)
            self.assertIn('Closed by itself: a teammate took it in Intercom', catalog)


if __name__ == '__main__':
    unittest.main()
