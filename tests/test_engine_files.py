"""read, ls, write and edit in our own engine: pages, very long lines, what isn't there, what isn't text, a drive that hangs, and the
gate's refusals on the very path that is opened."""
import contextlib
import json
import os
import re
import secrets
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.people import follow_ups  # noqa: E402
import models  # noqa: E402
from machine.engine import tools  # noqa: E402
from machine.engine.tools import commands, files, policy  # noqa: E402
from machine.store import runtime_items  # noqa: E402
from machine.engine import kinds  # noqa: E402
from machine.engine.route import Route  # noqa: E402
from machine.engine.tools import documents, file_work  # noqa: E402
import office_fixtures  # noqa: E402
from test_engine_commands import manager  # noqa: E402
from test_engine_gate import Case, run_of  # noqa: E402
from test_file_text import pdf, stream, two_pages  # noqa: E402

PNG = b'\x89PNG\r\n\x1a\n made up'
# What each kind's start and instructions are written in; a new kind adds its own here
PROMPTS = {'preparation': ('PREPARATION.md', 'machine/chat_files.py', 'machine/people/follow_ups.py'), 'review': ('AGENTS.md', 'machine/prompts/review.py'),
           'profile': ('machine/prompts/profile.py', 'machine/prompts/review.py'),
           'routine': ('machine/app/routines.py',), 'skills': ('machine/app/skills.py', 'machine/prompts/profile.py'),
           'page': ('machine/knowledge/page_work.py',), 'pagemaker': ('machine/knowledge/page_making.py', 'machine/knowledge/page_query.py'),
           'connector': ('machine/sources/connector_builds.py',), 'finding': ('machine/app/findings.py',)}
TOLD_TO_READ = re.compile(r'(?i)\bread (?:the file|it by its path|by path|documents with your tools)|`saved`')


