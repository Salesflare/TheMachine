"""memory_search and memory_get in our own engine: what they find, what they may reach (never more than OpenClaw's own settings
allow), and that what the owner deleted is gone at the next search. TIMES=1 also prints how long a large record takes."""
import json
import os
import sqlite3
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT)]
from machine.engine import tools  # noqa: E402
from machine.engine.tools import memory  # noqa: E402

OPEN = {'memory': {'search': {'sources': ['memory', 'sessions'], 'rememberAcrossConversations': True}}}


def resident():
    return int(Path('/proc/self/statm').read_text(encoding='utf-8').split()[1]) * os.sysconf('SC_PAGE_SIZE')


class Memory(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)
        self.workspace = self.home / 'workspace'
        (self.workspace / 'memory').mkdir(parents=True)
        self.database = str(self.home / 'app.db')
        with self.connect() as db:
            db.execute('CREATE TABLE run_turns(id INTEGER PRIMARY KEY,run_id TEXT,role TEXT,text TEXT,at TEXT)')
            db.execute('CREATE TABLE talk_lines(id INTEGER PRIMARY KEY,talk_id TEXT,role TEXT,text TEXT,at TEXT)')
        self.run_ = SimpleNamespace(connect=self.connect, config={'openclaw_workspace': str(self.workspace), 'database': self.database,
                                                                  'openclaw_config': str(self.home / 'openclaw.json')})
        self.allow(OPEN)

    def connect(self):
        return sqlite3.connect(self.database)

    def allow(self, settings):
        (self.home / 'openclaw.json').write_text(json.dumps(settings), encoding='utf-8')

    def note(self, name, text):
        (self.workspace / name).write_text(text, encoding='utf-8')

    def said(self, text, role='owner', run='r1'):
        with self.connect() as db:
            db.execute("INSERT INTO run_turns(run_id,role,text,at) VALUES(?,?,?,'2026-12-01T10:00:00+00:00')", (run, role, text))

    def ask(self, query, **more):
        return json.loads(memory.do(self.run_, 'memory_search', {'query': query, **more}))['results']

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
        hits = self.ask('kitchen tiles', corpus='sessions')
        self.assertEqual([(h['said_by'], h['source']) for h in hits], [('the owner', 'sessions')])

    def test_a_changed_or_deleted_text_is_gone_at_the_next_search(self):
        self.note('memory/2026-12-01.md', 'The gardener comes on Tuesday.')
        self.said('The gardener was paid.')
        self.assertEqual(len(self.ask('gardener')), 2)
        with self.connect() as db:
            db.execute('UPDATE run_turns SET text=NULL')
        self.note('memory/2026-12-01.md', 'The plumber comes on Friday, early.')
        self.assertEqual(self.ask('gardener'), [])
        self.assertEqual(len(self.ask('plumber')), 1)
        (self.workspace / 'memory/2026-12-01.md').unlink()
        self.assertEqual(self.ask('plumber'), [])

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

    def test_a_search_writes_nothing_and_needs_no_write_lock(self):
        self.said('We picked the blue tiles.')
        held = sqlite3.connect(self.database, isolation_level=None)
        self.addCleanup(held.close)
        held.execute('PRAGMA journal_mode=WAL')
        held.execute('BEGIN IMMEDIATE')
        began = time.monotonic()
        self.assertEqual(len(self.ask('blue tiles')), 1)
        self.assertLess(time.monotonic() - began, 2)

    def test_a_kind_has_them_only_when_it_names_them(self):
        kind = SimpleNamespace(name='review', tools=('memory_search',))
        self.assertEqual([t['name'] for t in tools.tools_for(kind)], ['memory_search'])

    @unittest.skipUnless(os.environ.get('TIMES'), 'a measurement, by hand')
    def test_how_long_it_takes(self):
        words = [f'word{n}' for n in range(4000)]
        for number in range(400):
            self.note(f'memory/{number}.md', '\n'.join(' '.join(words[(number * 31 + line * 7 + n * 13) % 4000] for n in range(25)) for line in range(60)))
        with self.connect() as db:
            db.executemany("INSERT INTO run_turns(run_id,role,text,at) VALUES(?,'reply',?,'2026-12-01')",
                           [(f'r{n // 6}', ' '.join(words[(n * 17 + k * 11) % 4000] for k in range(60))) for n in range(20_000)])
        before = resident()
        for label in ('first', 'second', 'third'):
            began = time.monotonic()
            self.ask('word17 word230 word999')
            print(f'{label}: {time.monotonic() - began:.3f} s, {(resident() - before) / 1e6:.0f} MB more')


if __name__ == '__main__':
    unittest.main()
