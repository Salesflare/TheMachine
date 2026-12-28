"""Routines by asking (machine/app/routine_chat.py, machine/routines/asked.py, docs/help/routines.md): what a to-do's run, the owner's own
chat or Talk asks for becomes a routine of the app's own, on at once and linked to its to-do; what the owner does
themselves becomes a repeating to-do. What is answered and shown is read back from the record, a reply that claims a schedule that
isn't saved goes back to the run, and an OpenClaw job an earlier run made is offered once and goes off when it is taken."""
import datetime as dt
import json
import sqlite3
import tempfile
import threading
import time
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine.todos import recurring
import timeutil
from machine.engine.tools import openclaw_jobs, policy
from machine.owner_error import OwnerError
from machine.routines import asked as routine_asks
from machine.routines import core as rt
from pinned import pinned
from test_routine_imports import JOB, cron, job_row, openclaw

T = dt.datetime
SESSION = 'agent:main:assistant-review-routine-'
WHAT = 'Look for used standing desks near Ghent under 300 euro and draft a message to each seller'


class Asked(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite', protect=True)  # sealed, as every Machine is
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [{'id': 'p', 'boundary': 'personal', 'service': 'gmail'}, {'id': 'w', 'boundary': 'work:acme.example', 'service': 'gmail'}],
                           'timezone': 'Europe/Brussels', 'openclaw_state': self.temp.name + '/openclaw.sqlite'}
        self.store.accounts = self.app.config['accounts']
        pin = pinned('2026-11-10T10:30:00+01:00'); self.pin = pin.__enter__(); self.addCleanup(pin.__exit__, None, None, None)  # a Tuesday
        self.sent, self.told, self.off = [], [], True
        self.now = T(2026, 11, 10, 10, 30)
        for name, value in (('routines_now', lambda s: self.now), ('background_pause', lambda s, **k: None),
                            ('background_spaced', lambda s: True), ('background_started', lambda s: None),
                            ('preparation_gateway', lambda s, request: self.gateway(request)),
                            ('openclaw_job_off', lambda s, job: self.off and self.turn_off(job)),
                            ('routine_tell', lambda s, routine, text: self.told.append((routine['name'], text)))):
            p = patch.object(machine_main.App, name, value); p.start(); self.addCleanup(p.stop)
        self.app.routine_claim_model = lambda prompt: 'TRUE'
        event = self.store.reviewed_event('p', 'e1', 'gmail.message', 'Desk', 'A desk', {'sender_display': 'Kim'})
        self.sid = self.store.suggest('k1', 'Find a used standing desk', 'Three sellers wrote back.', [event])['id']

    def gateway(self, request):
        self.sent.append(request)
        return {'status': 'admitted'} if request['action'] == 'start' else {'status': 'pending'}

    def turn_off(self, job):
        with closing(sqlite3.connect(self.app.config['openclaw_state'])) as db, db:
            return bool(db.execute('UPDATE cron_jobs SET enabled=0 WHERE job_id=?', (job,)).rowcount)

    def note(self, text='can we repeat this every week?', n=1):
        """The owner's message in the to-do's chat: the run on it."""
        self.store.decide(self.sid, 'other', text, f'chat-{n}', 'dashboard')
        with self.store.connect() as db:
            return db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]

    def ask(self, job, **args):
        return self.app.action('routines', {**args, '_prep_run': job}, owner_dashboard=False)

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute(sql, args)]

    def test_every_week_in_the_chat_is_a_routine_on_at_once(self):
        job = self.note()
        got = self.ask(job, do='add', who='machine', when='every Wednesday at 10:00', what=WHAT, name='Used standing desks')
        self.assertEqual((got['saved'], got['did'], got['routine']['name'], got['routine']['state']), (True, 'added', 'Used standing desks', 'on'))
        self.assertIn('10:00', got['routine']['when'])
        self.assertNotIn('2026-', got['routine']['next'])  # as the owner reads dates
        row, = self.rows('SELECT * FROM routines')
        self.assertEqual((row['origin'], row['todo'], row['state'], row['next_due'], row['at']), ('chat', self.sid, 'on', '2026-11-11', '10:00'))
        self.assertEqual(self.ask(job, do='add', who='machine', when='every Wednesday at 10:00', what=WHAT)['routine']['id'], row['id'])  # asked twice: one
        self.assertEqual(len(self.rows('SELECT id FROM routines')), 1)
        with self.store.connect() as db:
            item, = self.app.routine_chat_items(db, self.sid)
            card = {'id': self.sid}
            routine_asks.annotate(db, [card])
        self.assertEqual((item['did'], item['routine']['next_due'], item['routine']['at']), ('added', '2026-11-11', '10:00'))
        self.assertEqual(card['routines'][0]['id'], row['id'])
        self.assertEqual(self.app.routines_view()['routines'][0]['todo'], {'id': self.sid, 'title': 'Find a used standing desk'})

    def test_rhythms_a_run_can_write(self):
        for when, rule, day, at in (
                ('every week on Wednesday at 10:00', {'unit': 'week', 'n': 1}, '2026-11-11', '10:00'), ('weekly on Friday at 16:00', {'unit': 'week', 'n': 1}, '2026-11-13', '16:00'),
                ('every first Monday at 9:00', {'unit': 'month', 'n': 1, 'nth': 1}, '2026-12-07', '09:00'), ('daily at 7:30', {'unit': 'day', 'n': 1}, '2026-11-11', '07:30'),
                ('every weekday at 8:00', {'unit': 'weekday', 'n': 1}, '2026-11-11', '08:00'), ('every quarter', {'unit': 'month', 'n': 3}, None, None),
                ('every month on the 15th', {'unit': 'month', 'n': 1}, '2026-11-15', None), ('every 3 hours', {'unit': 'hour', 'n': 3}, None, None)):
            got = self.app.routine_when_said(when)
            self.assertEqual(rt.clean_rule(got['rule']), rule, when)
            if day:
                self.assertEqual(rt.first_due(rule, got['anchor'], got['at'] or '09:00', self.now).isoformat(), day, when)
            if at:
                self.assertEqual(got['at'], at, when)
        self.assertEqual(self.app.routine_when_said('every Wednesday at 10:00', '2026-12-30')['anchor'].isoformat(), '2026-12-30')
        for when in ('every Monday and Thursday', 'soon', 'twice a week'):  # never silently half of it
            with self.assertRaisesRegex(ValueError, 'one rhythm'):
                self.app.routine_when_said(when)

    def test_requests_in_several_languages(self):
        """The run reads the language and writes the rhythm in English; the words of the work stay the owner's own."""
        for n, (said, args, want) in enumerate((
                ('kunnen we dit elke week herhalen?', {'when': 'every Tuesday at 10:30', 'what': 'Zoek nieuwe zoekertjes en schrijf de verkopers'}, ('week', None)),
                ('le premier lundi de chaque mois', {'when': 'every first Monday at 9:00', 'what': 'Cherche les nouvelles annonces'}, ('month', None)),
                ('behalte das im Auge', {'when': 'every weekday at 8:00', 'what': 'Prüfe, ob neue Anzeigen da sind'}, ('weekday', None)),
                ('hasta el 15 de diciembre, cada semana', {'when': 'every Tuesday at 9:00', 'what': 'Busca anuncios nuevos', 'until': '2026-12-15'}, ('week', '2026-12-15'))), 1):
            got = self.ask(self.note(said, n), do='add', who='machine', **args)
            row, = self.rows('SELECT * FROM routines WHERE id=?', got['routine']['id'])
            self.assertEqual((json.loads(row['rule'])['unit'], row['until'], row['instructions']), (*want, args['what']))

    def test_until_ends_it_after_its_last_day(self):
        job = self.note('every week until the 24th')
        rid = self.ask(job, do='add', who='machine', when='every Tuesday at 9:00', what=WHAT, until='2026-11-24')['routine']['id']
        with self.store.connect() as db:
            row = rt.get(db, rid)
            self.assertEqual(rt.due_period(row, T(2026, 11, 24, 9, 1)), '2026-11-24')  # its last day still runs
            self.assertEqual(rt.end_passed(db, T(2026, 11, 24, 9, 1), 'x'), 0)
            self.assertEqual(rt.due_period(row, T(2026, 12, 2, 9)), '2026-11-24')  # a Machine off that day: the last one, never one past it
            db.execute("UPDATE routines SET next_due='2026-12-01' WHERE id=?", (rid,))
            self.assertIsNone(rt.due_period(rt.get(db, rid), T(2026, 12, 2, 9)))
            self.assertEqual(rt.end_passed(db, T(2026, 11, 25, 9), 'x'), 1)
            self.assertEqual(rt.get(db, rid)['state'], 'paused')
            rt.set_state(db, rid, 'on', T(2026, 11, 26, 9), 'x')  # resumed: no end any more
            self.assertIsNone(rt.get(db, rid)['until'])
        with self.assertRaisesRegex(ValueError, 'No date'):
            self.ask(self.note('x', 2), do='add', who='machine', when='every Monday at 9:00', what=WHAT + '!', until='2026-11-12')
        self.assertEqual(len(self.rows('SELECT id FROM routines')), 1)

    def test_change_pause_stop_run_and_list(self):
        job = self.note()
        rid = self.ask(job, do='add', who='machine', when='every Wednesday at 10:00', what=WHAT, name='Desks')['routine']['id']
        self.assertIn('08:30', self.ask(job, do='change', when='every Friday at 8:30')['routine']['when'])  # the to-do's own, unnamed
        self.assertEqual(self.ask(job, do='change', id=rid, what='Look for used desks only')['routine']['name'], 'Desks')
        self.assertEqual(self.ask(job, do='pause')['routine']['state'], 'paused')
        self.assertNotIn('next', self.ask(job, do='list')['routines'][0])
        self.assertEqual(self.ask(job, do='resume')['did'], 'resumed')
        self.assertEqual(self.ask(job, do='run_now')['did'], 'run now')
        self.assertEqual(len(self.rows('SELECT id FROM routine_runs')), 1)
        self.assertTrue(self.ask(job, do='list')['routines'][0]['this_todo'])
        self.assertEqual(self.ask(job, do='stop')['did'], 'stopped')  # "stop repeating"
        self.assertEqual(self.ask(job, do='list')['routines'], [])
        with self.assertRaisesRegex(ValueError, 'no routines'):
            self.ask(job, do='pause')
        with self.store.connect() as db:
            items = self.app.routine_chat_items(db, self.sid)
        self.assertEqual([i['did'] for i in items], ['added', 'changed', 'changed', 'paused', 'resumed', 'running', 'stopped'])
        self.assertFalse(any('routine' in i for i in items))  # stopped: only what was done

    def test_the_owners_own_work_repeats_as_a_todo(self):
        job = self.note('I have to pay this every month on the 15th')
        got = self.ask(job, do='add', who='owner', when='every month on the 15th')
        self.assertEqual((got['saved'], got['repeating_todo']['title']), (True, 'Find a used standing desk'))
        self.assertEqual(self.rows('SELECT id FROM routines'), [])
        series, = self.rows('SELECT * FROM recurring_series')
        self.assertEqual((series['current_id'], series['anchor'][-2:], series['stopped_at']), (self.sid, '15', None))
        self.ask(job, do='change', when='every Friday', until='2026-12-01')
        series, = self.rows('SELECT * FROM recurring_series')
        self.assertEqual((json.loads(series['rule'])['unit'], series['anchor'], series['until']), ('week', '2026-11-13', '2026-12-01'))
        self.assertEqual(self.ask(job, do='stop')['did'], 'stopped')
        self.assertTrue(self.rows('SELECT stopped_at FROM recurring_series')[0]['stopped_at'])
        self.ask(job, do='add', who='owner', when='every Friday', new_todo='Water the plants')
        self.assertEqual([r['title'] for r in self.rows('SELECT title FROM suggestions')].count('Water the plants'), 1)

    def test_a_repeating_todo_ends_after_its_last_day(self):
        job = self.note('every Friday until the 20th')
        self.ask(job, do='add', who='owner', when='every Friday', until='2026-11-20')
        with self.store.connect() as db:
            db.execute("UPDATE recurring_series SET current_id=NULL,next_due='2026-11-27'")
            self.assertEqual(recurring.tick(db, dt.date(2026, 11, 28), 'x'), [])
        self.assertTrue(self.rows('SELECT stopped_at FROM recurring_series')[0]['stopped_at'])

    def test_only_the_owners_own_word_changes_one(self):
        with self.assertRaisesRegex(ValueError, 'when the owner asks'):
            self.app.action('routines', {'do': 'list'}, owner_dashboard=False)  # no run: a review, the local CLI
        with self.assertRaises(ValueError):
            self.app.action('routines', {'do': 'add', '_owner_chat': True}, owner_dashboard=False)
        with self.store.connect() as db:
            self.store.start_ahead(db, self.sid, 'ahead:1')
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]
        self.assertEqual(self.ask(job, do='list')['routines'], [])
        with self.assertRaisesRegex(ValueError, 'Nobody asked'):
            self.ask(job, do='add', who='machine', when='every day at 9', what=WHAT)
        chat = lambda **a: self.app.action('routines_chat', {**a, '_owner_chat': True}, owner_dashboard=False)
        self.assertEqual(chat(do='list')['routines'], [])
        with self.assertRaisesRegex(ValueError, 'only when the owner asks'):
            chat(do='add', who='machine', when='every day at 9:00', what=WHAT)
        self.app.owner_said_last = ('webchat-said:1', time.time())
        self.assertTrue(chat(do='add', who='machine', when='every day at 9:00', what=WHAT)['saved'])
        self.assertIsNone(self.rows('SELECT todo FROM routines')[0]['todo'])
        self.assertEqual(len(self.app.talk_tool(None, 'routines', {'do': 'list'}, ids=True)['routines']), 1)
        self.assertIn('error', self.app.talk_tool(None, 'routines', {'do': 'pause', 'id': 'nope'}, ids=True))

    def save(self, job, reply, **more):
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running' WHERE job_id=?", (job,))
        return self.app.action('prepare', {'suggestion_id': self.sid, 'job_id': job, 'reply': reply, 'body': 'Three sellers wrote back.', 'outcome': 'answered', 'checked': True, 'note_kind': 'new_ask', **more},
                               owner_dashboard=False)

    def said(self, job, reply, **more):
        """One saved reply as a run saves it: its call kept first, then the save. What the to-do's chat shows for it."""
        with self.store.connect() as db:
            self.calls = getattr(self, 'calls', 0) + 1
            db.execute('INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,?,?) ON CONFLICT DO NOTHING', (job, self.sid, job, 'ok', 'x'))
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,?,?,?)', (job, f'r{self.calls}', 'assistant_signals',
                       json.dumps({'action': 'prepare', 'args': {'suggestion_id': self.sid, 'reply': reply, **more}}), timeutil.clock().isoformat()))
        return self.save(job, reply, **more)

    def shown(self, job):
        with self.store.connect() as db:
            return [r['text'] for r in self.app.card_chat_service(db, self.sid)[1].get(job, [])]

    def checked(self):
        thread = (self.app.__dict__.get('_claims_later') or {}).get('thread')
        if thread:
            thread.join(10)

    def test_a_reply_is_saved_and_shown_before_its_check(self):
        go, seen = threading.Event(), []

        def judge(prompt):
            seen.append(prompt); go.wait(10)
            return 'FALSE' if 'I will look every week' in prompt else 'TRUE'
        self.app.routine_claim_model = judge
        job = self.note()
        self.assertEqual(self.said(job, 'Yes, I will look every week.')['status'], 'prepared')  # the check still waits
        self.assertEqual(self.shown(job), ['Yes, I will look every week.'])
        self.assertTrue(self.app.routine_claim_waiting(job))  # what Slack waits for: a posted reply can't be put right
        go.set(); self.checked()
        self.assertFalse(self.app.routine_claim_waiting(job))
        self.assertEqual(self.shown(job), ['Nothing is scheduled for this yet.\n\nYes, I will look every week.'])
        self.assertEqual(self.rows('SELECT body FROM suggestions WHERE id=?', self.sid)[0]['body'], 'Three sellers wrote back.')
        with self.store.connect() as db:
            self.assertEqual(routine_asks.of_todo(db, self.sid), [])  # no line about a change
        job = self.note('thanks', 2)
        self.said(job, 'You are welcome.'); self.checked()
        self.assertEqual((self.shown(job), len(seen)), (['You are welcome.'], 2))

    def test_a_result_that_is_the_todos_text_is_put_right_there_too(self):
        self.app.routine_claim_model = lambda prompt: 'FALSE'
        self.save(self.note(), '', body='I check this every Monday.'); self.checked()
        self.assertEqual(self.rows('SELECT body FROM suggestions WHERE id=?', self.sid)[0]['body'], 'Nothing is scheduled for this yet.\n\nI check this every Monday.')

    def test_a_turn_about_routines_is_checked_before_it_is_saved(self):
        seen = []

        def judge(prompt):
            seen.append(prompt)
            return 'FALSE' if 'nothing at all' in prompt else 'TRUE'
        self.app.routine_claim_model = judge
        job = self.note()
        self.ask(job, do='list')
        for _ in range(2):
            with self.assertRaisesRegex(ValueError, 'assistant_signals routines'):
                self.save(job, 'Yes. I scheduled it for Wednesdays at 10:00.')
        self.said(job, 'Yes. I scheduled it for Wednesdays at 10:00.'); self.checked()  # still: saved, with the truth on top
        self.assertTrue(self.shown(job)[-1].startswith('Nothing is scheduled for this yet.'))
        job = self.note('really?', 2)
        self.ask(job, do='add', who='machine', when='every Wednesday at 10:00', what=WHAT, name='Desks')
        asked = len(seen)
        self.save(job, 'Added. It runs on Wednesdays at 10:00.')
        self.assertEqual(len(seen), asked + 1)  # once, not again after it
        self.assertIn('Desks: ', seen[-1])
        self.assertIn('Done in this turn: added: Desks', seen[-1])

        def broken(prompt):
            raise TimeoutError
        self.app.routine_claim_model = broken
        self.said(self.note('thanks', 3), 'You are welcome.'); self.checked()  # a check that fails changes nothing
        self.assertIsNone(self.app._claims_later['thread'])

    def test_an_older_bridge_that_let_a_run_make_a_job_is_not_called_untrue(self):
        self.app.routine_claim_model = lambda prompt: 'FALSE'
        self.own_job()
        with self.store.connect() as db:
            job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]
        self.said(job, 'I look every Wednesday.'); self.checked()
        self.assertEqual(self.shown(job)[-1], 'I look every Wednesday.')  # it does run, and is offered as a routine

    def run_of(self, rid):
        with self.store.connect() as db:
            rt.run_now(db, rid, self.app.routines_stamp())
        self.app.routines_step()
        run = self.rows('SELECT * FROM routine_runs WHERE routine_id=? ORDER BY rowid DESC', rid)[0]
        return run['id'], [s for s in self.sent if s['action'] == 'start'][-1]['message']

    def report(self, run, **args):
        got = self.app.action('routine_result', {'_routine_session': SESSION + run, **args}, owner_dashboard=False)
        return got if got['saved'] else self.app.action('routine_result', {'_routine_session': SESSION + run, **args}, owner_dashboard=False)

    def test_its_runs_know_the_todo_and_who_was_written_to(self):
        rid = self.ask(self.note('ask at most 250, pickup in Ghent'), do='add', who='machine', when='every Wednesday at 10:00', what=WHAT, name='Desks')['routine']['id']
        with self.store.connect() as db:
            columns = {r['name']: r for r in db.execute('PRAGMA table_info(action_jobs)')}
            row = {k: '' for k, r in columns.items() if r['notnull'] and r['dflt_value'] is None}
            row.update(id='a1', suggestion_id=self.sid, status='sent', payload=json.dumps({'kind': 'email', 'to': ['sam@shop.example'], 'to_name': 'Sam', 'subject': 'Desk', 'body': 'Hi'}),
                       updated_at='2026-11-10T09:00:00+00:00')
            db.execute(f"INSERT INTO action_jobs({','.join(row)}) VALUES({','.join('?' * len(row))})", tuple(row.values()))
        run, message = self.run_of(rid)
        for said in ('Find a used standing desk', 'Three sellers wrote back.', 'ask at most 250', 'Sam (sam@shop.example), sent 2026-11-10', 'up to 3 messages'):
            self.assertIn(said, message)
        drafts = [{'title': f'Message to seller {n}', 'to': f's{n}@shop.example', 'text': f'Hi, is desk {n} still there?', 'act': 'send', 'account': 'p'} for n in (1, 2)]
        with self.assertRaisesRegex(ValueError, 'At most 3'):
            self.report(run, text='Two new ones.', title='Write to 2 sellers', drafts=drafts * 2)
        self.report(run, text='Two new ones.', title='Write to 2 sellers', drafts=drafts)
        todo, = self.rows("SELECT * FROM suggestions WHERE dedupe_key=?", f'routine-draft:{run}')
        self.assertEqual((todo['title'], todo['status'], todo['early']), ('Write to 2 sellers', 'accepted', 1))  # got ready, then it arrives with Send
        event, = self.rows("SELECT body FROM events WHERE kind='routine.draft'")
        for d in drafts:
            self.assertIn(d['text'], event['body'])
            self.assertIn(d['to'], event['body'])
        self.assertEqual(self.told, [])  # the to-do is the news

    def test_a_result_without_a_draft_is_told_and_nothing_new_isnt(self):
        rid = self.ask(self.note('keep an eye on it'), do='add', who='machine', when='every day at 9:00', what='Tell me when the price drops', name='Price')['routine']['id']
        run, _ = self.run_of(rid)
        self.report(run, text='It dropped to 240.')
        self.assertEqual(self.told, [('Price', 'It dropped to 240.')])
        with self.store.connect() as db:
            db.execute("UPDATE routine_runs SET state='ready',finished_at='x',period='earlier'")
        run, _ = self.run_of(rid)
        self.report(run, nothing=True, why='Same price')
        self.assertEqual(len(self.told), 1)

    def own_job(self, made=True, expr='0 10 * * 3'):
        openclaw(self.app.config['openclaw_state'], [job_row(JOB, 'Weekly desks', WHAT, cron(expr))])
        job = self.note()
        if made:
            with self.store.connect() as db:
                db.execute('INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,?,?) ON CONFLICT DO NOTHING', (job, self.sid, job, 'ok', 'x'))
                db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at) VALUES(?,?,?,?,?,?)',
                           (job, 'c1', 'cron', json.dumps({'action': 'add', 'job': {'name': 'Weekly desks'}}), json.dumps({'id': JOB}), 'x'))

    def step(self):
        with self.store.connect() as db:
            return self.app.routines_own_jobs(db, self.now, self.app.routines_stamp())

    def test_a_job_is_found_with_message_protection_on(self):
        self.own_job()
        with closing(sqlite3.connect(self.store.path)) as raw:  # what a call answered is sealed: SQL can't search it
            self.assertNotIn(JOB.encode(), raw.execute('SELECT result FROM preparation_calls').fetchone()[0])
        self.assertEqual(self.step(), 1)
        self.assertEqual(self.rows('SELECT todo FROM routines')[0]['todo'], self.sid)

    def test_a_job_our_run_made_is_offered_once_and_goes_off_when_taken(self):
        self.own_job()
        self.assertEqual(self.step(), 1)
        self.app._routines_own_at = 0
        self.assertEqual(self.step(), 0)  # once
        row, = self.rows('SELECT * FROM routines')
        self.assertEqual((row['state'], row['todo'], row['at'], json.loads(row['rule'])), ('suggested', self.sid, '10:00', {'unit': 'week', 'n': 1}))
        self.off = False
        with self.assertRaisesRegex(OwnerError, 'old job'):
            self.app.action('routine_accept', {'id': row['id']}, owner_dashboard=True)
        self.assertEqual(self.rows('SELECT state FROM routines')[0]['state'], 'suggested')  # nothing added while the old one runs
        self.app.config['openclaw_off'] = 'unused'  # it runs on for the owner alone
        with self.assertRaisesRegex(OwnerError, 'Turn it off there first'):
            self.app.action('routine_accept', {'id': row['id']}, owner_dashboard=True)
        self.app.config['openclaw_off'] = False
        self.off = True
        self.app.action('routine_accept', {'id': row['id']}, owner_dashboard=True)
        row, = self.rows('SELECT * FROM routines')
        self.assertEqual((row['state'], row['next_due']), ('on', '2026-11-11'))
        with closing(sqlite3.connect(self.app.config['openclaw_state'])) as db:
            self.assertEqual(db.execute('SELECT enabled FROM cron_jobs').fetchone()[0], 0)
        self.assertEqual(self.app.routines_view()['routines'][0]['old_job'], False)

    def test_with_openclaw_off_a_job_that_rests_there_is_added_at_once(self):
        self.own_job()
        self.step()
        row, = self.rows('SELECT * FROM routines')
        self.off, self.app.config['openclaw_off'] = False, True
        self.app.action('routine_accept', {'id': row['id']}, owner_dashboard=True)
        row, = self.rows('SELECT * FROM routines')
        self.assertEqual((row['state'], row['old_job']), ('on', None))  # not said to be off: asked once OpenClaw is back

    def test_one_left_out_before_is_offered_after_all_and_someones_own_job_never(self):
        self.own_job(made=False)
        self.assertEqual(self.step(), 0)
        with self.store.connect() as db:
            rt.create(db, WHAT, {'unit': 'week', 'n': 1}, self.now.date(), '10:00', self.now, 'x', origin='openclaw:' + JOB, state='skipped')
        self.app._routines_own_at = 0
        self.assertEqual(self.step(), 0)
        with patch.object(routine_asks, 'job_todo', return_value=self.sid):
            self.app._routines_own_at = 0
            self.assertEqual(self.step(), 1)
        self.assertEqual([r['state'] for r in self.rows('SELECT state FROM routines')], ['suggested'])


class NoJobs(unittest.TestCase):
    def test_a_run_makes_no_openclaw_job(self):
        for tool, params, adds in (
                ('cron', {'action': 'add'}, True), ('automations', {'action': 'create'}, True), ('cron', {'action': 'list'}, False), ('cron', {'action': 'update'}, False),
                ('cron', {'action': 'remove'}, False), ('exec', {'command': 'openclaw cron add --name x --cron "0 10 * * 3"'}, True),
                ('exec', {'command': 'cd /tmp && /usr/bin/openclaw automations create --name x'}, True), ('exec', {'command': 'openclaw cron list'}, False),
                ('exec', {'command': 'openclaw cron disable abc'}, False), ('exec', {'command': 'grep "openclaw cron add" notes.md'}, False)):
            self.assertEqual(openclaw_jobs.adds(tool, params), adds, (tool, params))
        self.assertIn('assistant_signals routines', openclaw_jobs.REFUSED)
        self.assertIn(policy.ROUTINES, policy.RULES['preparation'].actions)
        for kind in ('review', 'profile', 'skills', 'routine'):
            self.assertNotIn(policy.ROUTINES, policy.RULES[kind].actions)


if __name__ == '__main__':
    unittest.main()
