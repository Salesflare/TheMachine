"""A press on one to-do makes only that to-do's view again (machine/store/own_cards.py), and the list is always what a
build from nothing gives: held here over random changes, also by another process, to to-dos that point at each other."""
import contextlib
import datetime as dt
import json
import random
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine import timeutil
import machine.main as machine_main
from machine.briefings import prep as meeting_prep
from machine.store import own_cards, views
from test_status_kept import WORK, mail as mail_now

NOW = dt.datetime(2026, 11, 9, 9, tzinfo=dt.timezone.utc)

QUERIES_PER_TODO, ROWS_PER_TODO = 7, 6  # of a full list, today


def post(n):
    return {**mail_now(n), 'occurred_at': (NOW - dt.timedelta(hours=n)).isoformat()}


class OwnCards(unittest.TestCase):
    TODOS = 12

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path)
        self.config = {'accounts': [WORK], 'own_cards': 'on'}
        self.store.config, self.store.accounts, self.store.owner_user_ids = self.config, self.config['accounts'], set()
        self.moment = NOW
        timeutil.pin(NOW); self.addCleanup(timeutil.pin, None)
        clock = patch.object(views.time, 'time', side_effect=lambda: self.moment.timestamp()); clock.start(); self.addCleanup(clock.stop)
        for kept in (views.CARDS, own_cards.OWN_CARDS):
            kept.clear(); self.addCleanup(kept.clear)
        own_cards.OWN_CARDS.checked = dict.fromkeys((False, True), float('inf'))  # no check on the side, unless a test asks for one
        self.store.commit_page('work', {}, [post(n) for n in range(1, self.TODOS + 1)])
        with self.store.connect() as db:
            self.events = [r[0] for r in db.execute('SELECT id FROM events ORDER BY id')]
        self.todos = [self.store.suggest(f'k{n}', f'Answer {n}', 'They asked.', [self.events[n]])['id'] for n in range(self.TODOS)]

    def write(self, sql, *args):
        """As another process: a connection the service knows nothing of."""
        with contextlib.closing(sqlite3.connect(self.path)) as db, db:
            db.execute(sql, args)

    def shown(self, ids=None):
        """The to-dos as the list shows them, by to-do."""
        with self.store.connect() as db:
            cards = [dict(r) for r in db.execute('SELECT * FROM suggestions ORDER BY id').fetchall() if not ids or r['id'] in ids]
            for jobs in (False, True):
                self.store.card_views(db, cards, jobs=jobs, listed=not ids)
        return {c['id']: json.dumps(c, sort_keys=True, default=str) for c in cards}

    def from_nothing(self):
        with patch.object(views, 'CARDS', views.stamps.Kept(4)), patch.object(own_cards, 'OWN_CARDS', own_cards.OwnCards()):
            return self.shown()

    def made(self):
        """(the list, which to-dos were made again for it)."""
        seen, real = [], views.ViewsStore._card_views

        def noted(store, db, cards, jobs, *timely):
            seen.extend(c['id'] for c in cards)
            return real(store, db, cards, jobs, *timely)
        with patch.object(views.ViewsStore, '_card_views', noted):
            return self.shown(), set(seen)

    def test_a_press_makes_that_to_do_again_and_no_other(self):
        self.shown()
        for n, (choice, text) in enumerate([('complete', ''), ('reject', ''), ('snooze', ''), ('other', 'Shorter please')]):
            self.store.decide(self.todos[n], choice, text, f'd{n}', 'dashboard')
            shown, made = self.made()
            self.assertEqual(made, {self.todos[n]}, choice)
            self.assertEqual(shown, self.from_nothing(), choice)
        self.store.decide(self.todos[0], 'undo', '', 'd-undo', 'dashboard')
        shown, made = self.made()
        self.assertEqual((made, shown), ({self.todos[0]}, self.from_nothing()))

    def test_anything_else_makes_them_all_again(self):
        def config():
            self.store.config = {**self.config, 'timezone': 'Asia/Tokyo'}
        for name, change in (('a project', lambda: self.write("INSERT INTO projects(name,created_at) VALUES('Launch','2026-11-01')")),
                             ('a message a to-do rests on', lambda: self.write("UPDATE events SET title='Other' WHERE id=?", self.events[3])),
                             ('the settings', config)):
            self.shown(); change()
            shown, made = self.made()
            self.assertEqual((name, made), (name, set(self.todos)))
            self.assertEqual(shown, self.from_nothing(), name)

    def cost(self):
        """(queries, rows handed over) of the to-dos' views in one list."""
        queries, rows = [], [0]
        with self.store.connect() as db:
            cards = [dict(r) for r in db.execute('SELECT * FROM suggestions ORDER BY id').fetchall()]
            made = db.row_factory

            def row(cursor, values):
                rows[0] += 1
                return made(cursor, values) if made else values
            db.row_factory = row
            db.set_trace_callback(queries.append)
            for jobs in (False, True):
                self.store.card_views(db, cards, jobs=jobs)
            db.set_trace_callback(None)
            db.row_factory = made
        return len(queries), rows[0]

    def test_a_press_costs_the_same_on_a_list_twice_as_long_and_a_full_list_stays_within_its_reads(self):
        """Each query and each row lets another thread go first, up to 5 ms each time: 62,059 rows a list made 1.4 s of
        work take 18.5 s. More than this per to-do: read it for all of them at once, in one row."""
        press, whole = [], []
        for size in (self.TODOS, 2 * self.TODOS):
            for n in range(len(self.todos), size):
                self.store.commit_page('work', {}, [post(200 + n)])
                with self.store.connect() as db:
                    event = db.execute('SELECT max(id) FROM events').fetchone()[0]
                self.todos.append(self.store.suggest(f'k{n}', f'Answer {n}', 'They asked.', [event])['id'])
            own_cards.OWN_CARDS.clear(); views.CARDS.clear()
            own_cards.OWN_CARDS.checked = dict.fromkeys((False, True), float('inf'))
            for due in ('2027-02-01', '2027-02-02'):  # what is looked up once is there
                self.write('UPDATE suggestions SET due=? WHERE id=?', due, self.todos[1])
                self.shown()
            own_cards.OWN_CARDS.clear(); views.CARDS.clear()
            own_cards.OWN_CARDS.checked = dict.fromkeys((False, True), float('inf'))
            whole.append(self.cost())
            self.write("UPDATE suggestions SET due='2027-01-01' WHERE id=?", self.todos[1])
            press.append(self.cost())
        self.assertEqual([(b - a) / self.TODOS for a, b in zip(*press)], [0, 0], press)
        per = [(b - a) / self.TODOS for a, b in zip(*whole)]
        self.assertLessEqual(per[0], QUERIES_PER_TODO, whole)
        self.assertLessEqual(per[1], ROWS_PER_TODO, whole)

    # Practice on a to-do that covers a meeting (machine/briefings/rehearsal.py): it hangs on more than that to-do's own rows
    def meeting(self, source, hours):
        starts = (NOW + dt.timedelta(hours=hours)).isoformat()
        with self.store.connect() as db:
            old = db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()
        if old:
            self.write('UPDATE events SET occurred_at=? WHERE id=?', starts, old[0])
            return old[0]
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': source, 'kind': 'calendar.event', 'occurred_at': starts, 'title': 'Pilot call', 'body': '',
                                             'metadata': {'status': 'confirmed', 'ical_uid': source, 'attendees': [{'email': 'sam@client.example'}]}, 'deleted': False}])
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (source,)).fetchone()[0]

    def practices(self):
        """({to-do: hours until its meeting}, which views were made again), held against a build from nothing."""
        shown, made = self.made()
        self.assertEqual(shown, self.from_nothing())
        return {i: round((c['practice'] / 1000 - NOW.timestamp()) / 3600) for i, v in shown.items() if 'practice' in (c := json.loads(v))}, made

    def covered(self):
        self.config['meeting_practice'] = True
        call = self.meeting('call', 5)
        for n in (0, 1):  # both cover it, the first was made first
            self.write('UPDATE events SET body=? WHERE id=?', 'Who trains the store managers before the pilot starts in the two stores?', self.events[n])
            self.write('UPDATE suggestions SET event_ids=?,created_at=? WHERE id=?', json.dumps([self.events[n], call]), (NOW - dt.timedelta(hours=9 - n)).isoformat(), self.todos[n])
        self.assertEqual(self.practices()[0], {self.todos[0]: 5})
        self.assertEqual(self.practices(), ({self.todos[0]: 5}, set()))
        return call

    def test_practice_goes_to_the_next_to_do_when_the_first_one_closes(self):
        self.covered()
        self.write("UPDATE suggestions SET status='completed' WHERE id=?", self.todos[0])
        self.assertEqual(self.practices(), ({self.todos[1]: 5}, set(self.todos[:2])))  # it, and the one Practice went to
        self.write("UPDATE suggestions SET status='pending' WHERE id=?", self.todos[0])
        self.assertEqual(self.practices(), ({self.todos[0]: 5}, set(self.todos[:2])))

    def test_practice_follows_a_meeting_that_moves_is_canceled_or_removed(self):
        call = self.covered()
        self.meeting('call', 7)
        self.assertEqual(self.practices()[0], {self.todos[0]: 7})
        for there, back in (("metadata=json_set(metadata,'$.status','cancelled')", "metadata=json_set(metadata,'$.status','confirmed')"), ('deleted=1', 'deleted=0')):
            self.write(f'UPDATE events SET {there} WHERE id=?', call)
            self.assertEqual(self.practices()[0], {}, there)
            self.write(f'UPDATE events SET {back} WHERE id=?', call)
            self.assertEqual(self.practices()[0], {self.todos[0]: 7}, back)
        self.meeting('call', -1)
        self.assertEqual(self.practices()[0], {})

    def test_practice_goes_when_the_meeting_gets_a_briefing_and_another_verdict_makes_nothing_again(self):
        call = self.covered()
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM events WHERE id=?', (call,)).fetchone()
            key = meeting_prep.meeting_key(row, json.loads(row['metadata']))
        self.write("INSERT INTO meeting_preps(dedupe_key,event_id,verdict,starts_at,created_at) VALUES(?,?,'taken',?,?)", key, call, NOW.isoformat(), NOW.isoformat())
        self.assertEqual(self.practices(), ({self.todos[0]: 5}, set()))
        self.write("UPDATE meeting_preps SET verdict='made'")
        self.assertEqual(self.practices()[0], {})

    def test_practice_goes_when_the_meeting_starts(self):
        self.covered()
        self.moment += dt.timedelta(hours=5, minutes=1); timeutil.pin(self.moment)
        self.assertEqual(self.practices()[0], {})

    def test_a_list_without_a_meeting_ahead_reads_once_for_practice_however_long_it_is(self):
        def whole(practice):
            self.config['meeting_practice'] = practice
            views.CARDS.clear(); own_cards.OWN_CARDS.clear()
            return self.cost()[0]

        def read():
            return -whole(False) + whole(True)
        read()  # what is looked up once is there
        few = read()
        for n in range(len(self.todos), 3 * self.TODOS):
            self.store.commit_page('work', {}, [post(200 + n)])
            with self.store.connect() as db:
                self.todos.append(self.store.suggest(f'k{n}', f'Answer {n}', 'They asked.', [db.execute('SELECT max(id) FROM events').fetchone()[0]])['id'])
        past = self.meeting('past', -30)
        self.write('UPDATE suggestions SET event_ids=? WHERE id=?', json.dumps([self.events[0], past]), self.todos[0])
        self.assertEqual((few, read()), (1, 1))

    def test_time_alone_makes_none_again_and_what_it_changes_shows(self):
        self.write("UPDATE suggestions SET due='2026-11-20' WHERE id=?", self.todos[1])
        before = self.shown()
        for step in (dt.timedelta(minutes=3), dt.timedelta(hours=5)):
            self.moment += step; timeutil.pin(self.moment)
            shown, made = self.made()
            self.assertEqual((made, shown), (set(), self.from_nothing()))
        self.moment = NOW + dt.timedelta(days=5); timeutil.pin(self.moment)  # within a week of its date
        shown = self.shown()
        self.assertEqual(shown, self.from_nothing())
        self.assertGreater(json.loads(shown[self.todos[1]])['priority_points'], json.loads(before[self.todos[1]])['priority_points'])

    def test_a_linked_file_is_looked_at_again_after_two_minutes(self):
        folder = Path(self.temp.name) / 'memory/assistant'; folder.mkdir(parents=True)
        (folder / 'plan.md').write_text('Plan')
        with patch.object(views, 'WORKSPACE', Path(self.temp.name)):
            self.write("UPDATE suggestions SET body='See memory/assistant/plan.md' WHERE id=?", self.todos[4])
            self.assertEqual(len(json.loads(self.shown()[self.todos[4]])['result_files']), 1)
            (folder / 'plan.md').unlink()
            self.moment += dt.timedelta(minutes=3); timeutil.pin(self.moment)
            shown, made = self.made()
        self.assertEqual((made, json.loads(shown[self.todos[4]])['result_files']), ({self.todos[4]}, []))

    def test_every_column_of_a_to_dos_own_rows_is_compared(self):
        with self.store.connect() as db:
            for table, sql in own_cards.ROWS.items():
                columns = {r[1] for r in db.execute(f'PRAGMA table_info({table})')} - {'suggestion_id'}
                said = sql.split(' said FROM')[0]
                self.assertEqual({c for c in columns if f'({c})' not in said and f'.{c})' not in said} - {'id'} , set(), f'{table}: add the new column to own_cards.ROWS')
            columns = {r[1] for r in db.execute('PRAGMA table_info(suggestions)')}
        given = []
        with patch.object(views.ViewsStore, '_card_views', lambda store, db, cards, jobs, *timely: given.extend(set(c) for c in cards)):
            self.store.snapshot([])
        self.assertTrue(given)
        self.assertEqual([columns - c for c in given if columns - c], [], 'the list gives each to-do whole, or a change in what is left out is not seen')

    def change(self, pick):
        """One random change; its name."""
        a, b = pick.sample(self.todos, 2)
        n = pick.randrange(10 ** 9)
        stamp = timeutil.now()

        def decide(choice, text=''):
            with contextlib.suppress(ValueError):  # not from the state it is in
                self.store.decide(a, choice, text, f'r{n}', 'dashboard')
        changes = {
            'done': lambda: decide('complete'), 'not needed': lambda: decide('reject'), 'snooze': lambda: decide('snooze'),
            'undo': lambda: decide('undo'), 'a comment': lambda: decide('other', f'Shorter {n}'),
            'same project': lambda: self.write("UPDATE suggestions SET project='Launch' WHERE id IN (?,?)", a, b),
            'the project goes': lambda: self.write("DELETE FROM projects WHERE name='Launch'"),
            'the project comes': lambda: self.write("INSERT INTO projects(name,created_at) SELECT 'Launch',? WHERE NOT EXISTS(SELECT 1 FROM projects WHERE name='Launch')", stamp),
            'merged': lambda: self.write("UPDATE suggestions SET merge_offer=json_object('id',?,'title','x'),event_ids=(SELECT event_ids FROM suggestions WHERE id=?) WHERE id=?", b, b, a),
            'waiting on the other': lambda: self.write("UPDATE suggestions SET outcome=json_object('state','waiting','on',?) WHERE id=?", b, a),
            'due': lambda: self.write('UPDATE suggestions SET due=? WHERE id=?', (self.moment + dt.timedelta(days=pick.randrange(-1, 3))).date().isoformat(), a),
            'a run': lambda: self.write('INSERT OR REPLACE INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at,reason,started_at) VALUES(?,?,?,?,?,?,?,?)',
                                        a, f'p{n}', f'job{n}', pick.choice(('queued', 'running', 'done', 'blocked', 'failed')), stamp, stamp, 'Because', stamp),
            'a run of the other goes on': lambda: self.write("UPDATE preparations SET status='blocked',reason='Which one?' WHERE suggestion_id=?", b),
            'a send': lambda: self.write("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,'update','','assistant',?)", f'reply-sent:{n}', a, stamp),
            'a comment is scrubbed': lambda: self.write("UPDATE decisions SET feedback='gone' WHERE suggestion_id=? AND feedback<>''", b),
            'opened': lambda: self.write("INSERT OR IGNORE INTO activity_seen(day,kind,ref) VALUES(?,'opened',?)", self.moment.date().isoformat(), a),
            'still needed?': lambda: self.write("INSERT OR REPLACE INTO recap_items(id,week,n,kind,ref,line,data,status) VALUES(?,'',1,'still_needed',?,'',?,'open')",
                                                f's{a}', a, json.dumps({'asked_at': (self.moment - dt.timedelta(days=9)).isoformat()})),
            'reopened': lambda: self.write("INSERT INTO todo_moves(suggestion_id,at,from_status,to_status,reason) VALUES(?,?,'completed','pending','new_signal')", a, stamp),
            'a message of one': lambda: self.write('UPDATE events SET title=? WHERE id=?', f'Subject {n}', pick.choice(self.events)),
            'a new message': lambda: self.store.commit_page('work', {}, [post(100 + n % 9000)]),
            'the settings': lambda: self.config.update(timezone=pick.choice(('Asia/Tokyo', 'Europe/Paris'))),
            'a to-do covers the meeting': lambda: self.write("UPDATE suggestions SET event_ids=json_insert(event_ids,'$[#]',?) WHERE id=?", self.call, a),
            'the meeting moves': lambda: self.write('UPDATE events SET occurred_at=?,deleted=? WHERE id=?', (self.moment + dt.timedelta(hours=pick.randrange(-2, 60))).isoformat(), int(pick.random() < 0.2), self.call),
            'a briefing': lambda: self.write("INSERT OR REPLACE INTO meeting_preps(dedupe_key,event_id,verdict,starts_at,created_at) SELECT ?,?,?,?,?", self.call_key, self.call, pick.choice(('made', 'taken')), stamp, stamp),
            'a to-do goes': lambda: self.write('UPDATE suggestions SET status=? WHERE id=?', pick.choice(('completed', 'pending', 'snoozed')), b),
        }
        name = pick.choice(sorted(changes))
        changes[name]()
        return name

    def test_random_changes_give_what_a_build_from_nothing_gives(self):
        some = 0
        self.config['meeting_practice'], self.call = True, self.meeting('call', 5)
        self.write('UPDATE events SET body=?', 'Who trains the store managers before the pilot starts in the two stores?')
        with self.store.connect() as db:
            row = db.execute('SELECT * FROM events WHERE id=?', (self.call,)).fetchone()
            self.call_key = meeting_prep.meeting_key(row, json.loads(row['metadata']))
        for seed in range(6):
            pick, copy, done = random.Random(seed), Path(self.temp.name) / 'copy.sqlite', []
            for step in range(45):
                if pick.random() < 0.15:  # time goes by: a due date comes, a snooze ends, a to-do gets old
                    self.moment += pick.choice((dt.timedelta(seconds=40), dt.timedelta(seconds=130), dt.timedelta(days=1), dt.timedelta(days=8)))
                    timeutil.pin(self.moment); done.append('time')
                elif pick.random() < 0.05:  # a backup put back while the service runs
                    saved = copy.exists()
                    with contextlib.closing(sqlite3.connect(self.path)) as db, contextlib.closing(sqlite3.connect(copy)) as to:
                        to.backup(db) if saved else db.backup(to)
                    done.append('backup')
                else:
                    done.append(self.change(pick))
                shown, made = self.made()
                some += 0 < len(made) < len(self.todos)
                want = self.from_nothing()
                self.assertEqual({i for i in want if want[i] != shown.get(i)}, set(), (seed, step, done[-6:]))
                if pick.random() < 0.3:  # one to-do by itself, as a press asks (card_snapshot)
                    one = pick.choice(self.todos)
                    self.assertEqual(self.shown([one]), {one: want[one]}, (seed, step, done[-6:]))
        self.assertGreater(some, 60, 'most changes are to one to-do, and only that one is made again')

    def test_compare_makes_all_and_tells_of_a_view_that_would_have_been_wrong(self):
        self.config['own_cards'] = 'compare'
        self.shown()
        self.store.decide(self.todos[0], 'complete', '', 'd1', 'dashboard')
        self.assertEqual(self.made()[1], set(self.todos))
        self.assertGreater(own_cards.OWN_CARDS.counts['checked'], 0)
        self.assertIsNone(own_cards.OWN_CARDS.stopped)
        self.spoil('Not what it says')
        self.store.decide(self.todos[1], 'complete', '', 'd2', 'dashboard')
        with self.assertLogs('machine.store.own_cards', 'ERROR') as told:
            self.shown()
        self.assertIn('latest_feedback=1', told.output[0])
        self.assertNotIn('Not what', told.output[0])

    def test_opening_a_to_do_that_was_put_out_of_the_way_brings_it_back(self):
        self.moment += dt.timedelta(days=20); timeutil.pin(self.moment)
        self.write("INSERT INTO recap_items(id,week,n,kind,ref,line,data,status) VALUES('s','',1,'still_needed',?,'',?,'open')",
                   self.todos[2], json.dumps({'asked_at': (self.moment - dt.timedelta(days=9)).isoformat()}))
        self.assertTrue(json.loads(self.shown()[self.todos[2]])['still_needed']['folded'])
        self.write("INSERT INTO activity_seen(day,kind,ref) VALUES(?,'opened',?)", self.moment.date().isoformat(), self.todos[2])
        shown, made = self.made()
        self.assertFalse(json.loads(shown[self.todos[2]])['still_needed']['folded'])
        self.assertEqual(made, {self.todos[2]})

    def test_a_list_kept_from_before_a_view_differed_is_not_given_again(self):
        self.config['own_cards'] = 'compare'
        self.shown()
        self.spoil('Wrong')
        self.store.decide(self.todos[1], 'complete', '', 'd2', 'dashboard')
        with self.assertLogs('machine.store.own_cards', 'ERROR'):
            self.shown()
        self.assertEqual(self.made()[1], set(self.todos))

    def test_a_check_is_of_the_whole_list_and_one_to_do_or_a_page_of_done_starts_none(self):
        self.shown(); own_cards.OWN_CARDS.checked = {}
        self.store.decide(self.todos[0], 'other', 'Shorter', 'd1', 'dashboard')
        self.shown(self.todos[:3])
        self.assertIsNone(own_cards.OWN_CARDS.checking)

    def test_a_browser_tab_closed_halfway_is_no_difference(self):
        self.config['own_cards'] = 'compare'
        self.store.tab_look = {'at': 1, 'base': 'x', 'tabs': [1]}
        real = views.ViewsStore._card_views

        def closing(store, db, cards, jobs, *timely):
            real(store, db, cards, jobs, *timely)
            for n, c in enumerate(cards):
                c['browser_open'] = bool(store.tab_look['tabs'])
                if n == 3:
                    store.tab_look['tabs'] = []
            if timely:
                timely[0].update(c['id'] for c in cards)  # as looking at a tab does (timeutil.look)
        with patch.object(views.ViewsStore, '_card_views', closing):
            self.shown()
            self.store.decide(self.todos[1], 'complete', '', 'd2', 'dashboard')
            self.shown()
        self.assertIsNone(own_cards.OWN_CARDS.stopped)

    def test_a_tab_closed_since_excuses_no_view_that_saw_none(self):
        self.config['own_cards'] = 'compare'
        self.store.tab_look = {'at': 1, 'base': 'x', 'tabs': [1]}
        self.shown()
        self.spoil('Wrong')
        self.store.tab_look['tabs'] = []
        self.store.decide(self.todos[1], 'complete', '', 'd2', 'dashboard')
        with self.assertLogs('machine.store.own_cards', 'ERROR'):
            self.shown()

    def test_a_to_do_from_a_meetings_notes_is_the_only_one_made_again_for_the_time(self):
        start, end = self.moment - dt.timedelta(minutes=30), self.moment + dt.timedelta(minutes=30)
        meeting = {'account_id': 'work', 'source_id': 'meeting', 'kind': 'calendar.event', 'occurred_at': start.isoformat(), 'title': 'Board meeting', 'body': 'We agreed on the plan.',
                   'deleted': False, 'metadata': {'end_at': end.isoformat(), 'updated': self.moment.isoformat(), 'status': 'confirmed'}}
        self.store.commit_page('work', {}, [meeting])
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='meeting'").fetchone()[0]
        todo = self.store.suggest('notes', 'Send the plan', 'Agreed in the meeting.', [event])['id']
        self.write("UPDATE suggestions SET source_line='Source: notes from Board meeting' WHERE id=?", todo)
        self.shown()
        self.moment += dt.timedelta(hours=1); timeutil.pin(self.moment)
        shown, made = self.made()
        self.assertEqual((made, shown), ({todo}, self.from_nothing()))

    def test_what_is_kept_has_a_limit(self):
        self.shown()
        with patch.object(own_cards, 'MOST_KEPT', 3):
            self.store.decide(self.todos[0], 'complete', '', 'd1', 'dashboard')
            shown, made = self.made()
        self.assertEqual((made, shown), (set(self.todos), self.from_nothing()))

    def spoil(self, text):
        """A kept view that is wrong, as a table missing from what they are kept by would leave it."""
        for held in own_cards.OWN_CARDS.held.values():
            if 'latest_feedback' in held.cards[self.todos[5]].added:
                held.cards[self.todos[5]].added['latest_feedback'] = text

    def check(self):
        with patch.object(own_cards, 'CHECK_AFTER', 1):
            own_cards.OWN_CARDS.checked = {}
            self.shown()
            while thread := own_cards.OWN_CARDS.checking:
                thread.join(10)
            own_cards.OWN_CARDS.checked = dict.fromkeys((False, True), float('inf'))

    def test_on_is_checked_on_the_side_and_stops_for_the_day_when_one_differs(self):
        self.shown()
        self.store.decide(self.todos[0], 'complete', '', 'd1', 'dashboard')
        self.check()
        self.assertGreater(own_cards.OWN_CARDS.counts['checked'], 0)
        self.assertIsNone(own_cards.OWN_CARDS.stopped)
        self.spoil('Wrong')
        self.store.decide(self.todos[1], 'complete', '', 'd2', 'dashboard')
        with self.assertLogs('machine.store.own_cards', 'ERROR'):
            self.check()
        self.store.decide(self.todos[2], 'complete', '', 'd3', 'dashboard')
        self.shown()
        self.store.decide(self.todos[3], 'complete', '', 'd4', 'dashboard')
        shown, made = self.made()
        self.assertEqual((made, shown), (set(self.todos), self.from_nothing()))  # all, the rest of the day
        self.moment += dt.timedelta(days=1); timeutil.pin(self.moment)
        self.shown(); self.store.decide(self.todos[4], 'complete', '', 'd5', 'dashboard')
        self.assertEqual(self.made()[1], {self.todos[4]})

    def test_what_only_time_changed_is_a_difference_unless_the_view_says_it_looked_at_the_clock(self):
        self.config['own_cards'] = 'compare'
        real = views.ViewsStore._card_views
        for says in (True, False):
            own_cards.OWN_CARDS.clear(); views.CARDS.clear()

            def telling(store, db, cards, jobs, *timely):
                looks = timeutil.looked()
                real(store, db, cards, jobs, *timely)
                self.assertEqual(timeutil.looked(), looks, 'a plain to-do looks at nothing else')
                for c in cards:
                    c['hour'] = timeutil.clock().hour
                    if says and timely:
                        timely[0].add(c['id'])
            with patch.object(views.ViewsStore, '_card_views', telling), patch.object(views, 'CARD_KEEP_S', 10 ** 8):
                self.shown()
                self.moment += dt.timedelta(hours=1); timeutil.pin(self.moment)
                self.store.decide(self.todos[says], 'complete', '', f'd{says}', 'dashboard')
                if says:
                    self.shown()
                else:
                    with self.assertLogs('machine.store.own_cards', 'ERROR') as told:
                        self.shown()
                    self.assertIn('hour=', told.output[0])
            self.assertEqual(own_cards.OWN_CARDS.stopped is None, says)


if __name__ == '__main__':
    unittest.main()