class Files(Case):
    def setUp(self):
        super().setUp()
        self.work = Path(self.home, '.openclaw/workspace')
        self.work.mkdir(parents=True)

    def ask(self, name, kind='review', **params):
        """(the text, or the error)"""
        text = tools.call(run_of(kind, tools=('read', 'ls', 'write', 'edit')), 'call', name, json.dumps(params))
        try:
            said = json.loads(text)
            return said['error'] if isinstance(said, dict) and 'error' in said else text
        except ValueError:
            return text

    def put(self, name, text):
        path = self.work / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text if isinstance(text, bytes) else text.encode())
        return path

    def test_a_skill_of_the_machine_opens_by_the_place_the_app_names(self):
        """The app names a skill that fits with the place of its file (follow_ups.prep_skill_note): `read` opens it whole."""
        body = 'Begin with what is in it for them.\n' + ''.join(f'{n}. A step of the made-up skill, for data only: <x> & "y".\n' for n in range(1, 120)) + 'End of the skill.'
        path = self.put('skills/the-machine/short-intro/SKILL.md', f'---\nname: short-intro\ndescription: How they introduce people\n---\n\n{body}\n')
        listed = follow_ups.prep_skill_note([], [{'name': 'short-intro', 'slug': 'short-intro', 'description': 'How they introduce people', 'path': str(path)}])
        self.assertIn(str(path.parent.parent), listed)
        self.assertIn('(short-intro)', listed)
        for kind in [name for name, rule in policy.RULES.items() if rule.tools is None or 'read' in rule.tools]:  # Find my skills only picks from the app's list
            for place in (str(path), '~/.openclaw/workspace/skills/the-machine/short-intro/SKILL.md', 'skills/the-machine/short-intro/SKILL.md'):
                with self.subTest(kind, place=place):
                    said = self.ask('read', kind, path=place)
                    self.assertIn('Begin with what is in it for them.', said)
                    self.assertIn('End of the skill.', said)

    def test_pages_join_to_the_whole_file(self):
        whole = ''.join(f'line {n} é\n' for n in range(1, 4501))
        self.put('long.txt', whole)
        got, at = '', 1
        for _ in range(3):
            text, _, note = self.ask('read', path='long.txt', offset=at).rpartition('\n[Lines ')
            got, at = got + (text or note), int(note.rpartition('offset=')[2].rstrip(']')) if text else 0
        self.assertEqual((got, at), (whole, 0))
        self.assertEqual(self.ask('read', path='long.txt', offset=2, limit=1), 'line 2 é\n\n[Lines 2 to 2; the rest: offset=3]')
        self.assertIn('has 4500 lines', self.ask('read', path='long.txt', offset=5000))

    def test_exactly_a_page(self):
        self.put('a.txt', 'x\n' * files.LINES)
        self.assertNotIn('[', self.ask('read', path='a.txt'))
        self.put('b.txt', 'x' * files.BYTES)
        self.assertNotIn('[', self.ask('read', path='b.txt'))

    def test_a_very_long_line(self):
        whole = 'aé' * 40_000
        self.put('one.json', whole + '\nend\n')
        got, cursor = '', 0
        while True:
            text, _, note = self.ask('read', path='one.json', offset=1, limit=1, cursor=cursor).rpartition('\n[Line')
            got += text
            if not note.startswith(' 1 goes on'):
                break
            cursor = int(note.rpartition('cursor=')[2].rstrip(']'))
        self.assertEqual(got, whole + '\n')

    def test_what_is_not_there_or_not_text(self):
        self.put('notes/a.md', 'x')
        self.put('pic.png', b'\x89PNG\r\n\x1a\n')
        self.put('data.bin', b'a\0b')
        self.put('empty', '')
        os.mkfifo(self.work / 'pipe')
        for path, words in (('notes/b.md', f'{self.work}/notes: list it'), ('no/such/x', f'is {self.work}: list it'), ('notes', 'is a folder'), ('pic.png', 'is a picture (png), and this model can\'t be shown one'),
                            ('data.bin', 'not text'), ('pipe', 'not an ordinary file'), ('empty', '(empty)')):
            self.assertIn(words, self.ask('read', path=path), path)
        self.assertIn('Give path', self.ask('read'))
        self.assertIn('is a file', self.ask('ls', path='notes/a.md'))
        self.assertIn('offset is a whole number', self.ask('read', path='empty', offset='2'))

    def test_documents_as_text(self):
        self.put('invoice.pdf', two_pages(compress=True))
        self.put('no-name', two_pages())
        self.put('terms.docx', office_fixtures.word([('Heading1', 'Terms'), ('', 'Payment within 30 days.')]))
        self.put('Prices.XLSX', office_fixtures.workbook({'Prices': [['Item', 'Price'], ['Blue widget', 42.5]], 'Old': [['Item'], ['Lamp']]}))
        self.put('deck.pptx', office_fixtures.deck([['Pricing', 'The Pro tier costs 49'], ['Timeline', 'Ship in March']]))
        for name in ('invoice.pdf', 'no-name'):  # a PDF is known by its first bytes
            said = self.ask('read', path=name)
            self.assertLess(said.index('[Page 1]\nInvoice 4471'), said.index('[Page 2]\nPlease pay by 20 November 2026.'))
        self.assertEqual(self.ask('read', path='terms.docx'), 'Terms\nPayment within 30 days.')
        self.assertEqual(self.ask('read', path='Prices.XLSX'), '[Sheet Prices]\n1: Item | Price\n2: Blue widget | 42.5\n[Sheet Old]\n1: Item\n2: Lamp')
        self.assertEqual(self.ask('read', path='deck.pptx'), '[Slide 1]\nPricing\nThe Pro tier costs 49\n[Slide 2]\nTimeline\nShip in March')
        self.assertEqual(self.ask('read', path='deck.pptx', offset=4, limit=1), '[Slide 2]\n\n[Lines 4 to 4; the rest: offset=5]')

    def test_a_scan_a_broken_and_a_huge_document(self):
        self.put('scan.pdf', pdf([b'<</Type/Catalog/Pages 2 0 R>>', b'<</Type/Pages/Kids[3 0 R]/Count 1>>', b'<</Type/Page/Parent 2 0 R/Contents 4 0 R>>', stream(b'q 600 0 0 800 0 0 cm /Im0 Do Q')]))
        self.put('broken.docx', b'PK\x03\x04 not a zip')
        for name, what in (('scan.pdf', 'PDF'), ('broken.docx', 'Word file')):
            said = self.ask('read', path=name)
            self.assertIn(f'No text could be read from {self.work / name} ({what}', said)
            self.assertIn("don't guess", said)
        with mock.patch.object(file_work, 'WHOLE', 20), mock.patch.object(files, '_elsewhere', lambda full: False):
            self.assertIn('too big for read', self.ask('read', path='scan.pdf'))
        self.put('long.docx', office_fixtures.word([('', 'A made-up line of a long file. ' * 20)] * 120))
        said = self.ask('read', path='long.docx')
        last = self.ask('read', path='long.docx', offset=int(said.rpartition('offset=')[2].rstrip(']')))
        self.assertTrue(last.endswith('[This file may go on: read stops here in a file this long.]'), last[-200:])

    def test_a_picture_for_a_model_that_sees(self):
        path = self.put('photo.png', PNG)
        see = lambda way, config=None: tools.call(run_of('preparation', tools=('read',), way=way, config=config), 'c', 'read', '{"path": "photo.png"}')  # noqa: E731
        claude = Route('https://api.anthropic.com/v1', 'k', 'claude-opus-5-6', 'anthropic', api='messages')
        said = see(claude)
        self.assertEqual((said, said.image, documents.url(said.image)[:22]), (f'The picture {path} (png) is with this answer.', PNG, 'data:image/png;base64,'))
        self.assertEqual(see(Route('https://chatgpt.com/x', 'k', 'gpt-6-sol', 'openai', api='chatgpt')).image, PNG)
        included = Route('https://cloud.example/ai/v1', 'k', 'gpt-6-luna', 'included')
        with mock.patch.object(models, 'takes_images', lambda config, ref: ref == 'included/gpt-6-luna'):
            self.assertEqual(see(included).image, PNG)
        for blind in (None, included, Route('http://127.0.0.1:11434', '', 'x', 'ollama', api='ollama'), Route('https://chatgpt.com/x', 'k', 'gpt-5.3-codex-spark', 'openai', api='chatgpt')):
            said = see(blind)
            self.assertIn("this model can't be shown one", said)
            self.assertIsNone(getattr(said, 'image', None))
        with mock.patch.object(documents, 'PICTURE', 5):
            self.assertIn('could not be made smaller', see(claude))
        run = run_of('preparation', tools=('read',), way=claude)
        with mock.patch.object(documents, 'PICTURES', 2 * len(PNG)):
            got = [getattr(tools.call(run, 'c', 'read', '{"path": "photo.png"}'), 'image', None) for _ in range(3)]
        self.assertEqual(got, [PNG, PNG, None])

    def test_a_kind_told_to_read_a_file_has_read(self):
        with_a_start = {name: kind for name, kind in kinds.KINDS.items() if kind.session}
        self.assertEqual(set(PROMPTS), set(with_a_start), 'say in PROMPTS what the new kind is told with')
        for name, kind in with_a_start.items():
            told = [file for file in {*PROMPTS[name], *(p for p in kind.parts if p != 'USER.md')} if TOLD_TO_READ.search((ROOT / file).read_text(encoding='utf-8'))]
            self.assertTrue('read' in kind.tools or not told, f'{name} has no `read` but is told to read files in {told}')
        self.assertTrue(TOLD_TO_READ.search((ROOT / 'machine/chat_files.py').read_text(encoding='utf-8')))
        self.assertTrue(TOLD_TO_READ.search((ROOT / 'PREPARATION.md').read_text(encoding='utf-8')))

    def test_a_folder_in_parts(self):
        for n in range(files.NAMES + 3):
            self.put(f'many/{n:04}', '')
        (self.work / 'many/sub').mkdir()
        first, _, note = self.ask('ls', path='many').rpartition('\n[')
        self.assertEqual((len(first.splitlines()), note), (files.NAMES, '4 more: after="0499"]'))
        self.assertEqual(self.ask('ls', path='many', after='0499'), '"0500"\n"0501"\n"0502"\n"sub/"')
        self.assertIn('"many/"', self.ask('ls'))

    def test_secrets(self):
        Path(self.home, '.ssh').mkdir()
        Path(self.home, '.ssh/id_rsa').write_text('made up')
        for kind in ('review', 'profile', 'routine', 'skills', 'preparation'):
            for path in ('~/.ssh/id_rsa', '../../.ssh/id_rsa', f'{self.home}/.ssh/id_rsa'):
                self.assertNotIn('made up', self.ask('read', kind, path=path))
        # what a run reads is what the file says (an edit writes it back); only what is kept of it loses the password
        self.put('env', 'password = hunter2hunter2\nname = Robin\n')
        text = self.ask('read', path='env')
        self.assertEqual(text, 'password = hunter2hunter2\nname = Robin\n')
        base = str(Path(self.home, 'kept.sqlite3'))

        @contextlib.contextmanager
        def connect():
            with contextlib.closing(sqlite3.connect(base)) as db, db:
                yield db
        with connect() as db:
            runtime_items.ensure(db)
        kept = runtime_items.Record(connect, 'one', 'one', lambda: '2026-01-01T00:00:00+00:00')
        kept.add([{'type': 'call', 'id': 'c', 'name': 'read', 'arguments': '{"path":"env"}'}, {'type': 'result', 'call': 'c', 'output': text}])
        self.assertEqual(kept.items()[1]['output'], 'password = [redacted:secret]\nname = Robin\n')

    def test_the_path_the_gate_saw_is_the_one_opened(self):
        """Two paths in one call: the gate checks both, the first is opened."""
        Path(self.home, '.ssh').mkdir()
        Path(self.home, '.ssh/id_rsa').write_text('made up')
        self.put('a', 'fine')
        for params in ({'path': 'a', 'file': '~/.ssh/id_rsa'}, {'path': 5, 'file': '~/.ssh/id_rsa'}, {'path': '', 'target': '~/.ssh/id_rsa'}):
            self.assertNotIn('made up', self.ask('read', **params))
        self.assertEqual(self.ask('read', file_path='a'), 'fine')

    def test_write(self):
        old = os.umask(0o077)  # as in the app's service
        self.addCleanup(os.umask, old)
        self.assertIn('Made', self.ask('write', 'preparation', path='new/deep/a.txt', content='één\n'))
        made = self.work / 'new/deep/a.txt'
        self.assertEqual((made.read_text(), made.stat().st_mode & 0o777, made.parent.stat().st_mode & 0o777, made.parent.parent.stat().st_mode & 0o777),
                         ('één\n', 0o644, 0o755, 0o755))
        made.chmod(0o750)
        (self.work / 'link').symlink_to(made)
        self.assertIn('Replaced', self.ask('write', 'preparation', path='link', content='two'))
        self.assertEqual((made.read_text(), made.stat().st_mode & 0o777, (self.work / 'link').is_symlink()), ('two', 0o750, True))
        self.assertIn('is a folder', self.ask('write', 'preparation', path='new', content='x'))
        self.assertIn('Give content', self.ask('write', 'preparation', path='x'))
        made.chmod(0o444)
        if os.getuid():  # root may write anywhere
            self.assertIn('may not be written', self.ask('write', 'preparation', path='link', content='three'))
        self.assertEqual((made.read_text(), sorted(p.name for p in made.parent.iterdir())), ('two', ['a.txt']))

    def test_edit(self):
        self.put('a.txt', 'one\ntwo  words\nthree\nthree\n')
        ask = lambda **params: self.ask('edit', 'preparation', path='a.txt', **params)  # noqa: E731
        self.assertIn('1 place (line 1)', ask(oldText='one', newText='1'))
        self.assertIn('2 times (lines 3, 4)', ask(oldText='three', newText='3'))
        self.assertIn('2 places', ask(oldText='three', newText='3', replaceAll=True))
        self.assertIn("at line 2: 'two  words'", ask(oldText='two words', newText='x'))
        self.assertIn('its longest line is there, at line 1', ask(oldText='1\nno', newText='x') + ask(oldText='zz\ntwo  words', newText='x').replace('line 2', 'line 1'))
        self.assertIn('read the file and copy', ask(oldText='absent', newText='x'))
        self.assertIn('word for word', ask(oldText='', newText='x'))
        self.assertIn('Nothing was changed', ask(edits=[{'oldText': '1', 'newText': 'one'}, {'oldText': 'absent', 'newText': 'x'}]))
        self.assertEqual((self.work / 'a.txt').read_text(), '1\ntwo  words\n3\n3\n')
        self.assertIn('lines 1, 2', ask(edits=[{'old_string': '1', 'new_string': 'one'}, {'oldText': 'two', 'newText': ''}]))
        self.assertEqual((self.work / 'a.txt').read_text(), 'one\n  words\n3\n3\n')
        self.put('a.txt', b'one\r\ntwo\r\n')
        self.assertIn('1 place', ask(oldText='one\ntwo', newText='1\n2\n3'))
        self.assertEqual((self.work / 'a.txt').read_bytes(), b'1\r\n2\r\n3\r\n')
        self.put('a.txt', b'caf\xe9')
        self.assertIn('not UTF-8', ask(oldText='caf', newText='x'))
        self.assertIn('There is no', self.ask('edit', 'preparation', path='gone', oldText='a', newText='b'))

    def test_what_the_gate_keeps_from_writing(self):
        for name, more in (('write', {'content': 'x'}), ('edit', {'oldText': 'a', 'newText': 'b'})):
            for path in ('~/.ssh/config', '~/.openclaw/openclaw.json', 'tools/personal-assistant/a.py'):
                self.ask(name, 'preparation', path=path, **more)
                self.assertFalse(Path(self.home, path.replace('~/', '')).exists() or (self.work / path).exists(), path)
            for kind in ('review', 'profile', 'routine', 'skills'):
                self.ask(name, kind, path='made', **more)
                self.assertFalse((self.work / 'made').exists(), kind)

    def test_a_drive_that_hangs(self):
        hangs = threading.Event()
        self.addCleanup(hangs.set)
        run = SimpleNamespace(stopped=False)
        with self.assertRaisesRegex(ValueError, 'did not answer'):
            files._within(0.5, run, '/x', hangs.wait)
        run.stopped = True
        begun = time.monotonic()
        with self.assertRaises(ValueError):
            files._within(30, run, '/x', hangs.wait)
        self.assertLess(time.monotonic() - begun, 2)

    def test_offered_only_to_a_kind_that_names_them(self):
        kind = run_of('review').kind
        self.assertEqual([t['name'] for t in tools.tools_for(kind)], ['assistant_signals'])
        kind.tools = ('assistant_signals', 'read', 'ls')
        self.assertEqual([t['name'] for t in tools.tools_for(kind)], ['assistant_signals', 'read', 'ls'])
        with mock.patch.object(files, 'do', side_effect=OSError):
            self.assertIn('OSError', self.ask('read', path='a'))


