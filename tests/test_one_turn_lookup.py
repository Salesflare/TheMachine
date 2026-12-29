"""A one-turn reply that looks something up first (machine/app/one_turn_lookup.py): fixed reads inside the to-do's own
side, a second turn with what they found, and the full run when that isn't enough. Offline."""
import datetime as dt
import json
import re
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.knowledge import core as knowledge
import machine.main as machine_main
from machine.app import one_turn_lookup
from machine.prompts import one_turn as prompts
from timeutil import now

ACCOUNTS = [{'id': 'work-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@larkspur.example', 'boundary': 'work:Larkspur'},
            {'id': 'work-cal', 'service': 'calendar', 'transport': 'gog', 'email': 'robin@larkspur.example', 'boundary': 'work:Larkspur'},
            {'id': 'home-mail', 'service': 'gmail', 'transport': 'gog', 'email': 'robin@home.example', 'boundary': 'personal'},
            {'id': 'home-cal', 'service': 'calendar', 'transport': 'gog', 'email': 'robin@home.example', 'boundary': 'personal'}]


def mail(source_id, thread, body, account='work-mail', at='2026-11-20T09:15:00+00:00', title='Your order'):
    return {'account_id': account, 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': at, 'title': title, 'body': body, 'deleted': False,
            'metadata': {'from': 'Tobias Brandt <tobias@fjordline.example>', 'to': 'Robin Hale <robin@larkspur.example>', 'thread_id': thread,
                         'message-id': f'<{source_id}@mail.example>'}}


def meeting(source_id, account, start, end, title, **meta):
    return {'account_id': account, 'source_id': source_id, 'kind': 'calendar.event', 'occurred_at': start, 'title': title, 'body': '', 'deleted': False,
            'metadata': {'end_at': end, 'status': 'confirmed', **meta}}


def known(days=60):
    """A calendar's checkpoint: read in full from yesterday until `days` ahead."""
    at = dt.datetime.fromisoformat(now())
    return {'mode': 'incremental', 'read_from': (at - dt.timedelta(days=1)).isoformat(), 'read_until': (at + dt.timedelta(days=days)).isoformat()}


def coming(days):
    return (dt.datetime.fromisoformat(now()) + dt.timedelta(days=days)).date().isoformat()


def draft(text='Hi Tobias,\n\nIt is DL-88213.\n\nBest,\nRobin', **details):
    return f'DRAFT\n{text}\nEND\n' + json.dumps({'reply_to': 1, 'body': 'Gives the order number.', **details})


def look(**what):
    return 'LOOK UP: ' + json.dumps(what)


