"""One import of the past (machine/runs/run_import.py): a to-do's runs and signal reviews from before The Machine kept its own record
get their start, the replies the chat shows and the model of each try from OpenClaw's store, read-only; missing is
labeled, never invented; no hidden reasoning; deletes made before the import win; twice gives the same rows; bounded
batches. OpenClaw's store is a made-up one in a temporary folder (its agent database, archives and transcript files).
No model call, no send."""
import contextlib
import datetime as dt
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import threading
import unittest
from unittest.mock import patch

try:  # OpenClaw packs some archives and files with zstd; Python has it from 3.14
    from compression import zstd
except ImportError:
    zstd = None

from machine.graph import core as graph
import machine.main as machine_main
from machine.runs import run_import
from machine.runs import run_record
import timeutil

KEY = run_record.SESSIONS['preparation']


class Rig(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Quote', 'body': 'Please send the quote.', 'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('task', 'Send the quote', 'I can draft this.', [1])['id']
        self.agent = self.dir / 'agents' / 'main' / 'agent'
        self.sessions = self.dir / 'agents' / 'main' / 'sessions'
        self.agent.mkdir(parents=True)
        self.sessions.mkdir()
        self.db_path = self.agent / 'openclaw-agent.sqlite'
        self.config = {'accounts': [], 'agent_db': str(self.db_path)}
        self.now = timeutil.now()
        self.then = (dt.datetime.fromisoformat(self.now) - dt.timedelta(days=3)).isoformat()

    def past(self, job, session=None, status='ok', sid=None, started=None):
        """A to-do run from before own_transcript: only preparation_runs knows it."""
        started = started or self.then
        finished = (dt.datetime.fromisoformat(started) + dt.timedelta(minutes=2)).isoformat()
        with self.store.connect() as db:
            db.execute('INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at,finished_at) VALUES(?,?,?,?,?,?)',
                       (job, sid or self.sid, session or job, status, started, finished))

    def review(self, run_id, started=None):
        started = started or self.then
        with self.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES(?,'ok',?,?,?)", (run_id, started, started, started))

    def messages(self, job, prompt='Prepare the to-do: send the quote to the buyer.', reply='The draft is ready.', model='gpt-made-up', named=True):
        meta = {'__openclaw': {'runId': job}} if named else {}
        return [{'role': 'user', 'content': [{'type': 'text', 'text': prompt}], 'timestamp': 1_800_000_000_000},
                {'role': 'assistant', 'provider': 'openai-codex', 'model': model, 'usage': {'input': 1200, 'output': 80}, 'timestamp': 1_800_000_001_000,
                 'content': [{'type': 'thinking', 'thinking': 'HIDDEN PLAN: weigh the options first'},
                             {'type': 'toolCall', 'name': 'assistant_signals', 'arguments': {'action': 'search'}}], **meta},
                {'role': 'toolResult', 'content': [{'type': 'text', 'text': 'A TOOL RESULT'}], **meta},
                {'role': 'assistant', 'provider': 'openai-codex', 'model': model, 'usage': {'input': 1500, 'output': 40}, 'timestamp': 1_800_000_002_000,
                 'content': [{'type': 'text', 'text': reply}], **meta}]

    @staticmethod
    def lines(messages):
        return '\n'.join([json.dumps({'type': 'session', 'version': 3})] + [json.dumps({'type': 'message', 'message': m}) for m in messages]) + '\n'

    def openclaw(self):
        db = contextlib.closing(sqlite3.connect(self.db_path))
        return db

    def live(self, key, messages, session_id=None):
        """A session window and its events, the way OpenClaw's agent database keeps them."""
        session_id = session_id or 'w-' + key[-8:]
        with self.openclaw() as db:
            db.execute('CREATE TABLE IF NOT EXISTS session_windows(session_id TEXT PRIMARY KEY,session_key TEXT,created_at INTEGER)')
            db.execute('CREATE TABLE IF NOT EXISTS transcript_events(session_id TEXT,seq INTEGER,event_json TEXT,event_zstd BLOB,message_role TEXT)')
            db.execute('INSERT INTO session_windows VALUES(?,?,1)', (session_id, key))
            for n, message in enumerate(messages):
                db.execute('INSERT INTO transcript_events VALUES(?,?,?,NULL,?)', (session_id, n, json.dumps({'type': 'message', 'message': message}), message['role']))
            db.commit()
        return session_id

    def archive(self, key, messages, session_id, packed=False):
        """A transcript OpenClaw archived in its database at a reset."""
        data = self.lines(messages).encode()
        with self.openclaw() as db:
            db.execute('CREATE TABLE IF NOT EXISTS session_transcript_archives(session_id TEXT,generation INTEGER,session_key TEXT,reason TEXT,'
                       'encoding TEXT,archive_blob BLOB,archive_name TEXT,created_at INTEGER,published_at INTEGER)')
            db.execute("INSERT INTO session_transcript_archives VALUES(?,1,?,'reset',?,?,?,1,NULL)",
                       (session_id, key, 'zstd' if packed else 'identity', zstd.compress(data) if packed else data, session_id + '.jsonl.reset.x'))
            db.commit()

    def cold(self, key, messages, storage='file', packed=True, damage=False):
        """A window OpenClaw moved to cold storage: its events stay in transcript_events without bodies (the session
        header keeps its own), and the archive holds them as OpenClaw writes it, a header then one row per kind."""
        session_id = 'c-' + key[-8:]
        header = {'type': 'session', 'version': 3}
        events = [header] + [{'type': 'message', 'message': m} for m in messages]
        lines = [{'kind': 'header', 'version': 1, 'sessionId': session_id, 'generation': 'g1'}]
        lines += [{'kind': 'event', 'row': {'seq': n, 'event_json': json.dumps(e), 'created_at': n}} for n, e in enumerate(events)]
        lines += [{'kind': 'identity', 'row': {'seq': n, 'event_id': f'e{n}', 'event_type': e['type']}} for n, e in enumerate(events)]
        data = ('\n'.join(json.dumps(line) for line in lines) + '\n').encode()
        data = zstd.compress(data) if packed else data
        digest = hashlib.sha256(data).hexdigest()
        name = digest + ('.jsonl.zst' if packed else '.jsonl')
        if damage:
            data = data[:-3] + b'xyz'
        with self.openclaw() as db:
            db.execute('CREATE TABLE IF NOT EXISTS session_windows(session_id TEXT PRIMARY KEY,session_key TEXT,created_at INTEGER)')
            db.execute('CREATE TABLE IF NOT EXISTS transcript_events(session_id TEXT,seq INTEGER,event_json TEXT,event_zstd BLOB,message_role TEXT)')
            db.execute('CREATE TABLE IF NOT EXISTS session_transcript_cold_archives(session_id TEXT PRIMARY KEY,generation TEXT,archive_name TEXT,'
                       'archive_sha256 TEXT,event_count INTEGER,raw_bytes INTEGER,archive_bytes INTEGER,last_seq INTEGER,archived_at INTEGER,'
                       'storage TEXT,archive_blob BLOB)')
            db.execute('INSERT INTO session_windows VALUES(?,?,1)', (session_id, key))
            for n, event in enumerate(events):
                db.execute('INSERT INTO transcript_events VALUES(?,?,?,NULL,?)', (session_id, n, json.dumps(event) if n == 0 else None,
                                                                                  (event.get('message') or {}).get('role')))
            db.execute("INSERT INTO session_transcript_cold_archives VALUES(?,'g1',?,?,?,?,?,?,1,?,?)",
                       (session_id, name, digest, len(events), len(data), len(data), len(events) - 1, storage, data if storage == 'sqlite' else None))
            db.commit()
        if storage == 'file':
            (self.sessions / 'cold').mkdir(exist_ok=True)
            (self.sessions / 'cold' / name).write_bytes(data)
        return session_id

    def imports(self, **more):
        return run_import.run(self.store, self.config, now=self.now, pause=0, **more)

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute(sql, args)]

    def one(self, sql, *args):
        with self.store.connect() as db:
            return db.execute(sql, args).fetchone()[0]

    def everything(self):
        return self.rows('SELECT * FROM runs ORDER BY id') + self.rows('SELECT * FROM run_attempts ORDER BY run_id,attempt') + \
            self.rows('SELECT * FROM run_turns ORDER BY id') + self.rows('SELECT * FROM run_inputs ORDER BY id') + self.rows('SELECT * FROM run_imports ORDER BY run_id')


