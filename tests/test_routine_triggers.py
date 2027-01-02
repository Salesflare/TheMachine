"""Routines that run when something happens (machine/routines/triggers.py, machine/routines/core.py, machine/app/routines.py):
a trigger in the owner's words, plain code first and the small model only when the words need it, only live messages
that came in after the routine was added (never a history import, the owner's own or The Machine's own), one run per
conversation, a run that never starts twice, a runaway guard that logs an ERROR, a run that stays in the area of its
messages, and a test against history that lists what would have started it and changes nothing."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import machine.main as machine_main
from machine.app import routines as app_routines
from machine.routines import triggers as tr
from machine.routines import core as rt
from machine.skills import core as skills
from machine.store import first_pass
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

    def test_a_slack_dm_is_one_conversation_and_a_channel_goes_by_threads(self):
        def slack(i, kind, channel, ts, thread=None):
            return {'id': i, 'account_id': 's', 'metadata': json.dumps({'conversation_type': kind, 'channel_id': channel,
                                                                        'message_ts': ts, 'thread_ts': thread or ts})}
        rows = [slack(1, 'dm', 'D1', '1.1'), slack(2, 'dm', 'D1', '2.1'), slack(3, 'group', 'G1', '3.1'), slack(4, 'group', 'G1', '4.1'),
                slack(5, 'channel', 'C1', '5.1'), slack(6, 'channel', 'C1', '6.1'), slack(7, 'channel', 'C1', '7.1', thread='5.1')]
        self.assertEqual([[r['id'] for r in g] for _, g in tr.groups(rows)], [[1, 2], [3, 4], [5, 7], [6]])

    def test_a_number_with_separators_stays_one_number(self):
        for words, cond in (('Whenever an invoice comes in, only if it is over 1,000, add it to my sheet', 'only if it is over 1,000'),
                            ('Whenever an invoice comes in, only if it is over 1.000, add it to my sheet', 'only if it is over 1.000'),
                            ('Whenever an invoice comes in, only if it is over 1 000, add it to my sheet', 'only if it is over 1 000'),
                            ('Whenever an invoice comes in, only if it is over 12,500.50, add it to my sheet', 'only if it is over 12,500.50')):
            got = tr.read(words)
            self.assertEqual((got['trigger']['if'], got['instructions']), (cond, 'Add it to my sheet'), words)
        help_example = tr.read('Whenever an invoice comes in, only if it is over 1,000, add it to my expenses sheet')
        self.assertEqual(help_example['trigger']['if'], 'only if it is over 1,000')

    def test_what_narrows_a_trigger_that_stands_alone_is_kept(self):
        for words, when, cond in (('whenever a client asks for a quote, but only above 100 pieces', 'a client asks for a quote', 'but only above 100 pieces'),
                                  ('whenever an invoice comes in, only if it is over 1,000', 'an invoice comes in', 'only if it is over 1,000'),
                                  ('whenever a customer reports a bug, not a wish', 'a customer reports a bug', 'not a wish'),
                                  ('telkens als een klant een offerte vraagt, maar alleen boven de 100 stuks', 'een klant een offerte vraagt', 'maar alleen boven de 100 stuks')):
            got = tr.read(words, alone=True)
            self.assertEqual((got['trigger']['when'], got['trigger']['if'], got['trigger']['judge'], got['instructions']), (when, cond, True, ''))
        self.assertEqual(tr.read('whenever a bug comes in, check GitHub', alone=True)['instructions'], 'Check GitHub')

    def test_areas_named(self):
        self.assertEqual(tr.read('Whenever someone emails me about work, note it', ACCOUNTS)['trigger']['areas'], ['work:acme.example'])
        self.assertEqual(tr.read(BUG, ACCOUNTS)['trigger']['areas'], [])

    def test_only_work_that_comes_back_is_asked_about_with_the_names_of_files(self):
        row = {'id': 7, 'kind': 'gmail.message', 'account_id': 'w', 'title': 'The bill', 'body': 'Here it is.', 'occurred_at': '2026-12-21T09:00:00+00:00', 'source_id': 'm7',
               'metadata': json.dumps({'from': 'Ann <ann@acme.example>', 'attachments': [{'filename': 'bill.pdf', 'mime_type': 'application/pdf'}]})}
        trigger = {'when': 'a bill comes in', 'if': None, 'judge': True}
        asked = []
        for files in (False, True):
            tr.judge(trigger, [row], lambda prompt: asked.append(prompt) or '{"match": []}', **({'files': True} if files else {}))
        self.assertNotIn('bill.pdf', asked[0])
        self.assertEqual(asked[0], tr.PROMPT.format(when='a bill comes in', cond='') + first_pass.line(row))  # as it always was
        self.assertIn('files with it: ', asked[1])
        self.assertIn('bill.pdf', asked[1])


class Runs(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'timezone': 'Europe/Brussels',
                           'openclaw_state': self.temp.name + '/none.sqlite'}
        self.store.accounts = self.app.config['accounts']
        with self.store.connect() as db:  # their first imports were in long ago: what comes now is live
            db.executemany('INSERT INTO milestones(name,at) VALUES(?,?)', [('first_import:' + a['id'], '2000-01-01T00:00:00+00:00') for a in ACCOUNTS])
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

    def mail(self, title, account='w', sender='Ann <ann@client.example>', thread=None, labels=('INBOX',), history=False, ago=5, state=None, **extra):
        self.n += 1
        at = (timeutil.clock() - dt.timedelta(minutes=ago)).isoformat()
        self.store.commit_page(account, state or {}, [{'account_id': account, 'source_id': f'm{self.n}', 'kind': 'gmail.message', 'occurred_at': at,
                                              'title': title, 'body': title + '.', 'deleted': False,
                                              'metadata': {'from': sender, 'labels': list(labels), 'thread_id': thread or f't{self.n}', **extra}}],
                               history=history)
        with self.store.connect() as db:
            return db.execute('SELECT max(id) FROM events').fetchone()[0]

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

    def test_a_burst_starts_at_once_one_at_a_time_and_a_timed_one_goes_first(self):
        rid = self.add()
        for i in range(3):
            self.mail(f'Bug {i}: the sync stops')  # three conversations
        started = lambda: [r['period'].split(':')[0] for r in self.runs(rid) if r['admitted_at']]  # noqa: E731
        with patch.object(machine_main.App, 'background_spaced', lambda s: False):  # a review just ran
            self.step()
            self.assertEqual((len(self.runs(rid)), started()), (3, ['event']))  # a run each, one at work
            self.app.routines_step()
            self.assertEqual(started(), ['event'])
            timed = self.app.action('routine_new', {'words': 'every day at 10 tell me what changed in my deals'}, owner_dashboard=True)['made']
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                db.execute('DELETE FROM routine_runs WHERE routine_id=?', (timed,))  # its test run
                db.execute("UPDATE routines SET state='on' WHERE id=?", (timed,))
                rt.begin(db, timed, '2026-11-09', self.app.routines_stamp())
                rt.finish(db, next(r['id'] for r in self.runs(rid) if r['admitted_at']), 'ready', self.app.routines_stamp())
            self.app.routines_step()
        self.assertEqual((len([r for r in self.runs(timed) if r['admitted_at']]), started()), (1, ['event']))

    def test_it_lets_a_running_review_end_where_memory_is_short(self):
        rid = self.add()
        self.mail('Bug: the sync stops')
        with patch.object(machine_main.App, 'small_with_openclaw', lambda s: True), patch.object(machine_main.App, 'review_runs', lambda s: True):
            self.step()
            self.assertIsNone(self.runs(rid)[0]['admitted_at'])
        self.step()
        self.assertTrue(self.runs(rid)[0]['admitted_at'])

    def test_a_new_connections_first_import_never_starts_it(self):
        rid = self.add()
        self.app.config['accounts'].append({'id': 'n', 'service': 'gmail', 'email': 'sam@acme.example', 'boundary': 'work:acme.example'})
        self.mail('Bug: reported last week', account='n', ago=60 * 24 * 1, state={'mode': 'bootstrap', 'page_token': 'x'})
        self.mail('Bug: reported today', account='n', state={'mode': 'incremental'})  # its last page: the import is in
        self.step()
        self.assertEqual(self.runs(rid), [])
        self.mail('Bug: a new one', account='n')
        self.step()
        self.assertEqual(len(self.runs(rid)), 1)

    def intercom(self):
        """An Intercom account, and conversation(parts, customer_at): its one conversation, updated in place."""
        self.app.config['accounts'].append({'id': 'i', 'service': 'intercom', 'workspace_id': 'ws', 'boundary': 'work:acme.example'})
        with self.store.connect() as db:
            db.execute('INSERT INTO milestones(name,at) VALUES(?,?)', ('first_import:i', '2000-01-01T00:00:00+00:00'))

        def conversation(parts, customer_at):
            body = '\n'.join(['How do I log in?'] + [f'{customer_at - 100 + n} · {who} · comment: {text}' for n, (who, text) in enumerate(parts)])
            self.store.commit_page('i', {}, [{'account_id': 'i', 'source_id': 'c1', 'kind': 'intercom.conversation',
                                              'occurred_at': timeutil.clock().isoformat(), 'title': 'Support conversation', 'body': body,
                                              'deleted': False, 'metadata': {'conversation_id': 'c1', 'customer_at': customer_at, 'from': 'ann@client.example',
                                                                             'author_roles': {'Ann': 'customer', 'Tom': 'team'}}}])
        return conversation

    def test_a_customers_reply_in_an_intercom_conversation_starts_it(self):
        conversation, clock = self.intercom(), int(timeutil.clock().timestamp())
        rid = self.add()
        self.mail('Lunch?')
        conversation([], clock - 600)
        self.step()
        self.assertEqual(self.runs(rid), [])
        reply = [('Tom', 'Try the reset link, any bug there?'), ('Ann', 'That worked. But the export crashes on large files')]
        conversation(reply, clock - 60)  # the same row, updated in place
        self.step()
        self.assertIn('export crashes', self.asked[-1])  # the small model reads what the customer wrote last
        self.assertNotIn('How do I log in', self.asked[-1])
        self.assertNotIn('reset link', self.asked[-1])
        runs = self.runs(rid)
        self.assertEqual(runs, [])  # "crashes" is no bug to this fake model: judged, nothing started
        conversation(reply + [('Ann', 'Found the bug: it is the date column')], clock - 30)
        self.step()
        runs = self.runs(rid)
        self.assertEqual(len(runs), 1)
        self.assertTrue(runs[0]['period'].endswith(f'.{clock - 30}'))
        asked = len(self.asked)
        conversation(reply + [('Ann', 'Found the bug: it is the date column'), ('Tom', 'Thanks, looking')], clock - 30)  # a teammate's reply
        self.step()
        self.assertEqual((len(self.runs(rid)), len(self.asked)), (1, asked))  # no new message: not judged again

    def test_a_new_routine_wakes_on_a_reply_in_a_conversation_it_had_seen(self):
        conversation, clock = self.intercom(), int(timeutil.clock().timestamp())
        conversation([], clock - 600)  # there before the routine
        rid = self.add()
        self.step()  # its first look: nothing new, it notes when it looked
        conversation([('Ann', 'I found a bug in the export')], clock - 60)
        self.step()
        self.assertEqual(len(self.runs(rid)), 1)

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

    def test_no_answer_waits_longer_each_time_and_uses_nothing_of_the_day(self):
        rid, clock = self.add(), [10_000.0]
        self.mail('Bug: export fails')
        self.app.routine_trigger_model = lambda prompt: self.asked.append(prompt) or ''
        with patch.object(app_routines.time, 'monotonic', lambda: clock[0]):
            for _ in range(180):  # three hours, a look a minute
                self.step()
                clock[0] += 60
            self.assertLess(len(self.asked), 10)
            self.app.routine_trigger_model = self.model
            clock[0] += 3600
            self.step()
        self.assertEqual(len(self.runs(rid)), 1)  # an outage loses no message
        with self.store.connect() as db:
            watch = json.loads(db.execute('SELECT watch FROM routines WHERE id=?', (rid,)).fetchone()[0])
        self.assertEqual(watch['judged'], 1)

    def test_messages_that_never_get_a_verdict_do_not_hold_back_the_next(self):
        rid, clock = self.add(), [10_000.0]
        self.mail('Odd one')
        self.app.routine_trigger_model = lambda prompt: self.asked.append(prompt) or 'I cannot say.'
        with patch.object(app_routines.time, 'monotonic', lambda: clock[0]):
            for _ in range(app_routines.UNREAD_LOOKS):
                self.step()
                clock[0] += 3600
            self.assertEqual(len(self.asked), app_routines.UNREAD_LOOKS)
            self.app.routine_trigger_model = self.model
            self.mail('Bug: export fails')
            self.step()
        self.assertNotIn('Odd one', self.asked[-1])
        self.assertEqual(len(self.runs(rid)), 1)

    def test_its_runs_a_day_are_capped_and_the_card_says_so(self):
        rid = self.add()
        card = lambda: next(r for r in self.app.routines_view()['routines'] if r['id'] == rid)['trigger']
        self.assertEqual((card()['cap'], card()['full']), (tr.CAP, None))  # Up to 50 runs a day
        self.app.action('routine_when', {'id': rid, 'words': '', 'cap': 2}, owner_dashboard=True)
        self.assertEqual(card()['cap'], 2)
        for n in range(5):
            self.mail(f'Bug number {n}')
        with self.assertLogs('personal-assistant', 'ERROR') as said:
            self.step()
        self.assertEqual(len(self.runs(rid)), 2)
        self.assertIn('used up its runs', ' '.join(said.output))
        self.assertEqual(card()['full'], 3)  # Paused for today: 2 runs reached · 3 messages left out
        self.mail('Bug number 5')
        with self.assertNoLogs('personal-assistant', 'ERROR'):  # said once a day
            self.step()
        self.assertEqual(card()['full'], 4)
        self.app.action('routine_when', {'id': rid, 'words': 'whenever a customer reports a bug or a crash'}, owner_dashboard=True)
        self.assertEqual(card()['cap'], 2)  # new words keep the limit
        self.app.action('routine_when', {'id': rid, 'words': '', 'cap': 0}, owner_dashboard=True)  # No limit: it runs again at once
        self.assertEqual((card()['cap'], card()['full']), (0, None))
        self.mail('Bug number 6')
        self.step()
        self.assertEqual(len(self.runs(rid)), 3)
        with self.assertRaises(Exception):
            self.app.action('routine_when', {'id': rid, 'words': '', 'cap': -1}, owner_dashboard=True)

    def test_a_run_stays_in_the_area_of_its_messages(self):
        self.add()
        self.mail('Bug in the school app', account='p')
        self.step()
        message = self.sent[-1]['message']
        self.assertIn('p (gmail', message)
        self.assertNotIn('w (gmail', message)

    def test_a_run_reads_only_the_area_of_its_messages(self):
        rid = self.add()
        self.mail('Bug: the work export fails', thread='w-1')
        self.step()
        work = self.runs(rid)[0]
        with self.store.connect() as db:
            db.execute("UPDATE routine_runs SET state='ready',result='WORK-ONLY result' WHERE id=?", (work['id'],))
        with self.store.connect() as db:  # one learned in each area
            db.executemany("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,side) VALUES(?,'d',?,'fact','fact',?)",
                           [('The team ships on Fridays (WORK-FACT)', timeutil.now(), 'work'), ('The school closes at three (HOME-FACT)', timeutil.now(), 'personal')])
        self.mail('Bug in the school app', account='p', thread='p-1')
        self.step()
        mine = [r for r in self.runs(rid) if r['id'] != work['id']][0]
        self.assertNotIn('WORK-ONLY', self.sent[-1]['message'])  # never the last result of another area
        self.assertIn('HOME-FACT', self.sent[-1]['message'])  # what it learned: that area's only
        self.assertNotIn('WORK-FACT', self.sent[-1]['message'])
        session = {'_routine_session': 'agent:main:assistant-review-routine-' + mine['id']}
        with self.assertRaisesRegex(ValueError, 'only the accounts'):
            self.app.events_action('events', {'account_ids': ['all'], **session})
        with self.assertRaises(ValueError):
            self.app.events_action('events', {'account_ids': ['w'], **session})
        rows = self.app.events_action('events', {'account_ids': ['p', 'w'], **session})['events']
        self.assertTrue(rows)
        self.assertNotIn('work export', json.dumps(rows))
        with self.assertRaisesRegex(ValueError, 'only the accounts'):
            self.app.read_accounts({'account_ids': ['all'], **session})
        with self.assertRaises(ValueError):
            self.app.read_accounts({'account_ids': ['w'], **session})
        self.assertEqual(self.app.read_accounts({'account_ids': ['p'], **session})[0], ['p'])
        for name in ('graph', 'status'):  # they see every area: closed to it
            with self.assertRaisesRegex(ValueError, 'its own area'):
                self.app.action(name, {'op': 'search', 'query': 'export', **session})
        self.assertEqual(len(self.app.events_action('events', {'account_ids': ['all']})['events']), 2)  # the owner's own reads: everything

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

    def test_test_against_history_says_where_a_new_mailbox_starts(self):
        self.mail('Bug: export fails', ago=60 * 24 * 3)
        self.mail('Lunch?', ago=60 * 24 * 5)
        self.app.action('routine_try', {'words': BUG}, owner_dashboard=True)
        self.step()
        result = self.app.routines_view()['trying'][0]['test']['result']
        self.assertTrue(result.startswith('Checked back to '), result)
        self.assertIn('Would have run 1 time:', result)

    def test_its_own_usage_budget_pauses_it_for_the_day(self):
        rid = self.add()
        self.app.action('routine_when', {'id': rid, 'words': '', 'cap': 0}, owner_dashboard=True)  # No limit
        with patch.object(tr, 'TOKENS_DAY', tr.RUN_TOKENS * 2 + 5000):  # two runs and its small model's tokens
            for n in range(4):
                self.mail(f'Bug number {n}')
            with self.assertLogs('personal-assistant', 'ERROR'):
                self.step()
        self.assertEqual(len(self.runs(rid)), 2)
        card = self.app.routines_view()['routines'][0]['trigger']
        self.assertEqual((card['spent'], card['full']), (True, 2))

    def test_test_against_history_says_how_far_back_a_busy_inbox_got(self):
        for days in (1, 2, 3, 4, 5):
            self.mail(f'Bug number {days}', ago=60 * 24 * days)
        with patch.object(tr, 'DRY_SCAN', 3):
            self.app.action('routine_try', {'words': BUG}, owner_dashboard=True)
            self.step()
        result = self.app.routines_view()['trying'][0]['test']['result']
        self.assertTrue(result.startswith('Checked the last 3 messages, back to '), result)
        self.assertIn('Would have run 3 times:', result)
        self.assertNotIn('Bug number 4', result)

    def skill(self, name='Bug triage', status='on'):
        with self.store.connect() as db:
            skills.ensure(db)
            db.execute("INSERT INTO skills(id,slug,name,description,body,status,origin,sha,created_at,updated_at) VALUES(?,?,?,?,?,?,'owner','x','2026-01-01','2026-01-01')",
                       (name[:3], name.lower().replace(' ', '-'), name, 'For bug reports', 'Check for a duplicate first. Then write a reply.', status))
        return name[:3]

    def test_a_skill_runs_when_something_happens_and_is_tried_on_a_past_message(self):
        sid = self.skill()
        self.skill('Other way')
        first, second = self.mail('Bug: export fails', ago=60 * 24 * 3), self.mail('Bug: login fails', ago=60 * 24 * 2)
        rid = self.app.action('routine_try', {'skill': sid, 'words': 'a customer reports a bug'}, owner_dashboard=True)['made']
        self.step()
        card = self.app.routines_view()['trying'][0]
        self.assertEqual((card['name'], card['skill'], card['trigger']['when']), ('Bug triage', {'name': 'Bug triage', 'on': True}, 'a customer reports a bug'))
        self.assertEqual((card['test']['next'], card['test']['on'], self.sent), (second, None, []))
        with self.assertRaisesRegex(ValueError, 'against your history'):  # only a message its test found
            self.app.action('routine_try', {'id': rid, 'on': 99999}, owner_dashboard=True)
        self.app.action('routine_try', {'id': rid, 'on': second}, owner_dashboard=True)
        self.step()
        message = next(x['message'] for x in self.sent if x['action'] == 'start')
        self.assertIn(f'event_ids [{second}]', message)
        self.assertIn('Check for a duplicate first', message)  # this skill in full, by its tie, not by its name
        self.assertIn('It runs on a past message', message)
        run = self.runs(rid)[-1]
        self.app.routine_result_action('routine_result', {'_routine_session': 'agent:main:assistant-review-routine-' + run['id'], 'text': 'A reply',
                                                          'name': 'Renamed', 'draft': {'title': 'Reply to the bug', 'text': 'Hello', 'act': 'send'}}, False)
        card = self.app.routines_view()['trying'][0]
        self.assertEqual((card['name'], card['test']['result'], card['test']['on'], card['test']['next']),
                         ('Bug triage', 'A reply', {'id': second, 'title': 'Bug: login fails'}, first))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)  # shown, no to-do
        self.app.action('routine_try', {'id': rid, 'on': first}, owner_dashboard=True)
        with self.store.connect() as db:
            rt.finish(db, self.runs(rid)[-1]['id'], 'failed', self.app.routines_stamp(), error='runtime_timeout')
        self.assertEqual(self.app.routines_view()['trying'][0]['test']['next'], first)  # it failed: the same one again
        self.app.action('routine_accept', {'id': rid}, owner_dashboard=True)
        self.assertEqual(self.runs(rid), [])  # no test is kept as a result

    def test_if_starts_run_when_too(self):
        got = self.app.routine_skill_when('If a new lead emails me', {'name': 'Leads'}, timeutil.clock().date())
        self.assertEqual((got['trigger']['when'], got['instructions']), ('a new lead emails me', 'Follow the skill Leads'))

    def test_a_skill_that_is_off_can_be_tested_and_goes_on_with_add(self):
        sid, seen = self.skill(status='off'), self.mail('Bug: export fails', ago=60 * 24 * 2)
        rid = self.app.action('routine_try', {'skill': sid, 'words': 'a customer reports a bug'}, owner_dashboard=True)['made']
        self.step()
        self.app.action('routine_try', {'id': rid, 'on': seen}, owner_dashboard=True)
        self.step()
        self.assertIn('Check for a duplicate first', next(x['message'] for x in self.sent if x['action'] == 'start'))
        self.assertFalse(self.app.routines_view()['trying'][0]['skill']['on'])
        turned = []
        self.app.skills = SimpleNamespace(workspace=None, toggle=lambda i, on: turned.append((i, on)))
        with self.assertRaisesRegex(ValueError, 'Turn the skill on first'):
            self.app.action('routine_accept', {'id': rid}, owner_dashboard=True)
        self.assertEqual(turned, [])
        self.app.action('routine_accept', {'id': rid, 'skill_on': True}, owner_dashboard=True)
        self.assertEqual((turned, [r['state'] for r in self.app.routines_view()['routines']]), ([(sid, True)], ['on']))

    @patch('machine.app.passkey_notice.notice')
    def test_missing_skill_stops_trigger_judgments_and_returns_on_its_own(self, notice):
        sid = self.skill()
        rid = self.app.action('routine_try', {'skill': sid, 'words': 'a customer reports a bug'}, owner_dashboard=True)['made']
        self.app.action('routine_accept', {'id': rid}, owner_dashboard=True)
        with self.store.connect() as db:
            db.execute("UPDATE skills SET status='off' WHERE id=?", (sid,))
        for n in range(2):
            self.mail(f'Bug: report {n}')
            self.step()
        self.mail('Bug: import')
        self.step()
        notice.assert_called_once()
        self.assertEqual(notice.call_args.kwargs['fragment'], '#learning=skills')
        self.assertEqual(len(self.asked), 2)
        with self.store.connect() as db:
            db.execute("UPDATE skills SET status='on' WHERE id=?", (sid,))
        self.step()
        self.assertEqual(len(self.asked), 3)
        self.assertEqual(len([s for s in self.sent if s['action'] == 'start']), 1)

    def test_a_routine_never_runs_without_its_skill_and_says_so(self):
        sid = self.skill()
        rid = self.app.action('routine_try', {'skill': sid, 'words': 'every Monday at 9, only my open ones'}, owner_dashboard=True)['made']
        self.app.action('routine_accept', {'id': rid}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertEqual((rt.get(db, rid)['at'], rt.get(db, rid)['trigger']), ('09:00', None))
            db.execute("UPDATE skills SET status='off' WHERE id=?", (sid,))
        self.step()
        card = self.app.routines_view()['routines'][0]
        self.assertEqual(([x for x in self.sent if x['action'] == 'start'], card['runs'][0]['state'], card['skill']['on']), ([], 'failed', False))
        self.assertIn('off or gone', card['runs'][0]['why'])
        with self.assertRaisesRegex(ValueError, 'That skill is gone'):
            self.app.action('routine_try', {'skill': 'none', 'words': 'a customer reports a bug'}, owner_dashboard=True)


if __name__ == '__main__':
    unittest.main()
