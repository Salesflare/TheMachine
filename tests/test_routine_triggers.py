"""Routines that run when something happens (routine_triggers.py, routines.py, routines_app.py, docs/help/routines.md):
a trigger in the owner's words, plain code first and the small model only when the words need it, only live messages
that came in after the routine was added (never a history import, the owner's own or The Machine's own), one run per
conversation, a run that never starts twice, a runaway guard that logs an ERROR, a run that stays in the area of its
messages, and a test against history that lists what would have started it and changes nothing."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
import routine_triggers as tr
import routines as rt
import timeutil

ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'email': 'sam@acme.example', 'boundary': 'work:acme.example'},
            {'id': 'p', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'personal'}]
BUG = 'Whenever a customer reports a bug, check GitHub for it and prepare a follow-up'


class Words(unittest.TestCase):
    def test_a_trigger_condition_and_what_to_do(self):
        got = tr.read(BUG)
        self.assertEqual((got['trigger']['when'], got['instructions']), ('a customer reports a bug', 'Check GitHub for it and prepare a follow-up'))
        self.assertTrue(got['trigger']['judge'])  # by meaning: the small model decides
        self.assertIn('gmail.message', got['trigger']['kinds'])
        self.assertIn('slack.message', got['trigger']['kinds'])
        self.assertNotIn('routine.draft', got['trigger']['kinds'])  # never The Machine's own
        cond = tr.read('Whenever an invoice comes in by email, only if it is over 1000, add it to my sheet')['trigger']
        self.assertEqual((cond['when'], cond['if']), ('an invoice comes in by email', 'only if it is over 1000'))
        self.assertNotIn('slack.message', cond['kinds'])  # it names mail

    def test_words_plain_code_decides(self):
        got = tr.read('Whenever anyone at client.io emails me, sum it up')['trigger']
        self.assertEqual((got['senders'], got['judge']), (['client.io'], False))
        invite = tr.read('When I get a meeting invite, prepare a short brief')['trigger']
        self.assertFalse(invite['judge'])
        self.assertIn('calendar.event', invite['kinds'])
        self.assertNotIn('gmail.message', invite['kinds'])  # only the invites: plain code alone never fires on every mail
        self.assertTrue(tr.read('telkens als een klant een bug meldt, zoek het op in GitHub'))

    def test_a_rhythm_is_no_trigger_and_what_is_missing_is_said(self):
        self.assertIsNone(tr.read('every Monday at 9, sum up my open deals'))
        with self.assertRaisesRegex(ValueError, 'after a comma'):
            tr.read('whenever a bug comes in')
        self.assertEqual(tr.read('whenever a bug comes in', alone=True)['trigger']['when'], 'a bug comes in')

    def test_areas_named(self):
        self.assertEqual(tr.read('Whenever someone emails me about work, note it', ACCOUNTS)['trigger']['areas'], ['work:acme.example'])
        self.assertEqual(tr.read(BUG, ACCOUNTS)['trigger']['areas'], [])


class Runs(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'timezone': 'Europe/Brussels',
                           'openclaw_state': self.temp.name + '/none.sqlite'}
        self.store.accounts = self.app.config['accounts']
        self.paused, self.sent, self.asked = None, [], []
        for name, value in (('background_pause', lambda s, **k: self.paused), ('background_spaced', lambda s: True),
                            ('background_started', lambda s: None),
                            ('preparation_gateway', lambda s, request: self.sent.append(request) or {'status': 'admitted'}),
                            ('routine_spawn', lambda s, target, run_id: target(run_id))):
            p = patch.object(machine_main.App, name, value); p.start(); self.addCleanup(p.stop)
        self.app.routine_trigger_model = self.model
        self.n = 0

    def model(self, prompt):
        """The small model: a message matches when its line says bug."""
        self.asked.append(prompt)
        blocks = prompt.split('Messages:\n', 1)[1].split('\n[')
        return json.dumps({'match': [int(b.strip('[').split(']')[0]) for b in blocks if 'bug' in b.lower()]})

    def mail(self, title, account='w', sender='Ann <ann@client.example>', thread=None, labels=('INBOX',), history=False, ago=5, **extra):
        self.n += 1
        at = (timeutil.clock() - dt.timedelta(minutes=ago)).isoformat()
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': f'm{self.n}', 'kind': 'gmail.message', 'occurred_at': at,
                                              'title': title, 'body': title + '.', 'deleted': False,
                                              'metadata': {'from': sender, 'labels': list(labels), 'thread_id': thread or f't{self.n}', **extra}}],
                               history=history)

    def add(self, words=BUG):
        made = self.app.action('routine_new', {'words': words}, owner_dashboard=True)
        return made['made']

    def step(self):
        """One look at what came in, then the worker's next step (it starts a waiting run)."""
        self.app._routines_watch_at = 0
        self.app.routines_step()
        self.app.routines_step()

    def runs(self, rid):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM routine_runs WHERE routine_id=? ORDER BY started_at", (rid,))]

    def test_only_new_live_matches_start_one_run_each(self):
        self.mail('Bug: export fails')  # before the routine: never
        rid = self.add()
        self.mail('Old bug report', history=True)  # a history import
        self.mail('Found a bug in my own app', sender='Sam <sam@acme.example>', labels=('SENT',), from_me=True)  # the owner's own
        self.mail('Lunch on Friday?')
        self.mail('Bug: the sync stops', thread='bug-1')
        self.step()
        runs = self.runs(rid)
        self.assertEqual(len(runs), 1)
        self.assertTrue(runs[0]['period'].startswith('event:'))
        self.assertEqual(len(json.loads(runs[0]['events'])), 1)
        self.assertEqual(len(self.asked), 1)  # one batch
        for left_out in ('export fails', 'Old bug report', 'my own app'):  # plain code never asks about these
            self.assertNotIn(left_out, self.asked[0])
        self.assertIn('event_ids', self.sent[-1]['message'])  # its turn reads the messages that started it
        self.mail('Re: more details', thread='bug-1')  # same conversation: goes with its run without the model, never a second run
        self.step()
        self.assertEqual(len(self.runs(rid)), 1)
        self.step()  # nothing new: no model call
        self.assertEqual(len(self.asked), 1)

    def test_a_waiting_run_takes_the_conversation_along(self):
        rid = self.add()
        self.paused = 'usage'  # runs wait, and nothing is judged while the budget holds it
        self.mail('Bug: login loops', thread='bug-2')
        self.step()
        self.assertEqual(self.runs(rid), [])
        self.paused = None
        with patch.object(machine_main.App, 'routine_held', lambda s, run: True):  # judged now, its run still waiting
            self.step()
            self.mail('Re: Bug: login loops, a screenshot', thread='bug-2')
            self.step()
        runs = self.runs(rid)
        self.assertEqual((len(runs), len(json.loads(runs[0]['events']))), (1, 2))

    def test_plain_code_alone_needs_no_model(self):
        rid = self.add('Whenever anyone at client.io emails me, sum it up')
        self.mail('Hello', sender='Bo <bo@other.example>')
        self.mail('Question', sender='Ann <ann@client.io>')
        self.step()
        self.assertEqual((len(self.runs(rid)), self.asked), (1, []))

    def test_the_machines_own_never_start_it(self):
        rid = self.add('Whenever anyone emails me, sum it up')
        key = 'routine-draft:x'
        self.store.reviewed_event('w', key, 'routine.draft', 'A bug draft', 'Text', {'routine': rid})
        self.mail('A note', routine=rid)
        self.step()
        self.assertEqual(self.runs(rid), [])

    def test_the_runaway_guard_logs_an_error(self):
        rid = self.add()
        with patch.object(tr, 'FIRES_DAY', 2):
            for n in range(4):
                self.mail(f'Bug number {n}')
            with self.assertLogs('personal-assistant', 'ERROR') as said:
                self.step()
        self.assertEqual(len(self.runs(rid)), 2)
        self.assertIn('too many runs', ' '.join(said.output))

    def test_a_run_stays_in_the_area_of_its_messages(self):
        self.add()
        self.mail('Bug in the school app', account='p')
        self.step()
        message = self.sent[-1]['message']
        self.assertIn('p (gmail', message)
        self.assertNotIn('w (gmail', message)

    def test_paused_it_skips_what_came_in_meanwhile(self):
        rid = self.add()
        self.app.action('routine_state', {'id': rid, 'to': 'pause'}, owner_dashboard=True)
        self.mail('Bug: while paused')
        self.step()
        self.app.action('routine_state', {'id': rid, 'to': 'resume'}, owner_dashboard=True)
        self.step()
        self.assertEqual(self.runs(rid), [])

    def test_a_trigger_routine_has_no_rhythm(self):
        rid = self.add()
        with self.store.connect() as db:
            row = rt.get(db, rid)
        self.assertIsNone(row['next_due'])
        view = self.app.routines_view()['routines'][0]
        self.assertEqual(view['trigger']['when'], 'a customer reports a bug')
        self.app.action('routine_when', {'id': rid, 'words': 'every Monday at 9'}, owner_dashboard=True)
        with self.store.connect() as db:
            row = rt.get(db, rid)
        self.assertIsNone(tr.of(row))
        self.assertTrue(row['next_due'])
        self.app.action('routine_when', {'id': rid, 'words': 'whenever an invoice comes in'}, owner_dashboard=True)
        with self.store.connect() as db:
            row = rt.get(db, rid)
        self.assertEqual((tr.of(row)['when'], row['next_due']), ('an invoice comes in', None))

    def test_test_against_history_lists_and_changes_nothing(self):
        self.mail('Bug: export fails', ago=60 * 24 * 3)
        self.mail('Bug: export fails again', ago=60 * 24 * 2)
        self.mail('Lunch?', ago=60)
        self.mail('Ancient bug', ago=60 * 24 * 30)  # past DRY_DAYS
        view = self.app.action('routine_try', {'words': BUG}, owner_dashboard=True)
        rid = view['made']
        self.step()
        test = self.app.routines_view()['trying'][0]['test']
        self.assertEqual(test['state'], 'ready')
        self.assertIn('2', test['result'].splitlines()[0])
        self.assertIn('export fails', test['result'])
        self.assertNotIn('Ancient', test['result'])
        self.assertEqual(self.sent, [])  # no turn ran
        self.app.action('routine_accept', {'id': rid}, owner_dashboard=True)
        self.assertEqual(self.runs(rid), [])  # its test is no result, and old messages never start it
        self.step()
        self.assertEqual(self.runs(rid), [])
        self.app.action('routine_run_now', {'id': rid}, owner_dashboard=True)  # Run now: a test against history again
        self.step()
        runs = self.runs(rid)
        self.assertEqual([r['period'][:5] for r in runs], ['test:'])


if __name__ == '__main__':
    unittest.main()
