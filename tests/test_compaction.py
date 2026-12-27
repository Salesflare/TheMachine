"""Compaction of kept run detail (retention.compact, step 20 of keeping experience): tool call bodies older than 90
days on closed to-dos are compressed in place (zlib, then sealed), and an old run's inputs become one row. Lossless:
every reader gets the same bytes back; the owner's deletes (Delete permanently, Work Fleet removal, a deleted to-do or
message) still reach compacted rows; an export reads them as before; open and recent work is never touched; the night
is bounded, waits out 01:30-03:30 and a soak; compact_experience off expands it all again. A temporary sealed store with
made-up data; no model call, no send."""
import datetime as dt
import json
from pathlib import Path
import random
import tempfile
import unittest
import zoneinfo

from pinned import pinned
import test_graph as tg
import test_kept_experience as tke

import machine.main as machine_main
from machine.export import inventory
from machine import message_seal
from machine.runs import preparation_state
import retention
from machine.runs import run_record
from machine.runs import run_stamp
from machine import work_removal

NOW = dt.datetime(2026, 11, 28, 4, 0, tzinfo=dt.timezone.utc)
OLD = (NOW - dt.timedelta(days=120)).isoformat()
NEW = (NOW - dt.timedelta(days=10)).isoformat()
ZONE = zoneinfo.ZoneInfo('UTC')
WORDS = ('quote invoice meeting project delivery pricing contract renewal schedule agenda report summary update '
         'customer supplier order shipment payment reminder follow review draft budget forecast plan team').split()


def page(rng, size):
    """Made-up text like a page or a command's output: words, numbers, links and markup."""
    out = []
    while sum(map(len, out)) < size:
        out.append(rng.choice(('<div class="row">', '<a href="https://example.com/p/%d">' % rng.randint(1, 999), '</div>', '\n'))
                   if rng.random() < 0.15 else ' '.join(rng.choice(WORDS) for _ in range(rng.randint(3, 9))) + (' %d.' % rng.randint(1, 10 ** 5)))
    return ''.join(out)


def call(rng, n):
    """A tool call as the journal stores it: params and result as JSON text."""
    tool = ('browser', 'exec', 'web_search', 'assistant_signals')[n % 4]
    params = {'action': 'snapshot', 'targetId': 'tab-%d' % n, 'note': page(rng, 300)} if tool == 'browser' else {'command': 'grep -r %s .' % rng.choice(WORDS)}
    result = {'ok': True, 'text': page(rng, rng.choice((800, 3000, 12000)))} if n % 7 else None
    return tool, json.dumps(params), json.dumps(result) if result else None


def seed_calls(store, job, card, at, count=8, status='completed', finished=True, seed=1):
    rng = random.Random(seed)
    with store.connect() as db:
        if not db.execute('SELECT 1 FROM suggestions WHERE id=?', (card,)).fetchone():
            tke.todo(db, card, at, status=status)
        db.execute('INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at) VALUES(?,?,?,?,?,?)',
                   (job, card, job, 'ok' if finished else 'running', at, at if finished else None))
        for n in range(count):
            tool, params, result = call(rng, n)
            db.execute('INSERT INTO preparation_calls(job_id,call_id,tool,params,result,started_at,finished_at) VALUES(?,?,?,?,?,?,?)',
                       (job, 'c%d' % n, tool, params, result, at, at))


def seed_inputs(db, run, card, at, events=(), parts=()):
    run_record.open_run(db, run, 'preparation', at, suggestion_id=card)
    run_record.open_attempt(db, run, at)
    db.execute("UPDATE runs SET status='ok',finished_at=? WHERE id=?", (at, run))
    run_record.add_input(db, run, 'prompt', 'start', at, 'ab12cd34ef56ab78', chars=5120)
    for name in ('base', 'todo', 'tail'):
        run_record.add_input(db, run, 'prompt_part', name, at, 'f00d%012d' % len(name), chars=300)
    for name, text in parts:
        run_record.add_input(db, run, 'instructions', name, at, run_stamp.keep_part(db, name, text, at), chars=len(text))
    run_record.add_input(db, run, 'todo', card, at, suggestion_id=card)
    for event in events:
        run_record.add_input(db, run, 'event', event, at, 3, 'todo', event, card)


def raw(store, sql, *params):
    with store.connect() as db:
        cursor = db.cursor()
        cursor.row_factory = None
        return cursor.execute(sql, params).fetchall()


