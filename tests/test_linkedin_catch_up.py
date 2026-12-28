"""LinkedIn's Catch Up, once a day (machine/people/linkedin_catch_up.py) and what it is worth (machine/app/linkedin_catch_up.py): one page
of each kind in the connections' own pace and stops, each item on the one person it fits, a job change a to-do only for
someone the owner is in touch with, and a birthday through the Birthdays routine. Made-up people, no live calls."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
from machine.graph import core as graph
from machine.people import crm, job_news, linkedin_check, linkedin_catch_up as catch_up, linkedin_connections as lc, person_birthday
from machine.routines import core as routines
from machine.routines import templates as routine_templates
from machine.sources.reading import SourceError
from pinned import pinned
import timeutil

LINKEDIN = {'id': 'li', 'service': 'linkedin', 'transport': 'linkedin-inbox', 'boundary': 'work:one.example'}
ACCOUNTS = [LINKEDIN, {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal'}]
NOW = dt.datetime(2026, 11, 9, 10, tzinfo=dt.timezone.utc)  # 11:00 in Brussels


def at(days=0, minutes=0):
    return (NOW + dt.timedelta(days=days, minutes=minutes)).isoformat()


class Reader:
    def __init__(self, **pages):
        self.pages, self.asked, self.fail = pages, [], None

    def __call__(self, kind):
        self.asked.append(kind)
        if self.fail:
            raise SourceError(self.fail)
        found = self.pages.get(kind, [])
        return found if isinstance(found, dict) else {'items': found}


class Base(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        timeutil.set_timezone('Europe/Brussels')
        self.store = machine_main.Store(Path(temp.name) / 'a.sqlite')
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': [dict(a) for a in ACCOUNTS], 'timezone': 'Europe/Brussels', 'linkedin_catch_up': True, 'detail_sources': True}
        self.store.accounts = self.app.config['accounts']
        self.app.birthdays_facebook_inline = True
        self.sent = []
        for name, value in (('preparation_gateway', lambda s, request: self.sent.append(request) or {}), ('account_live', lambda s, account: True),
                            ('background_pause', lambda s, **k: None), ('background_spaced', lambda s: True), ('background_started', lambda s: None)):
            p = patch.object(machine_main.App, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.clock(at())
        with self.store.connect() as db:
            graph.ensure(db)
            crm.ensure(db)
            db.execute("INSERT INTO milestones(name,at) VALUES('first_import:li',?)", (at(-90),))
            db.execute("INSERT INTO checkpoints(account_id,state,last_success) VALUES('li','{}',?)", (at(),))
        while (state := catch_up.pace.enrichment.detail_sources_step(self.store.connect, self.app.config, at())) not in (None, 'on', False, 0):
            pass
        self.n = 0
        self.person('wa:15550001', 'Ada Quill', slug='ada-quill', company='Globex')
        self.person('wa:15550002', 'Bo Tamsin', company='Initech')

    def clock(self, moment):
        if getattr(self, '_clock', None):
            self._clock.__exit__(None, None, None)
        else:
            self.addCleanup(lambda: self._clock.__exit__(None, None, None))
        self._clock = pinned(dt.datetime.fromisoformat(moment))
        self._clock.__enter__()

    def person(self, node, name, slug=None, company=None, strength=2, wrote=True):
        info = {'identifiers': [node], 'wrote': wrote, 'profile': {**({'linkedin_url': f'https://www.linkedin.com/in/{slug}/'} if slug else {}), **({'company': company} if company else {})}}
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,?,1,?)", (node, name, strength, json.dumps(info)))
            lc.enrichment.offer_facts(db, [([node], {'company': company}, lc.enrichment.STATED)], 'linkedin', at(-200))

    def chat(self, node, days, mine):
        self.n += 1
        with self.store.connect() as db:
            event = db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) VALUES(?,?,?,?,?,?,?,?,?)',
                               ('wa', f's{self.n}', 'whatsapp.message', at(-days), '', 'Hi', json.dumps({'chat_jid': node[3:] + '@s.whatsapp.net', 'from_me': mine}), 'h', at(-days))).lastrowid
            db.execute('INSERT INTO graph_events(node_id,event_id,at,direct) VALUES(?,?,?,1)', (node, event, at(-days)))
        return event

    def in_touch(self, node='wa:15550001', last=20):
        for days in (last + 60, last + 30, last):
            self.chat(node, days, True)
            self.chat(node, days, False)

    def read(self, reader, moment=None):
        return catch_up.step(self.store.connect, self.app.config, LINKEDIN, reader, moment or at())

    def day(self, reader, days=0):
        """A whole round, the way the worker goes through it."""
        for turn in range(2):
            self.clock(at(days, 30 * turn))
            with patch.object(catch_up, 'reader', lambda config, account: reader):
                found = self.app.linkedin_catch_up(LINKEDIN)
        return found

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT id,dedupe_key,title,body,event_ids,status FROM suggestions ORDER BY created_at')]

    def headline(self, days, title='Head of Design', company='Hooli', node='wa:15550001'):
        """The connections' own read brings where they went (linkedin_connections.apply)."""
        with self.store.connect() as db:
            job_news.moved(db, node, {'title': title, 'company': company}, at(days), 'connections', now=at(days))

    def lines(self, node='wa:15550001'):
        with self.store.connect() as db:
            return [c for c in crm.changes(db, graph.resolve(db, node)) if c['field'] == 'job']


