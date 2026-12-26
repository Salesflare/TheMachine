"""Offline replay with synthetic suppliers. Model answers stand in for planning, never for evidence or approvals."""
import datetime as dt
import json
import unittest
from unittest.mock import patch

from machine.people import responsibilities as care
from machine import timeutil
import test_goals
from machine.owner_error import OwnerError


class Responsibilities(unittest.TestCase):
    def setUp(self):
        fixture = test_goals.Goals()
        self.addCleanup(fixture.doCleanups)
        fixture.setUp()
        self.app, self.store = fixture.app, fixture.store
        self.app.ahead_per_day = lambda: (24, 'cap')
        self.args = dict(text='Find three landscape architects', area='personal', success='Compare proposals and propose visits',
                         mode='finite', limits='Weekdays only')
        self.gid = self.change('add')['id']

    def change(self, op, **kwargs):
        args = {**self.args, 'op': op, 'id': getattr(self, 'gid', None), **kwargs}
        return self.app.goal_action('goal_change', args, True)['goals']['items'][0]

    def claim(self):
        with self.store.connect() as db:
            job = care.pending(db, self.app.config)
            if job:
                care.claim(db, job)
            return job

    def tick(self, hours=1):
        timeutil.pin(timeutil.clock() + dt.timedelta(hours=hours))

    def mail(self, sender, body, account='p'):
        self.store.commit_page(account, {}, [dict(account_id=account, source_id=sender, kind='gmail.message', deleted=False,
            occurred_at=timeutil.stamp(), title='Re: estimate', body=body,
            metadata={'from': sender + '@example.org', 'thread_id': sender})])

    def test_permissions_and_inflight(self):
        self.assertIsNone(self.claim())
        with self.assertRaises(OwnerError):  # a Personal goal never hands over to the Work side
            self.change('delegate', area='work')
        with self.assertRaises(OwnerError):
            self.app.goal_action('goal_change', dict(self.args, op='delegate', id=self.gid), False)
        self.change('delegate')
        job = self.claim()
        self.change('pause')
        care.apply(self.app, job, dict(steps=[dict(kind='research', key='find', event=0, title='Find candidates', body='Find suitable local suppliers')]))
        self.tick(48)
        self.assertIsNone(self.claim())
        self.assertFalse(self.change('resume')['care']['tasks'])
        self.assertIsNotNone(self.claim())
        self.assertNotIn('care', self.change('stop'))
        self.assertIsNone(self.claim())

    def test_background_worker_honors_pause_and_routes_to_preparation(self):
        self.change('delegate')
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at) VALUES('first_card_shown',?)", (timeutil.stamp(),))
        step = dict(kind='research', key='find', event=0, title='Find nearby studios', body='Research three nearby landscape architects.')
        self.app.goals_model = lambda config, prompt: json.dumps(dict(steps=[step]))
        with patch.object(self.app, 'background_spaced', return_value=True), patch.object(self.app, 'background_started'), \
                patch.object(self.app, 'background_pause', return_value=True) as paused:
            self.assertIsNone(self.app.goals_step())
            paused.return_value = False
            self.assertEqual(self.app.goals_step(), 'care')
            self.app._goals_thread.join(timeout=10)
        with self.store.connect() as db:
            job = db.execute('SELECT s.title,s.early FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id').fetchone()
            self.assertEqual(tuple(job), (step['title'], 1))
            self.assertFalse(db.execute('SELECT 1 FROM action_jobs').fetchone())

    def test_new_goal_handed_over_and_its_todos_link_back(self):
        """Take care of this from a to-do or project: one press makes the goal in the to-do's area and starts the plan;
        a to-do the plan made says Part of: that goal instead of Helps:."""
        with self.assertRaises(OwnerError):
            self.app.goal_action('goal_change', dict(self.args, op='delegate', id=None, success=''), True)
        items = self.app.goal_action('goal_change', dict(self.args, op='delegate', id=None, text='Get three garden quotes'),
                                     True)['goals']['items']
        new = next(i for i in items if i['text'] == 'Get three garden quotes')
        self.assertEqual((new['area'], new['care']['state'], new['care']['mode']), ('personal', 'active', 'finite'))
        with self.store.connect() as db:
            job = care.pending(db, self.app.config)
            care.claim(db, job)
        care.apply(self.app, job, dict(steps=[dict(kind='research', key='find', event=0, title='Find nearby studios',
                                                   body='Research three nearby landscape architects.')]))
        self.assertEqual(job['goal']['id'], new['id'])
        sid = next(i for i in self.app.goals_view()['items'] if i['id'] == new['id'])['care']['tasks'][0]['id']
        cards = [dict(id=sid, status='pending'), dict(id='other', status='pending')]
        self.app.goals_helps(cards)
        self.assertEqual(cards[0]['care_goal']['text'], job['goal']['text'])
        self.assertNotIn('care_goal', cards[1])
        self.app.goal_action('goal_change', dict(op='stop', id=new['id']), True)
        fresh = [dict(id=sid, status='pending')]
        self.app.goals_helps(fresh)
        self.assertNotIn('care_goal', fresh[0])

    def test_ongoing_rechecks_and_removal(self):
        self.change('delegate', mode='ongoing')
        self.mail('studio', 'Survey included for $3200')
        job = self.claim()
        self.assertIsNotNone(job)
        care.apply(self.app, job, dict(verified=True, hours=6, rows=[]))
        self.tick(7)
        self.assertIsNotNone(self.claim())
        self.app.goal_action('goal_change', dict(op='remove', id=self.gid), True)
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT care FROM goals').fetchone()[0])

    def test_supplier_replay(self):
        self.assertIsNone(self.claim())
        self.change('delegate')
        def step(key, kind='draft', event=0):
            return dict(key=key, title='Prepare ' + key, body='Compare landscape architects and request a price for ' + key, kind=kind, event=event)
        job = self.claim()
        care.apply(self.app, job, dict(plan='Find three nearby firms', steps=[step('shortlist', 'research')]))
        self.tick()
        self.assertIsNone(self.claim())
        suppliers = ['birch', 'elm', 'ash']
        with self.store.connect() as db:
            todo = db.execute('SELECT * FROM suggestions').fetchone()
            self.assertTrue(todo['early'])
            db.execute("UPDATE suggestions SET status='prepared',body=? WHERE id=?", (', '.join(suppliers), todo['id']))
        job = self.claim()
        self.assertIn('birch', care.prompt(job))
        care.apply(self.app, job, dict(steps=[step(k) for k in suppliers], hours=72))
        self.tick()
        with self.store.connect() as db:
            for name in suppliers:
                sid = db.execute('SELECT id FROM suggestions WHERE title=?', ('Prepare ' + name,)).fetchone()[0]
                payload = dict(kind='email', to=[name + '@example.org'], account_id='p')
                db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                           "VALUES(?,?,'1',?,'sent',?,?,'fixture','fixture',?)",
                           (name, sid, json.dumps(payload), timeutil.stamp(), timeutil.stamp(), name))
        job = self.claim()
        chase = dict(step('chase-ash', 'chase'), after='ash')
        care.apply(self.app, job, dict(steps=[chase], hours=72))
        self.tick()
        self.mail('private', 'Other company information', 'w')
        self.assertIsNone(self.claim())
        self.mail('birch', 'Survey included for $3200')
        self.mail('elm', 'Survey included for $3500')
        job = self.claim()
        self.assertNotIn('Other company information', care.prompt(job))
        self.assertEqual(len(job['data']['tasks']), 4)
        def rows(job):
            return [dict(event=m['id'], quote=m['body'], text=m['sender'] + ': ' + m['body']) for m in job['data']['messages']]
        care.apply(self.app, job, dict(rows=rows(job) + [dict(event=99, quote='invented', text='invented')], hours=48, verified=True))
        shown = self.app.goals_view()['items'][0]['care']
        self.assertEqual(len(shown['rows']), 2)
        self.assertEqual(shown['state'], 'active')
        self.tick(49)
        job = self.claim()
        care.apply(self.app, job, dict(steps=[chase, dict(step('chase-elm', 'chase'), after='elm')], rows=rows(job)))
        self.tick()
        self.mail('ash', 'Survey included for $3100')
        job = self.claim()
        care.apply(self.app, job, dict(rows=rows(job), steps=[step('visits', 'decision', rows(job)[0]['event'])]))
        shown = self.app.goals_view()['items'][0]['care']
        self.assertEqual(len(shown['rows']), 3)
        self.assertEqual(len(shown['tasks']), 6)
        with self.store.connect() as db:
            self.assertFalse(db.execute("SELECT 1 FROM decisions WHERE choice IN ('send','accept')").fetchone())
            db.execute("UPDATE events SET deleted=1 WHERE source_id='elm'")
        self.assertEqual(len(self.app.goals_view()['items'][0]['care']['rows']), 2)
        self.change('done')
        self.assertNotIn('care', self.change('reopen'))

    def test_follows_every_channel_of_its_side_only(self):
        """No source to pick: a responsibility reads every mail and chat account on its side, also a legacy mailbox
        without a service (Gmail) and a chat app, never the other side; one from before with one source widens too."""
        accounts = test_goals.ACCOUNTS + [{'id': 'old', 'boundary': 'personal:home'},
                                          {'id': 'chat', 'service': 'signal', 'boundary': 'personal:signal'},
                                          {'id': 'cal', 'service': 'calendar', 'boundary': 'personal:home'}]
        self.app.config['accounts'] = self.store.accounts = accounts
        self.assertEqual(self.app.goals_view()['sides'], ['personal', 'work'])
        self.assertEqual(care.watched(dict(boundary='personal'), self.app.config), ['chat', 'old', 'p'])
        self.assertEqual(care.watched(dict(boundary='work:Larkspur'), self.app.config), ['w'])
        self.assertNotIn('source', self.change('delegate')['care'])
        for account in ('p', 'old', 'chat', 'w'):
            self.mail('quote-' + account, 'Three landscape architects proposals, via ' + account, account)
        job = self.claim()
        self.assertEqual(sorted(m['sender'][6:-12] for m in job['data']['messages']), ['chat', 'old', 'p'])
        with self.store.connect() as db:  # a responsibility from before, with its one source
            legacy = dict(json.loads(db.execute('SELECT care FROM goals').fetchone()[0]), source='p', boundary='personal')
            db.execute('UPDATE goals SET care=?', (json.dumps(legacy),))
        self.tick(7)
        self.assertEqual(len(self.claim()['data']['messages']), 3)
        self.app.config['accounts'] = [a for a in accounts if a['id'] in ('w', 'cal')]
        self.assertEqual(self.app.goals_view()['items'][0]['care']['state'], 'unavailable')
        with self.assertRaises(OwnerError):  # nothing on this side to follow
            self.app.goal_action('goal_change', dict(self.args, op='delegate', id=None), True)