def big(store):
    """Sealed bodies long enough to compact (COMPACT_MIN), not compacted yet."""
    return sum(1 for row in raw(store, 'SELECT params,result FROM preparation_calls') for v in row
               if message_seal.is_sealed(v) and not message_seal.is_packed(v) and len(v) >= retention.COMPACT_MIN)


def opened(store, sql, *params):
    with store.connect() as db:
        return [tuple(r) for r in db.execute(sql, params)]


class Sealed(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path, protect=True)
        self.assertTrue(self.store.protected)
        clock = pinned(NOW)
        clock.__enter__()
        self.addCleanup(clock.__exit__, None, None, None)

    def compact(self, config=None, **caps):
        return retention.compact(self.store.connect, NOW, config, **caps)


class Calls(Sealed):
    def test_an_old_closed_call_reads_back_byte_for_byte(self):
        seed_calls(self.store, 'old', 'card-old', OLD, count=40)
        before = opened(self.store, 'SELECT rowid,params,result,error FROM preparation_calls ORDER BY rowid')
        sizes = raw(self.store, 'SELECT sum(length(params)+coalesce(length(result),0)) FROM preparation_calls')[0][0]
        found = big(self.store)
        self.assertGreater(found, 30)
        self.assertEqual(self.compact()['calls'], found)
        self.assertEqual(big(self.store), 0)
        self.assertEqual(opened(self.store, 'SELECT rowid,params,result,error FROM preparation_calls ORDER BY rowid'), before)
        after = raw(self.store, 'SELECT sum(length(params)+coalesce(length(result),0)) FROM preparation_calls')[0][0]
        self.assertLess(after, sizes * 0.5)
        # byte for byte, below the reader too: the opened bytes are the bytes written
        with self.store.connect() as db:
            for (rowid, params), (_, want, _, _) in zip(raw(self.store, 'SELECT rowid,params FROM preparation_calls ORDER BY rowid'), before):
                self.assertEqual(db.sealer.open(params).encode(), want.encode())
        self.assertEqual(self.compact()['calls'], 0)  # a second night finds nothing more

    def test_a_continuation_reads_the_compacted_history_as_before(self):
        seed_calls(self.store, 'old', 'card-old', OLD, count=6, status='pending')
        with self.store.connect() as db:
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('next','card-old','next','running',?)", (NEW,))
            want = [preparation_state.history(db, 'next', 0, preparation_state.call_ref({'job_id': 'old', 'call_id': f'c{n}'})) for n in range(6)]
        with self.store.connect() as db:  # compacted as if its to-do were closed, then reopened
            ids = [r[0] for r in db.execute('SELECT rowid FROM preparation_calls')]
            self.assertGreater(preparation_state.compact_calls(db, json.dumps(ids), retention.COMPACT_MIN), 0)
            got = [preparation_state.history(db, 'next', 0, preparation_state.call_ref({'job_id': 'old', 'call_id': f'c{n}'})) for n in range(6)]
        self.assertEqual(got, want)

    def test_open_recent_and_running_work_is_left_alone(self):
        seed_calls(self.store, 'open', 'card-open', OLD, status='pending', seed=2)  # the to-do is still open
        seed_calls(self.store, 'recent', 'card-recent', NEW, seed=3)  # 10 days old
        seed_calls(self.store, 'going', 'card-going', OLD, finished=False, seed=4)  # its run never ended
        seed_calls(self.store, 'old', 'card-old', OLD, seed=5)
        self.compact()
        packed = {job for job, params, result in raw(self.store, 'SELECT job_id,params,result FROM preparation_calls')
                  if message_seal.is_packed(params) or message_seal.is_packed(result)}
        self.assertEqual(packed, {'old'})

    def test_a_plain_database_stays_plain(self):
        store = machine_main.Store(self.path.with_name('plain.sqlite'))
        self.assertFalse(store.protected)
        seed_calls(store, 'old', 'card-old', OLD)
        before = raw(store, 'SELECT params,result FROM preparation_calls')
        self.assertEqual(retention.compact(store.connect, NOW)['calls'], 0)
        self.assertEqual(raw(store, 'SELECT params,result FROM preparation_calls'), before)

    def test_the_night_is_bounded_and_the_next_one_goes_on(self):
        for n in range(5):
            seed_calls(self.store, f'old{n}', f'card-{n}', OLD, count=50, seed=n)
        report = self.compact(cap_rows=120)
        left = lambda: sum(1 for p, r in raw(self.store, 'SELECT params,result FROM preparation_calls')
                           if (len(p) >= retention.COMPACT_MIN and not message_seal.is_packed(p)) or (r and len(r) >= retention.COMPACT_MIN and not message_seal.is_packed(r)))
        self.assertLessEqual(report['calls'], 240)  # 120 rows at most, two bodies each
        self.assertGreater(left(), 0)
        for _ in range(3):
            self.compact(cap_rows=120)
        self.assertEqual(left(), 0)

    def test_the_owner_turning_it_off_expands_everything_back(self):
        seed_calls(self.store, 'old', 'card-old', OLD, count=20)
        before = raw(self.store, 'SELECT rowid,length(params),length(result) FROM preparation_calls ORDER BY rowid')
        want = opened(self.store, 'SELECT params,result FROM preparation_calls ORDER BY rowid')
        self.compact()
        self.assertGreater(self.compact({retention.COMPACT_FLAG: False})['calls'], 0)
        values = raw(self.store, 'SELECT params,result FROM preparation_calls')
        self.assertFalse(any(message_seal.is_packed(v) for row in values for v in row))
        self.assertTrue(all(message_seal.is_sealed(p) for p, _ in values))  # sealed as before, as an older release reads it
        self.assertEqual(raw(self.store, 'SELECT rowid,length(params),length(result) FROM preparation_calls ORDER BY rowid'), before)
        self.assertEqual(opened(self.store, 'SELECT params,result FROM preparation_calls ORDER BY rowid'), want)

    def test_an_export_reads_the_compacted_rows_as_before(self):
        seed_calls(self.store, 'old', 'card-old', OLD, count=12)
        with self.store.connect() as db:
            seed_inputs(db, 'run-old', 'card-old', OLD, events=range(1, 9))

        key = message_seal.load_key(self.path)

        def exported():  # as the export reads a database: its own read-only connection with the key
            db = inventory.connect(self.path, key)
            try:
                return [list(inventory.rows(db, 'preparation_calls')), inventory.digest(db, 'preparation_calls'), run_record.inputs(db, 'run-old')]
            finally:
                db.close()
        want = exported()
        self.compact()
        self.assertEqual(exported(), want)

    def test_message_protection_turned_off_opens_compacted_rows_to_their_text(self):
        seed_calls(self.store, 'old', 'card-old', OLD, count=10)
        want = opened(self.store, 'SELECT params,result FROM preparation_calls ORDER BY rowid')
        self.compact()
        store = machine_main.Store(self.path, protect=False)
        self.assertEqual(raw(store, 'SELECT params,result FROM preparation_calls ORDER BY rowid'), want)


