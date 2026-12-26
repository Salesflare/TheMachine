"""The Connect the dots template (machine/app/connect_dots.py, machine/routines/templates.py, docs/help/routines.md "Templates"): the
weekly pass across threads (machine/routines/opportunities.py) as an opt-in routine. One runner: the old weekly worker never runs once
the routine exists, an owner who had the old config gets the routine once, and what either judged or made is never
proposed again. Pause, schedule, Run now and Try it work like any routine; Work and Personal stay apart; weak evidence
makes no to-do. Made-up data, a stand-in model."""
import datetime as dt
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine.routines import opportunities
from machine.routines import templates as routine_templates
from machine.routines import core as routines
from machine import timeutil
from pinned import pinned

NOW = dt.datetime(2026, 11, 9, 9, 0, tzinfo=dt.timezone.utc)  # a Monday, in work hours
ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:Larkspur', 'email': 'robin@larkspur.example'},
            {'id': 'p', 'service': 'gmail', 'boundary': 'personal:home', 'email': 'robin@mail.example'}]
NOISE = ('alpine banjo cactus dolphin ember falcon glacier harbor igloo jasmine kettle lantern meadow nectar orchid pepper '
         'quartz raven saffron tundra umbrella velvet walnut yonder').split()


class ConnectDots(unittest.TestCase):
    def setUp(self):
        self.pin = pinned(NOW)
        self.clock = self.pin.__enter__()
        self.addCleanup(self.pin.__exit__, None, None, None)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'd.sqlite')
        self.store.accounts = ACCOUNTS
        self.addCleanup(setattr, machine_main.Store, 'accounts', [])
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.fleet = self.store, None
        self.app.config = {'accounts': ACCOUNTS, 'timezone': 'Europe/Brussels', 'openclaw_state': self.temp.name + '/none.sqlite'}
        for name, value in (('background_pause', lambda s, **k: None), ('background_spaced', lambda s: True),
                            ('background_started', lambda s: None), ('preparation_gateway', lambda s, request: {}),
                            ('routine_spawn', lambda s, target, run_id: target(run_id))):
            p = mock.patch.object(machine_main.App, name, value)
            p.start()
            self.addCleanup(p.stop)
        quiet = mock.patch.object(opportunities, 'QUIET_LINKED', 0)  # small corpora are quiet; test_opportunities tests the gate
        quiet.start()
        self.addCleanup(quiet.stop)
        self.n, self.prompts, self.facts = 0, [], {}
        self.verdict = lambda events, sample: None  # {event ids of a group's threads} -> its answer, or None
        self.app.opportunity_model = self.model
        for account in ('w', 'p'):  # other mail, so word scores work as in a real inbox
            for i in range(8):
                e = self.mail(account, f'other{i}', f'Sender {i} <s{i}@other{i}.example>', f'Note {i}', f'About {NOISE[i]} and {NOISE[i + 8]}.', days=10 + i)
                self.fact(e, f'{NOISE[i]} {NOISE[i + 8]} {NOISE[i + 16]}', f'About {NOISE[i]} and {NOISE[i + 8]}')

    # --- made-up mail and a stand-in model (as tests/test_opportunities.py) ---

    def model(self, config, text):
        self.prompts.append(text)
        blocks = {int(n): [int(e) for e in re.findall(r'^  E(\d+) \|', body, re.M)]
                  for n, body in re.findall(r'^T(\d+)\b[^\n]*\n((?:  .*\n?)+)', text, re.M)}
        if text.startswith('Background task'):  # the ledger turn
            return json.dumps({f'T{n}': [f for e in ids for f in self.facts.get(e, [])] for n, ids in blocks.items()})
        sample = sum(1 for p in self.prompts if p.startswith('Weekly') and p.split('\n', 1)[0] == text.split('\n', 1)[0]) - 1
        out = {}
        for g, members in re.findall(r'^G(\d+): threads (.+)$', text, re.M):
            events = {e for t in re.findall(r'T(\d+)', members) for e in blocks[int(t)]}
            out[f'G{g}'] = self.verdict(events, sample % 2) or {'propose': False}
        return json.dumps(out)

    def mail(self, account, thread, sender, subject, body, days=3):
        self.n += 1
        meta = {'from': sender, 'to': ACCOUNTS[0 if account == 'w' else 1]['email'], 'thread_id': thread, 'labels': ['INBOX']}
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f's{self.n}', 'kind': 'gmail.message', 'deleted': False,
                                              'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(), 'title': subject, 'body': body, 'metadata': meta}])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (f's{self.n}',)).fetchone()[0]

    def fact(self, event, about, quote, kind='need', date=''):
        self.facts.setdefault(event, []).append({'kind': kind, 'about': about, 'date': date, 'source': f'E{event}', 'quote': quote})

    def boxes(self, account='w', a_from='Ana Ruiz <ana@quarry.example>', b_from='Ben Cole <ben@birch.example>'):
        a = self.mail(account, 'a' + account, a_from, 'Carton price', 'From 1 January our mailer boxes cost 12% more.')
        b = self.mail(account, 'b' + account, b_from, 'Quote', 'We can supply mailer boxes at 0.41 each.')
        self.fact(a, 'mailer boxes cardboard cartons price increase', 'our mailer boxes cost 12% more', 'price')
        self.fact(b, 'mailer boxes cardboard cartons supply quote', 'We can supply mailer boxes at 0.41', 'offer')
        return a, b

    def proposal(self, a, b, value=3):
        return {'propose': True, 'value': value, 'title': 'Compare the mailer box quotes before January', 'why': 'Quarry raises prices from 1 January and Birch quoted less.',
                'work': 'Ben quoted 0.41 a box.', 'quotes': [{'source': f'E{a}', 'quote': 'our mailer boxes cost 12% more'},
                                                            {'source': f'E{b}', 'quote': 'mailer boxes at 0.41'}]}

    # --- the routine ---

    def routine(self):
        with self.store.connect() as db:
            return routine_templates.live(db, 'dots')

    def add(self):
        self.app.action('routine_template', {'key': 'dots'}, owner_dashboard=True)
        self.app.routines_step()
        return self.routine()

    def run_now(self):
        self.clock.move(minutes=1)  # a Run now is one per moment (its period)
        self.app.action('routine_run_now', {'id': self.routine()['id']}, owner_dashboard=True)
        self.app.routines_step()
        return self.last_run()

    def last_run(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM routine_runs ORDER BY started_at DESC, rowid DESC LIMIT 1').fetchone())

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT title,event_ids,area FROM suggestions WHERE dedupe_key LIKE 'opportunity:%'")]

    def legacy_run(self):
        with self.store.connect() as db:
            run_id = opportunities.begin(db)
        return self.app.opportunity_run(run_id)

    def test_revisit_is_off_unless_its_flag_is_on(self):
        with self.assertRaises(Exception):
            self.app.action('routine_template', {'key': 'revisit'}, owner_dashboard=True)
        self.app.config['what_changed'] = True
        self.app.action('routine_template', {'key': 'revisit'}, owner_dashboard=True)
        self.app.config['what_changed'] = False  # turned off again: its runs make nothing and ask no model
        with mock.patch.object(machine_main.App, 'history_hold', return_value=None):
            self.app.routines_step()
        self.assertEqual('nothing', self.last_run()['state'])
        self.assertFalse(self.prompts)

    def test_revisit_waits_for_setup_and_only_runs_its_own_search(self):
        self.app.config['what_changed'] = True
        with mock.patch.object(machine_main.App, 'history_hold', return_value='first_look') as hold:
            self.app.action('routine_template', {'key': 'revisit'}, owner_dashboard=True)
            self.app.routines_step()
            self.assertTrue(hold.called)
            self.assertFalse(self.prompts)
            hold.return_value = None
            self.app.routines_step()
        self.assertEqual('nothing', self.last_run()['state'])
        self.assertFalse(self.prompts)  # no matching history, no Connect the dots ledger turns

    def test_add_runs_the_pass_once_and_its_to_do_is_the_result(self):
        a, b = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a, b) if {a, b} <= events else None
        routine = self.add()
        self.assertEqual(('Connect the dots', {'unit': 'week', 'n': 1}, 'on'), (routine['name'], json.loads(routine['rule']), routine['state']))
        self.assertEqual('2026-11-16', routine['next_due'][:10])  # weekly from the day it was added
        run = self.last_run()
        self.assertEqual(('ready', '- Compare the mailer box quotes before January'), (run['state'], run['result']))
        todos = self.todos()
        self.assertEqual(1, len(todos))
        self.assertEqual(sorted([a, b]), sorted(json.loads(todos[0]['event_ids'])))
        self.assertEqual(1, len(self.app.routines_view()['routines']))
        self.assertTrue(next(t for t in self.app.routines_view()['templates'] if t['key'] == 'dots')['added'])

    def test_weak_evidence_makes_no_to_do(self):
        a, b = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a, b) if sample == 0 else None  # only one of the two samples
        self.add()
        run = self.last_run()
        self.assertEqual(('nothing', 'Nothing clear enough to connect'), (run['state'], run['why']))
        self.verdict = lambda events, sample: self.proposal(a, b, value=1)  # not worth it
        with self.store.connect() as db:
            db.execute('DELETE FROM opportunity_asked')
        self.assertEqual('nothing', self.run_now()['state'])
        self.assertEqual([], self.todos())

    def test_work_and_personal_are_judged_apart_and_never_joined(self):
        aw, bw = self.boxes('w')
        ap, bp = self.boxes('p', 'Mia <mia@mail.example>', 'Tom <tom@mail.example>')
        self.verdict = lambda events, sample: (self.proposal(aw, bp) if {aw, bp} & events else None)  # tries to join across
        self.add()
        judging = [p for p in self.prompts if p.startswith('Weekly')]
        self.assertTrue(judging)
        for prompt in judging:
            shown = {int(e) for e in re.findall(r'^  E(\d+) \|', prompt, re.M)}
            self.assertFalse({aw, bw} & shown and {ap, bp} & shown)  # one area per turn
        self.assertEqual([], self.todos())  # a quote from the other area is no quote: no to-do
        self.assertEqual('nothing', self.last_run()['state'])

    def test_pause_schedule_and_run_now(self):
        a, b = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a, b) if {a, b} <= events else None
        routine = self.add()
        self.assertEqual(1, len(self.todos()))
        self.app.action('routine_state', {'id': routine['id'], 'to': 'pause'}, owner_dashboard=True)
        self.clock.move(days=7, hours=1)  # its weekly time passes while paused: no run
        self.app.routines_step()
        with self.store.connect() as db:
            self.assertEqual(1, db.execute('SELECT count(*) FROM routine_runs').fetchone()[0])
        self.app.action('routine_state', {'id': routine['id'], 'to': 'resume'}, owner_dashboard=True)
        self.assertEqual('2026-11-23', self.routine()['next_due'][:10])  # resumed: the next week, never the missed one
        run = self.run_now()  # Run now: right away, and nothing new
        self.assertEqual((True, 'nothing'), (run['period'].startswith('now:'), run['state']))
        self.clock.move(days=7)  # its weekly time: a scheduled run
        self.prompts.clear()
        self.app.routines_step()
        run = self.last_run()
        self.assertEqual(('2026-11-23', 'nothing'), (run['period'], run['state']))  # nothing new: the same threads stay joined once
        self.assertFalse(any(p.startswith('Weekly') for p in self.prompts))
        self.assertEqual(1, len(self.todos()))

    def test_try_it_shows_what_it_would_make_and_keeps_nothing(self):
        a, b = self.boxes()
        routine = self.add()
        self.verdict = lambda events, sample: self.proposal(a, b) if {a, b} <= events else None
        with self.store.connect() as db:
            db.execute('DELETE FROM opportunity_asked')
        words = routine_templates.TEMPLATES['dots']['words']
        self.app.action('routine_try', {'id': routine['id'], 'words': words}, owner_dashboard=True)
        self.app.routines_step()
        test = self.last_run()
        self.assertTrue(routines.is_test(test))
        self.assertEqual(('ready', '- Compare the mailer box quotes before January'), (test['state'], test['result']))
        self.assertEqual([], self.todos())
        with self.store.connect() as db:
            self.assertEqual(0, db.execute('SELECT count(*) FROM opportunity_asked').fetchone()[0])
        self.assertEqual('ready', self.run_now()['state'])  # a real run still judges and makes it
        self.assertEqual(1, len(self.todos()))

    # --- one runner, and the move from the old config ---

    def test_the_old_worker_never_runs_once_the_routine_exists(self):
        self.app.config.update(opportunities=True, review_worker={'enabled': True})
        self.app.opportunity_run = lambda run_id: None  # the thread's work: not needed to see it start
        self.assertIsNotNone(self.app.opportunity_step())  # no routine: the old worker runs, as before
        self.app._opportunity_thread.join()
        with self.store.connect() as db:
            db.execute('DELETE FROM opportunity_runs')
        routine = self.add()
        with self.store.connect() as db:
            db.execute('DELETE FROM opportunity_runs')  # due again for the old worker
        self.assertIsNone(self.app.opportunity_step())
        self.app.action('routine_state', {'id': routine['id'], 'to': 'stop'}, owner_dashboard=True)
        self.assertIsNone(self.app.opportunity_step())  # stopped stays stopped: the old worker doesn't take over

    def test_the_old_config_becomes_the_routine_once_a_week_after_its_last_run(self):
        self.app.config['opportunities'] = True
        with self.store.connect() as db:
            opportunities.ensure(db)
            db.execute("INSERT INTO opportunity_runs(id,started_at,status) VALUES('old',?,'done')", ((NOW - dt.timedelta(days=3)).isoformat(),))
        self.app.routine_templates_start()
        self.app.routine_templates_start()
        with self.store.connect() as db:
            rows = db.execute("SELECT * FROM routines WHERE origin='template:dots'").fetchall()
        self.assertEqual(1, len(rows))
        self.assertEqual(('on', '2026-11-13', '07:30'), (rows[0]['state'], rows[0]['next_due'][:10], rows[0]['at']))  # no double run this week
        self.app.routines_step()
        with self.store.connect() as db:
            self.assertEqual(0, db.execute('SELECT count(*) FROM routine_runs').fetchone()[0])
        self.app.action('routine_state', {'id': rows[0]['id'], 'to': 'stop'}, owner_dashboard=True)
        self.app.routine_templates_start()
        self.assertIsNone(self.routine())  # a stopped one is never added back

    def test_no_old_config_adds_nothing(self):
        self.app.routine_templates_start()
        self.assertIsNone(self.routine())

    def test_what_the_old_worker_made_or_judged_is_not_proposed_again(self):
        a, b = self.boxes()
        self.verdict = lambda events, sample: self.proposal(a, b) if {a, b} <= events else None
        self.assertEqual(1, self.legacy_run())
        self.prompts.clear()
        self.add()
        self.assertEqual(1, len(self.todos()))
        self.assertEqual('nothing', self.last_run()['state'])
        self.assertFalse(any(p.startswith('Background task') for p in self.prompts))  # its ledger: nothing read again
        self.assertFalse(any(p.startswith('Weekly') for p in self.prompts))  # its judged groups: not asked again
        with self.store.connect() as db:  # even a group not kept as asked: threads joined before are not joined again
            db.execute('DELETE FROM opportunity_asked')
        self.assertEqual('nothing', self.run_now()['state'])
        self.assertEqual(1, len(self.todos()))


if __name__ == '__main__':
    unittest.main()
