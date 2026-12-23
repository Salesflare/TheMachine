"""A handoff carries the card's own sources (fleet_requests.handoff_sources): the teammate's card shows copies of the
emails it was built from, readable offline; the owner can leave them out; nothing else of the mailbox goes along; a
list's rewritten From is never the contact; and the ask is the task, never the card's own account or a chat reply.
A fake relay stands in for the control plane; nothing is sent anywhere."""
import json
import unittest

import test_fleet_requests as tr
from test_fleet import fleet, mail, TEAM
import machine.store.cards as machine_store_cards

fleet_requests = fleet.fleet_requests


class HandoffSources(unittest.TestCase):
    setUp, card_row, ask = tr.Requests.setUp, tr.Requests.card_row, tr.Requests.ask

    def card(self, *events, title='Send Sam the pricing', body='The Machine checked the thread and drafted a reply.'):
        self.store.commit_page('work', {}, list(events))
        with self.store.connect() as db:
            ids = [db.execute('SELECT id FROM events WHERE source_id=?', (e['source_id'],)).fetchone()[0] for e in events]
        return self.store.suggest('k-' + events[0]['source_id'], title, body, ids)['id']

    def sent(self):
        return self.relay.sent('/ask')[-1]['question']

    def test_the_sources_travel_and_the_teammate_reads_them_offline_as_the_cards_sources(self):
        source = mail('work', 1, 'Sam Lee <sam@client.example>', 'owner@acme.example')
        card = self.card(source)
        draft = self.fleet.handoff_draft(card)
        self.assertEqual(len(draft['sources']), 1)
        self.assertRegex(draft['sources'][0]['label'], r'^Email from Sam Lee · \w{3}, \w{3} \d{1,2}$')
        self.fleet.hand_off(card, self.ref, 'pat1', 'Send Sam the pricing', 'Send Sam the pricing for 40 seats.', 'sam@client.example')
        question = self.sent()
        self.assertEqual([(s['kind'], s['from'], s['subject'], s['body']) for s in question['sources']],
                         [('email', 'Sam Lee <sam@client.example>', source['title'], 'The secret price is 40k.')])
        # Pat's side (this test Machine, with the original card closed so it doesn't join it): the copies are the card's
        # first sources, saved on Pat's Machine
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (card,))
        self.assertEqual(self.ask('handoff', question, 'q1'), 'waiting')
        made = self.fleet.decide('q1', 'once')['card_id']
        row = self.card_row(made)
        self.assertEqual(row['title'], 'Send Sam the pricing')
        self.assertEqual(row['body'], 'Pat asks you to take this on: “Send Sam the pricing for 40 seats.”')  # the contact has its own line
        self.assertTrue(row['source_line'].startswith('Source: email from Sam Lee, via Pat · '))
        # (+1 is Sam's own email on this Machine, the contact's latest.) The handoff's own event is the card's text, not a source:
        rows = [{'kind': k, 'metadata': {'sender_display': 'Sam, via Pat'}, 'occurred_at': '2026-10-22T09:00:00+00:00'} for k in ('fleet.email', 'fleet.request')]
        self.assertEqual(machine_store_cards.source_line(rows), 'Source: email from Sam, via Pat · Thu, Oct 22')
        with self.store.connect() as db:
            first = db.execute('SELECT kind,title,body,metadata,analyzed_version FROM events WHERE id=?', (json.loads(row['event_ids'])[0],)).fetchone()
        meta = json.loads(first['metadata'])
        self.assertEqual((first['kind'], first['title'], first['body'], first['analyzed_version']),
                         ('fleet.email', source['title'], 'The secret price is 40k.', 1))  # reviewed: no model reads it by itself
        self.assertEqual((meta['from'], meta['sender_display']), ('Sam Lee <sam@client.example>', 'Sam Lee <sam@client.example>, via Pat'))
        read = self.store.originals(made)[0]  # "Read the thread": the local copy, no mailbox of theirs or ours
        self.assertEqual((read['kind'], read['from'], read['body'], read['gmail'], read['url']),
                         ('email', 'Sam Lee <sam@client.example>, via Pat', 'The secret price is 40k.', None, None))

    def test_a_handoff_that_joins_an_open_card_brings_its_sources_along(self):
        card = self.card(mail('work', 1, 'Sam Lee <sam@client.example>', 'owner@acme.example'))
        question = {'title': 'Send Sam the pricing', 'summary': 'Send it.', 'contact': 'sam@client.example',
                    'sources': [{'kind': 'email', 'from': 'Sam Lee <sam@client.example>', 'when': '2026-10-22T09:00:00+00:00',
                                 'subject': 'Pricing?', 'body': 'Can I get the 40-seat price?'}]}
        self.ask('handoff', question, 'q2')
        self.assertEqual(self.fleet.decide('q2', 'once')['card_id'], card)
        with self.store.connect() as db:
            bodies = [r['body'] for r in db.execute('SELECT e.body FROM events e, json_each(?) j WHERE e.id=j.value',
                                                    (self.card_row(card)['event_ids'],))]
        self.assertIn('Can I get the 40-seat price?', bodies)

    def test_a_waiting_on_to_do_handed_to_that_teammate_is_their_own_task(self):
        """"Waiting on Pat: check the query" handed to Pat reads as Pat's task there ("Check the query for Owner"), never
        as waiting on themselves; a title the owner wrote goes as written, and so does one waiting on someone else."""
        source = mail('work', 1, TEAM, 'owner@acme.example')
        card = self.card(source, title='Waiting on Pat: check the query for the prep emails')
        with self.store.connect() as db:
            event = db.execute('SELECT id FROM events WHERE source_id=?', (source['source_id'],)).fetchone()[0]
            db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,suggestion_id,created_at,updated_at) "
                       "VALUES('theirs','Pat','check the query for the prep emails','2026-10-30',?,'work','carded',?,'2026-10-29','2026-10-29')", (event, card))
        drafted = self.fleet.handoff_draft(card)['title']
        self.fleet.hand_off(card, self.ref, 'pat1', drafted, 'Check the query.')
        self.assertEqual(self.sent()['title'], 'Check the query for the prep emails for Owner')
        self.fleet.take_back(card)
        self.fleet.hand_off(card, self.ref, 'pat1', 'Pat: the prep email count', 'Check the query.')
        self.assertEqual(self.sent()['title'], 'Pat: the prep email count')
        with self.store.connect() as db:
            db.execute("UPDATE promises SET who='Sam Lee' WHERE suggestion_id=?", (card,))
        self.fleet.take_back(card)
        self.fleet.hand_off(card, self.ref, 'pat1', drafted, 'Check the query.')
        self.assertEqual(self.sent()['title'], drafted)

    def test_waiting_on_someone_else_with_the_teammates_first_name_stays_as_drafted(self):
        """The Graph says who promised it: a client "Pat Jones" is not teammate Pat, so the to-do handed to Pat keeps
        "Waiting on Pat: ..."; when the Graph has Pat themselves on that message, it is Pat's own task as before."""
        def waiting(source, node, name):
            card = self.card(source, title='Waiting on Pat: send the signed contract')
            with self.store.connect() as db:  # as machine/graph/core.py stores people and their links to messages
                event = db.execute('SELECT id FROM events WHERE source_id=?', (source['source_id'],)).fetchone()[0]
                db.execute("INSERT OR IGNORE INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                           (node, name, json.dumps({'identifiers': [node]})))
                db.execute('INSERT INTO graph_events(node_id,event_id,at,direct) VALUES(?,?,?,1)', (node, event, '2026-10-29T09:00:00+00:00'))
                db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,suggestion_id,created_at,updated_at) "
                           "VALUES('theirs','Pat','send the signed contract','2026-10-30',?,'work','carded',?,'2026-10-29','2026-10-29')", (event, card))
            drafted = self.fleet.handoff_draft(card)['title']
            self.fleet.hand_off(card, self.ref, 'pat1', drafted, 'Can you chase this?')
            return drafted, self.sent()['title']
        drafted, sent = waiting(mail('work', 1, 'Pat Jones <pat.jones@client.example>', 'owner@acme.example'), 'email:pat.jones@client.example', 'Pat Jones')
        self.assertEqual(sent, drafted)
        _, sent = waiting(mail('work', 2, TEAM, 'owner@acme.example'), 'email:' + TEAM, 'Pat')
        self.assertEqual(sent, 'Send the signed contract for Owner')

    def test_leaving_the_sources_out_sends_none_of_their_text(self):
        card = self.card(mail('work', 1, 'Sam Lee <sam@client.example>', 'owner@acme.example'))
        self.fleet.hand_off(card, self.ref, 'pat1', 'Send Sam the pricing', 'Send Sam the pricing.', sources=False)
        self.assertNotIn('sources', self.sent())
        self.assertNotIn('40k', json.dumps(self.relay.sent('/ask')[-1]))

    def test_the_owner_can_leave_out_one_source_and_keep_the_other(self):
        first, second = (mail('work', d, 'Sam Lee <sam@client.example>', 'owner@acme.example') for d in (1, 2))
        second['body'] = 'The second email.'
        card = self.card(first, second)
        self.assertEqual(len(self.fleet.handoff_draft(card)['sources']), 2)
        self.fleet.hand_off(card, self.ref, 'pat1', 'Send Sam the pricing', 'Send Sam the pricing.', sources=[1])
        self.assertEqual([x['body'] for x in self.sent()['sources']], ['The second email.'])
        self.fleet.take_back(card)  # one open handoff per teammate: taken back first
        self.fleet.hand_off(card, self.ref, 'pat1', 'Send Sam the pricing', 'Send Sam the pricing.', sources=[])
        self.assertNotIn('sources', self.sent())

    def test_only_the_cards_own_sources_go_never_the_rest_of_the_mailbox(self):
        other = mail('work', 2, 'Lee <lee@other.example>', 'owner@acme.example')
        other['body'] = 'Unrelated board minutes.'
        self.store.commit_page('work', {}, [other])
        card = self.card(mail('work', 1, 'Sam Lee <sam@client.example>', 'owner@acme.example'))
        self.fleet.hand_off(card, self.ref, 'pat1', 'Send Sam the pricing', 'Send Sam the pricing.')
        sent = json.dumps(self.relay.sent('/ask')[-1])
        self.assertNotIn('board minutes', sent)
        self.assertEqual(len(self.sent()['sources']), 1)
        self.assertEqual(set(self.sent()['sources'][0]), {'kind', 'from', 'when', 'subject', 'body'})  # no labels, ids, threads or headers

    def test_a_slack_message_goes_by_its_senders_name_never_as_an_unknown_sender(self):
        """A Slack message keeps only its sender's member id: the handoff names them (the teammate's card said "Message
        from Unknown sender, via Pat"), mentions too; one no name is known for is someone on Slack."""
        from machine.graph import core as graph
        with self.store.connect() as db:
            graph.ensure(db)
            graph.remember_slack_member(db, 'U0OWNER001', False, '2026-10-31', 'Sam Owner')
        when = mail('work', 1, 'x@y.example', 'owner@acme.example')['occurred_at']
        slack = lambda n, user, body: {'account_id': 'work', 'source_id': f'slack-{n}', 'kind': 'slack.message', 'occurred_at': when,
                                       'title': '#DM Pat: ' + body, 'body': body, 'deleted': False,
                                       'metadata': {'channel_id': 'D0PAT00001', 'channel_name': 'DM Pat', 'conversation_type': 'im', 'user_id': user}}
        card = self.card(slack(1, 'U0OWNER001', 'Did you check the query, <@U0OWNER001>?'), slack(2, 'U0NOBODY01', 'Any news?'))
        labels = [s['label'] for s in self.fleet.handoff_draft(card)['sources']]
        self.assertTrue(labels[0].startswith('Message from Sam Owner · '), labels)
        self.assertTrue(labels[1].startswith('Message from someone on Slack · '), labels)
        self.fleet.hand_off(card, self.ref, 'pat1', 'Check the query', 'Check the query.')
        self.assertEqual([(s['from'], s['body']) for s in self.sent()['sources']],
                         [('Sam Owner', 'Did you check the query, @Sam Owner?'), ('someone on Slack', 'Any news?')])

    def test_a_lists_rewritten_from_is_never_the_contact_the_original_sender_is(self):
        alert = mail('work', 1, "'Stripe Alerts' via Team Inbox <inbox@acme.example>", 'inbox@acme.example')
        card = self.card(alert)
        draft = self.fleet.handoff_draft(card)
        self.assertEqual(draft['contact'], '')  # not the group's own inbox
        self.assertTrue(draft['sources'][0]['label'].startswith('Email from Stripe Alerts · '))
        alert = mail('work', 1, "'Stripe Alerts' via Team Inbox <inbox@acme.example>", 'inbox@acme.example')
        alert['metadata']['reply-to'] = 'Stripe <support@stripe.example>'
        self.assertEqual(self.fleet.handoff_draft(self.card(alert))['contact'], 'support@stripe.example')  # who wrote, by Reply-To
        self.fleet.hand_off(card, self.ref, 'pat1', 'Check the failed payment', 'Check the failed payment.')
        self.assertEqual(self.sent()['sources'][0]['from'], 'Stripe Alerts')

    def test_the_ask_is_the_task_and_the_owners_note_never_the_cards_account_or_a_chat_reply(self):
        card = self.card(mail('work', 1, 'Sam Lee <sam@client.example>', 'owner@acme.example'))
        with self.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1',?,'other','Sam is a big account','dashboard','2026-10-22T09:00:00+00:00')", (card,))
        self.fleet.card_task = lambda row: 'Send Sam the pricing for 40 seats'
        draft = self.fleet.handoff_draft(card)
        self.assertEqual((draft['task'], draft['note']), ('Send Sam the pricing for 40 seats', 'Sam is a big account'))  # the form's lead and note
        summary = draft['summary']
        self.assertEqual(summary, 'Send Sam the pricing for 40 seats. Sam is a big account')  # plain sentences, no "My note:"
        self.assertEqual(fleet_requests.sentences('Done!', ' Next ', ''), 'Done! Next')
        self.assertNotIn('The Machine', summary)

    REASON = 'Triage confirmed a cross-team exposure of user names. The account issue is tracked, but these two paths are not. I can hand this to Pat’s Machine to get the fixes coordinated **today**.'

    def chat_item(self, account, url='https://inbox.example/conversation/42'):
        return {'account_id': account, 'source_id': 'c-' + account, 'kind': 'intercom.conversation', 'occurred_at': '2026-10-22T09:00:00+00:00',
                'title': 'Security triage', 'body': 'Verdict: CONFIRMED', 'deleted': False, 'metadata': {'source_url': url}}

    def mixed_card(self, *items):
        for item in items:
            self.store.commit_page(item['account_id'], {}, [item])
        with self.store.connect() as db:
            ids = [db.execute('SELECT id FROM events WHERE source_id=?', (e['source_id'],)).fetchone()[0] for e in items]
        return self.store.suggest('k-mixed-' + items[0]['source_id'], 'Confirmed leaks need engineering follow-up', self.REASON, ids)['id']

    def test_the_handoff_says_why_and_where_from_not_just_the_title(self):
        card = self.mixed_card(self.chat_item('work'))
        summary = self.fleet.handoff_draft(card)['summary']
        self.assertEqual(summary, 'Confirmed leaks need engineering follow-up. Triage confirmed a cross-team exposure of user names. '
                                  'The account issue is tracked, but these two paths are not. Source: Security triage (https://inbox.example/conversation/42)')
        self.assertNotIn('I can', summary)  # the Machine's offer to the owner stays with the owner
        self.assertNotIn('**', summary)

    def test_nothing_personal_or_of_another_company_goes_along(self):
        other = {'id': 'other', 'email': 'owner@othercorp.example', 'service': 'gmail', 'boundary': 'work:Othercorp'}
        self.fleet.config = {**self.fleet.config, 'accounts': [*self.fleet.config['accounts'], other]}
        for account in ('home', 'other'):
            private = mail(account, 1, 'Kim Roe <kim@friend.example>', 'owner@gmail.com')
            card = self.mixed_card(self.chat_item('work'), private)
            draft = self.fleet.handoff_draft(card)
            self.assertEqual(draft['summary'], 'Confirmed leaks need engineering follow-up', account)  # no reason, no link: the card mixes accounts
            self.assertEqual([x['kind'] for x in draft['sources']], ['message'], account)  # the work conversation; the private email isn't listed
            self.fleet.hand_off(card, self.ref, 'pat1', draft['title'], draft['summary'])
            self.assertEqual([x['body'] for x in self.sent()['sources']], ['Verdict: CONFIRMED'], account)
            self.assertNotIn('40k', json.dumps(self.relay.sent('/ask')[-1]))
            self.fleet.take_back(card)

    HELP = {'id': 'help', 'service': 'intercom', 'boundary': 'work:Acme', 'workspace_id': 'ws1', 'region': 'eu', 'admin_id': '42'}

    def conversation(self, account='help', cid='77'):
        return {'account_id': account, 'source_id': cid, 'kind': 'intercom.conversation', 'occurred_at': '2026-10-22T09:00:00+00:00',
                'title': 'Cancel our plan', 'body': 'Please cancel and confirm by reply.', 'deleted': False,
                'metadata': {'conversation_id': cid, 'from': 'casey@client.example', 'from_name': 'Casey Customer',
                             'contact_email': 'casey@client.example', 'contact_name': 'Casey Customer', 'last_author_type': 'user',
                             'source_url': f'https://app.eu.intercom.com/a/inbox/ws1/inbox/shared/all/conversation/{cid}'}}

    def test_an_intercom_conversation_goes_with_where_it_is_and_lands_on_the_teammates_own_copy(self):
        self.fleet.config = {**self.fleet.config, 'accounts': [*self.fleet.config['accounts'], self.HELP]}
        self.app.config = self.fleet.config
        card = self.mixed_card(self.conversation())
        draft = self.fleet.handoff_draft(card)
        self.assertEqual(draft['contact'], 'casey@client.example')  # the customer, so the teammate's card names them
        self.assertTrue(draft['sources'][0]['label'].startswith('Intercom from Casey Customer · '))
        self.fleet.hand_off(card, self.ref, 'pat1', 'Answer Casey', 'Confirm the cancellation.', 'casey@client.example')
        sent = self.sent()['sources'][0]
        self.assertEqual((sent['kind'], sent['intercom']), ('message', {'region': 'eu', 'workspace_id': 'ws1', 'conversation_id': '77',
                                                                        'contact': 'casey@client.example'}))
        # Pat's Machine reads the same workspace: the card is on that conversation itself (its link, people and reply)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (card,))
            own = db.execute("SELECT id FROM events WHERE kind='intercom.conversation' AND source_id='77'").fetchone()[0]
        self.ask('handoff', self.sent(), 'qi1')
        row = self.card_row(self.fleet.decide('qi1', 'once')['card_id'])
        self.assertEqual(json.loads(row['event_ids'])[0], own)
        self.assertTrue(row['source_line'].startswith('Source: Intercom from Casey Customer · '))
        self.assertEqual(self.store.originals(row['id'])[0]['url'], 'https://app.eu.intercom.com/a/inbox/ws1/inbox/shared/all/conversation/77')
        self.assertIn('help', json.loads(row['account_ids']))

    def test_without_that_workspace_the_teammate_gets_a_copy_that_links_the_conversation_in_its_region(self):
        question = {'title': 'Answer Casey', 'summary': 'Confirm the cancellation.', 'contact': 'casey@client.example',
                    'sources': [{'kind': 'message', 'from': 'Casey Customer <casey@client.example>', 'when': '2026-10-22T09:00:00+00:00',
                                 'subject': 'Cancel our plan', 'body': 'Please cancel.',
                                 'intercom': {'region': 'eu', 'workspace_id': 'ws1', 'conversation_id': '77', 'contact': 'casey@client.example',
                                              'url': 'https://evil.example/'}}]}
        self.ask('handoff', question, 'qi2')
        row = self.card_row(self.fleet.decide('qi2', 'once')['card_id'])
        self.assertTrue(row['source_line'].startswith('Source: Intercom from Casey Customer, via Pat · '), row['source_line'])
        read = self.store.originals(row['id'])[0]
        self.assertEqual(read['url'], 'https://app.eu.intercom.com/a/inbox/ws1/inbox/shared/all/conversation/77')  # built here, never their URL
        with self.store.connect() as db:
            meta = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (read['event_id'],)).fetchone()[0])
        self.assertEqual((meta['conversation_id'], meta['contact_email']), ('77', 'casey@client.example'))

    def test_a_carried_intercom_place_is_kept_in_its_fixed_form(self):
        base = {'kind': 'message', 'from': 'Casey', 'when': '2026-10-22T09:00:00+00:00', 'subject': 'Hi', 'body': 'Hello'}
        for bad in ({'region': 'xx', 'workspace_id': 'ws1', 'conversation_id': '77'}, {'workspace_id': 'ws/1', 'conversation_id': '77'},
                    {'workspace_id': 'ws1', 'conversation_id': '77/reply'}, 'https://app.intercom.com/x'):
            self.assertNotIn('intercom', fleet_requests.parse_sources([{**base, 'intercom': bad}])[0], bad)
        kept = fleet_requests.parse_sources([{**base, 'intercom': {'workspace_id': 'ws1', 'conversation_id': '77', 'contact': 'not an address', 'run': 1}}])
        self.assertEqual(kept[0]['intercom'], {'region': 'us', 'workspace_id': 'ws1', 'conversation_id': '77'})
        self.assertNotIn('intercom', fleet_requests.parse_sources([{**base, 'kind': 'email', 'intercom': {'workspace_id': 'ws1', 'conversation_id': '7'}}])[0])

    def test_a_teammates_sources_are_kept_in_their_fixed_form(self):
        hostile = [{'kind': 'email', 'from': 'Sam', 'when': '2026-10-22T09:00:00+00:00', 'subject': 'Hi', 'body': 'x' * 9000,
                    'run': 'send_email', 'labels': ['INBOX']},
                   {'kind': 'file', 'body': 'nope', 'when': '2026-10-22T09:00:00+00:00'},
                   {'kind': 'message', 'from': 'Lee', 'when': 'not a date', 'body': 'dropped'}]
        out = fleet_requests.parse_sources(hostile)
        self.assertEqual(len(out), 1)
        self.assertEqual(set(out[0]), {'kind', 'from', 'when', 'subject', 'body', 'clipped'})
        self.assertEqual(len(out[0]['body']), fleet_requests.SOURCE_CHARS)
        self.assertEqual(fleet_requests.parse_sources('nope'), [])


if __name__ == '__main__':
    unittest.main()