class ImportTests(Rig):
    def test_a_past_run_gets_its_start_its_replies_and_its_model_and_twice_is_the_same(self):
        self.past('job-1')
        self.live(KEY + 'job-1', self.messages('job-1'))
        self.assertEqual(self.imports()['state'], 'done')
        self.assertEqual(self.rows("SELECT role,text,source,gap,ref FROM run_turns WHERE run_id='job-1' ORDER BY id"), [
            {'role': 'start', 'text': 'Prepare the to-do: send the quote to the buyer.', 'source': 'import', 'gap': '', 'ref': 'start'},
            {'role': 'reply', 'text': 'The draft is ready.', 'source': 'import', 'gap': '', 'ref': 'history:0'}])
        self.assertEqual(self.rows("SELECT provider,model,basis,tokens_in,tokens_out FROM run_attempts WHERE run_id='job-1'"), [
            {'provider': 'openai-codex', 'model': 'gpt-made-up', 'basis': 'reported', 'tokens_in': 2700, 'tokens_out': 120}])
        self.assertEqual(self.rows("SELECT kind,session_key,suggestion_id,status FROM runs"), [
            {'kind': 'preparation', 'session_key': KEY + 'job-1', 'suggestion_id': self.sid, 'status': 'ok'}])
        self.assertEqual(self.rows('SELECT run_id,kind,found,turns FROM run_imports'), [{'run_id': 'job-1', 'kind': 'preparation', 'found': 'live', 'turns': 2}])
        stored = json.dumps(self.everything())
        for hidden in ('HIDDEN PLAN', 'A TOOL RESULT'):
            self.assertNotIn(hidden, stored)
        with self.store.connect() as db:  # the chat reads it back from these rows alone
            self.assertEqual([(t['role'], t['text']) for t in run_record.conversation(db, self.sid)], [('reply', 'The draft is ready.')])
        before = self.everything()
        with self.store.connect() as db:  # the pass again, as if it never ended
            db.execute("DELETE FROM store_fixes WHERE name=?", (run_import.NAME,))
            db.execute('DELETE FROM run_imports')
        self.assertEqual(self.imports()['state'], 'done')
        after = self.everything()
        strip = lambda rows: [{k: v for k, v in r.items() if k not in ('at', 'turns', 'found')} for r in rows]
        self.assertEqual(strip(after), strip(before))  # no turn, try or input twice
        self.assertIsNone(self.imports())  # over: never again

    def test_runs_in_one_session_each_get_their_own_and_a_fallback_is_a_second_try(self):
        self.past('job-1', 'job-1')
        self.past('job-2', 'job-1', started=(dt.datetime.fromisoformat(self.then) + dt.timedelta(hours=1)).isoformat())
        second = self.messages('job-2', 'Prepare again: the buyer asked for a discount.', 'Here is the new draft.')
        second[-1]['model'] = 'gpt-fallback'
        self.live(KEY + 'job-1', self.messages('job-1') + second)
        self.imports()
        self.assertEqual(self.rows("SELECT run_id,role,text FROM run_turns ORDER BY run_id,id"), [
            {'run_id': 'job-1', 'role': 'start', 'text': 'Prepare the to-do: send the quote to the buyer.'},
            {'run_id': 'job-1', 'role': 'reply', 'text': 'The draft is ready.'},
            {'run_id': 'job-2', 'role': 'start', 'text': 'Prepare again: the buyer asked for a discount.'},
            {'run_id': 'job-2', 'role': 'reply', 'text': 'Here is the new draft.'}])
        self.assertEqual([(r['run_id'], r['attempt'], r['model']) for r in self.rows('SELECT * FROM run_attempts ORDER BY run_id,attempt')],
                         [('job-1', 1, 'gpt-made-up'), ('job-2', 1, 'gpt-made-up'), ('job-2', 2, 'gpt-fallback')])

    def test_missing_is_labeled_never_invented(self):
        self.past('job-none')  # nothing of its session anywhere
        self.past('job-other', 'shared')  # its session holds another run's messages only
        self.past('job-mine', 'shared', started=(dt.datetime.fromisoformat(self.then) + dt.timedelta(hours=1)).isoformat())
        self.live(KEY + 'shared', self.messages('job-mine'))
        self.past('job-headless')  # found, but the prompt that started it is not there
        self.live(KEY + 'job-headless', self.messages('job-headless')[1:])
        self.imports()
        self.assertEqual({r['run_id']: r['found'] for r in self.rows('SELECT * FROM run_imports')},
                         {'job-none': 'none', 'job-other': 'unmatched', 'job-mine': 'live', 'job-headless': 'live'})
        self.assertEqual(self.one("SELECT count(*) FROM runs WHERE id IN ('job-none','job-other')"), 0)  # no rows of their own
        self.assertEqual(self.rows("SELECT text,gap FROM run_turns WHERE run_id='job-headless' AND role='start'"), [{'text': None, 'gap': 'not_captured'}])
        self.assertEqual(self.rows("SELECT asked_model,provider FROM run_attempts WHERE run_id='job-headless'"), [{'asked_model': 'unknown', 'provider': 'openai-codex'}])

    def test_an_older_store_that_names_no_run_is_used_only_for_a_session_of_one_run(self):
        self.past('job-1')
        self.live(KEY + 'job-1', self.messages('job-1', named=False))
        self.past('job-2', 'two')
        self.past('job-3', 'two', started=(dt.datetime.fromisoformat(self.then) + dt.timedelta(hours=1)).isoformat())
        self.live(KEY + 'two', self.messages('job-x', named=False))
        self.imports()
        self.assertEqual(self.rows("SELECT run_id,role FROM run_turns ORDER BY id"), [{'run_id': 'job-1', 'role': 'start'}, {'run_id': 'job-1', 'role': 'reply'}])
        self.assertEqual({r['run_id']: r['found'] for r in self.rows('SELECT * FROM run_imports')}, {'job-1': 'live', 'job-2': 'unmatched', 'job-3': 'unmatched'})

    def test_archives_and_transcript_files_are_read_and_left_as_they_were(self):
        self.past('job-a')
        self.live(KEY + 'other', [])  # the database is there; this run's session went to an archive at a reset
        self.archive(KEY + 'job-a', self.messages('job-a', reply='From the archive.'), 'sess-a')
        self.past('job-f', started=(dt.datetime.fromisoformat(self.then) + dt.timedelta(hours=1)).isoformat())
        (self.sessions / 'sessions.json').write_text(json.dumps({KEY + 'job-f': {'sessionId': 'sess-f'}}))
        (self.sessions / 'sess-f.jsonl.deleted.2026-11-01T10-00-00.000Z').write_text(self.lines(self.messages('job-f', reply='From the file.')))
        (self.sessions / 'unrelated.jsonl').write_text('{"type":"message","message":{"role":"assistant","content":"NOT THIS ONE"}}\n')
        files = {p.name: p.read_bytes() for p in self.sessions.iterdir()}
        with self.openclaw() as db:
            agent = db.execute('SELECT count(*) FROM session_transcript_archives').fetchone()
        self.imports()
        self.assertEqual({r['run_id']: r['found'] for r in self.rows('SELECT * FROM run_imports')}, {'job-a': 'archive', 'job-f': 'file'})
        self.assertEqual(self.rows("SELECT run_id,text FROM run_turns WHERE role='reply' ORDER BY run_id"),
                         [{'run_id': 'job-a', 'text': 'From the archive.'}, {'run_id': 'job-f', 'text': 'From the file.'}])
        self.assertEqual({p.name: p.read_bytes() for p in self.sessions.iterdir()}, files)  # nothing written, moved or deleted
        with self.openclaw() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM session_transcript_archives').fetchone(), agent)

    @unittest.skipIf(zstd is None, 'zstd comes with Python 3.14')
    def test_packed_archives_and_files_are_read(self):
        self.past('job-a')
        self.archive(KEY + 'job-a', self.messages('job-a', reply='Packed in the database.'), 'sess-a', packed=True)
        self.past('job-f', started=(dt.datetime.fromisoformat(self.then) + dt.timedelta(hours=1)).isoformat())
        self.archive(KEY + 'job-f', [], 'sess-f')  # the database names the session; its transcript is a packed file
        with self.openclaw() as db:
            db.execute("UPDATE session_transcript_archives SET archive_blob=NULL WHERE session_id='sess-f'")
            db.commit()
        (self.sessions / 'sess-f.jsonl.reset.2026-11-01T10-00-00.000Z.zst').write_bytes(zstd.compress(self.lines(self.messages('job-f', reply='Packed in a file.')).encode()))
        self.imports()
        self.assertEqual(self.rows("SELECT run_id,text FROM run_turns WHERE role='reply' ORDER BY run_id"),
                         [{'run_id': 'job-a', 'text': 'Packed in the database.'}, {'run_id': 'job-f', 'text': 'Packed in a file.'}])

    @unittest.skipIf(zstd is None, 'zstd comes with Python 3.14')
    def test_a_window_moved_to_cold_storage_is_read_from_its_cold_archive_and_left_as_it_was(self):
        self.past('job-f')
        self.cold(KEY + 'job-f', self.messages('job-f', reply='From a cold file.'))
        self.review('rev-s', started=(dt.datetime.fromisoformat(self.then) + dt.timedelta(hours=1)).isoformat())
        self.cold(run_record.SESSIONS['review'] + 'rev-s', self.messages('rev-s', reply='Cold in the database.'), storage='sqlite', packed=False)
        files = {p.name: p.read_bytes() for p in (self.sessions / 'cold').iterdir()}
        self.imports()
        self.assertEqual({r['run_id']: (r['found'], r['turns']) for r in self.rows('SELECT * FROM run_imports')}, {'job-f': ('cold', 2), 'rev-s': ('cold', 2)})
        self.assertEqual(self.rows("SELECT run_id,text FROM run_turns WHERE role='reply' ORDER BY run_id"),
                         [{'run_id': 'job-f', 'text': 'From a cold file.'}, {'run_id': 'rev-s', 'text': 'Cold in the database.'}])
        self.assertNotIn('HIDDEN PLAN', json.dumps(self.everything()))
        self.assertEqual({p.name: p.read_bytes() for p in (self.sessions / 'cold').iterdir()}, files)  # nothing written, moved or deleted

    @unittest.skipIf(zstd is None, 'zstd comes with Python 3.14')
    def test_a_cold_archive_that_is_damaged_or_gone_reads_unreadable(self):
        self.past('job-d')
        self.cold(KEY + 'job-d', self.messages('job-d'), damage=True)  # its sha256 no longer matches
        self.past('job-g', started=(dt.datetime.fromisoformat(self.then) + dt.timedelta(hours=1)).isoformat())
        session = self.cold(KEY + 'job-g', self.messages('job-g'))
        with self.openclaw() as db:
            name = db.execute('SELECT archive_name FROM session_transcript_cold_archives WHERE session_id=?', (session,)).fetchone()[0]
        (self.sessions / 'cold' / name).unlink()
        self.imports()
        self.assertEqual({r['run_id']: (r['found'], r['turns']) for r in self.rows('SELECT * FROM run_imports')},
                         {'job-d': ('unreadable', 0), 'job-g': ('unreadable', 0)})
        self.assertEqual(self.one('SELECT count(*) FROM runs'), 0)

    @unittest.skipIf(zstd is None, 'zstd comes with Python 3.14')
    def test_a_pass_that_ended_before_cold_archives_were_read_looks_at_its_unmatched_runs_once_more(self):
        self.past('job-live')
        self.live(KEY + 'job-live', self.messages('job-live'))
        self.review('rev-c')
        self.cold(run_record.SESSIONS['review'] + 'rev-c', self.messages('rev-c', reply='Two to-dos made.'))
        self.past('job-other', 'shared')  # its session holds another run's messages only: unmatched again
        self.live(KEY + 'shared', self.messages('job-someone'))
        with self.store.connect() as db:  # how the first pass left it: done, the cold review unmatched
            run_import.ensure(db)
            for run_id, kind, found, turns in (('job-live', 'preparation', 'live', 2), ('rev-c', 'review', 'unmatched', 0),
                                               ('job-other', 'preparation', 'unmatched', 0)):
                db.execute('INSERT INTO run_imports(run_id,kind,found,turns,at) VALUES(?,?,?,?,?)', (run_id, kind, found, turns, self.then))
        self.store.mark_fix_done(run_import.BEGAN)
        self.store.mark_fix_done(run_import.NAME)
        said = self.imports()
        self.assertEqual((said['state'], said['found']), ('done', {'live': 1, 'cold': 1, 'unmatched': 1}))
        self.assertEqual(self.rows("SELECT run_id,found,turns FROM run_imports ORDER BY run_id"), [
            {'run_id': 'job-live', 'found': 'live', 'turns': 2}, {'run_id': 'job-other', 'found': 'unmatched', 'turns': 0},
            {'run_id': 'rev-c', 'found': 'cold', 'turns': 2}])
        self.assertEqual(self.one('SELECT count(*) FROM run_turns WHERE run_id=?', 'job-live'), 0)  # a run looked at is not again
        self.assertEqual(self.rows("SELECT text FROM run_turns WHERE run_id='rev-c' AND role='reply'"), [{'text': 'Two to-dos made.'}])
        before = self.everything()
        self.assertIsNone(self.imports())  # once
        self.assertEqual(self.everything(), before)

    def test_a_damaged_transcript_reads_unreadable(self):
        self.past('job-1')
        (self.sessions / 'sessions.json').write_text(json.dumps({KEY + 'job-1': {'sessionId': 'sess-1'}}))
        (self.sessions / 'sess-1.jsonl.zst').write_bytes(b'not zstd at all')
        self.imports()
        self.assertEqual(self.rows('SELECT run_id,found,turns FROM run_imports'), [{'run_id': 'job-1', 'found': 'unreadable', 'turns': 0}])
        self.assertEqual(self.one('SELECT count(*) FROM runs'), 0)

    def test_a_review_keeps_its_replies_model_and_only_a_hash_of_its_start(self):
        self.review('rev-1')
        self.live(run_record.SESSIONS['review'] + 'rev-1', self.messages('rev-1', prompt='Review these signals: MADE-UP SIGNAL TEXT', reply='Two to-dos made.'))
        self.imports()
        self.assertEqual(self.rows("SELECT role,text,gap FROM run_turns WHERE run_id='rev-1' ORDER BY id"),
                         [{'role': 'start', 'text': None, 'gap': 'not_yet'}, {'role': 'reply', 'text': 'Two to-dos made.', 'gap': ''}])
        self.assertEqual(self.rows("SELECT kind,how FROM run_inputs WHERE run_id='rev-1'"), [{'kind': 'prompt', 'how': 'import'}])
        self.assertNotIn('MADE-UP SIGNAL TEXT', json.dumps(self.everything()))
        self.assertEqual(self.one("SELECT model FROM run_attempts WHERE run_id='rev-1'"), 'gpt-made-up')

    def test_a_review_run_named_the_old_way_gets_the_runners_session_key(self):
        with self.store.connect() as db:
            run_record.ensure(db)
            run_record.open_run(db, 'rev-9', 'review', self.now, 'agent:main:assistant-review-review-rev-9')
        self.imports()
        self.assertEqual(self.one("SELECT session_key FROM runs WHERE id='rev-9'"), run_record.SESSIONS['review'] + 'rev-9')


