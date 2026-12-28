"""The one-time look at notes kept from the owner's own messages before private matters were left out (machine/learning/private_out.py): what the
model calls private is set aside with one line and Undo, never with contents in a log or a state row; what the owner kept or
edited stays, a reply that isn't the JSON asked changes nothing, and connected AIs and the team no longer get it."""
import datetime as dt
import json
import re
import types
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.learning import ai_learnings
from machine.learning import loop as learning_loop
from machine.learning import private_out
from machine.learning import team_learnings as tl
import machine.main as machine_main
from machine.store.facts import history_fact

CONFIG = {'accounts': [{'id': 'work', 'email': 'sam@acme.example', 'boundary': 'work:acme'}], 'owner_name': 'Sam Owner'}
NOON = dt.datetime(2026, 12, 28, 12, tzinfo=dt.timezone.utc)


class PrivateOut(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.config = CONFIG
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, CONFIG
        self.n = 0
        self.salary = self.note('Ann earns 4,200 a month.', 'Ann earns 4,200 a month')
        self.rate = self.note('Your rate is 95 an hour.', 'our rate is 95 an hour')
        self.code = self.note('The alarm code is 4471.', 'the alarm code is 4471')

    def note(self, text, quote):
        self.n += 1
        with self.store.connect() as db:
            return history_fact(db, text, False, False, 9000 + self.n, '2026-10-01', quote, 'work', None, 'history:whatsapp')

    def current(self):
        with self.store.connect() as db:
            return {r['id'] for r in db.execute('SELECT id FROM facts WHERE removed_at IS NULL')}

    def says(self, *private):
        def ask(prompt):
            self.prompts.append(prompt)
            return json.dumps({n: 'private' if int(n) in private else 'keep' for n in re.findall(r'"id": (\d+)', prompt)})
        self.prompts = []
        return ask

    def changes(self):
        with self.store.connect() as db:
            return [c for c in learning_loop.recent(db) if c['kind'] == 'private']

    def test_what_is_private_goes_once_with_one_line_and_undo(self):
        self.assertEqual(self.app.fact_ties_run(self.says(self.salary, self.code), private_out), {'removed': 2})
        self.assertEqual(self.current(), {self.rate})
        [change] = self.changes()
        self.assertEqual(change['line'], ['Removed {} notes that were too private', 2])
        with self.store.connect() as db:
            self.assertFalse(private_out.due(db, NOON))
            kept = ' '.join(str(v) for t in ('learning_state', 'learning_changes') for r in db.execute(f'SELECT * FROM {t}') for v in tuple(r))
            self.assertNotIn('4,200', kept)
            self.assertNotIn('4471', kept)
            learning_loop.undo(db, change['id'])
        self.assertEqual(self.current(), {self.salary, self.rate, self.code})

    def test_connected_ais_no_longer_get_them(self):
        with self.store.connect() as db:
            self.assertIn('4,200', json.dumps(ai_learnings.learnings(db, CONFIG['accounts'], 'work', lambda text, origin: text), default=str))
        self.app.fact_ties_run(self.says(self.salary), private_out)
        with self.store.connect() as db:
            self.assertNotIn('4,200', json.dumps(ai_learnings.learnings(db, CONFIG['accounts'], 'work', lambda text, origin: text), default=str))

    def test_a_note_the_owner_kept_is_not_even_read(self):
        with self.store.connect() as db:
            db.execute('UPDATE facts SET kept_at=? WHERE id=?', ('2026-12-01', self.salary))
        self.assertEqual(self.app.fact_ties_run(self.says(self.salary, self.code), private_out), {'removed': 1})
        self.assertNotIn('4,200', ''.join(self.prompts))
        self.assertEqual(self.current(), {self.salary, self.rate})

    def test_a_reply_that_is_not_the_json_asked_changes_nothing_and_stops_after_three(self):
        for _ in range(private_out.TRIES):
            with self.store.connect() as db:
                self.assertTrue(private_out.due(db, NOON))
            self.app.fact_ties_run(lambda prompt: '{"1": "maybe"}', private_out)
        with self.store.connect() as db:
            self.assertFalse(private_out.due(db, NOON))
        self.assertEqual((self.current(), self.changes()), ({self.salary, self.rate, self.code}, []))

    def test_the_brief_no_longer_has_them(self):
        with self.store.connect() as db:
            db.execute("UPDATE facts SET fact_kind='preference'")
        connection = {'id': 'c1', 'name': 'Claude', 'area': 'work', 'messages': False}
        self.app.ai_accounts = lambda connection, area=None: (['work'], 'work')
        self.app.ai_marks, self.app.ai_node_ok, self.app.ai_promise_ok = lambda db, todos: {}, lambda v, want: True, lambda p, want: True
        brief = lambda topic='': self.app.ai_brief_text(dict(connection), topic)  # noqa: E731
        with mock.patch('machine.app.ask_memory.topic_meaning', return_value={}), \
                mock.patch('machine.app.ai_access.ai_access.held', side_effect=lambda db, c, level: c):
            self.assertIn('4,200', brief())
            self.assertIn('4,200', brief('what does Ann earn a month'))
            self.app.fact_ties_run(self.says(self.salary), private_out)
            self.assertNotIn('4,200', brief())
            self.assertNotIn('4,200', brief('what does Ann earn a month'))
            self.assertIn('95 an hour', brief())

    def test_the_export_vectors_and_a_second_reading_leave_them_out(self):
        from machine.export.knowledge import StoreReader
        with self.store.connect() as db:
            db.execute("INSERT INTO fact_vectors(fact_id,model,vector) VALUES(?,'m',x'00')", (self.salary,))
        self.app.fact_ties_run(self.says(self.salary), private_out)
        self.assertNotIn('4,200', json.dumps(StoreReader(self.store, CONFIG).fact_history(), default=str))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM fact_vectors').fetchone()[0], 0)
        self.assertIsNone(self.note('Ann earns 4,200 a month.', 'Ann earns 4,200 a month'))

    # What The Machine team has

    def batch(self, name, status, *notes, carried=()):
        """A batch of two learnings from a run that read these notes, sent or waiting."""
        with self.store.connect() as db:
            tl.ensure(db)
            texts = [db.execute('SELECT text FROM facts WHERE id=?', (n,)).fetchone()[0] for n in notes]
            db.execute("INSERT INTO profile_runs(run_id,kind,status,evidence,started_at,updated_at) VALUES(?,'learnings','ok',?,?,?)",
                       (name, json.dumps({'rows': [{'what': 'fact', 'text': t} for t in texts], 'carried': list(carried), 'personal': False}), '2026-01-01', '2026-01-01'))
            items = [{'n': 1, 'text': name + ' one'}, {'n': 2, 'text': name + ' two'}]
            db.execute('INSERT INTO team_learnings(id,run_id,status,items,created_at,sent) VALUES(?,?,?,?,?,?)',
                       (name, name, status, json.dumps(items), f'2026-12-0{len(name)}', json.dumps({'items': items}) if status == 'sent' else None))

    def withdrawn(self):
        with self.store.connect() as db:
            return {r[0]: sorted((json.loads(r[1] or '{}').get('withdrawn') or {})) for r in db.execute("SELECT id,sent FROM team_learnings WHERE status='sent'")}

    def take_back(self, ok=True):
        def call(method, path, body):
            if not ok:
                raise OSError('away')
            self.assertEqual((path, body['action']), ('/learnings', 'withdraw'))
            return {'ok': True}
        self.app.fleet = types.SimpleNamespace(relay=types.SimpleNamespace(call=call))
        with mock.patch.object(tl, 'team_keys', return_value=({}, 'team')), mock.patch.object(tl.nc, 'seal', return_value='sealed'), \
                mock.patch.object(tl, 'keys_path', return_value=Path(self.store.path).parent / 'learnings.key'):
            return self.app.learnings_take_back()

    def test_what_the_team_got_from_one_is_withdrawn_and_undo_brings_back_only_the_note(self):
        self.batch('a', 'sent', self.salary, self.rate)
        self.batch('bb', 'sent', self.rate)
        self.batch('ccc', 'sent', carried=['a'])  # took over what the first one said
        self.batch('dddd', 'ready', self.salary)
        self.assertEqual(self.take_back(), 0)
        self.app.fact_ties_run(self.says(self.salary), private_out)
        self.assertIsNone(self.take_back(ok=False))  # the Network is away: tried again at a later step
        self.assertEqual(self.withdrawn(), {'a': [], 'bb': [], 'ccc': []})
        self.assertEqual(self.take_back(), 4)
        self.assertEqual(self.withdrawn(), {'a': ['1', '2'], 'bb': [], 'ccc': ['1', '2']})
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT status FROM team_learnings WHERE id='dddd'").fetchone()[0], 'replaced')
            learning_loop.undo(db, self.changes()[0]['id'])
        self.assertIn(self.salary, self.current())
        self.assertEqual((self.take_back(), self.withdrawn()), (0, {'a': ['1', '2'], 'bb': [], 'ccc': ['1', '2']}))
        with self.store.connect() as db:
            said = json.dumps(tl.evidence(db, accounts=CONFIG['accounts'])['rows'])
        self.assertIn('95 an hour', said)
        self.assertNotIn('4,200', said)  # back for the owner, never for the team

    def test_a_run_that_read_one_just_before_makes_no_batch(self):
        self.batch('a', 'sent', self.salary)
        with self.store.connect() as db:
            db.execute('DELETE FROM team_learnings')
            db.execute('UPDATE profile_runs SET draft=?', (json.dumps({'learnings': [{'text': 'State amounts in full when asked'}]}),))
        self.app.fact_ties_run(self.says(self.salary), private_out)
        with self.store.connect() as db:
            self.assertIsNone(tl.finish(db, 'a'))

    def test_a_projects_shared_description_never_rests_on_a_note_from_their_messages(self):
        from machine.projects import about
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(id,name,created_at) VALUES(1,'Office move','2026-10-01')")
            db.execute("UPDATE projects SET about='What it is',about_sources=?,about_by='machine' WHERE id=1", (json.dumps([f'F{self.salary}']),))
            self.assertIsNone(about.shared(db, {'pid': 1}, {}))

    # When it looks

    def test_a_few_notes_go_at_once_but_never_in_the_busy_hours(self):
        with self.store.connect() as db:
            self.assertTrue(private_out.due(db, NOON))
            for hour, minute, may in ((0, 29, True), (0, 30, False), (1, 45, False), (3, 29, False), (3, 30, True)):
                self.assertEqual(private_out.due(db, NOON.replace(hour=hour, minute=minute)), may, (hour, minute))

    def test_more_notes_wait_for_the_machines_own_moment_in_the_first_day(self):
        for n in range(3):
            self.note(f'You write reports on day {n} of the week.', 'reports')
        with self.store.connect() as db, mock.patch.object(private_out.socket, 'gethostname', return_value='one'):
            own = private_out.moment(NOON, 'one')
            self.assertGreater(own, NOON)
            self.assertFalse(private_out.due(db, NOON))
            self.assertFalse(private_out.due(db, own - dt.timedelta(minutes=1)))
            self.assertTrue(private_out.due(db, own))

    def test_the_moments_are_spread_over_the_first_day_outside_the_busy_hours(self):
        for hour in (0, 2, 12, 23):
            seen = NOON.replace(hour=hour)
            spread = [private_out.moment(seen, f'm{n}') for n in range(2000)]
            self.assertTrue(all(seen <= at <= seen + dt.timedelta(hours=28) for at in spread))
            self.assertTrue(all(private_out._after_busy(at) == at for at in spread))
            hours = [at.replace(minute=0, second=0, microsecond=0) for at in spread]
            self.assertLess(max(hours.count(h) for h in set(hours)), 150)  # of 2,000: 95 an hour when even


if __name__ == '__main__':
    unittest.main()
