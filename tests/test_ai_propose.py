"""Connected AIs, propose_routine and propose_setting (docs/ai-connections.md, Proposing a routine or a setting): nothing
changes before the owner's one press. Behind the ai_setup flag. Fake fixture data only."""
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent))
from machine import ai_access
from machine import notify
from machine.routines import offers as routine_offers
from machine.routines import core as routines
from machine import timeutil
from machine.app import ai_propose
from test_ai_access import Base


class Propose(Base):
    def setUp(self):
        super().setUp()
        path = Path(self.store.path).parent / 'config.json'
        path.write_text(json.dumps({**self.app.config, 'timezone': 'Europe/Brussels', 'digest_at': '08:30'}, default=str))
        self.app.config.pop('ai_setup')
        self.app.config.update(timezone='Europe/Brussels', digest_at='08:30')
        self.app.config_path = path
        self.reviews = {}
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
        ident = out['url'][-32:]
        if name == 'ai_ask_press' and ident not in self.reviews:
            self.page(out)
        reply = self.app.action(name, {'id': ident, 'review': self.reviews.get(ident)}, owner_dashboard=True)
        if 'review' in reply:
            self.reviews[ident] = reply['review']
        return reply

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

    def test_the_owners_no_in_the_chat_ends_the_link(self):
        out = self.ask('propose_setting', setting='timezone', value='America/New_York')
        self.assertTrue(out['id'].startswith('proposal:'))
        self.assertNotIn(out['url'][-32:], out['id'])  # the kept hash, never the link's own id
        _, other = self.signed_in('draft')
        self.assertIn('No such proposal', self.refused('decline_suggestion', other, id=out['id']))  # another AI's
        self.assertEqual(self.ask('decline_suggestion', id=out['id'])['declined'], True)
        self.assertEqual((self.page(out), self.page(out, 'ai_ask_press')), ({'gone': True}, {'gone': True}))
        self.assertEqual(self.app.config['timezone'], 'Europe/Brussels')
        self.assertIn('No such proposal', self.refused('decline_suggestion', id=out['id']))

    def test_a_no_to_a_suggested_routine_is_kept(self):
        with self.db() as db:
            routine_offers.look(db, {'newsletters': (40, 8)}, self.app.routines_stamp())
        out = self.ask('propose_routine', suggestion='routine:newsletters')
        self.ask('decline_suggestion', id=out['id'])
        self.assertEqual(self.page(out), {'gone': True})
        with self.db() as db:
            self.assertEqual(db.execute("SELECT state FROM offers WHERE key='routine:newsletters'").fetchone()[0], 'no')
        self.assertIn('No such suggestion', self.refused('propose_routine', suggestion='routine:newsletters'))

    def test_a_suggestion_that_went_meanwhile(self):
        self.assertIn('No such suggestion', self.refused('propose_routine', suggestion='routine:nothing'))

    def test_imported_routine_reviews_the_dashboard_preview_again_after_an_edit(self):
        now = self.app.routines_now()
        stamp = self.app.routines_stamp()
        get, check = 'python3 read_sample.py', 'python3 check_sample.py'
        with self.db() as db:
            rid = routines.create(db, 'Summarize open tickets', {'unit': 'day', 'n': 1}, now.date(), '09:00', now, stamp,
                                  name='Open tickets', state='suggested', origin='openclaw:fixture',
                                  steps={'get': {'command': get}, 'check': {'command': check}})
            run = routines.run_now(db, rid, stamp)
            routines.finish(db, run, 'ready', stamp, result='Three tickets need a reply.')
        out = self.ask('propose_routine', suggestion='routine:' + rid)
        self.assertNotIn(get, json.dumps(out))
        [shown] = self.app.routines_view()['suggested']
        preview = self.page(out)['routine']
        self.assertEqual(preview['steps'], shown['steps'])
        self.assertEqual(preview['preview']['result'], 'Three tickets need a reply.')
        self.app.action('routine_when', {'id': rid, 'words': 'every day at 10'}, owner_dashboard=True)
        fresh = self.page(out, 'ai_ask_press')
        self.assertEqual(fresh['routine']['at'], '10:00')
        self.assertEqual(self.routines('on'), [])
        self.assertEqual(self.page(out, 'ai_ask_press'), {'done': True})
        self.assertEqual(self.routines('on')[0]['at'], '10:00')

    def test_a_cleanup_approval_cannot_override_no_thanks(self):
        with self.db() as db:
            routine_offers.look(db, {'newsletters': (40, 8)}, self.app.routines_stamp())
        out = self.ask('propose_routine', suggestion='routine:newsletters')
        self.assertIn('Newsletter cleanup', self.page(out)['lines'][1])
        self.app.action('routine_offer', {'key': 'newsletters', 'choice': 'no'}, owner_dashboard=True)
        self.assertEqual(self.page(out, 'ai_ask_press'), {'gone': True})
        self.assertEqual(self.routines(), [])
        with self.db() as db:
            self.assertEqual(db.execute('SELECT status FROM routine_offers').fetchone()[0], 'declined')
            routine_offers.look(db, {'spam': 8}, self.app.routines_stamp())
        other = self.ask('propose_routine', suggestion='routine:spam')
        self.assertEqual(self.page(other, 'ai_ask_press'), {'done': True})
        with self.db() as db:
            self.assertEqual(db.execute("SELECT status FROM routine_offers WHERE key='spam'").fetchone()[0], 'added')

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
        self.assertEqual(self.page(out)['changes'], [['Morning summary', 'Now: 08:30', 'New: 09:15']])
        self.page(out, 'ai_ask_press')
        self.assertEqual((self.app.config['digest_at'], json.loads(self.app.config_path.read_text())['digest_at']), ('09:15', '09:15'))

    def test_the_page_says_what_would_really_be_saved(self):
        self.ask('propose_setting', setting='morning_summary', value='09:15')
        out = self.ask('propose_setting', setting='morning_summary', value='06:00')  # the morning starts at 8
        self.page(out, 'ai_ask_press')
        self.assertEqual(self.app.config['digest_at'], out['to'])
        self.assertGreaterEqual(out['to'], '08:00')

    def test_a_setting_shows_each_change_and_reviews_again_when_its_effects_change(self):
        out = self.ask('propose_setting', setting='day_start', value='09:00')
        day = ['Morning starts', 'Now: 08:00', 'New: 09:00']
        self.assertEqual(self.page(out)['changes'], [day, ['Morning summary', 'Now: 08:30', 'New: 09:05']])
        self.app.action('set_work_hours', {'digest_at': '08:45'}, owner_dashboard=True)
        before = self.app.config_path.read_text()
        self.assertEqual(self.page(out, 'ai_ask_press')['changes'], [day, ['Morning summary', 'Now: 08:45', 'New: 09:05']])
        self.assertEqual(self.app.config_path.read_text(), before)
        self.assertEqual(self.page(out, 'ai_ask_press'), {'done': True})
        self.assertEqual(self.app.config['digest_at'], '09:05')
        out = self.ask('propose_setting', setting='work_end', value='19:00')
        end = self.app.config['work_hours']['end']
        self.assertEqual(self.page(out)['changes'], [
            ['Work hours end', f'Now: {end}', 'New: 19:00'],
            ['Evening summary', 'Now: ' + notify.evening_time(None, '08:00', end), 'New: 18:45']])
        self.assertEqual(self.page(out, 'ai_ask_press'), {'done': True})
        self.assertEqual(self.app.hours()['evening_time'], '18:45')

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
        self.app.config['ai_setup'] = False
        for name in ('propose_routine', 'propose_setting'):
            self.assertIn(name, ai_access.FLAGGED)
            _, _, refused = self.call(self.tokens['access_token'], params={'name': name, 'arguments': {}})
            self.assertEqual(refused['error']['message'], 'Unknown tool')


if __name__ == '__main__':
    unittest.main()
