"""Connected AIs, `gaps` (machine/app/ai_gaps.py, docs/ai-connections.md "Gaps"): an answer says which of the sources it
read isn't reading well, behind the ai_setup flag. Fake fixture data only."""
import datetime as dt
import json
import sqlite3
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent))
from machine import abilities
from machine.app import ai_gaps
from machine import timeutil
from test_ai_access import Base, a

EXTRA = [{'id': 's', 'boundary': 'work:acme.example', 'service': 'slack', 'transport': 'api', 'workspace_name': 'Acme'},
         {'id': 'wa', 'boundary': 'personal:pat@home.example', 'service': 'whatsapp', 'transport': 'wacli'},
         {'id': 'cal', 'boundary': 'work:acme.example', 'service': 'calendar', 'transport': 'gog', 'email': 'pat@acme.example'},
         {'id': 'mac', 'boundary': 'personal:pat@home.example', 'service': 'imessage', 'transport': 'desktop'},
         {'id': 'theirs', 'boundary': 'work:acme.example', 'service': 'intercom', 'transport': 'api', 'shared': {'fleet': 'fl_1'}}]


class Gaps(Base):
    def setUp(self):
        super().setUp()
        self.app.config.pop('ai_setup')
        self.app.config['accounts'] += [dict(x) for x in EXTRA]
        self.now = timeutil.clock()
        for x in self.app.config['accounts']:
            self.read(x['id'])
        _, tokens = self.signed_in('read')
        self.bearer = tokens['access_token']
        self.messages_on()

    def messages_on(self):
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=1')

    def read(self, account, ago=0, error=None, state=None, never=False):
        """How an account's last read went, minutes ago."""
        at = None if never else (self.now - dt.timedelta(minutes=ago)).isoformat()
        with self.db() as db:
            db.execute('INSERT OR REPLACE INTO checkpoints(account_id,state,last_success,error) VALUES(?,?,?,?)', (account, json.dumps(state or {}), at, error))

    def ask(self, name='search_messages', bearer=None, **args):
        error, out = self.tool(bearer or self.bearer, name, **args)
        self.assertFalse(error, out)
        return out

    def gaps(self, *args, **more):
        return {g['id']: g for g in self.ask(*args, **more).get('gaps', [])}

    def test_nothing_said_and_one_query_while_all_is_well(self):
        with patch.object(self.store, 'connector_views') as looked:
            for name in ('search_messages', 'get_brief'):
                self.assertNotIn('gaps', self.ask(name))
            self.assertNotIn('gaps', self.app.ai_tool_list_events(self.connection(), {})[0])
        looked.assert_not_called()

    def connection(self):
        with self.db() as db:
            return dict(db.execute('SELECT * FROM ai_connections LIMIT 1').fetchone())

    def test_a_source_signed_out_is_said_with_since_when(self):
        self.read('s', 3000, 'slack_signed_out')
        gap = self.gaps()['s']
        self.assertEqual((gap['source'], gap['state'], gap['says']), ('Slack', 'signed_out', 'Signed out of Slack'))
        self.assertEqual(dt.datetime.fromisoformat(gap['since']), (self.now - dt.timedelta(minutes=3000)).replace(second=0, microsecond=0))
        self.assertNotIn('slack_signed_out', json.dumps(gap))

    def test_only_what_the_call_would_have_read(self):
        self.read('s', 3000, 'slack_signed_out')
        self.read('wa', 3000, 'whatsapp_unlinked')
        self.read('cal', 3000, 'calendar_unauthorized')
        self.assertEqual(set(self.gaps()), {'s', 'wa'})
        self.assertEqual(set(self.gaps(channel='slack')), {'s'})
        self.assertEqual(set(self.gaps(channel='email')), set())
        self.assertEqual(set(self.gaps(area='personal')), {'wa'})
        out, _ = self.app.ai_tool_list_events(self.connection(), {})
        self.assertEqual([g['id'] for g in out['gaps']], ['cal'])
        self.assertEqual(out['gaps'][0]['account'], 'pat@acme.example')
        self.assertEqual(set(self.gaps('get_brief')), {'s', 'wa', 'cal'})
        self.assertNotIn('gaps', self.ask('get_brief', topic='the contract'))

    def test_a_connection_limited_to_one_area_hears_of_that_area_only(self):
        self.read('s', 3000, 'slack_signed_out')
        self.read('wa', 3000, 'whatsapp_unlinked')
        _, tokens = self.signed_in('read', 'personal')
        self.messages_on()
        self.assertEqual(set(self.gaps(bearer=tokens['access_token'])), {'wa'})

    def test_a_thread_says_only_its_own_source(self):
        self.read('s', 3000, 'slack_signed_out')
        found = self.ask()['messages']
        work = next(m for m in found if 'Contract w' in json.dumps(m))
        self.assertNotIn('gaps', self.ask('read_thread', id=work['id']))
        self.read('w', 3000, 'gmail_unauthorized')
        self.assertEqual(set(self.gaps('read_thread', id=work['id'])), {'w'})

    def test_someone_only_the_sources_they_write_on(self):
        self.read('s', 3000, 'slack_signed_out')
        self.read('w', 3000, 'gmail_unauthorized')
        event = self.ask()['messages'][0]['id']
        self.assertEqual(self.app.ai_accounts_of([event]) <= {'w', 'p'}, True)
        self.assertIsNone(self.app.ai_accounts_of(None))
        self.assertEqual([g['id'] for g in ai_gaps.found(self.app, {'w', 's'}, ai_gaps.MESSAGES, only={'w'})['gaps']], ['w'])
        self.assertEqual(ai_gaps.found(self.app, {'w', 's'}, ai_gaps.MESSAGES, only=set()), {})

    def test_past_its_usual_rhythm_only(self):
        self.read('s', 40, 'HTTP_503')
        self.read('mac', 600, 'imessage_offline')
        self.assertEqual(self.gaps(), {})
        self.read('s', 90, 'HTTP_503')
        self.read('mac', 1500, 'imessage_offline')
        self.assertEqual({k: v['state'] for k, v in self.gaps().items()}, {'s': 'behind', 'mac': 'away'})

    def test_first_messages_still_coming_in(self):
        self.read('s', state={'mode': 'bootstrap', 'page_token': 'x'})
        self.assertEqual(self.gaps()['s']['state'], 'reading')
        self.read('s', state={'page_token': 'x'})  # a later read with more pages: nothing to say
        self.assertEqual(self.gaps(), {})
        self.read('s', never=True)
        self.assertEqual(self.gaps()['s']['state'], 'waiting')

    def test_paused_only_when_the_call_named_it(self):
        next(x for x in self.app.config['accounts'] if x['id'] == 's')[abilities.SIGNALS] = False
        self.assertEqual(self.gaps(), {})
        self.assertEqual(self.gaps(channel='slack')['s']['state'], 'paused')

    def test_never_one_shared_from_a_fleet(self):
        self.read('theirs', 3000, 'intercom_unauthorized')
        self.assertEqual(self.gaps(), {})
        self.assertEqual(self.gaps(channel='intercom'), {})

    def test_at_most_three_what_the_owner_must_fix_first(self):
        self.read('w', 300, 'HTTP_503')
        self.read('p', 300, 'HTTP_503')
        self.read('wa', never=True)
        self.read('s', 3000, 'slack_signed_out')
        self.assertEqual([g['state'] for g in self.ask()['gaps']], ['signed_out', 'waiting', 'behind'])

    def test_off_every_answer_is_byte_for_byte_as_before(self):
        self.read('s', 3000, 'slack_signed_out')
        self.read('cal', 3000, 'calendar_unauthorized')
        on = self.ask()
        self.assertIn('gaps', on)
        self.app.config['ai_setup'] = False
        with patch.object(ai_gaps, 'maybe') as looked:
            off = self.ask()
            for name in ('list_events', 'get_brief'):
                self.assertNotIn('gaps', getattr(self.app, 'ai_tool_' + name)(self.connection(), {})[0])
        looked.assert_not_called()
        self.assertEqual(json.dumps(off), json.dumps({k: v for k, v in on.items() if k != 'gaps'}))

    def test_a_failed_gap_read_preserves_messages(self):
        self.read('s', 3000, 'slack_signed_out')
        on = self.ask()
        self.assertTrue(on['messages'])
        self.assertIn('gaps', on)
        with patch.object(ai_gaps, 'maybe', side_effect=sqlite3.OperationalError), self.assertLogs('personal-assistant', 'WARNING') as log:
            failed = self.ask()
        self.assertEqual(json.dumps(failed), json.dumps({k: v for k, v in on.items() if k != 'gaps'}))
        self.assertIn('ai setup extra left out error=OperationalError', log.output[0])


if __name__ == '__main__':
    unittest.main()
