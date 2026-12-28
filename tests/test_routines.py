"""Routines (machine/routines/core.py, machine/app/routines.py, docs/help/routines.md): work The Machine does on its own, on a rhythm. Plain
words to a rhythm and a time, one run per period (missed days don't stack, a period never runs twice), one run at a
time that waits for the usage budget, three honest ends (Ready, Nothing new, Didn't work: a run that ends without a
result didn't work), a result only from the run's own session, and the owner's Pause, Resume, Change when, Stop and Run
now from the dashboard only. Separate from recurring to-dos: only machine/todos/recurring.py's rhythm math is shared."""
import datetime as dt
import os
import shlex
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import machine.main as machine_main

from machine.routines import core as rt  # noqa: E402
from machine.app import routines as routines_app  # noqa: E402
from machine.store import review_pause  # noqa: E402
from machine.owner_error import OwnerError  # noqa: E402
from machine.actions import DASHBOARD_ACTIONS, OWNER_ACTIONS, ROUTINE_ACTIONS  # noqa: E402
from machine.prompts import bias  # noqa: E402

D, T = dt.date, dt.datetime
ACCOUNTS = [{'id': 'w', 'boundary': 'work:acme.example'}]
SESSION = 'agent:main:assistant-review-routine-'


class Words(unittest.TestCase):
    today = D(2026, 11, 7)  # a Saturday

    def test_a_routine_in_plain_words(self):
        got = rt.read('every Monday at 9, sum up my open deals', self.today)
        self.assertEqual((got['rule'], got['anchor'], got['at'], got['instructions']), ({'unit': 'week', 'n': 1}, D(2026, 11, 9), '09:00', 'Sum up my open deals'))
        self.assertEqual(rt.read('every weekday at 5:30pm list replies I owe', self.today)['at'], '17:30')
        self.assertEqual(rt.read('elke dag om 7 vat mijn mail samen', self.today)['at'], '07:00')

    def test_a_part_of_the_day_or_no_time(self):
        got = rt.read('every morning tell me what changed in my deals', self.today)
        self.assertEqual((got['rule']['unit'], got['at'], got['instructions']), ('day', '08:00', 'Tell me what changed in my deals'))
        self.assertEqual(rt.read('every Friday list deals that went quiet', self.today)['at'], rt.DEFAULT_AT)

    def test_what_is_missing_is_said(self):
        for words, said in (('', 'Say what it should do and when'), ('sum up my deals', 'Say when it should run'), ('every Monday', 'Say what it should do')):
            with self.assertRaisesRegex(ValueError, said):
                rt.read(words, self.today)
        with self.assertRaises(ValueError):
            rt.clean_at('25:00')


class Dates(unittest.TestCase):
    rule = {'unit': 'day', 'n': 1}

    def row(self, due, state='on', at='09:00'):
        return {'state': state, 'next_due': due, 'rule': '{"unit": "day", "n": 1}', 'anchor': '2026-11-01', 'at': at, 'until': None}

    def test_due_only_once_its_time_passed(self):
        self.assertIsNone(rt.due_period(self.row('2026-11-07'), T(2026, 11, 7, 8, 59)))
        self.assertEqual(rt.due_period(self.row('2026-11-07'), T(2026, 11, 7, 9, 0)), '2026-11-07')
        self.assertIsNone(rt.due_period(self.row('2026-11-07', state='paused'), T(2026, 11, 7, 10)))

    def test_missed_days_dont_stack(self):
        # off from Monday to Saturday morning: only the newest missed date runs (Friday's; Saturday's is at 9)
        self.assertEqual(rt.due_period(self.row('2026-11-02'), T(2026, 11, 7, 8)), '2026-11-06')

    def test_the_first_date(self):
        self.assertEqual(rt.first_due(self.rule, D(2026, 11, 7), '09:00', T(2026, 11, 7, 8)), D(2026, 11, 7))
        self.assertEqual(rt.first_due(self.rule, D(2026, 11, 7), '09:00', T(2026, 11, 7, 10)), D(2026, 11, 8))
        week = {'unit': 'week', 'n': 1}
        self.assertEqual(rt.first_due(week, D(2026, 11, 2), '09:00', T(2026, 11, 7, 10)), D(2026, 11, 9))