class Inputs(Sealed):
    PARTS = (('rules', 'Be brief. ' * 40), ('voice', 'Write as the owner does. ' * 30))

    def test_an_old_run_packs_to_one_row_and_reads_back_the_same(self):
        with self.store.connect() as db:
            tke.todo(db, 'card-old', OLD)
            seed_inputs(db, 'run-old', 'card-old', OLD, events=range(1, 30), parts=self.PARTS)
            want_rows = run_record.input_rows(db, 'run-old')
            want = run_record.inputs(db, 'run-old')
            want_stamp = run_stamp.resolve(db, 'run-old', 1)
            before = db.execute('SELECT count(*) FROM run_inputs').fetchone()[0]
        self.assertEqual(self.compact()['runs'], 1)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM run_inputs').fetchone()[0], 1)
            self.assertEqual(before, len(want_rows))
            self.assertEqual(run_record.input_rows(db, 'run-old'), want_rows)
            self.assertEqual(run_record.inputs(db, 'run-old'), want)
            self.assertEqual(len(want_stamp['instructions']), 2)
            self.assertEqual(run_stamp.resolve(db, 'run-old', 1), want_stamp)
            self.assertEqual(run_record.unpack(db, ['run-old']), len(want_rows))  # back to its rows, with their ids
            self.assertEqual([dict(r) for r in db.execute(f"SELECT {','.join(run_record.PACK_COLUMNS)} FROM run_inputs ORDER BY id")], want_rows)
        self.compact()
        self.assertEqual(self.compact()['runs'], 0)  # nothing more the next night

    def test_the_prompt_parts_a_packed_run_names_stay(self):
        with self.store.connect() as db:
            tke.todo(db, 'card-old', OLD)
            seed_inputs(db, 'run-old', 'card-old', OLD, events=(1, 2), parts=self.PARTS)
        self.compact()
        self.assertEqual(run_stamp.nightly(self.store.connect), 0)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM prompt_parts').fetchone()[0], 2)
            run_record.forget_runs(db, ['run-old'])
        self.assertEqual(run_stamp.nightly(self.store.connect), 2)  # no run names them any more

    def test_open_recent_and_small_runs_stay_as_they_are(self):
        with self.store.connect() as db:
            tke.todo(db, 'card-open', OLD, status='pending')
            seed_inputs(db, 'run-open', 'card-open', OLD, events=(1, 2))
            tke.todo(db, 'card-new', NEW)
            seed_inputs(db, 'run-new', 'card-new', NEW, events=(1, 2))
            run_record.open_run(db, 'run-small', 'review', OLD)
            db.execute("UPDATE runs SET status='ok',finished_at=? WHERE id='run-small'", (OLD,))
            run_record.add_input(db, 'run-small', 'prompt', 'start', OLD, 'ab', chars=1)
        self.assertEqual(self.compact()['runs'], 0)
        self.assertEqual(raw(self.store, "SELECT count(*) FROM run_inputs WHERE kind='packed'")[0][0], 0)

    def test_deletes_reach_a_packed_run(self):
        with self.store.connect() as db:
            tke.todo(db, 'card-old', OLD)
            seed_inputs(db, 'run-old', 'card-old', OLD, events=(11, 12, 13))
            tke.todo(db, 'card-gone', OLD)
            seed_inputs(db, 'run-gone', 'card-gone', OLD, events=(21,))
        self.compact()
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM run_inputs WHERE kind='packed'").fetchone()[0], 2)
            run_record.forget_events(db, [12])  # a deleted message: its link goes, the rest of the run stays
            rows = run_record.input_rows(db, 'run-old')
            self.assertEqual(sorted(r['event_id'] for r in rows if r['kind'] == 'event'), [11, 13])
            self.assertNotIn('12', json.dumps([list(r) for r in db.execute('SELECT ref,event_id FROM run_inputs')]))
            run_record.forget_todos(db, ['card-gone'])  # a deleted to-do: its run goes whole
            self.assertEqual(run_record.input_rows(db, 'run-gone'), [])
            self.assertEqual(db.execute("SELECT count(*) FROM run_inputs WHERE suggestion_id='card-gone'").fetchone()[0], 0)
        self.assertEqual(self.compact()['runs'], 1)  # run-old packs again the next night