@unittest.skipUnless(manager(), 'no systemd user manager here')
class RealTmp(Case):
    """In /tmp a file is the one a command sees, not one in the app service's own /tmp."""

    def test_a_file_there(self):
        owner = f'the-machine-test-{secrets.token_hex(3)}.service'
        subprocess.run(['systemd-run', '--user', '--quiet', '--collect', f'--unit={owner}', 'sleep', '120'], check=True, timeout=30)
        self.addCleanup(subprocess.run, ['systemctl', '--user', 'stop', owner], capture_output=True, timeout=30)
        slice_ = f'app-machinetest{secrets.token_hex(3)}.slice'
        self.addCleanup(subprocess.run, ['systemctl', '--user', 'stop', slice_], capture_output=True, timeout=30)
        folder = tempfile.mkdtemp(dir='/tmp')
        self.addCleanup(shutil.rmtree, folder)
        run, path = run_of('preparation', tools=('read', 'write')), folder + '/a.txt'
        with mock.patch.object(commands, '_owner', lambda: owner), mock.patch.object(commands, 'SLICE', slice_), mock.patch.dict(commands._known, limit=True):
            with mock.patch.object(files, '_within', side_effect=AssertionError('done in the app')):
                self.assertIn('Made', tools.call(run, 'c', 'write', json.dumps({'path': path, 'content': 'één'})))
                self.assertEqual(tools.call(run, 'c', 'read', json.dumps({'path': path})), 'één')
                self.assertIn('There is no', tools.call(run, 'c', 'read', json.dumps({'path': folder + '/b'})))
        self.assertEqual(Path(path).read_text(), 'één')


if __name__ == '__main__':
    unittest.main()