MOVED = {'name': 'Ada Quill', 'slug': 'ada-quill', 'member': ''}


class Reading(Base):
    def test_each_page_once_a_day_in_the_connections_own_pace(self):
        reader = Reader()
        self.assertEqual(self.read(reader)['kind'], 'job')
        self.assertEqual(self.read(reader, at(minutes=5)), {'wait': 'pause'})
        for minutes, wait in ((30, None), (60, 'read'), (90, 'read'), (300, 'read')):
            self.assertEqual(self.read(reader, at(minutes=minutes)).get('wait'), wait, minutes)
        self.assertEqual(reader.asked, ['job', 'birthday'])  # and never the anniversaries
        with self.store.connect() as db:
            self.assertEqual(lc.get_state(db, 'li')['steps'], 2)  # counted with the connections' pages
        self.assertEqual(self.read(reader, at(0.5)), {'wait': 'read'})
        self.assertEqual(self.read(reader, at(1, -240)), {'wait': 'hours'})  # 7:00 the next day
        self.assertEqual(self.read(reader, at(1))['kind'], 'job')

    def test_it_also_reads_in_the_days_the_connections_rest_and_leaves_their_pass_alone(self):
        rested = {'pass_at': at(-1), 'done_at': at(-1), 'start': 0}
        with self.store.connect() as db:
            lc.put_state(db, 'li', dict(rested))
        self.assertEqual(self.read(Reader())['kind'], 'job')
        with self.store.connect() as db:
            state = lc.get_state(db, 'li')
        self.assertEqual({k: state[k] for k in rested}, rested)
        self.assertEqual(lc.wait(state, LINKEDIN, NOW + dt.timedelta(minutes=30)), 'rest')

    def refused(self, code, moment):
        reader = Reader()
        reader.fail = code
        self.assertEqual(self.read(reader, moment), {'error': code})
        self.assertEqual(reader.asked, ['job'])

    def card(self):
        with self.store.connect() as db:
            (view,) = self.store.connector_views(db, [LINKEDIN])
        return view.get('catch_up_off')

    def test_a_refusal_stops_both_for_a_day(self):
        self.refused('linkedin_query_failed:HTTP_429', at())
        self.assertEqual(self.read(Reader(), at(minutes=60)), {'wait': 'stopped'})  # never a second try that day
        self.assertEqual(lc.step(self.store.connect, {}, LINKEDIN, lambda *a: self.fail('read'), at(minutes=60)), {'wait': 'stopped'})
        self.assertIsNone(self.card())
        self.assertEqual(self.read(Reader(), at(1, 5))['kind'], 'job')

    def test_three_refusals_in_a_row_turn_it_off_until_the_owner_turns_it_on(self):
        self.store.config = self.app.config
        self.refused('linkedin_query_failed:HTTP_429', at())
        self.refused('linkedin_query_failed:HTTP_403', at(1, 5))
        self.read(Reader(), at(2, 10))  # one that works starts the count again
        for day in (3, 4):
            self.refused('linkedin_query_failed:HTTP_429', at(day, day * 5))
        self.assertIsNone(self.card())
        with self.assertLogs('personal-assistant', 'ERROR'):
            self.refused('linkedin_query_failed:HTTP_429', at(5, 25))
        self.assertIn('LinkedIn refused three times', self.card())
        self.assertEqual(self.read(Reader(), at(20)), {'wait': 'off'})
        with self.store.connect() as db:
            self.assertEqual(lc.wait(lc.get_state(db, 'li'), LINKEDIN, NOW + dt.timedelta(days=20)), None)  # the connections go on
        self.app.action('linkedin_catch_up_on', {'account': 'li'}, owner_dashboard=True)
        self.assertIsNone(self.card())
        self.assertEqual(self.read(Reader(), at(20))['kind'], 'job')

    def test_turned_back_on_the_same_day_it_still_waits(self):
        self.refused('linkedin_security_check', at())
        self.app.action('linkedin_catch_up_on', {'account': 'li'}, owner_dashboard=True)
        self.assertEqual(self.read(Reader(), at(minutes=60)), {'wait': 'stopped'})

    def test_a_sign_in_page_or_a_check_waits_for_the_owners_own_sign_in(self):
        self.store.config = self.app.config
        for code in ('linkedin_signed_out', 'linkedin_security_check'):
            with self.subTest(code):
                with self.store.connect() as db:
                    lc.put_state(db, 'li', {})
                self.refused(code, at())
                self.assertIn('Sign in', self.card())
                self.assertEqual(self.read(Reader(), at(3)), {'wait': 'off'})
                self.sync('linkedin_signed_out')  # the messages meet it too, and the owner hears that
                self.assertEqual(self.read(Reader(), at(4)), {'wait': 'off'})
                self.sync(None)
                self.assertEqual(self.read(Reader(), at(4, 60))['kind'], 'job')
                self.assertIsNone(self.card())

    def test_a_check_a_sequence_met_stops_it_until_the_owner_finished_and_the_sync_read(self):
        self.store.config = self.app.config
        with self.store.connect() as db:
            linkedin_check.met(db, 'li', at())
        reader = Reader()
        self.assertEqual(self.read(reader, at(minutes=5)), {'wait': 'off'})
        self.assertIn('Sign in', self.card())
        with self.store.connect() as db:
            linkedin_check.finished(db, 'li', at(1))  # Resume on the to-do
        self.assertEqual((self.read(reader, at(1, 5)), reader.asked), ({'wait': 'off'}, []))
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET last_success=? WHERE account_id='li'", (at(1, 10),))
        self.assertEqual(self.read(reader, at(1, 20))['kind'], 'job')
        self.assertIsNone(self.card())

    def test_a_check_it_met_holds_the_sequences_too(self):
        self.refused('linkedin_security_check', at())
        with self.store.connect() as db:
            self.assertEqual(linkedin_check.state(db, 'li'), 'asked')

    def sync(self, error):
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET error=? WHERE account_id='li'", (error,))

    def test_a_page_in_another_form_stops_only_catch_up_for_a_week_and_is_noticed(self):
        with self.assertLogs('personal-assistant', 'ERROR') as said:
            self.assertEqual(self.read(Reader(job={'odd': 'no-list'})), {'error': 'linkedin_catch_up_odd'})
        self.assertIn('linkedin catch up unreadable kind=job why=no-list', '\n'.join(said.output))
        self.assertEqual(self.read(Reader(), at(6)), {'wait': 'read'})
        with self.store.connect() as db:
            self.assertIsNone(lc.wait(lc.get_state(db, 'li'), LINKEDIN, NOW + dt.timedelta(minutes=30)))
        self.assertEqual(self.read(Reader(), at(8))['kind'], 'job')

    def test_the_log_has_numbers_only(self):
        with self.assertLogs('personal-assistant', 'INFO') as said:
            self.read(Reader(job={'items': [MOVED], 'shape': {'cards': 1, 'member': 0}, 'badge': {'my_network': 3}}))
        self.assertIn('linkedin catch up page kind=job cards=1 member=0 my_network=3', said.output[0])
        self.assertNotIn('uill', ' '.join(said.output))

    def test_two_weeks_without_anyone_after_there_were_some_is_noticed_once(self):
        self.read(Reader(job=[MOVED]))
        with self.assertNoLogs('personal-assistant', 'ERROR'):
            self.read(Reader(), at(10))
        with self.assertLogs('personal-assistant', 'ERROR') as said:
            self.read(Reader(), at(15))
        self.assertIn('linkedin catch up empty', '\n'.join(said.output))
        with self.assertNoLogs('personal-assistant', 'ERROR'):
            self.read(Reader(), at(16))

    def test_nothing_is_read_before_the_first_import_or_while_its_own_sync_fails(self):
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET error='linkedin_signed_out' WHERE account_id='li'")
        self.assertEqual(self.read(Reader()), {'wait': 'live_error'})  # the owner hears that one: machine/app/source_stopped.py
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET error=NULL,last_success=NULL WHERE account_id='li'")
            db.execute("DELETE FROM milestones WHERE name='first_import:li'")
        self.assertEqual(self.read(Reader()), {'wait': 'first_import'})

    def test_disconnected_while_it_read_keeps_nothing(self):
        found = catch_up.step(self.store.connect, {}, LINKEDIN, Reader(job=[MOVED]), at(), connected=lambda: False)
        self.assertEqual(found, {'wait': 'disconnected'})
        self.assertEqual(self.lines(), [])
        with self.store.connect() as db:
            self.assertEqual(lc.get_state(db, 'li'), {})

    def test_without_the_flag_nothing_is_read(self):
        del self.app.config['linkedin_catch_up']
        reader = Reader()
        self.assertIsNone(self.day(reader))
        self.assertEqual(reader.asked, [])