def old_text(text):
    """A body long enough to be compacted (COMPACT_MIN), that still holds the text the deletes look for."""
    return text + '. ' + page(random.Random(text), 1200)


class DeletePermanently(unittest.TestCase):
    """Delete permanently reaches compacted tool calls as it reaches plain ones: the same rows go, the same stay."""
    add, build, ids = tg.Graph.add, tg.Graph.build, tg.Graph.ids

    def setUp(self):
        tg.Graph.setUp(self)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite', protect=True)
        self.app.store = self.store
        self.app.config = tg.CONFIG
        self.app.graph_later = lambda: None

    def test_nothing_about_them_is_left_in_a_compacted_call(self):
        lee = tg.mail(3, 'Lee Parker <lee@globex.com>', 'sam@acme.com', title='Quote')
        self.add(lee)
        self.build()
        at = tg.NOW.isoformat()
        tke.seed(self.store, 'named', at, text=old_text('Lee Parker asked for the quote'))
        tke.seed(self.store, 'other', at, text=old_text('Ann asked for the quote'))
        with self.store.connect() as db:
            lee_id = self.ids([lee['source_id']])[0]
            tke.todo(db, 'card-about', at, [lee_id], title='Reply to Lee')
            tke._seed_calls(db, 'about', at, 'card-about', lee_id, 0, old_text('Hi Lee, the quote is attached'))
            seed_inputs(db, 'run-lee', 'card-about', at, events=(lee_id, lee_id + 100))
        later = tg.NOW + dt.timedelta(days=100)
        report = retention.compact(self.store.connect, later)
        self.assertEqual((report['calls'], report['runs']), (3, 1))  # named, other and about; the run of the to-do about them
        self.assertEqual(sum(message_seal.is_packed(p) for (p,) in raw(self.store, 'SELECT params FROM preparation_calls')), 3)
        self.app.delete_person('email:lee@globex.com', workspace=Path(self.temp.name) / 'workspace')
        with self.store.connect() as db:
            left = {r[0] for r in db.execute('SELECT job_id FROM preparation_calls')}
            self.assertEqual(left, {'job-other'})
            texts = ' '.join(str(r[0]) for r in db.execute('SELECT params FROM preparation_calls'))
            self.assertIn('Ann asked', texts)
            for needle in ('lee@globex.com', 'Lee Parker'):
                self.assertNotIn(needle, texts)
            self.assertNotIn(lee_id, [r['event_id'] for r in run_record.input_rows(db, 'run-lee')])


