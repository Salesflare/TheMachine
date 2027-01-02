"""memory_search and memory_get in our own engine: what they find, what they may reach (never more than OpenClaw's own settings
allow), that a search only reads, and that what the owner deleted is gone. TIMES=1 also prints how long a large record takes."""
import json
import os
import sqlite3
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT)]
from machine.runs import run_record  # noqa: E402
from machine import talk_live  # noqa: E402
from machine.engine import tools  # noqa: E402
from machine.engine.tools import memory  # noqa: E402
from machine.search import embeddings, recall_index  # noqa: E402
from machine.store import main_chat  # noqa: E402

OPEN = {'memory': {'search': {'sources': ['memory', 'sessions'], 'rememberAcrossConversations': True}}}
MODEL = {'url': 'http://127.0.0.1:1', 'model': 'made-up', 'dims': 3}


def resident():
    return int(Path('/proc/self/statm').read_text(encoding='utf-8').split()[1]) * os.sysconf('SC_PAGE_SIZE')


def meaning(settings, texts, timeout=120):
    """A made-up model of three meanings."""
    kinds = (('dentist', 'teeth', 'molar'), ('train', 'rail'), ('paint', 'tiles'))
    raw = [[float(any(w in text.casefold() for w in words)) for words in kinds] for text in texts]
    return [[x / (sum(v) ** 0.5 or 1) for x in v] for v in raw]