class Whom(Base):
    def who(self, **item):
        with self.store.connect() as db:
            return catch_up.whom(lc.index(db), {'kind': 'job', **item})

    def test_a_job_change_needs_their_profile(self):
        self.assertEqual(self.who(name='A. Quill', slug='ada-quill'), 'wa:15550001')
        self.assertIsNone(self.who(name='Bo Tamsin', slug='bo-t'))  # a name alone
        self.assertIsNone(self.who(name='Ada Quill', slug='another-ada'))  # she has another profile
        self.assertEqual(self.who(kind='birthday', name='Bo Tamsin'), 'wa:15550002')
        self.person('wa:15550003', 'Cy Marlowe', slug='ACoAAmadeupmember0000001')
        self.assertEqual(self.who(name='Cy Marlowe', slug='cy-m', member='ACoAAmadeupmember0000001'), 'wa:15550003')

    def test_nobody_new_is_made(self):
        self.day(Reader(job=[{'name': 'Eli Stranger', 'slug': 'eli-s', }], birthday=[{'name': 'Eli Stranger', 'days_ago': 0}]))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM graph_nodes').fetchone()[0], 2)
            self.assertFalse(db.execute("SELECT 1 FROM person_facts WHERE source='linkedin_catch_up'").fetchone())


class JobChanges(Base):
    def told(self, headline=True, **kw):
        """A first round, the change on the page the next day, and their headline two days later."""
        self.day(Reader())
        self.day(Reader(job=[MOVED]), 1)
        self.assertEqual(self.todos(), [])  # where to isn't known yet
        if headline:
            self.headline(3, **kw)
        self.day(Reader(job=[MOVED]), 4)
        return self.todos()

    def test_someone_the_owner_is_in_touch_with_gets_one_to_do_with_a_draft(self):
        self.in_touch()
        (todo,) = self.told()
        self.day(Reader(job=[MOVED]), 5)
        self.assertEqual(len(self.todos()), 1)
        self.assertEqual(todo['title'], 'Congratulate Ada Quill on the new job')
        self.assertEqual(todo['body'], 'Ada Quill is now Head of Design at Hooli, was at Globex. LinkedIn says so.')
        (line,) = self.lines()
        self.assertEqual((line['at'][:10], line['new']['company']), (at(1)[:10], 'Hooli'))
        self.assertEqual(todo['status'], 'accepted')  # its draft is being written, on the chat they use
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT account_id FROM events WHERE id=?', (json.loads(todo['event_ids'])[0],)).fetchone()[0], 'wa')

    def test_their_headline_may_come_first(self):
        self.in_touch()
        self.day(Reader())
        self.headline(1)
        self.day(Reader(), 1)
        self.assertEqual(self.todos(), [])
        self.day(Reader(job=[MOVED]), 2)
        self.assertEqual((len(self.todos()), len(self.lines())), (1, 1))

    def test_what_the_first_round_shows_is_no_news(self):
        self.in_touch()
        for days in range(5):
            self.day(Reader(job=[MOVED]), days)
        self.assertEqual((self.todos(), self.lines()), ([], []))

    def test_a_change_is_told_once_however_long_it_stays_on_the_page(self):
        self.day(Reader())
        for days in (1, 25, 50, 75, 100):
            self.day(Reader(job=[MOVED]), days)
        self.assertEqual(len(self.lines()), 1)

    def test_deleted_permanently_nothing_of_it_stays(self):
        self.day(Reader())
        page = Reader(job=[MOVED], birthday=[{'name': 'Ada Quill', 'slug': 'ada-quill', 'days_ago': 0}])
        self.day(page, 1)
        with self.store.connect() as db:
            self.assertTrue(db.execute("SELECT 1 FROM detail_sources WHERE source='linkedin_catch_up'").fetchone())
            self.assertTrue(db.execute('SELECT 1 FROM record_changes').fetchone())
            graph.delete_person(db, 'wa:15550001', self.app.config, at(1))
        self.day(page, 2)  # still on LinkedIn's page
        with self.store.connect() as db:
            for table in ('detail_sources', 'person_facts', 'record_changes', 'graph_nodes'):
                rows = json.dumps([tuple(r) for r in db.execute(f'SELECT * FROM {table}')])  # noqa: S608 - fixed names
                self.assertFalse(any(word in rows for word in ('15550001', 'Ada', 'Globex', '--11-10')), table)
            kept = json.dumps([tuple(r) for r in db.execute('SELECT * FROM enrich_prefs')])
        self.assertFalse(any(word in kept for word in ('15550001', 'Ada', 'Globex', 'ada-quill')))

    def test_a_change_only_a_headline_shows_makes_no_to_do(self):
        self.in_touch()
        self.headline(-1)
        with self.store.connect() as db:
            (seen,) = job_news.recent(db, at(-2))
            self.assertEqual(job_news.recent(db, at(0)), [])
        self.assertEqual((seen['node_id'], seen['old'], seen['new']['company'], seen['routes']), ('wa:15550001', {'company': 'Globex'}, 'Hooli', {'connections'}))
        self.assertIsNone(self.app.linkedin_job_todo_step())
        self.assertEqual(self.todos(), [])

    def test_never_for_someone_they_are_not_in_touch_with(self):
        self.assertEqual(self.told(), [])

    def test_never_when_only_one_of_them_ever_wrote(self):
        self.chat('wa:15550001', 20, True)
        self.assertEqual(self.told(), [])

    def test_never_after_more_than_a_year_of_silence(self):
        self.in_touch(last=400)
        self.assertEqual(self.told(), [])

    def test_never_when_they_talked_since(self):
        self.in_touch()
        self.chat('wa:15550001', -1.5, True)
        self.assertEqual(self.told(), [])

    def test_never_for_a_new_title_or_the_same_company_put_differently(self):
        self.in_touch()
        self.assertEqual(self.told(company='Globex Inc'), [])

    def test_never_without_knowing_where_they_went(self):
        self.in_touch()
        self.assertEqual(self.told(headline=False), [])

    def test_never_for_old_news(self):
        self.in_touch(last=60)
        self.day(Reader())
        self.day(Reader(job=[MOVED]), 1)
        self.headline(8.5)  # where to: more than a week later
        self.day(Reader(job=[MOVED]), 9)
        self.assertEqual(self.todos(), [])

    def test_never_beside_a_to_do_that_names_them_already(self):  # LinkedIn's mail about the same change, for one
        self.in_touch()
        event = self.chat('wa:15550002', 1, False)
        self.store.suggest('review:1', 'Congratulate Ada Quill', 'Ada Quill started at Hooli.', [event])
        self.day(Reader())
        self.day(Reader(job=[MOVED]), 1)
        self.headline(1.1)
        self.day(Reader(), 2)
        self.assertEqual([t['dedupe_key'] for t in self.todos()], ['review:1'])

    def test_at_most_one_a_day_and_two_a_week(self):
        items, nodes = [], [f'wa:1555010{n}' for n in range(4)]
        for n, node in enumerate(nodes):
            self.person(node, f'Cy Marlowe{"abcd"[n]}', slug=f'cy-{n}', company='Globex', strength=3)
            self.in_touch(node)
            items.append({'name': 'x', 'slug': f'cy-{n}'})
        self.day(Reader())
        self.day(Reader(job=items), 1)
        for node in nodes:
            self.headline(1.1, node=node)
        for days, made in ((2, 1), (3, 2), (4, 2), (5, 2), (10, 2)):
            self.day(Reader(job=items), days)
            self.assertEqual(len(self.todos()), made, days)