class OldSteps(Rig):
    """The step lines of runs that ended before those were kept, from the own journal, once: their chats need no OpenClaw then."""
    def old(self, job, status='ok', reply=True, calls=1):
        self.past(job, status=status)
        with self.store.connect() as db:
            run_record.open_run(db, job, 'preparation', self.then, suggestion_id=self.sid)
            if reply:
                run_record.add_turn(db, job, 'reply', 'The draft is ready.', self.then, 'history:1', source='import', suggestion_id=self.sid)
            for n in range(calls):
                db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES(?,?,'browser',?,?)",
                           (job, f'c{n}', json.dumps({'action': 'open', 'url': 'https://www.example.com/quote?id=7'}), self.then))

    def steps(self, job):
        with self.store.connect() as db:
            kept = db.execute('SELECT steps FROM runs WHERE id=?', (job,)).fetchone()[0]
        return kept and json.loads(kept)

    def test_old_runs_get_their_steps_once_and_what_only_openclaw_has_stays_so(self):
        for n in range(5):
            self.old(f'whole{n}', calls=2)
        self.old('failed', status='error', reply=False, calls=0)
        self.old('no-reply', reply=False)
        self.old('no-journal', calls=0)
        self.assertEqual(run_import.old_steps(self.store, self.config, batch=2, pause=0), 6)
        self.assertEqual(self.steps('whole4'), {'count': 2, 'steps': [{'line': ['Used the browser on {}', 'example.com'], 'n': 2}]})
        self.assertEqual(self.steps('failed')['count'], 0)
        self.assertIsNone(self.steps('no-reply'))  # its chat still asks OpenClaw
        self.assertIsNone(self.steps('no-journal'))
        self.assertIsNone(run_import.old_steps(self.store, self.config))  # once

    def test_a_running_run_and_a_record_that_is_off_are_left(self):
        self.old('going')
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET finished_at=NULL WHERE job_id='going'")
        self.assertIsNone(run_import.old_steps(self.store, {**self.config, 'own_transcript': False}))
        self.assertEqual(run_import.old_steps(self.store, self.config), 0)
        self.assertIsNone(self.steps('going'))