class Lookups(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': ACCOUNTS, 'prepare_ahead': False, 'database': str(Path(self.temp.name) / 'e.sqlite'), 'owner_name': 'Robin Hale',
                           'openclaw_workspace': self.temp.name, 'one_turn_replies': True, 'one_turn_lookups': True}
        self.store.accounts, self.store.config = ACCOUNTS, self.app.config
        self.asked, self.replies = [], []
        self.app.one_turn_model = self.model
        self.store.commit_page('work-mail', {}, [mail('m1', 'th-41', 'Which order number do you have?')])
        self.sid = self.app.action('suggest', {'dedupe_key': 'order', 'title': 'Send Tobias the order number', 'body': 'He asks for it.', 'event_ids': [1]})['id']

    def model(self, text):
        self.asked.append(text)
        reply = self.replies[len(self.asked) - 1]
        return reply() if callable(reply) else reply

    def do(self, *replies):
        """The starts that went to the Gateway for this press."""
        self.replies = replies
        self.store.decide(self.sid, 'accept', '', 'click-1', 'dashboard')
        sent = []
        self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        return [r for r in sent if r.get('message')]

    def saved(self):
        with self.store.connect() as db:
            return db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0] or ''

    def job(self):
        with self.store.connect() as db:
            return db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0]

    def test_it_looks_up_then_answers_in_a_second_turn(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur.')])
        self.assertEqual(self.do(look(messages=['order confirmation']), draft()), [])
        self.assertEqual(len(self.asked), 2)
        self.assertTrue(self.asked[1].startswith(self.asked[0]))  # the provider's cache holds the first part
        self.assertIn('DL-88213', self.asked[1][len(self.asked[0]):])
        self.assertIn('It is DL-88213.', self.saved())

    def test_words_that_are_never_together_still_find_the_nearest_message(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur.')])
        self.do(look(messages=['DL-88213 delivery desks']), 'MORE: x')
        self.assertIn('Order confirmation DL-88213', self.asked[1])

    def test_a_search_stays_on_the_to_dos_own_side(self):
        self.store.commit_page('home-mail', {}, [mail('h1', 'th-9', 'Order confirmation HOME-1 for the garden.', 'home-mail')])
        for what in ({'messages': ['order confirmation']}, {'people': ['tobias@fjordline.example']}):
            with self.subTest(what):
                self.asked = []
                found = self.app.one_turn_lookups({'job_id': 'none', 'suggestion_id': self.sid}, one_turn_lookup.asked(what), self.app.lookup_side(self.sid))
                self.assertNotIn('HOME-1', json.dumps(found))
        self.do(look(messages=['order confirmation']), 'MORE: the order number')
        self.assertNotIn('HOME-1', self.asked[1])

    def calendars(self, work=(), home=(), days=60):
        self.store.commit_page('work-cal', known(days), list(work))
        self.store.commit_page('home-cal', known(days), list(home))

    def test_a_day_says_when_the_owner_is_taken_and_only_names_this_sides_meetings(self):
        day = coming(3)
        self.calendars([meeting('c1', 'work-cal', f'{day}T09:00:00+00:00', f'{day}T10:00:00+00:00', 'Budget round'),
                        meeting('c2', 'work-cal', f'{day}T13:00:00+00:00', f'{day}T14:00:00+00:00', 'Turned down',
                                attendees=[{'self': True, 'responseStatus': 'declined'}])],
                       [meeting('c3', 'home-cal', f'{day}T11:00:00+00:00', f'{day}T12:00:00+00:00', 'Dentist')])
        self.do(look(days=[day]), draft())
        told = self.asked[1]
        self.assertIn('Budget round', told)
        for hidden in ('Dentist', 'Turned down'):
            self.assertNotIn(hidden, told)
        self.assertEqual(told.count('taken (private)'), 1)

    def test_an_only_you_meeting_on_this_side_is_only_a_time_that_is_taken(self):
        day = coming(3)
        self.calendars([meeting('c1', 'work-cal', f'{day}T09:00:00+00:00', f'{day}T10:00:00+00:00', 'Project Osprey, Meeting ID 812 3344 5566'),
                        meeting('c2', 'work-cal', f'{day}T13:00:00+00:00', f'{day}T14:00:00+00:00', 'Budget round, passcode: 4821')])
        with self.store.connect() as db:
            private = db.execute("SELECT id FROM events WHERE source_id='c1'").fetchone()[0]
        with patch.object(knowledge, 'held', lambda db, rows, area=None: {r['id'] for r in rows} & {private}):
            self.do(look(days=[day]), draft())
        self.assertNotIn('Osprey', self.asked[1])
        self.assertIn(f'{day} 10:00 +', self.asked[1])
        self.assertEqual(self.asked[1].count('taken (private)'), 1)
        self.assertIn('Budget round', self.asked[1])
        self.assertNotIn('4821', self.asked[1])

    def test_a_day_the_calendar_was_not_read_for_is_never_told_as_free(self):
        inside, outside = coming(3), coming(20)
        self.calendars(days=10)
        self.do(look(days=[inside, outside]), draft())
        said = self.asked[1][len(self.asked[0]):]
        self.assertIn('not known here', said)
        self.assertEqual(said.count('"taken"'), 1)  # only the day that was read
        self.setUp()
        self.calendars(days=10)
        self.assertEqual(len(self.do(look(days=[outside]))), 1)  # nothing known at all: the full run
        self.assertEqual(len(self.asked), 1)

    def move(self, area):
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', (area, self.sid))

    def test_a_to_do_that_moved_meanwhile_starts_over_without_what_was_found(self):
        for name, reply in (('while it drafts', draft()), ('while it hands over', 'MORE: the date')):
            with self.subTest(name):
                self.setUp()
                self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur.')])
                self.assertEqual(self.do(look(messages=['order confirmation']), lambda reply=reply: self.move('personal') or reply), [])
                self.assertFalse(self.saved())
                sent = []
                self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
                self.assertEqual(len(sent), 1)  # one full run, in a session of its own
                self.assertEqual(sent[0]['session_job_id'], sent[0]['job_id'])
                self.assertNotIn('Looked up for this to-do', sent[0]['message'])
                self.assertNotIn('DL-88213', sent[0]['message'])
                self.assertEqual(len(self.asked), 2)

    def test_the_side_is_checked_in_the_saves_own_transaction(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur.')])
        real = self.app.store.prepare

        def late(*args, **kwargs):  # the owner moves it after every other check of the save
            self.move('personal')
            return real(*args, **kwargs)
        self.app.store.prepare = late
        self.assertEqual(self.do(look(messages=['order confirmation']), draft()), [])
        self.assertFalse(self.saved())

    def test_stopped_during_the_lookups_no_second_turn_is_asked(self):
        real = self.app.events_action

        def stopping(*args, **kwargs):
            with self.store.connect() as db:
                db.execute("UPDATE preparations SET status='stopped' WHERE suggestion_id=?", (self.sid,))
            return real(*args, **kwargs)
        self.app.events_action = stopping
        self.assertEqual(self.do(look(messages=['order']), draft()), [])
        self.assertEqual(len(self.asked), 1)
        self.assertFalse(self.saved())

    def test_a_batch_that_is_given_up_counts_none_of_its_messages_as_read(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur.')])
        real, limit = self.app.events_action, one_turn_lookup.LOOKUP_SECONDS
        for name in ('one fails', 'one is slow', 'it comes in after the time'):
            with self.subTest(name):
                self.run_reads_fresh()
                given_up = threading.Event()

                def events(action, args, owner=False, name=name):
                    if args.get('query') == 'other':
                        if name == 'one fails':
                            time.sleep(0.3)
                            raise RuntimeError('no')
                        given_up.wait(5)
                    elif name == 'it comes in after the time':
                        given_up.wait(5)
                    return real(action, args, owner)
                self.app.events_action = events
                one_turn_lookup.LOOKUP_SECONDS = 5 if name == 'one fails' else 0.5
                before = set(threading.enumerate())
                try:
                    found = self.app.one_turn_lookups({'job_id': 'none', 'suggestion_id': self.sid}, [('messages', 'order confirmation'), ('messages', 'other')],
                                                      self.app.lookup_side(self.sid))
                finally:
                    one_turn_lookup.LOOKUP_SECONDS = limit
                    given_up.set()
                self.assertIsNone(found)
                for thread in set(threading.enumerate()) - before:
                    thread.join(5)
                self.assertFalse(self.app.run_reads.has('none', 2))

    def run_reads_fresh(self):
        self.app.__dict__.pop('_run_reads', None)
        with self.store.connect() as db:
            db.execute("INSERT OR IGNORE INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('none',?,'none','running',?)", (self.sid, now()))

    def test_without_a_calendar_an_empty_day_is_never_told_as_free(self):
        self.app.config['accounts'] = self.store.accounts = [a for a in ACCOUNTS if a['service'] == 'gmail']
        self.assertEqual(len(self.do(look(days=['2026-12-15']))), 1)
        self.assertEqual(len(self.asked), 1)

    def test_the_full_run_takes_over_with_what_was_found(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur.')])
        sent = self.do(look(messages=['order confirmation']), 'MORE: which of the two orders')
        self.assertEqual(len(sent), 1)
        self.assertIn('DL-88213', sent[0]['message'])
        self.assertIn('Looked up for this to-do a moment ago', sent[0]['message'])
        self.assertFalse(self.saved())

    def test_what_the_full_run_was_not_given_it_can_read(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Order confirmation DL-88213 for Larkspur. ' + 'word ' * 4000)])
        self.do(look(messages=['order confirmation']))
        again = self.app.action('events', {'account_ids': ['work-mail'], 'event_ids': [2], '_prep_run': self.job()})
        self.assertNotIn('already_read', again)

    def test_it_asks_once(self):
        self.assertEqual(len(self.do(look(messages=['order']), look(messages=['confirmation']))), 1)
        self.assertEqual(len(self.asked), 2)

    def test_a_slow_or_broken_lookup_goes_to_the_full_run(self):
        real, limit = self.app.events_action, one_turn_lookup.LOOKUP_SECONDS

        def broken(*args, **kwargs):
            raise RuntimeError('no')
        for name, events in (('broken', broken), ('slow', lambda *a, **k: time.sleep(1) or real(*a, **k))):
            with self.subTest(name):
                self.setUp()
                one_turn_lookup.LOOKUP_SECONDS = 0.2
                self.app.events_action = events
                try:
                    self.assertEqual(len(self.do(look(messages=['order']))), 1)
                finally:
                    one_turn_lookup.LOOKUP_SECONDS = limit
                    time.sleep(1.2 if name == 'slow' else 0)  # its read ends before the store goes
                self.assertEqual(len(self.asked), 1)

    def test_off_it_has_three_forms_and_no_lookup(self):
        self.app.config['one_turn_lookups'] = None
        self.assertEqual(len(self.do(look(messages=['order']))), 1)
        self.assertEqual(len(self.asked), 1)
        self.assertNotIn('LOOK UP', self.asked[0])
        self.assertIn('exactly one of three forms', self.asked[0])

    def test_a_newer_message_that_is_here_whole_is_answered_too(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-41', 'Never mind the number, just the date please.', at='2026-11-21T09:15:00+00:00')])
        self.assertEqual(self.do(draft()), [])
        self.assertIn('just the date please', self.asked[0])

    def test_a_long_newer_message_goes_to_the_full_run(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-41', 'word ' * 20_000, at='2026-11-21T09:15:00+00:00')])
        self.assertEqual(len(self.do(draft())), 1)
        self.assertEqual(self.asked, [])

    def test_the_page_says_what_it_is_doing(self):
        seen = []

        self.calendars()

        def first():
            seen.append(self.app.preparation_progress(self.sid)['steps'])
            return look(messages=['order'], days=[coming(3)])

        def second():
            seen.append(self.app.preparation_progress(self.sid)['steps'])
            return draft()
        self.do(first, second)
        self.assertEqual([s['title'] for s in seen[0]], ['Working out what’s needed'])
        self.assertEqual(seen[1][-1]['title'], 'Working out what’s needed')
        self.assertEqual({s['title'] for s in seen[1][:-1]}, {'Reading the messages', 'Checking the calendar'})

    # A to-do with more behind it (machine/app/one_turn_start.py)

    def again(self, decision, *replies, feedback=''):
        self.replies = [None] * len(self.asked) + list(replies)
        self.store.decide(self.sid, 'other' if feedback else 'accept', feedback, decision, 'dashboard')
        sent = []
        self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        return [r for r in sent if r.get('message')]

    def test_long_messages_come_whole_and_too_long_ones_go_to_the_full_run(self):
        for size, starts in ((9000, 0), (30000, 1)):
            with self.subTest(size):
                self.setUp()
                self.store.commit_page('work-mail', {}, [mail('m1', 'th-41', 'x' * size + ' the last words')])
                self.assertEqual(len(self.do(draft())), starts)
                if not starts:
                    self.assertIn('the last words', self.asked[0])

    def test_messages_over_the_limit_end_the_attempt_before_its_other_reads(self):
        read = []
        for name in ('one_turn_earlier', 'one_turn_skills'):
            real = getattr(self.app, name)
            seen = patch.object(self.app, name, lambda *args, real=real, name=name: read.append(name) or real(*args))
            seen.start()
            self.addCleanup(seen.stop)
        with patch.object(self.app, 'one_turn_messages', lambda job, start: ('x' * (start.limit + 1), [{'id': 1}])):
            self.assertEqual(len(self.do(draft())), 1)  # the full run
        self.assertEqual((read, self.asked), ([], []))

    def test_a_second_press_has_the_earlier_result_and_the_owners_words_and_keeps_one_session(self):
        self.assertEqual(self.do(draft('Hi Tobias,\n\nIt came in.\n\nRobin')), [])
        with self.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,source,feedback,created_at) VALUES('d0',?,'other','dashboard','Say it is the signed copy',?)", (self.sid, now()))
        self.assertEqual(self.again('click-2', draft('Hi Tobias,\n\nSigned copy is here.\n\nRobin')), [])
        told = self.asked[1]
        self.assertIn('It came in.', told)
        self.assertIn('Say it is the signed copy', told)
        self.assertLess(told.index('Say it is the signed copy'), told.index('What earlier runs saved'))
        self.assertIn('Signed copy is here.', json.dumps(self.saved()))

    def waiting(self):
        """The to-do back after the owner's own last message went unanswered (cards.bring_back)."""
        mine = mail('m2', 'th-41', 'It is DL-88213. Can you confirm the delivery day?', at='2026-11-20T15:00:00+00:00')
        mine['metadata'] = {**mine['metadata'], 'from': 'Robin Hale <robin@northfold.example>', 'to': 'Tobias <tobias@kranz.example>', 'labels': ['SENT']}
        self.store.commit_page('work-mail', {}, [mine])
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET event_ids=?,outcome=? WHERE id=?', ('[2]', json.dumps({'state': 'still_waiting', 'waiting_on': 'Tobias, the delivery day'}), self.sid))

    def test_a_nudge_to_who_never_answered_is_one_turn_and_goes_to_them(self):
        self.waiting()
        self.assertEqual(self.do(draft('Hi Tobias,\n\nDid you find the delivery day?\n\nBest,\nRobin', reply_to=2)), [])
        self.assertIn('still waiting on: Tobias, the delivery day', self.asked[0])
        saved = json.loads(self.saved())
        saved = saved[0] if isinstance(saved, list) else saved.get('actions', [saved])[0]
        self.assertEqual(saved['to'], ['tobias@kranz.example'])
        self.setUp()
        self.waiting()
        self.app.config['one_turn_lookups'] = None
        self.assertEqual(len(self.do(draft())), 1)
        self.assertEqual(self.asked, [])

    def test_the_owners_own_last_message_is_answered_only_for_a_nudge(self):
        self.waiting()
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET outcome=NULL WHERE id=?', (self.sid,))
        self.assertEqual(len(self.do(draft(reply_to=2))), 1)

    def test_a_change_goes_to_the_full_run_which_keeps_what_it_teaches(self):
        self.do(draft())
        self.assertEqual(len(self.again('click-2', draft(), feedback='Always write shorter to him')), 1)
        self.assertEqual(len(self.asked), 1)

    def test_an_earlier_session_stays_and_its_next_turn_is_told_what_one_turn_saved(self):
        first = self.do('MORE: a file')[0]
        self.app.preparation_step(lambda request: {'status': 'ok'})
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='prepared',retry_at=NULL WHERE suggestion_id=?", (self.sid,))
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=? WHERE suggestion_id=?", (now(), self.sid))
        self.assertEqual(self.again('click-2', draft('Hi Tobias,\n\nIt is here.\n\nRobin')), [])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT session_job_id FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone()[0], first['session_job_id'])
        sent = self.again('chat-3', feedback='Is that the signed one?')
        self.assertEqual(sent[0]['session_job_id'], first['session_job_id'])
        self.assertIn('It is here.', sent[0]['message'])

    def test_a_call_that_never_answered_or_too_much_history_goes_to_the_full_run(self):
        for name in ('uncertain', 'long'):
            with self.subTest(name):
                self.setUp()
                with self.store.connect() as db:
                    db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at) VALUES('old',?,'old','ok',?,?)", (self.sid, now(), now()))
                    if name == 'uncertain':
                        db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES('old','c1','browser','{\"action\":\"act\"}',?)", (now(),))
                    else:
                        db.execute("INSERT INTO decisions(id,suggestion_id,choice,source,feedback,created_at) VALUES('d0',?,'other','dashboard',?,?)", (self.sid, 'words ' * 1200, now()))
                self.assertEqual(len(self.do(draft())), 1)
                self.assertEqual(self.asked, [])

    def skill(self, name='Quote replies', body='Thank them first, then say when the work starts.', files=()):
        with self.store.connect() as db:
            db.execute("INSERT INTO skills(id,slug,name,description,body,status,origin,sha,created_at,updated_at) VALUES(?,?,?,?,?,'on','owner','x',?,?)",
                       (name, name.lower().replace(' ', '-'), name, 'How quotes are answered', body, now(), now()))
        folder = Path(self.temp.name) / 'skills' / 'the-machine' / name.lower().replace(' ', '-')
        folder.mkdir(parents=True)
        for file in ('SKILL.md', *files):
            (folder / file).write_text(body)

    def with_skills(self):
        from machine.skills import core as skills
        with self.store.connect() as db:
            db.executescript(skills.SCHEMA)

    def test_a_skill_of_only_words_goes_in_the_start_or_is_looked_up_and_one_with_a_tool_runs_in_full(self):
        with patch.object(self.app, 'prep_skills', lambda sid, rules='': ([{'name': 'Quote replies', 'why': 'named', 'path': '/none/x/SKILL.md', 'body': 'Thank them first.'}], [])):
            self.assertEqual(self.do(draft()), [])
        self.assertIn('Thank them first.', self.asked[0])
        self.setUp(); self.with_skills(); self.skill()
        self.assertEqual(self.do(look(skills=['quote replies']), draft()), [])
        self.assertNotIn('Thank them first', self.asked[0])
        self.assertIn('Thank them first', self.asked[1])
        for how in ({'body': 'Run this:\n```\nmake quote\n```'}, {'files': ('fill.py',)}):
            with self.subTest(how=list(how)):
                self.setUp(); self.with_skills(); self.skill(**how)
                self.assertEqual(len(self.do(look(skills=['Quote replies']), draft())), 1)
                self.assertEqual(len(self.asked), 1)

    def test_older_mail_is_searched_in_this_sides_mailboxes_only_and_a_failed_search_hands_over(self):
        asked = []

        def search(accounts, query, limit=5):
            asked.append((accounts, query))
            self.store.commit_page('work-mail', {}, [mail('old', 'th-1', 'The order number was LK-2041.')])
            with self.store.connect() as db:
                return [db.execute("SELECT id FROM events WHERE source_id='old'").fetchone()[0]], {}
        self.app.mailbox_lookup = search
        self.assertEqual(self.do(look(mailbox=['order number from:tobias']), draft()), [])
        self.assertEqual(asked, [(['work-mail'], 'order number from:tobias')])
        self.assertIn('LK-2041', self.asked[1])
        self.setUp()
        self.app.mailbox_lookup = lambda *a, **k: ([], {'work-mail': 'auth'})
        self.assertEqual(len(self.do(look(mailbox=['order']), draft())), 1)
        self.assertEqual(len(self.asked), 1)

    def test_a_listed_message_is_read_whole_by_its_id_and_never_from_the_other_side(self):
        self.store.commit_page('work-mail', {}, [mail('m2', 'th-7', 'Larkspur pays in thirty days.')])
        self.store.commit_page('home-mail', {}, [{**mail('m3', 'th-8', 'The dentist moved it.'), 'account_id': 'home-mail'}])
        with self.store.connect() as db:
            ids = [r[0] for r in db.execute("SELECT id FROM events WHERE source_id IN ('m2','m3') ORDER BY id")]
        self.do(look(ids=ids), draft())
        self.assertIn('thirty days', self.asked[1])
        self.assertNotIn('dentist', self.asked[1])

    def test_a_to_do_that_moved_before_the_turn_is_not_asked_and_starts_over(self):
        real = self.app.one_turn_ask

        def late(*args):
            ask = real(*args)
            self.move('personal')
            return ask
        self.app.one_turn_ask = late
        self.assertEqual(self.do(draft()), [])
        self.assertEqual(self.asked, [])
        self.assertFalse(self.saved())


    # What else came in, files and why the full run goes

    def why(self):
        with self.assertLogs(level='INFO') as log:
            self.app.run_timed(self.job(), 'ok')
        return re.search(r' why=(\S+) ', next(x for x in log.output if 'preparation run timing' in x))[1]

    def since(self, *rows):
        """Something came after the to-do's message, elsewhere: what handled_since finds (its own tests are in test_handled_elsewhere)."""
        for row in rows:
            self.store.commit_page(row['account_id'], {}, [row])
        with self.store.connect() as db:
            found = [{'id': r['id'], 'at': r['occurred_at'], 'channel': r['kind'].split('.')[0], 'who': 'them', 'where': 'elsewhere'}
                     for r in db.execute('SELECT id,occurred_at,kind FROM events WHERE id>1 ORDER BY id')]
        self.app.handled_since = lambda *a, **k: found

    def test_a_meeting_with_them_since_is_read_and_a_private_one_is_only_its_time(self):
        for name, extra in (('open', {}), ('private', {'visibility': 'private'})):
            with self.subTest(name):
                self.setUp()
                self.since(meeting('c1', 'work-cal', '2026-11-20T13:00:00+00:00', '2026-11-20T13:30:00+00:00', 'Order review with Tobias', **extra))
                if name == 'private':  # as the owner keeps one to themselves
                    patcher = patch('machine.briefings.titles.shown', lambda db, meetings, area: {i: None for i in meetings})
                    patcher.start()
                    self.addCleanup(patcher.stop)
                self.assertEqual(self.do(draft()), [])
                self.assertEqual('Order review with Tobias' in self.asked[0], name == 'open')
                self.assertIn('2026-11-20T13', self.asked[0].replace(' ', 'T'))

    def test_what_came_since_on_the_other_side_goes_to_the_full_run_unread(self):
        self.since(mail('p1', 'th-9', 'About the order: the private bit.', account='home-mail', at='2026-11-20T12:00:00+00:00'))
        self.assertEqual(len(self.do(draft())), 1)
        self.assertEqual((self.asked, self.why()), ([], 'newer_unread'))

    def test_a_file_on_a_message_is_named_and_the_turn_told_when_to_hand_over(self):
        row = mail('m1', 'th-41', 'Which order number do you have? Our logo is in the footer.')
        row['metadata']['attachments'] = [{'name': 'terms.pdf', 'type': 'application/pdf'}]
        self.store.commit_page('work-mail', {}, [row])
        self.assertEqual(self.do(draft()), [])
        self.assertIn('Something came with event 1 ', self.asked[0])
        self.assertIn('terms.pdf', self.asked[0])
        self.setUp()
        self.do(draft())
        self.assertNotIn('Something came with event', self.asked[0])

    def test_the_timing_line_says_what_kept_a_draft_made_ahead_from_one_turn(self):
        self.app.config['one_turn_changes'] = True  # its own check comes first and says nothing about a run that is no Change
        cases = (('no_messages', "UPDATE suggestions SET event_ids='[]'"), ('own_message', None), ('owner_step', 'UPDATE suggestions SET owner_step=1'))
        for why, sql in cases:
            with self.subTest(why):
                self.setUp()
                self.app.config['one_turn_changes'] = True
                if sql is None:
                    self.waiting()
                    sql = 'UPDATE suggestions SET outcome=NULL'
                with self.store.connect() as db:
                    db.execute(sql)
                    db.execute('UPDATE suggestions SET early=1')
                self.do(draft())
                self.assertEqual(self.asked, [])
                self.assertIn(self.why(), (why, 'messages') if why == 'no_messages' else (why,))

    def handed_back(self):
        """A one-turn reply held for Slack's reads, and its people wrote since (handled_check.held_step)."""
        self.do(draft())
        first = self.job()
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='running' WHERE job_id=?", (first,))
            db.execute("UPDATE suggestions SET status='accepted',next_action=NULL WHERE id=?", (self.sid,))  # a held save leaves it Preparing
        self.since(mail('m2', 'th-41', 'And please add the delivery day.', at='2026-11-20T12:00:00+00:00'))
        again = self.store.hand_back_held(self.sid, first, 'Read event 2 first.')
        self.app.__dict__.setdefault('_handled_shown', {})['job:' + again] = {2}
        return again

    def step(self, *replies):
        self.replies = [None] * len(self.asked) + list(replies)
        sent = []
        self.app.preparation_step(lambda request: sent.append(request) or {'status': 'admitted'})
        return [r for r in sent if r.get('message')]

    def test_a_held_one_turn_reply_that_came_back_is_written_again_with_what_they_wrote(self):
        self.handed_back()
        self.assertEqual(self.step(draft('Hi Tobias,\n\nIt is DL-88213, on Friday.\n\nRobin')), [])
        self.assertIn('And please add the delivery day.', self.asked[1])
        self.assertIn('on Friday', self.saved())

    def test_after_a_restart_or_a_full_run_a_step_that_goes_on_stays_a_full_run(self):
        for name in ('restart', 'full run'):
            with self.subTest(name):
                self.setUp()
                self.handed_back()
                if name == 'restart':
                    self.app._handled_shown.clear()
                else:
                    with self.store.connect() as db:
                        db.execute("UPDATE preparation_calls SET call_id='x1'")
                self.assertEqual(len(self.step(draft())), 1)
                self.assertEqual((len(self.asked), self.why()), (1, 'handed_back'))


class Asked(unittest.TestCase):
    def test_only_the_fixed_forms_count(self):
        self.assertEqual(one_turn_lookup.asked({'messages': ['a  b', 'a b', 3, ''], 'people': 'Tobias', 'days': ['2026-12-15', 'tomorrow'], 'files': ['x']}),
                         [('messages', 'a b'), ('day', '2026-12-15')])
        self.assertEqual(one_turn_lookup.asked(['a']), [])
        self.assertEqual(one_turn_lookup.asked({'ids': ['12', 13, 'x', '12', True]}), [('ids', [12, 13])])  # an id in quotes is one too
        many = one_turn_lookup.asked({'messages': [str(n) for n in range(9)], 'days': [(dt.date(2026, 12, 1) + dt.timedelta(n)).isoformat() for n in range(20)]})
        self.assertEqual(len(many), one_turn_lookup.MOST + one_turn_lookup.DAYS)

    def test_parse(self):
        self.assertEqual(prompts.parse(look(messages=['order'])), ('look', {'messages': ['order']}))


if __name__ == '__main__':
    unittest.main()