class Runs(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'timezone': 'Europe/Brussels',
                           'openclaw_state': self.temp.name + '/none.sqlite'}  # no OpenClaw jobs (test_routine_imports.py)
        self.store.accounts = self.app.config['accounts']  # as the App sets it (machine/main.py)
        self.now = T(2026, 11, 9, 6, 0)  # a Monday, early
        for name, value in (('routines_now', lambda s: self.now), ('background_pause', lambda s, **k: self.paused),
                            ('background_spaced', lambda s: True), ('background_started', lambda s: None),
                            ('preparation_gateway', lambda s, request: self.gateway(request)),
                            ('routine_spawn', lambda s, target, run_id: target(run_id))):  # script steps inline
            p = patch.object(machine_main.App, name, value); p.start(); self.addCleanup(p.stop)
        self.paused, self.sent, self.answer = None, [], {'start': {'status': 'admitted'}, 'status': {'status': 'pending'}}

    def gateway(self, request):
        self.sent.append(request)
        return self.answer.get(request['action'], {'status': 'unavailable'})

    def act(self, name, owner=True, **args):
        return self.app.action(name, args, owner_dashboard=owner)

    def runs(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM routine_runs ORDER BY started_at')]

    def make(self, words='every Monday at 9, sum up my open deals'):
        return self.act('routine_new', words=words)['made']

    def test_only_the_owner_on_the_dashboard_makes_and_changes_routines(self):
        with self.assertRaises(ValueError):
            self.act('routine_new', owner=False, words='every Monday at 9, sum up my open deals')
        rid = self.make()
        for name, args in (('routine_state', {'id': rid, 'to': 'pause'}), ('routine_run_now', {'id': rid}), ('routine_when', {'id': rid, 'words': 'every day'})):
            with self.assertRaises(ValueError):
                self.act(name, owner=False, **args)
        self.assertTrue(ROUTINE_ACTIONS <= OWNER_ACTIONS & DASHBOARD_ACTIONS)
        self.assertNotIn('routine_result', OWNER_ACTIONS | DASHBOARD_ACTIONS)

    def test_a_run_that_can_never_start_ends_at_once(self):
        self.make()
        self.now = T(2026, 11, 9, 9, 1)
        self.answer['start'] = {'status': 'error', 'error': 'prompt_too_long', 'error_phase': 'runtime'}
        for _ in range(3):
            self.app.routines_step()
        self.assertEqual(len([s for s in self.sent if s['action'] == 'start']), 1)
        run, = self.runs()
        self.assertEqual((run['state'], run['error']), ('failed', 'prompt_too_long'))

    def test_a_due_run_starts_once_and_its_report_is_its_result(self):
        rid = self.make()
        self.app.routines_step()
        self.assertEqual(self.sent, [])  # 6:00, due at 9:00
        self.now = T(2026, 11, 9, 9, 1)
        self.app.routines_step()
        start = [s for s in self.sent if s['action'] == 'start']
        self.assertEqual(len(start), 1)
        self.assertEqual((start[0]['kind'], start[0]['background']), ('routine', True))
        self.assertIn('never send', start[0]['message'])
        self.assertIn(bias.PLAIN_WRITING, start[0]['message'])  # a draft it leaves is written plainly (machine/prompts/bias.py)
        run = self.runs()[0]
        self.assertEqual((run['period'], run['state'], bool(run['admitted_at'])), ('2026-11-09', 'running', True))
        self.app.routines_step(); self.app.routines_step()  # still running: never a second start, never a second run
        self.assertEqual(len([s for s in self.sent if s['action'] == 'start']), 1)
        self.assertEqual(len(self.runs()), 1)
        # the result comes from the run's own session only
        for args, owner in (({'text': 'x'}, False), ({'text': 'x', '_routine_session': SESSION + 'f' * 32}, False),
                            ({'text': 'x', '_routine_session': SESSION + run['id']}, True)):
            with self.assertRaises(ValueError):
                self.act('routine_result', owner=owner, **args)
        self.act('routine_result', owner=False, _routine_session=SESSION + run['id'], text='**2 deals** went quiet.')
        with self.assertRaisesRegex(ValueError, 'over'):
            self.act('routine_result', owner=False, _routine_session=SESSION + run['id'], text='again')
        self.answer['status'] = {'status': 'ok'}
        self.app.routines_step()
        mine = self.app.routines_view()['routines'][0]
        self.assertEqual(mine['id'], rid)
        self.assertEqual((mine['runs'][0]['state'], mine['runs'][0]['result'], mine['next_due']), ('ready', '**2 deals** went quiet.', '2026-11-16'))

    def test_before_its_first_run_a_routine_has_a_short_name_from_its_words(self):
        words = 'check what shipped functionally for the project in the open source repository and summarize it for the blog'
        rid = self.make('every Friday at 4, ' + words)
        mine = self.app.routines_view()['routines'][0]
        self.assertEqual(mine['name'], 'Check what shipped')  # a phone's title line, never the whole prompt cut short
        self.assertLessEqual(len(mine['name']), rt.PLACEHOLDER_MAX)
        with self.store.connect() as db:  # one made before names were short: it gets short, and its first run still names it
            db.execute('UPDATE routines SET name=? WHERE id=?', (rt._long_name_of(mine['instructions']), rid))
            self.assertGreater(len(db.execute('SELECT name FROM routines').fetchone()[0]), 60)
            rt.ensure(db)
            row = db.execute('SELECT * FROM routines WHERE id=?', (rid,)).fetchone()
        self.assertEqual(row['name'], 'Check what shipped')
        self.assertTrue(rt.needs_name(row))
        self.act('routine_run_now', id=rid); self.app.routines_step()
        self.app.action('routine_result', {'_routine_session': SESSION + self.runs()[-1]['id'], 'text': 'ok', 'name': 'Shipped this week'}, owner_dashboard=False)
        self.assertEqual(self.app.routines_view()['routines'][0]['name'], 'Shipped this week')

    def test_the_first_run_names_a_routine_and_edit_keeps_its_name_unless_it_no_longer_fits(self):
        rid = self.make('every Monday at 9, sum up last week\'s team standup from the chat and the calendar')
        start = lambda: [s for s in self.sent if s['action'] == 'start'][-1]['message']
        result = lambda name: self.app.action('routine_result', {'_routine_session': SESSION + self.runs()[-1]['id'], 'text': 'ok', 'name': name}, owner_dashboard=False)
        self.act('routine_run_now', id=rid); self.app.routines_step()
        self.assertIn('Also pass name: a short name', start())  # no model call of its own: the run it does anyway
        result('Weekly team standup')
        self.assertEqual(self.app.routines_view()['routines'][0]['name'], 'Weekly team')  # at most 18, cut at a word
        self.answer['status'] = {'status': 'ok'}; self.app.routines_step(); del self.answer['status']
        self.act('routine_run_now', id=rid); self.app.routines_step()
        self.assertNotIn('Also pass name', start())
        result('Something else')  # named already: a run never renames it by itself
        self.assertEqual(self.app.routines_view()['routines'][0]['name'], 'Weekly team')
        self.answer['status'] = {'status': 'ok'}; self.app.routines_step(); del self.answer['status']
        self.act('routine_edit', id=rid, words='Sum up last week\'s team standup and the blockers')
        self.assertEqual(self.app.routines_view()['routines'][0]['name'], 'Weekly team')  # Edit keeps it
        self.act('routine_run_now', id=rid); self.app.routines_step()
        self.assertIn('Its name is "Weekly team": pass it again unless it no longer fits.', start())
        result('Standup blockers')
        self.assertEqual(self.app.routines_view()['routines'][0]['name'], 'Standup blockers')

    def test_a_run_that_ends_without_a_result_didnt_work(self):
        self.make('every day at 7 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 7, 1)
        self.app.routines_step()
        self.answer['status'] = {'status': 'ok'}
        self.app.routines_step()
        run = self.app.routines_view()['routines'][0]['runs'][0]
        self.assertEqual((run['state'], run['why']), ('failed', 'It finished without a result.'))
        self.assertNotIn('error', run)

    def test_a_run_past_its_time_is_stopped(self):
        self.make('every day at 7 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 7, 1)
        self.app.routines_step()
        with self.store.connect() as db:
            db.execute("UPDATE routine_runs SET admitted_at='2026-01-01T05:00:00+00:00'")
        self.answer['stop'] = {'status': 'timed_out', 'error': 'runtime_timeout'}
        self.app.routines_step()
        self.assertEqual(self.sent[-1]['action'], 'stop')
        self.assertEqual(self.app.routines_view()['routines'][0]['runs'][0]['why'], 'It tries again at 07:02.')

    def ends(self, error, at):
        """The turn that is going ends with this error at that time."""
        self.now = at
        self.answer['status'] = {'status': 'lost' if error == 'runtime_lost' else 'error', 'error': error}
        self.app.routines_step()
        self.answer['status'] = {'status': 'pending'}

    def shown(self):
        run = self.app.routines_view()['routines'][0]['runs'][0]
        self.assertFalse({'error', 'retry_at'} & set(run))
        return run['state'], run['why']

    def test_a_run_that_was_cut_off_is_tried_again_that_day_with_longer_pauses(self):
        self.make('every day at 7 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 7, 1)
        self.app.routines_step()
        ids = [self.runs()[0]['id']]
        for error, at, then in (('runtime_lost', (7, 5), (7, 6)), ('connection_error', (7, 7), (7, 17)), ('rate_limited', (7, 20), (7, 50)), ('provider_error', (8, 0), (10, 0))):
            self.ends(error, T(2026, 11, 9, *at))
            self.assertEqual(self.shown(), ('failed', f'It tries again at {then[0]:02}:{then[1]:02}.'))
            starts = len(self.starts())
            self.now = T(2026, 11, 9, *then) - dt.timedelta(minutes=1)
            self.app.routines_step()
            self.assertEqual(len(self.starts()), starts)  # not before its time
            self.now = T(2026, 11, 9, *then)
            self.app.routines_step()
            self.assertEqual(len(self.starts()), starts + 1)
            run, = self.runs()  # still the one run of its date
            self.assertEqual((run['state'], run['period'], run['id'] in ids), ('running', '2026-11-09', False))
            ids.append(run['id'])
        for old in ids[:-1]:  # a turn that was only thought to be over
            with self.assertRaises(ValueError):
                self.app.action('routine_result', {'text': 'Twice', '_routine_session': f'agent:main:assistant-review-routine-{old}'})
        self.app.action('routine_result', {'text': 'Once', '_routine_session': f'agent:main:assistant-review-routine-{ids[-1]}'})
        self.assertEqual([(r['state'], r['result'], r['error']) for r in self.runs()], [('ready', 'Once', None)])

    def test_it_stops_trying_when_its_tries_or_its_day_are_over(self):
        self.make('every day at 7 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 7, 1)
        self.app.routines_step()
        for hour in (8, 10, 12, 14):
            self.ends('runtime_error', T(2026, 11, 9, hour))
            self.now = T(2026, 11, 9, hour + 2)
            self.app.routines_step()
        self.ends('runtime_error', T(2026, 11, 9, 17))
        self.assertEqual(self.shown(), ('failed', 'Something went wrong. It tries again next time.'))
        self.now = T(2026, 11, 10, 7, 1)  # its next date: a run of its own
        self.app.routines_step()
        self.assertEqual([(r['period'], r['state']) for r in self.runs()], [('2026-11-09', 'failed'), ('2026-11-10', 'running')])
        self.ends('connection_error', T(2026, 11, 10, 23, 59, 30))  # tomorrow is another run's
        self.assertEqual(self.runs()[-1]['state'], 'failed')

    def test_a_try_that_never_got_its_turn_ends_with_its_day_and_a_paused_routine_tries_no_more(self):
        rid = self.make('every day at 7 tell me what changed in my deals')
        for day, change in ((9, None), (10, 'pause')):
            self.now = T(2026, 11, day, 7, 1)
            self.app.routines_step()
            self.ends('usage_limited', T(2026, 11, day, 7, 5))
            starts = len(self.starts())
            if change:
                self.act('routine_state', id=rid, to=change)
            self.paused = 'usage'  # the limit still holds
            self.now = T(2026, 11, day, 23) if change else T(2026, 11, day + 1, 0, 1)
            self.app.routines_step()
            self.paused = None
            self.assertEqual((len(self.starts()), self.runs()[-1]['state'], self.runs()[-1]['error']), (starts, 'failed', 'usage_limited'))

    def test_what_another_try_would_not_change_is_over_at_once(self):
        self.make('every day at 7 tell me what changed in my deals')
        for day, error in ((9, 'no_result'), (10, 'auth_failed'), (11, 'prompt_too_long')):
            self.now = T(2026, 11, day, 7, 1)
            self.app.routines_step()
            self.ends(error, T(2026, 11, day, 7, 5))
            self.assertEqual(self.runs()[-1]['state'], 'failed', error)

    def test_a_sign_in_that_ended_is_waited_for_also_when_it_is_back_already(self):
        self.make('every day at 7 tell me what changed in my deals')
        for day, key, state in ((9, False, 'running'), (10, True, 'failed')):
            with self.subTest(key=key), patch('machine.app.routines.openclaw_off.on', return_value=True), patch('machine.app.routines.key_configured', return_value=key), \
                    patch.object(machine_main.App, 'plan_waits', lambda app: None), patch.object(machine_main.App, 'ai_away', lambda app, db=None: False):
                self.now = T(2026, 11, day, 7, 1)
                self.app.routines_step()
                self.ends('auth_failed', T(2026, 11, day, 7, 5))
                self.assertEqual((self.runs()[-1]['state'], bool(self.runs()[-1]['retry_at'])), (state, not key))

    def test_a_draft_is_made_once_however_often_it_is_tried(self):
        rid = self.make('every day at 7 draft a reply about the chairs')
        with self.store.connect() as db:
            db.execute("UPDATE routines SET origin='chat' WHERE id=?", (rid,))
        self.now, ids = T(2026, 11, 9, 7, 1), []
        self.app.routines_step()
        ids.append(self.runs()[0]['id'])
        self.ends('runtime_lost', T(2026, 11, 9, 7, 2))
        self.now = T(2026, 11, 9, 7, 3)
        self.app.routines_step()
        ids.append(self.runs()[0]['id'])
        with patch.object(machine_main.App, 'routine_draft_voice', lambda *a: None), patch.object(machine_main.App, 'routine_draft_todo') as made:
            for run in (ids[0], ids[1], ids[1], ids[0]):
                args = {'text': 'A draft is ready.', 'draft': {'title': 'Reply about the chairs', 'text': 'Fourteen chairs is fine.'},
                        '_routine_session': f'agent:main:assistant-review-routine-{run}'}
                try:
                    self.app.action('routine_result', args)
                except ValueError:
                    pass
        self.assertEqual([c.args[1] for c in made.call_args_list], [ids[1]])

    def test_a_draft_outlives_the_run_and_the_app_that_made_it(self):
        self.make('every day at 7 draft a reply about the chairs')
        args = {'text': 'A draft is ready.', 'draft': {'title': 'Reply about the chairs', 'text': 'Fourteen chairs is fine.'}}

        def todos():
            with self.store.connect() as db:
                return db.execute("SELECT title,body FROM suggestions WHERE dedupe_key LIKE 'routine-draft:%' ORDER BY rowid").fetchall()
        for day, voice, end in ((9, 'Short and plain.', 'runtime_lost'), (10, None, None)):
            with self.subTest(voice=voice), patch.object(machine_main.App, 'routine_draft_voice', lambda *a: voice):
                self.now = T(2026, 11, day, 7, 1)
                self.app.routines_step()
                run = self.runs()[-1]['id']
                report = lambda: self.app.action('routine_result', {**args, '_routine_session': f'agent:main:assistant-review-routine-{run}'})  # noqa: E731,B023
                before = len(todos())
                if voice:  # told to say it once more in the owner's voice, and killed before it does
                    self.assertFalse(report()['saved'])
                    self.ends(end, T(2026, 11, day, 7, 2))
                else:  # the app is killed between the report and the to-do
                    with patch.object(machine_main.App, 'routine_draft_kept', side_effect=SystemExit), self.assertRaises(SystemExit):
                        report()
                self.assertEqual((self.runs()[-1]['id'], self.runs()[-1]['state'], len(todos())), (run, 'ready', before))
                for _ in range(2):
                    self.app.routines_step()
                self.assertEqual((len(todos()), todos()[-1]['body']), (before + 1, 'Fourteen chairs is fine.'))
                self.assertIsNone(self.runs()[-1]['draft'])

    def test_a_first_draft_said_again_makes_no_todo_of_a_test_run_nor_once_it_is_withdrawn(self):
        rid = self.make('every day at 9 draft a post about what shipped')
        said = {'text': 'Would post on X: two things shipped.', 'draft': {'title': 'Post on X about the search', 'text': 'Two things shipped.'}}
        for start, last in ((('routine_try', {'words': 'Draft a short post about what shipped'}), said), (('routine_run_now', {}), {'nothing': True, 'why': 'Nothing shipped'}),
                            (('routine_run_now', {}), {'text': 'Nothing worth a post shipped.'})):
            with self.subTest(start=start[0], last=list(last)), patch.object(machine_main.App, 'routine_draft_voice', side_effect=['Short and plain.', '']):
                self.act(start[0], id=rid, **start[1]); self.app.routines_step()
                run = SESSION + self.runs()[-1]['id']
                self.assertFalse(self.app.action('routine_result', {'_routine_session': run, **said})['saved'])
                self.assertTrue(self.app.action('routine_result', {'_routine_session': run, **last})['saved'])
                self.answer['status'] = {'status': 'ok'}
                self.app.routines_step()
                self.app.routines_step()
                del self.answer['status']
                self.assertIsNone(self.runs()[-1]['draft'])
                with self.store.connect() as db:
                    self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)

    def test_the_clock_that_changes_neither_breaks_nor_doubles_it(self):
        """Every hour, on the night the clock goes back (the same hour comes twice) and the one it goes forward."""
        self.make('every hour check my deals')
        for day, hours in ((T(2026, 10, 25), (1, 2, 2, 3)), (T(2027, 3, 28), (0, 1, 3, 4))):
            for hour in hours:
                self.now = day.replace(hour=hour, minute=20)
                self.app.routines_step()
                self.ends('connection_error', day.replace(hour=hour, minute=22))
                self.now = day.replace(hour=hour, minute=40)
                self.app.routines_step()
        periods = [r['period'] for r in self.runs()]
        self.assertEqual(len(periods), len(set(periods)))

    def test_run_now_and_run_again_start_the_same_run_at_once(self):
        rid = self.make('every day at 7 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 7, 1)
        self.app.routines_step()
        for name in ('routine_run_now', 'routine_run_again'):
            with self.assertRaisesRegex(OwnerError, 'running already'):
                self.act(name, id=rid)
        self.ends('runtime_lost', T(2026, 11, 9, 7, 5))
        self.act('routine_run_now', id=rid)
        self.app.routines_step()
        self.assertEqual((len(self.starts()), len(self.runs())), (2, 1))
        self.ends('no_result', T(2026, 11, 9, 7, 9))
        self.assertEqual(self.runs()[0]['state'], 'failed')
        self.act('routine_run_again', id=rid)
        self.app.routines_step()
        run, = self.runs()
        self.assertEqual((len(self.starts()), run['state'], run['period'], run['error']), (3, 'running', '2026-11-09', None))
        self.app.action('routine_result', {'text': 'Once', '_routine_session': f'agent:main:assistant-review-routine-{run["id"]}'})
        with self.assertRaisesRegex(OwnerError, 'nothing to run again'):
            self.act('routine_run_again', id=rid)
        with self.assertRaises(ValueError):
            self.act('routine_run_again', owner=False, id=rid)

    def test_it_waits_for_the_budget_and_runs_one_at_a_time(self):
        self.make('every day at 7 tell me what changed in my deals')
        self.make('every day at 7 list replies I owe')
        self.now = T(2026, 11, 9, 7, 1)
        self.paused = {'window': '5h', 'limited': False}
        self.app.routines_step()
        self.assertEqual(self.sent, [])
        self.paused = None
        self.app.routines_step(); self.app.routines_step()
        self.assertEqual(len([s for s in self.sent if s['action'] == 'start']), 1)
        self.assertEqual(sum(bool(r['admitted_at']) for r in self.runs()), 1)

    def test_a_run_that_couldnt_start_all_day_didnt_work(self):
        self.make('every day at 7 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 7, 1)
        self.paused = {'window': 'limit', 'limited': True}
        self.app.routines_step()
        with self.store.connect() as db:
            db.execute("UPDATE routine_runs SET started_at='2026-01-01T05:00:00+00:00'")
        self.app.routines_step()
        self.assertEqual(self.runs()[0]['state'], 'failed')

    def test_every_run_held_all_day_ends_not_only_the_oldest(self):
        self.make('every day at 7 tell me what changed in my deals')
        self.make('every day at 7 list replies I owe')
        self.now = T(2026, 11, 9, 7, 1)
        self.paused = {'window': 'limit', 'limited': True}
        self.app.routines_step()
        with self.store.connect() as db:
            db.execute("UPDATE routine_runs SET started_at='2026-01-01T05:00:00+00:00'")
        self.app.routines_step()
        self.assertEqual([(r['state'], r['error']) for r in self.runs()], [('failed', 'not_started')] * 2)

    def started(self):
        return [s['job_id'] for s in self.sent if s['action'] == 'start']

    def review(self, **values):
        with self.store.connect() as db:
            db.execute('DELETE FROM review_runs')
            row = {'run_id': 'r', 'status': 'running', 'started_at': dt.datetime.now(dt.timezone.utc).isoformat(), **values}
            known = {r['name']: r for r in db.execute('PRAGMA table_info(review_runs)')}
            row.update({n: '' for n, r in known.items() if r['notnull'] and r['dflt_value'] is None and n not in row})
            db.execute(f"INSERT INTO review_runs({','.join(row)}) VALUES({','.join('?' * len(row))})", list(row.values()))

    def waits(self):
        with self.store.connect() as db:
            return (review_pause.report(db, review_pause.ROUTINES) or {}).get('window')

    def test_it_starts_at_its_time_whatever_just_ran(self):
        # planned 10:00; a review that started and ended a minute before took the gap between background turns
        self.make('every day at 10 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 9, 59, 50)
        with patch.object(machine_main.App, 'background_spaced', lambda s: False):
            self.app.routines_step()
            self.assertEqual(self.runs(), [])
            self.now = T(2026, 11, 9, 10, 0, 20)  # the next look: one each half minute
            self.app.routines_step()
        self.assertEqual(len(self.started()), 1)
        self.assertIsNone(self.waits())

    def test_it_starts_at_its_time_when_the_app_restarts_just_before(self):
        self.make('every day at 10 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 9, 59, 50)
        self.app.routines_step()
        again = object.__new__(machine_main.App); again.store, again.config = self.store, self.app.config
        self.now = T(2026, 11, 9, 10, 0, 25)
        with patch.object(machine_main.App, 'background_spaced', lambda s: False):
            again.routines_step()
            again.routines_step()
        self.assertEqual(len(self.started()), 1)

    def test_two_at_the_same_time_go_one_after_the_other(self):
        self.make('every day at 10 tell me what changed in my deals')
        self.make('every day at 10 list replies I owe')
        self.now = T(2026, 11, 9, 10, 0, 20)
        with patch.object(machine_main.App, 'background_spaced', lambda s: False):
            self.app.routines_step()
            self.app.routines_step()
            self.assertEqual((len(self.started()), self.waits()), (1, 'busy'))
            first, = self.started()
            with self.store.connect() as db:
                rt.finish(db, first, 'ready', self.app.routines_stamp())
            self.app.routines_step()  # no gap between them
        self.assertEqual(len(set(self.started())), 2)

    def test_the_budget_still_holds_it(self):
        self.make('every day at 10 tell me what changed in my deals')
        self.now, self.paused = T(2026, 11, 9, 10, 0, 20), {'window': '5h', 'until': None, 'limited': False}
        self.app.routines_step()
        self.assertEqual((self.started(), self.waits()), ([], '5h'))
        self.paused = None
        self.app.routines_step()
        self.assertEqual(len(self.started()), 1)

    def test_with_little_memory_and_openclaw_a_running_review_ends_first(self):
        self.make('every day at 10 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 10, 0, 20)
        self.review()
        small = patch.object(routines_app.os, 'sysconf', lambda name: 4096 if name == 'SC_PAGE_SIZE' else 4 * 1024 ** 3 // 4096)
        with small:
            self.app.routines_step()
            self.assertEqual((self.started(), self.waits()), ([], 'gap'))
            self.app.config['openclaw_off'] = True  # our own engine is small
            self.assertFalse(self.app.small_with_openclaw())
            del self.app.config['openclaw_off']
            waited = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=routines_app.SPACED_WAIT + 60)).isoformat()
            with self.store.connect() as db:
                db.execute('UPDATE routine_runs SET started_at=?', (waited,))
            self.app.routines_step()  # never longer than this
        self.assertEqual(len(self.started()), 1)

    def test_with_little_memory_and_no_review_it_starts_at_its_time(self):
        self.make('every day at 10 tell me what changed in my deals')
        self.now = T(2026, 11, 9, 10, 0, 20)
        self.review(status='succeeded')
        with patch.object(machine_main.App, 'small_with_openclaw', lambda s: True):
            self.app.routines_step()
        self.assertEqual(len(self.started()), 1)

    def test_only_sorting_waits_for_the_gap_and_never_for_long(self):
        now = dt.datetime.now(dt.timezone.utc)
        run = lambda period, ago=0: {'period': period, 'started_at': (now - dt.timedelta(seconds=ago)).isoformat()}  # noqa: E731
        with patch.object(machine_main.App, 'background_spaced', lambda s: False):
            self.assertTrue(self.app.routine_held(run('sort:1')))
            self.assertFalse(self.app.routine_held(run('sort:1', routines_app.SPACED_WAIT + 60)))
            for period in ('event:1', '2026-11-09', '2026-11-09T10:00', 'now:1', 'test:1'):
                self.assertFalse(self.app.routine_held(run(period)), period)

    def test_run_now_goes_ahead_of_a_scheduled_run_that_waits(self):
        self.make('every day at 7 tell me what changed in my deals')
        later = self.make('every day at 18 list replies I owe')
        self.now = T(2026, 11, 9, 7, 1)
        with patch.object(machine_main.App, 'small_with_openclaw', lambda s: True), patch.object(machine_main.App, 'review_runs', lambda s: True):
            self.app.routines_step()  # the 7:00 run waits for the review
            self.assertEqual(self.sent, [])
            self.act('routine_run_now', id=later)
            self.app.routines_step()
        start, = [s for s in self.sent if s['action'] == 'start']
        pressed, = [r for r in self.runs() if r['period'].startswith('now:')]
        self.assertEqual(start['job_id'], pressed['id'])

    def test_a_step_that_hangs_ends_its_run_and_the_next_one_goes(self):
        first = self.make('every day at 7 tell me what changed in my deals')
        self.make('every day at 7 list replies I owe')
        self.now = T(2026, 11, 9, 7, 1)
        with patch.object(machine_main.App, 'routine_held', lambda s, run: True):
            self.app.routines_step()  # both wait
        hung, = [r for r in self.runs() if r['routine_id'] == first]
        self.app._routine_steps = {hung['id']: routines_app.time.monotonic() - routines_app.STOP_AFTER - 1}
        self.app.routines_step()
        ended = {r['routine_id']: r for r in self.runs()}[first]
        self.assertEqual((ended['state'], ended['error']), ('failed', 'runtime_timeout'))
        card, = [r for r in self.app.routines_view()['routines'] if r['id'] == first]
        self.assertEqual(card['runs'][0]['why'], 'It took too long.')
        self.app._routine_steps = {}  # its thread ended
        self.app.routines_step()
        self.assertEqual(len([s for s in self.sent if s['action'] == 'start']), 1)

    def test_run_now_pause_resume_change_and_stop(self):
        rid = self.make()
        self.act('routine_run_now', id=rid)
        with self.assertRaisesRegex(ValueError, 'running already'):
            self.act('routine_run_now', id=rid)
        self.assertTrue(self.runs()[0]['period'].startswith('now:'))
        self.act('routine_state', id=rid, to='pause')
        self.now = T(2026, 11, 20, 10)
        self.act('routine_state', id=rid, to='resume')  # what was missed while paused doesn't run
        self.assertEqual(self.app.routines_view()['routines'][0]['next_due'], '2026-11-23')
        self.act('routine_when', id=rid, words='every weekday at 8')
        r = self.app.routines_view()['routines'][0]
        self.assertEqual((r['rule']['unit'], r['at'], r['next_due']), ('weekday', '08:00', '2026-11-23'))
        self.act('routine_state', id=rid, to='stop')
        self.assertEqual(self.app.routines_view()['routines'], [])
        with self.assertRaisesRegex(ValueError, 'gone'):
            self.act('routine_run_now', id=rid)

    def test_edit_changes_what_it_does_and_keeps_when_and_its_runs(self):
        rid = self.make()
        self.act('routine_run_now', id=rid)
        before = self.app.routines_view()['routines'][0]
        with self.assertRaises(ValueError):
            self.act('routine_edit', owner=False, id=rid, words='Sum up my won deals')
        with self.assertRaisesRegex(ValueError, 'Say what it should do'):
            self.act('routine_edit', id=rid, words=' ')
        self.act('routine_edit', id=rid, words='Sum up my won deals.  And the lost ones')
        r = self.app.routines_view()['routines'][0]
        self.assertEqual((r['instructions'], r['name']), ('Sum up my won deals. And the lost ones', 'Sum up my won deals'))
        self.assertEqual((r['rule'], r['at'], r['next_due'], len(r['runs'])), (before['rule'], before['at'], before['next_due'], 1))
        with self.store.connect() as db:  # a name of its own stays
            db.execute("UPDATE routines SET name='Deals'")
        self.act('routine_edit', id=rid, words='Sum up my open deals')
        self.assertEqual(self.app.routines_view()['routines'][0]['name'], 'Deals')

    def test_edit_takes_the_owners_name_and_no_run_renames_it(self):
        rid = self.make('every Monday at 9 sum up my open deals')
        edit = lambda words, **more: self.app.action('routine_edit', {'id': rid, 'words': words, **more}, owner_dashboard=True)  # noqa: E731 (act's own name)
        for bad, why in (('  ', 'Give it a name'), ('x' * 81, 'under 80 characters')):
            with self.assertRaisesRegex(ValueError, why):
                edit('Sum up my open deals', name=bad)
        self.assertEqual(self.app.routines_view()['routines'][0]['name'], 'Sum up my open deals')  # nothing kept
        edit('Sum up my open deals', name='  Deals   digest ')
        r = self.app.routines_view()['routines'][0]
        self.assertEqual((r['name'], r['instructions']), ('Deals digest', 'Sum up my open deals'))
        edit('Sum up my won deals')  # new words keep the owner's name
        self.assertEqual(self.app.routines_view()['routines'][0]['name'], 'Deals digest')
        with self.store.connect() as db:
            row = rt.get(db, rid)
            self.assertFalse(rt.needs_name(row))  # a run never asks for a name
            rt.named(db, rid, 'Won deals', 'now')
            rt.ensure(db)
        self.assertEqual(self.app.routines_view()['routines'][0]['name'], 'Deals digest')
        edit('Sum up my won deals', name='Sum up my won deals')  # even the words' own start
        with self.store.connect() as db:
            self.assertFalse(rt.needs_name(rt.get(db, rid)))

    def test_change_names_a_new_one_on_trial_and_its_words_never_rename_it(self):
        tr = lambda **args: self.app.action('routine_try', args, owner_dashboard=True)  # noqa: E731 (act's own name)
        rid = tr(words='every Monday at 9, sum up my open deals')['made']

        def done():  # its test run ended: the next Change may run
            with self.store.connect() as db:
                db.execute("UPDATE routine_runs SET state='ready',result='x'")
        done()
        tr(id=rid, words='Sum up my open deals', name='  Deals   digest ')
        done()
        r = self.app.routines_view()['trying'][0]
        self.assertEqual(r['name'], 'Deals digest')
        tr(id=rid, words='Sum up my won deals')  # new words keep the owner's name
        done()
        with self.store.connect() as db:
            row = rt.get(db, rid, ('trying',))
            self.assertEqual(row['name'], 'Deals digest')
            self.assertFalse(rt.needs_name(row))
        with self.assertRaisesRegex(ValueError, 'Give it a name'):
            tr(id=rid, words='Sum up my won deals', name=' ')

    def tables(self):
        """Every row outside the routines' own tables: a test run must leave them as they were. data_stamps only counts
        writes to tables the to-dos' views read (routines among them), for their cache. Why the next run waits is kept
        in milestones (review_pause.ROUTINES)."""
        with self.store.connect() as db:
            names = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'routine%' "
                                               "AND name NOT LIKE 'sqlite_%' AND name<>'data_stamps'")]
            return {n: [tuple(r) for r in db.execute(f'SELECT * FROM "{n}"') if r[0] != review_pause.ROUTINES] for n in names}

    def report(self, text, **more):
        self.app.action('routine_result', {'_routine_session': SESSION + self.runs()[-1]['id'], 'text': text, **more}, owner_dashboard=False)
        self.answer['status'] = {'status': 'ok'}; self.app.routines_step(); del self.answer['status']

    def test_a_new_routine_is_tried_first_and_kept_only_on_add(self):
        before = self.tables()
        rid = self.act('routine_try', words='every Monday at 9, sum up last week\'s team standup from the chat')['made']
        view = self.app.routines_view()
        self.assertEqual(view['routines'], [])  # not kept, not scheduled
        self.assertEqual((view['trying'][0]['id'], view['trying'][0]['test']['state'], view['trying'][0]['next_due']), (rid, 'running', None))
        with self.assertRaisesRegex(ValueError, 'running already'):  # one run per press
            self.act('routine_try', id=rid, words='Sum up the standup')
        self.app.routines_step()
        start = [s for s in self.sent if s['action'] == 'start']
        self.assertEqual(len(start), 1)  # the owner pressed it: no wait for the next date
        self.assertEqual(start[0]['kind'], 'routine')  # the plugin's read-only routine session (test_review_hooks.mjs)
        self.assertIn('This is a test run', start[0]['message'])
        self.report('**3 blockers** this week.', name='Team standup')
        # dry: nothing outside the routine's own rows changed, and the Gateway only started it and asked how it went
        self.assertEqual(self.tables(), before)
        self.assertLessEqual({s['action'] for s in self.sent}, {'start', 'status'})
        trying = self.app.routines_view()['trying'][0]
        self.assertEqual((trying['name'], trying['test']['result'], trying['runs']), ('Team standup', '**3 blockers** this week.', []))
        self.act('routine_accept', id=rid)
        view = self.app.routines_view()
        self.assertEqual(view['trying'], [])
        mine = view['routines'][0]
        self.assertEqual((mine['state'], mine['next_due'], mine['test']), ('on', '2026-11-09', None))
        self.assertEqual(mine['runs'][0]['result'], '**3 blockers** this week.')  # Add keeps what it showed

    def test_cancel_drops_a_new_one_and_another_try_replaces_it(self):
        first = self.act('routine_try', words='every day at 7, tell me what changed in my deals')['made']
        second = self.act('routine_try', words='every Friday, sum up my week')['made']
        self.assertEqual([r['id'] for r in self.app.routines_view()['trying']], [second])  # one at a time
        self.act('routine_state', id=second, to='stop')
        self.assertEqual(self.app.routines_view()['trying'], [])
        self.assertEqual(self.runs(), [])
        with self.assertRaises(ValueError):
            self.act('routine_accept', id=first)

    def test_a_job_that_ends_in_a_post_reads_up_to_it_and_drafts_it(self):
        words = 'every day at 9, check what shipped in the open source repo and draft a short post on X'
        rid = self.make(words)
        post = {'title': 'Post on X about the faster search', 'text': 'Two new things shipped today.', 'act': 'post'}
        self.act('routine_try', id=rid, words='Check what shipped in the open source repo and draft a short post on X'); self.app.routines_step()
        start = [s for s in self.sent if s['action'] == 'start'][-1]['message']
        for said in ('the browser to look', 'gh or git commands that only read', 'Would post on X', 'nothing goes out.',
                     'what it is about and where it goes, specific and short', 'act: post or send',
                     'This is its first run: what is new means the last 24 hours, since Sunday 2026-11-08 06:00'):
            self.assertIn(said, start)
        self.assertNotIn('You can only read', start)
        self.report('Would post on X: Two new things shipped today.', draft=post)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM suggestions').fetchone()[0], 0)  # a test run only shows it
        self.act('routine_run_now', id=rid); self.app.routines_step()
        start = [s for s in self.sent if s['action'] == 'start'][-1]['message']
        self.assertIn('a to-do to approve; nothing goes out without them', start)
        self.assertIn('This is its first run', start)  # a test run is not the last run
        with self.assertRaisesRegex(ValueError, 'draft needs title'):
            self.report('Would post on X: hi', draft='hi')
        with self.assertRaisesRegex(ValueError, 'draft act is post or send'):
            self.report('Would post on X: hi', draft={**post, 'act': 'publish'})
        self.report('Would post on X: Two new things shipped today.', draft=post, name='Check what shipped')
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT title,body FROM suggestions')], [('Post on X about the faster search', 'Two new things shipped today.')])
            card = dict(db.execute('SELECT * FROM suggestions').fetchone())
            view = self.store.suggestion_result(card, db)
        # The to-do says it is the routine's, by the routine's name (its name now: this run named it), with a link to it
        # while the routine is on the Routines page, and its button names the step
        # (the day is the day the draft was made, by the real clock: any day, not the one this test was written on)
        self.assertRegex(card['source_line'], r'^Source: your routine Check what shipped · [A-Z][a-z]{2}, [A-Z][a-z]{2} \d{1,2}$')
        self.assertEqual(view['routine'], {'id': rid, 'name': 'Check what shipped', 'live': True})
        self.assertEqual(view['labels'], {'accept': 'Prepare post'})
        self.now = T(2026, 11, 10, 9, 30)
        self.act('routine_run_now', id=rid); self.app.routines_step()
        start = [s for s in self.sent if s['action'] == 'start'][-1]['message']
        self.assertIn('The last run started', start)
        self.assertNotIn('This is its first run', start)
        # Stopped: no longer on the Routines page, so no link, and the name it had
        self.act('routine_state', id=rid, to='stop')
        with self.store.connect() as db:
            view = self.store.suggestion_result(card, db)
        self.assertEqual(view['routine'], {'id': rid, 'name': 'Check what shipped', 'live': False})

    def test_a_draft_starts_in_the_area_of_the_account_it_goes_out_from(self):
        # A Personal routine whose post is a company's product news, from that company's X account: its to-do starts in
        # that company's Work with its accounts, so its run has what it needs and never stops to ask for a move
        mine = [{'id': 'home-phone', 'service': 'android', 'boundary': 'personal:phone'},
                {'id': 'acme-mail', 'service': 'gmail', 'email': 'robin@acme.example', 'boundary': 'work:Acme'},
                {'id': 'side-x', 'service': 'x', 'boundary': 'work:Side Labs'},
                {'id': 'gateway', 'service': 'gateway', 'boundary': 'owner:system'}]
        self.app.config['accounts'] = self.store.accounts = mine
        rid = self.make('every day at 9, check what shipped in the open source repo and draft a short post on X')
        self.act('routine_run_now', id=rid); self.app.routines_step()
        start = [s for s in self.sent if s['action'] == 'start'][-1]['message']
        self.assertIn('Accounts: home-phone (android, Personal), acme-mail (gmail, Work at acme.example), side-x (x, Work at Side Labs).', start)
        self.assertIn('account: the id of the account it goes out from', start)
        post = {'title': 'Post on X about the faster search', 'text': 'Two new things shipped today.', 'act': 'post'}
        with self.assertRaisesRegex(ValueError, 'draft account is the id of the account it goes out from: home-phone, acme-mail, side-x'):
            self.report('Would post on X: hi', draft={**post, 'account': 'gateway'})
        self.report('Would post on X: Two new things shipped today.', draft={**post, 'account': 'side-x'})
        with self.store.connect() as db:
            card = dict(db.execute('SELECT * FROM suggestions').fetchone())
            source = db.execute('SELECT account_id FROM events WHERE kind=?', ('routine.draft',)).fetchone()[0]
        self.assertEqual((card['area'], card['account_ids'], source), ('work:Side Labs', '["side-x"]', 'side-x'))
        # Without an account it keeps the routine's side, as before
        self.now = T(2026, 11, 10, 9, 30)
        self.act('routine_run_now', id=rid); self.app.routines_step()
        self.report('Would post on X: One more thing shipped.', draft={**post, 'text': 'One more thing shipped.'})
        with self.store.connect() as db:
            later = dict(db.execute("SELECT * FROM suggestions WHERE id!=?", (card['id'],)).fetchone())
        self.assertEqual((later['area'], later['account_ids']), (None, '["home-phone"]'))

    def test_try_it_shows_new_words_without_changing_the_routine(self):
        rid = self.make('every Monday at 9, sum up my open deals')
        self.act('routine_run_now', id=rid); self.app.routines_step(); self.report('2 open deals.', name='Open deals')
        before = self.tables()
        self.act('routine_try', id=rid, words='Sum up my open deals and who to call first')
        self.app.routines_step()
        start = [s for s in self.sent if s['action'] == 'start'][-1]['message']
        self.assertIn('who to call first', start)
        self.assertNotIn('Also pass name', start)
        self.assertIn('The last result', start)  # what changed since the kept result
        self.report('Call the first one.', name='Something else')
        self.assertEqual(self.tables(), before)
        mine = self.app.routines_view()['routines'][0]
        self.assertEqual((mine['name'], mine['version'] if 'version' in mine else 1, mine['runs'][0]['result']), ('Open deals', 1, '2 open deals.'))
        self.assertNotIn('call first', mine['instructions'])
        self.assertEqual((mine['test']['result'], mine['test']['trial']), ('Call the first one.', 'Sum up my open deals and who to call first'))
        with self.store.connect() as db:
            self.assertEqual(rt.last_result(db, rid)['result'], '2 open deals.')  # never the next run's "last time"
        self.act('routine_edit', id=rid, words='Sum up my open deals and who to call first')
        mine = self.app.routines_view()['routines'][0]
        self.assertEqual((mine['instructions'], mine['runs'][0]['result'], mine['test']), ('Sum up my open deals and who to call first', 'Call the first one.', None))
        self.act('routine_try', id=rid, words='Something else entirely'); self.app.routines_step(); self.report('x')
        self.act('routine_edit', id=rid, words='Sum up my open deals, briefly')  # saved other words: that try goes
        mine = self.app.routines_view()['routines'][0]
        self.assertEqual((mine['runs'][0]['result'], mine['test']), ('Call the first one.', None))

    def test_a_run_follows_the_owners_skills_that_fit_and_says_which(self):
        from machine.skills import core as skills
        with self.store.connect() as db:
            skills.ensure(db)
            for slug, name, desc, body, status in (
                    ('team-standup', 'Team standup', 'How I sum up the standup', 'One line per person: shipped, next, blocked.', 'on'),
                    ('blog-voice', 'Blog voice', 'How posts for the team blog sound', 'Short, playful, no jargon.', 'on'),
                    ('old-way', 'Old standup way', 'Not used now', 'Long paragraphs.', 'off')):
                db.execute("INSERT INTO skills(id,slug,name,description,body,status,origin,sha,created_at,updated_at) "
                           "VALUES(?,?,?,?,?,?,'mine','x','s','s')", (slug, slug, name, desc, body, status))
        rid = self.make('every Monday at 9, sum up the team standup from the chat')
        self.act('routine_run_now', id=rid); self.app.routines_step()
        start = [s for s in self.sent if s['action'] == 'start'][-1]['message']
        self.assertIn('Skill Team standup (it fits this routine', start)
        self.assertIn('One line per person', start)  # the one that fits, in full
        self.assertIn('- Blog voice: How posts for the team blog sound', start)  # another only by name and what it is for
        self.assertNotIn('Short, playful', start)
        self.assertNotIn('Old standup way', start)  # off: never offered
        self.assertIn('never makes a routine send', start)
        self.report('**Avery**: shipped the export.', skills=['team standup', 'Old standup way', 'Made up'])
        run = self.app.routines_view()['routines'][0]['runs'][0]
        self.assertEqual(run['used'], ['Team standup'])  # only skills that are on, by their own name

    def test_without_skills_the_prompt_says_nothing_of_them(self):
        rid = self.make()
        self.act('routine_run_now', id=rid); self.app.routines_step()
        self.assertNotIn('skill', [s for s in self.sent if s['action'] == 'start'][-1]['message'].lower())
        self.report('ok')
        self.assertEqual(self.app.routines_view()['routines'][0]['runs'][0]['used'], [])

    @staticmethod
    def py(code):
        """A Get data or Check command: this Python running code."""
        return shlex.join([sys.executable, '-c', code])

    def starts(self):
        return [s for s in self.sent if s['action'] == 'start']

    def test_get_data_runs_first_and_its_output_goes_to_the_run(self):
        rid = self.make('every Monday at 9, sum up my open deals')
        for action in ('routine_edit', 'routine_try'):  # script steps are the owner's, on the dashboard only
            with self.assertRaises(ValueError):
                self.app.action(action, {'id': rid, 'words': 'x', 'steps': {'get': {'command': 'true'}}}, owner_dashboard=False)
        self.assertEqual(self.app.routines_view()['routines'][0]['steps'], {})
        # A short folder: a run sees no string of 40 or more key-like characters (routine_imports.TOKEN), and a path such
        # as macOS's /var/folders/… temporary folder is one
        folder = tempfile.TemporaryDirectory(dir='/tmp')
        self.addCleanup(folder.cleanup)
        self.act('routine_edit', id=rid, words='Sum up my open deals', steps={'get': {
            'command': self.py("import os; print('3 open deals in', os.getcwd(), 'key sk-abcdefghijklmnop1234')"), 'cwd': folder.name}})
        self.assertEqual(self.app.routines_view()['routines'][0]['steps']['get']['timeout'], 60)
        self.act('routine_run_now', id=rid)
        self.app.routines_step()  # Get data first: no turn yet
        self.assertEqual(self.starts(), [])
        self.assertEqual(self.app.routines_view()['routines'][0]['runs'][0]['state'], 'running')
        self.app.routines_step()
        message = self.starts()[0]['message']
        self.assertIn('Get data ran on the owner\'s Machine', message)
        self.assertIn('3 open deals in ' + os.path.realpath(folder.name), message)  # in its folder (macOS: /tmp is /private/tmp)
        self.assertNotIn('sk-abcdefghijklmnop1234', message)  # token-like strings never reach a run
        self.report('**3** open deals.')
        self.assertEqual(self.app.routines_view()['routines'][0]['runs'][0]['result'], '**3** open deals.')

    def test_with_no_words_the_output_is_the_result_and_check_says_if_it_worked(self):
        rid = self.make('every Monday at 9, sum up my open deals')
        get = {'command': self.py("print('**Ready:** 2 renewals')")}
        self.act('routine_edit', id=rid, words='', steps={'get': get})
        self.act('routine_run_now', id=rid); self.app.routines_step()
        self.assertEqual(self.starts(), [])  # no model turn at all
        run = self.app.routines_view()['routines'][0]['runs'][0]
        self.assertEqual((run['state'], run['result'], run['got']), ('ready', '**Ready:** 2 renewals', True))
        check = self.py("import sys; t = sys.stdin.read(); sys.exit(0 if 'Ready' in t else 'no Ready line')")
        self.act('routine_edit', id=rid, words='', steps={'get': get, 'check': {'command': check}})
        self.act('routine_run_now', id=rid); self.app.routines_step()
        self.assertEqual(self.app.routines_view()['routines'][0]['runs'][0]['state'], 'ready')  # the check passed
        self.act('routine_edit', id=rid, words='', steps={'get': {'command': self.py("print('nothing to see')")}, 'check': {'command': check}})
        self.act('routine_run_now', id=rid); self.app.routines_step()
        run = self.app.routines_view()['routines'][0]['runs'][0]
        self.assertEqual((run['state'], run['why'], run['detail']), ('failed', 'The check said it didn’t work.', 'no Ready line'))

    def test_a_check_after_the_runs_own_result(self):
        rid = self.make('every Monday at 9, sum up my open deals')
        self.act('routine_edit', id=rid, words='Sum up my open deals', steps={'check': {'command': self.py('import sys; sys.exit(3)')}})
        self.act('routine_run_now', id=rid); self.app.routines_step()
        self.app.action('routine_result', {'_routine_session': SESSION + self.runs()[-1]['id'], 'text': 'Two deals.'}, owner_dashboard=False)
        run = self.app.routines_view()['routines'][0]['runs'][0]
        self.assertEqual((run['state'], run['why']), ('failed', 'The check said it didn’t work.'))

    @patch('machine.app.passkey_notice.notice')
    def test_missing_command_waits_once_and_recovers_without_an_edit(self, notice):
        rid = self.make('every day at 9, read the report')
        command = Path(self.temp.name) / 'report'
        self.act('routine_edit', id=rid, words='', steps={'get': {'command': str(command)}})
        for day in range(9, 14):
            self.now = T(2026, 11, day, 10)
            self.app.routines_step()
            if day == 9:
                notice.assert_not_called()
        self.assertEqual(len(self.runs()), 2)
        notice.assert_called_once()
        self.assertEqual(notice.call_args.kwargs['fragment'], '#routines/' + rid)
        self.assertNotIn(str(command), str(notice.call_args))
        card = self.app.routines_view()['routines'][0]
        self.assertIn('Get data', card['waiting'])
        self.assertIsNone(card['next_due'])
        command.symlink_to(shutil.which('true'))  # /usr/bin/true on macOS, where /bin has none
        self.app.routines_step()
        self.assertEqual([r['state'] for r in self.runs()], ['failed', 'failed', 'nothing'])
        self.assertIsNone(self.app.routines_view()['routines'][0]['waiting'])
        self.assertEqual(self.starts(), [])

    @patch('machine.app.passkey_notice.notice')
    def test_repeated_exit_status_and_transient_failures_do_not_wait(self, notice):
        rid = self.make()
        self.act('routine_edit', id=rid, words='', steps={'get': {'command': self.py("import sys; sys.exit('permission denied')")}})
        for _ in range(3):
            self.act('routine_run_now', id=rid)
            self.app.routines_step()
        for error in ('runtime_timeout', 'usage_limited', 'secondhand_browser', 'secondhand_busy', 'runtime_error', 'no_result'):
            with self.store.connect() as db:
                db.execute('UPDATE routine_runs SET error=?', (error,))
            self.app.routines_step()
        notice.assert_not_called()
        self.assertEqual(len(self.runs()), 3)

    @patch('machine.app.passkey_notice.notice')
    def test_check_waits_until_edited_and_never_unpauses(self, notice):
        rid = self.make('every day at 9, read the report')
        get = {'command': self.py("print('ready')")}
        self.act('routine_edit', id=rid, words='', steps={'get': get, 'check': {'command': 'missing-check'}})
        for day in range(9, 12):
            self.now = T(2026, 11, day, 10)
            self.app.routines_step()
        notice.assert_called_once()
        self.assertEqual(len(self.runs()), 2)
        self.act('routine_state', id=rid, to='pause')
        self.act('routine_edit', id=rid, words='', steps={'get': get})
        self.app.routines_step()
        self.assertEqual(self.app.routines_view()['routines'][0]['state'], 'paused')
        self.assertEqual(len(self.runs()), 2)

    def test_get_data_that_fails_or_takes_too_long_didnt_work(self):
        rid = self.make('every Monday at 9, sum up my open deals')
        for step, said in (({'command': self.py("import sys; sys.exit('no such report')")}, 'no such report'),
                           ({'command': self.py('import time; time.sleep(5)'), 'timeout': 1}, 'timeout after 1 s'),
                           ({'command': 'no-such-command-here'}, 'No such file or directory')):
            self.act('routine_edit', id=rid, words='Sum up my open deals', steps={'get': step})
            self.act('routine_run_now', id=rid); self.app.routines_step()
            run = self.app.routines_view()['routines'][0]['runs'][0]
            self.assertEqual((run['state'], run['why']), ('failed', 'Get data didn’t work.'))
            self.assertIn(said, run['detail'])
        self.assertEqual(self.starts(), [])
        with self.assertRaisesRegex(ValueError, '1 to 600'):
            self.act('routine_edit', id=rid, words='x y z w', steps={'get': {'command': 'true', 'timeout': 9999}})
        with self.assertRaisesRegex(ValueError, 'open quote'):
            self.act('routine_edit', id=rid, words='x y z w', steps={'get': {'command': 'echo "open'}})

    def test_a_test_run_runs_get_data_too_and_says_so(self):
        rid = self.make('every Monday at 9, sum up my open deals')
        self.act('routine_try', id=rid, words='', steps={'get': {'command': self.py("print('fresh numbers')")}})
        self.app.routines_step()
        mine = self.app.routines_view()['routines'][0]
        self.assertEqual((mine['test']['result'], mine['test']['got']), ('fresh numbers', True))
        self.assertEqual(mine['steps'], {})  # Try it never changes the routine
        self.assertEqual(mine['runs'], [])

    def test_a_weekdays_routine_never_starts_on_a_weekend(self):
        self.now = T(2026, 11, 7, 6)  # a Saturday
        with self.store.connect() as db:
            rid = rt.create(db, 'List replies I owe', {'unit': 'weekday', 'n': 1}, D(2026, 11, 7), '08:00', self.now, 's')
        self.assertEqual(self.app.routines_view()['routines'][0]['next_due'], '2026-11-09')
        self.assertTrue(rid)

    def test_a_period_never_runs_twice(self):
        rid = self.make()
        with self.store.connect() as db:
            self.assertTrue(rt.begin(db, rid, '2026-11-09', 's1'))
            self.assertIsNone(rt.begin(db, rid, '2026-11-09', 's2'))

    def test_the_runner_and_the_plugin_know_the_routine_session(self):
        root = Path(__file__).parent.parent
        self.assertIn("routine:'agent:main:assistant-review-routine-'", (root / 'helpers' / 'preparation-run.mjs').read_text())
        self.assertEqual(routines_app.SESSION.pattern, '^' + SESSION + '([a-f0-9]{32})$')


if __name__ == '__main__':
    unittest.main()