class Memory(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)
        self.workspace = self.home / 'workspace'
        (self.workspace / 'memory').mkdir(parents=True)
        self.database = str(self.home / 'app.db')
        with self.connect() as db:
            db.execute('PRAGMA journal_mode=WAL')
            run_record.ensure(db)
            talk_live.initialize(db)
            main_chat.ensure(db)
            recall_index.ensure(db)
        self.config = {'openclaw_workspace': str(self.workspace), 'database': self.database, 'openclaw_config': str(self.home / 'openclaw.json')}
        self.run_ = SimpleNamespace(connect=self.connect, config=self.config)
        self.allow(OPEN)

    def connect(self):
        return sqlite3.connect(self.database, timeout=1)

    def allow(self, settings):
        (self.home / 'openclaw.json').write_text(json.dumps(settings), encoding='utf-8')

    def note(self, name, text):
        (self.workspace / name).write_text(text, encoding='utf-8')

    def said(self, text, role='owner', run='r1'):
        with self.connect() as db:
            number = db.execute('SELECT count(*) FROM run_turns').fetchone()[0]
            db.execute("INSERT INTO run_turns(run_id,n,role,text,at,ref) VALUES(?,1,?,?,'2026-12-01T10:00:00+00:00',?)", (run, role, text, f'ref{number}'))

    def fill(self, conversations=True, settings=None):
        rounds = 0
        while recall_index.step(self.connect, self.workspace, conversations, settings):
            rounds += 1
            self.assertLess(rounds, 1000)
        return rounds

    def answer(self, query, **more):
        return json.loads(memory.do(self.run_, 'memory_search', {'query': query, **more}))

    def ask(self, query, **more):
        self.fill()
        return self.answer(query, **more)['results']

    def test_finds_a_note_where_it_is_and_reads_it(self):
        self.note('MEMORY.md', '# Home\nThe spare key is with the neighbor.\n\n# Travel\nPrefers the window seat on trains.\n')
        hit = self.ask('window seats')[0]
        self.assertEqual((hit['path'], hit['startLine'], hit['source']), ('MEMORY.md', 4, 'memory'))
        self.assertIn('window seat', hit['snippet'])
        read = json.loads(memory.do(self.run_, 'memory_get', {'path': 'MEMORY.md', 'from': hit['startLine'], 'lines': 1}))
        self.assertEqual((read['text'], read['more']), ('# Travel', True))

    def test_finds_what_was_said_and_says_who_said_it(self):
        self.said('We picked the blue tiles for the kitchen.')
        self.said('The start message about tiles', role='start')
        with self.connect() as db:
            db.execute("INSERT INTO talk_lines(suggestion_id,talk_id,role,text,at) VALUES('','t1','assistant','The tiles arrive on Monday.',1796000000)")
        hits = self.ask('kitchen tiles', corpus='sessions')
        self.assertEqual([(h['said_by'], h['at'][:4]) for h in hits], [('the owner', '2026'), ('The Machine', '2026')])

    def test_a_deleted_line_leaves_the_index_at_once_and_a_file_at_the_next_step(self):
        self.note('memory/2026-12-01.md', 'The gardener comes on Tuesday.')
        self.said('The gardener was paid.')
        self.said('The gardener was thanked.')
        self.assertEqual(len(self.ask('gardener', maxResults=9)), 3)
        with self.connect() as db:
            db.execute("UPDATE run_turns SET text=NULL WHERE text LIKE '%paid%'")
            db.execute("DELETE FROM run_turns WHERE text LIKE '%thanked%'")
            self.assertEqual(db.execute("SELECT count(*) FROM recall_passages WHERE source='turn'").fetchone()[0], 0)
        (self.workspace / 'memory/2026-12-01.md').write_text('The plumber comes on Friday, early.', encoding='utf-8')
        self.assertNotIn('gardener', json.dumps(self.answer('gardener')))  # found by its old words, read as it is now
        self.assertEqual(self.ask('gardener'), [])
        self.assertEqual(len(self.ask('plumber')), 1)
        (self.workspace / 'memory/2026-12-01.md').unlink()
        self.assertEqual(self.answer('plumber')['results'], [])
        self.fill()
        with self.connect() as db:
            self.assertEqual([db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in ('recall_files', 'recall_passages', 'recall_vectors')], [0, 0, 0])
            self.assertEqual(db.execute("SELECT count(*) FROM recall_search WHERE recall_search MATCH 'plumber OR gardener'").fetchone()[0], 0)

    def test_finds_by_meaning_what_words_miss_and_by_words_when_the_model_is_away(self):
        self.config['embeddings'] = MODEL
        self.note('MEMORY.md', '# Health\nMolar checked, next visit in May.\n\n# Travel\nTakes the train to work.\n')
        with mock.patch.object(embeddings, 'embed', meaning):
            self.fill(settings=MODEL)
            hits = self.answer('dentist')['results']
            self.assertEqual([h['startLine'] for h in hits], [1])
            self.assertEqual(self.answer('train')['results'][0]['startLine'], 4)
        with mock.patch.object(embeddings, 'embed', side_effect=embeddings.EmbeddingError('unreachable')):
            self.assertEqual(self.answer('dentist')['results'], [])
            self.assertEqual(self.answer('train')['results'][0]['startLine'], 4)

    def test_a_part_the_model_refuses_is_not_asked_again(self):
        self.note('MEMORY.md', 'Takes the train to work.')

        def refuses(settings, texts, *more):  # this part only: what refuses every text is the model's own fault (embeddings.blame)
            if any('train' in text for text in texts):
                raise embeddings.EmbeddingError('http_400')
            return meaning(settings, texts, *more)
        with mock.patch.object(embeddings, 'embed', side_effect=refuses) as asked:
            self.fill(settings=MODEL)
            first = asked.call_count
            self.fill(settings=MODEL)
            self.assertEqual(asked.call_count, first)

    def test_a_model_that_refuses_everything_sets_no_part_aside(self):
        self.note('MEMORY.md', 'Takes the train to work.')
        with mock.patch.object(embeddings, 'embed', side_effect=embeddings.EmbeddingError('http_400')):
            self.assertRaises(embeddings.EmbeddingError, self.fill, settings=MODEL)
        with self.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM recall_vectors').fetchone()[0], 0)

    def test_conversations_only_where_openclaw_searches_them_too(self):
        self.said('We picked the blue tiles.')
        search = OPEN['memory']['search']
        for settings, sees in (
                (OPEN, 1), ({}, 0),
                ({'memory': {'search': {'sources': ['memory']}}}, 0),
                ({'memory': {'search': {'sources': ['memory', 'sessions']}}}, 1),  # remembering is on when nothing says otherwise
                ({'memory': {'search': {**search, 'rememberAcrossConversations': False}}}, 0),
                ({'memory': {'search': {**search, 'rememberAcrossConversations': False, 'experimental': {'sessionMemory': True}}}}, 1),
                ({'memory': {'search': {'sources': ['sessions']}}, 'session': {'dmScope': 'per-peer'}}, 0),
                ({**OPEN, 'tools': {'sessions': {'visibility': 'tree'}}}, 0),
                ({**OPEN, 'agents': {'entries': {'main': {'memory': {'search': {'sources': ['memory']}}}}}}, 0),
                ({'memory': {'search': {**search, 'enabled': False}}}, 0)):
            with self.subTest(settings=settings):
                self.allow(settings)
                self.assertEqual(len(self.ask('blue tiles')), sees)

    def test_a_routine_that_a_message_started(self):
        """It reads one side, Work or Personal; what was said in another run doesn't say which side that was."""
        self.note('MEMORY.md', 'The blue tiles are in the shed.')
        self.said('We picked the blue tiles.')
        with self.connect() as db:
            db.execute('CREATE TABLE routine_runs(id TEXT, events TEXT, routine_id TEXT)')
            db.execute('CREATE TABLE routines(id TEXT, why TEXT)')
            db.executemany('INSERT INTO routine_runs(id,events) VALUES(?,?)', [('message', '[7]'), ('clock', None), ('clock2', '[]')])
        self.fill()
        for kind, session, sources in (('routine', 'message', ['memory']), ('routine', 'nowhere', ['memory']), ('routine', 'clock', ['memory', 'sessions']),
                                       ('routine', 'clock2', ['memory', 'sessions']), ('review', 'message', ['memory', 'sessions'])):
            self.run_.kind, self.run_.session = SimpleNamespace(name=kind), session
            self.assertEqual([r['source'] for r in self.answer('blue tiles')['results']], sources, (kind, session))
            self.assertEqual(len(self.answer('blue tiles', corpus='sessions')['results']), len(sources) - 1)

    def test_work_that_comes_back_gets_no_notes_at_all(self):
        """It is prepared from Work connections only, and a note doesn't say which side it came from (machine/routines/work_only.py)."""
        self.note('MEMORY.md', 'The blue tiles are in the shed.')
        with self.connect() as db:
            db.execute('CREATE TABLE routine_runs(id TEXT, events TEXT, routine_id TEXT)')
            db.execute('CREATE TABLE routines(id TEXT, why TEXT)')
            db.execute("INSERT INTO routines VALUES('back',?),('own',NULL)", (json.dumps({'kind': 'takeover', 'id': 'k', 'area': 'work'}),))
            db.execute("INSERT INTO routine_runs VALUES('a',NULL,'back'),('b',NULL,'own')")
        self.fill()
        for session, sees in (('a', False), ('b', True)):
            self.run_.kind, self.run_.session = SimpleNamespace(name='routine'), session
            self.assertEqual(bool(self.answer('blue tiles')['results']), sees)
            self.assertEqual('shed' in memory.do(self.run_, 'memory_get', {'path': 'MEMORY.md'}), sees)

    def test_switched_off_is_off_for_reading_too(self):
        self.note('MEMORY.md', 'hidden treasure')
        self.assertIn('treasure', memory.do(self.run_, 'memory_get', {'path': 'MEMORY.md'}))
        self.allow({'memory': {'search': {'enabled': False}}})
        said = json.loads(memory.do(self.run_, 'memory_get', {'path': 'MEMORY.md'}))
        self.assertEqual((said['text'], said['disabled']), ('', True))

    def test_nothing_outside_the_notes_is_read(self):
        (self.home / 'secret.md').write_text('hidden treasure', encoding='utf-8')
        self.note('other.md', 'hidden treasure')
        os.symlink(self.home / 'secret.md', self.workspace / 'memory' / 'link.md')
        self.assertEqual(self.ask('hidden treasure'), [])
        for path in ('../secret.md', 'other.md', 'memory/link.md', str(self.home / 'secret.md'), ''):
            with self.assertRaises(ValueError):
                memory.do(self.run_, 'memory_get', {'path': path})

    def test_a_large_notes_folder_does_not_crowd_the_conversations_out(self):
        for number in range(12):
            self.note(f'memory/{number}.md', 'The invoice of the painter.')
        for number in range(12):
            self.said('Paid the invoice of the painter.', run=f'r{number}')
        hits = self.ask('painter invoice', maxResults=6)
        self.assertEqual(sorted(h['source'] for h in hits), ['memory'] * 3 + ['sessions'] * 3)

    def test_a_search_only_reads_and_says_when_not_all_is_in_yet(self):
        self.said('We picked the blue tiles.')
        self.assertIn('incomplete', self.answer('blue tiles'))
        self.fill()
        held = sqlite3.connect(self.database, isolation_level=None)
        self.addCleanup(held.close)
        held.execute('BEGIN IMMEDIATE')  # another write goes on meanwhile
        found = self.answer('blue tiles')
        self.assertEqual((len(found['results']), 'incomplete' in found), (1, False))

    def test_a_kind_has_them_only_when_it_names_them(self):
        kind = SimpleNamespace(name='review', tools=('memory_search',))
        self.assertEqual([t['name'] for t in tools.tools_for(kind)], ['memory_search'])

    def test_with_message_protection_the_words_and_names_are_not_on_disk(self):
        import machine.main as machine_main
        self.note('memory/zanzibar.md', 'The zeppelin leaves at noon.')
        for protect, clear in ((True, False), (False, True), (True, False)):  # turned off and on again: made anew each time
            store = machine_main.Store(str(self.home / 'store.sqlite'), protect=protect)
            self.run_.connect = store.connect
            recall_index.step(store.connect, self.workspace, True)
            self.assertEqual(self.answer('zeppelin')['results'][0]['path'], 'memory/zanzibar.md')
            raw = sqlite3.connect(store.path)
            kept = json.dumps([[str(v) for v in r] for t in ('recall_files', 'recall_passages') for r in raw.execute(f'SELECT * FROM {t}')])
            raw.close()
            self.assertEqual('zeppelin' in kept and 'zanzibar' in kept, clear)
            if protect:
                self.assertNotRegex(kept, 'zeppelin|zanzibar')

    @unittest.skipUnless(os.environ.get('TIMES'), 'a measurement, by hand')
    def test_how_long_it_takes(self):
        words = [f'word{n}' for n in range(4000)]
        for number in range(400):
            self.note(f'memory/{number}.md', '\n'.join(' '.join(words[(number * 31 + line * 7 + n * 13) % 4000] for n in range(25)) for line in range(60)))
        self.note('MEMORY.md', '\n'.join(' '.join(words[(line * 7 + n * 13) % 4000] for n in range(25)) for line in range(15_000)))  # a very long one
        with self.connect() as db:
            db.executemany("INSERT INTO run_turns(run_id,n,role,text,at,ref) VALUES(?,1,'reply',?,'2026-12-01',?)",
                           [(f'r{n // 6}', ' '.join(words[(n * 17 + k * 11) % 4000] for k in range(60)), str(n)) for n in range(20_000)])
        made = lambda settings, texts, timeout=120: [[((hash(t) >> (k % 48)) & 15) / 128 for k in range(256)] for t in texts]  # noqa: E731
        longest, before = [0.0], resident()

        class Timed(sqlite3.Connection):
            def execute(self, sql, *args):
                if sql == 'BEGIN IMMEDIATE':
                    self.began = time.monotonic()
                return super().execute(sql, *args)

            def __exit__(self, *args):
                out = super().__exit__(*args)
                longest[0] = max(longest[0], time.monotonic() - getattr(self, 'began', time.monotonic()))
                self.close()
                return out
        connect = lambda: sqlite3.connect(self.database, factory=Timed)  # noqa: E731
        size = os.path.getsize(self.database)
        began, rounds, steps = time.monotonic(), 0, []
        model = {**MODEL, 'dims': 256, 'query_floor': 0}
        while True:
            step = time.monotonic()
            more = recall_index.step(connect, self.workspace, True)
            steps.append(time.monotonic() - step)
            if not more:
                break
        print(f'filling: {time.monotonic() - began:.1f} s in {len(steps)} steps, longest step {max(steps):.2f} s, longest write {longest[0] * 1000:.0f} ms, {(resident() - before) / 1e6:.0f} MB more')
        with self.connect() as db:
            print(db.execute('SELECT count(*) FROM recall_passages').fetchone()[0], 'parts')
        for label in ('first', 'second', 'third'):
            began = time.monotonic()
            self.answer('word17 word230 word999')
            print(f'{label} by words: {time.monotonic() - began:.3f} s, {(resident() - before) / 1e6:.0f} MB more')
        print(f'on disk, words: {(os.path.getsize(self.database) - size) / 1e6:.0f} MB more')
        with mock.patch.object(embeddings, 'embed', made):
            with self.connect() as db:
                db.execute("INSERT INTO recall_vectors SELECT id,'made-up',256,? FROM recall_passages", (embeddings.pack([1 / 16] * 256),))
            self.config['embeddings'] = model
            for label in ('first', 'second'):
                began = time.monotonic()
                self.answer('word17 word230 word999')
                print(f'{label} with meaning: {time.monotonic() - began:.3f} s, {(resident() - before) / 1e6:.0f} MB more')
        print(f'on disk, all: {(os.path.getsize(self.database) - size) / 1e6:.0f} MB more')
        began = time.monotonic()
        recall_index.step(connect, self.workspace, True)
        print(f'a step with nothing new: {time.monotonic() - began:.3f} s')


if __name__ == '__main__':
    unittest.main()
