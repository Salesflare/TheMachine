"""Routines a new person gets by themselves (machine/routines/defaults.py, flag `routines_by_default`): only new people, only with
something to work with, never one they had, with Turn off on the first to-do; and Discoveries where nothing can search the web.
Made-up people only, nothing is searched for real."""
import datetime as dt
import json
import unittest
from pathlib import Path
from unittest import mock

import test_discoveries
from machine import signin_search
from machine.app import birthdays as birthdays_app, subscriptions as subscriptions_app, workers
from machine.owner_error import OwnerError
from machine.routines import core as routines, defaults, templates as routine_templates
from pinned import pinned
from test_discoveries import GRANT

NOW = dt.datetime(2027, 1, 11, 9, 0, tzinfo=dt.timezone.utc)


READY = {'birthdays': birthdays_app.Birthdays.ready, 'subscriptions': subscriptions_app.SubscriptionsTemplate.ready}


class Base(test_discoveries.Discoveries):
    """Its made-up owner and search, without its tests."""

    def setUp(self):
        super().setUp()
        self.move(NOW)
        self.app.config['routines_by_default'] = True
        self.start('2027-01-10T10:00:00+00:00')
        self.is_ready = {'birthdays': True, 'subscriptions': True}
        for cls, key in ((birthdays_app.Birthdays, 'birthdays'), (subscriptions_app.SubscriptionsTemplate, 'subscriptions')):
            p = mock.patch.object(cls, 'ready', lambda s, key=key: self.is_ready[key]); p.start(); self.addCleanup(p.stop)

    def move(self, when):
        self.pin.__exit__(None, None, None)
        self.pin = pinned(when); self.pin.__enter__()

    def start(self, at):
        with self.store.connect() as db:
            db.execute("DELETE FROM milestones WHERE name='first_dig_done'")
            if at:
                db.execute("INSERT INTO milestones(name,at) VALUES('first_dig_done',?)", (at,))

    def look(self):
        self.app._routine_defaults_at = -10 ** 9
        self.app.routine_defaults_step()
        with self.store.connect() as db:
            return [routine_templates.key_of(r['origin']) for r in db.execute('SELECT origin FROM routines ORDER BY created_at')]

    def row(self, key):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM routines WHERE origin=?', ('template:' + key,)).fetchone())


for name in [n for n in dir(test_discoveries.Discoveries) if n.startswith('test_')]:
    setattr(Base, name, None)


class TurnedOn(Base):
    def test_one_a_day_each_once_and_first_tomorrow_morning(self):
        self.project()
        self.assertEqual(self.look(), ['birthdays'])
        self.assertEqual(self.look(), ['birthdays'])  # the same day: no second one
        for day, more in ((1, 'subscriptions'), (2, 'discover'), (3, None)):
            self.move(NOW + dt.timedelta(days=day))
            found = self.look()
            self.assertEqual(found[-1], more or 'discover')
        self.assertEqual(len(found), 3)
        row = self.row('birthdays')
        self.assertEqual((row['state'], json.loads(row['why'])), ('on', {'kind': 'default'}))
        self.assertTrue(row['next_due'].startswith('2027-01-12'))

    def test_only_new_people_who_finished_getting_started(self):
        for at in (None, '2026-11-02T10:00:00+00:00'):
            self.start(at)
            self.assertEqual(self.look(), [])
        self.start('2026-12-28T00:00:01+00:00')
        self.assertEqual(self.look(), ['birthdays'])

    def test_off_by_default(self):
        del self.app.config['routines_by_default']
        self.assertEqual(self.look(), [])
        self.assertIn(defaults.FLAG, workers.LIVE_ENGINE)

    def test_nothing_without_something_to_work_with(self):
        self.is_ready = {'birthdays': False, 'subscriptions': False}
        self.assertEqual(self.look(), [])
        self.project()
        self.assertEqual(self.look(), ['discover'])

    def test_never_one_they_ever_had(self):
        for state in ('on', 'paused', 'stopped', 'suggested'):
            with self.subTest(state), self.store.connect() as db:
                db.execute('DELETE FROM routines')
                routines.create(db, 'Sum up my week', 'daily', NOW.date(), '09:00', NOW.replace(tzinfo=None), NOW.isoformat(), origin='template:birthdays', state=state)
                self.assertEqual(defaults.left(db, NOW), ['subscriptions', 'discover'])

    def test_they_count_neither_as_one_of_the_20_nor_as_knowing_routines(self):
        from machine.app import try_next
        self.look()
        now = NOW.replace(tzinfo=None)
        with self.store.connect() as db:
            for i in range(routines.MAX_ROUTINES):
                routines.create(db, f'Sum up deal {i}', 'daily', NOW.date(), '09:00', now, NOW.isoformat())
            with self.assertRaises(OwnerError):
                routines.create(db, 'Sum up one more', 'daily', NOW.date(), '09:00', now, NOW.isoformat())
            self.assertTrue(defaults.add(db, 'subscriptions', now, NOW.isoformat()))
            db.execute("DELETE FROM routines WHERE why IS NULL")
        source = Path(try_next.__file__).read_text()
        self.assertIn("coalesce(json_extract(why,'$.kind'),'')!='default'", source)


