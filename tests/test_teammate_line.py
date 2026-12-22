"""The quiet line over the box when a teammate was just in touch with who the owner writes to (machine/app/teammate_line.py):
the made-up Fleet of test_shared_graph.py, sealed Machine to Machine. Olive writes to a client, Mo is about to. Most of it
is what gives no line: nothing the Team Graph doesn't share with the whole team, nothing personal, nothing old."""
import json
import unittest
from unittest.mock import patch

import machine.actions as machine_actions
import machine.main as machine_main
from machine.shared_graph import core as sg
import test_shared_graph as tsg
from machine.app import inbox
from machine.owner_error import OwnerError
from machine.store import inbox_areas
from test_shared_graph import FLEET, ago, mail

LEE = 'Lee Park <lee@client.example>'
SAID = 'Olive sent the renewal quote'


class TeammateLine(unittest.TestCase):
    """Borrows the harness only, so its own tests don't run again here."""
    PROTECT, _ready = None, {}
    setUp, _set_up, machine, rounds, ok = (getattr(tsg.SharedGraph, n) for n in ('setUp', '_set_up', 'machine', 'rounds', 'ok'))
    add, event_id, judge, team, board = (getattr(tsg.SharedGraph, n) for n in ('add', 'event_id', 'judge', 'team', 'board'))
    setUpClass = classmethod(tsg.SharedGraph.setUpClass.__func__)

    def line(self, box=None, dashboard=True, **args):
        box = box or self.mem
        app = object.__new__(machine_main.App)
        app.store, app.config, app.fleet = box.store, box.config, box
        app.store.owner_user_ids = ()
        for account in box.config['accounts']:
            if account.get('service') == 'gmail':
                account.setdefault('transport', 'broker')  # a mailbox that sends
        args = {'to': [LEE], 'account_id': 'work', **args}
        return app.teammate_line_action('teammate_line', args, owner_dashboard=dashboard).get('line')

    def wrote(self, days=1, thread='t-renewal', n=2, to=LEE, title='Renewal quote', body=tsg.BODY, share='client', cc='', sender='Olive <own1@acme.example>', account='work'):
        """Olive writes to the client; the review calls it share; every Machine hears of what goes."""
        self.add(self.own, mail(account, n, sender, to, title, body, days, thread, cc))
        if share:
            self.judge(self.own, (f'{account}-{n}', share, SAID))
        self.rounds()

    def meets(self, days=1, n=1, who='own1@acme.example', board=True, organizer='own1@acme.example'):
        """A meeting with the client in Olive's calendar; on a board the team has, the meeting itself goes, with who was on it."""
        self.own.config['accounts'] = [a for a in self.own.config['accounts'] if a['id'] != 'cal'] + [
            {'id': 'cal', 'email': 'own1@acme.example', 'service': 'calendar', 'boundary': 'work:Acme'}]
        self.add(self.own, {'account_id': 'cal', 'source_id': f'cal-{n}', 'kind': 'calendar.event', 'occurred_at': ago(days), 'title': 'Walkthrough', 'body': 'Agenda',
                            'deleted': False, 'metadata': {'ical_uid': f'cal-{n}@x', 'organizer': {'email': organizer}, 'end_at': ago(days),
                                                           'attendees': [{'email': who}, {'email': 'lee@client.example'}]}})
        if board:
            self.board(self.own, f'Renewals {n}', 'team', {f'Renewal {n}: Client': [f'cal-{n}']})
        self.judge(self.own, (f'cal-{n}', 'client', 'Olive walked Lee through the renewal'))
        self.rounds()

    # -- when there is one
    def test_a_teammates_email_yesterday_gives_one_line_that_opens_what_they_shared(self):
        self.wrote()
        got = self.line()
        self.assertEqual((got['who'], got['how'], got['title']), ('Olive', 'email', 'Renewal quote'))
        self.assertEqual(got['at'][:10], ago(1)[:10])
        with self.mem.store.connect() as db:  # exactly the Team Graph's own thread, by its own gate
            thread = self.mem.team_thread(db, got['thread'])
        self.assertEqual(thread['messages'][-1]['body'], tsg.BODY)
        self.assertNotIn(tsg.BODY, json.dumps(got))  # who and when, never what was written
        self.assertIsNone(self.line(self.own))  # Olive wrote it herself: nothing for her

    def test_a_meeting_counts_and_shows_only_its_shared_line(self):
        self.meets()
        got = self.line()
        self.assertEqual((got['who'], got['how'], got['title']), ('Olive', 'meeting', 'Olive walked Lee through the renewal'))
        self.assertNotIn('thread', got)
        self.assertNotIn('Agenda', json.dumps(got))
        self.assertIsNone(self.line(self.own))

    def test_a_meeting_the_shared_record_does_not_show_the_teammate_at_gives_nothing(self):
        """Only its line went (on no board), or a team calendar's meeting that someone else had."""
        self.meets(board=False)
        with self.mem.store.connect() as db:
            self.assertIn('Olive walked Lee through the renewal', json.dumps([dict(r) for r in db.execute('SELECT body FROM team_records')]))
        self.assertIsNone(self.line())
        self.meets(n=2, who='adm2@acme.example')  # Ada's meeting, on the calendar Olive shares and organizes
        self.assertIn('Walkthrough', json.dumps(self.team(self.mem, 'team_mail')))
        self.assertIsNone(self.line())

    def test_the_newest_contact_wins_and_a_meeting_still_to_come_is_none(self):
        self.wrote(days=3)
        self.meets(days=1)
        self.assertEqual(self.line()['how'], 'meeting')
        self.meets(days=-2, n=2)
        self.assertEqual(self.line()['at'][:10], ago(1)[:10])

    def test_several_recipients_name_who_the_contact_was_with(self):
        self.add(self.mem, mail('work', 1, LEE, 'mem3@acme.example', 'Hello', 'Hello Mo', 20, 't-mo'))
        self.wrote()
        self.assertEqual(self.line(to=['Kim <kim@globex.example>', LEE])['to'], 'Lee')

    def test_a_chat_reply_finds_the_person_by_who_the_chat_is_with(self):
        self.wrote()
        self.mem.config['accounts'].append({'id': 'wa', 'service': 'whatsapp', 'boundary': 'work:Acme'})
        chat = lambda n, **m: {'account_id': 'wa', 'source_id': n, 'kind': 'whatsapp.message', 'occurred_at': ago(2), 'title': 'Lee Park', 'body': 'Hi Mo', 'deleted': False,
                               'metadata': {'from': 'Lee Park', 'chat_name': 'Lee Park', 'chat_id': '15550100@s.whatsapp.net', 'sender_id': '15550100@s.whatsapp.net', **m}}
        self.add(self.mem, mail('work', 1, LEE, 'mem3@acme.example', 'Hello', 'Hello Mo', 20, 't-mo'), chat('w1'),
                 chat('w2', chat_id='g1@g.us', chat_name='Launch', group=True))
        with self.mem.store.connect() as db:  # the owner said the number is Lee's
            for row in db.execute("SELECT node_id FROM graph_events WHERE event_id=?", (self.event_id(self.mem, 'w1'),)).fetchall():
                db.execute('UPDATE graph_events SET node_id=? WHERE event_id=? AND node_id=?', ('email:lee@client.example', self.event_id(self.mem, 'w1'), row[0]))
        self.assertEqual(self.line(to=None, account_id=None, event=self.event_id(self.mem, 'w1'))['who'], 'Olive')
        self.assertIsNone(self.line(to=None, account_id=None, event=self.event_id(self.mem, 'w2')))  # a group

    def draft(self, area=None, revision='a' * 12):
        action = {'kind': 'email', 'account_id': 'work', 'to': ['lee@client.example'], 'subject': 'Hi', 'body': 'Hi Lee', 'revision': revision}
        with self.mem.store.connect() as db:
            db.execute('DELETE FROM suggestions')
            columns = [r[1] for r in db.execute('PRAGMA table_info(suggestions)') if r[3] and r[4] is None and not r[5]]
            fixed = {'id': 'c' * 16, 'title': 'Write to Lee', 'status': 'prepared', 'event_ids': '[]', 'account_ids': '["work"]',
                     'next_action': json.dumps(action), 'area': area}
            values = {**{c: '' for c in columns}, **fixed}
            db.execute(f"INSERT INTO suggestions({','.join(values)}) VALUES({','.join('?' * len(values))})", list(values.values()))
        return {'suggestion_id': 'c' * 16, 'revision': revision, 'account_id': None}

    def test_a_todos_draft_has_it_and_a_personal_todos_never(self):
        self.wrote()
        self.assertEqual(self.line(**self.draft())['who'], 'Olive')
        self.assertIsNone(self.line(**self.draft(area='personal')))
        self.assertIsNone(self.line(**{**self.draft(), 'revision': 'b' * 12}))  # a draft that changed

    def reply(self, **args):
        """An Inbox reply to Lee's email in Mo's mailbox."""
        self.add(self.mem, mail('work', 1, LEE, 'mem3@acme.example', 'Hello', 'Hello Mo', 20, 't-mo'))
        return {'event': self.event_id(self.mem, 'work-1'), 'account_id': None, **args}

    def test_another_from_is_looked_up_for_that_mailbox_by_sends_own_rules(self):
        self.wrote()
        reply = self.reply()
        self.assertEqual(self.line(**reply)['who'], 'Olive')
        self.assertEqual(self.line(**{**reply, 'account_id': 'work'})['who'], 'Olive')
        self.assertIsNone(self.line(**{**reply, 'account_id': 'home'}))
        self.assertIsNone(self.line(**{**reply, 'account_id': 'nowhere'}))
        self.mem.config['accounts'].append({'id': 'team', 'email': 'desk@acme.example', 'service': 'gmail', 'boundary': 'work:Acme'})
        self.assertTrue(self.line(**{**reply, 'account_id': 'team'}))
        self.mem.config['accounts'][-1]['shared'] = True  # a mailbox a Fleet shares: Send never goes from it
        self.assertIsNone(self.line(**{**reply, 'account_id': 'team'}))
        self.assertIsNone(self.line(account_id='team'))

    # -- when it isn't useful
    def test_none_when_the_owner_was_in_touch_later(self):
        self.wrote(days=3)
        self.add(self.mem, mail('work', 1, LEE, 'mem3@acme.example', 'Invoice', 'Which address?', 2, 't-mo'))
        self.assertEqual(self.line()['who'], 'Olive')  # Lee wrote: Mo hasn't yet
        sent = mail('work', 2, 'Mo <mem3@acme.example>', LEE, 'Re: Invoice', 'This one.', 1, 't-mo')
        sent['metadata']['labels'] = ['SENT']
        self.add(self.mem, sent)
        self.assertIsNone(self.line())

    def test_none_for_a_conversation_the_owner_is_in(self):
        self.wrote(cc='Mo <mem3@acme.example>')
        self.assertIsNone(self.line())

    def test_none_for_a_thread_the_owner_has_through_another_address(self):
        """A list or an alias brought it to Mo too: the same Message-ID on both Machines."""
        self.wrote(cc='desk@client.example')
        self.assertTrue(self.line())
        copy = mail('work', 2, 'Olive <own1@acme.example>', LEE, 'Renewal quote', tsg.BODY, 1, 't-copy', 'desk@client.example')
        self.add(self.mem, copy)  # the same made-up Message-ID as Olive's own
        with self.mem.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO graph_events(node_id,event_id,at,probable) VALUES('email:lee@client.example',?,?,0)", (self.event_id(self.mem, 'work-2'), ago(1)))
            db.execute("INSERT OR IGNORE INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:lee@client.example','person','Lee Park',1,1,?)",
                       (json.dumps({'identifiers': ['email:lee@client.example']}),))
        self.assertIsNone(self.line())

    def test_none_after_a_week_nor_when_only_the_client_wrote(self):
        self.wrote(days=9)
        self.assertIsNone(self.line())
        self.wrote(days=1, n=3, sender=LEE, to='own1@acme.example')
        self.assertIsNone(self.line())

    def test_none_for_a_colleague_an_automated_address_or_a_mailing(self):
        self.wrote()
        self.assertIsNone(self.line(to=['Ada <adm2@acme.example>']))
        self.assertIsNone(self.line(to=['someone.new@acme.example']))
        self.assertIsNone(self.line(to=['newsletter@client.example', 'no-reply@client.example']))
        self.wrote(days=0, n=4, thread='t-all', to=', '.join([LEE, *(f'p{i}@client.example' for i in range(25))]))
        self.assertEqual(self.line()['title'], 'Renewal quote')

    # -- what must never show, not even as a hint
    def test_a_sensitive_or_unsorted_thread_gives_nothing(self):
        for share in ('sensitive', None):
            self.wrote(share=share, thread=f't-{share}', n=5 if share else 6, title='A personal note', body=tsg.HEALTH)
            self.assertIsNone(self.line())

    def test_a_sensitive_thread_shared_by_name_gives_nothing_though_mo_can_read_it(self):
        self.wrote(share='sensitive', title='A deal', body=tsg.DEAL)
        self.own.graph_thread_share(self.event_id(self.own, 'work-2'), [{'fleet': FLEET, 'member': 'mem3'}])
        self.rounds()
        self.assertIn('A deal', [json.loads(r['body']).get('subject') for r in self.team(self.mem, 'team_mail')])  # it is there
        self.assertIsNone(self.line())

    def test_a_person_the_teammate_keeps_private_gives_nothing_at_once(self):
        self.wrote()
        self.assertTrue(self.line())
        with self.own.store.connect() as db:
            sg.keep_private(db, 'email:lee@client.example')
        self.rounds()
        self.assertIsNone(self.line())

    def test_a_person_private_or_personal_to_the_owner_gives_nothing(self):
        self.wrote()
        self.add(self.mem, mail('work', 1, LEE, 'mem3@acme.example', 'Hello', 'Hello Mo', 20, 't-mo'))
        self.assertTrue(self.line())
        with self.mem.store.connect() as db:
            sg.keep_private(db, 'email:lee@client.example')
        self.assertIsNone(self.line())
        with self.mem.store.connect() as db:
            sg.keep_private(db, 'email:lee@client.example', False)
        self.assertTrue(self.line())
        with patch.object(self.mem, '_personal_people', lambda db: {'email:lee@client.example'}):  # only in Family or Friends
            self.assertIsNone(self.line())

    def test_a_teammates_personal_account_gives_nothing(self):
        self.wrote(account='home', sender='Olive <own1@home.example>', share='client')
        self.assertIsNone(self.line())

    def test_a_thread_taken_back_takes_the_line_with_it(self):
        self.wrote()
        self.assertTrue(self.line())
        with self.own.store.connect() as db:
            sg.set_hand(db, self.event_id(self.own, 'work-2'), 'private')
        self.rounds()
        self.assertIsNone(self.line())

    def test_sharing_off_for_the_fleet_or_either_side_gives_nothing(self):
        self.wrote()
        self.assertTrue(self.line())
        self.adm.graph_pause(FLEET, True)
        self.mem.directory(refresh=True)  # as soon as the Machine hears it, before any other round
        self.assertIsNone(self.line())
        self.assertTrue(self.team(self.mem, 'team_mail'))  # what was shared is still here: the line is gone all the same
        self.adm.graph_pause(FLEET, False)
        self.mem.directory(refresh=True)
        self.assertTrue(self.line())
        self.own.graph_optout(FLEET, True)
        self.rounds()
        self.ok(self.adm, 'optout', 'Olive')
        self.mem.directory(refresh=True)
        self.assertIsNone(self.line())

    def test_the_owners_own_sharing_off_gives_nothing(self):
        self.wrote()
        self.mem.graph_optout(FLEET, True)
        self.rounds()
        self.assertTrue(self.line())  # asked, not agreed yet: it stays on
        self.ok(self.adm, 'optout', 'Mo')
        self.rounds()
        self.assertIsNone(self.line())

    def test_someone_who_left_the_fleet_gives_nothing_on_either_side(self):
        self.wrote()
        self.assertTrue(self.line(self.adm))
        gone = self.net.people.pop('mem3')  # Mo left
        self.mem.directory(refresh=True)
        self.assertIsNone(self.line())
        self.net.people['mem3'] = gone
        kept = self.net.people.pop('own1')  # Olive left; what she shared stays with the Fleet
        self.adm.directory(refresh=True)
        self.assertTrue(self.team(self.adm, 'team_mail'))
        self.assertIsNone(self.line(self.adm))
        self.assertTrue(kept)

    def test_the_personal_side_another_companys_fleet_and_family_or_friends_give_nothing(self):
        self.wrote()
        self.assertIsNone(self.line(account_id='home'))
        self.assertIsNone(self.line(account_id=None))
        self.assertIsNone(self.line(account_id='nowhere'))
        found = self.mem.meta('directory')
        other = {'id': 'fl_' + '9' * 16, 'kind': 'work', 'name': 'Beta', 'members': [
            {'member_id': 'mem3', 'name': 'Mo', 'me': True, 'emails': ['mo@beta.example'], 'account_email': 'mo@beta.example'}], 'trust': []}
        self.mem.config['accounts'].append({'id': 'beta', 'email': 'mo@beta.example', 'service': 'gmail', 'boundary': 'work:Beta'})
        self.mem.set_meta('directory', {'fleets': [*found['fleets'], other]})
        self.assertTrue(self.line())
        self.assertIsNone(self.line(account_id='beta'))  # Beta's mailbox: what Acme's team shared stays out of it
        for kind in ('family', 'friends'):
            self.mem.set_meta('directory', {'fleets': [{**found['fleets'][0], 'kind': kind}]})
            self.assertIsNone(self.line())

    def test_a_conversation_moved_to_personal_or_a_mailbox_called_personal_gives_nothing(self):
        self.wrote()
        reply = self.reply()
        self.assertTrue(self.line(**reply))
        todo = self.draft()
        with self.mem.store.connect() as db:
            db.execute('UPDATE suggestions SET event_ids=?', (json.dumps([reply['event']]),))
        self.assertTrue(self.line(**todo))
        self.move(reply['event'], 'personal')
        self.assertIsNone(self.line(**reply))
        self.assertIsNone(self.line(**{**reply, 'account_id': 'work'}))
        self.assertIsNone(self.line(**todo))  # its draft answers that conversation
        self.move(reply['event'], 'work')
        self.assertTrue(self.line(**reply))
        account = next(a for a in self.mem.config['accounts'] if a['id'] == 'work')
        account['scope'] = 'personal'  # a company mailbox the owner calls Personal
        self.assertIsNone(self.line(**reply))
        self.assertIsNone(self.line())

    def move(self, event, area):
        with self.mem.store.connect() as db:
            row, _, key = inbox.anchor_for(db, event, self.mem.config['accounts'])
            inbox_areas.move(db, inbox.thread_id(key), row, area, ago(0))

    def test_two_fleets_on_one_domain_only_by_the_mailboxs_own_company(self):
        self.wrote()
        found = self.mem.meta('directory')
        studio = {**found['fleets'][0], 'id': 'fl_' + '8' * 16, 'name': 'Studio', 'trust': []}
        self.mem.set_meta('directory', {'fleets': [*found['fleets'], studio]})
        account = next(a for a in self.mem.config['accounts'] if a['id'] == 'work')
        for boundary, by, line in (('work:Acme', 'owner', True), ('work:Studio', 'owner', False), ('work:Acme', 'guess', False), ('work:Other', 'owner', False)):
            account.update(boundary=boundary, boundary_by=by)
            self.assertEqual(bool(self.line()), line, (boundary, by))

    def test_an_address_written_in_a_name_is_nobodys(self):
        self.wrote()
        self.assertIsNone(self.line(to=['"lee@client.example via Support" <support@vendor.example>']))
        self.wrote(days=0, n=8, thread='t-desk', title='To the desk', to='"lee@client.example via Support" <support@vendor.example>')
        self.assertEqual(self.line()['title'], 'Renewal quote')  # what Olive sent to the desk went to the desk

    def test_old_or_missing_data_gives_nothing(self):
        self.wrote()
        fetched = self.mem.meta('graph_fetched_at')
        for value in (ago(0, 3), None, 'not a date'):
            self.mem.set_meta('graph_fetched_at', value)
            self.assertIsNone(self.line())
        self.mem.set_meta('graph_fetched_at', fetched)
        self.assertTrue(self.line())
        with self.mem.store.connect() as db:
            db.execute('UPDATE team_sources SET at=?', (ago(5),))
        self.assertIsNone(self.line())

    def test_only_the_owners_dashboard_may_ask_and_it_calls_nobody(self):
        self.wrote()
        with self.assertRaises(OwnerError):
            self.line(dashboard=False)
        self.assertIn('teammate_line', machine_actions.OWNER_ACTIONS)
        before = len(self.net.calls)
        with patch.object(self.mem.relay, 'call', side_effect=AssertionError('a call')):
            self.assertTrue(self.line())
        self.assertEqual(len(self.net.calls), before)

    def test_without_a_fleet_there_is_nothing(self):
        app = object.__new__(machine_main.App)
        app.store, app.config, app.fleet = self.mem.store, self.mem.config, None
        self.assertEqual(app.teammate_line_action('teammate_line', {'to': [LEE], 'account_id': 'work'}, owner_dashboard=True), {})


if __name__ == '__main__':
    unittest.main()
