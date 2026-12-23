"""The built engine (machine/engine/release.py, scripts/engine_pin.py): only the one the release names is put in place, never over
one that runs, an older release finds its own again, a failure leaves what there was, and a release whose engine/ is not the
pinned one is not cut. Stand-in programs: small Python scripts that say what the engine says first."""
import gzip
import hashlib
import http.client
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from machine.engine import host, release  # noqa: E402
from scripts import engine_pin  # noqa: E402
from scripts import release as cutting  # noqa: E402

KEY = 'linux_amd64'


def program(name, protocol=release.PROTOCOL):
    return f'#!{sys.executable}\n# {name}\nimport sys\nprint(\'{{"type": "ready", "protocol": {protocol}}}\', flush=True)\nsys.stdin.read()\n'.encode()


@unittest.skipIf(os.name == 'nt', 'on Windows The Machine runs in WSL')
class EngineRelease(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.where, self.asked = self.home / 'engine', []

    def pin(self, content, tag='engine-one'):
        return {'repository': 'Salesflare/TheMachine', 'tag': tag, 'source': 's', 'sha256': {KEY: hashlib.sha256(content).hexdigest()}}

    def install(self, content, sent=None, **more):
        def fetch(url):
            self.asked.append(url)
            return gzip.compress(content) if sent is None else sent
        return release.install(self.where, self.pin(content), KEY, fetch, **more)

    def test_installed_once_and_only_for_its_owner(self):
        path = self.install(program('one'))
        self.assertEqual(self.asked, ['https://github.com/Salesflare/TheMachine/releases/download/engine-one/the-machine-engine-linux_amd64.gz'])
        self.assertEqual((path.stat().st_mode & 0o777, self.where.stat().st_mode & 0o777), (0o700, 0o700))
        self.assertEqual(self.install(program('one')), path)
        self.assertEqual(len(self.asked), 1)

    def test_another_file_a_broken_one_and_one_that_does_not_start_change_nothing(self):
        path = self.install(program('one'))
        for content, sent in ((program('two'), gzip.compress(program('other'))), (program('two'), b'<html>'), (program('two'), gzip.compress(program('two'))[:60]),
                              (b'\x7fELF not for here', None), (program('two', protocol=99), None), (b'#!/bin/sh\necho hello\n', None)):
            with self.assertRaises(RuntimeError):
                self.install(content, sent)
        self.assertEqual(list(self.where.iterdir()), [path])

    def test_a_bomb_is_not_unpacked(self):
        with mock.patch.object(release, 'LARGEST', 1000), self.assertRaises(RuntimeError):
            self.install(b'0' * 5000)

    def test_an_update_leaves_the_running_one_and_going_back_needs_no_download(self):
        one = self.install(program('one'))
        running = subprocess.Popen([str(one)], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.addCleanup(running.communicate)
        before = one.stat().st_ino
        two = self.install(program('two'))
        self.assertEqual((one.stat().st_ino, running.poll()), (before, None))
        self.assertNotEqual(one, two)
        with mock.patch.object(release, 'computer', return_value=KEY):
            for content, path in ((program('two'), two), (program('one'), one)):  # the app uses what its own release names
                with mock.patch.object(release, 'pin', return_value=self.pin(content)):
                    self.assertEqual(host.program({'database': str(self.home / 'events.sqlite')}), path)
        self.assertEqual(self.install(program('one')), one)
        self.assertEqual(len(self.asked), 2)

    def test_a_release_that_names_one_starts_no_other(self):
        """Not downloaded: the work goes through OpenClaw, never to a program that was built here."""
        config = {'database': str(self.home / 'events.sqlite')}
        with mock.patch.object(release, 'computer', return_value=KEY), mock.patch.object(release, 'pin', return_value=self.pin(program('one'))):
            named = host.program(config)
        self.assertEqual((named.parent, named.exists()), (self.where, False))
        with self.assertRaises(OSError):
            host.Host([str(named)]).running()
        with mock.patch.object(release, 'pin', return_value={'sha256': {}}):
            self.assertEqual(host.program(config).parent.name, 'release')

    def test_only_the_one_before_is_kept(self):
        paths = []
        for n, name in enumerate(('one', 'two', 'three')):
            paths.append(self.install(program(name)))
            os.utime(paths[-1], (1000 + n, 1000 + n))
        self.assertEqual(sorted(self.where.iterdir()), sorted(paths[1:]))

    def test_the_installer_goes_on_without_it(self):
        lines = []
        for error in (OSError('no network'), RuntimeError('does not start'), http.client.IncompleteRead(b'half')):
            with mock.patch.object(release, 'install', side_effect=error):
                self.assertFalse(release.installed(self.home, lines.append))
        with mock.patch.object(release, 'install', return_value=None):
            self.assertTrue(release.installed(self.home, lines.append))  # nothing pinned: nothing said
        self.assertIn('engine_release.installed(paths.data, say)', (ROOT / 'installer.py').read_text())
        self.assertEqual(len(lines), 3)
        self.assertIn('goes through OpenClaw', lines[0])

    def test_which_computers(self):
        self.assertEqual([release.computer('Linux', 'x86_64'), release.computer('Linux', 'aarch64'), release.computer('Darwin', 'arm64'), release.computer('Darwin', 'x86_64')],
                         ['linux_amd64', 'linux_arm64', 'darwin_arm64', 'darwin_amd64'])
        self.assertIsNone(release.computer('Windows', 'AMD64'))
        self.assertIsNone(release.computer('Linux', 'riscv64'))
        self.assertIsNone(release.install(self.where, {'sha256': {}}, KEY))

    def test_packed_the_same_and_pinned(self):
        file, packed, pin = self.home / 'program', self.home / 'packed', self.home / 'pin.json'
        file.write_bytes(program('one'))
        pin.write_text(json.dumps({'repository': 'r', 'tag': '', 'source': '', 'sha256': {}}))
        once = [engine_pin.pack(file, key, packed).read_bytes() for key in release.TARGETS]
        self.assertEqual(once, [engine_pin.pack(file, key, packed).read_bytes() for key in release.TARGETS])
        engine_pin.write('engine-x', packed, pin)
        found = release.pin(pin)
        self.assertEqual((found['repository'], found['tag'], found['sha256'][KEY]), ('r', 'engine-x', hashlib.sha256(program('one')).hexdigest()))
        self.assertEqual(engine_pin.check(found), '')
        self.assertIn('engine/ changed', engine_pin.check(found, 'another'))
        self.assertIn('every computer', engine_pin.check({**found, 'sha256': {KEY: 'x'}}))
        self.assertEqual(engine_pin.check({'tag': ''}), '')

    def test_the_source_is_what_git_has(self):
        """A build beside it changes nothing, a changed file does: the workflow and a release count the same."""
        folder = self.home / 'engine' / 'src'
        folder.mkdir(parents=True)
        (folder / 'main.rs').write_text('fn main() {}')
        first = release.source(self.home)
        (self.home / 'engine/target/release').mkdir(parents=True)
        (self.home / 'engine/target/release/x').write_text('built')
        self.assertEqual(release.source(self.home), first)
        (folder / 'main.rs').write_text('fn main() { }')
        self.assertNotEqual(release.source(self.home), first)

    def test_a_release_with_another_engine_is_not_cut(self):
        repo = self.home / 'repo'
        (repo / 'engine').mkdir(parents=True)
        (repo / 'pins').mkdir()
        (repo / 'engine/main.rs').write_text('one')
        run = lambda *args: subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@example.com', *args], cwd=repo, check=True, capture_output=True)
        pinned = {'repository': 'r', 'tag': 'engine-x', 'source': release.source(repo), 'sha256': dict.fromkeys(release.TARGETS, 'x')}
        (repo / 'pins/engine-pin.json').write_text(json.dumps(pinned))
        run('init', '-q'); run('add', '-A'); run('commit', '-qm', 'one')
        (repo / 'engine/main.rs').write_text('two')
        run('commit', '-qam', 'two')
        with mock.patch.object(cutting, 'ROOT', repo):
            cutting.require_engine('HEAD~1')
            with self.assertRaisesRegex(RuntimeError, 'engine/ changed'):
                cutting.require_engine('HEAD')


class LeftOff(unittest.TestCase):
    def test_an_app_with_the_engine_off_loads_none_of_its_half(self):
        said = subprocess.run([sys.executable, '-W', 'ignore', '-c', "import sys, assistant; print(*(m for m in sys.modules if m.startswith('machine.engine')))"],
                              cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
        self.assertEqual({'machine.engine.runner', 'machine.engine.tools', 'machine.engine.host', 'machine.engine.kinds'} & set(said), set())


if __name__ == '__main__':
    unittest.main()