class DeletionWins(Rig):
    def forget(self, name, email):
        with self.store.connect() as db:
            salt = graph._salt(db, create=True)
            for key in {'email:' + email} | graph.name_keys(name):
                db.execute('INSERT OR IGNORE INTO forgotten_people(digest,created_at) VALUES(?,?)', (graph.forgotten_digest(salt, key), self.now))

    def test_a_deleted_person_named_in_a_start_or_reply_is_not_kept(self):
        self.forget('Jamie Madeup', 'jamie@example.com')
        self.past('job-1')
        self.live(KEY + 'job-1', self.messages('job-1', 'Prepare: reply to Jamie Madeup about the quote.', 'Write to jamie@example.com today.'))
        self.imports()
        self.assertEqual(self.rows("SELECT role,text,gap FROM run_turns ORDER BY id"),
                         [{'role': 'start', 'text': None, 'gap': 'redacted'}, {'role': 'reply', 'text': None, 'gap': 'redacted'}])
        self.assertNotIn('Madeup', json.dumps(self.everything()))

    def test_a_deleted_message_or_to_do_keeps_the_start_out(self):
        self.past('job-1')
        self.live(KEY + 'job-1', self.messages('job-1'))
        other = self.store.suggest('task', 'Call back', 'A call.', [1])['id']
        self.past('job-2', sid='gone-todo', started=(dt.datetime.fromisoformat(self.then) + dt.timedelta(hours=1)).isoformat())
        self.live(KEY + 'job-2', self.messages('job-2', 'Prepare the gone to-do.', 'Gone reply.'))
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=1')
        self.imports()
        self.assertEqual(self.rows("SELECT run_id,role,text,gap FROM run_turns ORDER BY run_id,id"), [
            {'run_id': 'job-1', 'role': 'start', 'text': None, 'gap': 'redacted'}, {'run_id': 'job-1', 'role': 'reply', 'text': None, 'gap': 'redacted'},
            {'run_id': 'job-2', 'role': 'start', 'text': None, 'gap': 'redacted'}, {'run_id': 'job-2', 'role': 'reply', 'text': None, 'gap': 'redacted'}])
        self.assertTrue(other)

    def test_a_run_deleted_whole_is_not_imported_again(self):
        self.past('job-1')
        self.live(KEY + 'job-1', self.messages('job-1'))
        self.imports(batches=1)
        with self.store.connect() as db:
            run_record.forget_todos(db, [self.sid])
            db.execute("DELETE FROM store_fixes WHERE name=?", (run_import.NAME,))
        self.imports()
        self.assertEqual((self.one('SELECT count(*) FROM runs'), self.one('SELECT count(*) FROM run_turns')), (0, 0))


