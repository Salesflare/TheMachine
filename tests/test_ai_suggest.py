"""Connected AIs: the one `suggestion` an answer may carry, and the owner's no to it (docs/ai-connections.md, Suggestions).
Behind the ai_setup flag. Fake fixture data only; the clock is fixed."""
import datetime as dt
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent))
from machine import ai_access
from machine.shared_graph import core as shared_graph
from machine import timeutil
from machine.app import ai_suggest
from test_ai_access import Base


class Suggest(Base):
    def setUp(self):
        super().setUp()
        self.app.config.pop('ai_setup')
        self.at, self.n = timeutil.clock(), 0
        clock = patch.object(timeutil, 'clock', side_effect=lambda *a: self.at.astimezone(*a))
        clock.start()
        self.addCleanup(clock.stop)
        with self.db() as db:
            db.execute("INSERT OR IGNORE INTO milestones(name,at) VALUES('first_dig_done',?)", (self.at.isoformat(),))
        long = patch.object(ai_access, 'ACCESS_SECONDS', 20 * 86400)  # the tests move the clock by days: the sign-in stays
        long.start()
        self.addCleanup(long.stop)
        _, self.tokens = self.signed_in('read')

    def signed_in(self, *args, **kwargs):
        out = super().signed_in(*args, **kwargs)
        with self.db() as db:
            db.execute("UPDATE ai_connections SET messages=1 WHERE messages=0")
        return out

    def slack_mails(self, n=6, account='w'):
        when = (self.at - dt.timedelta(hours=2)).isoformat()
        with self.db() as db:
            for _ in range(n):
                self.n += 1
                db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,?,?,?,?,?)',
                           (account, f'sg{self.n}', 'gmail.message', when, 'Hello', '', json.dumps({'from': 'Slack <no-reply@slack.com>'}), 'h', when))

    def ask(self, tool, tokens=None, **args):
        error, out = self.tool((tokens or self.tokens)['access_token'], tool, **args)
        self.assertFalse(error, out)
        return out

    def suggested(self, tool='list_todos', **more):
        return (self.ask(tool, **more).get('suggestion') or {}).get('id')

    def later(self, **delta):
        self.at += dt.timedelta(**delta)

    def test_one_with_its_evidence_and_how(self):
        self.slack_mails()
        out = self.ask('list_todos')['suggestion']
        self.assertEqual(set(out), {'id', 'why', 'how'})
        self.assertEqual(out['id'], 'source:slack')
        self.assertIn('6 recent emails come from Slack', out['why'])
        self.assertEqual(out['how'], 'connect_source with service slack')

    def test_once_in_a_conversation_and_one_at_a_time(self):
        self.slack_mails()
        self.assertEqual(self.suggested(), 'source:slack')
        self.assertIsNone(self.suggested('list_connections'))
        self.later(minutes=6)
        self.assertNotEqual(self.suggested('list_connections'), 'source:slack')

    def test_without_evidence_there_is_none_and_it_is_not_looked_up_every_call(self):
        self.assertIsNone(self.suggested())
        self.slack_mails()
        with patch('machine.app.offers.pick', side_effect=AssertionError('looked again')):
            self.assertIsNone(self.suggested())
        self.later(hours=1, minutes=1)
        self.assertEqual(self.suggested(), 'source:slack')

    def test_a_no_is_final_in_every_ai_and_not_now_needs_new_evidence(self):
        self.slack_mails()
        key = self.suggested()
        self.assertTrue(self.ask('decline_suggestion', id=key, later=True)['declined'])
        self.later(days=2)
        self.assertIsNone(self.suggested())
        self.slack_mails(6)
        self.later(days=1)
        self.assertEqual(self.suggested(), key)
        self.ask('decline_suggestion', id=key)
        _, other = self.signed_in('read')
        self.slack_mails(40)
        self.later(days=2)
        self.assertIsNone(self.suggested(tokens=other))

    def test_only_one_it_was_given_can_be_declined(self):
        for odd in ('source:whatsapp', 'nothing', 'routine:newsletters'):
            error, _ = self.tool(self.tokens['access_token'], 'decline_suggestion', id=odd)
            self.assertTrue(error)
        with self.db() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM milestones WHERE name LIKE 'setup:%'").fetchone()[0], 0)

    def test_the_owners_press_on_a_link_takes_an_earlier_no_back(self):
        self.slack_mails()
        self.ask('decline_suggestion', id=self.suggested())
        self.later(days=2)
        out = self.ask('connect_source', service='slack')  # the AI asking for it changes nothing about the no
        self.assertIsNone(self.suggested())
        self.app.action('ai_ask_press', {'id': out['url'][-32:]}, owner_dashboard=True)
        self.later(hours=2)
        self.assertEqual(self.suggested(), 'source:slack')

    def test_so_does_starting_it_on_the_owners_own_machine(self):
        self.slack_mails()
        self.ask('decline_suggestion', id=self.suggested())
        out = self.ask('connect_source', service='slack')
        with patch.object(type(self.app), 'connect_action', lambda app, name, args: {'state': 'running'}):
            self.app.action('connect_start', {'name': 'slack', 'ask': out['url'][-32:]}, owner_dashboard=True)
        self.later(days=2)
        self.assertEqual(self.suggested(), 'source:slack')

    def test_one_area_gets_only_what_its_own_accounts_say(self):
        self.slack_mails(account='p')
        _, work = self.signed_in('read', 'work')
        _, home = self.signed_in('read', 'personal')
        self.assertIsNone(self.suggested(tokens=work))
        self.assertEqual(self.suggested(tokens=home), 'source:slack')

    def test_connections_in_another_area_do_not_hide_offers_here(self):
        self.app.config['accounts'] += [
            {'id': 'sl', 'service': 'slack', 'boundary': 'personal:home'},
            {'id': 'cal', 'service': 'calendar', 'boundary': 'personal:home'}]
        self.slack_mails()
        _, work = self.signed_in('read', 'work')
        self.assertEqual(self.suggested(tokens=work), 'source:slack')
        self.assertEqual(self.ask('connect_source', work, service='slack')['state'], 'waiting_for_owner')
        self.assertEqual(self.suggested('search_messages', query='dinner', channel='slack', area='work'), 'source:slack')
        self.assertEqual(ai_suggest.found(self.app, {'id': 'first', 'area': 'work'}, 'first_look')['suggestion']['id'], 'source:calendar')

    def test_evidence_counts_only_words_the_connection_may_read(self):
        self.app.config['accounts'][0]['exclude'] = [{'senders': ['excluded@slack.com']}]
        when = (self.at - dt.timedelta(hours=1)).isoformat()
        for suffix, sender in [('public', 'news@slack.com'), ('private', 'news@slack.com'), ('excluded', 'excluded@slack.com')]:
            self.store.commit_page('w', {}, [{'account_id': 'w', 'source_id': f'{suffix}{i}', 'kind': 'gmail.message',
                'occurred_at': when, 'title': 'Team notice', 'body': 'A note from the team.',
                'metadata': {'from': sender, 'thread_id': suffix}, 'deleted': False} for i in range(3)])
        self.app.config['accounts'].append({'id': 'cal', 'service': 'calendar', 'boundary': 'work:acme.example'})
        self.store.commit_page('cal', {}, [{'account_id': 'cal', 'source_id': f'm{i}', 'kind': 'calendar.event',
            'occurred_at': (self.at - dt.timedelta(hours=i + 1)).isoformat(), 'title': f'Shared event {i}', 'body': '',
            'metadata': {'video': 'https://zoom.us/j/123', 'access': 'shared_read_only', 'calendar_id': 'other@example.org'},
            'deleted': False} for i in range(6)])
        with self.db() as db:
            shared_graph.ensure(db)
            db.execute("INSERT INTO share_threads(thread,verdict,hand,at) VALUES('gm:private','client','private',?)", (when,))
        read = self.ask('search_messages', query='Team notice')['messages']
        self.assertEqual(len(read), 3)
        self.later(days=2)
        out = self.ask('list_todos')['suggestion']
        self.assertEqual(out['id'], 'source:slack')
        self.assertIn('3 recent emails', out['why'])
        self.later(days=2)
        _, off = super().signed_in('read')
        self.assertIsNone(self.suggested(tokens=off))
        self.store.commit_page('cal', {}, [{'account_id': 'cal', 'source_id': f'own{i}', 'kind': 'calendar.event',
            'occurred_at': (self.at - dt.timedelta(hours=i + 1)).isoformat(), 'title': f'Team meeting {i}', 'body': '',
            'metadata': {'video': 'https://zoom.us/j/123'}, 'deleted': False} for i in range(3)])
        self.later(hours=2)
        self.assertIn('3 recent meetings', self.ask('list_todos', off)['suggestion']['why'])

    def test_none_while_a_source_is_being_connected_or_the_first_look_runs(self):
        self.slack_mails()
        self.app.__dict__['connect_sessions'] = {'k': {'source': 'github', 'state': 'running', 'at': 1.0}}
        self.assertIsNone(self.suggested())
        self.app.__dict__['connect_sessions'] = {}
        with patch.object(type(self.app), 'first_look_over', return_value=False):
            self.assertIsNone(self.suggested())
        self.assertEqual(self.suggested(), 'source:slack')

    def test_the_channel_a_search_asked_for(self):
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1')
        out = self.ask('search_messages', query='dinner', channel='whatsapp')
        self.assertEqual((out['messages'], out['suggestion']['id']), ([], 'source:whatsapp'))
        self.later(days=2)
        self.assertNotIn('suggestion', self.ask('search_messages', query='dinner', channel='email'))

    def test_after_the_first_look_whatsapp_once_when_it_found_something(self):
        connection = {'id': 'c', 'area': 'both'}
        self.app.config['accounts'].append({'id': 'cal', 'service': 'calendar', 'email': 'pat@acme.example', 'boundary': 'work:acme.example'})
        self.assertEqual(ai_suggest.found(self.app, connection, 'first_look', counts={'todos': 0, 'promises': 0}), {})
        out = ai_suggest.found(self.app, connection, 'first_look', counts={'todos': 6, 'promises': 2})['suggestion']
        self.assertEqual(out['id'], 'source:whatsapp')
        self.assertIn('6 to-dos and 2 promises', out['why'])
        self.later(days=30)
        self.assertEqual(ai_suggest.found(self.app, connection, 'first_look', counts={'todos': 6, 'promises': 2}), {})

    def test_with_the_flag_off_nothing_is_looked_up(self):
        self.slack_mails()
        self.app.config['ai_setup'] = False
        with patch('machine.app.offers.pick') as pick:
            self.assertNotIn('suggestion', self.ask('list_todos'))
        pick.assert_not_called()

    def test_an_optional_suggestion_failure_preserves_the_tool_answer(self):
        self.slack_mails()
        with patch('machine.app.offers.pick', side_effect=ValueError('unreadable offer')), self.assertLogs('personal-assistant', 'WARNING') as log:
            failed = self.ask('list_todos')
        self.app.config['ai_setup'] = False
        self.assertEqual(json.dumps(failed), json.dumps(self.ask('list_todos')))
        self.assertIn('ai setup extra left out error=ValueError', log.output[0])


if __name__ == '__main__':
    unittest.main()
