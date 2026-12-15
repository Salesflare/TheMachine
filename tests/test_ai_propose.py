"""Connected AIs, propose_routine and propose_setting (docs/ai-connections.md, Proposing a routine or a setting): nothing
changes before the owner's one press. Behind the ai_setup flag. Fake fixture data only."""
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent))
import ai_access
import notify
import routines
import timeutil
from machine.app import ai_propose
from test_ai_access import Base


class Propose(Base):
    def setUp(self):
        super().setUp()
        path = Path(self.store.path).parent / 'config.json'
        path.write_text(json.dumps({**self.app.config, 'timezone': 'Europe/Brussels', 'digest_at': '08:30'}, default=str))
        self.app.config.update(ai_setup=True, timezone='Europe/Brussels', digest_at='08:30')
        self.app.config_path = path
        before = (dict(timeutil.WORK_HOURS), timeutil.local_tz())
        self.addCleanup(lambda: (timeutil.set_work_hours(before[0]), timeutil.set_timezone(getattr(before[1], 'key', 'UTC'))))
        _, self.tokens = self.signed_in('draft')

    def ask(self, tool, tokens=None, **args):
        error, out = self.tool((tokens or self.tokens)['access_token'], tool, **args)
        self.assertFalse(error, out)
        return out

    def refused(self, tool, tokens=None, **args):
        error, out = self.tool((tokens or self.tokens)['access_token'], tool, **args)
        self.assertTrue(error, out)
        return out if isinstance(out, str) else json.dumps(out)

    def page(self, out, name='ai_ask'):
        return self.app.action(name, {'id': out['url'][-32:]}, owner_dashboard=True)

    def routines(self, *states):
        with self.db() as db:
            routines.ensure(db)
            return [dict(r) for r in db.execute('SELECT * FROM routines ORDER BY created_at') if not states or r['state'] in states]

    def test_a_routine_is_made_only_by_the_press(self):
        out = self.ask('propose_routine', words='every Monday at 9, sum up my open deals')
        self.assertEqual((out['state'], out['does'], out['when']), ('waiting_for_owner', 'Sum up my open deals', 'Weekly on Monday at 09:00'))
        self.assertEqual(self.routines(), [])
        page = self.page(out)
        self.assertEqual((page['title'], page['lines']), ('Add this routine?', ['Weekly on Monday at 09:00', 'Sum up my open deals']))
        self.assertEqual(self.routines(), [])
        self.assertEqual(self.page(out, 'ai_ask_press'), {'done': True})
        [made] = self.routines()
        self.assertEqual((made['state'], made['instructions'], made['at']), ('on', 'Sum up my open deals', '09:00'))
        self.assertEqual(self.page(out, 'ai_ask_press'), {'gone': True})
        self.assertEqual(len(self.routines()), 1)

    def test_one_the_machine_suggested(self):
        with self.db() as db:
            routines.ensure(db)
            rid = routines.create(db, 'Sum up the open tickets', {'unit': 'week', 'n': 1}, timeutil.clock().date(),
                                  '09:00', self.app.routines_now(), self.app.routines_stamp(), name='Open tickets', state='suggested')
        out = self.ask('propose_routine', suggestion='routine:' + rid)
        self.assertIn('Open tickets', out['does'])
        self.assertEqual(self.routines('on'), [])
        self.page(out, 'ai_ask_press')
        self.assertEqual([r['id'] for r in self.routines('on')], [rid])

    def test_a_suggestion_that_went_meanwhile(self):
        self.assertIn('No such suggestion', self.refused('propose_routine', suggestion='routine:nothing'))

    def test_one_that_could_not_be_done_keeps_its_link(self):
        out = self.ask('propose_routine', words='every Monday at 9, sum up my open deals')
        with patch.object(routines, 'create', side_effect=ValueError('Too many routines')), self.assertRaises(ValueError):
            self.page(out, 'ai_ask_press')
        self.assertEqual(self.page(out)['title'], 'Add this routine?')
        self.assertEqual(self.page(out, 'ai_ask_press'), {'done': True})

    def test_a_setting_now_and_new_and_only_the_press_changes_it(self):
        out = self.ask('propose_setting', setting='morning_summary', value='09:15')
        self.assertEqual((out['now'], out['to']), ('08:30', '09:15'))
        self.assertEqual(self.app.config['digest_at'], '08:30')
        self.assertEqual(self.page(out)['lines'], ['Morning summary', 'Now: 08:30', 'New: 09:15'])
        self.page(out, 'ai_ask_press')
        self.assertEqual((self.app.config['digest_at'], json.loads(self.app.config_path.read_text())['digest_at']), ('09:15', '09:15'))

    def test_the_page_says_what_would_really_be_saved(self):
        self.ask('propose_setting', setting='morning_summary', value='09:15')
        out = self.ask('propose_setting', setting='morning_summary', value='06:00')  # the morning starts at 8
        self.page(out, 'ai_ask_press')
        self.assertEqual(self.app.config['digest_at'], out['to'])
        self.assertGreaterEqual(out['to'], '08:00')

    def test_notifications_days_zone_and_language(self):
        out = self.ask('propose_setting', setting='notify_digest_email', value='off')
        self.assertEqual((out['now'], out['to']), ('On', 'Off'))
        self.page(out, 'ai_ask_press')
        with self.db() as db:
            self.assertFalse(notify.prefs(db)['digest']['email'])
        self.assertEqual(self.ask('propose_setting', setting='work_days', value='mon-thu')['to'], 'Mon, Tue, Wed, Thu')
        self.assertEqual(self.ask('propose_setting', setting='timezone', value='America/New_York')['to'], 'America/New_York')
        self.assertIn('already', self.refused('propose_setting', setting='timezone', value='Europe/Brussels'))
        for name, value in (('timezone', 'Mars/Base'), ('language', 'Klingon'), ('notify_digest_email', 'maybe'), ('morning_summary', 'soon')):
            self.refused('propose_setting', setting=name, value=value)

    def test_nothing_outside_the_list(self):
        never = ('security_level', 'ai_access', 'messages', 'expires_at', 'model', 'billing', 'sharing', 'send', 'ai_setup', 'dashboard_host', 'notify_digest_sms')
        for name in never:
            self.assertNotIn(name, ai_propose.SETTINGS)
            self.assertIn('setting is one of', self.refused('propose_setting', setting=name, value='on'))

    def test_read_access_and_one_area(self):
        _, read = self.signed_in('read')
        self.refused('propose_setting', read, setting='timezone', value='America/New_York')
        self.refused('propose_routine', read, words='every Monday at 9, sum up my open deals')
        _, work = self.signed_in('draft', 'work')
        self.refused('propose_routine', work, words='every Monday at 9, sum up my open deals')
        self.assertEqual(self.routines(), [])

    def test_the_link_ends_when_the_ai_goes_back_to_read(self):
        outs = [self.ask('propose_setting', setting='timezone', value='America/New_York'), self.ask('propose_routine', words='every Monday at 9, sum up my open deals')]
        with self.db() as db:
            db.execute("UPDATE ai_connections SET level='read'")
        for out in outs:
            self.assertEqual((self.page(out), self.page(out, 'ai_ask_press')), ({'gone': True}, {'gone': True}))
        self.assertEqual((self.app.config['timezone'], self.routines()), ('Europe/Brussels', []))

    def test_unknown_with_the_flag_off(self):
        self.app.config.pop('ai_setup')
        for name in ('propose_routine', 'propose_setting'):
            self.assertIn(name, ai_access.FLAGGED)
            _, _, refused = self.call(self.tokens['access_token'], params={'name': name, 'arguments': {}})
            self.assertEqual(refused['error']['message'], 'Unknown tool')


if __name__ == '__main__':
    unittest.main()