class Birthdays(Base):
    def routine(self):
        with self.store.connect() as db:
            routines.ensure(db)
            return routines.create(db, routine_templates.TEMPLATES['birthdays']['words'], routine_templates.rule('birthdays'), dt.date(2026, 11, 9), routine_templates.AT, NOW.astimezone(timeutil.local_tz()),
                                                     at(), name='Birthdays', origin='template:birthdays')

    def born(self, node='wa:15550001'):
        with self.store.connect() as db:
            return (person_birthday.get(db, node) or {}).get('value')

    def test_today_and_never_over_the_owners_word(self):
        with self.store.connect() as db:
            person_birthday.set_birthday(db, 'wa:15550002', {'month': 3, 'day': 4}, at())
        self.day(Reader(birthday=[{'name': 'Ada Quill', 'slug': 'ada-quill', 'days_ago': 0}, {'name': 'Bo Tamsin', 'days_ago': 1}]))
        self.assertEqual((self.born(), self.born('wa:15550002')), ('--11-09', '--03-04'))

    def test_yesterday(self):
        self.day(Reader(birthday=[{'name': 'Bo Tamsin', 'days_ago': 1}]))
        self.assertEqual(self.born('wa:15550002'), '--11-08')

    def test_without_a_day_nothing_is_kept(self):
        self.day(Reader(birthday=[{'name': 'Ada Quill', 'slug': 'ada-quill'}, {'name': 'Bo Tamsin', 'days_ago': True}]))
        self.assertEqual((self.born(), self.born('wa:15550002')), (None, None))

    def test_todays_goes_through_the_birthdays_routine_once(self):
        self.in_touch()
        reader = Reader(birthday=[{'name': 'Ada Quill', 'slug': 'ada-quill', 'days_ago': 0}])
        self.day(reader)
        self.assertEqual(self.todos(), [])  # no routine: kept, and that's all
        self.routine()
        with self.store.connect() as db:
            lc.put_state(db, 'li', {})
        self.day(reader)
        (todo,) = self.todos()
        self.assertEqual(todo['dedupe_key'], 'birthday:wa:15550001:2026-11-09')  # the routine's own: its run makes no second
        with self.store.connect() as db:
            person = {'id': 'wa:15550001', 'name': 'Ada Quill'}
        self.assertEqual(self.app.template('birthdays').birthdays_todo(person, dt.date(2026, 11, 9)), todo['id'])
        self.assertEqual(len(self.todos()), 1)


if __name__ == '__main__':
    unittest.main()
