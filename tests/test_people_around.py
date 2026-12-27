"""The people around someone on their page (machine/graph/together.py, flag people_relations): who counts as seen together
and who doesn't, the shared groups, others at their organization, and the role worked out from where they work."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
import timeutil
from machine.graph import core as graph, fill, together
from machine.sources import chat_groups

NOW = dt.datetime(2026, 12, 20, 12, tzinfo=dt.timezone.utc)
ACCOUNTS = [{'id': 'work', 'service': 'gmail', 'email': 'sam@home.example', 'boundary': 'work:Home', 'scope': 'work'},
            {'id': 'phone', 'service': 'whatsapp', 'email': 'WhatsApp', 'boundary': 'personal:', 'scope': 'personal'}]
CONFIG = {'accounts': ACCOUNTS, 'owner_name': 'Sam Owner', 'people_relations': True}
OWNER = 'sam@home.example'
ANN, BO, CY, DEE = (f'{n}@client.example' for n in ('ann', 'bo', 'cy', 'dee'))
GROUP = '120000000000000001@g.us'


class PeopleAround(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        timeutil.pin(NOW)
        self.addCleanup(timeutil.pin, None)
        self.config = {**CONFIG, 'database': str(Path(temp.name) / 'events.sqlite')}
        self.store = machine_main.Store(Path(self.config['database']), protect=True)
        self.store.accounts, self.store.config = ACCOUNTS, self.config
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.fleet = self.store, self.config, None
        self.n, self.events = 0, []

    def mail(self, days, sender, to, cc=(), thread='t', minute=0, **more):
        self.n += 1
        at = NOW - dt.timedelta(days=days) + dt.timedelta(minutes=minute)
        self.events.append({'account_id': 'work', 'source_id': f'm{self.n}', 'kind': 'gmail.message', 'occurred_at': at.isoformat(), 'title': 'Plan',
                            'body': 'Hello', 'deleted': False,
                            'metadata': {'from': f'{sender.split("@")[0].title()} <{sender}>', 'to': ', '.join(to), 'cc': ', '.join(cc), 'thread_id': thread,
                                         'message-id': f'<{self.n}@x>', 'labels': ['SENT'] if sender == OWNER else ['INBOX'], **more}})

    def meeting(self, days, people, series=None):
        self.n += 1
        self.events.append({'account_id': 'work', 'source_id': f'c{self.n}', 'kind': 'calendar.event', 'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(),
                            'title': 'Meeting', 'body': '', 'deleted': False,
                            'metadata': {'attendees': [{'email': OWNER, 'self': True}, *({'email': p} for p in people)], **({'recurring_event_id': series} if series else {})}})

    def chat(self, days, sender, name):
        self.n += 1
        self.events.append({'account_id': 'phone', 'source_id': f'w{self.n}', 'kind': 'whatsapp.message', 'occurred_at': (NOW - dt.timedelta(days=days)).isoformat(),
                            'title': 'Parents 3B', 'body': 'Hi', 'deleted': False,
                            'metadata': {'chat_id': GROUP, 'chat_name': 'Parents 3B', 'sender_id': sender + '@s.whatsapp.net', 'from': name, 'from_me': False}})

    def build(self):
        for account in ACCOUNTS:
            self.store.commit_page(account['id'], {}, [e for e in self.events if e['account_id'] == account['id']])
        self.events = []
        with self.store.connect() as db:
            graph.build(db, self.config, timeutil.stamp())
        while not fill.some(self.store.connect, self.config, timeutil.stamp(), 5):
            pass

    def page(self, who):
        return self.app.graph_read({'node_id': who if ':' in who else 'email:' + who, 'lines': False})

    def seen(self, who):
        return [(p['name'], p['days']) for p in self.page(who)['near'].get('together', ())]

    def exchange(self, days, one, other, thread, **more):
        """one asks, other answers all, both with the owner on it."""
        self.mail(days, one, [OWNER, other], thread=thread, **more)
        self.mail(days, other, [OWNER, one], thread=thread, minute=5, **more)

    def test_answers_and_small_meetings_count_by_day(self):
        self.exchange(30, ANN, BO, 'a')
        self.exchange(30, ANN, BO, 'b')  # the same day: once
        self.exchange(10, BO, ANN, 'c')
        self.meeting(5, [ANN, BO])
        self.build()
        found = self.page(ANN)['near']['together']
        self.assertEqual([(p['id'], p['days'], p['last']) for p in found], [('email:' + BO, 3, '2026-12-15')])
        self.assertEqual(found[0]['both_at'], self.page(ANN)['org_name'])
        self.assertEqual(self.seen(BO), [('Ann', 3)])

    def test_a_new_message_counts_at_once_with_nothing_added_up_again(self):
        self.exchange(30, ANN, BO, 'a')
        self.exchange(20, ANN, BO, 'b')
        self.build()
        self.assertEqual(self.seen(ANN), [])  # two days: too little to say
        self.exchange(1, ANN, BO, 'c')
        self.build()
        self.assertEqual(self.seen(ANN), [('Bo', 3)])

    def test_being_on_the_same_mail_is_nothing(self):
        for n in range(8):  # an assistant's address always copied with theirs: neither ever answers the other
            self.mail(5 * n, ANN, [OWNER], cc=[BO], thread=f'copied{n}')
            self.mail(5 * n, OWNER, [ANN, BO], thread=f'copied{n}', minute=5)
            self.mail(5 * n, ANN, [OWNER, BO], thread=f'copied{n}', minute=10)
            self.mail(5 * n + 1, CY, [OWNER, DEE], thread=f'between{n}')
            self.mail(5 * n + 1, OWNER, [CY, DEE], thread=f'between{n}', minute=5)
            self.mail(5 * n + 1, DEE, [OWNER, CY], thread=f'between{n}', minute=10)  # answers the owner
        self.build()
        self.assertEqual([self.seen(p) for p in (ANN, BO, CY, DEE)], [[], [], [], []])

    def test_large_threads_meetings_and_lists_are_nothing(self):
        crowd = [f'p{n}@other{n}.example' for n in range(12)]
        for n in range(6):
            self.mail(4 * n, ANN, [OWNER, BO, *crowd], thread=f'large{n}')
            self.mail(4 * n, BO, [OWNER, ANN, *crowd], thread=f'large{n}', minute=5)
            self.mail(4 * n, ANN, [OWNER, BO, *crowd[:6]], thread=f'middle{n}')
            self.mail(4 * n, BO, [OWNER, ANN, *crowd[:6]], thread=f'middle{n}', minute=5)
            self.meeting(4 * n + 1, [ANN, BO, *crowd[:4]])
        self.build()
        self.assertEqual(self.seen(ANN), [])

    def test_a_series_counts_once_a_week(self):
        for n in range(5):  # Monday to Friday of one week
            self.meeting(6 - n, [ANN, BO], series='daily')
        self.build()
        self.assertEqual(self.seen(ANN), [])
        self.meeting(9, [ANN, BO], series='daily')
        self.meeting(16, [ANN, BO], series='daily')
        self.build()
        self.assertEqual([p['days'] for p in self.page(ANN)['near']['together']], [3])

    def test_a_group_shows_by_its_name_and_is_never_seen_together_by_itself(self):
        for n in range(6):
            self.chat(n, '32470000001', 'Pat')
            self.chat(n, '32470000002', 'Quin')
        self.build()
        with self.store.connect() as db:
            chat_groups.save(db, 'phone', GROUP, timeutil.stamp(), members=[{'name': 'Pat', 'identifier': 'wa:32470000001'}, {'name': 'Quin', 'identifier': 'wa:32470000002'}])
        near = self.page('wa:32470000001')['near']
        self.assertEqual([g['name'] for g in near['groups']], ['Parents 3B'])
        self.assertEqual([p['name'] for p in near['groups'][0]['people']], ['Quin'])
        self.assertNotIn('together', near)
        with self.store.connect() as db:
            chat_groups.save(db, 'phone', GROUP, timeutil.stamp(), members=[{'name': f'P{n}', 'identifier': f'wa:3247000000{n}'} for n in range(40)])
        self.assertEqual(self.page('wa:32470000001')['near'], {})  # a large group says nothing about two of its members

    def test_the_check_says_what_the_pages_would_say_and_writes_nothing(self):
        for n in (30, 20, 10):
            self.exchange(n, ANN, BO, f't{n}')
        self.build()
        with self.store.connect() as db:
            org = db.execute("SELECT name FROM graph_nodes WHERE id='org:client.example'").fetchone()['name']
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.role','customer') WHERE id='org:client.example'")
            db.execute("UPDATE graph_nodes SET strength=2,info=json_set(info,'$.role',?,'$.role_by','review','$.profile',json('{\"title\":\"CEO\"}')) WHERE id=?", ('CEO of ' + org, 'email:' + ANN))
            before = list(db.iterdump())
        self.app.config = {**self.config, 'people_relations': None}  # also while it is off
        found = self.app.action('graph_people_check', {})
        self.assertEqual(found['roles'], [{'name': 'Ann', 'role': 'CEO of ' + org, 'title': 'CEO', 'org': org, 'shows': f'At {org} (customer)'}])
        self.assertEqual([({p['a'], p['b']}, p['days']) for p in found['pairs']], [({'Ann', 'Bo'}, 3)])
        with self.store.connect() as db:
            self.assertEqual(list(db.iterdump()), before)

    def test_off_by_default_and_never_in_what_a_model_reads(self):
        self.exchange(3, ANN, BO, 'a')
        self.build()
        self.assertNotIn('near', self.app.graph_read({'node_id': 'email:' + ANN}))
        self.app.config = {**self.config, 'people_relations': None}
        self.assertNotIn('near', self.page(ANN))
        self.assertNotIn('role_worked', self.page(ANN))

    def test_the_role_worked_out_from_where_they_work(self):
        self.exchange(3, ANN, 'kim@home.example', 'a')
        self.build()
        self.assertEqual(self.page('kim@home.example')['role_worked'], {'colleague': True})
        self.assertIsNone(self.page(ANN)['role_worked'])  # nobody said what the organization is
        with self.store.connect() as db:
            org = db.execute("SELECT id,name FROM graph_nodes WHERE kind='org'").fetchone()
            graph.set_role(db, org['id'], 'customer', 'owner', timeutil.stamp())
        self.assertEqual(self.page(ANN)['role_worked'], {'org': org['name'], 'role': 'customer'})
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM person_roles WHERE identifier=?", ('email:' + ANN,)).fetchone())  # never saved
            graph.set_role(db, 'email:' + ANN, 'investor', 'review', timeutil.stamp())
        self.assertIsNone(self.page(ANN)['role_worked'])  # what a message said stays

    def test_a_role_that_is_only_their_job(self):
        is_job = together.is_job
        self.assertTrue(is_job('CTO of Acme', 'Acme', 'CTO'))
        self.assertTrue(is_job("Acme's head of sales", 'Acme', 'Head of Sales, EMEA'))
        self.assertFalse(is_job('customer at Acme', 'Acme', 'CTO'))
        self.assertFalse(is_job('CTO of Acme', 'Acme', None))  # no source says it
        self.assertFalse(is_job('CTO of Globex', 'Acme', 'CTO'))
        self.assertFalse(is_job("father of Acme's CTO", 'Acme', 'CTO'))

    def test_one_tap_only_for_someone_close_in_personal_life_whom_nobody_named(self):
        view = {'role': None, 'side': 'personal', 'org': None, 'colleague': False, 'seen_only': False, 'strength': 2}
        self.assertTrue(together.one_tap(view))
        for more in ({'role': 'friend'}, {'side': 'work'}, {'side': None}, {'org': 'org:a.example'}, {'strength': 0.4}, {'seen_only': True}):
            self.assertFalse(together.one_tap({**view, **more}), more)


if __name__ == '__main__':
    unittest.main()