class Bounds(Rig):
    def test_batches_are_bounded_and_it_goes_on_where_it_stopped(self):
        for n in range(5):
            self.past(f'job-{n}', started=(dt.datetime.fromisoformat(self.then) + dt.timedelta(minutes=n)).isoformat())
            self.live(KEY + f'job-{n}', self.messages(f'job-{n}'))
        said = self.imports(batch=2, batches=1)
        self.assertEqual((said['state'], said['runs']), ('stopped', 2))
        stop = threading.Event()
        stop.set()
        self.assertEqual(self.imports(stop=stop)['runs'], 2)  # the service stopping: nothing more
        said = self.imports(batch=2)
        self.assertEqual((said['state'], said['runs'], said['found']), ('done', 5, {'live': 5}))

    def test_only_runs_from_before_that_ended_or_settled(self):
        self.past('job-old')
        self.live(KEY + 'job-old', self.messages('job-old'))
        with self.store.connect() as db:  # one still running, started an hour ago: captured as it runs, not imported
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('job-now',?,'job-now','running',?)",
                       (self.sid, (dt.datetime.fromisoformat(self.now) - dt.timedelta(hours=1)).isoformat()))
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES('job-fix',?,'job-fix','machine_fix',?)",
                       (self.sid, self.then))
        self.imports()
        self.assertEqual([r['run_id'] for r in self.rows('SELECT run_id FROM run_imports')], ['job-old'])

    def test_with_keep_experience_off_only_runs_it_would_still_keep(self):
        self.past('job-old', started=(dt.datetime.fromisoformat(self.now) - dt.timedelta(days=run_record.KEEP_DAYS + 5)).isoformat())
        self.past('job-new')
        self.live(KEY + 'job-old', self.messages('job-old'))
        self.live(KEY + 'job-new', self.messages('job-new'))
        self.config['keep_experience'] = False
        self.imports()
        self.assertEqual([r['run_id'] for r in self.rows('SELECT run_id FROM run_imports')], ['job-new'])

    def test_off_or_no_openclaw_store_does_nothing(self):
        self.past('job-1')
        self.config['own_transcript'] = False
        self.assertEqual(self.imports()['state'], 'off')
        self.config['own_transcript'] = True
        self.config['agent_db'] = str(self.dir / 'nowhere' / 'agent' / 'openclaw-agent.sqlite')
        self.assertEqual(self.imports()['state'], 'waiting')
        self.assertFalse(self.store.fix_done(run_import.NAME))

    def test_the_chats_own_read_and_the_import_add_nothing_twice(self):
        self.past('job-1')
        messages = self.messages('job-1')
        self.live(KEY + 'job-1', messages)
        self.imports()
        with self.store.connect() as db:
            before = self.one('SELECT count(*) FROM run_turns')
            run_record.heard(db, self.config, self.sid, messages, True, self.now)
        self.assertEqual(self.one('SELECT count(*) FROM run_turns'), before)

    def test_the_worker_runs_the_pass_once_and_never_raises(self):
        app = object.__new__(machine_main.App)
        app.store, app.config, app.stop = self.store, self.config, threading.Event()
        with patch.object(run_import, 'run', side_effect=[RuntimeError('made-up'), {'state': 'done', 'runs': 0, 'turns': 0}]) as passes, \
                patch.object(app.stop, 'wait', return_value=False):
            app.run_import_worker()
        self.assertEqual(passes.call_count, 2)


if __name__ == '__main__':
    unittest.main()