class FirstTodo(Base):
    def test_the_first_find_offers_turn_off_and_only_the_first(self):
        self.is_ready = {'birthdays': False, 'subscriptions': False}
        self.project()
        self.look()
        self.again(days=0)
        first = self.todos()[0]['id']
        with self.store.connect() as db:
            self.assertEqual(defaults.turned_on(db, first), {'id': self.row('discover')['id'], 'name': 'Discoveries'})
            card = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (first,)).fetchone())
            self.assertEqual(self.store.suggestion_result(card, db)['turned_on']['name'], 'Discoveries')
            defaults.first(db, self.row('discover')['id'], 'another')
            self.assertIsNone(defaults.turned_on(db, 'another'))
        self.app.action('routine_state', {'id': self.row('discover')['id'], 'to': 'stop'}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertIsNone(defaults.turned_on(db, first))
        self.move(NOW + dt.timedelta(days=9))
        self.assertEqual(self.look(), ['discover'])
        self.assertEqual(self.row('discover')['state'], 'stopped')

    def test_the_first_birthday_offers_it_and_facebook_is_left_out(self):
        self.look()
        template, offered = self.app.template('birthdays'), []
        with mock.patch.object(birthdays_app.birthdays, 'today', return_value=[{'id': 'p1', 'name': 'Ann'}, {'id': 'p2', 'name': 'Bo'}]), \
                mock.patch.object(type(template), 'birthdays_todo', lambda s, person, day: 'todo-' + person['id']), \
                mock.patch.object(type(template), 'birthdays_facebook_spawn', lambda s, *a: offered.append(a)):
            self.move(NOW + dt.timedelta(days=1))
            self.app._routine_defaults_at = -10 ** 9
            self.step()
            with self.store.connect() as db:
                self.assertEqual(defaults.turned_on(db, 'todo-p1')['name'], 'Birthdays')
                self.assertIsNone(defaults.turned_on(db, 'todo-p2'))
        self.assertEqual(self.last_run()['result'], 'Birthdays today: Ann, Bo.')
        self.assertEqual(offered, [])

    def test_when_there_is_something_to_work_with(self):
        birthdays, subs = self.app.template('birthdays'), self.app.template('subscriptions')
        self.assertFalse(READY['birthdays'](birthdays))
        self.assertFalse(READY['subscriptions'](subs))  # the older mail isn't in
        with mock.patch.object(subscriptions_app.routine_offers, 'older', return_value=300):
            self.assertFalse(READY['subscriptions'](subs))  # it is, and holds no charge
            with mock.patch.object(type(subs), 'subs_found', lambda s, soon=False: ['a charge']):
                self.assertTrue(READY['subscriptions'](subs))
        with mock.patch.object(birthdays_app.birthdays, 'known', return_value=True):
            self.assertTrue(READY['birthdays'](birthdays))

    def test_one_they_added_themselves_has_none(self):
        self.project()
        self.add()
        with self.store.connect() as db:
            self.assertIsNone(defaults.turned_on(db, self.todos()[0]['id']))

    def test_the_weekly_ones_share_four_a_week(self):
        self.project()
        with self.store.connect() as db:
            self.assertIsNone(self.left(db))  # nothing was turned on for them: as before
            defaults.add(db, 'discover', NOW.replace(tzinfo=None), NOW.isoformat())
            self.assertEqual(self.left(db), 4)
            for n, days in enumerate((1, 2, 3, 6, 9)):
                db.execute('INSERT INTO opportunity_items(suggestion_id,run_id,threads,created_at) VALUES(?,?,?,?)', (f's{n}', 'r', '[]', (NOW - dt.timedelta(days=days)).isoformat()))
            self.assertEqual(self.left(db), 0)
        self.again(days=0)
        self.assertEqual((self.prompts, self.todos(), self.last_run()['why']), ([], [], 'Enough new to-dos for this week'))

    def test_what_is_over_the_cap_is_left_out_by_the_pass_itself(self):
        from machine.routines import opportunities
        made = [{'value': 3, 'rank': n} for n in range(5)]
        self.assertEqual([len(opportunities.keep(made, n)) for n in (None, 1, 9)], [4, 1, 4])

    def left(self, db):
        from machine.routines import discoveries, opportunities
        opportunities.ensure(db); discoveries.ensure(db)
        return defaults.week_left(db, NOW)


class CanSearch(Base):
    def setUp(self):
        super().setUp()
        self.is_ready = {'birthdays': False, 'subscriptions': False}
        self.project()
        del self.app.discover_web_search
        self.path = Path(self.temp.name) / 'openclaw.json'
        self.app.config['openclaw_config'] = str(self.path)
        self.there, self.plan_ok = False, True
        for target, name, value in ((signin_search, 'provider_set_up', lambda *a: self.there), (signin_search.chatgpt_plan, 'takes', lambda *a: self.plan_ok),
                                    (signin_search.claude_print, 'ref', lambda config, model: model if str(model).startswith('claude') else None)):
            p = mock.patch.object(target, name, value); p.start(); self.addCleanup(p.stop)

    def on(self, model):
        self.path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': model}}}}))
        return signin_search.missing(self.app.config)

    def test_what_can_search(self):
        self.assertEqual([self.on(m) for m in ('included/gpt-6-luna', 'google/gemini', 'openai/gpt-6', 'claude-cli/opus')], ['ai', 'ai', '', ''])
        self.assertEqual(signin_search.missing({**self.app.config, 'meeting_prep_signin_search': False}), 'off')
        self.on('openai/gpt-6')
        self.assertEqual(signin_search.missing(self.app.config, lookups=False), 'lookups')
        self.plan_ok = False
        self.assertIsNone(signin_search.missing(self.app.config))  # OpenClaw's own sign-in may
        self.assertEqual(signin_search.missing({**self.app.config, 'openclaw_off': True}), 'ai')
        self.there = True
        self.assertEqual(self.on('included/gpt-6-luna'), '')
        self.there = None
        self.assertIsNone(self.on('included/gpt-6-luna'))

    def test_on_included_ai_it_does_not_come_on_and_a_run_says_why_without_a_model(self):
        self.on('included/gpt-6-luna')
        self.assertEqual(self.look(), [])
        self.add()
        self.assertEqual(self.prompts, [])
        run = self.last_run()
        self.assertEqual(run['state'], 'nothing')
        self.assertIn('Choose ChatGPT or Claude', run['why'])

    def test_with_their_own_chatgpt_it_comes_on(self):
        self.on('openai/gpt-6')
        self.assertEqual(self.look(), ['discover'])

    def test_a_search_that_failed_says_so_and_the_topic_stays_open(self):
        self.app.discover_web_search = lambda query: None
        self.add()
        self.assertEqual(self.last_run()['why'], 'The web search didn’t work this time')
        self.assertEqual(len(self.judges()), 0)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM discover_topics').fetchone()[0], 0)
        self.app.discover_web_search = lambda query: [dict(GRANT)]
        self.again()
        self.assertEqual(len(self.todos()), 1)


if __name__ == '__main__':
    unittest.main()