class WorkFleetRemoval(unittest.TestCase):
    """Leaving a Work Fleet takes compacted tool calls and packed runs of the company's to-dos; personal ones stay."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path, protect=True)
        self.config = {'database': str(self.path), 'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'sam@acme.com'},
                                                                {'id': 'home', 'service': 'gmail', 'email': 'sam@home.example'}]}

    def test_nothing_of_the_company_is_left_compacted(self):
        tke.seed(self.store, 'work', OLD, account='work', text=old_text('A work page'))
        tke.seed(self.store, 'home', (NOW - dt.timedelta(days=121)).isoformat(), account='home', text=old_text('A personal page'))
        with self.store.connect() as db:
            for key in ('work', 'home'):
                event = db.execute('SELECT id FROM events WHERE source_id=?', ('src-' + key,)).fetchone()[0]
                run_record.add_input(db, 'job-' + key, 'prompt', 'start', OLD, 'ab12', chars=10)
                db.execute("UPDATE runs SET status='ok',finished_at=? WHERE id=?", (OLD, 'job-' + key))
        report = retention.compact(self.store.connect, NOW)
        self.assertEqual((report['calls'], report['runs']), (2, 2))
        work_removal.purge(self.config, ['work'], self.store)
        self.assertEqual(tke.left(self.store, 'work'), dict.fromkeys(tke.KEPT, 0))
        home = tke.left(self.store, 'home')
        self.assertEqual((home['preparation_calls'], home['run_turns']), (1, 1))
        with self.store.connect() as db:
            self.assertEqual(len(run_record.input_rows(db, 'job-home')), 3)
            self.assertIn('A personal page', db.execute("SELECT params FROM preparation_calls WHERE job_id='job-home'").fetchone()[0])


class Night(Sealed):
    def night(self, at, config=None):
        retention.run(self.store.connect, str(self.path), now=at, rotate=False, busy=0, config=config or {})

    def test_it_waits_out_the_window_and_a_soak_then_runs_once_a_night(self):
        seed_calls(self.store, 'old', 'card-old', OLD)
        found = big(self.store)
        at = NOW.replace(hour=3, minute=0)
        self.night(at)
        tick = lambda when, config=None: retention.compact_tick(self.store.connect, when, ZONE, config)
        self.assertIsNone(tick(at.replace(minute=20)))  # 03:20: the window
        self.assertEqual(tick(at.replace(minute=30)), 'soak')  # 03:30: the first night only notes the date
        self.assertIsNone(tick(at.replace(minute=40)))  # once a night
        for day in range(1, 8):
            self.night(at + dt.timedelta(days=day))
            done = tick(at + dt.timedelta(days=day, minutes=30))
        self.assertEqual(done['calls'], found)  # seven days on: compacted, in that night's report
        self.assertEqual(big(self.store), 0)
        with self.store.connect() as db:
            last = json.loads(db.execute('SELECT report FROM retention_runs ORDER BY at DESC LIMIT 1').fetchone()[0])
        self.assertEqual(last['compaction'], done)

    def test_with_it_off_it_expands_without_waiting_for_the_soak(self):
        seed_calls(self.store, 'old', 'card-old', OLD)
        found = big(self.store)
        self.compact()
        at = NOW.replace(hour=4, minute=0)
        self.night(at)
        done = retention.compact_tick(self.store.connect, at.replace(minute=10), ZONE, {retention.COMPACT_FLAG: False})
        self.assertEqual(done['calls'], found)
        self.assertFalse(any(message_seal.is_packed(v) for row in raw(self.store, 'SELECT params,result FROM preparation_calls') for v in row))


if __name__ == '__main__':
    unittest.main()
